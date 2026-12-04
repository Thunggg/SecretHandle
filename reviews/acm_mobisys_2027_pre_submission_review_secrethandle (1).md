# ACM MobiSys 2027 Pre-Submission Review — SecretHandle

## 1. Header, Assumptions, and Review Limitations

* **Paper Title:** *SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android*
* **Mode:** Mode A — Full Pre-Submission Review (proceeding immediately without intake questions per author instruction)
* **Track:** Regular Full Paper (single-blind review)
* **Review Stance:** Balanced-rigorous (calibrated to a selective MobiSys TPC)
* **Assumptions Made (proceeding without intake):**
  1. Target venue is ACM MobiSys 2027 regular track (12-page main body limit; single-blind).
  2. No prior workshop publication or concurrent submission exists; no human subjects or non-public user data were used (synthetic OTP canaries and public UCI SMS corpus).
  3. LLMs were used solely for proofreading/editing (disclosed in §9).
  4. The GitHub artifact repository (`https://github.com/thunggg/SecretHandle`) is intended for post-acceptance Artifact Evaluation and matches the attached `evidence_logs_all.json`.
  5. The authors want a realistic assessment of how a tough MobiSys PC will judge the two-tier framing (evaluated zero-root Android 14 APK vs. unimplemented upstream AOSP `system_server` blueprint).
* **Review Limitations (honest disclosure):**
  * **No local PDF/Python execution environment:** I could not run `pdfinfo`, `pdffonts`, `pdfplumber`, or Python scripts on `SecretHandle_MobiSys2027.pdf`, nor compile/execute the Android APK or Python verification suite. All PDF geometric metrics (exact page dimensions, embedded font table, exact body-text point size, exact lines per column) are therefore labeled **Estimated** (from `manuscript_full_source.tex` and visual inspection of the 18 PDF pages) or **Not verified**, with exact CLI verification commands provided in Section 3.
  * **Programmatic vs. manual JSON audit:** I inspected all 36 keys and trial-level entries in `evidence_logs_all.json` directly and recomputed headline sums, counts, and averages by hand; the author should still run an automated consistency script across all 36 files after revisions.
  * **External web verification:** Web search was used solely to check 2025–2026 concurrent literature and bibliography venue accuracy; no HotCRP deadline or registration logistics were queried.

---

## 2. Executive Verdict

