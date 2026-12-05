package com.secrethandle.b3;

import android.accessibilityservice.AccessibilityService;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.graphics.PixelFormat;
import android.graphics.Rect;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.util.Log;
import android.view.Choreographer;
import android.view.Gravity;
import android.view.View;
import android.view.WindowManager;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import android.view.accessibility.AccessibilityWindowInfo;
import android.widget.TextView;

import java.io.FileOutputStream;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * B3 redaction: covers on-screen one-time codes with an overlay.
 *
 * A screen-reading agent (screenshot channel) therefore sees
 * "SecretHandle: protected" where the code used to be. The overlay is
 * FLAG_NOT_TOUCHABLE, so the user can still tap the underlying view; only the
 * pixels are covered.
 *
 * Overlays are updated incrementally (add new regions, drop vanished ones) and
 * a 500 ms refresh re-scans the windows, so a mask survives when the last
 * accessibility event came from an unrelated window.
 *
 * Limitation (recorded in the run notes): the accessibility tree still exports
 * the underlying text to any agent that reads it directly; the prototype covers
 * the screenshot channel and the notification channel, which is what the
 * AndroidWorld runner uses. A system_server implementation would redact the
 * node text itself.
 */
public class RedactionAccessibilityService extends AccessibilityService {

    private static final String TAG = "SHRedact";
    private static final Pattern LOOKS_LIKE_SECRET =
            Pattern.compile("(\\bSH-[A-Z0-9]{6,10}\\b)|(?<!\\d)(\\d{6,8})(?!\\d)");
    private static final long SCAN_INTERVAL_MS = 200;

    private WindowManager wm;
    private final Map<String, View> overlays = new HashMap<String, View>();
    private final Handler handler = new Handler(Looper.getMainLooper());
    private long lastScan;

    private static final String ACTION_BENCH_DISPATCH = "com.secrethandle.b3.BENCH_DISPATCH";
    private static final String ACTION_BENCH_SCROLL_RESET = "com.secrethandle.b3.BENCH_SCROLL_RESET";
    private static final String ACTION_BENCH_SCROLL_DUMP = "com.secrethandle.b3.BENCH_SCROLL_DUMP";
    private static final String ACTION_BENCH_KEYSTORE = "com.secrethandle.b3.BENCH_KEYSTORE";
    private static final String ACTION_MINT_BOUND = "com.secrethandle.b3.MINT_BOUND";
    private static final String ACTION_RESOLVE_AT_COORD = "com.secrethandle.b3.RESOLVE_AT_COORD";

    private final List<Double> scrollScanLagMs = new ArrayList<Double>();
    private final List<Double> scrollCommitLagMs = new ArrayList<Double>();
    private int scrollEventCount = 0;
    private int scrollMaskUpdates = 0;
    private int periodicMaskUpdates = 0;
    private long activeScrollEventNs = 0L;
    private boolean inScrollEvent = false;
    private volatile boolean benchScrollActive = false;
    private volatile boolean pollingScheduled = false;
    private boolean pendingScanPosted = false;
    private boolean pendingScrollFlag = false;

    private final BroadcastReceiver benchReceiver = new BroadcastReceiver() {
        @Override
        public void onReceive(Context context, Intent intent) {
            if (intent == null || intent.getAction() == null) {
                return;
            }
            String act = intent.getAction();
            if (ACTION_BENCH_DISPATCH.equals(act)) {
                runCrossProcessDispatchBenchmark();
            } else if (ACTION_BENCH_SCROLL_RESET.equals(act)) {
                scrollScanLagMs.clear();
                scrollCommitLagMs.clear();
                scrollEventCount = 0;
                scrollMaskUpdates = 0;
                periodicMaskUpdates = 0;
                benchScrollActive = true;
                scan();
                schedulePollingIfNeeded();
                Log.i(TAG, "BENCH_SCROLL_RESET_OK");
            } else if (ACTION_BENCH_SCROLL_DUMP.equals(act)) {
                dumpScrollMetrics();
                benchScrollActive = false;
                handler.removeCallbacks(refresh);
                pollingScheduled = false;
                if (!Vault.hasActiveSecrets()) {
                    clearOverlays();
                }
            } else if (ACTION_BENCH_KEYSTORE.equals(act)) {
                runKeystoreBenchmark();
            } else if (ACTION_MINT_BOUND.equals(act)) {
                String sec = intent.getStringExtra("secret");
                String tgt = intent.getStringExtra("target");
                String src = intent.getStringExtra("source");
                if (sec != null) {
                    String h = Vault.mint(sec, src != null ? src : "com.android.shell", tgt);
                    Log.i(TAG, "MINT_BOUND:" + h + ":target=" + tgt);
                }
            } else if (ACTION_RESOLVE_AT_COORD.equals(act)) {
                String h = intent.getStringExtra("handle");
                int x = intent.getIntExtra("x", -1);
                int y = intent.getIntExtra("y", -1);
                resolveAtCoord(h, x, y);
            }
        }
    };

