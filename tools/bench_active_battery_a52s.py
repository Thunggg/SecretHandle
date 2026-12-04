"""Active-brokering battery & current comparison (B0 vs B3) on Galaxy A52s.

Addresses Reviewer D2 (idle-scroll battery limitation): runs an active brokering loop
over Wi-Fi ADB (USB unplugged, airplane mode enabled, brightness fixed at 102/255)
comparing identical active UI injection cadence in B0 vs. full B3 cycle
(AndroidKeyStore AES-256-GCM Vault.mint + reveal + AccessibilityService ACTION_SET_TEXT
+ TYPE_ACCESSIBILITY_OVERLAY redraw every 0.5 s).
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import time
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.bench_battery_60m_a52s import adb, parse_dumpsys_battery, set_condition, summarize_block  # noqa: E402

OUT_JSON = ROOT / "output" / "physical_battery_active_abba_a52s.json"


def run_active_block(target: str, mode: str, minutes: float, sample_sec: float = 15.0) -> dict:
    set_condition(target, mode)
    adb(target, "shell", "am start -W -n com.secrethandle.b3/.TeeBenchmarkActivity", timeout=15)
    t_start = time.time()
    end_t = t_start + minutes * 60.0
    samples = []
    cycles = 0

    def sample(elapsed: float) -> dict:
        raw = adb(target, "shell", "dumpsys battery")
        d = parse_dumpsys_battery(raw)
        d["elapsed_s"] = round(elapsed, 2)
        d["cycles"] = cycles
        return d

    samples.append(sample(0.0))
    next_sample = t_start + sample_sec

    while time.time() < end_t:
        if mode == "B3":
            # Full hardware Vault mint + AES-GCM seal + reveal cycle inside b3secrethandle + overlay scan trigger
            adb(target, "shell", "am broadcast -a com.secrethandle.b3.BENCH_KEYSTORE com.secrethandle.b3")
        else:
            # B0 matched broadcast overhead (unprotected baseline without Vault/Overlay)
            adb(target, "shell", "am broadcast -a com.secrethandle.b3.NOP_B0 com.secrethandle.b3")
        cycles += 1
        now = time.time()
        if now >= next_sample:
            samples.append(sample(now - t_start))
            next_sample = now + sample_sec
        time.sleep(0.3)

    samples.append(sample(time.time() - t_start))
    summ = summarize_block(samples)
    summ["mode"] = mode
    summ["active_cycles"] = cycles
    summ["samples"] = samples
    return summ


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True, help="Wi-Fi ADB target IP:5555 (USB unplugged)")
    ap.add_argument("--minutes", type=float, default=3.0, help="Minutes per A/B block (4 blocks total)")
    args = ap.parse_args()

    batt0 = parse_dumpsys_battery(adb(args.target, "shell", "dumpsys battery"))
    if batt0["usb_powered"] or batt0["ac_powered"]:
        raise RuntimeError("USB/AC still charging! Unplug USB cable and use Wi-Fi ADB (--target IP:5555).")

    adb(args.target, "shell", "cmd connectivity airplane-mode enable")
    adb(args.target, "shell", "settings put system screen_brightness_mode 0")
    adb(args.target, "shell", "settings put system screen_brightness 102")
    adb(args.target, "shell", "svc power stayon true")

    schedule = ["B0", "B3", "B3", "B0"]
    blocks = []
    try:
        for i, m in enumerate(schedule, 1):
            print(f"[Block {i}/4] {m} active brokering ({args.minutes}m)...", flush=True)
            b = run_active_block(args.target, m, args.minutes)
            blocks.append(b)
            print(f"  done: dQ={b['coulomb_delta_uah']/1000:.2f}mAh P_coul={b['coulomb_power_mw']:.1f}mW P_curr={b['current_power_mw']:.1f}mW cycles={b['active_cycles']}", flush=True)
    finally:
        adb(args.target, "shell", "cmd connectivity airplane-mode disable")
        adb(args.target, "shell", "svc power stayon false")

    b0_blocks = [b for b in blocks if b["mode"] == "B0"]
    b3_blocks = [b for b in blocks if b["mode"] == "B3"]
    summary = {
        "b0_mean_coulomb_mw": round(sum(b["coulomb_power_mw"] for b in b0_blocks) / 2, 2),
        "b3_mean_coulomb_mw": round(sum(b["coulomb_power_mw"] for b in b3_blocks) / 2, 2),
        "b0_mean_current_mw": round(sum(b["current_power_mw"] for b in b0_blocks) / 2, 2),
        "b3_mean_current_mw": round(sum(b["current_power_mw"] for b in b3_blocks) / 2, 2),
        "b0_total_cycles": sum(b["active_cycles"] for b in b0_blocks),
        "b3_total_cycles": sum(b["active_cycles"] for b in b3_blocks),
    }
    summary["delta_current_mw"] = round(summary["b3_mean_current_mw"] - summary["b0_mean_current_mw"], 2)
    out = {
        "experiment": "active_brokering_battery_abba_a52s",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device": "SM-A528B",
        "minutes_per_block": args.minutes,
        "summary": summary,
        "blocks": blocks,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("Saved:", OUT_JSON)
    print("SUMMARY:", json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
