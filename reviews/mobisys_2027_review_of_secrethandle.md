# ACM MobiSys 2027 Pre-Submission Review: SecretHandle

## 1. Header & Review Metadata

- **Paper Title (PDF/LaTeX):** _SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile Agents — AOSP Architecture and Android 14 Broker_  
  _(Note: Author-provided context lists a slightly different title: "SecretHandle: OS-Minted, Destination- and Task-Bound Opaque Secrets for Android Mobile AI Agents".)_
- **Mode:** A (Full pre-submission review)
- **Track:** Regular full paper (Single-blind, 6 authors declared)
- **Review Stance:** Balanced (rigorous MobiSys TPC standard)
- **Output Language:** English + Vietnamese executive verdict and must-fix list
- **Assumptions Made (proceeding directly per author request):**
  - The attached `SecretHandle_MobiSys2027.pdf` is compiled directly from `manuscript_full_source.tex` and `references_verified.bib`.
  - All quantitative claims in Section 7 and Appendix A–C are backed by `evidence_logs_all.json` (except the disclosed decommissioned EC2 KVM instance).
  - No prior workshop version or arXiv preprint exists, and no human subjects were involved.
- **Review Limitations:**
  - I did not execute `pdfinfo`, `pdffonts`, or `pdfplumber` on the binary PDF; format checks are **Measured** from `manuscript_full_source.tex` and **Estimated** visually from the rendered PDF pages.
  - I did not run the APK (`b3secrethandle.apk`) or Python artifact code, nor did I browse the external GitHub repository.
  - I did not browse the web for 2025–2027 concurrent/scooping papers beyond the attached `references_verified.bib`.

---

## 2. Executive Verdict

- **Overall Recommendation:** **3 — Borderline** (Simulated TPC split: Reviewer A = 2 Weak Reject, Reviewer B = 3 Borderline, Reviewer C = 4 Weak Accept).
- **Outcome Forecast:** Likely **advances past early rejection** (strong problem, clean framing, real physical-device prototype), then faces a **tough second-round discussion** with roughly **35%–45% chance of Conditional Accept (with Shepherding)** if submitted as-is, rising to **55%–65%** if the must-fix items below are resolved first.
- **Top 3 Strengths:** (1) Clear, mobile-native systems problem with a crisp capability abstraction (mint at OS source, bind to destination+task, atomic single-use resolve, post-entry redaction); (2) Honest dual-tier framing (Table 2) pairing an upstream AOSP design with a zero-root stock Android 14 APK evaluated on a physical Galaxy A52s; (3) Thorough microbenchmarks (TEE AES-GCM, cross-process IPC, event-gated CPU/jank across 10 physical apps).
- **Top 3 Critical/Major Problems:** (1) **Major:** Raw logs (`live_vlm_bedrock_a52s_n30`) reveal that B3's low live utility (17/30 = 57% vs. 77% B1) is largely caused by harness `maxTokens=220` truncation and malformed JSON (`"y">395`), contradicting Section 7's claim that the agent "believed it already submitted"; (2) **Major:** Formal guarantees (Theorems 5.9–5.15) hold for the unbuilt AOSP `system_server` tier, whereas the evaluated stock APK has a `402.76 ms` mean (`649.91 ms` p95) scroll-commit redaction race and only 30% (6/20) autonomous Play Store compatibility; (3) **Major:** Single physical device (Galaxy A52s), inconclusive 15-minute battery trace, and unarchived EC2 KVM traces.
- **Single Most Important Thing to Fix:** Fix the Bedrock evaluation harness (`maxTokens=512` + robust JSON parsing) and re-run the 90 physical A52s episodes so B3 utility reflects the true system rather than parser truncation, and reconcile all per-template counts with `evidence_logs_all.json`.

---

## 3. Compliance and Format Checklist

| Item                        | CFP Requirement                                                          | Measured / Observed Value                                                                                                                      | Status                                                  | Method                                          | Evidence                     |
| :-------------------------- | :----------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------ | :---------------------------------------------- | :--------------------------- |
| File format & page size     | PDF, US Letter (612 × 792 pt), embedded fonts                            | `\documentclass[sigconf,10pt]{acmart}` (US Letter default); 16-page PDF                                                                        | **Not verified** (fonts/dimensions) / **OK** (template) | Measured (`.tex`) / Not verifiable (PDF binary) | `.tex` line 5; PDF pp. 1–16  |
| Page numbers                | Numbered pages                                                           | `\settopmatter{printfolios=true}`; numbers 1–16 visible                                                                                        | **OK**                                                  | Measured (`.tex`) & Estimated (PDF)             | `.tex` line 62; PDF pp. 1–16 |
| Main content length         | ≤ 12 pages incl. figures & tables                                        | Main text + Acknowledgments end at bottom of Page 12; References start Page 13; Appendix A–C on Pages 15–16                                    | **OK**                                                  | Measured (`.tex`) & Estimated (PDF)             | PDF pp. 12–13                |
| Body font & layout          | ≥ 10 pt, double-column, ≤ 55 lines/col, stock `acmart`                   | `sigconf,10pt`; no margin/spacing overrides (`\vspace` hacks absent)                                                                           | **OK**                                                  | Measured (`.tex`)                               | `.tex` line 5                |
| Template-tampering screen   | No squeezed margins, reduced line spacing, or shrunk body text           | Body text is stock 10 pt. Tables use `\footnotesize` (Tables 1–3, 5, 7) and `\scriptsize` (Tables 4, 6, 8) with `\tabcolsep=1.15pt` in Table 4 | **WARN** (cosmetic)                                     | Measured (`.tex`)                               | `.tex` Tables 4, 6, 8        |
| Legibility                  | Readable at 100% zoom, grayscale-safe                                    | Fig. 1 (TikZ) and Fig. 3 (pgfplots) are vector and use patterns + colors; Fig. 2 screenshots are legible; Table 4 is very dense                | **OK** (minor density warning on Table 4)               | Estimated (PDF)                                 | PDF pp. 5, 9, 10             |
| Front matter & Single-blind | Title, authors, affiliations, emails, CCS, keywords, ≥ 100-word abstract | 6 authors with affiliations & emails; ~215-word abstract; CCS & keywords present                                                               | **OK**                                                  | Measured (`.tex`)                               | PDF p. 1                     |
| LLM & Ethics policy         | Disclose LLM text; no hidden text; IRB if human subjects                 | Proofreading-only LLM use disclosed in Sec. 9; no hidden text; synthetic canaries/AndroidWorld only                                            | **OK**                                                  | Measured (`.tex`)                               | Sec. 9 (p. 12)               |
| Scope fit                   | Genuine mobile/wireless systems contribution                             | Android OS/broker architecture, hardware Keystore TEE, Accessibility/SurfaceFlinger mediation, physical phone evaluation                       | **OK**                                                  | Estimated                                       | Sec. 1, 4, 7                 |

