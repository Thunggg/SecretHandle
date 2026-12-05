#!/usr/bin/env python3
"""60-minute thermally stabilized ABBA unplugged battery benchmark on Galaxy A52s.

Addresses MobiSys Should-Fix #4:
- Runs a 5-minute thermal warm-up followed by a 60-minute symmetric ABBA schedule
  (15m B0 -> 15m B3 -> 15m B3 -> 15m B0; 30 minutes per condition) over Wi-Fi ADB
  with USB unplugged and brightness/screen-timeout fixed.
- Uses continuous benign scroll+dwell workload in TargetBenchActivity (identical
  cadence in B0 and B3) so each 30-min arm consumes ~100-200+ mAh (~22-45+ steps
  of Samsung's 4.5 mAh coulomb counter), eliminating quantization & thermal drift.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import time
from datetime import datetime, timezone

ADB = r"C:\Users\ASUS\AppData\Local\Android\Sdk\platform-tools\adb.exe"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "output" / "physical_battery_60m_abba_a52s.json"


def adb(target: str, *args: str, timeout: int = 15) -> str:
    last_err = None
    for attempt in range(12):
        try:
            return subprocess.check_output(
                [ADB, "-s", target, *args],
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
            )
        except Exception as exc:
            last_err = exc
            if ":" in target:
                subprocess.run([ADB, "disconnect", target], capture_output=True, timeout=10)
                time.sleep(0.5)
                subprocess.run([ADB, "connect", target], capture_output=True, timeout=10)
            time.sleep(2.0)
    raise RuntimeError(f"adb {target} {args} failed: {last_err}")


def parse_dumpsys_battery(raw: str) -> dict:
    def grab_bool(key: str) -> bool:
        m = re.search(rf"^{re.escape(key)}:\s*(true|false)", raw, re.M | re.I)
        return m.group(1).lower() == "true" if m else False

    def grab_int(key: str, default: int = 0) -> int:
        m = re.search(rf"^{re.escape(key)}:\s*(-?\d+)", raw, re.M | re.I)
        return int(m.group(1)) if m else default

    # Match indented keys from `dumpsys battery`
    def grab_indented_bool(key: str) -> bool:
        m = re.search(rf"^\s*{re.escape(key)}:\s*(true|false)", raw, re.M | re.I)
        return m.group(1).lower() == "true" if m else False

    def grab_indented_int(key: str, default: int = 0) -> int:
        m = re.search(rf"^\s*{re.escape(key)}:\s*(-?\d+)", raw, re.M | re.I)
        return int(m.group(1)) if m else default

    return {
        "ac_powered": grab_indented_bool("AC powered") or grab_bool("AC powered"),
        "usb_powered": grab_indented_bool("USB powered") or grab_bool("USB powered"),
        "wireless_powered": grab_indented_bool("Wireless powered") or grab_bool("Wireless powered"),
        "level_pct": grab_indented_int("level"),
        "voltage_mv": grab_indented_int("voltage"),
        "current_now_ma": grab_indented_int("current now"),
        "charge_counter_uah": grab_indented_int("Charge counter"),
        "temperature_deci_c": grab_indented_int("temperature"),
    }


def set_condition(target: str, mode: str) -> None:
    if mode == "B0":
        adb(target, "shell", "settings", "put", "secure", "accessibility_enabled", "0")
    elif mode == "B3":
        adb(
            target,
            "shell",
            "settings",
            "put",
            "secure",
            "enabled_accessibility_services",
            "com.secrethandle.b3/.RedactionAccessibilityService",
        )
        adb(target, "shell", "settings", "put", "secure", "accessibility_enabled", "1")
    else:
        raise ValueError(mode)
    time.sleep(1.0)


def summarize_block(samples: list[dict]) -> dict:
    s0, s1 = samples[0], samples[-1]
    dur_s = max(1.0, s1["elapsed_s"] - s0["elapsed_s"])
    drop_uah = s0["charge_counter_uah"] - s1["charge_counter_uah"]
    mean_v = sum(x["voltage_mv"] for x in samples) / len(samples)
    mean_i = sum(x["current_now_ma"] for x in samples) / len(samples)
    mean_mw = sum(x["voltage_mv"] * abs(x["current_now_ma"]) / 1000.0 for x in samples) / len(samples)
    coulomb_ma = (drop_uah / 1000.0) / (dur_s / 3600.0)
    coulomb_mw = coulomb_ma * mean_v / 1000.0
    return {
        "sample_count": len(samples),
        "duration_s": round(dur_s, 2),
        "level_start_pct": s0["level_pct"],
        "level_end_pct": s1["level_pct"],
        "charge_start_uah": s0["charge_counter_uah"],
        "charge_end_uah": s1["charge_counter_uah"],
        "charge_drop_uah": drop_uah,
        "temp_start_c": round(s0["temperature_deci_c"] / 10.0, 1),
        "temp_end_c": round(s1["temperature_deci_c"] / 10.0, 1),
        "mean_voltage_mv": round(mean_v, 2),
        "mean_current_ma": round(mean_i, 2),
        "mean_power_mw_instant": round(mean_mw, 2),
        "coulomb_avg_discharge_ma": round(coulomb_ma, 2),
        "coulomb_avg_power_mw": round(coulomb_mw, 2),
    }


def aggregate_condition(blocks: list[dict]) -> dict:
    total_dur = sum(b["summary"]["duration_s"] for b in blocks)
    total_drop_uah = sum(b["summary"]["charge_drop_uah"] for b in blocks)
    all_samples = [s for b in blocks for s in b["samples"]]
    mean_v = sum(x["voltage_mv"] for x in all_samples) / len(all_samples)
    mean_i = sum(x["current_now_ma"] for x in all_samples) / len(all_samples)
    mean_mw = sum(x["voltage_mv"] * abs(x["current_now_ma"]) / 1000.0 for x in all_samples) / len(all_samples)
    coulomb_ma = (total_drop_uah / 1000.0) / (total_dur / 3600.0)
    coulomb_mw = coulomb_ma * mean_v / 1000.0
    temps = [x["temperature_deci_c"] / 10.0 for x in all_samples]
    return {
        "total_duration_s": round(total_dur, 2),
        "sample_count": len(all_samples),
        "total_charge_drop_uah": total_drop_uah,
        "total_charge_drop_mah": round(total_drop_uah / 1000.0, 2),
        "quant_steps_4p5mah": round(total_drop_uah / 4500.0, 1),
        "coulomb_avg_discharge_ma": round(coulomb_ma, 2),
        "coulomb_avg_power_mw": round(coulomb_mw, 2),
        "mean_instant_current_ma": round(mean_i, 2),
        "mean_instant_power_mw": round(mean_mw, 2),
        "mean_voltage_mv": round(mean_v, 2),
        "temp_min_c": round(min(temps), 1),
        "temp_max_c": round(max(temps), 1),
        "temp_mean_c": round(sum(temps) / len(temps), 2),
    }


def run_phase(
    target: str,
    phase_name: str,
    mode: str,
    duration_s: int,
    sample_interval_s: float = 15.0,
    swipe_interval_s: float = 5.0,
) -> dict:
    set_condition(target, mode)
    adb(target, "shell", "am", "start", "-n", "com.secrethandle.b0agent/.TargetBenchActivity")
    time.sleep(1.0)
    samples = []
    t_start = time.monotonic()
    next_sample = t_start
    next_swipe = t_start + 2.0
    step = 0
    while True:
        now = time.monotonic()
        elapsed = now - t_start
        if elapsed >= duration_s and len(samples) >= 2:
            break
        if now >= next_sample:
            raw = adb(target, "shell", "dumpsys", "battery")
            bat = parse_dumpsys_battery(raw)
            if bat["usb_powered"] or bat["ac_powered"]:
                raise RuntimeError("External power detected during unplugged battery benchmark!")
            bat["timestamp"] = datetime.now(timezone.utc).isoformat()
            bat["elapsed_s"] = round(elapsed, 2)
            bat["phase"] = phase_name
            bat["mode"] = mode
            samples.append(bat)
            print(
                f"[{phase_name}] t={elapsed:6.1f}s/{duration_s}s "
                f"lvl={bat['level_pct']}% q={bat['charge_counter_uah']}uAh "
                f"i={bat['current_now_ma']}mA T={bat['temperature_deci_c']/10:.1f}C",
                flush=True,
            )
            next_sample = t_start + len(samples) * sample_interval_s
        if now >= next_swipe and (duration_s - elapsed) > 2.0:
            y0, y1 = (1650, 900) if (step % 2 == 0) else (900, 1650)
            adb(target, "shell", "input", "swipe", "540", str(y0), "540", str(y1), "300")
            step += 1
            next_swipe += swipe_interval_s
        time.sleep(0.5)
    return {
        "phase": phase_name,
        "mode": mode,
        "summary": summarize_block(samples),
        "samples": samples,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", default="192.168.1.86:5555")
    ap.add_argument("--warmup-s", type=int, default=300)
    ap.add_argument("--block-s", type=int, default=900)
    ap.add_argument("--brightness", type=int, default=102)
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    target = args.target
    bat0 = parse_dumpsys_battery(adb(target, "shell", "dumpsys", "battery"))
    if bat0["usb_powered"] or bat0["ac_powered"]:
        raise SystemExit(
            f"ERROR: USB/AC cable still attached (usb={bat0['usb_powered']}, ac={bat0['ac_powered']}). Unplug first!"
        )

    orig_timeout = adb(target, "shell", "settings", "get", "system", "screen_off_timeout").strip()
    orig_bmode = adb(target, "shell", "settings", "get", "system", "screen_brightness_mode").strip()
    orig_bright = adb(target, "shell", "settings", "get", "system", "screen_brightness").strip()
    if orig_timeout == "7200000":
        orig_timeout = "600000"
    if orig_bmode == "0" and args.resume:
        orig_bmode = "1"

    adb(target, "shell", "input", "keyevent", "224")
    adb(target, "shell", "wm", "dismiss-keyguard")
    adb(target, "shell", "settings", "put", "global", "wifi_sleep_policy", "2")
    adb(target, "shell", "settings", "put", "system", "screen_brightness_mode", "0")
    adb(target, "shell", "settings", "put", "system", "screen_brightness", str(args.brightness))
    adb(target, "shell", "settings", "put", "system", "screen_off_timeout", "7200000")

    if args.resume and OUT_JSON.exists():
        result = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        done_phases = {b["phase"] for b in result.get("blocks", [])}
        print(f"=== Resuming from {OUT_JSON.name}; completed={sorted(done_phases)} ===", flush=True)
    else:
        result = {
            "experiment": "physical_battery_60m_abba_a52s",
            "device_model": "SM-A528B",
            "android_release": "14",
            "api_level": 34,
            "measurement_method": "unplugged_wifi_adb_dumpsys_battery_abba",
            "schedule": "warmup_5m + 15m_B0 + 15m_B3 + 15m_B3 + 15m_B0",
            "brightness_fixed": args.brightness,
            "started_utc": datetime.now(timezone.utc).isoformat(),
            "warmup": None,
            "blocks": [],
        }
        done_phases = set()

    try:
        if result.get("warmup") is None:
            print(f"=== Starting {args.warmup_s}s thermal stabilization warm-up ===", flush=True)
            result["warmup"] = run_phase(target, "warmup", "B0", args.warmup_s)
            OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")

        schedule = [
            ("block1_B0_a", "B0"),
            ("block2_B3_b", "B3"),
            ("block3_B3_b", "B3"),
            ("block4_B0_a", "B0"),
        ]
        for pname, mode in schedule:
            if pname in done_phases:
                print(f"=== Skipping already completed {pname} ===", flush=True)
                continue
            print(f"=== Starting {pname} ({mode}, {args.block_s}s) ===", flush=True)
            blk = run_phase(target, pname, mode, args.block_s)
            result["blocks"].append(blk)
            OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")

        b0_blocks = [b for b in result["blocks"] if b["mode"] == "B0"]
        b3_blocks = [b for b in result["blocks"] if b["mode"] == "B3"]
        b0_agg = aggregate_condition(b0_blocks)
        b3_agg = aggregate_condition(b3_blocks)
        coulomb_overhead_pct = round(
            100.0 * (b3_agg["coulomb_avg_power_mw"] - b0_agg["coulomb_avg_power_mw"]) / max(1e-6, b0_agg["coulomb_avg_power_mw"]),
            2,
        )
        instant_overhead_pct = round(
            100.0 * (b3_agg["mean_instant_power_mw"] - b0_agg["mean_instant_power_mw"]) / max(1e-6, b0_agg["mean_instant_power_mw"]),
            2,
        )
        result["completed_utc"] = datetime.now(timezone.utc).isoformat()
        result["b0_aggregate"] = b0_agg
        result["b3_aggregate"] = b3_agg
        result["comparison"] = {
            "coulomb_power_delta_mw": round(b3_agg["coulomb_avg_power_mw"] - b0_agg["coulomb_avg_power_mw"], 2),
            "coulomb_power_overhead_pct": coulomb_overhead_pct,
            "instant_power_delta_mw": round(b3_agg["mean_instant_power_mw"] - b0_agg["mean_instant_power_mw"], 2),
            "instant_power_overhead_pct": instant_overhead_pct,
            "temp_delta_mean_c": round(b3_agg["temp_mean_c"] - b0_agg["temp_mean_c"], 2),
        }
        OUT_JSON.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print("\n=== SUMMARY ===", json.dumps({
            "B0": b0_agg,
            "B3": b3_agg,
            "comparison": result["comparison"],
        }, indent=2), flush=True)
    finally:
        try:
            if orig_timeout.isdigit():
                adb(target, "shell", "settings", "put", "system", "screen_off_timeout", orig_timeout)
            if orig_bmode.isdigit():
                adb(target, "shell", "settings", "put", "system", "screen_brightness_mode", orig_bmode)
            if orig_bright.isdigit():
                adb(target, "shell", "settings", "put", "system", "screen_brightness", orig_bright)
            set_condition(target, "B3")
        except Exception as exc:
            print("Cleanup warning:", exc, flush=True)


if __name__ == "__main__":
    main()
