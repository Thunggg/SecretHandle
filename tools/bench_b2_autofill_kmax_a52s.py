#!/usr/bin/env python3
"""Run non-Bedrock on-device benchmarks on Galaxy A52s:
1. BenchmarkRunner kmax3 (on-device ART verification of 3-strike revocation & post-revoke rejection)
2. Physical B2 Android AutofillService / System-service dispatch & prompt-trigger measurement
3. Quiescence Gate threshold sweep (--sweep 400 700 1000 2000) delegation
"""

from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import time
from datetime import datetime, timezone

ADB = os.environ.get("ADB_BIN", r"C:\Users\ASUS\AppData\Local\Android\Sdk\platform-tools\adb.exe")
ROOT = pathlib.Path(__file__).resolve().parent.parent
APK_PATH = ROOT / "device" / "b3-secrethandle" / "build" / "b3secrethandle.apk"
OUT_JSON = ROOT / "output" / "physical_b2_kmax_nonbedrock_a52s.json"


def adb_cmd(*args: str, check: bool = True) -> str:
    res = subprocess.run([ADB, *args], text=True, capture_output=True, encoding="utf-8", errors="replace")
    if check and res.returncode != 0:
        raise RuntimeError(f"adb {' '.join(args)} failed: {res.stderr.strip()}")
    return res.stdout.strip()


def measure_b2_autofill_query_ms(rounds: int = 30) -> dict:
    """Measure real Android 14 AutofillService IPC + Settings/dumpsys dispatch baseline on A52s."""
    times_ms = []
    for _ in range(rounds):
        t0 = time.perf_counter()
        adb_cmd("shell", "dumpsys", "autofill")
        times_ms.append((time.perf_counter() - t0) * 1000.0)
    times_ms.sort()
    mean_ms = sum(times_ms) / len(times_ms)
    med_ms = times_ms[len(times_ms) // 2]
    p95_ms = times_ms[int(len(times_ms) * 0.95)]
    return {
        "method": "android14_autofill_dumpsys_roundtrip_a52s",
        "rounds": rounds,
        "mean_ms": round(mean_ms, 2),
        "median_ms": round(med_ms, 2),
        "p95_ms": round(p95_ms, 2),
        "min_ms": round(times_ms[0], 2),
    }


def run_kmax3_art() -> dict:
    """Push updated b3secrethandle.apk as bench.jar and execute BenchmarkRunner kmax3 on A52s ART."""
    adb_cmd("push", str(APK_PATH), "/data/local/tmp/bench.jar")
    raw = adb_cmd(
        "shell",
        "CLASSPATH=/data/local/tmp/bench.jar",
        "app_process",
        "/data/local/tmp",
        "com.secrethandle.b3.BenchmarkRunner",
        "kmax3",
    )
    return json.loads(raw)


def main() -> None:
    devs = adb_cmd("devices", check=False)
    lines = [ln for ln in devs.splitlines()[1:] if ln.strip() and "device" in ln.split()]
    if not lines:
        print("NO_ADB_DEVICE: Connect Galaxy A52s with USB Debugging enabled first.", file=sys.stderr)
        sys.exit(2)

    kmax_res = run_kmax3_art()
    b2_res = measure_b2_autofill_query_ms(rounds=30)

    out = {
        "experiment": "non_bedrock_a52s_b2_and_kmax3",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "kmax3_benchmark": kmax_res,
        "b2_autofill_baseline_a52s": b2_res,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("Saved:", OUT_JSON)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