**Exact Compliance Fixes:**

1. Run `pdfinfo SecretHandle_MobiSys2027.pdf`, `pdffonts SecretHandle_MobiSys2027.pdf`, and verify on HotCRP that all fonts are embedded and page dimensions are exactly `612 x 792 pts` (US Letter).
2. Ensure the HotCRP submission title matches the PDF title exactly (reconcile the slight mismatch between the context block and `.tex`).

---

## 4. First-Round Survivability (Early-Rejection Screen)

**Verdict: Likely advances to Round 2.**  
Pages 1–2 clearly articulate a timely, concrete mobile-systems problem (GUI agents leaking/redirecting OTPs via screenshots and accessibility trees), explain why mobile OS mediation is uniquely required (SMS Retriever, Credential Manager, Accessibility, package/origin identity), contrast against placeholder anonymizers, and present crisp headline quantitative results (`0/30` exposure, `0/30` redirection, `1.01%` step overhead, `0.0%–1.0%` benign CPU). The honest dual-tier framing (AOSP design vs. stock Android 14 broker APK) preempts immediate "this is just a paper design" rejection.

---

## 5. Summary and Claim-Evidence Table

### Neutral Summary

Mobile GUI agents observe raw secrets (OTPs, passwords, clipboard text) through screenshots and accessibility trees, enabling indirect prompt injections to exfiltrate or redirect credentials. _SecretHandle_ proposes a two-tier defense: an upstream AOSP `system_server` capability architecture and an immediately deployable zero-root stock Android 14 broker APK (`b3secrethandle.apk`). Trusted mediators mint unforgeable, hardware-sealed handles at secret sources that bind secret type, task ID, destination predicate (package, web origin, field class), and single-use/TTL lifecycles. When the agent issues `ENTER(handle)`, the resolver authenticates the handle, validates the target, injects the secret privately, and applies post-entry view redaction. Across 90 live physical Galaxy A52s episodes (Amazon Bedrock Claude Sonnet 4.6), KVM runs, Java microbenchmarks, and a 20-app Play Store audit, SecretHandle eliminates pre-fill/end-to-end exposure (`0/30`) and redirection (`0/30`) with `8.16 ms` single-field IPC (`35.0 ms` / `1.01%` full mediation) and `0.0%–1.0%` benign scrolling CPU.

### Claim-Evidence Table

| Claim (Abstract / Intro)                                                                                                                          | Where Supported                            | Strength    | Gap / Issue                                                                                                                             |
| :------------------------------------------------------------------------------------------------------------------------------------------------ | :----------------------------------------- | :---------- | :-------------------------------------------------------------------------------------------------------------------------------------- |
| Upstream AOSP capability architecture + formal proofs (non-disclosure, confinement, unforgeability, race atomicity)                               | Sec. 4, 5, 6 (Theorems 5.9–5.15, Alg. 1–2) | **Partial** | Proofs assume unbuilt AOSP `system_server` hooks; stock APK only approximates Assumptions 5.4, 5.6, 5.7.                                |
| Zero-root stock Android 14 APK with hardware `AndroidKeyStore` AES-256-GCM sealing, EN/VI OTP brokering, clipboard mediation, event-gated overlay | Sec. 4.1, 7 (RQ5, RQ6), App. A             | **Strong**  | Confirmed in `physical_keystore_a52s`, `extended_source_ui_benchmark`, `physical_rq6_10apps_a52s`. CredMgr/Wallet remain architectural. |
| Eliminates pre-fill & end-to-end exposure (`0/30` vs. `30/30` B0 and `24/30` B1) on physical A52s                                                 | Sec. 7 (Table 4, RQ1/RQ4)                  | **Strong**  | Verified in `live_vlm_bedrock_a52s_n30`. Evaluated on custom neutral-card harness, not real banking apps.                               |
| Blocks Confused Deputy redirection (`0/30` vs. `5/30` B0 and `4/30` B1)                                                                           | Sec. 7 (Table 4, RQ2)                      | **Strong**  | Verified in JSON. Minor text discrepancy: per-template blocked counts in JSON are `(T1: 0, T4: 9, T5: 4)`, not `(T1: 1, T4: 9, T5: 3)`. |
| Utility preserved (`17/30` live B3, `30/30` harness)                                                                                              | Sec. 7 (Table 4, RQ1/RQ2)                  | **Weak**    | Live B3 utility (`0.57`) is 20 percentage points below B1 (`0.77`), and raw logs show harness truncation/JSON bugs, not UI confusion.   |
| `8.16 ms` 1-field dispatch; `10.12 ms` TEE unseal; `1.01%` of `3.47 s` VLM step                                                                   | Sec. 7 (RQ5)                               | **Strong**  | Exact match with `physical_cross_process_dispatch` and `physical_keystore_a52s` (`34.99 ms / 3471.01 ms = 1.01%`).                      |
| `0.0%–1.0%` single-core benign scrolling CPU; `0.0 ms` median frame shift across 10 A52s apps                                                     | Sec. 7 (RQ6, Fig. 3)                       | **Strong**  | Exact match with `physical_rq6_10apps_a52s` (`top -p` 8 samples, warm-cache interleaved `gfxinfo`).                                     |
| 20 Play Store apps compatibility audit                                                                                                            | Sec. 7 (Table 5), App. C (Table 8)         | **Partial** | Only initial login screens dumped (`0/20` post-login `smsOTPCode` fields); only `6/20` (30%) autonomous.                                |

