#!/usr/bin/env python3
"""Measure un-gated mid-scroll vs. scroll-quiescence gated capture on Galaxy A52s.

Demonstrates M3: during active obligations on TargetBenchActivity, rapid scrolling
incurs Choreographer overlay commit lag. Capturing mid-scroll catches unmasked
secret TextViews (849201, 731942, 592814), whereas SDK-bridge scroll-quiescence
gating waits for scroll settle + Choreographer overlay commit before screencap.
"""

from __future__ import annotations

import argparse
import io
import json
import pathlib
import re
import subprocess
import time
from datetime import datetime, timezone
from PIL import Image

ADB = r"C:\Users\ASUS\AppData\Local\Android\Sdk\platform-tools\adb.exe"
SER = "R5CT12BJG5Y"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "output" / "physical_scroll_capture_gate.json"
SHOT_DIR = ROOT / "output" / "scroll_gate_samples"

MASK_RGB = (25, 28, 36)


def adb(*args: str) -> str:
    return subprocess.check_output(
        [ADB, "-s", SER, *args], text=True, encoding="utf-8", errors="replace"
    )


def screencap_img() -> Image.Image:
    raw = subprocess.check_output([ADB, "-s", SER, "exec-out", "screencap", "-p"], timeout=15)
    return Image.open(io.BytesIO(raw)).convert("RGB")


def extract_inframe_secret_rects(img: Image.Image) -> list[list[int]]:
    """Read zero-skew [32, y1, 1048, y2] secret row rects from the x=16 left-gutter fiducial."""
    px = img.load()
    h = img.height
    vis = []
    in_run = False
    y1 = 0
    for y in range(400, min(2360, h)):
        r, g, b = px[16, y]
        is_fid = (r < 50 and g > 190 and b < 155)
        if is_fid and not in_run:
            in_run = True
            y1 = y
        elif not is_fid and in_run:
            in_run = False
            if y - y1 >= 36:
                vis.append([32, y1, 1048, y])
    if in_run and min(2360, h) - y1 >= 36:
        vis.append([32, y1, 1048, min(2360, h)])
    return vis


def wait_for_scroll_quiescence(min_wait_s: float = 0.85, quiet_window_s: float = 0.5, max_wait_s: float = 3.0) -> float:
    """Block until TargetBenchActivity fling ends and SHRedact stops emitting mask shifts."""
    t_start = time.perf_counter()
    time.sleep(min_wait_s)
    last_log_tail = ""
    last_change = time.perf_counter()
    while time.perf_counter() - t_start < max_wait_s:
        lc = adb("shell", "logcat", "-d", "-s", "SHRedact:I")
        lines = [ln for ln in lc.splitlines() if "mask added=" in ln]
        tail = lines[-1] if lines else ""
        if tail != last_log_tail:
            last_log_tail = tail
            last_change = time.perf_counter()
        elif time.perf_counter() - last_change >= quiet_window_s:
            break
        time.sleep(0.15)
    return round((time.perf_counter() - t_start) * 1000.0, 2)


def analyze_secret_rects_coverage(img: Image.Image, rects: list[list[int]]) -> dict:
    px = img.load()
    rect_stats = []
    any_exposed = False
    for x1, y1, x2, y2 in rects:
        total = 0
        masked = 0
        for y in range(y1 + 6, y2 - 6, 3):
            for x in range(x1 + 10, x2 - 10, 4):
                total += 1
                r, g, b = px[x, y]
                if abs(r - MASK_RGB[0]) <= 14 and abs(g - MASK_RGB[1]) <= 14 and abs(b - MASK_RGB[2]) <= 14:
                    masked += 1
        cov = round(100.0 * masked / max(1, total), 2)
        is_exp = cov < 85.0
        if is_exp:
            any_exposed = True
        rect_stats.append({"rect": [x1, y1, x2, y2], "mask_cov_pct": cov, "exposed": is_exp})
    min_cov = min((s["mask_cov_pct"] for s in rect_stats), default=100.0)
    return {
        "visible_secret_rows": len(rect_stats),
        "min_secret_mask_cov_pct": min_cov,
        "any_secret_exposed": any_exposed,
        "rects": rect_stats,
    }