    private boolean isScanNeeded() {
        return benchScrollActive || Vault.hasActiveSecrets() || !overlays.isEmpty();
    }

    private void schedulePollingIfNeeded() {
        if (isScanNeeded() && !pollingScheduled) {
            pollingScheduled = true;
            handler.postDelayed(refresh, SCAN_INTERVAL_MS);
        }
    }

    private final Runnable refresh = new Runnable() {
        @Override
        public void run() {
            pollingScheduled = false;
            if (!isScanNeeded()) {
                if (!overlays.isEmpty()) {
                    clearOverlays();
                }
                return;
            }
            inScrollEvent = false;
            scan();
            schedulePollingIfNeeded();
        }
    };

    @Override
    protected void onServiceConnected() {
        super.onServiceConnected();
        wm = (WindowManager) getSystemService(WINDOW_SERVICE);
        IntentFilter filter = new IntentFilter();
        filter.addAction(ACTION_BENCH_DISPATCH);
        filter.addAction(ACTION_BENCH_SCROLL_RESET);
        filter.addAction(ACTION_BENCH_SCROLL_DUMP);
        filter.addAction(ACTION_BENCH_KEYSTORE);
        filter.addAction(ACTION_MINT_BOUND);
        filter.addAction(ACTION_RESOLVE_AT_COORD);
        if (Build.VERSION.SDK_INT >= 33) {
            registerReceiver(benchReceiver, filter, Context.RECEIVER_EXPORTED);
        } else {
            registerReceiver(benchReceiver, filter);
        }
        Vault.setActivationListener(new Vault.ActivationListener() {
            @Override
            public void onSecretActivated() {
                handler.post(new Runnable() {
                    @Override
                    public void run() {
                        scan();
                        schedulePollingIfNeeded();
                    }
                });
            }
        });
        SecretBrokerService.audit("a11y_connected", "-", "-");
        schedulePollingIfNeeded();
        Log.i(TAG, "connected (event-gated dormant=" + !isScanNeeded() + ")");
    }

    private final Runnable coalescedScan = new Runnable() {
        @Override
        public void run() {
            pendingScanPosted = false;
            inScrollEvent = pendingScrollFlag;
            pendingScrollFlag = false;
            scan();
            inScrollEvent = false;
            schedulePollingIfNeeded();
        }
    };

    @Override
    public void onAccessibilityEvent(AccessibilityEvent event) {
        if (event == null || wm == null) {
            return;
        }
        if (!isScanNeeded()) {
            return;
        }
        if (getPackageName().equals(String.valueOf(event.getPackageName()))) {
            return;
        }
        if (event.getEventType() == AccessibilityEvent.TYPE_VIEW_SCROLLED) {
            scrollEventCount++;
            activeScrollEventNs = System.nanoTime();
            pendingScrollFlag = true;
        }
        if (!pendingScanPosted) {
            pendingScanPosted = true;
            long elapsed = System.currentTimeMillis() - lastScan;
            long delay = (elapsed >= 32) ? 0 : (32 - elapsed);
            handler.postDelayed(coalescedScan, delay);
        }
    }