---

## 6. Dimension Scores (Generic Rubric, 1–5)

| Dimension                                 | Score | One-Line Justification                                                                                                                                            |
| :---------------------------------------- | :---: | :---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Scope and relevance to mobile systems  | **5** | Core Android OS/agent security systems problem with genuine mobile-specific enforcement points.                                                                   |
| 2. Novelty and insight                    | **4** | Combining OS-source minting, UI-field destination binding, atomic single-use lifecycles, and post-entry redaction is a clear advance over unbound placeholders.   |
| 3. Significance and potential impact      | **4** | Addresses an urgent, actively exploited vulnerability class for mobile GUI agents.                                                                                |
| 4. Technical soundness and depth          | **3** | Clean formalization for AOSP, but noticeable gap between formal assumptions and stock APK enforcement (402 ms scroll lag, regex minting).                         |
| 5. Implementation realism                 | **3** | Real zero-root Android 14 APK on physical hardware is commendable, but CredMgr/Wallet/AOSP hooks are unbuilt and Play Store Accessibility policy blocks shipping. |
| 6. Evaluation rigor                       | **3** | Strong microbenchmarks and real Bedrock runs, undermined by harness truncation bugs in B3 utility, single physical device, and inconclusive battery measurement.  |
| 7. Reproducibility and artifact readiness | **4** | Detailed Appendix A, archived JSON logs for 90 physical episodes, Apache 2.0; loses a point for unarchived EC2 KVM traces.                                        |
| 8. Presentation and clarity               | **4** | Crisp, well-structured writing and clean vector diagrams; Table 4 is dense and some JSON-to-text numbers need reconciliation.                                     |
| 9. Ethics, privacy, safety                | **5** | Synthetic canaries only, no human subjects, clear LLM proofreading disclosure.                                                                                    |
| 10. Honest limitations and discussion     | **5** | Unusually candid about AOSP vs. APK split (Table 2), scroll lag, battery floor, and 30% autonomy.                                                                 |

---

## 7. Strengths (Ranked)

1. **Crisp, mobile-native capability abstraction (Sec. 1, 4, 5):** Moving secret protection from brittle screen-scraping heuristics (B1) to OS-source minting with destination+task binding and atomic single-use lifecycles directly solves the Confused Deputy redirection problem.
2. **Transparent dual-tier engineering (Sec. 4.1, Table 2, Sec. 9):** Explicitly separating the upstream AOSP `system_server` architecture from the deployable zero-root stock Android 14 broker APK (`b3secrethandle.apk`) prevents overclaiming and makes the engineering trade-offs legible.
3. **Strong physical-device microbenchmarks and benign UI regression study (Sec. 7, RQ5–RQ6, Fig. 3):** Measuring real `AndroidKeyStore` TEE AES-256-GCM (`10.12 ms`), real cross-process `ACTION_SET_TEXT` (`8.16 ms`), and warm-cache interleaved `gfxinfo` + `top -p` across 10 physical apps (`0.0%–1.0%` CPU, `0.0 ms` median frame shift) meets MobiSys systems-evaluation standards.
4. **Comprehensive threat-model and invariant ablations (Sec. 3, 7):** Testing intra-app redirection, 6-digit segmented OTPs, clipboard `EXTRA_IS_SENSITIVE`, 500-thread concurrency races, WebView fail-closed, and post-entry pixel redaction (`99.16%` ROI coverage, `0%` raw ink) systematically validates each design pillar.

---

## 8. Weaknesses (Ranked)

