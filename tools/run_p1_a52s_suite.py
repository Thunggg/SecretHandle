#!/usr/bin/env python3
"""Run P1.1, P1.2, and P1.3 hardware benchmarks on connected Galaxy A52s."""

import json
import pathlib
import re
import subprocess
import sys
import time

ADB = r"C:\Users\ASUS\AppData\Local\Android\Sdk\platform-tools\adb.exe"
SER = "R5CT12BJG5Y"


def adb(*args: str) -> str:
    return subprocess.check_output([ADB, "-s", SER, *args], text=True, encoding="utf-8", errors="replace")


def capture_dispatch_and_scroll() -> None:
    adb("shell", "settings", "put", "secure", "enabled_accessibility_services",
        "com.secrethandle.b3/.RedactionAccessibilityService")
    adb("shell", "settings", "put", "secure", "accessibility_enabled", "1")
    time.sleep(1.0)
    adb("shell", "logcat", "-c")
    adb("shell", "am", "start", "-n", "com.secrethandle.b0agent/.TargetBenchActivity")
    time.sleep(2.5)

    adb("shell", "am", "broadcast", "-a", "com.secrethandle.b3.BENCH_DISPATCH")
    time.sleep(3.5)

    adb("shell", "am", "broadcast", "-a", "com.secrethandle.b3.BENCH_SCROLL_RESET")
    for _ in range(6):
        adb("shell", "input", "swipe", "540", "1650", "540", "750", "200")
        time.sleep(0.35)
    for _ in range(6):
        adb("shell", "input", "swipe", "540", "750", "540", "1650", "200")
        time.sleep(0.35)
    time.sleep(1.0)
    adb("shell", "am", "broadcast", "-a", "com.secrethandle.b3.BENCH_SCROLL_DUMP")
    time.sleep(1.0)

    logs = adb("shell", "logcat", "-d", "-s", "SHRedact")
    m_disp = re.findall(r"BENCH_DISPATCH_JSON:(\{.*\})", logs)
    if m_disp:
        d = json.loads(m_disp[-1])
        pathlib.Path("output/physical_cross_process_dispatch.json").write_text(
            json.dumps(d, indent=2), encoding="utf-8"
        )
        print("DISPATCH:", json.dumps(d))

    m_scr = re.findall(r"BENCH_SCROLL_JSON:(\{.*\})", logs)
    if m_scr:
        s = json.loads(m_scr[-1])
        pathlib.Path("output/physical_scroll_tracking.json").write_text(
            json.dumps(s, indent=2), encoding="utf-8"
        )
        print("SCROLL:", json.dumps(s))


APPS = [
    ("Settings", "com.android.settings", "settings_swipe"),
    ("Clock", "com.sec.android.app.clockpackage", "swipe"),
    ("Notes", "com.samsung.android.app.notes", "swipe"),
    ("Calendar", "com.samsung.android.calendar", "swipe_lr"),
    ("Gallery", "com.sec.android.gallery3d", "swipe"),
    ("Calculator", "com.sec.android.app.popupcalculator", "calc_tap"),
    ("Camera", "com.sec.android.app.camera", "tap"),
    ("Messages", "com.google.android.apps.messaging", "swipe"),
    ("Contacts", "com.samsung.android.app.contacts", "swipe"),
    ("Chrome", "com.android.chrome", "swipe"),
]