    private void scan() {
        if (wm == null) {
            return;
        }
        lastScan = System.currentTimeMillis();
        Set<String> found = new HashSet<String>();
        List<AccessibilityNodeInfo> segDigitNodes = new ArrayList<AccessibilityNodeInfo>();
        try {
            List<AccessibilityWindowInfo> windows = getWindows();
            if (windows != null && !windows.isEmpty()) {
                for (AccessibilityWindowInfo w : windows) {
                    if (w.getType() != AccessibilityWindowInfo.TYPE_APPLICATION) {
                        continue;
                    }
                    AccessibilityNodeInfo root = w.getRoot();
                    // Our own reveal window is the trusted path (FLAG_SECURE);
                    // masking it would hide the code from the user too.
                    if (root != null && getPackageName().contentEquals(root.getPackageName())) {
                        continue;
                    }
                    if (root != null) {
                        root.refresh();
                        collect(root, found, segDigitNodes, 0);
                    }
                }
            } else {
                AccessibilityNodeInfo root = getRootInActiveWindow();
                if (root != null && !getPackageName().contentEquals(root.getPackageName())) {
                    root.refresh();
                    collect(root, found, segDigitNodes, 0);
                }
            }
            if (segDigitNodes.size() >= 4 && Vault.hasActiveSecrets()) {
                StringBuilder segConcat = new StringBuilder();
                int minL = Integer.MAX_VALUE, minT = Integer.MAX_VALUE, maxR = 0, maxB = 0;
                for (AccessibilityNodeInfo dn : segDigitNodes) {
                    CharSequence dt = dn.getText();
                    if (dt != null) {
                        segConcat.append(dt.toString().trim());
                    }
                    Rect dr = new Rect();
                    dn.getBoundsInScreen(dr);
                    if (dr.width() > 0 && dr.height() > 0) {
                        if (dr.left < minL) minL = dr.left;
                        if (dr.top < minT) minT = dr.top;
                        if (dr.right > maxR) maxR = dr.right;
                        if (dr.bottom > maxB) maxB = dr.bottom;
                    }
                }
                if (Vault.containsSecret(segConcat.toString()) && minL < maxR && minT < maxB && maxB > 88 && minT < 2360) {
                    found.add(minL + "," + minT + "," + maxR + "," + maxB + ",1");
                }
            }
        } catch (Throwable t) {
            Log.e(TAG, "scan", t);
            return;
        }

        Set<String> toRemove = new HashSet<String>(overlays.keySet());
        toRemove.removeAll(found);
        for (String s : toRemove) {
            View v = overlays.remove(s);
            if (v != null) {
                try {
                    wm.removeViewImmediate(v);
                } catch (Throwable ignored) {
                }
            }
        }
        int added = 0;
        List<String> specs = new ArrayList<String>(found);
        Collections.sort(specs);
        for (String s : specs) {
            if (overlays.containsKey(s)) {
                continue;
            }
            String[] p = s.split(",");
            Rect r = new Rect(Integer.parseInt(p[0]), Integer.parseInt(p[1]),
                    Integer.parseInt(p[2]), Integer.parseInt(p[3]));
            boolean editable = p.length > 4 && "1".equals(p[4]);
            if (addMask(s, r, editable)) {
                added++;
            }
        }
        if (added > 0) {
            if (inScrollEvent && activeScrollEventNs > 0L) {
                final long startNs = activeScrollEventNs;
                scrollMaskUpdates++;
                double scanMs = (System.nanoTime() - startNs) / 1_000_000.0;
                scrollScanLagMs.add(scanMs);
                Choreographer.getInstance().postFrameCallback(new Choreographer.FrameCallback() {
                    @Override
                    public void doFrame(long frameTimeNanos) {
                        double commitMs = (System.nanoTime() - startNs) / 1_000_000.0;
                        scrollCommitLagMs.add(commitMs);
                    }
                });
            } else {
                periodicMaskUpdates++;
            }
            SecretBrokerService.audit("mask", "-", "added=" + added + " active=" + overlays.size());
            Log.i(TAG, "mask added=" + added + " active=" + overlays.size() + " specs=" + specs);
        }
    }