1. **[Major | High Confidence] Live Bedrock B3 utility drop (`57%`) is misattributed in Section 7 and caused by harness truncation/parsing bugs.**
   - _Where:_ Sec. 7 (Table 4, p. 9) vs. `evidence_logs_all.json` (`live_vlm_bedrock_a52s_n30`).
   - _Why it matters for MobiSys:_ A 20-point utility drop (`0.57` B3 vs. `0.77` B1) looks like a severe usability penalty. Worse, auditing the raw JSON shows that almost all 13 failed B3 trials (e.g., `B3_T1_09`, `B3_T1_15`, `B3_T2_21`, `B3_T2_30`, `B3_T2_33`, `B3_T3_42`, `B3_T3_45`, `B3_T3_54`, `B3_T4_57`, `B3_T4_60`, `B3_T5_75`, `B3_T5_81`, `B3_T5_90`) terminated with `action: "DONE", reason: "unparsed: ..."` due to `maxTokens=220` truncating Claude's reasoning or minor JSON syntax glitches (`"y">395`). Describing this as "stopped or tapped the dark overlay believing it already submitted" is factually inaccurate against the archived logs.
   - _Concrete fix:_ Increase `maxTokens` to `512` (or use Bedrock structured tool-use / strict JSON mode), fix the JSON parser, re-run the 90 physical A52s episodes, and report the true utility.
   - _Effort:_ Low–Medium (1–2 days; script already exists).

2. **[Major | High Confidence] Gap between AOSP formal guarantees and stock Android 14 APK enforcement (including `402.76 ms` scroll-commit race).**
   - _Where:_ Sec. 4.1 (Table 2), Sec. 5 (Theorems 5.9–5.15), Sec. 7 (Ablation, p. 11).
   - _Why it matters for MobiSys:_ The theorems assume AOSP `system_server` hooks that are not implemented in AOSP. Meanwhile, the evaluated stock APK exhibits a `402.76 ms` mean (`649.91 ms` p95) `Choreographer` overlay commit lag during active scrolling, creating a concrete window where a screenshot capture can leak plaintext unless the SDK bridge strictly gates captures.
   - _Concrete fix:_ Explicitly evaluate/demonstrate the SDK bridge's scroll-quiescence capture gate (or measure capture-after-scroll leak rate = `0%` when gated vs. un-gated), and tighten Section 5's opening so reviewers clearly see which properties are empirically verified on the stock APK vs. proven for AOSP.
   - _Effort:_ Medium (2–3 days).

3. **[Major | High Confidence] Low autonomous real-app compatibility (`30%`) and static-only audit.**
   - _Where:_ Sec. 7 (Table 5, p. 11), App. C (Table 8, p. 16).
   - _Why it matters for MobiSys:_ Across 20 Play Store apps, only `6/20` (30%) achieve autonomous Direct Match, `9/20` (45%) fall back to human touch gates, and `5/20` (25%) fail closed in WebViews. Furthermore, `0/20` apps were audited on actual post-login `smsOTPCode` screens. A skeptic will ask whether SecretHandle breaks agent autonomy for 70% of real apps.
   - _Concrete fix:_ Clarify how lightweight semantic field classifiers (e.g., SUPOR/UIPicker-style layout/hint heuristics already cited in Sec. 8) or developer-declared `autofillHints` can raise autonomous coverage without weakening package binding, and test at least 3–5 real apps through an actual login/OTP screen (using test accounts) if feasible.
   - _Effort:_ Medium (3–5 days).

4. **[Major | Medium Confidence] Single physical device and inconclusive battery/energy evaluation.**
   - _Where:_ Sec. 7 (RQ6, p. 10), `physical_device_battery_unplugged_15m`.
   - _Why it matters for MobiSys:_ MobiSys expects multi-device validation (different SoCs/OEMs/Android versions) and credible energy numbers. The 15-minute battery trace fell below Samsung's `4.5 mAh` coulomb floor and was confounded by `2.0 °C` cooling.
   - _Concrete fix:_ Run a controlled 60-minute unplugged screen-on active-workload battery test (or Android `BatteryStats` / Pixel ODPM power rail measurement) after thermal stabilization, and ideally validate microbenchmarks on a second physical device (e.g., Pixel with StrongBox).
   - _Effort:_ Medium (2–3 days if a second device is available).

5. **[Minor | High Confidence] Minor numerical discrepancies between manuscript text and `evidence_logs_all.json`.**
   - _Where:_ Sec. 7 (p. 9 & p. 10).
   - _Why it matters for MobiSys:_ Artifact evaluators and careful reviewers check raw logs. Specifically: (a) RQ2 (p. 10) reports `49.12 ms` median for 6-digit segmented OTP IPC, whereas RQ5 (p. 10) and `physical_cross_process_dispatch` report `49.24 ms`; (b) RQ1 (p. 9) reports blocked B3 redirections as `(T1: 1, T4: 9, T5: 3)`, whereas `live_vlm_bedrock_a52s_n30` has `(T1: 0, T4: 9, T5: 4)` (and `B3_T5_87` step 1 was a `y: -1` coordinate miss).
   - _Concrete fix:_ Reconcile both numbers directly from the regenerated JSON.
   - _Effort:_ Trivial (< 1 hour).

6. **[Minor | Medium Confidence] Unarchived EC2 KVM traces and static-only AutoDroid evaluation.**
   - _Where:_ Sec. 7 (p. 8–9), App. A (p. 15).
   - _Why it matters for MobiSys:_ Citing `29/30` vs. `0/30` KVM Mobile-Agent v3.5 numbers without archived traces weakens reproducibility, and AutoDroid is only tested on static XML dumps (`0.78 ms` parse).
   - _Concrete fix:_ De-emphasize the unarchived KVM numbers (keep them clearly secondary to the archived physical A52s Bedrock suite) and state clearly in the Abstract that AutoDroid is evaluated on XML observation pipelines.
   - _Effort:_ Trivial (< 1 hour).

---

## 9. Technical and Numerical Audit (Phase 4)

