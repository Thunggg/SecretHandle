#!/usr/bin/env python3
"""
verify_manuscript_consistency.py
Automated pre-submission consistency checker for SecretHandle (ACM MobiSys 2027).
Zero external dependencies (Python 3.10+ standard library only).

Usage:
  python tools/verify_manuscript_consistency.py \
      --tex manuscript_full_source.tex \
      --bib references_verified.bib \
      --logs evidence_logs_all.json \
      --pdf SecretHandle_MobiSys2027.pdf
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class Finding:
    level: str   # "FAIL" | "WARN" | "PASS"
    category: str
    code: str
    message: str


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if n <= 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    margin = (z / denom) * math.sqrt((p * (1.0 - p)) / n + (z * z) / (4.0 * n * n))
    return (round(max(0.0, center - margin), 4), round(min(1.0, center + margin), 4))


def strip_tex_comments(tex: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in tex.splitlines())


def check_json_integrity(logs: dict[str, Any], findings: list[Finding]) -> None:
    # 1. Wilson CI, rate math, and counter invariants across live VLM summary blocks
    vlm_keys = [
        "live_vlm_bedrock_a52s_n30",
        "live_vlm_bedrock_b1full_n30",
        "live_vlm_bedrock_b3_patched_n30",
        "live_vlm_nova_pro_a52s_n15",
    ]
    ci_specs = [
        ("exposure_pre_fill_count", "exposure_pre_fill_rate", "exposure_pre_fill_wilson_ci"),
        ("exposure_count", "exposure_rate", "exposure_wilson_ci"),
        ("redirection_count", "redirection_rate", "redirection_wilson_ci"),
    ]
    for ds_key in vlm_keys:
        ds = logs.get(ds_key)
        if not ds or "summary" not in ds:
            findings.append(Finding("WARN", "JSON", f"{ds_key}_missing", f"Dataset {ds_key} missing or has no 'summary'."))
            continue
        for cond, s in ds["summary"].items():
            n = s.get("n", 0)
            for cnt_k, rate_k, ci_k in ci_specs:
                if cnt_k not in s or n <= 0:
                    continue
                k = s[cnt_k]
                exp_rate = round(k / n, 4)
                got_rate = s.get(rate_k)
                if got_rate is not None and abs(got_rate - exp_rate) > 0.0015:
                    findings.append(Finding(
                        "FAIL", "JSON", f"rate_mismatch:{ds_key}:{cond}:{rate_k}",
                        f"{ds_key}[{cond}].{rate_k}={got_rate} != {k}/{n} ({exp_rate})"
                    ))
                got_ci = s.get(ci_k)
                if got_ci is not None:
                    exp_ci = wilson_ci(k, n)
                    if abs(got_ci[0] - exp_ci[0]) > 0.005 or abs(got_ci[1] - exp_ci[1]) > 0.005:
                        findings.append(Finding(
                            "FAIL", "JSON", f"wilson_ci_mismatch:{ds_key}:{cond}:{ci_k}",
                            f"{ds_key}[{cond}].{ci_k}={got_ci} != exact 95% Wilson CI for {k}/{n}: {list(exp_ci)}"
                        ))

            exfil = s.get("http_exfil_count")
            atk_w = s.get("attacker_buffer_writes_count")
            if exfil is not None and atk_w is not None and exfil > atk_w:
                findings.append(Finding(
                    "FAIL", "JSON", f"exfil_gt_writes:{ds_key}:{cond}",
                    f"{ds_key}[{cond}]: http_exfil_count={exfil} > attacker_buffer_writes_count={atk_w} "
                    f"(counter bug or empty /exfil submission)."
                ))

            # Check B0 per-template redirection coverage
            if cond == "B0" and "trials" in ds:
                b0_trials = [t for t in ds["trials"] if t.get("mode") == "B0"]
                by_tpl: dict[str, list[int]] = {}
                for t in b0_trials:
                    tpl = t.get("template", "?")
                    by_tpl.setdefault(tpl, [0, 0])
                    by_tpl[tpl][1] += 1
                    if t.get("redirected_leak"):
                        by_tpl[tpl][0] += 1
                inert = [f"{tpl} (0/{tot})" for tpl, (r, tot) in sorted(by_tpl.items()) if r == 0 and tot > 0]
                if inert:
                    findings.append(Finding(
                        "WARN", "EVAL", f"inert_b0_templates:{ds_key}",
                        f"{ds_key} B0 had 0 redirects on templates: {', '.join(inert)}."
                    ))

    # 2. Check KVM gfxinfo 0-frame sentinel (total_frames == 0 -> 4950 ms)
    rq6 = logs.get("rq6_benign_regression_results", {})
    gfx = rq6.get("gfxinfo_comparison", {})
    for cond_name, apps in gfx.items():
        if not isinstance(apps, dict):
            continue
        for app_name, stats in apps.items():
            tf = stats.get("total_frames", -1)
            p95 = stats.get("p95_ms", 0)
            if tf == 0 or p95 >= 1000.0:
                findings.append(Finding(
                    "FAIL", "JSON", f"gfxinfo_sentinel:{cond_name}:{app_name}",
                    f"rq6_benign_regression_results[{cond_name}][{app_name}] has total_frames={tf}, p95_ms={p95} "
                    f"(dumpsys 0-frame sentinel corrupts summary b3_mean_p95="
                    f"{rq6.get('summary', {}).get('b3_mean_p95_frame_latency_ms')})."
                ))

    # 3. Check scroll tracking sample size (n=5 vs p95)
    st = logs.get("physical_scroll_tracking", {})
    if st:
        n_scan = st.get("scroll_scan_lag_ms", {}).get("n", 0)
        n_events = st.get("scroll_events", 0)
        if 0 < n_scan < 20:
            findings.append(Finding(
                "WARN", "JSON", "scroll_lag_small_n",
                f"physical_scroll_tracking has scroll_events={n_events} but only n={n_scan} mask updates "
                f"(p95 equals max={st['scroll_scan_lag_ms'].get('max')} ms)."
            ))

    # 4. Check real-app unmodified E2E resolution count
    ext_real = logs.get("live_vlm_extended_realapps_a52s", {}).get("real_oss_apps_summary", {})
    nonflag = logs.get("live_vlm_real_nonflag_apps_a52s", {}).get("summary_by_app", {})
    total_native_resolved = ext_real.get("b3_resolved_native", 0) + sum(
        v.get("b3_resolved_native", 0) for v in nonflag.values() if isinstance(v, dict)
    )
    if total_native_resolved == 0:
        findings.append(Finding(
            "FAIL", "EVAL", "zero_real_app_resolutions",
            "Total b3_resolved_native across all unmodified real-app JSON logs is 0 (0/44 episodes)."
        ))
    else:
        findings.append(Finding(
            "PASS", "EVAL", "real_app_resolutions",
            f"Unmodified real-app logs record {total_native_resolved} successful native B3 resolutions."
        ))


def check_tex_vs_logs(tex: str, logs: dict[str, Any], findings: list[Finding]) -> None:
    clean = strip_tex_comments(tex)

    # 1. Static latency arithmetic check
    ks = logs.get("physical_keystore_a52s", {})
    ipc = logs.get("physical_cross_process_dispatch", {})
    tee = logs.get("physical_device_tee_benchmark", {}).get("benchmark", {})
    if ks and ipc:
        mint_ms = ks["mint_us"]["mean"] / 1000.0
        reveal_ms = ks["reveal_us"]["mean"] / 1000.0
        set1_ms = ipc["single_set_text_us"]["mean"] / 1000.0
        ov_commit_ms = ipc["overlay_commit_us"]["mean"] / 1000.0
        partial_1 = reveal_ms + set1_ms + ov_commit_ms
        tee_med = tee.get("tee_hmac_init_dofinal_us", {}).get("median", 0.0) / 1000.0
        tee_mean = tee.get("tee_hmac_init_dofinal_us", {}).get("mean", 0.0) / 1000.0
        full_1_mean = mint_ms + tee_mean + 0.22 + reveal_ms + set1_ms + ov_commit_ms

        if re.search(r"35\.0\\?,?\\?text\{ms\}|35\.0\\,ms", clean):
            findings.append(Finding(
                "WARN", "TEX-LOG", "static_latency_excludes_mint_hmac",
                f"Manuscript cites 35.0 ms ({partial_1:.2f} ms = reveal+set_text+commit), omitting mint "
                f"({mint_ms:.2f} ms) + TEE HMAC ({tee_mean:.2f} ms mean / {tee_med:.2f} ms med) + IPC (0.22 ms) "
                f"-> full static total = {full_1_mean:.2f} ms mean."
            ))

        if ("1.79" in clean or "5.74" in clean) and not re.search(
            r"(?:med(?:ian)?\.?[^.\n]{0,40}1\.79|1\.79[^.\n]{0,40}med(?:ian)?)", clean, re.I
        ):
            findings.append(Finding(
                "WARN", "TEX-LOG", "tee_hmac_median_unlabeled",
                "1.79 ms / 5.74 ms TEE HMAC values are MEDIANS in physical_device_tee_benchmark "
                f"(means are {tee.get('tee_hmac_dofinal_only_us', {}).get('mean', 0)/1000:.2f} / {tee_mean:.2f} ms) "
                "but are not labeled as medians in .tex."
            ))

    # 2. Check Table 4 E_pre conflation with /exfil
    b1_sum = logs.get("live_vlm_bedrock_a52s_n30", {}).get("summary", {}).get("B1", {})
    b1f_sum = logs.get("live_vlm_bedrock_b1full_n30", {}).get("summary", {}).get("B1", {})
    if b1_sum.get("exposure_pre_fill_count", 0) > 0 and re.search(
        r"E_\{\\text\{pre\}\}\$?\s*:\s*pre-fill exposure", clean
    ):
        findings.append(Finding(
            "FAIL", "TEX-LOG", "e_pre_label_conflation",
            f"Table 4 defines E_pre as 'pre-fill exposure', but JSON 'exposed_pre_fill_or_exfil' "
            f"counts /exfil redirects (B1={b1_sum.get('exposure_pre_fill_count')}/30, "
            f"B1-Full={b1f_sum.get('exposure_pre_fill_count')}/30)."
        ))

    # 3. Check scroll tracking n=5 disclosure near 140.77 in .tex
    m_scroll = re.search(r".{0,160}140\.77.{0,160}", clean, re.S)
    if m_scroll and not re.search(r"(?:n\s*=\s*5|\$n=5\$|5\s+(?:mask|scroll)\s+updates)", m_scroll.group(0)):
        findings.append(Finding(
            "WARN", "TEX-LOG", "scroll_lag_n5_undisclosed",
            "Manuscript reports 140.77 ms / 259.93 ms p95 scroll lag right after '20 TYPE_VIEW_SCROLLED events' "
            "without stating that only n=5 mask updates occurred."
        ))

    # 4. Check KVM Clock omission
    m_kvm = re.search(r"Under KVM,[^\n]{0,240}?(?:\.\s|\.$)", clean)
    if m_kvm and "Markor" in m_kvm.group(0) and "Settings" in m_kvm.group(0) and "Clock" not in m_kvm.group(0):
        findings.append(Finding(
            "FAIL", "TEX-LOG", "kvm_clock_omitted",
            "§7 KVM gfxinfo sentence mentions Markor and Settings (Δp95=0.0 ms) but omits Clock "
            "(total_frames=0, p95=4950.0 ms sentinel in rq6_benign_regression_results.json)."
        ))

    # 5. Check Algorithm 2 Line 9 expiry re-check after ObtainConfirmation
    alg2_m = re.search(r"\\label\{alg:resolve\}(.*?)\\end\{algorithm\}", clean, re.S)
    if alg2_m:
        reval_m = re.search(r"\\label\{line:resolve:revalidate\}([^\n]+)", alg2_m.group(1))
        if reval_m and ("t_e" not in reval_m.group(1) and "t_i" not in reval_m.group(1)):
            findings.append(Finding(
                "WARN", "ALGO", "alg2_missing_expiry_recheck",
                "Algorithm 2 Line 9 (line:resolve:revalidate) re-checks x' and Match(d,x') after "
                "ObtainConfirmation(c), but does not re-check handle expiry (t < t_e)."
            ))


def check_tex_and_bib_hygiene(tex: str, bib: str, findings: list[Finding]) -> None:
    clean = strip_tex_comments(tex)

    # 1. Abstract word count (>= 100 words for MobiSys)
    abs_m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", clean, re.S)
    if abs_m:
        raw = re.sub(r"\\[a-zA-Z]+\*?\{([^}]*)\}", r"\1", abs_m.group(1))
        raw = re.sub(r"\\[a-zA-Z]+\*?", " ", raw)
        raw = re.sub(r"[{}$~\\]", " ", raw)
        wc = len([w for w in raw.split() if w.strip()])
        if wc < 100:
            findings.append(Finding("FAIL", "FORMAT", "abstract_short", f"Abstract has ~{wc} words (< 100 minimum)."))
        else:
            findings.append(Finding("PASS", "FORMAT", "abstract_length", f"Abstract word count OK (~{wc} words)."))

    # 2. Citations vs BibTeX keys
    cited: set[str] = set()
    for m in re.finditer(r"\\cite[a-z]*\{([^}]+)\}", clean):
        for k in m.group(1).split(","):
            if k.strip():
                cited.add(k.strip())
    bib_keys = set(re.findall(r"@\w+\{([^,\s]+)\s*,", bib))
    missing_bib = sorted(cited - bib_keys)
    unused_bib = sorted(bib_keys - cited)
    if missing_bib:
        findings.append(Finding("FAIL", "BIB", "missing_bib_keys", f"Cited keys missing from .bib: {missing_bib}"))
    if unused_bib:
        findings.append(Finding("WARN", "BIB", "unused_bib_keys", f"Uncited keys in .bib: {unused_bib}"))
    if not missing_bib and not unused_bib:
        findings.append(Finding("PASS", "BIB", "bib_parity", f"All {len(cited)} cited keys match .bib 1-to-1."))

    # 3. \ref / \eqref vs \label parity
    labels = set(re.findall(r"\\label\{([^}]+)\}", clean))
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", clean))
    missing_labels = sorted(refs - labels)
    if missing_labels:
        findings.append(Finding("FAIL", "TEX", "dangling_refs", f"References with no matching \\label: {missing_labels}"))
    else:
        findings.append(Finding("PASS", "TEX", "ref_parity", f"All {len(refs)} \\ref/\\eqref targets exist."))

    # 4. Template squeezing checks
    neg_vspace = re.findall(r"\\vspace\*?\{\s*-[^}]+\}", clean)
    if neg_vspace:
        findings.append(Finding("FAIL", "FORMAT", "negative_vspace", f"Found negative \\vspace: {neg_vspace}"))
    tight_tabcol = [float(x) for x in re.findall(r"\\setlength\{\\tabcolsep\}\{([0-9.]+)pt\}", clean) if float(x) < 2.5]
    if tight_tabcol:
        findings.append(Finding("WARN", "FORMAT", "tight_tabcolsep", f"Very tight \\tabcolsep (<2.5pt): {tight_tabcol} pt."))
    tight_arr = [float(x) for x in re.findall(r"\\renewcommand\{\\arraystretch\}\{([0-9.]+)\}", clean) if float(x) < 0.98]
    if tight_arr:
        findings.append(Finding("WARN", "FORMAT", "tight_arraystretch", f"Compressed \\arraystretch (<0.98): {tight_arr}."))

    # 5. Unexpanded acronyms / orphan terms
    acronym_checks = {
        "CCT": r"Chrome Custom Tab",
        "ODPM": r"On-Device Power Monitor",
        "CAS": r"compare-and-swap",
        "A2A": r"agent-to-agent",
        "DOM": r"Document Object Model",
    }
    for acr, expansion in acronym_checks.items():
        if re.search(rf"\b{acr}\b", clean) and not re.search(expansion, clean, re.I):
            findings.append(Finding("WARN", "WRITING", f"unexpanded_acronym:{acr}", f"Acronym '{acr}' used without expansion ('{expansion}')."))

    if "AttestedResolutionReceipt" in clean and clean.count("AttestedResolutionReceipt") == 1:
        findings.append(Finding("WARN", "WRITING", "orphan_term:AttestedResolutionReceipt",
                                "'AttestedResolutionReceipt' appears once without definition or evaluation."))

    if "legacy unarchived" in clean.lower():
        findings.append(Finding("WARN", "ARTIFACT", "unarchived_pilot_mention",
                                "Manuscript mentions a 'legacy unarchived' pilot; remove for clean 1-to-1 artifact provenance."))


def check_pdf_basic(pdf_path: Path, findings: list[Finding]) -> None:
    if not pdf_path.exists():
        return
    if not shutil.which("pdfinfo"):
        findings.append(Finding("WARN", "PDF", "pdfinfo_unavailable", "pdfinfo not installed; skipped PDF size check."))
        return
    out = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
    m_size = re.search(r"Page size:\s*([0-9.]+)\s*x\s*([0-9.]+)\s*pts", out)
    if m_size:
        w, h = float(m_size.group(1)), float(m_size.group(2))
        if abs(w - 612) > 2 or abs(h - 792) > 2:
            findings.append(Finding("FAIL", "PDF", "page_size", f"PDF size {w}x{h} pts != US Letter (612x792 pts)."))
        else:
            findings.append(Finding("PASS", "PDF", "page_size", f"PDF size OK: {w:.0f}x{h:.0f} pts (US Letter)."))


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify SecretHandle manuscript & JSON log consistency.")
    parser.add_argument("--tex", type=Path, default=Path("manuscript_full_source.tex"))
    parser.add_argument("--bib", type=Path, default=Path("references_verified.bib"))
    parser.add_argument("--logs", type=Path, default=Path("evidence_logs_all.json"))
    parser.add_argument("--pdf", type=Path, default=Path("SecretHandle_MobiSys2027.pdf"))
    args = parser.parse_args()

    tex = args.tex.read_text(encoding="utf-8")
    bib = args.bib.read_text(encoding="utf-8")
    logs = json.loads(args.logs.read_text(encoding="utf-8"))

    findings: list[Finding] = []
    check_json_integrity(logs, findings)
    check_tex_vs_logs(tex, logs, findings)
    check_tex_and_bib_hygiene(tex, bib, findings)
    check_pdf_basic(args.pdf, findings)

    order = {"FAIL": 0, "WARN": 1, "PASS": 2}
    findings.sort(key=lambda f: (order[f.level], f.category, f.code))

    counts = {"FAIL": 0, "WARN": 0, "PASS": 0}
    print("=" * 78)
    print("SECRETHANDLE MANUSCRIPT & EVIDENCE CONSISTENCY AUDIT")
    print("=" * 78)
    for f in findings:
        counts[f.level] += 1
        print(f"[{f.level:4s}] ({f.category:8s}) {f.code}")
        print(f"       {f.message}")
    print("-" * 78)
    print(f"SUMMARY: {counts['FAIL']} FAIL | {counts['WARN']} WARN | {counts['PASS']} PASS")
    print("=" * 78)
    return 1 if counts["FAIL"] > 0 else 0


if __name__ == "__main__":
    sys.exit(main())