def run_gfx_pass(cond_name: str, enable_b3: bool) -> dict:
    if enable_b3:
        adb("shell", "settings", "put", "secure", "enabled_accessibility_services",
            "com.secrethandle.b3/.RedactionAccessibilityService")
        adb("shell", "settings", "put", "secure", "accessibility_enabled", "1")
    else:
        adb("shell", "settings", "put", "secure", "accessibility_enabled", "0")
    time.sleep(1.2)

    res = {}
    for name, pkg, mode in APPS:
        if mode == "settings_swipe":
            adb("shell", "am", "start", "-a", "android.settings.SETTINGS")
        else:
            adb("shell", "monkey", "-p", pkg, "-c", "android.intent.category.LAUNCHER", "1")
        time.sleep(1.5)
        adb("shell", "dumpsys", "gfxinfo", pkg, "reset")
        if mode == "calc_tap":
            for x, y in [(200, 1500), (450, 1500), (700, 1500), (200, 1700),
                         (450, 1700), (700, 1700), (900, 1700), (900, 1900)]:
                adb("shell", "input", "tap", str(x), str(y))
                time.sleep(0.25)
        else:
            for _ in range(5):
                if mode in ("swipe", "settings_swipe"):
                    adb("shell", "input", "swipe", "540", "1600", "540", "700", "250")
                elif mode == "swipe_lr":
                    adb("shell", "input", "swipe", "900", "1000", "150", "1000", "250")
                else:
                    adb("shell", "input", "tap", "540", "1200")
                time.sleep(0.35)
        time.sleep(0.5)
        gfx = adb("shell", "dumpsys", "gfxinfo", pkg)
        tot = re.search(r"Total frames rendered:\s*(\d+)", gfx)
        jank = re.search(r"Janky frames:\s*(\d+)\s*\(([\d.]+)%\)", gfx)
        p50 = re.search(r"50th percentile:\s*(\d+)ms", gfx)
        p90 = re.search(r"90th percentile:\s*(\d+)ms", gfx)
        p95 = re.search(r"95th percentile:\s*(\d+)ms", gfx)
        p99 = re.search(r"99th percentile:\s*(\d+)ms", gfx)
        entry = {
            "package": pkg,
            "total_frames": int(tot.group(1)) if tot else 0,
            "janky_frames": int(jank.group(1)) if jank else 0,
            "jank_rate_pct": float(jank.group(2)) if jank else 0.0,
            "p50_ms": int(p50.group(1)) if p50 else None,
            "p90_ms": int(p90.group(1)) if p90 else None,
            "p95_ms": int(p95.group(1)) if p95 else None,
            "p99_ms": int(p99.group(1)) if p99 else None,
        }
        res[name] = entry
        print(
            f"[{cond_name}] {name}: frames={entry['total_frames']} "
            f"p50={entry['p50_ms']} p90={entry['p90_ms']} "
            f"p95={entry['p95_ms']} p99={entry['p99_ms']} jank={entry['jank_rate_pct']}%"
        )
    return res


def _set_b3(enable_b3: bool) -> None:
    if enable_b3:
        adb("shell", "settings", "put", "secure", "accessibility_enabled", "0")
        adb("shell", "settings", "put", "secure", "enabled_accessibility_services",
            "com.secrethandle.b3/.RedactionAccessibilityService")
        adb("shell", "settings", "put", "secure", "accessibility_enabled", "1")
        for _ in range(8):
            time.sleep(0.5)
            p = subprocess.run([ADB, "-s", SER, "shell", "pidof", "com.secrethandle.b3"],
                               capture_output=True, text=True)
            if p.returncode == 0 and p.stdout.strip():
                return
        raise RuntimeError("com.secrethandle.b3 failed to bind during B3 pass")
    else:
        adb("shell", "settings", "put", "secure", "accessibility_enabled", "0")
        time.sleep(1.0)


def _launch(pkg: str, mode: str) -> None:
    if mode == "settings_swipe":
        adb("shell", "am", "start", "-a", "android.settings.SETTINGS")
    else:
        adb("shell", "monkey", "-p", pkg, "-c", "android.intent.category.LAUNCHER", "1")
    time.sleep(1.5)


def _workload(mode: str, rounds: int = 3) -> None:
    if mode == "calc_tap":
        for x, y in [(200, 1500), (450, 1500), (700, 1500), (200, 1700),
                     (450, 1700), (700, 1700), (900, 1700), (900, 1900)]:
            adb("shell", "input", "tap", str(x), str(y))
            time.sleep(0.25)
    elif mode in ("swipe", "settings_swipe"):
        for _ in range(rounds):
            adb("shell", "input", "swipe", "540", "1600", "540", "700", "250")
            time.sleep(0.35)
        for _ in range(rounds):
            adb("shell", "input", "swipe", "540", "700", "540", "1600", "250")
            time.sleep(0.35)
    elif mode == "swipe_lr":
        for _ in range(rounds):
            adb("shell", "input", "swipe", "900", "1000", "150", "1000", "250")
            time.sleep(0.35)
        for _ in range(rounds):
            adb("shell", "input", "swipe", "150", "1000", "900", "1000", "250")
            time.sleep(0.35)
    else:
        for _ in range(rounds * 2):
            adb("shell", "input", "tap", "540", "1200")
            time.sleep(0.35)