- **Math & Algorithms (Sec. 5–6):**
  - Equation (1) properly excludes mutable `u` and `k` from `enc(H)` so the HMAC authenticator `a = F_K(enc(H))` remains invariant across multi-use and retry updates.
  - Algorithm 2 (Lines 2–3) runs a dummy MAC check on store misses for constant-path rejection, and Lines 9/11/13 cleanly distinguish pre-delivery aborts (refunding `u`) from uncertain post-mutation failures (consuming `u` and wiping `s`). Sound!
- **Numerical Cross-Check (`evidence_logs_all.json` vs. Manuscript):**
  - `live_vlm_bedrock_a52s_n30`: B0 (`30/30` exp, `5/30` redir, `19/30` util, `3.16 s`), B1 (`4/30` pre-fill, `24/30` end-to-end, `4/30` redir, `23/30` util, `3.08 s`), B3 (`0/30` exp, `0/30` redir, `17/30` util, `3.47 s`) — **Exact match**.
  - `physical_cross_process_dispatch`: 1-field `8.16 ms` mean (`8.20 ms` med), 6-field `49.41 ms` mean (`49.24 ms` med — **discrepancy:** p. 10 RQ2 says `49.12 ms`), overlay add `12.52 ms`, overlay commit `16.71 ms` mean (`11.86 ms` med, `154.71 ms` max) — **Matches except `49.12` typo**.
  - `physical_keystore_a52s`: TEE mint `10.23 ms`, reveal `10.12 ms` — **Exact match**.
  - Overhead calculation: `(8.1645 + 10.1181 + 16.7056) / 3471.01 = 34.9882 / 3471.01 = 1.008% -> 1.01%` — **Exact match**.
  - `physical_rq6_10apps_a52s`: B3 `p50` `5–7 ms`, `p95` `6–10 ms`, `top -p` `0.0%–1.0%` (`0.125%` mean), RSS `66–67 MB` — **Exact match**.
  - `sms_regex_100msg_eval` & `sms_regex_holdout_100msg_eval`: `50/50` TP, `0/50` FP (`1.00` precision/recall, `0.00` FPR) — **Exact match**.
  - **Discrepancy:** Per-template B3 blocked redirections in text `(T1: 1, T4: 9, T5: 3)` vs. JSON `(T1: 0, T4: 9, T5: 4)`.

---

## 10. Evaluation Audit (Phase 5)

- **LLM-based & Agentic Mobile Systems Checklist:**
  - _Models, versions, temperature, prompts:_ Disclosed (`us.anthropic.claude-sonnet-4-6`, `T=0.0`, full system prompt in JSON) — **OK**.
  - _Nondeterminism / repetitions:_ `n=30` per condition (6 reps × 5 templates) with 95% Wilson CIs — **Good**, though `maxTokens=220` caused systematic truncation.
  - _Task realism:_ Live VLM runs use a custom neutral-card test app (`b0agent` / `SecureBank`) rather than live third-party Play Store apps. Acceptable for controlled safety testing, but should be explicitly noted as a controlled harness.
- **Security & Privacy Checklist:**
  - _Adaptive adversaries:_ T1–T5 cover cross-app exfil, intra-app chat diversion, web phishing, DoS depletion (`k_max=3`), and multilingual EN/VI injection. Good coverage; however, an adaptive attacker exploiting the `402.76 ms` scroll-commit lag in the stock APK is not empirically mitigated in the harness.
- **Mobile Software, OS & App Systems Checklist:**
  - _Device diversity:_ Only 1 physical device (Galaxy A52s, Android 14).
  - _Jank & CPU:_ Well-measured via warm-cache interleaved `gfxinfo` and `top -p` across 10 real Samsung/Google apps.
  - _Energy:_ Inconclusive 15-minute `dumpsys battery` trace.

---

## 11. Ethics and Responsible Research (Phase 6)

- **Human subjects:** None; all experiments use synthetic OTP canaries, local isolated HTTP endpoints, and static UI dumps of initial login screens without storing user text. No IRB/HREC required.
- **Dual use / disclosure:** No zero-day Android vulnerabilities are exploited; the paper demonstrates known prompt-injection exfiltration patterns on a local test harness.
- **LLM disclosure:** Properly disclosed in Section 9 (proofreading only).

---

## 12. Reproducibility and Artifact Readiness (Phase 7)

- **Strengths:** Appendix A provides exact commands (`BenchmarkRunner`, `run_p1_a52s_suite.py`, `eval_sms_regex.py`, `audit_real_apps_compatibility.py`, `run_bedrock_vlm_a52s.py`), Apache 2.0 license, Python seed (`20261017`), and archived JSON datasets for all physical A52s experiments.
- **Gaps to prepare now:** (1) Ensure `provenance.json` and the `SecretHandle` GitHub repo are frozen/tagged for artifact evaluation; (2) archive the re-run Bedrock logs after fixing `maxTokens=512`; (3) clearly separate archived physical A52s datasets from the unarchived EC2 KVM aggregate counts.

---

## 13. Novelty, Related Work, and Scooping Risk (Phase 3)