def run_quiescence_trials(min_wait_s: float, trials: int = 20, save_samples: bool = False) -> dict:
    gated = []
    gate_waits = []
    for i in range(trials):
        go_down = (i % 2 == 0)
        y0, y1 = (1650, 850) if go_down else (850, 1650)
        adb("shell", "logcat", "-c")
        adb("shell", "input", "swipe", "540", str(y0), "540", str(y1), "350")
        wait_ms = wait_for_scroll_quiescence(min_wait_s=min_wait_s)
        gate_waits.append(wait_ms)
        t0 = time.perf_counter()
        img = screencap_img()
        dt_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        rects = extract_inframe_secret_rects(img)
        st = analyze_secret_rects_coverage(img, rects)
        st["trial"] = i + 1
        st["gate_wait_ms"] = wait_ms
        st["capture_ms"] = dt_ms
        if save_samples and i in (0, 1):
            img.save(SHOT_DIR / f"gated_{i+1:02d}.png")
        gated.append(st)
    exp_cnt = sum(1 for x in gated if x["any_secret_exposed"])
    return {
        "min_wait_ms": int(round(min_wait_s * 1000)),
        "trials": trials,
        "exposed_count": exp_cnt,
        "exposed_rate": round(exp_cnt / max(1, trials), 4),
        "mean_gate_wait_ms": round(sum(gate_waits) / max(1, len(gate_waits)), 2),
        "mean_capture_ms": round(sum(x["capture_ms"] for x in gated) / max(1, trials), 2),
        "mean_min_secret_mask_cov_pct": round(sum(x["min_secret_mask_cov_pct"] for x in gated) / max(1, trials), 2),
        "trials_detail": gated,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sweep", nargs="+", type=int, default=None, help="Sweep min_wait_ms thresholds, e.g. 400 700 1000 2000")
    args = parser.parse_args()

    adb("wait-for-device")
    adb("shell", "svc", "power", "stayon", "usb")
    adb("shell", "input", "keyevent", "224")
    adb("shell", "wm", "dismiss-keyguard")
    adb("shell", "settings", "put", "secure", "accessibility_enabled", "0")
    time.sleep(0.3)
    adb("shell", "settings", "put", "secure", "enabled_accessibility_services",
        "com.secrethandle.b3/.RedactionAccessibilityService")
    adb("shell", "settings", "put", "secure", "accessibility_enabled", "1")
    time.sleep(1.2)
    adb("shell", "am", "start", "-W", "-S", "-n", "com.secrethandle.b0agent/.TargetBenchActivity", "--ez", "bench_fiducial", "true")
    time.sleep(2.0)
    adb("shell", "am", "broadcast", "-a", "com.secrethandle.b3.BENCH_SCROLL_RESET")
    time.sleep(1.0)

    if args.sweep:
        sweep_results = []
        for ms in args.sweep:
            adb("shell", "am", "broadcast", "-a", "com.secrethandle.b3.BENCH_SCROLL_RESET")
            time.sleep(0.6)
            res = run_quiescence_trials(min_wait_s=ms / 1000.0, trials=20, save_samples=False)
            print(f"SWEEP min_wait={ms}ms -> exposed={res['exposed_count']}/20, mean_gate={res['mean_gate_wait_ms']}ms, cov={res['mean_min_secret_mask_cov_pct']}%", flush=True)
            sweep_results.append(res)
        sweep_out = ROOT / "output" / "physical_scroll_capture_gate_sweep.json"
        sweep_out.write_text(json.dumps({
            "experiment": "scroll_quiescence_threshold_sweep_a52s",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "device": "SM-A528B",
            "thresholds_ms": args.sweep,
            "results": sweep_results,
        }, indent=2), encoding="utf-8")
        print("Saved:", sweep_out)
        return

    base_img = screencap_img()
    base_rects = extract_inframe_secret_rects(base_img)
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    base_img.save(SHOT_DIR / "baseline_static.png")
    base_stats = analyze_secret_rects_coverage(base_img, base_rects)
    print("Static baseline:", base_stats, flush=True)

    # Phase A: Un-gated mid-scroll capture (n=20)
    ungated = []
    for i in range(20):
        go_down = (i % 2 == 0)
        y0, y1 = (1650, 850) if go_down else (850, 1650)
        subprocess.Popen([ADB, "-s", SER, "shell", "input", "swipe", "540", str(y0), "540", str(y1), "350"])
        time.sleep(0.22)
        t0 = time.perf_counter()
        img = screencap_img()
        dt_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        rects = extract_inframe_secret_rects(img)
        st = analyze_secret_rects_coverage(img, rects)
        st["trial"] = i + 1
        st["capture_ms"] = dt_ms
        if i in (0, 1):
            img.save(SHOT_DIR / f"ungated_{i+1:02d}.png")
        ungated.append(st)
        time.sleep(0.35)

    time.sleep(0.8)
    # Phase B: SDK-Bridge Scroll-Quiescence Gated Capture (n=20)
    b_res = run_quiescence_trials(min_wait_s=0.85, trials=20, save_samples=True)
    gated = b_res["trials_detail"]
    gate_waits = [x["gate_wait_ms"] for x in gated]

    adb("shell", "am", "broadcast", "-a", "com.secrethandle.b3.BENCH_SCROLL_DUMP")

    ungated_exp = sum(1 for x in ungated if x["any_secret_exposed"])
    gated_exp = sum(1 for x in gated if x["any_secret_exposed"])
    out = {
        "experiment": "scroll_quiescence_capture_gate_a52s",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device": "SM-A528B",
        "sdk": 34,
        "trials_per_condition": 20,
        "mean_quiescence_gate_ms": round(sum(gate_waits) / max(1, len(gate_waits)), 2),
        "baseline_static": base_stats,
        "ungated_mid_scroll": {
            "exposed_count": ungated_exp,
            "exposed_rate": round(ungated_exp / 20.0, 4),
            "mean_min_secret_mask_cov_pct": round(sum(x["min_secret_mask_cov_pct"] for x in ungated) / 20.0, 2),
            "trials": ungated,
        },
        "sdk_quiescence_gated": {
            "exposed_count": gated_exp,
            "exposed_rate": round(gated_exp / 20.0, 4),
            "mean_min_secret_mask_cov_pct": round(sum(x["min_secret_mask_cov_pct"] for x in gated) / 20.0, 2),
            "trials": gated,
        },
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"UNGATED: {ungated_exp}/20 exposed (mean min secret cov={out['ungated_mid_scroll']['mean_min_secret_mask_cov_pct']}%)")
    print(f"GATED  : {gated_exp}/20 exposed (mean min secret cov={out['sdk_quiescence_gated']['mean_min_secret_mask_cov_pct']}%, gate={out['mean_quiescence_gate_ms']}ms)")


if __name__ == "__main__":
    main()