def _parse_gfx(pkg: str) -> dict:
    gfx = adb("shell", "dumpsys", "gfxinfo", pkg)
    tot = re.search(r"Total frames rendered:\s*(\d+)", gfx)
    jank = re.search(r"Janky frames:\s*(\d+)\s*\(([\d.]+)%\)", gfx)
    p50 = re.search(r"50th percentile:\s*(\d+)ms", gfx)
    p90 = re.search(r"90th percentile:\s*(\d+)ms", gfx)
    p95 = re.search(r"95th percentile:\s*(\d+)ms", gfx)
    p99 = re.search(r"99th percentile:\s*(\d+)ms", gfx)
    return {
        "package": pkg,
        "total_frames": int(tot.group(1)) if tot else 0,
        "janky_frames": int(jank.group(1)) if jank else 0,
        "jank_rate_pct": float(jank.group(2)) if jank else 0.0,
        "p50_ms": int(p50.group(1)) if p50 else None,
        "p90_ms": int(p90.group(1)) if p90 else None,
        "p95_ms": int(p95.group(1)) if p95 else None,
        "p99_ms": int(p99.group(1)) if p99 else None,
    }


def run_warm_interleaved_rq6() -> None:
    b0, b3, order_log = {}, {}, {}
    for idx, (name, pkg, mode) in enumerate(APPS):
        _set_b3(idx % 2 == 0)
        _launch(pkg, mode)
        # Warm-up pass (not recorded)
        _workload(mode, rounds=2)
        time.sleep(0.4)

        pair = [("B3", True), ("B0", False)] if idx % 2 == 0 else [("B0", False), ("B3", True)]
        order_log[name] = [c[0] for c in pair]
        for cond_name, en in pair:
            _set_b3(en)
            _launch(pkg, mode)
            adb("shell", "dumpsys", "gfxinfo", pkg, "reset")
            _workload(mode, rounds=3)
            time.sleep(0.5)
            entry = _parse_gfx(pkg)
            (b3 if en else b0)[name] = entry
            print(
                f"[WARM {cond_name} ({idx%2})] {name}: frames={entry['total_frames']} "
                f"p50={entry['p50_ms']} p90={entry['p90_ms']} "
                f"p95={entry['p95_ms']} p99={entry['p99_ms']} jank={entry['jank_rate_pct']}%"
            )

    _set_b3(True)
    pid = adb("shell", "pidof", "com.secrethandle.b3").strip()
    print("B3 PID:", pid)
    _launch("com.google.android.apps.messaging", "swipe")
    top_proc = subprocess.Popen(
        [ADB, "-s", SER, "shell", f"top -b -n 8 -d 1 -p {pid}"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace"
    )
    _workload("swipe", rounds=3)
    top_out, _ = top_proc.communicate(timeout=30)
    cpuinfo = adb("shell", "dumpsys", "cpuinfo")
    b3_cpu = [line for line in cpuinfo.splitlines() if "secrethandle" in line.lower()]
    print("=== top -p ===\n" + top_out)
    print("=== dumpsys cpuinfo ===\n" + "\n".join(b3_cpu))

    out = {
        "device": "SM-A528B",
        "sdk": 34,
        "methodology": "warm-cache per-app interleaved B3/B0 with symmetric scroll",
        "order": order_log,
        "b0": b0,
        "b3": b3,
        "pid": pid,
        "top_per_pid": top_out,
        "dumpsys_cpuinfo_b3": b3_cpu,
    }
    pathlib.Path("output/physical_rq6_10apps_a52s.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8"
    )


def main() -> None:
    if "--warm-rq6" in sys.argv[1:]:
        run_warm_interleaved_rq6()
        return
    capture_dispatch_and_scroll()
    b0 = run_gfx_pass("B0", False)
    b3 = run_gfx_pass("B3", True)

    pid = adb("shell", "pidof", "com.secrethandle.b3").strip()
    print("B3 PID:", pid)
    adb("shell", "monkey", "-p", "com.google.android.apps.messaging", "-c",
        "android.intent.category.LAUNCHER", "1")
    time.sleep(1.0)
    top_proc = subprocess.Popen(
        [ADB, "-s", SER, "shell", f"top -b -n 8 -d 1 -p {pid}"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace"
    )
    for _ in range(6):
        adb("shell", "input", "swipe", "540", "1600", "540", "700", "250")
        time.sleep(0.5)
    top_out, _ = top_proc.communicate(timeout=30)
    cpuinfo = adb("shell", "dumpsys", "cpuinfo")
    b3_cpu = [line for line in cpuinfo.splitlines() if "secrethandle" in line.lower()]
    print("=== top -p ===\n" + top_out)
    print("=== dumpsys cpuinfo ===\n" + "\n".join(b3_cpu))

    out = {
        "device": "SM-A528B",
        "sdk": 34,
        "b0": b0,
        "b3": b3,
        "pid": pid,
        "top_per_pid": top_out,
        "dumpsys_cpuinfo_b3": b3_cpu,
    }
    pathlib.Path("output/physical_rq6_10apps_a52s.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