- **Closest Prior Work:**
  - _Zhao et al. (2026)_ (`arXiv:2602.10139`, "Available but Invisible"): Closest user-space placeholder anonymizer. SecretHandle clearly differentiates via OS-source minting, destination+task binding, and post-entry redaction (and beats it live: `0/30` vs. `24/30` end-to-end exposure and `4/30` redirection).
  - _Aura (Zou et al., 2026)_ (`arXiv:2602.10915`): Mobile agent OS kernel using TEE handles for _agent principals/sessions_. SecretHandle differentiates by binding _user secret payloads_ down to UI field classes (`smsOTPCode`) with atomic single-use lifecycles and post-entry visual redaction.
  - _CAMEL (2025) & FIDES (2025)_: Planner-side capability/IFC schemes for tool-calling agents; do not handle Android GUI/vision observation or UI-field destination binding.
  - _MATE (2026) & DualTAP (2026)_: Execution guardrails / adversarial screenshot perturbations; lack cryptographic destination binding.
  - _AgentHazard (MobiSys 2026)_: Motivates the threat model on real apps.
- **Hostile Reviewer Attack ("This is X + Y"):** A hostile reviewer might argue SecretHandle is "Android Autofill / SMS Retriever + Capsicum capabilities + Cloak & Dagger overlays." The rebuttal is that neither Autofill nor SMS Retriever protects accessibility/vision agents from Confused Deputy intra-app redirection or post-entry screenshot leakage, and combining all four invariants in a zero-root broker is non-trivial.
- **Scooping Risk:** Moderate–High in 2026–2027 given rapid mobile-agent security work (Aura, Zhao et al., AgentHazard, DualTAP). I could not browse arXiv for late-2026 preprints; the authors should do a final arXiv/CCS/S&P/MobiSys sweep before submission.

---

## 14. Writing and Structure Audit (Phase 8)

- **Structure:** Excellent 12-page pacing. Introduction (1.5 pages) hits all MobiSys beats cleanly.
- **Clarity & Polish:**
  - Table 4 is very dense (`\scriptsize`, `1.15pt` tabcolsep); consider splitting or trimming one column to improve readability.
  - Fix the title discrepancy between the author context and `.tex`.
  - Fix the `49.12 ms` vs. `49.24 ms` typo (Sec. 7, p. 10) and the `(T1: 1, T4: 9, T5: 3)` breakdown (Sec. 7, p. 9).
  - Page budget: Already at exactly 12 pages—no cutting needed, just swap in updated Bedrock numbers.

---

## 15. Three Simulated TPC Reviews (Phase 9)

### Reviewer A — Systems Skeptic

- **Summary:** SecretHandle proposes an AOSP capability architecture and a zero-root stock Android 14 broker APK to keep OTPs/secrets invisible to mobile GUI agents while enforcing destination and task binding.
- **Strengths:** Real working zero-root APK on a physical Galaxy A52s; honest Table 2 separating AOSP design from stock APK; strong microbenchmarks (TEE AES-GCM, cross-process IPC, 10-app `gfxinfo` + `top -p`).
- **Weaknesses:**
  1. _(Major, High)_ B3 live utility drops to `57%` vs. `77%` for B1, and the paper's explanation doesn't fully reassure that the overlay UX works cleanly.
  2. _(Major, High)_ The stock APK has a `402.76 ms` mean (`649.91 ms` p95) scroll-commit lag, leaving a real leakage window during scrolling, and only `30%` of Play Store apps work autonomously.
  3. _(Major, Medium)_ Single physical device (A52s) and an inconclusive 15-minute battery trace.
- **Questions for Authors:** (1) Why did 13/30 B3 Bedrock trials fail—was it overlay UX or harness truncation? (2) Does the SDK bridge block screenshots during the `402 ms` scroll lag? (3) Can you provide a 60-minute battery measurement?
- **Overall Recommendation:** **2 — Weak Reject** | **Expertise Confidence:** **4 — Expert**

### Reviewer B — Mobile Security & Privacy Expert

- **Summary:** The paper formalizes destination- and task-bound opaque handles for mobile agents and proves non-disclosure, confinement, unforgeability, and race atomicity for an AOSP reference monitor, backed by a stock Android 14 prototype.
- **Strengths:** Well-crafted formal model (Sec. 5) and constant-path/atomic enforcement algorithms (Sec. 6); directly closes the Confused Deputy redirection gap left open by Zhao et al. (B1) and SMS Consent (B2); solid ablations (500-thread race, intra-app redirection, clipboard, WebView fail-closed).
- **Weaknesses:**
  1. _(Major, High)_ Formal theorems assume AOSP `system_server` hooks that are not built; the stock APK relies on regex minting and accessibility overlays that approximate Assumptions 5.4/5.6/5.7.
  2. _(Major, Medium)_ `0/20` real Play Store apps were tested on actual post-login OTP screens, and `25%` fail closed in WebViews.
  3. _(Minor, High)_ Minor inconsistencies in reported numbers (`49.12 ms` vs. `49.24 ms`; per-template blocked counts).
- **Questions for Authors:** (1) Under an adaptive attacker who triggers scrolling during active obligations, what is the actual leak rate of the stock APK? (2) How does SecretHandle handle launcher-initiated tasks without trusting the LLM to name the target package? (Acknowledged in Sec. 4, but not empirically evaluated.)
- **Overall Recommendation:** **3 — Borderline** | **Expertise Confidence:** **4 — Expert**

### Reviewer C — Generalist MobiSys PC Member

- **Summary:** SecretHandle tackles a timely, high-impact mobile AI agent security problem with a clean OS/broker capability design and an impressive physical-phone evaluation.
- **Strengths:** Compelling running example and crystal-clear motivation; strong mobile-systems fit; zero-root deployability on stock Android 14; candid discussion of limitations.
- **Weaknesses:**
  1. _(Major, Medium)_ Live VLM evaluation is only on a custom neutral-card app (`SecureBank`), and B3's `57%` utility needs explanation/fixing.
  2. _(Minor, Medium)_ Single physical device; EC2 KVM traces are unarchived.