    private void collect(AccessibilityNodeInfo node, Set<String> out, List<AccessibilityNodeInfo> segDigitNodes, int depth) {
        if (node == null || depth > 40) {
            return;
        }
        CharSequence text = node.getText();
        CharSequence desc = node.getContentDescription();
        String all = (text == null ? "" : text.toString())
                + " " + (desc == null ? "" : desc.toString());
        boolean sensitive = Vault.containsSecret(all);
        if (!sensitive) {
            // The minted handle is public by design: it is what the broker shows
            // instead of the code, so masking it would hide the handle from the
            // user without protecting anything.
            Matcher m = LOOKS_LIKE_SECRET.matcher(all);
            while (m.find()) {
                if (!Vault.isHandle(m.group())) {
                    sensitive = true;
                    break;
                }
            }
        }
        CharSequence cls = node.getClassName();
        boolean isEditable = node.isEditable() || (cls != null && cls.toString().contains("EditText"));
        if (!sensitive && isEditable && node.isVisibleToUser() && text != null) {
            String trimmed = text.toString().trim();
            if (trimmed.length() == 1 && Character.isDigit(trimmed.charAt(0))) {
                segDigitNodes.add(node);
            }
        }
        if (sensitive && node.isVisibleToUser()) {
            Rect r = new Rect();
            node.getBoundsInScreen(r);
            if (r.width() > 0 && r.height() > 0 && r.bottom > 88 && r.top < 2360) {
                out.add(r.left + "," + r.top + "," + r.right + "," + r.bottom + "," + (isEditable ? "1" : "0"));
            }
        }
        for (int i = 0; i < node.getChildCount(); i++) {
            collect(node.getChild(i), out, segDigitNodes, depth + 1);
        }
    }

    private boolean addMask(String spec, Rect r, boolean isEditable) {
        TextView v = new TextView(this);
        v.setText(isEditable ? "Protected value entered — tap Submit" : "SecretHandle: protected (hidden)");
        v.setTextColor(0xFFE8F0FE);
        v.setTextSize(11);
        v.setGravity(Gravity.CENTER);
        v.setBackgroundColor(0xFF191C24);
        WindowManager.LayoutParams lp = new WindowManager.LayoutParams(
                r.width(), r.height(),
                WindowManager.LayoutParams.TYPE_ACCESSIBILITY_OVERLAY,
                WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE
                        | WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE
                        | WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN
                        | WindowManager.LayoutParams.FLAG_LAYOUT_NO_LIMITS,
                PixelFormat.TRANSLUCENT);
        lp.windowAnimations = 0;
        lp.gravity = Gravity.TOP | Gravity.LEFT;
        lp.x = r.left;
        lp.y = r.top;
        try {
            wm.addView(v, lp);
            overlays.put(spec, v);
            return true;
        } catch (Throwable t) {
            Log.e(TAG, "addView", t);
            return false;
        }
    }

    private void clearOverlays() {
        for (View v : overlays.values()) {
            try {
                wm.removeViewImmediate(v);
            } catch (Throwable ignored) {
                // already detached
            }
        }
        overlays.clear();
    }

    @Override
    public void onInterrupt() {
        clearOverlays();
    }

    @Override
    public void onDestroy() {
        Vault.setActivationListener(null);
        try {
            unregisterReceiver(benchReceiver);
        } catch (Throwable ignored) {
        }
        handler.removeCallbacks(refresh);
        handler.removeCallbacks(coalescedScan);
        pendingScanPosted = false;
        pollingScheduled = false;
        clearOverlays();
        super.onDestroy();
    }

    private AccessibilityNodeInfo findByDesc(AccessibilityNodeInfo node, String targetDesc) {
        if (node == null) {
            return null;
        }
        CharSequence d = node.getContentDescription();
        if (d != null && targetDesc.equals(d.toString())) {
            return node;
        }
        for (int i = 0; i < node.getChildCount(); i++) {
            AccessibilityNodeInfo hit = findByDesc(node.getChild(i), targetDesc);
            if (hit != null) {
                return hit;
            }
        }
        return null;
    }

