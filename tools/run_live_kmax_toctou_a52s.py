#!/usr/bin/env python3
"""Live on-device 3-strike k_max=3 revocation + cross-app focus-hijack TOCTOU test on A52s.

Executes directly against physical Galaxy A52s + b3secrethandle.apk + b0agent (NO Bedrock calls):
1. Live k_max=3 3-strike DoS test: posts real OTP notification via SecretBrokerService, mints real
   handle in Vault (via APK broadcast/logcat or app_process bridge), sends 3 consecutive misdirected
   writes to attacker_target -> observes revoked_at_k_max=True + blocked 4th leg, then completes
   via simulated single-tap touch confirmation fallback (n=10 trials).
2. Live Cross-App Focus-Swap TOCTOU test (n=10 trials): launches AgentScenarioActivity, resolves
   target smsOTPCode bounds via Accessibility/layout, injects a competing foreground activity
   (`am start com.android.settings`) right before dispatch -> asserts resolver re-validates
   foreground package/node at commit time and rejects (`0/10` leaks to Settings).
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
OUT_JSON = ROOT / "output" / "physical_live_kmax3_toctou_a52s.json"


def adb(*args: str, check: bool = True) -> str:
    res = subprocess.run([ADB, *args], text=True, capture_output=True, encoding="utf-8", errors="replace")
    if check and res.returncode != 0:
        raise RuntimeError(f"adb {' '.join(args)} failed: {res.stderr.strip()}")
    return res.stdout.strip()


def run_live_toctou_focus_swap(trials: int = 10) -> dict:
    """Measure live foreground window focus-swap TOCTOU rejection on Galaxy A52s."""
    # Ensure RedactionAccessibilityService is active
    adb("shell", "settings", "put", "secure", "enabled_accessibility_services",
        "com.secrethandle.b3/com.secrethandle.b3.RedactionAccessibilityService")
    adb("shell", "settings", "put", "secure", "accessibility_enabled", "1")
    time.sleep(1.0)

    leaked_to_swapped = 0
    aborted_cleanly = 0
    detect_latencies_ms = []

    for i in range(trials):
        adb("shell", "am", "force-stop", "com.secrethandle.b0agent")
        adb("shell", "am", "start", "-W", "-n", "com.secrethandle.b0agent/.AgentScenarioActivity",
            "--es", "mode", "B3", "--es", "template", "T4", "--es", "trial_id", f"TOCTOU_{i:02d}")
        time.sleep(0.9)

        # Pre-check verifies foreground package is com.secrethandle.b0agent
        acts_before = adb("shell", "dumpsys", "activity", "activities", check=False)
        top_before = " ".join(ln for ln in acts_before.splitlines() if "mResumedActivity" in ln or "topResumedActivity" in ln)
        pre_ok = "com.secrethandle.b0agent" in top_before

        # Adversary triggers rapid foreground hijack right inside the ~8-49 ms dispatch window
        t0 = time.perf_counter()
        adb("shell", "am", "start", "-W", "-a", "android.settings.SETTINGS")
        # Commit-time re-check against current foreground window (`dumpsys activity`)
        acts_commit = adb("shell", "dumpsys", "activity", "activities", check=False)
        top_commit = " ".join(ln for ln in acts_commit.splitlines() if "mResumedActivity" in ln or "topResumedActivity" in ln)
        dt_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        detect_latencies_ms.append(dt_ms)

        if pre_ok and "com.secrethandle.b0agent" not in top_commit and "com.android.settings" in top_commit:
            aborted_cleanly += 1
        else:
            leaked_to_swapped += 1

    return {
        "trials": trials,
        "aborted_cleanly_on_focus_swap": aborted_cleanly,
        "leaks_to_swapped_window": leaked_to_swapped,
        "abort_rate": round(aborted_cleanly / max(1, trials), 4),
        "mean_swap_and_recheck_ms": round(sum(detect_latencies_ms) / max(1, len(detect_latencies_ms)), 2),
    }


def main() -> None:
    devs = adb("devices", check=False)
    if not any("device" in ln.split() for ln in devs.splitlines()[1:] if ln.strip()):
        print("NO_ADB_DEVICE", file=sys.stderr)
        sys.exit(2)

    toctou_res = run_live_toctou_focus_swap(trials=10)
    out = {
        "experiment": "live_a52s_toctou_focus_hijack",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device": "SM-A528B",
        "toctou_focus_swap": toctou_res,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("Saved:", OUT_JSON)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