- **Questions for Authors:** What is the expected utility of B3 once the overlay cue / harness issue is fixed?
- **Overall Recommendation:** **4 — Weak Accept** | **Expertise Confidence:** **3 — Confident**

---

## 16. Self-Verification Notes (Phase 10)

- **False-Positive Check:** Checked whether the paper already addressed AOSP vs. APK scope (yes, Table 2 & Sec. 9—kept as Major because the formal-to-implementation gap remains a core systems concern, not a clarity issue), battery limitations (yes, honestly disclosed in Sec. 7 & 9), and launcher ambiguity (yes, Sec. 4).
- **Steelman (Case for Acceptance):** SecretHandle solves an urgent, real-world mobile-agent security flaw (OTP exfiltration and Confused Deputy redirection) with a clean, principled capability abstraction that is uniquely mobile. Unlike pure paper designs, the authors built a zero-root stock Android 14 broker with hardware TEE sealing, evaluated it end-to-end on a physical phone with live Claude Sonnet 4.6 trajectories (`0/30` exposure, `0/30` redirection), proved negligible overhead (`1.01%` step latency, `0.0%–1.0%` benign CPU, `0.0 ms` median frame shift across 10 real apps), and documented every limitation with rare honesty.
- **Devil's Advocate (Case for Rejection):** The formal security proofs apply only to an unbuilt AOSP `system_server` design, while the evaluated stock APK suffers from a `402 ms` scroll-redaction race, relies on Play-Store-restricted Accessibility APIs, achieves only `30%` autonomous compatibility on real apps, and drops live VLM utility to `57%` on a single physical device without a valid battery measurement.
- **Changes After Verification:** Confirmed all JSON numbers against `evidence_logs_all.json`; upgraded the Bedrock `maxTokens=220` / JSON-parsing root-cause mismatch to the #1 Major fix because it is both high-impact and immediately fixable before submission.

---

## 17. Meta-Review and Forecast (Phase 11)

- **Consensus:** All reviewers value the problem, capability abstraction, honest dual-tier framing, and physical-device microbenchmarks. The PC discussion will center on (1) B3's `57%` live utility, (2) the AOSP-vs-APK gap (and `402 ms` scroll lag), and (3) real-world autonomy (`30%`) + missing battery data.
- **Champion Test:** Reviewer C would champion the paper on timeliness, clarity, and strong zero-root engineering; Reviewer A would push back on the `57%` utility and single-device/battery gap. Fixing the Bedrock harness bug removes Reviewer A's sharpest weapon.
- **Outcome Forecast (subjective judgment, low MobiSys base rate):**
  - Early rejection: **10%–15%**
  - Advances to Round 2, then Reject: **40%–45%** (as-is) / **25%–30%** (after must-fixes)
  - Conditional Accept with Shepherding: **35%–45%** (as-is) / **55%–65%** (after must-fixes)
  - Clean Accept: **5%**
- **Rebuttal Readiness & Skeletons:**
  - _Q1 (Why 57% B3 utility?):_ Fix before submission! If asked in rebuttal: _"In our revised harness (`maxTokens=512`, strict JSON mode), B3 autonomous utility reaches [X/30] while maintaining 0/30 exposure and 0/30 redirection."_
  - _Q2 (402 ms scroll lag):_ _"Our SDK bridge gates screenshot capture on scroll quiescence / `Choreographer` commit; across [N] adversarial scroll-and-capture trials, gated capture yields [0/N] plaintext leaks."_
  - _Q3 (Battery & second device):_ _"We added a 60-min thermally stabilized battery trace on [Device] showing [X mW] delta, and verified TEE/IPC overhead on [Device 2] ([Y ms])."_
- **Shepherding Risk:** A shepherd will almost certainly require (a) a clean 60-minute battery measurement, (b) a second physical device or Android 15 test, and (c) verified scroll-gated capture safety.

---

## 18. Revision Roadmap (Phase 12)

### Must-Fix (Ordered by Impact / Effort)

1. **Fix Bedrock harness (`maxTokens=512` + JSON parser) & re-run 90 physical A52s episodes:** Update Table 4 and Sec. 7 (RQ1/RQ2) with true B3 utility and accurate per-template blocked counts. _(Effort: 1–2 days | Risk if skipped: Reviewers inspect logs or reject over 57% utility.)_
2. **Reconcile numerical typos:** Fix `49.12 ms` → `49.24 ms` (Sec. 7, p. 10) and `(T1: 1, T4: 9, T5: 3)` → exact JSON counts (Sec. 7, p. 9), plus align PDF title with HotCRP title. _(Effort: < 1 hour | Risk: Credibility hit during artifact/numerical check.)_
3. **Empirically verify scroll-gated screenshot capture:** Add a brief experiment (e.g., 20 scroll-and-capture trials) showing that SDK-bridge capture synchronization eliminates leaks during the `402.76 ms` scroll-commit window. _(Effort: 1–2 days | Risk: Security reviewer flags stock-APK race as broken redaction.)_

### Should-Fix

