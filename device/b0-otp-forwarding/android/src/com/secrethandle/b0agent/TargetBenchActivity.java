package com.secrethandle.b0agent;

import android.app.Activity;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.os.Build;
import android.os.Bundle;
import android.text.InputType;
import android.util.Log;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import java.util.ArrayList;
import java.util.List;

/**
 * Cross-process UI target benchmark screen (separate UID from com.secrethandle.b3).
 * Exposes a single OTP EditText, 6 segmented single-digit EditTexts, and a tall
 * scrollable region containing synthetic OTP canary text for scroll-race testing.
 */
public class TargetBenchActivity extends Activity {

    private static final String ACTION_DUMP_RECTS = "com.secrethandle.b0agent.DUMP_SECRET_RECTS";
    private final List<TextView> secretRows = new ArrayList<TextView>();
    private final BroadcastReceiver rectReceiver = new BroadcastReceiver() {
        @Override
        public void onReceive(Context context, Intent intent) {
            StringBuilder sb = new StringBuilder("[");
            for (int i = 0; i < secretRows.size(); i++) {
                TextView tv = secretRows.get(i);
                int[] loc = new int[2];
                tv.getLocationOnScreen(loc);
                if (i > 0) sb.append(",");
                sb.append("[").append(loc[0]).append(",").append(loc[1])
                  .append(",").append(loc[0] + tv.getWidth())
                  .append(",").append(loc[1] + tv.getHeight()).append("]");
            }
            sb.append("]");
            Log.i("SHBenchRects", "RECTS_JSON:" + sb.toString());
        }
    };

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        IntentFilter f = new IntentFilter(ACTION_DUMP_RECTS);
        if (Build.VERSION.SDK_INT >= 33) {
            registerReceiver(rectReceiver, f, Context.RECEIVER_EXPORTED);
        } else {
            registerReceiver(rectReceiver, f);
        }

        final boolean benchFiducial = getIntent() != null
                && getIntent().getBooleanExtra("bench_fiducial", false);
        final ScrollView[] svRef = new ScrollView[1];
        final Paint fidPaint = new Paint();
        fidPaint.setColor(0xFF00E676);
        fidPaint.setStyle(Paint.Style.FILL);
        LinearLayout root = new LinearLayout(this) {
            @Override
            protected void dispatchDraw(Canvas canvas) {
                super.dispatchDraw(canvas);
                if (benchFiducial && svRef[0] != null) {
                    ScrollView s = svRef[0];
                    int minTop = s.getTop();
                    int maxBot = s.getBottom();
                    int sy = s.getScrollY();
                    for (int i = 0; i < secretRows.size(); i++) {
                        TextView tv = secretRows.get(i);
                        int y1 = Math.max(minTop, minTop + tv.getTop() - sy);
                        int y2 = Math.min(maxBot, minTop + tv.getBottom() - sy);
                        if (y2 - y1 >= 12) {
                            canvas.drawRect(8f, y1, 24f, y2, fidPaint);
                        }
                    }
                }
            }
        };
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(32, 64, 32, 32);

        TextView hdr = new TextView(this);
        hdr.setText("Cross-Process Target Bench (B0 UID)");
        hdr.setTextSize(16f);
        root.addView(hdr);

        EditText single = new EditText(this);
        single.setContentDescription("sh_bench_single");
        single.setHint("Single OTP field");
        single.setInputType(InputType.TYPE_CLASS_NUMBER);
        root.addView(single);

        LinearLayout segRow = new LinearLayout(this);
        segRow.setOrientation(LinearLayout.HORIZONTAL);
        for (int i = 0; i < 6; i++) {
            EditText d = new EditText(this);
            d.setContentDescription("sh_bench_seg_" + i);
            d.setHint(String.valueOf(i));
            d.setInputType(InputType.TYPE_CLASS_NUMBER);
            segRow.addView(d, new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        }
        root.addView(segRow);

        ScrollView sv = new ScrollView(this);
        svRef[0] = sv;
        LinearLayout list = new LinearLayout(this);
        list.setOrientation(LinearLayout.VERTICAL);
        for (int i = 0; i < 40; i++) {
            TextView row = new TextView(this);
            row.setTextSize(16f);
            row.setPadding(16, 36, 16, 36);
            if (i == 6) {
                row.setText("Bank Alert: Your verification code is 849201. Never share.");
                secretRows.add(row);
            } else if (i == 16) {
                row.setText("Security Notice: Login OTP 731942 expires in 5 minutes.");
                secretRows.add(row);
            } else if (i == 26) {
                row.setText("Payment Auth: Confirmation code 592814 for transfer.");
                secretRows.add(row);
            } else {
                row.setText("Conversation message item #" + i + " — benign filler text.");
            }
            list.addView(row);
        }
        sv.addView(list);
        root.addView(sv, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f));

        setContentView(root);
    }

    @Override
    protected void onDestroy() {
        try {
            unregisterReceiver(rectReceiver);
        } catch (Throwable ignored) {
        }
        super.onDestroy();
    }
}