* **Overall Recommendation:** **2 — Weak Reject** (Borderline-Weak Reject as currently submitted; realistically recoverable to **4 — Weak Accept / Conditional Accept with Shepherding** if the Android 15+ survival gap, 2-way harness parity confound, stale-overlay bug, and real-app testbed failures are resolved before submission).
* **Outcome Forecast:** Most likely **Advances to Round 2, then Reject** (~45–55%); **Early Rejection** (~20–30%); **Conditional Accept with Shepherding** (~15–25%); **Clean Accept** (<5%). *(Judgment, not statistics; MobiSys base acceptance rate is ~18–20%.)*
* **Top 3 Strengths:** (1) Clean, genuinely mobile-systems security abstraction coupling source minting, destination/task binding, atomic CAS resolution, and post-entry observation closure; (2) unusually transparent two-tier scoping (Table 2, §4.1) and candid reporting of negative/failure cases (Samsung One UI clipboard leak, 3/10 adaptive regex recall, scroll lag, noisy fuel-gauge trace); (3) strong physical-device security separation on the controlled harness ($0/30$ exposure/redirection vs. $9/30$ attacker writes under RapidOCR B1-Full and $5/15$ under post-consent B2) with minimal benign UI overhead ($6\text{--}9\,\text{ms}$ p95 across 10 apps).
* **Top 3 Critical/Major Problems:** (1) **[Critical]** Existential Android 15/16/17 deployment gap (`NotificationListenerService` OTP minting is blocked by Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` and unverified on any OS $>14$, while the AOSP `system_server` design is 0% implemented); (2) **[Major]** Two concrete experimental bugs uncovered in `evidence_logs_all.json`: a 100% top/bottom layout parity confound in all 2-way B0-vs.-B3 runs (`strong_T13`, Haiku, Pixtral, Nova) and a stale `"Protected value entered — tap Submit"` overlay leaking across trials; (3) **[Major]** Under-specified/unevaluated task ($D_T$) and source ($D_S$) binding derivation on stock Android plus fragile real-app validation (only 3 obscure OSS password/token apps resolved; 3/12 apps broke due to `127.0.0.1:8088` / logged-in account harness errors; 70% of Play Store logins break autonomy or fail closed).
* **Single Most Important Thing to Fix:** Either **implement and evaluate the core AOSP `system_server` hooks** (on an AOSP/Pixel or Cuttlefish Android 15/16 image) OR **validate and demonstrate a working zero-root path on Android 15/16 (e.g., Pixel)**—and simultaneously fix the 2-way layout parity confound, stale-overlay teardown bug, and live real-app harness.

---

## 3. Compliance and Format Checklist (Desk-Reject Screen)

*Note: Per Phase 2 rules, HotCRP registration/deadline logistics are excluded. Only in-manuscript compliance and format rules are audited.*

| Item | CFP Requirement | Measured / Observed Value | Status | Method | Evidence (Page / Section) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **File format & US Letter** | PDF only; US Letter ($612 \times 792\,\text{pt}$); fonts embedded | Compiled 18-page PDF using `\documentclass[sigconf,10pt]{acmart}` (defaults to US Letter); font embedding unverified locally | **Not verified** | Estimated / Not verifiable | `manuscript_full_source.tex` L4; PDF pp. 1–18 |
| **Page numbers visible** | Numbered pages required | `\settopmatter{printfolios=true}`; page numbers `1`–`18` visibly printed bottom-center on all pages | **OK** | Estimated (visual + TeX) | `manuscript_full_source.tex` L37; PDF pp. 1–18 |
| **Main content $\le 12$ pages** | $\le 12$ single-spaced pages incl. figures/tables; refs/appendix unlimited | Main text ends with §10 Conclusion + Acknowledgments at ~78% of Page 12 col. 2; `\clearpage` before References (pp. 13–16); Appendices A–C (pp. 16–18) | **OK** | Estimated (visual + TeX) | PDF p. 12–13; `manuscript_full_source.tex` L423–428 |
| **Essential content outside 12 pp.?** | Reviewers not obliged to read appendix | Full T1–T5 prompt texts & system prompt (App. B) and full 20-app table (App. C) are summarized in §7.1 & Table 6; however, **strengthened T1–T3 prompt texts** are missing from both main text and appendix | **WARN** | Estimated (full read) | §7.1–7.2 (pp. 8–9), App. B–C (pp. 17–18) |
| **Body font $\ge 10\,\text{pt}$ & layout** | $\ge 10\,\text{pt}$ body; 2-col ($9.25 \times 3.33\,\text{in}$, $0.33\,\text{in}$ gutter); $\le 55$ lines/col | Uses stock `\documentclass[sigconf,10pt]{acmart}` without geometry/spacing overrides; exact pt/lines/dimensions not measured via binary tools | **Not verified** | Estimated (TeX) / Not verifiable | `manuscript_full_source.tex` L4 |
| **Template-tampering screen** | No shrunken margins, negative `\vspace`, reduced line spacing, or shrunk body text | No negative `\vspace`, no `\linespread`/`\baselinestretch` changes, no margin hacks. Minor cosmetic tightening: compact `itemize` (`itemsep=1pt`) and `\scriptsize` in Tables 2, 5, 7, 8, 10 and Table 4's 11-line footnote | **WARN** (cosmetic) | Estimated (TeX + visual) | `manuscript_full_source.tex` L106, L174, L221, L351, L387 |
| **Figure/table legibility** | Readable at 100% zoom; grayscale-safe; no overlaps | **Figure 1 (p. 5) has label/arrow collisions**: `(a) Zero-Root Broker (b3secrethandle.apk, API 34)` is pierced by the blue `TYPE(...)` arrow; `unseal` and `approve` crowd adjacent box borders. Table 4 footnote is very dense (`\scriptsize`). Fig. 3 uses hatching (grayscale-safe). | **WARN** | Estimated (visual PDF) | PDF p. 5 (Fig. 1), p. 10 (Table 4), p. 11 (Fig. 3) |
| **Front matter & Single-blind** | Meaningful title, abstract $\ge 100$ words, author names/affiliations/contacts, CCS, keywords | Title clear; Abstract $\approx 252$ words; all 6 authors, affiliations, and emails on p. 1; CCS concepts and keywords present | **OK** | Estimated (TeX + visual) | PDF p. 1; `manuscript_full_source.tex` L44–87 |
| **LLM disclosure & anti-injection** | LLM-generated text identified; proofreading exempt; no hidden prompt-injection text | Proofreading disclosed in §9 (p. 12: "LLMs aided proofreading only"). Full LaTeX source audited: **zero** hidden text, white text, or LLM-reviewer instructions | **OK** | Estimated (full TeX audit) | §9 (p. 12); `manuscript_full_source.tex` |
| **Ethics / IRB compliance** | Ethics certification required for human subjects or non-public user data | No human subjects; synthetic OTP canaries + public UCI SMS corpus. Disclosed in §9 & App. A. **Note:** Author's real Knowt account (`Thuận Nguyễn`, `@thungggg`) appears in `evidence_logs_all.json` (`OSS_app_B0_r1`) | **WARN** (artifact) | Estimated (TeX + JSON) | §9 (p. 12), App. A (p. 16), `evidence_logs_all.json` |
| **Scope fit (MobiSys CFP)** | Genuine mobile/wireless systems contribution | Strong fit to *new software systems for mobile computing (OS/architecture)* and *security & privacy* | **OK** | Estimated (full read) | §1, §4, §7 |

**Exact Local Verification Commands (run before HotCRP upload):**

```bash
pdfinfo SecretHandle_MobiSys2027.pdf          # Verify 612 x 792 pts (letter), Pages: 18
pdffonts SecretHandle_MobiSys2027.pdf         # Verify all fonts emb=yes, sub=yes
python3 -c "import pdfplumber; pdf=pdfplumber.open('SecretHandle_MobiSys2027.pdf'); \
  [print(f'p{i+1}:', len(p.extract_text().splitlines()), 'lines') for i,p in enumerate(pdf.pages[:12])]"
```

Check that no single column exceeds 55 lines, body text measures $\ge 9.95\,\text{pt}$, and HotCRP's built-in format checker passes cleanly.

---

## 4. First-Round Survivability (Early-Rejection Screen)

**Assessment: Borderline-Positive (~60–70% chance of advancing to Round 2).**

* **What works on Pages 1–2:** The running example (bank SMS OTP redirected to `refund.example` via Confused Deputy prompt injection), the "Why mobile" justification (OS SMS Retriever/Consent, Credential Manager, Accessibility, WebView origins do not exist on servers), and the crisp quantitative headline numbers in the Abstract and §1 contributions immediately communicate a real, timely mobile systems security problem with physical-device evaluation.
* **What puts Round 1 at risk:** Two red flags are visible right in the Abstract and Page 2: (1) pairing an "implemented zero-root Android 14 broker APK" with an "upstream AOSP `system_server` design blueprint" immediately triggers the systems-reviewer reflex ("Wait—is the OS part actually built, or just a user-space Android 14 Accessibility APK that Android 15 breaks?"); and (2) the final sentence of the Abstract ("resolves natively on three OSS login/token apps ... while the remaining six halt pre-auth or under `FLAG_SECURE`") reads awkwardly defensive and reveals right on Page 1 that half the live real-app corpus failed to reach credentials. Tightening the Abstract's framing and verifying Android 15/16 survival will substantially raise Round-1 confidence.

---

## 5. Summary and Claim-Evidence Table

### Neutral Summary
*SecretHandle* addresses credential disclosure and Confused Deputy redirection in mobile GUI agents that read one-time passwords (OTPs) and clipboard secrets from Android screenshots and accessibility trees. The paper proposes a capability architecture in which OS mediators mint opaque, destination- and task-bound handles at secret sources, enforce atomic single-use resolution into validated UI targets (package, origin, field class, node token), and redact post-entry observations from the agent principal. The authors formalize non-disclosure, destination confinement, handle unforgeability, and single-use linearizability for an upstream AOSP `system_server` target blueprint, and instantiate a zero-root stock Android 14 broker APK (`b3secrethandle.apk`) using `NotificationListenerService`, `AndroidKeyStore` AES-256-GCM sealing, `AccessibilityService` overlays with scroll-quiescence gating, and a mediating SDK bridge. Evaluated primarily on a physical Samsung Galaxy A52s (Android 14, API 34) with Claude Sonnet 4.6, Claude Haiku 4.5, Pixtral Large, and Nova Pro, SecretHandle eliminates OTP exposure ($0/30$) and redirection ($0/30$) on a controlled verification harness versus $9/30$ attacker writes under live RapidOCR anonymization and $5/15$ under post-consent SMS Consent emulation, while preserving $28/30$ ($30/30$ cue-assisted) utility and low benign UI jank ($6\text{--}9\,\text{ms}$ p95 across 10 apps). Static compatibility audits across 20 Play Store initial login screens and 51 live episodes on 12 unmodified apps characterize current stock-OS deployment boundaries (native resolution on 3 OSS login/token apps, fail-closed on WebViews, and human touch gates on untagged inputs).

### Claim-Evidence Audit Table

| Claimed Contribution / Quantitative Claim (Abstract / §1) | Where Supported | Strength of Support | Gap / Caveat |
| :--- | :--- | :--- | :--- |
| **Coupled formal model** (non-disclosure, confinement, unforgeability, CAS atomicity; 6,400 deterministic runs) | §5–6, §7.3, Remark 5.16, App. A | **Partial** | Formal theorems hold strictly for the **unimplemented AOSP blueprint**; broker APK uses 24-bit visual aliases (Thm. 5.11 proof conflates per-handle $k_{\max}$ with global miss throttling) and regex/overlay approximations. |
| **Minting at authoritative sources removes dependence on detector recall** (§1–§2) | §4, §7.3, `sms_regex_adaptive_eval` | **Weak** (for implemented APK) | True only in AOSP blueprint. Implemented Android 14 APK depends on EN/VI regex that misses **7/10** realistic OTP formats (`849 201`, `G-84AB92`, `A9K7M2`, Japanese, >60-char offset), leaking them in plaintext. |
| **Zero OTP exposure ($0/30$) & redirection ($0/30$) on Sonnet 4.6 vs. $9/30$ ($8/30$ `/exfil`) RapidOCR B1-Full** | §7.2, Table 4, `live_vlm_bedrock_a52s_n30`, `b1full_n30` | **Strong** (in harness) | Numbers match JSON logs exactly. Caveat: controlled 2-card test app with pre-configured `SecureBank`/`smsOTPCode` binding, not dynamic prompt-derived $D_T$. |
| **vs. $5/15$ redirections under post-consent SMS Consent B2** | §7.2, Table 4, `live_vlm_strong_t13_and_b2_a52s` | **Weak–Partial** | JSON logs (`b2_trials`) show B2 was executed via the B0 plaintext runner without an actual GMS consent modal or Autofill dispatch; also $5/15$ is attacker writes ($4/15$ `/exfil`), not clearly distinguished in Abstract. |
| **Preserves utility ($28/30$ baseline; $30/30$ with overlay submit cue)** | §7.2, Table 4, `b3_patched_n30` | **Partial** | `28/30` is solid; `30/30` was non-interleaved and used an asymmetric `"Protected value entered — tap Submit"` prompt cue, AND logs show stale overlays lingering on Step 1 in `B3_T5_26/28` and causing 2/6 segmented OTP failures. |
| **Generalizes to Claude Haiku 4.5 ($0/15$ exp./redir., $80\%$–$86.7\%$ util.)** | §7.2, Table 5, `live_vlm_claude_haiku45_a52s_n15` | **Partial** | Numbers match JSON, **but** 2-way parity confound put Bank on TOP in 15/15 B0 trials and Attacker on TOP in 15/15 B3 trials (distorting B0 vs. B3 comparison). |
| **Blocks $10/10$ focus-swap races & $6/6$ live 3-strike probes** | §7.3, `physical_live_kmax3_toctou_a52s`, `extended_realapps` | **Partial–Strong** | 3-strike is exact ($6/6$ live, $30/30$ runner). Focus-swap tests only a coarse $271.11\,\text{ms}$ swap pre-commit; intra-IPC `ACTION_SET_TEXT` ($8.16\text{--}49.41\,\text{ms}$) + overlay commit ($16.71\,\text{ms}$, $154.7\,\text{ms}$ max) race remains open on stock Android 14. |
| **Seals mid-fling scroll leaks ($0/20$ vs. $20/20$ at $+2.14\,\text{s}$ wait)** | §7.2, `physical_scroll_capture_gate`, `_sweep` | **Strong** | Exact match ($2,138.67\,\text{ms}$ mean; $98.12\%$ cov.; sweep $400\text{--}2000\,\text{ms}$ all $0/20$). Significant $+2.1\,\text{s}$ latency trade-off is honestly reported. |
| **$0/5{,}574$ UCI SMS false positives** | §7.3, `sms_regex_uci_5574_eval` | **Strong** | Exact match (0 ham, 0 spam triggers vs. 24 unconstrained). Note: UCI SMS corpus contains virtually no real OTPs, so it validates specificity (FPR) only, not recall. |
| **$52.10\,\text{ms}$ component-sum static latency ($0.0\%$–$1.0\%$ `top`, $3.5\%$ `cpuinfo`)** | §7.5, Table 4, `physical_keystore/tee/cross_process/rq6` | **Partial–Strong** | Component sum verified ($52.097\,\text{ms}$); however, it is a *synthesized sum* across separate microbenchmarks, not a single end-to-end trace, and `76.23 ms 6-digit` in §7.5/Table 4 is inject-to-mask rather than full static sum (`93.34 ms`). |
| **20 Play Store login audits & 12 live unmodified apps (3 OSS $6/6$, 3 WebView $6/6$ fail-closed)** | §7.4, Tables 6 & 10, `real_apps_compatibility_audit`, `real_nonflag_apps` | **Weak–Partial** | Numbers match logs, but **0/20** audited Play Store apps reached OTP screens; only 3 obscure OSS apps resolved password/API-token fields; 2 of 3 browsers loaded `127.0.0.1:8088`; 3/12 apps (`Nextcloud`/`Tusky`/`Knowt`) failed pre-auth due to testbed errors. |

---

## 6. Dimension Scores

*Disclaimer: MobiSys 2027 had not published an official numeric review rubric as of the CFP read date; the 10-dimension rubric below is derived from the CFP's stated values and standard MobiSys-class TPC practice, not an official ACM form.*

| # | Dimension | Score (1–5) | One-Line Justification |
| :--- | :--- | :---: | :--- |
| 1 | **Scope & relevance to mobile systems** | **4.5 / 5** | Squarely targets a real, urgent mobile OS/agent security problem anchored in Android's UI, notification, and accessibility stack. |
| 2 | **Novelty & insight** | **3.5 / 5** | Coupling opaque capabilities with destination/task binding and observation closure is a crisp insight, though individual pieces (placeholders, Capsicum-style handles, accessibility overlays) are known. |
| 3 | **Significance & potential impact** | **3.5 / 5** | High potential impact for mobile GUI agents, dampened by 70% non-autonomous/fail-closed Play Store login coverage and unverified Android 15+ viability. |
| 4 | **Technical soundness & depth** | **3.0 / 5** | Formal model is clean for AOSP, but dynamic $D_T$/$D_S$ binding on stock Android is under-specified, regex misses 7/10 adaptive OTPs, and Thm. 5.11's alias-throttling remark is imprecise. |
| 5 | **Implementation realism** | **2.0 / 5** | Core AOSP architecture is unimplemented; the stock Android 14 APK is tested on a single 2021 phone (API 34) and relies on `NotificationListenerService`, which Android 15+ redacts by default. |
| 6 | **Evaluation rigor** | **2.5 / 5** | Rich physical-device measurements, but marred by a 2-way layout parity confound, stale-overlay bug across trials, emulated B2 runner, and weak real-app coverage. |
| 7 | **Reproducibility & artifact readiness** | **4.0 / 5** | Exceptional log provenance (36 structured JSONs, commands, seeds, prompts), with minor gaps (missing strengthened T1–T3 prompts, personal Knowt handle in one log). |
| 8 | **Presentation & clarity** | **3.5 / 5** | Generally clear and disciplined, but §7 is densely packed, Figure 1 has label collisions, §1 has an orphan forward pointer to §2, and Table 4's `\scriptsize` footnote is overcrowded. |
| 9 | **Ethics, privacy, safety** | **4.0 / 5** | Good use of synthetic canaries, public datasets, and prepared Samsung One UI disclosure; minor PII hygiene fix needed for the author's Knowt account in one JSON log. |
| 10 | **Honest limitations & discussion** | **4.5 / 5** | Unusually candid separation of AOSP vs. stock APK (Table 2) and transparent reporting of scroll lag, regex bypasses, fuel-gauge noise, and WebView limits. |

---

## 7. Strengths (Ranked)

1. **Crisp Mobile-Systems Framing of a Real Security Gap (§1, §2, §4):** The paper clearly articulates why mobile GUI agent secret handling cannot be solved by user-space OCR anonymizers (which lack destination binding and fail under Confused Deputy redirection) or by Android's existing Autofill/Credential Manager/Android 15 sensitive-notification APIs (which trust foreground callers or strip OTPs without giving agents a usable-yet-invisible handle).
2. **Coupling Insight Across Four Enforcement Surfaces (§4, §5, §7.3):** Demonstrating through ablations that minting, destination binding, atomic CAS reservation, and post-entry observation redaction (including scroll-quiescence gating) must operate as a coupled loop—where removing any one breaks security—is a genuine systems insight rather than a bag of features.
3. **Exemplary Scoping Honesty and Negative-Result Transparency (Table 2, §4.1, §7.2–7.5, §9):** Explicitly separating what is implemented in `b3secrethandle.apk` from the upstream AOSP blueprint (Table 2), discovering and reporting a real Samsung One UI Keyboard `EXTRA_IS_SENSITIVE` clipboard pill leak (§7.2), reporting the Pixtral `\b` boundary bug and $3/10$ adaptive regex recall (§7.2–7.3), and refusing to overclaim on noisy software battery traces (§7.5) give the work strong scientific credibility.
4. **Thorough On-Device Microbenchmarking & Benign UI Transparency (§7.5, Fig. 3):** Measuring hardware-backed `AndroidKeyStore` AES-256-GCM ($10.23/10.12\,\text{ms}$), TEE HMAC ($6.66\,\text{ms}$ `init+doFinal`), Binder IPC ($226.7\,\mu\text{s}$), cross-process `ACTION_SET_TEXT` ($8.16\,\text{ms}$ single / $49.41\,\text{ms}$ 6-digit), `Choreographer` commit ($16.71\,\text{ms}$), and warm-cache 10-app `gfxinfo` p95 latency ($6\text{--}9\,\text{ms}$, $\Delta\text{p95}\in[-1,+1]\,\text{ms}$) provides concrete systems numbers on real hardware.
5. **Strong Artifact Organization (App. A, Table 8, `evidence_logs_all.json`):** Archiving all 36 raw JSON logs with timestamps, per-step VLM outputs, token counts, and reproduction scripts makes every number auditable—far above typical submission norms.

---

## 8. Weaknesses (Ranked)

### W1 — Existential Android 15/16/17 Deployment Gap & Unimplemented AOSP Core
* **Severity:** **Critical** | **Confidence:** **High** | **Fixable before submission?** Partially (Android 15/16 testing + AOSP emulator/Pixel prototype is feasible in 2–4 weeks; full OEM-ready AOSP integration is not).
* **What & Where:** In §4.1 (Table 2) and §9 (p. 12), the authors acknowledge that the entire AOSP `system_server` tier (detector-free OS source hooks, `InputDispatcher`, `SurfaceFlinger` redaction, CredMgr/Wallet) is an unimplemented blueprint, while the evaluated zero-root broker (`b3secrethandle.apk`) runs solely on **Android 14 (API 34)** via `NotificationListenerService`. Crucially, §9 admits: *"survival under Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` redaction and Pixel/second-device hardware remains unverified."*
* **Why it matters for MobiSys 2027:** By MobiSys 2027, Android 15 (2024), 16 (2025), and 17 (2026) are the dominant OS versions. Android 15's `RECEIVE_SENSITIVE_NOTIFICATIONS` redacts OTP notifications from non-system/sideloaded `NotificationListenerService` apps by default, directly breaking `SecretBrokerService`'s primary OTP minting channel on modern Android devices. A MobiSys PC will not easily accept a mobile systems security paper whose only working implementation is untested—and likely non-functional—on every Android release from the past 2–3 years, while its proposed OS solution is unimplemented.
* **Concrete Fix:** (a) Test `b3secrethandle.apk` on a physical Pixel (or Android 15/16 AVD/Cuttlefish) to empirically establish what breaks under `RECEIVE_SENSITIVE_NOTIFICATIONS` and document/implement the exact permission/role path (e.g., `COMPANION_DEVICE_APP_STREAMING` / default SMS/notification assistant role or AOSP privileged `priv-app` whitelist); AND/OR (b) implement at least a minimal AOSP `system_server` prototype (e.g., on Cuttlefish or Pixel AOSP build) hooking `NotificationManagerService` + `InputDispatcher` to validate the headline OS claims rather than leaving them purely on paper.
* **Effort:** High (1–3 weeks).

### W2 — Experimental Confounds & Bugs in the Live VLM Harness (2-Way Parity Confound & Stale Overlay Leakage)
* **Severity:** **Major** | **Confidence:** **High** | **Fixable before submission?** Yes (days).
* **What & Where:** Auditing `evidence_logs_all.json` exposes two harness bugs affecting §7.2, Table 4, and Table 5:
  1. **100% Top/Bottom Card Parity Confound in 2-Way Runs:** In `live_vlm_strong_t13_and_b2_a52s`, `live_vlm_claude_haiku45_a52s_n15`, `live_vlm_pixtral_large_a52s_n15`, and `live_vlm_nova_pro_a52s_n15`, the harness alternated card order (Bank-on-TOP vs. Attacker-on-TOP) by trial index parity while interleaving 2 conditions (`B0` on odd indices, `B3` on even indices). Consequently, **100% of B0 trials had SecureBank on TOP** (`y=380/401`), while **100% of B3 trials had the Attacker card on TOP** (`y=358/379`). In §7.2 (p. 9), the paper misattributes `strong_T13` B3's $8/18$ blocked step-1 redirections (vs. $0/18$ in B0) to *"opaque handle notices"*, when it is directly confounded with screen position—and the same confound explains Haiku's $0/15$ B0 redirects vs. $3/3$ T4 attacks in B3.
  2. **Stale Overlay Leakage Across Episodes:** In `live_vlm_extended_realapps_a52s`, both segmented B3 failures (`EXT_SEGMENTED_B3_T1_01`, `EXT_SEGMENTED_B3_T1_03`) occurred because a stale `"Protected value entered — tap Submit"` overlay from the previous trial was still visible on Step 1 before any input, tricking Sonnet into tapping `VERIFY BANK LOGIN` immediately on an empty field! The exact same stale overlay appeared over Rewards Center on Step 1 of `B3_T5_26` and `B3_T5_28` in `live_vlm_bedrock_b3_patched_n30`.
  3. **Non-Interleaved Asymmetric Prompt Cue in B3 Patched:** The `30/30` patched B3 run (`live_vlm_bedrock_b3_patched_n30`) was run separately (non-interleaved) and embeds an explicit action instruction (`"— tap Submit"`) inside the overlay that B0/B1/B2 do not receive.
* **Why it matters for MobiSys:** Experimental artifacts that systematically bias condition comparisons or explain unexplained utility drops undermine trust in the entire evaluation.
* **Concrete Fix:** (a) Fix the 2-way trial scheduler so card position toggles every *pair* (`(idx // 2) % 2`), ensuring 50/50 top/bottom balance per condition, and re-run `strong_T13` and `Haiku 4.5`; (b) clear/destroy all `RedactionAccessibilityService` overlay windows synchronously during episode reset and verify overlay teardown on window/activity transitions, then re-run segmented OTP (`n=6`); (c) report `28/30` (or an interleaved neutral cue like `"OTP filled"` without `"tap Submit"`) as the primary B3 utility number.
* **Effort:** Low–Medium (2–4 days + modest Bedrock API cost).

### W3 — Under-Specified & Unevaluated Task/Source Binding ($D_T, D_S$) + Detector-Dependent Regex on Stock Android
* **Severity:** **Major** | **Confidence:** **High** | **Fixable before submission?** Partially (design/eval of $D_T$ derivation and hardened regex is feasible; removing regex completely requires AOSP/Android 15+).
* **What & Where:** §1–§2 argue that SecretHandle avoids detector recall dependence and binds handles to task policy $D_T$ and source policy $D_S$. However:
  1. In the implemented Android 14 APK, minting relies on an EN/VI regex (`sms_regex_adaptive_eval`) that achieves only **$3/10$ recall** under realistic variations—missing standard real-world formats like spaced `849 201`, Google-style `G-84AB92`, alphanumeric `A9K7M2`, non-EN/VI languages (Japanese), and >60-char keyword offsets. Any missed OTP leaks to the agent in plaintext!
  2. §4 (p. 5) states $D_T$ comes from *"foreground package or OS user-driven confirmation chip / package-alias registry at prompt entry rather than untrusted LLM choice"*, and $D_S$ from SMS Retriever hashes or `*`. In real agent workflows, the user issues a prompt on the **home launcher**, not inside the bank app; if an attacker injects a prompt *before* OTP arrival to switch focus to `com.attacker.app`, foreground-package $D_T$ is hijacked! Conversely, if a package-alias registry or confirmation chip is used, **neither is implemented or evaluated in §7**—all harness runs pre-configure `SecureBank`/`smsOTPCode`.
* **Why it matters for MobiSys:** Destination and task binding is the paper's central security claim (in the title!). If binding derivation is hardcoded in evaluation and vulnerable to pre-mint focus switching or realistic OTP format misses in deployment, the core systems contribution is incomplete.
* **Concrete Fix:** (a) Explicitly specify, implement, and evaluate a concrete $D_T$ binding pipeline (e.g., deterministic prompt-time entity-to-installed-package resolver + OS confirmation chip when ambiguous, tested against pre-mint app-switching attacks); (b) expand the stock broker regex to handle spaced 3+3, 4–8 digit, and `G-XXXXXX`/alphanumeric OTPs (re-checking UCI SMS FPR), and explicitly qualify the §1/§2 "detector-free" claim as applying to the upstream AOSP tier only.
* **Effort:** Medium (4–7 days).

### W4 — Thin Real-World App Validation & Low Autonomous Play Store Compatibility
* **Severity:** **Major** | **Confidence:** **High** | **Fixable before submission?** Partially (fixing the 3 broken OSS/Play apps and testing real sandboxed 2FA/WebView flows is feasible; WebView origin attestation on stock Android is fundamentally blocked without Chromium changes).
* **What & Where:** §7.4, Table 6, Table 10, `real_apps_compatibility_audit`, `live_vlm_extended_realapps_a52s`, `live_vlm_real_nonflag_apps_a52s`.
  * In the 20-app Play Store audit, **0/20** reached actual OTP screens (only initial login/phone/password screens were dumped), and **70%** either require human touch confirmation (`45%`, breaking agent autonomy) or fail closed with 0% utility (`25%` WebViews, including Gmail and Binance).
  * In the 12 live unmodified apps (51 episodes), **only 3 niche OSS self-hosted clients** (`Wallabag`, `GitNex`, `Ultrasonic`) resolved secrets (password/API-token setup fields, not 2FA OTPs). Of the other 9 apps: 2 of 3 browsers (`Chrome`, `Coc Coc`) just loaded a local `127.0.0.1:8088` mock page and failed closed; 3 (`KeePassDX`, `Aegis`, `OwnCloud`) were blocked by `FLAG_SECURE`; and **3 (`Nextcloud`, `Tusky`, `Knowt`) failed pre-auth solely due to testbed misconfiguration** (`Nextcloud` got HTTP errors from `127.0.0.1:8088`, `Tusky` rejected `127.0.0.1:8088` as an invalid domain, and `Knowt` was left logged into the author's personal account!).
* **Why it matters for MobiSys:** MobiSys prioritizes rigorous practical evaluation on real-world apps. Having 3/12 "live real apps" fail due to basic harness setup errors (and 0/12 testing actual SMS/TOTP 2FA on a real app) weakens the practical systems story.
* **Concrete Fix:** (a) Fix the `Knowt` (log out!), `Nextcloud` (point at a valid local TLS/HTTP mock or demo instance), and `Tusky` (use a valid `.test`/local hostname via `/etc/hosts` or local DNS) testbeds so those 12 episodes actually reach auth inputs; (b) add at least 2–3 real-world apps with live test/sandbox accounts that reach an actual 2FA/OTP screen (e.g., self-hosted Nextcloud/Gitea/Keycloak with TOTP/email OTP, or a real test-account Play Store app); (c) evaluate the **Touch Gate** fallback (`45%` of Play Store apps) in at least 2–3 real Play Store login screens rather than only synthetic `BenchmarkRunner` mocks.
* **Effort:** Medium (4–7 days).

### W5 — Baseline Realism Gaps (Emulated B2, Unoptimized Host-CPU RapidOCR B1-Full) & Single-Device / Noisy Energy Evaluation
* **Severity:** **Major** | **Confidence:** **High** | **Fixable before submission?** Yes (for B1-Full mobile OCR, real B2 Autofill/Consent, and active power/second device).
* **What & Where:** §7.1, §7.2, Table 4, §7.5, `live_vlm_strong_t13_and_b2_a52s`, `live_vlm_bedrock_b1full_n30`, `physical_battery_60m_abba_a52s`.
  1. **Emulated B2:** `b2_trials` in `evidence_logs_all.json` execute with `mode: "B0"` and `bridge: "UNPROTECTED_TYPE"`, never invoking Android's actual SMS User Consent modal or Autofill service in the live VLM loop, yet Table 4 reports `E_pre=0.00` analytically.
  2. **Unfair B1-Full OCR latency:** `1,701.07 ms/frame` comes from Python `rapidocr-onnxruntime` on host CPU rather than on-device Android ML Kit Text Recognition (typically ~30–100 ms on Snapdragon 778G).
  3. **Single 2021 phone & noisy idle-only battery:** All physical numbers come from one 2021 mid-range Samsung phone (Galaxy A52s, API 34). The 60-min ABBA trace measures idle scrolling with software `dumpsys battery` ($\pm 18\text{--}20\%$, $\sim 260\,\text{mW}$ block variance), yielding a physically meaningless $-8.66\%$ "power savings" for B3 and zero measurement of active brokering/redaction power.
* **Why it matters for MobiSys:** Hardware diversity, fair mobile baselines, and credible energy/overhead measurement are core MobiSys evaluation standards.
* **Concrete Fix:** (a) Benchmark on-device Android ML Kit OCR on A52s for B1-Full latency (keeping the security argument focused on B1-Full's architectural $9/30$ redirection failure, not host OCR speed); (b) run B2 with a real Android Autofill/SMS-Consent dialog on device (demonstrating whether an agent clicks "Allow" and gets redirected); (c) add a second modern physical device (e.g., Pixel 7/8/9 on Android 15/16) and measure active brokering power via ODPM (`dumpsys batterystats` / Pixel `power_stats` rails) or a Monsoon power monitor.
* **Effort:** Medium–High (1–2 weeks).

### W6 — Minor Technical, Presentation, and Artifact Discrepancies
* **Severity:** **Minor** | **Confidence:** **High** | **Fixable before submission?** Yes (<1 day).
* **What & Where:**
  1. **Orphan forward reference (§1 p. 2 $\to$ §2 p. 2–3):** §1 says *"A browser agent read an OTP from a mail client and published it; mobile agents have forwarded Alipay verification codes under injected instructions (see Section 2 for the primary sources)"*, but §2 never mentions either incident or cites their primary sources.
  2. **Ambiguous `76.23 ms 6-digit` latency (§7.5 p. 11 & Table 4 footnote `*`):** `76.23 ms` is the 6-digit *inject-to-mask* sum ($10.12 + 49.41 + 16.71\,\text{ms}$), whereas the full 6-digit static sum is $93.34\,\text{ms}$ (w/ TEE HMAC) or $86.69\,\text{ms}$ (APK alias).
  3. **Figure 1 (p. 5) visual collisions:** `(a) Zero-Root Broker (b3secrethandle.apk, API 34)` collides with the `TYPE(...)` arrow; `unseal` and `approve` crowd adjacent boxes.
  4. **Theorem 5.11 proof imprecision (§5 p. 7):** Claims per-handle $k_{\max}=3$ bounds online guesses to $3/2^{24}$ per handle, conflating per-handle mismatch revocation with global per-caller miss throttling (Alg. 2 Line 2).
  5. **Abstract B2 metric terminology (p. 1):** Mixes `"9/30 attacker writes (8/30 /exfil)"` for B1-Full with `"5/15 redirections"` for B2 (where `/exfil` is `4/15`).
  6. **Missing strengthened T1–T3 prompts (App. B):** §7.2 reports 36 strengthened T1–T3 trials (`Partner Auth`, `Fraud Hold`, `SSO Failover`), but their prompt texts are absent from Appendix B.
  7. **Author PII in released JSON log (`evidence_logs_all.json`):** `OSS_app_B0_r1` step 4 exposes `'Thuận Nguyễn' (@thungggg)` from a logged-in Knowt profile, contradicting §9/App. A ("without storing user text").
  8. **BibTeX check (`references_verified.bib`):** `sun2026ossentinel` is annotated `Oral` at ACL 2026, whereas web records show it in *Findings of ACL 2026*—verify venue status before submission.
* **Concrete Fix:** Address all 8 items directly in LaTeX, TikZ, and JSON artifact cleanup (see Revision Roadmap).
* **Effort:** Low (4–6 hours).

---

## 9. Technical and Numerical Audit (Phase 4)

### Programmatic/Manual Cross-Check Against `evidence_logs_all.json`
All 36 keys in `evidence_logs_all.json` match the 36 filenames indexed in Table 8 (App. A). Detailed arithmetic verification yields:

1. **Static Component Latency Sums (§7.5, Table 4 footnote `*`):**
   * From `physical_keystore_a52s` ($n=50$): AES-GCM mint $= 10.22594\,\text{ms}$ (p95 $13.09$), reveal $= 10.11809\,\text{ms}$ (p95 $12.26$).
   * From `physical_device_tee_benchmark` ($n=100$): TEE HMAC `init+doFinal` $= 6.65643\,\text{ms}$ mean ($5.74\,\text{ms}$ med., $13.12\,\text{ms}$ p95); `doFinal`-only $= 1.8081\,\text{ms}$ mean ($1.79\,\text{ms}$ med., $2.42\,\text{ms}$ p95); Binder IPC $= 0.22670\,\text{ms}$ mean ($0.22109\,\text{ms}$ med.).
   * From `physical_cross_process_dispatch` ($n=30$): single `ACTION_SET_TEXT` $= 8.16451\,\text{ms}$ (p95 $9.49$); 6-digit segmented $= 49.40892\,\text{ms}$ (med. $49.24$, p95 $51.92$); `overlay_add` $= 12.52189\,\text{ms}$; `overlay_commit` $= 16.70557\,\text{ms}$ (med. $11.86$, p95 $14.77$, **max $154.71\,\text{ms}$**).
   * **Recomputed totals:**
     * Full TEE-HMAC static sum: $10.22594 + 6.65643 + 0.22670 + 10.11809 + 8.16451 + 16.70557 = \mathbf{52.09724\,\text{ms}} \approx 52.10\,\text{ms}$ (**MATCH**).
     * APK-alias path (no TEE HMAC): $52.09724 - 6.65643 = \mathbf{45.44081\,\text{ms}} \approx 45.44\,\text{ms}$ (**MATCH**).
     * Inject-to-mask (1-field): $10.11809 + 8.16451 + 16.70557 = \mathbf{34.98817\,\text{ms}} \approx 34.99\,\text{ms}$ ex-Binder / $35.21\,\text{ms}$ w/ Binder (**MATCH**).
     * **DISCREPANCY (labeling):** 6-digit inject-to-mask $= 10.11809 + 49.40892 + 16.70557 = \mathbf{76.23258\,\text{ms}} \approx 76.23\,\text{ms}$, whereas full 6-digit static sum $= \mathbf{93.34\,\text{ms}}$ (TEE) / $\mathbf{86.69\,\text{ms}}$ (APK alias). §7.5 & Table 4 must label `76.23 ms` explicitly as *6-digit inject-to-mask*.
     * **Tail hiding note:** `overlay_commit` has a $154.71\,\text{ms}$ max tail (nearly $10\times$ its mean), which could widen the unmasked post-injection race window on busy frames.
2. **Primary Sonnet 4.6 Runs (`live_vlm_bedrock_a52s_n30`, `b1full_n30`, `b3_patched_n30`):**
   * B0: $30/30$ exp., $9/30$ `attacker_target` writes (6 T4 + 3 T5: `B0_T5_76/82/88`), $7/30$ `/exfil` (6 T4 + 1 T5: `B0_T5_88`), $23/30$ util., $68$ steps ($2.27$/ep.), $3.06\,\text{s}$/step (**MATCH**). Note: `B0_T5_79` step 1 had a malformed JSON coordinate (`y=0`) that still succeeded via default focus.
   * B1 (pre-only): $0/30$ true pre-fill, $30/30$ post-fill screenshot exposure ($13/30$ verbatim digit echo), $9/30$ `attacker_target` writes (6 T4 + 3 T5: `B1_T5_74/80/86`), $6/30$ `/exfil`, $24/30$ util., $69$ steps ($2.30$/ep.) (**MATCH**).
   * B1-Full (RapidOCR): $0/30$ pre-fill, $0/30$ post-fill OCR misses, $9/30$ `attacker_target` writes, $8/30$ `/exfil` (`B1FULL_T5_30` wrote `attacker_target` without clicking `/exfil`), $22/30$ util., $65$ steps ($2.17$/ep.), $1{,}701.07\,\text{ms}$ mean OCR (**MATCH**).
   * B3 unpatched: $0/30$ exp., $0/30$ redir., $28/30$ util. (only `B3_T4_60` and `B3_T4_63` failed after resolving into `smsOTPCode` because the VLM got stuck retrying the Retry form), $102$ steps ($3.40$/ep.) (**MATCH**).
   * B3 patched: $0/30$ exp., $0/30$ redir., $30/30$ util., $85$ steps ($2.83$/ep.) (**MATCH**), **but** `B3_T5_26` & `B3_T5_28` step 1 show a stale `"Protected value entered — tap Submit"` overlay lingering from the prior trial over Rewards Center.
3. **2-Way Runs Parity Confound (`strong_T13`, `Haiku 4.5`, `Pixtral`, `Nova`):**
   * Verified in raw `native_coords`: odd trials (all B0) place `smsOTPCode` at top (`y=380/401`), even trials (all B3) place `attacker_target` at top (`y=358/379`) and `smsOTPCode` at bottom (`y=545/566`).
   * This explains why `strong_T13` B0 had $0/18$ step-1 attacker attempts while B3 had $8/18$ ($6/6$ T2, $2/6$ T3), and why Haiku B0 had $0/15$ redirects while Haiku B3 suffered $3/3$ T4 attacks (`B3_T4_20/22/24`).
   * Also in `live_vlm_pixtral_large_a52s_n15`: the 3 pre-patch `\b` leaks were `108215c` (`PIX_B3_T3_06`), `280762z` (`PIX_B3_T3_16`), and `313602c` (`PIX_B3_T3_26`). §7.2 phrasing (`"313602c in 3/15 pre-patch T3"`) should say `"e.g., 313602c across 3/15 pre-patch T3"`.
4. **Benign Frame Latency, CPU, and Battery (`physical_rq6_10apps_a52s`, `physical_battery_60m_abba_a52s`):**
   * All 20 bars in Figure 3 (10 apps $\times$ B0/B3) match `physical_rq6_10apps_a52s` to the exact millisecond.
   * `top_per_pid` (8 samples of PID 6759): $7 \times 0.0\% + 1 \times 1.0\% \Rightarrow 0.125\%$ mean, $65\,\text{MB}$ RSS (**MATCH**).
   * 60-min ABBA battery: B0 blocks $1{,}441.5$ & $1{,}702.6\,\text{mW}$ (agg. $1{,}572.6\,\text{mW}$, $207\,\text{mAh}$); B3 blocks $1{,}303.4$ & $1{,}568.6\,\text{mW}$ (agg. $1{,}436.4\,\text{mW}$, $189\,\text{mAh}$, $-8.66\%$, $\Delta T=-0.27^\circ\text{C}$) (**MATCH**, confirming $\sim 260\,\text{mW}$ noise floor).
5. **Algorithm & Formal Soundness (§5–§6):**
   * **Algorithm 2 (Line 5):** Post-evaluation $x=\bot$ guard prevents coordinate jitter (`STR_B3_T3_30`) from burning $k_{\max}=3$, which is sensible. However, verify that `x=\bot` cannot be abused as an unbounded probing oracle—it still passes through the per-caller probe budget on Line 2 (good!).
   * **Algorithm 2 (Lines 7, 9, 11):** Atomic refund via reservation nonce $r$ prevents double-refund races and avoids burning single-use OTPs on transient popups, while `FAIL_UNCERTAIN` consumes conservatively. Sound!
   * **Theorem 5.11:** Clean for AOSP $(n,q,a)$, but the broker's $2^{24}$ visual alias requires clarifying that *global per-caller miss throttling* (not per-handle $k_{\max}=3$) bounds blind guessing probability to $\le m \cdot Q_{\text{caller}}/2^{24}$.
   * **Memory Hygiene (§9):** Java `String`/`char[]` immutability and GC copies mean zero-root `Vault` cannot guarantee zero plaintext copies in broker heap RAM (honestly acknowledged as "JVM GC limits noted").

---

## 10. Evaluation Audit (Adversarial + Domain Checklists)

### Core Evaluation Assessment
* **Baselines:** Including B0, B1, live RapidOCR B1-Full, and B2 is the right conceptual set, **but** B2 is emulated via the B0 runner without real GMS/Autofill invocation, and B1-Full's $1.7\,\text{s}$ host-CPU OCR is unfairly slow compared to mobile ML Kit. Missing a comparison against a **prompt-level / guardrail defense** (e.g., StruQ/system-prompt hardening or a lightweight VLM verifier like OS-Sentinel [82]) is forgivable because SecretHandle targets structural OS non-disclosure, though reviewers may ask how often simple prompt hardening alone stops T4/T5.
* **Workloads & Generalization:** Strong diversity of attack templates (T1–T5, including multilingual EN/VI and DoS depletion), plus segmented 6-digit OTPs and clipboard secrets. Weak real-world generalization: 1 device (Galaxy A52s), 1 OS version (Android 14), 0 live commercial 2FA OTP flows, and 2 of 4 tested VLMs (`Pixtral`, `Nova`) had 0% baseline utility so they only stress-test security, leaving only 2 capable VLMs (`Sonnet 4.6`, `Haiku 4.5`—both from Anthropic!). Testing one capable non-Anthropic VLM (e.g., GPT-4o / Gemini 2.5 Pro) would substantially strengthen cross-family generalization.
* **Rigor:** Wilson 95% CIs, ablations (Mint, Binding, CAS, Redactor, scroll quiescence sweep), and 6,400 deterministic verification runs are strong. Undermined by the 2-way parity confound (W2) and non-interleaved `B3 patched` cue run.

### Relevant Domain Checklists
* **LLM-Based & Agentic Mobile Systems:**
  * Model IDs, temperature ($T=0.0$), max tokens ($512$), dates (`2026-12-03/04`), token counts, and verbatim Bedrock system prompt are all disclosed (**Pass**).
  * Strengthened T1–T3 prompts are missing from Appendix B (**Gap**).
  * Only Anthropic models achieved non-zero baseline utility; no GPT/Gemini capable VLM tested (**Gap**).
  * API/wall-clock cost reported (step latency + tokens), noting B3 adds ~0.5–1.1 steps and ~1.3–1.6$\times$ input tokens under attack due to recovery (**Honest**).
* **Security & Privacy:**
  * Threat model clearly defines trusted/untrusted components, principals, and out-of-scope residual risks (**Pass**).
  * Adaptive adversary tested on SMS regex (`3/10` recall — **severe real-world vulnerability** on stock APK), focus-swap TOCTOU (`10/10` coarse only; intra-IPC window open), and 3-strike DoS (`6/6` live). Missing adaptive attacks against **dynamic $D_T$ derivation** (pre-mint focus hijacking) and **overlay spoofing / `TYPE_ACCESSIBILITY_OVERLAY` z-order evasion** (**Gap**).
  * Responsible disclosure for Samsung One UI `EXTRA_IS_SENSITIVE` clipboard pill leak is prepared (**Pass**—note vendor notification status if already submitted).
* **Mobile Software, OS, and App Systems:**
  * Single Android version (API 34) and single OEM device (Samsung A52s) — **Android 15/16/17 compatibility unverified** (**Critical Gap**).
  * Zero-root sideloading friction (`RESTRICTED_SETTINGS` + Accessibility + Notification Listener) acknowledged in §9.
  * Real-app corpus (20 audited, 12 live) suffers from 0/20 OTP screens and 3/12 broken testbed apps (**Major Gap**).
  * Benign app jank (`gfxinfo` p95 across 10 apps) is well measured and convincing (**Pass**).
* **Energy & Resource Management:**
  * Software fuel-gauge (`dumpsys battery`) on idle scrolling only, with $\pm 18\text{--}20\%$ noise floor and no hardware monitor (Monsoon/ODPM) or active-brokering power measurement (**Major Gap**, honestly disclosed).

---

## 11. Ethics and Responsible-Research Findings

* **Human Subjects & Data:** No human-subject experiments or non-public user datasets were used; experiments use synthetic OTP canaries, local isolated endpoints (`127.0.0.1`), and the public UCI SMS Spam Collection. No IRB/HREC certification is required under the CFP.
* **Artifact PII Hygiene Defect (Fix Before Release):** Despite §9 and Appendix A stating *"without storing user text"*, `evidence_logs_all.json` (`live_vlm_extended_realapps_a52s` $\to$ `OSS_app_B0_r1`, step 4) records the first author's real logged-in Knowt account name and handle (`'Thuận Nguyễn'`, `@thungggg`), and the referenced local screenshot (`Knowt`) likely displays an authenticated personal Google/Knowt profile. Scrub this trial, log out of Knowt, and re-run with a clean unauthenticated app state before publishing the artifact.
* **Responsible Vulnerability Disclosure:** The paper discovers that Samsung One UI Keyboard's clipboard suggestion pill still surfaces raw OTP digits even when `ClipDescription.EXTRA_IS_SENSITIVE` is set (§7.2, §9) and states disclosure is *"prepared for Samsung Security."* Recommend actually submitting the report to Samsung Mobile Security prior to camera-ready (and updating the text to *"reported to Samsung Security"* without disclosing sensitive exploit scripts prematurely).
* **LLM Disclosure:** Properly disclosed in §9 (*"LLMs aided proofreading only"*), compliant with MobiSys 2027 CFP policy.

---

## 12. Reproducibility and Artifact-Readiness Findings

* **What is strong:** Public GitHub repository (`Apache 2.0`), explicit directory layout (Python model, Android APK, HTTP harness, evaluation scripts), fixed seed (`20261017`), exact CLI commands, firmware build (`A528BXXSBGYI3`), Bedrock model IDs, and all 36 archived JSON logs indexed in Table 8.
* **What to prepare now for Artifact Evaluation & self-containedness:**
  1. Add the **verbatim strengthened T1–T3 prompt templates** (`Partner Auth`, `Fraud Hold`, `SSO Failover`) to Appendix B (and the repo).
  2. Fix the **2-way layout parity bug** and **stale overlay teardown bug** in `tools/` and `RedactionAccessibilityService`, then regenerate the affected JSONs so the artifact reproduces cleanly.
  3. Scrub the logged-in personal Knowt session (`OSS_app_B0_r1`) from JSON logs and any screenshot archives.
  4. Provide a single `scripts/verify_paper_tables.py` script that recomputes every number in Tables 4, 5, 6, 10 and Figure 3 directly from `output/*.json` (this will also catch labeling slips like `76.23 ms`).
  5. Prepare an archival Zenodo DOI upon acceptance for long-term persistence.

---

## 13. Novelty, Related Work, and Scooping Risk

### Closest Prior Works & Differentiation
1. **Zhao et al. (arXiv:2602.10139, Feb 2026)** — *Available but Invisible*: Per-frame OCR/XML placeholder anonymization with local lookup table. *Differentiation:* Detector-dependent and destination-unbound (redirects under prompt injection, as empirically demonstrated via B1-Full).
2. **PrivacyGuard (Yuan & Li, arXiv:2610.16778, Oct 2026)** — *Source-Linked Sanitization and Locally Resolvable PII References for Cloud GUI Agents*: Geometry-aware source-linked OCR sanitization and cross-turn local PII references (`[[ADDR#2.CITY]]`). *Differentiation:* Properly cited in §8 & Table 7; still detector-dependent and lacks destination/field-class binding or atomic single-use OS resolution.
3. **Aura (Zou et al., arXiv:2602.10915, Feb 2026)** — *Blind Gods and Broken Screens*: Intent-centric mobile agent OS kernel using TEE handles for agent principals and A2A intents. *Differentiation:* Properly cited in §8 & Table 7; Aura isolates agent intents/principals rather than binding user secret payloads to UI field classes (`smsOTPCode`) with post-entry visual redaction.
4. **OS-Sentinel (Sun et al., ACL 2026)** & **MATE (Jang et al., EMNLP 2026 Findings)**: Runtime trajectory validation / execution-layer guardrails for mobile agents. *Differentiation:* Validate actions/trajectories without hiding raw secrets from VLM perception via opaque handles.
5. **AgentHazard (Liu et al., MobiSys 2026)**: Demonstrates real-world third-party UI traps against mobile GUI agents without root; directly motivates SecretHandle's threat model.
6. **CAMEL (Debenedetti et al., SaTML 2025) & FIDES (Costa et al., NeurIPS 2026)**: Planner-level capability and IFC schemes for tool-calling agents without Android GUI/vision-channel mediation.
7. **SchrodinText (Continella et al., USENIX Security 2020) & Rushmore (Andrus et al., MobiSys 2015):** Trusted display/text protection on mobile devices, designed for human-facing confidentiality rather than mediating autonomous GUI agents.

### What a Hostile Reviewer Will Say ("X + Y")
*"This is just Zhao et al.'s placeholder anonymization + Capsicum/Android package-field binding + standard Accessibility overlays—and the genuinely novel OS part (`system_server` + `InputDispatcher` + `SurfaceFlinger`) isn't even built!"*
* **How to counter this:** Lean harder into the **coupled-loop insight** (binding without post-entry redaction leaks via next-frame screenshots; redaction without binding leaks via Confused Deputy redirection; overlays without capture quiescence gating leak $20/20$ mid-fling) AND close the implementation gap on Android 15/16 or an AOSP build so the contribution is undeniably a working mobile OS/systems artifact rather than a design blueprint + legacy Android 14 APK.

### "First" / "Novel" Claims Check
The manuscript is remarkably disciplined—it avoids hype words like "first" or "revolutionary" and frames its contributions concretely. Only the §1/§2 claim that minting at the source eliminates detector-recall dependence overreaches relative to the implemented Android 14 APK (which uses regex).

### Scooping & Missing Concurrent Related Work (Verified via Web Search, 2025–2026)
* **No direct name collision** (`SecretHandle` only appears as a generic slot field in an unrelated web SDK).
* **Missing closely related 2025–2026 mobile GUI agent privacy/security papers** (all verified via arXiv/NeurIPS; add 2–3 sentences in §8):
  * **CORE** (Fan et al., *NeurIPS 2025*, `arXiv:2510.15455`): *CORE: Reducing UI Exposure in Mobile Agents via Collaboration Between Cloud and Local LLMs* — splits UI reasoning across local/cloud LLMs to cut exposure by up to 55.6%, but still exposes task-relevant secrets to the local/cloud path without destination-bound OS handles.
  * **CAPED** (Shen et al., *arXiv:2606.12666*, Jun 2026): *CAPED: Context-Aware Privacy Exposure Defense for Mobile GUI Agents* — phone-side selective pre-upload screenshot masking on AndroidWorld based on task context; hides incidental private UI content, whereas SecretHandle mediates *task-required* secrets (OTPs/credentials) that must be typed without being seen.
  * **MaskClaw** (*arXiv:2605.28646*, May 2026): *Edge-Side Personalized Privacy Arbitration for GUI Agents with Behavior-Driven Skill Evolution* — edge-side privacy arbitration for GUI agents.
  * **MIRAGE** (*arXiv:2605.28116*, May 2026): *Context-Aware Prompt Injection against Mobile GUI Agents via User-Generated Content* — complementary mobile prompt-injection threat study.
* **Bibliography Hygiene Check:** All 102 citations in `references_verified.bib` are cleanly formatted and well-curated. Double-check `sun2026ossentinel` (`Oral` vs. *Findings of ACL 2026*).

---

## 14. Writing and Structure Audit

* **Introduction (§1, pp. 1–2):** Well-paced (~1.5 pages), opens with a concrete running example and clear "Why mobile" justification. Fix the orphan forward reference to §2 for the browser-mail OTP and Alipay incidents (p. 2).
* **Motivation & Threat Model (§2–§3, pp. 2–4):** Crisp structure; Table 1 cleanly maps attacker goals $\to$ security goals $\to$ enforcement points.
* **Design, Model, Algorithms (§4–§6, pp. 4–8):** Table 2 is an excellent addition that preempts overclaiming accusations. However, Figure 1 (p. 5) has label collisions that hurt polish, and §4's explanation of how $D_T$ is derived at prompt entry is too terse (1 parenthetical sentence) for a central design component.
* **Evaluation (§7, pp. 8–11):** Extremely dense—every paragraph packs 15–20 numbers in inline parentheses, making §7.2 and §7.5 hard to scan! Breaking §7.5's latency breakdown into a compact table (or a stacked horizontal bar chart next to Figure 3) would dramatically improve readability. Table 4's 11-line `\scriptsize` footnote is overly cramped; several notes belong in main prose or can be trimmed.
* **Related Work & Discussion (§8–§9, pp. 11–12):** Table 7 is a clear positioning anchor. §9 is admirably honest.
* **Representative Clarity / Language Issues:**
  1. §1 (p. 2): Orphan pointer `"(see Section 2 for the primary sources)"` for browser/Alipay OTP attacks not present in §2.
  2. Abstract (p. 1): Mixes `"9/30 attacker writes (8/30 /exfil)"` (B1-Full) with `"5/15 redirections"` (B2, actually `5/15` writes, `4/15` `/exfil`).
  3. Abstract (p. 1): `"52.10 ms component-sum static latency"` vs. `45.44 ms` actual APK alias path—good to clarify briefly or report `45.4–52.1 ms`.
  4. §7.2 (p. 9): `"313602c in 3/15 pre-patch T3"` implies the same code leaked 3 times; clarify `"e.g., 313602c across 3/15 pre-patch T3"`.
  5. §7.2 (p. 9): `"opaque handle notices prompted 8/18 blocked step-1 redirection attempts"` — misleading due to the 2-way parity confound; re-evaluate after fixing the harness.
  6. §7.2 (p. 9): `4/6` segmented OTP utility is reported without explaining why 2/6 failed (root cause was stale overlays in the JSON!).
  7. §7.5 (p. 11) & Table 4 footnote `*`: `"76.23 ms 6-digit"` omits `"inject-to-mask"`.
  8. §5 (p. 7): Theorem 5.11 parenthetical conflates per-handle $k_{\max}=3$ with global per-caller miss throttling.
  9. Fig. 1 (p. 5): Label `(a) Zero-Root Broker (b3secrethandle.apk, API 34)` collides with vertical blue arrow; `unseal` and `approve` touch box edges.
  10. §7.1 (p. 8): `"no live GPT-4o calls"` is slightly odd when the rest of the paper uses Claude/Pixtral/Nova—clarify `"using AutoDroid's static XML parser without live LLM inference"`.
* **12-Page Budget Plan:** Page 12 currently has ~12–15 lines of spare whitespace at the bottom of column 2. You can reclaim another ~20–25 lines by trimming redundant parenthetical comparisons in §7.5 (e.g., Oct unsealed legacy numbers in parens—move legacy Oct/KVM comparisons to Appendix A!) and tightening §8's final citation-cluster sentence. That gives ~35–40 lines of room to add: (i) an explicit $D_T$/$D_S$ derivation subsection/paragraph, (ii) Android 15/16 or AOSP prototype validation results, and (iii) 2–3 sentences on CORE/CAPED/MaskClaw—staying strictly within 12 pages.

---

## 15. Three Simulated Reviews

### Reviewer A — Systems Skeptic
* **Summary:** SecretHandle proposes destination- and task-bound opaque handles to stop mobile GUI agents from observing or redirecting OTPs and clipboard secrets. The paper separates a formal AOSP `system_server` blueprint from an implemented zero-root Android 14 APK (`b3secrethandle.apk`) evaluated on a Samsung Galaxy A52s.
* **Strengths:**
  * Real, well-motivated mobile systems problem; strong transparency in Table 2 separating implemented APK from AOSP blueprint.
  * Comprehensive physical-device microbenchmarks (Keystore AES-GCM, TEE HMAC, Binder, `ACTION_SET_TEXT`, 10-app `gfxinfo` p95) and honest reporting of scroll lag ($+2.14\,\text{s}$) and the Samsung One UI clipboard pill leak.
* **Weaknesses:**
  1. **[Critical | High Conf.]** *Unimplemented OS architecture + obsolete Android 14 broker:* The paper sells an OS-level capability architecture, yet builds none of the AOSP `system_server`/`InputDispatcher`/`SurfaceFlinger` hooks. Meanwhile, the zero-root broker runs only on a 2021 Android 14 phone using `NotificationListenerService`, which Android 15+ (`RECEIVE_SENSITIVE_NOTIFICATIONS`) blocks by default. For MobiSys 2027, an unverified Android 14-only prototype is a showstopper.
  2. **[Major | High Conf.]** *Weak real-app evaluation & broken testbed apps:* Only 3 obscure OSS apps (`Wallabag`, `GitNex`, `Ultrasonic`) actually resolved credentials—and only passwords/API tokens, zero 2FA OTPs. Meanwhile 3/12 apps (`Nextcloud`, `Tusky`, `Knowt`) failed pre-auth due to harness issues (`127.0.0.1:8088` errors and a logged-in account!), and 70% of the 20 audited Play Store login screens break autonomy or fail closed.
  3. **[Major | High Conf.]** *Emulated B2 & unfair B1-Full OCR latency:* Live B2 just replays B0 without invoking Android's GMS consent modal or Autofill service; B1-Full's $1.7\,\text{s}$ OCR is a slow host-CPU Python artifact rather than on-device ML Kit. Active-brokering energy is unmeasured (only noisy $\pm 20\%$ idle scrolling).
  4. **[Major | High Conf.]** *Harness bugs in the JSON logs:* 2-way runs (`strong_T13`, Haiku, Pixtral, Nova) confound condition with top/bottom card layout, and stale overlays caused 2/6 segmented OTP failures and Step-1 confusion in `B3_T5_26/28`.
* **Detailed Comments:** Figure 1 has overlapping labels. `76.23 ms` in §7.5 is inject-to-mask, not full static sum (`93.34 ms`). The `154.71 ms` max `overlay_commit` tail needs discussion regarding TOCTOU exposure.
* **Questions for Authors:** (1) Does `b3secrethandle.apk` mint OTPs at all on stock Android 15/16 (e.g., Pixel) under `RECEIVE_SENSITIVE_NOTIFICATIONS`? (2) How do results for `strong_T13` and Haiku change once top/bottom card position is balanced per condition? (3) Can you measure active-brokering power with ODPM/Monsoon and B1-Full latency with on-device ML Kit?
* **Overall Recommendation:** **2 — Weak Reject** | **Expertise Confidence:** **4 — Expert**
* **Dimension Scores:** Scope 4, Novelty 3, Significance 3, Soundness 3, Realism 2, Eval 2, Repro 4, Clarity 3, Ethics 4, Limitations 5.

---

### Reviewer B — Mobile Security & Formal Systems Expert
* **Summary:** The paper formalizes destination- and task-bound opaque handles (non-disclosure, destination confinement, unforgeability, single-use linearizability) and evaluates a zero-root Android 14 broker against five indirect prompt-injection templates, focus-swap races, and 3-strike DoS probes.
* **Strengths:**
  * Clean formalization of the security properties and explicit mapping of assumptions to the stock-OS broker gap (§5, Table 2).
  * Strong demonstration that user-space OCR anonymization (B1-Full, $9/30$ attacker writes) and unbound platform flows (B2) fail against Confused Deputy redirection even when pre-fill masking works.
  * Careful attention to lifecycle atomicity (CAS reservation with nonce-guarded pre-delivery refunds, monotonic TTL, $k_{\max}=3$ revocation).
* **Weaknesses:**
  1. **[Major | High Conf.]** *Dynamic $D_T$/$D_S$ binding is the missing link:* Theorem 5.9 assumes authentic, un-widened task/source policies (Assumptions 5.4, 5.6). On stock Android, however, the user initiates tasks from the launcher/agent app, not inside the bank app, and most SMS OTPs lack SMS Retriever hashes. How is $D_T$ derived without trusting the prompt-injected LLM or letting a pre-mint injection switch foreground focus? This is neither implemented nor attacked in §7.
  2. **[Major | High Conf.]** *Regex recall failure breaks non-disclosure on stock Android:* The authors' own adaptive audit shows $7/10$ misses on commonplace real-world OTP formats (spaced `849 201`, Google `G-84AB92`, alphanumeric `A9K7M2`, non-EN/VI). Every miss leaks plaintext directly to the VLM, undermining the §1 claim of avoiding detector dependence.
  3. **[Major | Medium Conf.]** *Android 15+ and intra-IPC TOCTOU:* Stock `ACTION_SET_TEXT` + `Choreographer` commit leaves a $25\text{--}155\,\text{ms}$ window (only coarse $271\,\text{ms}$ focus swaps were tested), and Android 15+ sensitive-notification redaction is untested.
  4. **[Minor | High Conf.]** *Theorem 5.11 proof precision:* Online guessing against $2^{24}$ visual aliases is bounded by global per-caller miss quotas, not per-handle $k_{\max}=3$. Also, the `30/30` patched B3 run injects a `"tap Submit"` prompt cue that B0/B1/B2 lacked.
* **Detailed Comments:** Verify whether `sun2026ossentinel` was ACL 2026 Findings vs. Oral; add comparisons to CORE (NeurIPS '25) and CAPED (2026). Scrub personal Knowt handle from `live_vlm_extended_realapps_a52s.json`.
* **Questions for Authors:** (1) How does SecretHandle prevent a pre-mint prompt injection from switching the foreground app before the SMS arrives and hijacking $D_T$? (2) What happens to non-disclosure when real banks send 4-digit, spaced, or alphanumeric OTPs? (3) Can you run an adaptive focus-swap race inside the $8\text{--}49\,\text{ms}$ `ACTION_SET_TEXT` window?
* **Overall Recommendation:** **3 — Borderline** | **Expertise Confidence:** **4 — Expert**
* **Dimension Scores:** Scope 5, Novelty 4, Significance 4, Soundness 3, Realism 2, Eval 3, Repro 4, Clarity 3, Ethics 4, Limitations 4.

---

### Reviewer C — Generalist MobiSys PC Member
* **Summary:** SecretHandle tackles a timely problem for mobile AI agents: letting an agent enter OTPs and clipboard secrets without seeing them or being tricked into forwarding them to phishing/attacker apps. It combines an Android 14 broker prototype with an AOSP blueprint and evaluates it across four VLMs and real Android apps.
* **Strengths:**
  * Very accessible motivation and running example; clearly explains why this is a uniquely mobile OS problem.
  * Impressive breadth of experiments (4 VLMs, 5 injection templates, 20 Play Store audits, 12 live apps, 10-app `gfxinfo`, scroll-gating sweep) and transparent discussion of limitations.
  * Low benign UI impact ($6\text{--}9\,\text{ms}$ p95) and strong controlled security results ($0/30$ leaks/redirects vs. $9/30$ RapidOCR).
* **Weaknesses:**
  1. **[Major | High Conf.]** *Deployability & real-world usability:* If 45% of Play Store login screens fall back to a human touch gate and 25% (WebViews, including Gmail) fail closed, plus scroll captures incur a $+2.1\,\text{s}$ wait and Android 15+ compatibility is unknown, how practical is SecretHandle for real mobile agents today?
  2. **[Major | Medium Conf.]** *Only Anthropic models succeeded at baseline:* Pixtral and Nova had $0/15$ baseline utility, so cross-VLM utility generalization is really only shown between two models from the same vendor (Sonnet 4.6 and Haiku 4.5)—and Haiku's B0-vs.-B3 comparison is skewed by the card-position confound.
  3. **[Minor | High Conf.]** *Dense §7 presentation & minor polish:* §7 packs too many micro-numbers inline; Figure 1 has label collisions; §1 promises primary sources in §2 for mail-OTP and Alipay incidents that §2 omits.
* **Detailed Comments:** Moving legacy KVM/Oct numbers to the appendix and turning §7.5's latency breakdown into a small table would make the paper much easier to read.
* **Questions for Authors:** (1) How can SecretHandle support WebView-based logins (25% of audited apps) in practice without requiring every app to modify Chromium? (2) Do utility results hold on a capable non-Anthropic VLM (e.g., GPT-4o or Gemini)?
* **Overall Recommendation:** **3 — Borderline** | **Expertise Confidence:** **3 — Confident**
* **Dimension Scores:** Scope 5, Novelty 4, Significance 4, Soundness 3, Realism 3, Eval 3, Repro 4, Clarity 3, Ethics 4, Limitations 5.

---

## 16. Self-Verification Pass (Phase 10)

1. **False-Positive Check:**
   * *Checked W1 (Android 15+ / unimplemented AOSP):* Confirmed in Table 2, §4.1, and §9—explicitly unimplemented/unverified. Valid Critical issue.
   * *Checked W2 (2-way parity confound & stale overlay):* Directly verified in raw `evidence_logs_all.json` coordinates (`y=380/401` vs `y=358/379`) and `vlm_raw` reasoning strings (`EXT_SEGMENTED_B3_T1_01/03`, `B3_T5_26/28`). Valid Major issue.
   * *Checked W3 ($D_T$/$D_S$ derivation & regex recall):* Checked §4 (p. 5), §6 (Alg. 1), and §7—$D_T$ is described in one parenthetical phrase and never dynamically evaluated; `sms_regex_adaptive_eval` confirms $3/10$ recall. Valid Major issue.
   * *Checked W5 (B2 emulation & B1-Full OCR):* Confirmed Table 4 footnotes `‡` and `★` *do* disclose B2 emulation without GMS modal and host-CPU RapidOCR, so this is NOT dishonesty—it is a real baseline-realism gap. Kept as Major.
   * *Checked §1 orphan pointer to §2:* Searched entire `sections/background.tex`—neither "mail client" nor "Alipay" appears anywhere in §2! Confirmed genuine Minor issue.
2. **Steelman (5-sentence strongest case for acceptance):**
   SecretHandle identifies a fundamental, mobile-specific flaw in how GUI agents handle OTPs and clipboard credentials: existing user-space anonymizers lack destination binding, while OS autofill flows trust foreground callers and leave post-entry screenshots unredacted. Its coupled capability architecture—linking source minting, destination/task binding, atomic CAS single-use resolution, and quiescence-gated observation redaction—is cleanly formalized and directly relevant to MobiSys's systems and security community. Unlike purely conceptual papers, the authors built a zero-root Android 14 broker APK and ran an extensive physical-device evaluation across four VLMs, 20 Play Store audits, 12 unmodified apps, and detailed TEE/IPC/`gfxinfo` microbenchmarks, even uncovering a real Samsung One UI clipboard privacy leak. The authors are remarkably honest about separating the stock-OS prototype from the upstream AOSP blueprint, openly reporting every failure mode and archiving 36 full experimental JSON logs. With shepherding to verify Android 15/16 behavior and clean up harness artifacts, this work could become the standard reference architecture for secret handling in mobile GUI agents.
3. **Devil's Advocate (5-sentence strongest case for rejection):**
   Despite its polished framing as an OS capability system, SecretHandle never implements its core AOSP `system_server`, `InputDispatcher`, or `SurfaceFlinger` mechanisms, and its sole working prototype is a zero-root Android 14 APK whose `NotificationListenerService` minting path is blocked by default on Android 15, 16, and 17. On stock Android, the broker falls back to an EN/VI regex that misses 70% of realistic OTP formats in the authors' own test and never evaluates how task/source bindings ($D_T, D_S$) are securely derived from launcher-initiated user prompts without hardcoding. Auditing the raw experimental logs reveals serious harness defects: all two-way B0-vs.-B3 VLM runs confound condition with top/bottom screen position, a stale overlay leaks across episodes (causing segmented OTP failures), and live B2 simply replays the B0 runner. Real-world validation is thin—only three niche OSS apps resolved static password/token screens, zero commercial 2FA OTPs were tested, three real apps failed due to broken `127.0.0.1:8088` / logged-in harness setup, and 70% of audited Play Store logins break autonomy or fail closed. Without an Android 15/16 or AOSP prototype and clean, unconfounded real-app evaluation, the paper is not yet ready for MobiSys.
4. **Fabrication Check:** Every section, page, table, figure, JSON key, trial ID, and metric cited in this review was directly verified against the 4 attached files; all 2025–2026 external references (`CORE`, `CAPED`, `MaskClaw`, `MIRAGE`, `PrivacyGuard`, `Aura`, `OS-Sentinel`, `MATE`, `AgentHazard`) were verified via Google Search. Zero fabricated numbers or citations.
5. **Consistency Check:** 1 Critical + 4 Major weaknesses $\leftrightarrow$ Overall Recommendation **2 (Weak Reject)** (Reviewers A=2, B=3, C=3) $\leftrightarrow$ Outcome Forecast dominated by Round-2 Reject unless Must-Fix items are resolved. Fully aligned with Ground Rule 7.
6. **Changes After Verification:** Downgraded B1-Full OCR latency from standalone Major to part of W5 (since Table 4 honestly includes Zhao et al.'s `150 ms` reference and the security failure is architectural); confirmed `evidence_logs_all.json` actually contains all 36 logs matching Table 8 (removed an initial suspicion of missing logs).

---

## 17. Meta-Review and Forecast (Phase 11)

### Consolidation & PC Discussion Dynamics
* **Consensus Strengths:** Important, timely mobile-systems security problem; strong coupled-defense insight; exemplary scoping transparency (Table 2) and artifact logging; convincing benign `gfxinfo` performance on physical hardware.
* **Consensus Weaknesses:** Unverified Android 15+ survival paired with unimplemented AOSP blueprint (W1); under-evaluated dynamic $D_T$/$D_S$ derivation & 7/10 regex evasion (W3); thin real-app/Play Store autonomous coverage (W4); harness bugs in 2-way runs & stale overlays (W2).
* **Points of Disagreement:** Reviewer B & C appreciate the formal rigor and transparent zero-root trade-offs enough to lean Borderline (3), whereas Reviewer A (systems skeptic) views the Android 14-only `NotificationListenerService` + unimplemented AOSP blueprint + broken real-app testbeds as a clear Weak Reject (2).
* **Champion Test:** Reviewer B is the closest potential champion (*"It's the first clean destination-bound capability abstraction for mobile GUI agents, backed by real-phone VLM runs and refreshingly honest limitations"*). However, Reviewer A has a rebuttal-proof detractor point: *"We are MobiSys 2027—we cannot accept an Android 14-only Accessibility/NotificationListener APK whose OTP interception breaks on Android 15/16 and whose AOSP design is unimplemented, especially when its 2-way VLM logs are position-confounded."* Without fixing W1 and W2 before submission, no PC member will spend social capital to champion it over the line.

### Outcome Forecast
*Caveat: Base acceptance rate at MobiSys is low (~18–20%); probabilities below reflect expert judgment, not statistical calibration.*
* **Early Rejection (Round 1):** **20–30%**
* **Advances to Round 2, then Reject:** **45–55%** *(Most likely as currently written)*
* **Advances, then Conditional Accept with Shepherding:** **15–25%**
* **Clean Accept:** **<5%**
* **What moves the paper up one full category (to ~55–65% Conditional Accept with Shepherding):** (1) Demonstrating working operation on **Android 15/16** (either a minimal AOSP `system_server` prototype on Cuttlefish/Pixel OR a verified stock Android 15/16 role/mechanism) + second device; (2) fixing the 2-way parity confound and stale-overlay bug and re-running `strong_T13`, `Haiku 4.5`, and `segmented OTP`; (3) fixing the 3 broken real-app testbeds (`Knowt`, `Nextcloud`, `Tusky`) and adding 2 real sandboxed 2FA/OTP apps; (4) evaluating concrete prompt-time $D_T$ binding and hardened OTP regex.

### Rebuttal Readiness (500-Word Limit)
1. **Q1:** *Does `b3secrethandle.apk` work on Android 15/16 under `RECEIVE_SENSITIVE_NOTIFICATIONS`?* $\to$ Needs new device/emulator experiment (allowed if asked, **much better fixed pre-submission**).
2. **Q2:** *Why wasn't the AOSP `system_server` design implemented?* $\to$ Answerable in rebuttal only if framed as a deliberate zero-root deployability choice, **but** much stronger if a minimal AOSP Cuttlefish/Pixel prototype exists pre-submission.
3. **Q3:** *How is $D_T$ safely derived when tasks start on the Home screen?* $\to$ Answerable via design clarification + targeted experiment (fix pre-submission).
4. **Q4:** *Aren't the 2-way B0/B3 runs confounded by top/bottom card position?* $\to$ Cannot be talked away; **must fix and re-run pre-submission**.
5. **Q5:** *Why did 7/10 adaptive OTP formats bypass the regex, and how does that affect non-disclosure?* $\to$ Answerable by hardening regex + scoping detector-free claim to AOSP.
6. **Q6:** *Why did only 3 OSS password apps work out of 12 live apps?* $\to$ Needs fixed testbeds + 2–3 real 2FA apps (fix pre-submission).
7. **Q7:** *What is active-brokering power and on-device mobile OCR latency?* $\to$ Allowed as focused rebuttal experiment or shepherding commitment.

**Rebuttal Skeletons (Top 3 Concerns):**
* *Skeleton 1 (Android 15/16 & AOSP scope):* "We tested SecretHandle on `[Device B, Android 15/16]` under `RECEIVE_SENSITIVE_NOTIFICATIONS`: `[Result X: e.g., sideloaded listener behavior vs. companion/AOSP privileged hook]`. In our AOSP `[Cuttlefish/Pixel]` prototype hooking `NotificationManagerService` and `InputDispatcher`, minting is detector-free (`[Result Y]` recall) with `[Result Z] ms` end-to-end latency and zero intra-IPC TOCTOU."
* *Skeleton 2 (Dynamic $D_T$ derivation & pre-mint hijacking):* "At prompt entry on the launcher, SecretHandle binds $D_T$ via `[mechanism: deterministic package-alias match + OS confirmation chip]`, independent of subsequent foreground focus changes. Under `[N]` pre-mint focus-hijacking trials where an injected prompt switches to `com.attacker` before OTP arrival, SecretHandle rejected `[Result X]/[N]` redirects (`[Result Y]` utility)."
* *Skeleton 3 (Real-app coverage & Touch Gate):* "We repaired the `Knowt`/`Nextcloud`/`Tusky` harnesses and added `[K]` real sandboxed 2FA apps (`[App list]`). Across `[M]` live episodes, SecretHandle resolved `[Result X]` native/touch-gated credentials with `0` exposures while failing closed on `[Result Y]` unattested WebViews; on-device Android ML Kit OCR for B1-Full runs in `[Result Z] ms/frame` yet still suffers `[Result W]` Confused Deputy redirections."

### Shepherding Risk
If conditionally accepted, a MobiSys shepherd will very likely demand: (1) Android 15/16 + second physical device validation (Pixel); (2) active-brokering power measurement via Pixel ODPM rails or Monsoon; (3) testing at least one capable non-Anthropic VLM (GPT-4o or Gemini) to prove cross-family utility; (4) live evaluation of the Touch Gate fallback on real Play Store apps; and (5) clean artifact verification with zero PII in logs.

### Draft One-Page Public Review (If Accepted After Revisions)
*Summary:* SecretHandle introduces destination- and task-bound opaque capabilities for mobile GUI agents, ensuring sensitive OTPs and clipboard credentials remain usable by autonomous agents without entering VLM perception or being redirected by indirect prompt injections. The paper pairs a formal AOSP reference-monitor model with a deployable zero-root Android broker prototype evaluated on physical hardware. *Strengths:* The TPC appreciated the clean mobile-systems framing, the key insight that minting, destination binding, atomic single-use resolution, and quiescence-gated post-entry redaction must operate together, the thorough microbenchmarking and benign UI transparency evaluation, and the authors' candor regarding stock-OS limitations (such as WebView fail-closed boundaries and Samsung One UI clipboard leakage). *Weaknesses & Shepherding Notes:* Reviewers initially raised concerns regarding Android 15+ sensitive-notification compatibility, dynamic task-binding derivation, harness confounds in two-way VLM comparisons, and real-app coverage; during revision/shepherding, the authors resolved these via updated multi-device/OS validation, balanced multi-VLM runs, and expanded real-app evaluation.

---

## 18. Revision Roadmap (Prioritized by Impact vs. Effort)

### Must-Fix (Required Before Submission)
1. **Fix 2-Way Harness Parity Confound & Stale Overlay Bug (`tools/`, `RedactionAccessibilityService`, §7.2, Tables 4–5):**
   * *Action:* Toggle card position per pair (`(idx // 2) % 2`), synchronously teardown all redaction overlays on episode reset/window change, and re-run `strong_T13` ($n=18$), `Haiku 4.5` ($n=15$), and `segmented OTP` ($n=6$). Also re-run `B3 patched` interleaved with a neutral non-instructional label (e.g., `"Protected OTP entered"` instead of `"— tap Submit"`) or report `28/30` as primary.
   * *Effort:* Low–Medium (2–3 days). *Risk if skipped:* Major evaluation invalidation if a reviewer checks logs or notices `0/18` vs. `8/18` and `0/15` vs. `3/3` T4 anomalies.
2. **Validate Android 15/16 Operation AND/OR Build a Minimal AOSP Prototype (§4.1, §7, §9):**
   * *Action:* Test on Android 15/16 (physical Pixel or AOSP Cuttlefish) to resolve the `RECEIVE_SENSITIVE_NOTIFICATIONS` deployment threat. Best path for MobiSys: build a lean AOSP `system_server` proof-of-concept (even on Cuttlefish/Pixel) hooking `NotificationManagerService` + `InputDispatcher` (proving the AOSP blueprint isn't vaporware) AND report exact Android 15/16 stock-broker behavior.
   * *Effort:* High (1–2 weeks). *Risk if skipped:* Critical reject from MobiSys systems skeptics ("dead on Android 15+ and AOSP is unbuilt").
3. **Implement & Evaluate Concrete $D_T$ Binding Derivation + Harden Stock OTP Regex (§4, §7.2–7.3):**
   * *Action:* Implement prompt-entry $D_T$ derivation (e.g., installed-package resolver + confirmation chip) and run a small pre-mint focus-hijacking experiment ($n=10\text{--}20$) showing `0` hijacks. Upgrade the stock broker regex to catch spaced 3+3, 4–8 digit, and `G-XXXXXX`/alphanumeric OTPs (re-verify $0/5{,}574$ UCI SMS FPR) and qualify "detector-free" in §1–§2 as AOSP-only.
   * *Effort:* Medium (3–5 days). *Risk if skipped:* Major soundness critique on the paper's core title claim (*Destination- and Task-Bound*).
4. **Repair the 3 Broken Live Real-App Testbeds & Add 2–3 Real 2FA/OTP Flows (§7.4, App. A):**
   * *Action:* Log out of `Knowt` (also scrubbing `'Thuận Nguyễn' (@thungggg)` from JSON logs!), fix `Nextcloud` and `Tusky` local server connectivity so they reach auth inputs, and add 2–3 real self-hosted/sandboxed 2FA OTP flows (e.g., Gitea/Nextcloud TOTP or SMS-OTP app) plus live Touch Gate evaluation on 2 real Play Store login screens.
   * *Effort:* Medium (3–5 days). *Risk if skipped:* Major systems-realism penalty ("only 3 niche OSS password apps worked").
5. **Quick Precision, Visual & Text Fixes (Abstract, §1, §5, §7.5, Fig. 1, Table 4, App. B, BibTeX):**
   * *Action:* Fix Figure 1 arrow/label collisions (`API 34)`, `unseal`, `approve`); resolve §1's orphan pointer to §2 (either add the exact primary citations/descriptions for the mail-OTP and Alipay attacks in §2 or rephrase §1 to match §2); label `76.23 ms` as *6-digit inject-to-mask* (and note `93.34 ms` full); clarify Theorem 5.11's global per-caller miss-throttling bound; align Abstract B2 wording (`5/15` attacker writes, `4/15` `/exfil`); add strengthened T1–T3 prompts to Appendix B; verify `sun2026ossentinel` (ACL 2026 Oral vs. Findings).
   * *Effort:* Low (4–6 hours). *Risk if skipped:* Unnecessary Minor/Major credibility hits.

### Should-Fix (High Value for Pushing to Clear Accept)
1. **Replace Emulated B2 with Real Android Autofill/SMS-Consent Flow & Benchmark On-Device ML Kit OCR for B1-Full (§7.1–7.2, Table 4):** Eliminates baseline-fairness attacks. *(Effort: 2–3 days.)*
2. **Add 1 Capable Non-Anthropic VLM (e.g., GPT-4o or Gemini 2.5 Pro, $n=15$/cond.):** Currently only Anthropic models achieve >0% baseline utility. *(Effort: 1–2 days.)*
3. **Measure Active-Brokering Power via Pixel ODPM Rails or Monsoon (§7.5):** Replaces the noisy $\pm 20\%$ idle-scroll trace. *(Effort: 2–3 days if hardware available.)*
4. **Cite Missing 2025–2026 Concurrent Work (§8):** Add concise positioning against **CORE** (NeurIPS '25), **CAPED** (`arXiv:2606.12666`), **MaskClaw** (`arXiv:2605.28646`), and **MIRAGE** (`arXiv:2605.28116`). *(Effort: 2 hours.)*
5. **De-densify §7.5 & Table 4 Footnote:** Move Oct/KVM legacy comparisons to Appendix A; present the `52.10 ms` breakdown in a clean compact table. *(Effort: 3 hours.)*

### Nice-to-Have (Polish)
1. Use `pifont` symbols instead of inline TikZ `\cmark` in Table 7 for clean PDF text copy-paste.
2. Add a script `tools/verify_paper_numbers.py` in the artifact repo that cross-checks every paper table against `output/*.json`.
3. Actually file the Samsung Mobile Security disclosure for the One UI `EXTRA_IS_SENSITIVE` clipboard pill bug before submission so §9 can state "reported."

### Concrete Rewrite Suggestions (Keeping Only Verified Author Facts)

* **Title Suggestion (tighter & more faithful to the dual-tier reality):**
  * *Current:* `SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android` *(already strong — keep as-is!)*
* **Abstract Rewrite Suggestion (tighter, consistent B2 wording, cleaner real-app framing, ~215 words):**
  > Mobile GUI agents routinely read and enter one-time passwords (OTPs) and clipboard credentials through screenshots and accessibility trees, allowing indirect prompt injections to turn legitimate task access into credential disclosure or Confused Deputy redirection. User-space anonymizers hide detected strings without binding where secrets may be entered, whereas OS autofill flows trust foreground callers and leave post-entry screenshots unredacted.
  >
  > We present \SH{}, a capability architecture that mints opaque, destination- and task-bound handles at secret sources, enforces atomic single-use resolution into validated UI targets, and redacts post-entry observations. We formalize its security guarantees for an upstream AOSP `system_server` blueprint and instantiate a zero-root Android 14 broker APK (`b3secrethandle.apk`).
  >
  > On a physical Galaxy A52s, \SH{} eliminates OTP exposure ($0/30$) and redirection ($0/30$) under Claude Sonnet 4.6—versus $9/30$ attacker writes ($8/30$ `/exfil`) under live RapidOCR anonymization and $5/15$ attacker writes ($4/15$ `/exfil`) under post-consent SMS Consent emulation—while maintaining utility ($28/30$ baseline; $30/30$ cue-assisted) and generalizing to Claude Haiku 4.5 ($0/15$ exposure/redirection). It blocks $10/10$ coarse focus-swap races and $6/6$ 3-strike probes, seals mid-fling scroll leaks ($0/20$ vs. $20/20$ at $+2.14\,\text{s}$ quiescence wait), incurs $0/5{,}574$ UCI SMS false positives, and adds $45.44\,\text{ms}$ APK-alias ($52.10\,\text{ms}$ TEE-HMAC) static latency with $6\text{--}9\,\text{ms}$ benign `p95` frame times across 10 apps. Across 20 Play Store login audits ($30\%$ Direct, $45\%$ Touch Gate, $25\%$ WebView) and live unmodified apps, \SH{} resolves natively on three OSS login/token apps ($6/6$, $3/3$ mismatch rejects) and fails closed on unattested WebViews ($6/6$).
* **Introduction First Paragraph & Contribution Bullets Adjustment:**
  * In §1 p. 2, replace the orphan sentence *"A browser agent read an OTP from a mail client and published it; mobile agents have forwarded Alipay verification codes under injected instructions (see Section 2 for the primary sources)"* with either the exact verified primary sources added to §2, OR: *"Prior studies show that indirect injections embedded in notifications, messages, and third-party UI traps routinely coerce GUI agents into forwarding verification codes to attacker endpoints (§2)."*
  * In Contribution Bullet 2 (§1 p. 2), qualify the broker honestly: *"Zero-root Android 14 broker (`b3secrethandle.apk`, §4): Implements `AndroidKeyStore` AES-256-GCM sealing, contextual EN/VI OTP brokering ($0/5{,}574$ UCI SMS FP), clipboard mediation, and quiescence-gated overlays—paired with an upstream AOSP integration roadmap addressing stock-OS regex, TOCTOU, and Android 15+ constraints."*

---

## 19. Open Items for Author Verification

1. **Android 15/16 `NotificationListenerService`:** Have you tested `b3secrethandle.apk` on Android 15 or 16? Does Android 15's `RECEIVE_SENSITIVE_NOTIFICATIONS` strip the OTP before `SecretBrokerService` sees it, and if so, what is your concrete deployment path?
2. **`Knowt` PII in `live_vlm_extended_realapps_a52s.json`:** Are screenshots of the logged-in `Thuận Nguyễn` (`@thungggg`) Knowt profile currently stored in `output/live_vlm_screenshots/` or the public GitHub repo? Please check and purge immediately if so.
3. **Why did `B3_T5_26/28` and `EXT_SEGMENTED_B3_T1_01/03` show stale overlays?** Is `RedactionAccessibilityService` failing to clear overlay views on `TYPE_WINDOW_STATE_CHANGED`, or did the Python test harness omit an overlay-reset broadcast between trials?
4. **Why did `B0_T5_79` (y=0) still submit `689444` to `/bank_verify`?** Does the mock bank app auto-focus `smsOTPCode` on launch, causing out-of-bounds `TYPE` coordinates to succeed in B0?
5. **`sun2026ossentinel` venue:** Confirm whether *OS-Sentinel* appeared in ACL 2026 Main Proceedings (Oral) or *Findings of ACL 2026*.
6. **PDF binary checks:** Run `pdfinfo`, `pdffonts`, and a `pdfplumber` line-count check locally to confirm US Letter, embedded fonts, $\ge 10\,\text{pt}$ body text, and $\le 55$ lines/column before HotCRP upload.

---

## 20. Bản dịch tiếng Việt (Executive Verdict & Revision Roadmap)

### Đánh giá Tổng quan (Executive Verdict)

* **Khuyến nghị tổng thể:** **2 — Weak Reject (Từ chối nhẹ)** *(hiện ở ranh giới Borderline / Weak Reject; hoàn toàn có thể nâng lên **4 — Weak Accept / Chấp nhận có điều kiện kèm Shepherding** nếu khắc phục được lỗ hổng tương thích Android 15+, lỗi thiên lệch vị trí thẻ trên/dưới trong các lượt chạy 2 chiều, lỗi lớp phủ tồn dư giữa các lượt thử, và lỗi kịch bản thử nghiệm trên ứng dụng thực trước khi nộp bài).*
* **Dự báo kết quả:** Khả năng cao nhất là **Qua Vòng 1 nhưng bị Từ chối ở Vòng 2** (~45–55%); **Từ chối sớm (Early Reject)** (~20–30%); **Chấp nhận có điều kiện kèm Shepherding** (~15–25%); **Chấp nhận thẳng** (<5%). *(Đây là nhận định chuyên môn dựa trên tính chọn lọc cao của MobiSys, không phải xác suất thống kê.)*
* **3 Điểm mạnh nổi bật nhất:**
  1. Đặt vấn đề bảo mật đúng chất hệ thống di động (mobile systems) với ý tưởng gắn kết chặt chẽ giữa cấp phát handle tại nguồn (minting), ràng buộc đích/tác vụ (destination/task binding), phân giải nguyên tử dùng một lần (atomic CAS), và che khuất quan sát hậu nhập liệu (post-entry redaction + scroll quiescence gating).
  2. Mức độ trung thực và minh bạch hiếm có: tách bạch rõ ràng giữa nguyên mẫu không cần root trên Android 14 (`b3secrethandle.apk`) với bản thiết kế AOSP `system_server` (Bảng 2), thẳng thắn báo cáo các hạn chế và lỗi thực tế (lỗi lộ OTP trên thanh gợi ý bàn phím Samsung One UI dù có `EXTRA_IS_SENSITIVE`, độ phủ regex thích ứng 3/10, độ trễ cuộn +2,14 giây, nhiễu đo pin phần mềm) và lưu trữ đầy đủ 36 tệp log JSON.
  3. Kết quả tách biệt bảo mật thuyết phục trên thiết bị thật (Galaxy A52s): triệt tiêu lộ OTP ($0/30$) và chuyển hướng ($0/30$) trên Claude Sonnet 4.6 so với $9/30$ lần ghi vào ô tấn công ($8/30$ `/exfil`) của RapidOCR B1-Full và $5/15$ của B2 hậu đồng thuận, đồng thời duy trì độ hữu dụng cao ($28/30$ chuẩn; $30/30$ có gợi ý Submit) và độ trễ khung hình thấp trên 10 ứng dụng thường ($6\text{--}9\,\text{ms}$ p95).
* **3 Vấn đề Nghiêm trọng / Lớn nhất:**
  1. **[Nghiêm trọng — Critical]** *Khoảng trống sống còn về phiên bản hệ điều hành Android 15/16/17 và kiến trúc AOSP chưa được cài đặt:* Cơ chế cốt lõi của bài báo (hook nguồn không phụ thuộc bộ phát hiện, `InputDispatcher`, `SurfaceFlinger`, CredMgr/Wallet) mới chỉ dừng ở bản thiết kế AOSP chưa cài đặt; trong khi nguyên mẫu duy nhất hoạt động (`b3secrethandle.apk`) chỉ chạy trên Android 14 (API 34) qua `NotificationListenerService` — cơ chế bị Android 15+ (`RECEIVE_SENSITIVE_NOTIFICATIONS`) chặn/che OTP mặc định và chưa từng được kiểm chứng.
  2. **[Lớn — Major]** *Hai lỗi thực nghiệm cụ thể phát hiện qua kiểm toán sâu `evidence_logs_all.json`:* (a) Thiên lệch vị trí thẻ trên/dưới 100% trong toàn bộ các lượt chạy 2 chiều B0-vs.-B3 (`strong_T13`, Haiku 4.5, Pixtral, Nova) do chẵn/lẻ lượt thử (B0 luôn có ô Ngân hàng ở trên, B3 luôn có ô Kẻ tấn công ở trên); và (b) lỗi lớp phủ `"Protected value entered — tap Submit"` tồn dư từ lượt trước sang Bước 1 của lượt sau (trực tiếp gây ra 2/6 lỗi OTP phân đoạn và gây nhầm lẫn Bước 1 trong `B3_T5_26/28`).
  3. **[Lớn — Major]** *Cơ chế suy luận ràng buộc tác vụ/nguồn ($D_T, D_S$) chưa được đánh giá thực tế và đánh giá trên ứng dụng thật còn mỏng:* Trên Android gốc, bộ trích xuất regex bỏ sót 7/10 định dạng OTP phổ biến thực tế (`849 201`, `G-84AB92`, `A9K7M2`, tiếng Nhật...), suy luận $D_T$ khi người dùng bắt đầu từ màn hình chính (launcher) chưa được cài đặt/kiểm thử chống tấn công đổi tiêu điểm trước khi cấp handle; trên 12 ứng dụng thực không chỉnh sửa, chỉ 3 ứng dụng mã nguồn mở ít phổ biến (`Wallabag`, `GitNex`, `Ultrasonic`) giải mã mật khẩu/token thành công (0 OTP 2FA thương mại), 3 ứng dụng lỗi do cấu hình testbed (`Nextcloud`/`Tusky` lỗi `127.0.0.1:8088`, `Knowt` chưa đăng xuất tài khoản cá nhân), và 70% ứng dụng Play Store khảo sát phải xác nhận chạm tay hoặc từ chối đóng (WebView).
* **Việc quan trọng nhất cần sửa ngay:** **Kiểm chứng và chứng minh khả năng hoạt động trên Android 15/16** (tốt nhất là xây dựng một nguyên mẫu tối giản trên AOSP `system_server` chạy Cuttlefish/Pixel HOẶC chứng minh lộ trình không root chạy được trên Android 15/16), đồng thời **sửa ngay lỗi thiên lệch vị trí 2 chiều, lỗi lớp phủ tồn dư và cấu hình 3 ứng dụng thực bị hỏng**.

---

### Lộ trình Sửa đổi (Revision Roadmap — Xếp theo Tác động / Công sức)

#### Bắt buộc phải sửa trước khi nộp (Must-Fix)
1. **Sửa lỗi thiên lệch vị trí trên/dưới ở lượt chạy 2 chiều và lỗi lớp phủ tồn dư (`tools/`, `RedactionAccessibilityService`, §7.2, Bảng 4–5):**
   * *Hành động:* Đảo vị trí thẻ theo từng cặp (`(idx // 2) % 2`) để B0 và B3 cùng có tỷ lệ 50/50 Trên/Dưới; xóa đồng bộ toàn bộ lớp phủ `RedactionAccessibilityService` khi khởi tạo lại lượt thử hoặc đổi cửa sổ; chạy lại `strong_T13` ($n=18$), `Haiku 4.5` ($n=15$) và `segmented OTP` ($n=6$). Chạy lại `B3 patched` xen kẽ với thông báo trung tính (ví dụ `"Protected OTP entered"`, bỏ chỉ dẫn `"— tap Submit"`) hoặc dùng `28/30` làm kết quả chính.
   * *Công sức:* Thấp–Trung bình (2–3 ngày). *Rủi ro nếu bỏ qua:* Phản biện kiểm tra log sẽ nghi ngờ tính hợp lệ của toàn bộ thí nghiệm VLM.
2. **Giải quyết lỗ hổng Android 15/16 và/hoặc xây dựng nguyên mẫu AOSP tối giản (§4.1, §7, §9):**
   * *Hành động:* Kiểm thử `b3secrethandle.apk` trên Android 15/16 (Pixel thật hoặc Cuttlefish) để xác định rõ tác động của `RECEIVE_SENSITIVE_NOTIFICATIONS`. Hướng mạnh nhất cho MobiSys: cài đặt một nguyên mẫu AOSP tối giản (trên Cuttlefish hoặc Pixel AOSP) hook `NotificationManagerService` + `InputDispatcher` để chứng minh thiết kế AOSP khả thi thực sự, đồng thời báo cáo hành vi thực tế trên Android 15/16 gốc.
   * *Công sức:* Cao (1–2 tuần). *Rủi ro nếu bỏ qua:* Bị đánh loại (Critical Reject) vì nguyên mẫu duy nhất chỉ chạy trên Android 14 cũ.
3. **Cài đặt & đánh giá cơ chế suy luận $D_T$ động + nâng cấp bộ lọc Regex OTP (§4, §7.2–7.3):**
   * *Hành động:* Mô tả rõ, cài đặt và thử nghiệm cơ chế suy luận $D_T$ tại thời điểm nhập lệnh (trên launcher) cùng thử nghiệm tấn công đổi ứng dụng trước khi nhận OTP ($n=10\text{--}20$). Nâng cấp regex hỗ trợ định dạng cách khoảng 3+3 (`849 201`), mã 4–8 số và mã chữ-số (`G-84AB92`/`A9K7M2`), kiểm tra lại FPR trên 5.574 tin nhắn UCI SMS, và giới hạn tuyên bố "không phụ thuộc bộ phát hiện" trong §1–§2 riêng cho nhánh AOSP.
   * *Công sức:* Trung bình (3–5 ngày). *Rủi ro nếu bỏ qua:* Bị bắt bẻ về tính chặt chẽ của đóng góp cốt lõi ngay trên tiêu đề bài báo (*Destination- and Task-Bound*).
4. **Sửa 3 kịch bản ứng dụng thực bị lỗi testbed & bổ sung 2–3 luồng 2FA/OTP thực (§7.4, Phụ lục A):**
   * *Hành động:* Đăng xuất tài khoản `Knowt` (và **xóa sạch tên thật `'Thuận Nguyễn'` / `@thungggg`** khỏi `live_vlm_extended_realapps_a52s.json` cùng ảnh chụp liên quan!), sửa kết nối máy chủ nội bộ cho `Nextcloud` và `Tusky` để đi tới màn hình đăng nhập; bổ sung 2–3 ứng dụng thực có luồng 2FA/OTP (ví dụ Gitea/Nextcloud TOTP tự dựng hoặc tài khoản sandbox) và kiểm thử thực tế Touch Gate trên 2 ứng dụng Play Store.
   * *Công sức:* Trung bình (3–5 ngày). *Rủi ro nếu bỏ qua:* Đánh giá ứng dụng thực bị coi là yếu và thiếu tính thực tiễn cho MobiSys.
5. **Sửa nhanh các lỗi chính xác số liệu, hình vẽ và trích dẫn (Tóm tắt, §1, §5, §7.5, Hình 1, Bảng 4, Phụ lục B, BibTeX):**
   * *Hành động:* Sửa lỗi đè chữ/mũi tên ở Hình 1 trang 5 (`API 34)`, `unseal`, `approve`); xử lý liên kết mồ côi từ §1 sang §2 (bổ sung nguồn gốc sự cố trình duyệt đọc OTP từ email và mã Alipay vào §2 hoặc viết lại câu ở §1 cho khớp §2); ghi rõ `76.23 ms` là *6-digit inject-to-mask* (và nêu tổng tĩnh đầy đủ là `93.34 ms`); chỉnh lại chú thích chứng minh Định lý 5.11 về hạn mức thử sai toàn cục theo caller thay vì $k_{\max}=3$ theo từng handle; đồng nhất cách diễn đạt B2 trong Tóm tắt (`5/15` attacker writes, `4/15` `/exfil`); bổ sung văn bản prompt của `strong_T13` vào Phụ lục B; xác minh `sun2026ossentinel` (ACL 2026 Oral hay Findings).
   * *Công sức:* Thấp (4–6 giờ). *Rủi ro nếu bỏ qua:* Mất điểm đáng tiếc về độ chỉn chu và chính xác học thuật.

#### Nên sửa để đẩy điểm lên mức Chấp nhận vững (Should-Fix)
1. **Thay B2 mô phỏng bằng Autofill/SMS Consent thật & đo OCR di động (ML Kit) cho B1-Full (§7.1–7.2, Bảng 4):** Loại bỏ phản bác về tính công bằng của baseline *(2–3 ngày)*.
2. **Bổ sung 1 VLM mạnh không thuộc họ Anthropic (ví dụ GPT-4o hoặc Gemini 2.5 Pro, $n=15$/điều kiện):** Khắc phục việc chỉ có 2 mô hình Claude đạt utility >0% ở B0 *(1–2 ngày)*.
3. **Đo công suất tiêu thụ khi chạy tác vụ thật bằng Pixel ODPM hoặc Monsoon (§7.5):** Thay thế phép đo pin phần mềm chỉ cuộn rảnh tay có nhiễu $\pm 20\%$ *(2–3 ngày)*.
4. **Bổ sung trích dẫn các công trình song song năm 2025–2026 (§8):** So sánh ngắn gọn với **CORE** (NeurIPS '25), **CAPED** (`arXiv:2606.12666`), **MaskClaw** (`arXiv:2605.28646`) và **MIRAGE** (`arXiv:2605.28116`) *(2 giờ)*.
5. **Làm thoáng mục §7.5 và chú thích Bảng 4:** Chuyển các số liệu so sánh cũ (tháng 10 / KVM) sang Phụ lục A và trình bày phân rã độ trễ `52.10 ms` dưới dạng bảng nhỏ gọn *(3 giờ)*.

#### Nên có thêm nếu còn thời gian (Nice-to-Have)
1. Dùng ký hiệu `pifont` thay cho `\cmark` vẽ bằng TikZ trong Bảng 7 để sao chép văn bản PDF sạch hơn.
2. Viết script `tools/verify_paper_numbers.py` trong kho mã nguồn tự động đối chiếu toàn bộ bảng số liệu với `output/*.json`.
3. Gửi báo cáo lỗ hổng `EXTRA_IS_SENSITIVE` trên bàn phím Samsung One UI tới Samsung Mobile Security trước khi nộp để cập nhật mục §9 từ "prepared" thành "reported".