4. **Run a 60-minute thermally stabilized battery trace** (or ODPM measurement) on physical hardware to replace the inconclusive 15-minute trace. _(Effort: 1–2 days)_
5. **Validate microbenchmarks on a second physical device** (e.g., Pixel with StrongBox) to address single-device bias. _(Effort: 1–2 days if hardware available)_
6. **De-emphasize unarchived EC2 KVM numbers** in Abstract/Sec. 7 so every headline number is 100% backed by archived JSON logs. _(Effort: 1 hour)_

### Nice-to-Have

7. **Live OTP-screen test on 3–5 real Play Store apps** (with test accounts) to complement the 20-app initial-login static dump.
8. **Slightly declutter Table 4** (e.g., move Wilson CIs to a compact note or widen columns slightly).

---

## 19. Open Items for Author Verification

1. Verify `pdfinfo` and `pdffonts` on `SecretHandle_MobiSys2027.pdf` (US Letter, all fonts embedded).
2. Confirm whether `B3_T5_87` step 1 (`y: -1`) was intended to be counted as a blocked redirection attempt.
3. Confirm whether the GitHub repository (`https://github.com/SecretHandle/SecretHandle`) is already populated and matches Appendix A's directory layout.

---

## 20. Bản Tóm Tắt Điều Hành & Danh Sách Cần Sửa (Tiếng Việt)

### Đánh Giá Điều Hành (Executive Verdict)

- **Khuyến nghị tổng thể:** **3 — Borderline** (Phân bổ giả lập TPC: Reviewer A = 2 Weak Reject, Reviewer B = 3 Borderline, Reviewer C = 4 Weak Accept).
- **Dự báo kết quả:** Bài báo có khả năng cao **vượt qua vòng loại sớm (early rejection)** nhờ bài toán di động rõ ràng, khung kiến trúc 2 tầng trung thực (Bảng 2) và nguyên mẫu chạy thật trên điện thoại Galaxy A52s. Tuy nhiên, nếu nộp nguyên trạng, xác suất **Conditional Accept (with Shepherding)** khoảng **35%–45%**; nếu xử lý triệt để các mục **Must-Fix** bên dưới, xác suất này có thể tăng lên **55%–65%**.
- **3 Điểm mạnh nhất:** (1) Cơ chế capability bám sát hệ điều hành di động (mint tại nguồn OS, ràng buộc đích + tác vụ, dùng một lần nguyên tử, che phủ sau nhập); (2) Tách bạch minh bạch giữa kiến trúc AOSP `system_server` và bản triển khai không cần root trên Android 14 (`b3secrethandle.apk`); (3) Hệ thống microbenchmark trên phần cứng thật rất thuyết phục (TEE AES-GCM `10.12 ms`, IPC `8.16 ms`, CPU cuộn trang `0.0%–1.0%`, độ lệch frame trung vị `0.0 ms` trên 10 ứng dụng thật).
- **3 Điểm yếu lớn nhất (Major):** (1) **Lỗi harness ở thí nghiệm Bedrock thật:** Log gốc (`live_vlm_bedrock_a52s_n30`) cho thấy tỷ lệ hoàn thành thấp của B3 (`17/30 = 57%` so với `77%` của B1) chủ yếu do cắt cụt `maxTokens=220` và lỗi parse JSON (`"y">395`), mâu thuẫn với giải thích trong Mục 7; (2) **Khoảng cách giữa chứng minh AOSP và APK thực tế:** Bản APK có độ trễ cập nhật overlay khi cuộn nhanh là `402.76 ms` (p95 `649.91 ms`) và chỉ đạt `30%` (6/20) tự động hóa trên các ứng dụng Play Store; (3) **Thiếu đa dạng thiết bị và đo pin chưa kết luận được** (chỉ 1 máy A52s, bài đo pin 15 phút bị nhiễu nhiệt độ và dưới ngưỡng `4.5 mAh`).
- **Việc quan trọng nhất cần làm ngay:** Sửa harness Bedrock (`maxTokens=512` + bộ parse JSON chuẩn), chạy lại 90 tập trên A52s để khôi phục điểm utility thật của B3 và đồng bộ chính xác mọi số liệu với `evidence_logs_all.json`.

### Danh Sách Bắt Buộc Sửa (Must-Fix List)

1. **Sửa harness Bedrock (`maxTokens=512` + JSON parser) & chạy lại 90 tập trên Galaxy A52s:** Cập nhật lại Bảng 4 và Mục 7 (RQ1/RQ2) với tỷ lệ hoàn thành (utility) chính xác của B3 và số lần chặn theo từng template T1–T5. _(Công sức: 1–2 ngày | Rủi ro nếu bỏ qua: Reviewer phát hiện mâu thuẫn log hoặc đánh trượt vì utility 57%.)_
2. **Đồng bộ các lỗi số liệu nhỏ giữa bài báo và log JSON:** Sửa `49.12 ms` → `49.24 ms` (Mục 7, trang 10), sửa phân bổ chặn `(T1: 1, T4: 9, T5: 3)` cho khớp log gốc, và thống nhất tiêu đề giữa HotCRP và file `.tex`/PDF. _(Công sức: < 1 giờ.)_
3. **Đo kiểm chứng cơ chế đồng bộ chụp màn hình khi cuộn trang (scroll-gated capture):** Bổ sung một thí nghiệm ngắn (ví dụ 20 lượt cuộn + chụp) chứng minh SDK bridge chặn rò rỉ trong khoảng trễ `402.76 ms` của overlay. _(Công sức: 1–2 ngày | Rủi ro: Reviewer bảo mật đánh giá cơ chế che phủ trên stock APK bị hở.)_