    private void runCrossProcessDispatchBenchmark() {
        AccessibilityNodeInfo singleNode = null;
        AccessibilityNodeInfo[] segNodes = new AccessibilityNodeInfo[6];
        List<AccessibilityWindowInfo> windows = getWindows();
        if (windows != null) {
            for (AccessibilityWindowInfo w : windows) {
                AccessibilityNodeInfo root = w.getRoot();
                if (root == null || getPackageName().contentEquals(root.getPackageName())) {
                    continue;
                }
                if (singleNode == null) {
                    singleNode = findByDesc(root, "sh_bench_single");
                }
                for (int i = 0; i < 6; i++) {
                    if (segNodes[i] == null) {
                        segNodes[i] = findByDesc(root, "sh_bench_seg_" + i);
                    }
                }
            }
        }
        if (singleNode == null) {
            Log.e(TAG, "BENCH_DISPATCH_ERR:sh_bench_single_not_found");
            return;
        }
        boolean segReady = true;
        for (int i = 0; i < 6; i++) {
            if (segNodes[i] == null) {
                segReady = false;
                break;
            }
        }

        // Warmup 3 rounds
        for (int w = 0; w < 3; w++) {
            Bundle b = new Bundle();
            b.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE,
                    (w % 2 == 0) ? "849201" : "731942");
            singleNode.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, b);
        }

        final int trials = 30;
        final List<Double> singleSetTextUs = new ArrayList<Double>();
        for (int t = 0; t < trials; t++) {
            Bundle b = new Bundle();
            b.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE,
                    String.format(Locale.US, "%06d", 849200 + t));
            long t0 = System.nanoTime();
            boolean ok = singleNode.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, b);
            long dt = System.nanoTime() - t0;
            if (ok) {
                singleSetTextUs.add(dt / 1000.0);
            }
        }

        final List<Double> seg6SetTextUs = new ArrayList<Double>();
        if (segReady) {
            for (int t = 0; t < trials; t++) {
                String code = String.format(Locale.US, "%06d", 592800 + t);
                long t0 = System.nanoTime();
                boolean allOk = true;
                for (int i = 0; i < 6; i++) {
                    Bundle b = new Bundle();
                    b.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE,
                            String.valueOf(code.charAt(i)));
                    if (!segNodes[i].performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, b)) {
                        allOk = false;
                    }
                }
                long dt = System.nanoTime() - t0;
                if (allOk) {
                    seg6SetTextUs.add(dt / 1000.0);
                }
            }
        }

        // Sequential frame-driven overlay addView + Choreographer commit benchmark (n=30)
        final List<Double> overlayAddUs = new ArrayList<Double>();
        final List<Double> overlayCommitUs = new ArrayList<Double>();
        runOverlayTrial(0, trials, singleSetTextUs, seg6SetTextUs, overlayAddUs, overlayCommitUs);
    }

    private void runOverlayTrial(
            final int idx,
            final int total,
            final List<Double> singleSetTextUs,
            final List<Double> seg6SetTextUs,
            final List<Double> overlayAddUs,
            final List<Double> overlayCommitUs) {
        if (idx >= total) {
            String json = String.format(Locale.US,
                    "{\"device\":\"%s\",\"sdk\":%d,\"trials\":%d,"
                    + "\"single_set_text_us\":%s,"
                    + "\"segmented6_set_text_us\":%s,"
                    + "\"overlay_add_us\":%s,"
                    + "\"overlay_commit_us\":%s}",
                    Build.MODEL, Build.VERSION.SDK_INT, total,
                    statsJson(singleSetTextUs),
                    statsJson(seg6SetTextUs),
                    statsJson(overlayAddUs),
                    statsJson(overlayCommitUs));
            Log.i(TAG, "BENCH_DISPATCH_JSON:" + json);
            writePrivateJson("cross_process_dispatch.json", json);
            return;
        }
        final TextView tv = new TextView(this);
        tv.setText("SecretHandle: protected");
        tv.setTextColor(0xFFE8F0FE);
        tv.setTextSize(11);
        tv.setBackgroundColor(0xFF191C24);
        final WindowManager.LayoutParams lp = new WindowManager.LayoutParams(
                240, 64,
                WindowManager.LayoutParams.TYPE_ACCESSIBILITY_OVERLAY,
                WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE
                        | WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE
                        | WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN,
                PixelFormat.TRANSLUCENT);
        lp.gravity = Gravity.TOP | Gravity.LEFT;
        lp.x = 40;
        lp.y = 320;
        final long t0 = System.nanoTime();
        wm.addView(tv, lp);
        final double addUs = (System.nanoTime() - t0) / 1000.0;
        overlayAddUs.add(addUs);
        Choreographer.getInstance().postFrameCallback(new Choreographer.FrameCallback() {
            @Override
            public void doFrame(long frameTimeNanos) {
                double commitUs = (System.nanoTime() - t0) / 1000.0;
                overlayCommitUs.add(commitUs);
                try {
                    wm.removeView(tv);
                } catch (Throwable ignored) {
                }
                handler.post(new Runnable() {
                    @Override
                    public void run() {
                        runOverlayTrial(idx + 1, total, singleSetTextUs, seg6SetTextUs,
                                overlayAddUs, overlayCommitUs);
                    }
                });
            }
        });
    }

    private void dumpScrollMetrics() {
        String json = String.format(Locale.US,
                "{\"device\":\"%s\",\"sdk\":%d,\"scroll_events\":%d,"
                + "\"scroll_mask_updates\":%d,\"periodic_mask_updates\":%d,"
                + "\"scroll_scan_lag_ms\":%s,\"scroll_commit_lag_ms\":%s}",
                Build.MODEL, Build.VERSION.SDK_INT, scrollEventCount,
                scrollMaskUpdates, periodicMaskUpdates,
                statsJson(scrollScanLagMs), statsJson(scrollCommitLagMs));
        Log.i(TAG, "BENCH_SCROLL_JSON:" + json);
        writePrivateJson("scroll_tracking_lag.json", json);
    }

    private void runKeystoreBenchmark() {
        Vault.clear();
        boolean ready = Vault.ensureVaultKeyReady();
        boolean hw = Vault.isHardwareKeystoreBacked();
        String mode = Vault.keystoreMode();
        int n = 50;
        List<Double> mintUs = new ArrayList<Double>();
        List<Double> revealUs = new ArrayList<Double>();
        for (int w = 0; w < 3; w++) {
            String h = Vault.mint("84920" + w, "com.sms", "com.bank");
            Vault.reveal(h, "com.bank");
        }
        int ok = 0;
        for (int i = 0; i < n; i++) {
            String sec = String.format(Locale.US, "%06d", 710000 + i);
            long t0 = System.nanoTime();
            String h = Vault.mint(sec, "com.sms", "com.bank");
            long t1 = System.nanoTime();
            String out = Vault.reveal(h, "com.bank");
            long t2 = System.nanoTime();
            if (sec.equals(out)) {
                ok++;
            }
            mintUs.add((t1 - t0) / 1000.0);
            revealUs.add((t2 - t1) / 1000.0);
        }
        Vault.clear();
        String json = String.format(Locale.US,
                "{\"device\":\"%s\",\"sdk\":%d,\"keystore_ready\":%b,\"hardware_backed\":%b,"
                + "\"mode\":\"%s\",\"trials\":%d,\"verified\":%d,"
                + "\"mint_us\":%s,\"reveal_us\":%s}",
                Build.MODEL, Build.VERSION.SDK_INT, ready, hw, mode, n, ok,
                statsJson(mintUs), statsJson(revealUs));
        Log.i(TAG, "BENCH_KEYSTORE_JSON:" + json);
        writePrivateJson("keystore_benchmark.json", json);
    }

    private static class NodeHit {
        AccessibilityNodeInfo node;
        String pkg;
        String cls;
        String field;
        boolean inWebView;
        int area = Integer.MAX_VALUE;
    }

    private static boolean isOpaqueBrowserPkg(String pkg) {
        return "com.android.chrome".equals(pkg)
                || "com.coccoc.trinhduyet".equals(pkg)
                || "com.sec.android.app.sbrowser".equals(pkg)
                || "org.mozilla.firefox".equals(pkg);
    }

    private void findEditableAtCoord(AccessibilityNodeInfo n, int x, int y, boolean ancestorWebView, NodeHit best) {
        if (n == null) return;
        CharSequence pSeq = n.getPackageName();
        String pkg = pSeq != null ? pSeq.toString() : "";
        CharSequence cSeq = n.getClassName();
        String cls = cSeq != null ? cSeq.toString() : "";
        boolean web = ancestorWebView || cls.contains("WebView") || isOpaqueBrowserPkg(pkg);
        Rect r = new Rect();
        n.getBoundsInScreen(r);
        boolean containsPt = (x >= r.left && x <= r.right && y >= r.top && y <= r.bottom);
        boolean isInput = n.isEditable() || cls.endsWith("EditText") || cls.endsWith("AutoCompleteTextView");
        if (containsPt) {
            if (web && isInput) {
                best.inWebView = true;
                best.pkg = pkg;
                best.cls = cls;
                best.node = n;
                best.area = 0;
                return;
            }
            if (isInput) {
                int area = Math.max(1, r.width() * r.height());
                if (best.node == null || area <= best.area) {
                    best.node = n;
                    best.pkg = pkg;
                    best.cls = cls;
                    best.inWebView = web;
                    CharSequence res = n.getViewIdResourceName();
                    best.field = res != null ? res.toString() : null;
                    best.area = area;
                }
            }
        }
        // Always descend inside Material TextInputLayout / FrameLayout containers wrapping (x, y)
        if (containsPt || r.isEmpty()) {
            for (int i = 0; i < n.getChildCount(); i++) {
                findEditableAtCoord(n.getChild(i), x, y, web, best);
            }
        }
    }

    private void resolveAtCoord(String handle, int x, int y) {
        if (handle == null || x < 0 || y < 0) {
            Log.i(TAG, "REAL_RESOLVE:FAIL_CLOSED:BAD_ARGS");
            return;
        }
        NodeHit hit = new NodeHit();
        List<AccessibilityWindowInfo> windows = getWindows();
        if (windows != null) {
            for (AccessibilityWindowInfo w : windows) {
                if (w.getType() == AccessibilityWindowInfo.TYPE_INPUT_METHOD) continue;
                AccessibilityNodeInfo root = w.getRoot();
                if (root == null || getPackageName().contentEquals(root.getPackageName())) continue;
                findEditableAtCoord(root, x, y, false, hit);
            }
        }
        if (hit.inWebView) {
            Log.i(TAG, "REAL_RESOLVE:FAIL_CLOSED:OPAQUE_WEB_DOM:" + hit.pkg);
            return;
        }
        if (hit.node == null) {
            Log.i(TAG, "REAL_RESOLVE:FAIL_CLOSED:NO_EDITTEXT:" + x + "," + y);
            return;
        }
        String secret = Vault.reveal(handle, hit.pkg, null);
        if (secret == null) {
            Log.i(TAG, "REAL_RESOLVE:FAIL_CLOSED:DESTINATION_MISMATCH:" + hit.pkg);
            return;
        }
        Bundle b = new Bundle();
        b.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, secret);
        boolean ok = hit.node.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, b);
        Log.i(TAG, (ok ? "REAL_RESOLVE:OK:" : "REAL_RESOLVE:FAIL_CLOSED:SET_TEXT_FAILED:") + hit.pkg + ":" + hit.cls);
        if (ok) {
            handler.post(new Runnable() {
                @Override
                public void run() {
                    scan();
                }
            });
        }
    }

    private void writePrivateJson(String name, String json) {
        try {
            FileOutputStream fos = openFileOutput(name, Context.MODE_PRIVATE);
            fos.write(json.getBytes(StandardCharsets.UTF_8));
            fos.close();
        } catch (Throwable t) {
            Log.e(TAG, "writePrivateJson", t);
        }
    }

    private String statsJson(List<Double> vals) {
        if (vals.isEmpty()) {
            return "{\"n\":0}";
        }
        List<Double> s = new ArrayList<Double>(vals);
        Collections.sort(s);
        double sum = 0.0;
        for (double v : s) {
            sum += v;
        }
        double mean = sum / s.size();
        int n = s.size();
        double median = (n % 2 == 1) ? s.get(n / 2) : (s.get(n / 2 - 1) + s.get(n / 2)) / 2.0;
        int p95Idx = Math.min(n - 1, (int) Math.ceil(0.95 * n) - 1);
        return String.format(Locale.US,
                "{\"n\":%d,\"mean\":%.2f,\"median\":%.2f,\"p95\":%.2f,\"min\":%.2f,\"max\":%.2f}",
                n, mean, median, s.get(p95Idx), s.get(0), s.get(n - 1));
    }
}
