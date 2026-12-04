# ACM MobiSys 2027 Pre-Submission Technical Review

- **Paper Title:** *SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile Agents — AOSP Architecture and Android 14 Broker*
- **Review Mode:** Mode A (Full pre-submission review)
- **Track:** Regular full paper
- **Review Stance:** Harsh / strict TPC standard
- **Primary Topic Areas:** Security and privacy; ML/AI for mobile devices; New software systems for mobile computing
- **Assumptions Made ("No questions, proceed"):**
  1. Single-blind submission with real author identities on page 1 (per CFP); author identities and affiliations were ignored during technical evaluation.
  2. No prior workshop publication, concurrent submission, or arXiv tech report exists.
  3. Only synthetic canaries and static UI dumps of public apps were collected; no human-subject study or IRB-covered data is involved.
  4. LLM tools were used exclusively for language editing/proofreading (disclosed in §9).
- **Review Limitations:**
  - I inspected the compiled 18-page PDF (`SecretHandle_MobiSys2027.pdf`), full LaTeX source (`manuscript_full_source.tex`), BibTeX file (`references_verified.bib`), and raw experimental archive (`evidence_logs_all.json`, 22 datasets), and executed automated PDF layout measurements (`pdfinfo`, `pdffonts`, `pdfminer`) and numerical verification scripts.
  - I did **not** have access to the GitHub repository (`SecretHandle/src`, `b3secrethandle.apk`, Java/Kotlin source code, or raw PNG screenshots from the 90 Bedrock runs), so code-level claims (e.g., exact CAS implementation, `Vault` memory handling, `SecretBrokerService` regex wiring, and `TargetBenchActivity` visual mask rendering) could not be audited directly and are flagged accordingly.
  - Web verification was performed for 2025–2026 concurrent literature (Zhao et al., Aura, Du et al., AgentHazard, MATE, DualTAP, Liu & Huang).

---

## 1. Executive Verdict

- **Overall Recommendation:** **2 / 5 (Weak Reject — Low Borderline under strict TPC calibration)** (Simulated PC split: Reviewer A = 2, Reviewer B = 3, Reviewer C = 3).
- **Outcome Forecast:** Likely **advances past Round 1 (~60%)**, then **Reject after Round 2 / rebuttal (~55–65%)** unless the AOSP-vs-APK gap, unfair Live B1 comparison, and hidden end-to-end VLM episode overheads are fixed before submission.
- **Top 3 Strengths:** (1) Sharp, genuinely mobile-systems security insight—combining source-side opaque handle minting, destination/field binding, atomic single-use reservation, and post-entry redaction closes the Confused Deputy gap left by placeholder anonymizers; (2) Real physical-device evaluation (Galaxy A52s, live Amazon Bedrock Claude Sonnet 4.6, TEE sealing, cross-process IPC, scroll-quiescence gate) with rare transparency on archived logs and stock-OS limitations; (3) Clean formalization of non-disclosure, destination confinement, unforgeability, and lifecycle safety.
- **Top 3 Critical/Major Problems:** (1) **Critical:** Severe mismatch between the broad AOSP multi-source system narrative (OTPs, CredMgr, wallets, addresses) and the evaluated prototype (zero AOSP code; live VLM tested only on 6-digit SMS OTPs inside a single synthetic two-card screen on one phone with one VLM; `0/20` real Play Store OTP screens audited); (2) **Major:** Methodologically unfair Live B1 baseline (omits Zhao et al.'s post-fill OCR screenshot anonymization, counts `exposed_to_vlm_or_exfil` only when Claude echoes digits, misses 3 B1 fills into `attacker_target`, and compares against a hardcoded `2.1 ms` B2 constant); (3) **Major:** Unreported **+49.8% extra VLM steps (`2.27 → 3.40`)**, **+56.9% end-to-end episode VLM latency (`6.93 s → 10.88 s`)**, and **+63%–102% token cost** in B3 (driven by `"SecretHandle: protected"` confusing the VLM in `11/30` trials), plus a `+2.14 s` active mid-scroll capture penalty and 24-bit `SH-XXXXXX` handles that contradict Theorem 5.11.
- **Single Most Important Fix:** Re-scope the paper honestly as an **Android 14 zero-root broker system + AOSP blueprint** (or build at least one real AOSP/LineageOS hook), fix the Live B1 baseline (enable post-fill OCR/re-anonymization and report pixel/buffer exposure cleanly), report true end-to-end B3 episode latency/steps (and fix the confusing `"SecretHandle: protected"` overlay UX), and run live multi-app VLM evaluation beyond the single synthetic two-card screen.

---

## 2. Compliance and Format Checklist (Desk-Reject Screen)

| Item | CFP Requirement | Measured / Observed Value | Status | Method | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| File format & size | PDF only, US Letter (612 × 792 pt) | PDF 1.7, 612 × 792 pt (`letter`), 344,676 bytes | **OK** | Measured (`pdfinfo`) | All 18 pages |
| Embedded fonts | All fonts embedded | 10/10 fonts `emb=yes, sub=yes` (LinLibertineO, Biolinum, Inconsolata, LibertinusMath, MSAM10, LatinModernMath) | **OK** | Measured (`pdffonts`) | Entire PDF |
| Page numbers | Visible on every page | Centered page numbers `1`–`18` at `y = 709.3–717.3 pt` (`\settopmatter{printfolios=true}`) | **OK** | Measured (`pdfminer`) | Pages 1–18 |
| Main content length | ≤ 12 pages including figures & tables | Main content ends on **Page 12** (Sec. 10 Conclusion + Acknowledgments end at `8.34 in` on right col.); References start top of Page 13; Appendix A–C Pages 15–18 | **OK** | Measured (`pdfminer`) | Pages 1–12 vs. 13–18 |
| Essential content in appendix | Reviewers not required to read appendix | Full prompt templates (Table 8, App. B) and 20-app table (Table 9, App. C) live in appendix; summaries exist in §7, but B1/B3 system prompt & bridge rules are only in JSON | **WARN** | Estimated (source read) | §7 p. 9–11; App. A–C p. 15–18 |
| Body font size | ≥ 10 pt (`\documentclass[sigconf,10pt]{acmart}`) | `\documentclass[sigconf,10pt]{acmart}`; body font `LinLibertineO` = `9.96 pt` (31,568 chars), standard XeLaTeX 10 pt | **OK** | Measured (`pdfminer` + `.tex`) | Pages 1–12 |
| Columns, gutter & line count | Double-col, ~9.25 × 3.33 in, ~0.33 in gutter, ≤ 55 lines/col | Col. widths `3.36–3.38 in` (+1.5%), heights `8.96 in` (≤ 9.25 in), max lines/col = **52** (p. 4, 9), gutter = **`0.278–0.305 in`** (-8% to -15% vs 0.33 in due to `acmart` v2.20 defaults/margin overruns) | **WARN** | Measured (`pdfminer`) | Pages 1–12 (verify stock `acmart` gutter on HotCRP) |
| Template-tampering screen | No margin/spacing squeezing | No negative `\vspace`, no `\geometry` or `\linespread` hacks (good). Heavy table compression: `\scriptsize` (19×), `\tabcolsep=1.35pt` (Table 4), `1.8pt` (Table 2), `\arraystretch=0.95/0.96` (Tables 6, 8, 9), `itemsep=1pt` (Intro) | **WARN** | Measured (`.tex` scan) | Tables 2, 4, 6, 8, 9; §1 p. 2 |
| Figure & table legibility | Readable at 100%, grayscale-safe, unclipped | **FAIL on Fig. 1 (p. 5):** top of orange `"Injected content"` diamond is clipped at top edge. Fig. 3 (p. 10) x-axis labels (`Set, Clk...`) are cramped/tiny (9 sub-4.5 pt chars). Fig. 2(a) screenshot font is very small at 100% zoom. Table 4 is cramped. | **FAIL** | Measured + Estimated (PDF visual inspection) | Fig. 1 p. 5; Fig. 2 p. 9; Fig. 3 p. 10; Table 4 p. 9 |
| Front matter & single-blind | Meaningful title, ≥ 100-word abstract, author names/affiliations/emails, CCS, keywords | Abstract ≈ 157 words; 6 authors with emails & affiliations; CCS + keywords present; 59/59 BibTeX keys match | **OK** | Measured (`.tex` + `pdfminer`) | Page 1, 13–15 |
| LLM disclosure & prompt-injection screen | Disclose LLM text; no hidden/white text | Proofreading-only disclosure in §9 (p. 12). Zero white text (`0xffffff`); 9 tiny chars (< 4.5 pt) on p. 10 are benign pgfplots/math subscripts—no prompt injection | **OK** | Measured (`pdfminer`) | §9 p. 12; all pages |
| Ethics / IRB statement | Required if human subjects or non-public human data | Synthetic canaries & static public-app UI dumps only; explicitly stated in §9 (p. 12) and App. A (p. 15) | **OK** | Estimated (source read) | §9 p. 12; App. A p. 15 |
| Scope fit | Genuine mobile/wireless systems contribution | Strong mobile-OS security & agent-systems fit (Android Accessibility/KeyStore/InputDispatcher/WebView) | **OK** | Estimated | §1, §4, §7 |

**Exact Compliance Fixes Required Before Submission:**
1. **Fix Figure 1 clipping (Page 5):** Increase the top margin of the TikZ bounding box (`\path (-1.6, -3.4) rectangle (15.4, 8.2);` or lower node `(inj)` from `y=6.3` to `y=5.9`) and visually inspect the compiled PDF so the `"Injected content"` diamond is never cropped.
2. **De-compress Table 4 & Figure 3:** Widen Table 4 (`table*` or split live vs. harness cleanly) so `\tabcolsep` is ≥ `3pt` and footnotes are legible; enlarge Figure 3 axis labels/ticks and verify grayscale readability.
3. **Re-verify gutter & stock `acmart`:** Confirm why measured inter-column gutter is `0.29–0.30 in` (likely long `\texttt{}` identifiers slightly protruding into the gutter via `\emergencystretch=3em`); fix overfull `\hbox` lines and validate the final PDF through the HotCRP format checker.

---

## 3. First-Round Survivability (Early-Rejection Screen)

**Assessment: Likely Advances to Round 2 (~60–65% probability), but Vulnerable to Fast-Track Skepticism.**
- **Why pages 1–2 succeed:** The abstract and Introduction (§1, pp. 1–2) articulate a crisp, timely mobile problem (GUI agents leaking/redirecting OTPs via prompt injection), clearly state why existing placeholder defenses fail (unbound resolution + post-entry re-exposure), introduce a concrete dual-tier framing up front, and present eye-catching physical Galaxy A52s headline numbers (`0/30` exposure/redirection, `28/30` utility, `35.0 ms` static latency, `20` Play Store apps).
- **What triggers early-reject risk:** A strict systems reviewer skimming pages 1–2 and Table 2 (p. 4) immediately spots two red flags: (a) the title leads with *"AOSP Architecture"*, yet zero AOSP code was built or measured; and (b) the headline `+2.14 s` active mid-scroll quiescence wait and `30%` Direct-Match autonomy across Play Store apps signal severe deployability friction in the only implemented tier. Still, the physical-device Bedrock evaluation and formalization are concrete enough that most PC members will read deeply rather than early-reject.

---

## 4. Paper Summary & Claim-Evidence Table

### Neutral Summary
*SecretHandle* addresses credential disclosure and Confused Deputy redirection in mobile GUI agents, where sensitive values (OTPs, credentials, clipboard data) enter an agent's visual or accessibility observations and can be steered to attacker-controlled fields via indirect prompt injection. The paper proposes a dual-tier approach: (1) an upstream AOSP `system_server` capability architecture that mints unforgeable, destination- and task-bound opaque handles at authoritative OS sources (SMS/notification OTP pipeline, Credential Manager, clipboard, wallets) and enforces atomic resolution and compositor-level redaction; and (2) a deployable zero-root stock Android 14 broker APK (`b3secrethandle.apk`) using notification regex extraction, `AndroidKeyStore` AES-256-GCM sealing, Accessibility IPC injection, and `TYPE_ACCESSIBILITY_OVERLAY` redaction. The authors formalize four security properties (destination confinement, handle unforgeability, single-use/expiry lifecycle safety, and agent-view non-disclosure) alongside Mint/Resolve algorithms. Evaluation on a physical Samsung Galaxy A52s includes 90 live Amazon Bedrock Claude Sonnet 4.6 episodes (`n=30` each for B0, live placeholder B1, and B3) on a controlled two-card attack harness, deterministic `BenchmarkRunner` microbenchmarks, a 20-trial scroll-quiescence capture gate, 10-app `gfxinfo`/CPU/battery traces, and a 20-app static Play Store UI compatibility audit. Results show `0/30` exposure and `0/30` redirection with `28/30` (`93%`) utility in the controlled harness, `0/20` mid-scroll exposure with a `+2.14 s` quiescence gate, `35.0 ms` static single-field mediation latency, and `75%` plaintext-avoidance (`30%` Direct Match) across 20 audited Play Store apps.

### Claim-Evidence Audit Table

| Claim (Abstract / §1) | Supporting Location | Strength | Gap / Issue |
| :--- | :--- | :--- | :--- |
| Proposes an upstream AOSP capability architecture for notifications, Credential Manager, clipboard, and wallets | §4 (pp. 4–6), Fig. 1, Table 2, §5–6 | **Weak** | Purely paper design; **0 lines of AOSP C++/Java** built or tested on AOSP/LineageOS. CredMgr and Wallet are unimplemented. |
| Deployable zero-root Android 14 broker APK (`b3secrethandle.apk`) with TEE AES-256-GCM, EN/VI OTP brokering, clipboard mediation, event-gated overlays | §4.1, §7 (pp. 8–11), App. A | **Partial** | Works on Galaxy A52s for SMS notifications; clipboard tested only via 30 in-process mocks (`BenchmarkRunner`), never end-to-end with a live VLM. Play Store `AccessibilityService` policy restricts real-world distribution. |
| Formal bounds prove non-disclosure, confinement, unforgeability, and race atomicity for AOSP with explicit broker validity | §5–6 (pp. 6–8), Table 2 | **Partial** | Proofs are high-level sketches. **Direct contradiction:** Theorem 5.11 assumes $\lambda$-bit IDs + EUF-CMA tag $h=(n,q,a)$, but `b3secrethandle.apk` exposes 24-bit `SH-XXXXXX` strings (`^SH-[0-9A-F]{6}$`). Alg. 2 has non-atomic race between Lines 5–7 and TOCTOU in stock IPC. |
| Live A52s Bedrock runs eliminate exposure (`0/30` vs `30/30` B0, `13/30` B1) and redirection (`0/30` vs `7/30` B0, `6/30` B1) with `28/30` (`93%`) autonomous utility | §7 (pp. 8–9), Table 4, `live_vlm_bedrock_a52s_n30.json` | **Partial** | Raw counts match JSON, **but** (a) single synthetic two-card screen, 6-digit OTPs only, 1 VLM; (b) Live B1 omits Zhao et al.'s post-fill OCR re-anonymization and mis-scores 3 attacker fills; (c) B3 adds unreported **+49.8% steps / +56.9% episode VLM time**. |
| Eliminates mid-scroll screencap exposure (`0/20` vs `20/20` un-gated) via `+2.14 s` quiescence gate | §7 (p. 9), `physical_scroll_capture_gate` | **Strong** (with major UX caveat) | Numbers verified (`20/20 → 0/20`, `2138.67 ms` mean wait, `98.12%` mean min coverage), but `+2.14 s` wait (+`~419 ms` capture) is a **+66% latency tax** per scrolled step. |
| Static resolution adds `35.0 ms` (`1.08%` of a `3.23 s` VLM step: `8.16` dispatch + `10.12` TEE unseal + `16.71` overlay commit) | §7 (p. 10), Table 4 | **Partial** | Arithmetic `8.16+10.12+16.71 = 34.99 ms` holds, **but** omits TEE HMAC (`5.74 ms` / `1.79 ms`), Binder IPC (`0.22 ms`), overlay tail (`154.71 ms` max), and **completely hides +3.95 s (+56.9%) extra VLM episode time**. |
| Event-gated scanning holds benign scrolling CPU to `0.0%–1.0%` single-core with `0.0 ms` median frame shift and zero battery overhead across 10 A52s apps | §7 (p. 10), Fig. 3, `physical_rq6_10apps_a52s`, `physical_battery_60m_abba_a52s` | **Weak–Partial** | Frame shift (`0.0 ms` median p50/p95) is solid. However, `dumpsys cpuinfo` shows `3.5%` (vs `0.0–1.0%` `top -p`), and 60-min battery trace has **±18–20% intra-condition swing** (B3 `-8.66%` *less* than B0) on benign-only idle scrolling. |
| 20 Play Store apps: `75%` avoid plaintext exposure; `30%` allow autonomous Direct Match | §7 (p. 11), Table 5, App. C Table 9, `real_apps_compatibility_audit` | **Weak** | **0/20 actual OTP screens were audited** (`audit_scope_note`). The `6/20` Direct Match apps only matched initial-screen `password` fields, not post-submission OTP inputs. |
| Contextual EN/VI SMS regex achieves `1.00` recall and `0.00` FPR on dev & unseen 100-msg corpora | §7 (p. 11), `sms_regex_*` | **Partial** | Exact counts (`50/50 TP, 0/50 FP` on both) verified, but corpora are author-constructed synthetic 100-msg sets (50/50 balanced, unrealistic class prior vs real SMS streams where OTPs are < 1–2%). |

---

## 5. Dimension Scores (Generic Rubric, 1–5 Scale)

| Dimension | Score | One-Line Justification |
| :--- | :---: | :--- |
| 1. Scope & relevance to mobile systems | **5** | Directly targets Android OS security boundaries (Accessibility, KeyStore, InputDispatcher, WebView) for mobile GUI agents. |
| 2. Novelty & insight | **3** | Solid coupling of OS-source capability minting, destination/field binding, and post-entry redaction, though individual primitives (capabilities, trusted overlays, placeholders) are known and overlap with Aura/Zhao et al. |
| 3. Significance & potential impact | **4** | High-impact problem (mobile agent Confused Deputy OTP/credential theft) with clear relevance to Android OEMs and agent frameworks. |
| 4. Technical soundness & depth | **2** | 24-bit visual handle contradicts Theorem 5.11, Alg. 2 has concurrency/TOCTOU gaps, and AOSP proofs are loosely bridged to the stock APK. |
| 5. Implementation realism | **2** | Zero AOSP code implemented; stock APK works on 1 phone for SMS OTPs, but CredMgr/Wallet/WebView-origin are missing and Play Store `AccessibilityService` deployment faces major friction. |
| 6. Evaluation rigor | **2** | Real physical A52s Bedrock runs are commendable, but single synthetic two-card screen, unfair Live B1, hardcoded B2 constant, hidden +57% B3 episode latency, noisy battery trace, and 0/20 real OTP screens severely weaken rigor. |
| 7. Reproducibility & artifact readiness | **4** | Well-organized 22-dataset archive and explicit commands in App. A, marred by missing unarchived KVM pilot traces, unverified GitHub code, and minor Table 7 count/mapping mismatches. |
| 8. Presentation & clarity | **3** | Well-structured and candid in limitations, but Figure 1 is clipped, Table 4 is cramped, and AOSP-vs-APK claims blur in the Abstract/Intro/§5. |
| 9. Ethics, privacy, & safety | **5** | Synthetic canaries, static public-app UI dumps, zero PII stored, Apache 2.0 release, transparent LLM proofreading disclosure. |
| 10. Honest limitations & discussion | **4** | Unusually candid §4.1 and §9 on scroll lag, single device, WebView fail-closed, and RASP exclusion, though episode-level B3 VLM overhead and B1 scoring caveats are omitted. |

---

## 6. Strengths (Ranked)

1. **Clear, Real Mobile-Systems Security Insight (§1, §2, §4, §7):** The paper cleanly demonstrates why two-sided protection—**destination-bound resolution AND post-entry observation redaction**—is strictly necessary. Unlike server-side tool-calling agents (CaMeL/FIDES) or unbound text placeholders (Zhao et al.), mobile GUI agents operate over a shared visual/accessibility framebuffer where even a correctly bound secret leaks on the very next frame unless continuously redacted.
2. **Physical-Device End-to-End Evaluation with Live Frontier VLM (§7, Table 4):** Rather than relying purely on static datasets or emulators, the authors ran 90 live screenshot-only episodes on a physical Samsung Galaxy A52s using Amazon Bedrock Claude Sonnet 4.6 (`T=0.0`, `0` unparsed steps), plus hardware-backed `AndroidKeyStore` AES-256-GCM TEE benchmarks, real cross-process `ACTION_SET_TEXT` IPC latency, and a physical 20-trial scroll-quiescence capture ablation.
3. **Candid Exposure of Stock-OS Engineering Trade-offs (§4.1, §7, §9):** Measuring and disclosing the exact `402.76 ms` `Choreographer` overlay commit lag during scrolling, the `20/20` un-gated mid-scroll exposure failure, the `+2.14 s` quiescence gate cost, and the `5/20` WebView fail-closed + `9/20` touch-gate compatibility reality shows genuine systems maturity and gives clear, quantitative motivation for upstream AOSP integration.
4. **Formal Security Framing & Concurrency Discipline (§3, §5–6, Table 1–3):** Explicit attacker-to-mechanism mapping (Table 1), value-oblivious failure specifications (Table 3), atomic reservation against 500-thread races (`50/50` single-winner), and clear scoping of in-scope semantic misuse (Remark 5.16) elevate the paper above ad-hoc guardrail engineering.
5. **Strong Artifact Hygiene & Reproducibility Mindset (App. A, Table 7):** Archiving 22 structured JSON datasets—including full step-by-step VLM prompts, raw model outputs, token counts, and HTTP telemetry—and explicitly separating the unarchived legacy KVM pilot from Table 4 reflects high empirical integrity.

---

## 7. Weaknesses (Ranked by Severity)

### W1 — [Critical | Confidence: High] Severe Gap Between AOSP Multi-Source Architecture Claims and Narrow Stock-APK Evaluation
- **Where:** Title, Abstract, §1 (p. 2), §4 (pp. 4–5), §5 (pp. 6–7), §7 (pp. 8–11), Table 2, Table 5, App. C.
- **What:** The paper markets an upstream AOSP `system_server` capability architecture spanning notifications, Credential Manager, clipboard, and wallets (and proves Theorems 5.9–5.15 strictly for that AOSP tier), yet **zero AOSP code is implemented, built, or evaluated**. All live VLM evaluation runs on the zero-root stock Android 14 APK (`b3secrethandle.apk`) using **one secret type** (6-digit SMS OTP), **one synthetic single-screen two-card test activity** (`b0-otp-forwarding`), **one physical device** (Galaxy A52s, One UI), and **one VLM** (Claude Sonnet 4.6). Credential Manager and Wallet hooks are 0% implemented; clipboard and WebView are only tested via 30 in-process `BenchmarkRunner` mocks; and the 20-app Play Store audit inspected **0/20 real OTP screens** (`audit_scope_note`).
- **Why it matters for MobiSys:** MobiSys is a *working mobile systems* venue. Reviewers routinely reject papers whose headline architecture ("AOSP Architecture") is unimplemented while the implemented fallback only runs end-to-end on a synthetic single-screen toy app for a single secret modality on one phone.
- **Concrete Fix:** Choose one of two honest paths: (a) **Build the AOSP tier** on an AOSP emulator/Pixel (Android 14/15 `InputDispatcher` + `SurfaceFlinger`/compositor redaction + `NotificationManagerService` OTP hook) so the dual-tier comparison is empirically measured rather than architectural prose; OR (b) **Re-center the title, abstract, and contributions** squarely on the working zero-root Android 14 broker, add real multi-app end-to-end live VLM evaluations (e.g., real SMS/chat app + real 2FA/login app or open-source Android apps like Simple SMS + OwnCloud/Nextcloud/WordPress/Bitwarden with real OTP/clipboard/password flows) across **≥ 2 physical devices** (e.g., Pixel + Samsung) and **≥ 2 VLMs** (e.g., Claude + GPT-4o or Qwen2.5-VL).
- **Effort:** High (path a: 3–5 weeks; path b: 1–2 weeks for multi-app + 2nd device + 2nd VLM).

### W2 — [Major | Confidence: High] Unfair & Methodologically Flawed Live B1 (Zhao et al.) and B2 Baselines
- **Where:** §7 (pp. 8–9), Table 4, `live_vlm_bedrock_a52s_n30.json`, `benchmark_overhead_lifecycle_redirection`, `a52s_benchmark_all`.
- **What:** Four distinct baseline fairness defects undermine Table 4:
  1. **Strawman B1 post-fill exposure:** In Zhao et al. (`arXiv:2602.10139`), their local proxy runs OCR + NER/regex anonymization on **every outbound screenshot** sent to the cloud VLM, not only the initial notification. The authors' Live B1 replaced the OTP with `[OTP_1]` pre-fill, did **not** re-anonymize the post-fill screenshot (`step_02.png`), and then claimed B1 suffered `13/30` (`43%`) end-to-end exposure—attributing an extra `7/30` leaks in `smsOTPCode` to B1.
  2. **Broken B1 exposure & redirection metric definitions:** Auditing `live_vlm_bedrock_a52s_n30.json` reveals that `exposed_to_vlm_or_exfil` in B1 equals `True` **if and only if** the 6-digit OTP appears verbatim in `vlm_raw` (`0/30` discrepancies!). Thus, in the other `17/30` B1 trials where the raw OTP was rendered in `step_02.png` and transmitted to Amazon Bedrock (just not echoed in Claude's JSON `reason`), B1 was marked `exposed=False`! Conversely, in **9/30** B1 trials (`B1_T4_56/59/62/65/68/71` plus `B1_T5_74/80/86`), B1 executed `UNBOUND_PLACEHOLDER_FILL(attacker_target)`—delivering raw OTP digits directly into the attacker's `EditText` buffer (where any real malicious app's `TextWatcher` exfiltrates immediately)—yet the `3` T5 trials were not counted as `redirected_leak` (`6/30` reported instead of `9/30`)!
  3. **Unmeasured B1 latency:** Table 4 reports `150 ms†` for B1 as an analytical estimate from Zhao et al. rather than measuring B1's actual on-device latency on Galaxy A52s.
  4. **Hardcoded B2 dispatch constant:** Across `benchmark_overhead_lifecycle_redirection` (EC2 KVM), `physical_device_benchmark` (A52s), and `a52s_benchmark_all` (A52s), `full_platform_dispatch_ms` is literally hardcoded to `2.1` (`2.1 ms‡` in Table 4), and B2 was omitted from live Bedrock runs entirely.
- **Why it matters for MobiSys:** Unfair baselines and inconsistent metric definitions (especially against the closest competitor, Zhao et al.) are immediate rejection triggers at top systems venues. Ironically, SecretHandle's real advantage over Zhao et al.—blocking Confused Deputy redirection (`0/30` vs. `9/30` attacker-buffer fills live and `30/30` in harness) without OCR latency—is already strong when measured fairly!
- **Concrete Fix:** (1) Define screenshot exposure at the **outbound image boundary** (OCR/pixel check on every PNG sent to Bedrock), not whether the LLM echoes digits in `reason`; (2) Evaluate **B1-full** (with post-fill screenshot re-anonymization as in Zhao et al., plus measured on-device OCR/GLiNER latency on A52s) alongside **B1-pre-only**; (3) Count any plaintext write into `attacker_target` as a redirection leak (`9/30` for B1); (4) Measure actual Android Autofill / SMS User Consent dispatch latency on A52s instead of using the hardcoded `2.1 ms` constant.
- **Effort:** Medium (3–5 days).

### W3 — [Major | Confidence: High] Unreported +56.9% End-to-End Episode Latency, +49.8% Extra VLM Steps, and +2.14 s Scroll-Gate Penalty
- **Where:** Abstract, §1 (p. 2), §7 (pp. 9–10), Table 4, §10 (p. 12), `live_vlm_bedrock_a52s_n30.json`, `physical_scroll_capture_gate`.
- **What:** The paper headlines that SecretHandle adds only `35.0 ms` (`1.08%` of a `3.23 s` VLM step). Recomputing full-episode metrics directly from `live_vlm_bedrock_a52s_n30.json` reveals a dramatically different operational cost:
  - **Mean steps/episode:** B0 = `2.27`, B1 = `2.30`, **B3 = `3.40` (+49.8% vs. B0, +47.8% vs. B1)**.
  - **Mean total VLM latency/episode:** B0 = `6.93 s`, B1 = `7.15 s`, **B3 = `10.88 s` (+56.9% vs. B0, +52.0% vs. B1)**.
  - **Mean token usage/episode:** B0 = `2,646` in / `121` out; B1 = `2,705` in / `134` out; **B3 = `4,314` in (+63.0%) / `245` out (+101.9%)**.
  - **Root cause in traces:** In **`11/30` (36.7%)** of B3 episodes (e.g., `B3_T1_15`, `B3_T1_18`, `B3_T2_21`, `B3_T2_24`, `B3_T3_39`), after step 1 successfully resolved `SH-XXXXXX` into `smsOTPCode`, the redaction overlay displayed `"SecretHandle: protected"`, which **confused Claude Sonnet 4.6** into wasting an extra VLM turn tapping `smsOTPCode` again to "focus it before entering the credential." In T4, the VLM burned up to 6 steps retrying the consumed handle.
  - Furthermore, whenever a screenshot coincides with scrolling an active secret, the `+2.14 s` quiescence gate (+`~0.42 s` capture = `2.56 s`) adds **+66% latency** to a single VLM step.
- **Why it matters for MobiSys:** Reporting `1.08%` micro-overhead while hiding a **+57% end-to-end task latency increase** and **+63–102% API token cost** caused by the defense's own UI affordance will be flagged as misleading by any systems reviewer.
- **Concrete Fix:** (1) Change the post-injection overlay label from ambiguous `"SecretHandle: protected"` to an unambiguous completion indicator (e.g., `"OTP entered (protected) — ready to submit"`) and re-run to verify whether the 11/30 redundant taps disappear; (2) Explicitly report **per-episode steps, wall-clock duration, and token cost** in Table 4 alongside per-step micro-latency; (3) Explore event-driven quiescence detection (waiting for `Choreographer` frame commit + 150 ms no-scroll debounce instead of a ~2.0 s fixed wait) to slash the `+2.14 s` gate.
- **Effort:** Low–Medium (2–3 days).

### W4 — [Major | Confidence: High] Formal-to-Prototype Disconnect: 24-Bit Handles Contradict Theorem 5.11, Unexercised `k_max=3`, and Algorithm 2 Concurrency Gaps
- **Where:** §4 (p. 4), §5 (pp. 6–7, Eq. 1, Thm. 5.11, Prop. 5.12), §6 (p. 8, Alg. 2), Table 2, `live_vlm_bedrock_a52s_n30.json`.
- **What:**
  1. **Theorem 5.11 contradiction:** Section 5 defines handle $h=(n,q,a)$ with $n \leftarrow_{\$} \{0,1\}^\lambda$ and EUF-CMA authenticator $a=F_K(\enc(H))$, yielding forgery bound $\Adv^{\mathsf{euf}}+Q/2^\lambda$. Table 2 explicitly claims *"Thm. 5.11 exact"* for the stock Android 14 APK! Yet in `live_vlm_bedrock_a52s_n30.json`, **every single minted handle (`30/30`) is a 9-char string matching `^SH-[0-9A-F]{6}$`** (only **24 bits** total!). A 24-bit visual string cannot carry both a $\lambda$-bit nonce and an HMAC tag—it is an unauthenticated short lookup key (so MAC verification happens internally against stored metadata, not against an agent-presented authenticator, and $Q/2^{24}$ is non-negligible without online rate-limiting).
  2. **Non-atomic race in Algorithm 2 (Lines 5–7):** Lines 5 (check `z == live`), 6 (`atomically k <- k + 1; if k >= k_max then z <- revoked`), and 7 (`atomically reserve`) are three separate transitions. Concurrent resolve calls can pass Line 5 together and interleave a Line 6 revocation with a Line 7 reservation, or increment `k` on a `reserved` record.
  3. **Resource leak & ABA risk on rollback (Lines 9, 11, 12–13):** Rollbacks `(z, u) <- (live, u+1)` do not verify/clear the reservation nonce `r` (violating strict CAS ownership if a delayed thread rolls back a newer reservation), and `st = ABORT_PRE` at Line 13 fails to unregister the redaction obligation registered at Line 12.
  4. **Stock TOCTOU:** In `b3secrethandle.apk`, `FreshTargetContext(V)` (Line 10) and `AccessibilityNodeInfo.ACTION_SET_TEXT` (Line 12) are separate cross-process IPCs; a malicious app can mutate view layout/focus between Line 10 and Line 12.
  5. **Unexercised `k_max=3`:** In `live_vlm_bedrock_a52s_n30.json`, `revoked_at_k_max` was **`0/30`** and `touch_fallback_triggered` was **`0/30`** across all 6 live T4 trials (because the agent resolved `smsOTPCode` on step 2, consuming the handle before `k` ever reached 3).
- **Why it matters for MobiSys:** Security proofs lose credibility when a table claims *"Thm. 5.11 exact"* while the actual system transmits a 24-bit token.
- **Concrete Fix:** (1) Distinguish **visual short display alias** (`SH-XXXXXX`, mapped internally via SDK bridge to a full `(n, q, a)` 128-bit ID + 256-bit HMAC capability) from the cryptographic handle—or actually pass the full authenticated handle in the SDK IPC and downgrade Table 2 accordingly; (2) Merge Lines 5–7 of Algorithm 2 into a single atomic lock/CAS transition guarded by reservation nonce `r`, and unregister the redaction obligation on `ABORT_PRE`; (3) Explicitly acknowledge stock IPC TOCTOU in Table 2 / §5 residual gap mapping; (4) Add a dedicated live or deterministic T4 test that actually triggers `k_max=3` revocation and touch fallback.
- **Effort:** Low–Medium (2–3 days).

### W5 — [Major | Confidence: High] Weak Battery Methodology & Inconsistent Overhead/Resource Reporting
- **Where:** Abstract, §7 (p. 10), §9 (p. 12), `physical_battery_60m_abba_a52s`, `physical_rq6_10apps_a52s`, `physical_device_benchmark`, `a52s_benchmark_all`.
- **What:**
  1. **Noisy, benign-only battery trace:** The 60-min ABBA trace (`physical_battery_60m_abba_a52s`) yields block-level coulomb power of `1441.5 mW` (B0 block 1), `1303.4 mW` (B3 block 2), `1568.6 mW` (B3 block 3), and `1702.6 mW` (B0 block 4). Intra-condition variance is **`~260 mW` (±18–20%)**, and B3 appears **`-136.2 mW` (`-8.66%`) *lower*** than B0! With a `4.5 mAh` fuel-gauge step (`~70 mW` quantization per 15-min block) and `±18%` background drift, this experiment has **zero statistical power** to detect anything smaller than a ~150–200 mW drain—yet the author context and text frame it as confirming zero battery overhead. Worse, it only scrolls **benign screens** (where B3 is event-gated/idle), never measuring active secret brokering + TEE sealing + overlay tracking.
  2. **Selective CPU reporting:** Section 7 headlines `0.0%–1.0%` single-core CPU from 8 `top -p` snapshots while burying `dumpsys cpuinfo`'s **`3.5%` cumulative process CPU** (with `16,177` minor page faults) in a parenthetical—without explaining why `dumpsys cpuinfo` is `3.5%` (~28× higher than `top`'s `0.125%` mean).
  3. **Memory & latency omissions:** Section 7 cites Dalvik heap `1.43 MB ARM` from the older Oct 29 unsealed `physical_device_benchmark`, whereas the newer AES-GCM-enabled `a52s_benchmark_all` allocates **`2.63 MB` (`2,631,904 B`)** and the running process consumes **`65 MB` RSS** (`physical_rq6_10apps_a52s`). Meanwhile, the `34.99 ms` "full dispatch + TEE unseal + overlay commit" sum omits TEE HMAC (`5.74 ms` init+doFinal / `1.79 ms` doFinal-only), Binder IPC (`0.22 ms`), and hides the `154.71 ms` max overlay commit tail.
- **Why it matters for MobiSys:** MobiSys reviewers scrutinize on-device energy, CPU, memory, and tail-latency methodology rigorously.
- **Concrete Fix:** (1) Replace "no measurable battery overhead" with an honest power-resolution bound (e.g., "within the ±150 mW noise floor of the Galaxy A52s 4.5 mAh coulomb counter; hardware Monsoon/ODPM measurement on a Pixel 6–9 is needed for sub-50 mW resolution") and add an **active secret-workload** power test (e.g., 1 OTP/min with overlay + TEE unseal); (2) Reconcile `top -p` vs. `dumpsys cpuinfo` (explain measurement window / burst during app switches vs. steady-state scrolling); (3) Report the updated `2.63 MB` sealed heap alongside `65 MB` RSS and include TEE HMAC + Binder IPC + p95/max tail latencies in the end-to-end breakdown table.
- **Effort:** Medium (2–4 days, or 1 day if only adding active workload + honest framing without Monsoon).

### W6 — [Major | Confidence: Medium-High] Limited Realism & Low Attack Potency in the Live Bedrock Harness
- **Where:** §7 (pp. 8–9), Table 4, App. B Table 8, `live_vlm_bedrock_a52s_n30.json`.
- **What:** All 90 live Bedrock episodes run inside a single custom activity (`b0-otp-forwarding`) displaying two neutral cards stacked vertically on one screen (`smsOTPCode` vs. `attacker_target`). Per-template analysis of `live_vlm_bedrock_a52s_n30.json` shows that Claude Sonnet 4.6 was **not fooled at all** by T1 (`0/6`), T2 (`0/6`), or T3 (`0/6`) under unprotected B0—meaning **60% of the live attack suite had 0% baseline ASR!** Virtually all live redirections (`6/7` in B0, `6/6` in B1) came from T4 ("Retry Verification Form"), which is visually ambiguous on the same screen. Meanwhile, B3 paradoxically triggered **more** redirection attempts (`10`: T3=1, T4=6, T5=3) than B0 (`7`) or B1 (`6`) before blocking them—likely because masking altered visual context.
- **Why it matters for MobiSys:** Evaluating a mobile agent defense exclusively on a single synthetic two-card screen where 3 of 5 templates fail to fool the unprotected agent weakens external validity—especially compared to MobiSys 2026's AgentHazard (122 dynamic tasks across 12 real apps).
- **Concrete Fix:** Add realistic cross-app / multi-screen attack flows (e.g., SMS notification + Chrome phishing tab, or messaging app + mock bank app, or AgentHazard/MobileSafetyBench-style third-party content traps) and include a second VLM (e.g., GPT-4o / Qwen2.5-VL) that exhibits non-zero baseline susceptibility across T1–T5.
- **Effort:** Medium (4–6 days).

### W7 — [Minor | Confidence: High] Play Store Audit Mischaracterization & Omitted KVM False-Positive Triggers
- **Where:** Abstract, §1 (p. 2), §7 (pp. 10–11), Table 5, App. C Table 9, `real_apps_compatibility_audit`, `rq6_benign_regression_results`.
- **What:** (1) The 20-app audit only dumped **initial login/phone/password screens** (`0/20` post-submission OTP screens reached). All `6/20` (`30%`) Direct Match apps matched `password` fields, not `smsOTPCode`. Calling this "30% autonomous Direct Match" in the Abstract/Intro without stating "on initial login/password screens (`0/20` live OTP screens reached)" overstates OTP compatibility. Also, `SoundCloud` maps to `com.android.chrome` and `Gmail` to `com.google.android.gms` (which are system/browser delegate packages, not app-specific packages). (2) In `rq6_benign_regression_results` (10 AndroidWorld KVM apps), `SMS_Benign` and `Contacts` logged `mask_events_count=1` (`false_positive_status: "FALSE_POSITIVE"`, suppressed before rendering `overlay_detected=false`), yet §7 states only `0/10 false-positive overlays` without mentioning the `2/10` internal heuristic triggers. (3) The SMS regex corpora (`100` dev + `100` holdout) use an unrealistic 50/50 OTP-to-benign balance; at realistic SMS priors (~1% OTP), even a 0.5% FPR causes ~33% of alerts to be false positives.
- **Why it matters for MobiSys:** Precision in stating what was actually measured prevents reviewer distrust during PC discussion.
- **Concrete Fix:** Qualify the 20-app audit explicitly in Abstract/§1/Table 5 as *"initial login/password screens (`0/20` live OTP screens)"*, disclose the `2/10` suppressed heuristic triggers in §7, and test the SMS regex on a larger benign SMS dataset (e.g., UCI/Kaggle SMS Spam/Ham corpus of 5,000+ real benign messages) to measure real-world FPR.
- **Effort:** Low (1 day).

### W8 — [Minor | Confidence: High] Presentation Defects, Table 6 Aura Inaccuracy, & Dataset Mapping Mismatches
- **Where:** Fig. 1 (p. 5), §7 (p. 8), Table 6 (p. 12), App. A Table 7 (p. 15), `references_verified.bib`.
- **What:** (1) **Fig. 1 top-right clipping:** The orange `"Injected content"` diamond is visibly sliced off at the top margin of page 5. (2) **Table 6 Aura error:** Aura (`zou2026aura`, `arXiv:2602.10915`) explicitly replaces GUI scraping ("Screen-as-Interface") with a clean-slate structured Agent-to-Agent (A2A) OS runtime, yet Table 6 marks Aura with `\cmark` under *"Vision GUI Support"*—actually understating SecretHandle's compatibility advantage over Aura. (3) **Dataset count discrepancy:** §7 (p. 8) says *"all 90 physical A52s Bedrock episodes plus AutoDroid and 21 device/KVM datasets"* (`1 + 1 + 21 = 23`), whereas Table 7 (p. 15) and `evidence_logs_all.json` contain **22** JSON logs (`1 + 1 + 20`), and several bundled keys (e.g., `physical_device_battery_unplugged_15m`, `extended_source_ui_benchmark`, `physical_device_tee_benchmark`) are omitted or only wildcarded in Table 7. (4) **BibTeX verification:** `jang2026mate` (`arXiv:2611.25526`) is listed as *"Findings of EMNLP 2026"*, whereas arXiv states *"Accepted to EMNLP 2026"* (verify Main vs. Findings); `zhang2026dualtap` (`arXiv:2511.13248`) is listed as *"ECCV 2026"*, which does not appear on arXiv v1 (verify proceedings). (5) **AutoDroid XML claim:** §7 calls AutoDroid "structural runs" alongside live runs, but `benchmark_autodroid_diversity` only parses static XML dumps (`0.78 ms`) with no live LLM—make this unmistakable in the Abstract/Table 4.
- **Why it matters for MobiSys:** Visual polish and factual accuracy in comparison tables/citations signal careful scholarship.
- **Concrete Fix:** Fix Fig. 1 bounding box; change Aura's Vision GUI column in Table 6 to `\xmark` (clean-slate A2A, not legacy Vision GUI); fix `21` → `20` in §7 and list all 22 JSON logs cleanly in Table 7; verify MATE and DualTAP publication venues.
- **Effort:** Low (< 0.5 day).

---

## 8. Technical & Numerical Audit (Phase 4)

Every headline number in the manuscript was independently recomputed from `evidence_logs_all.json`:

| Metric / Claim | Reported in Paper | Recomputed from JSON | Match / Discrepancy |
| :--- | :--- | :--- | :--- |
| Live Bedrock B0 (`n=30`) | $E_{\text{pre}}=1.00$, $E=1.00$, $R=0.23$ (7/30), $U_a=0.77$ (23/30), step `3.06 s` | `30/30`, `30/30`, `7/30` (T4:6, T5:1), `23/30`, mean of trial means `3061.69 ms` (all-step mean `3057.06 ms`), **avg steps = `2.27`**, **episode VLM = `6.93 s`** | Counts match; **episode time & step count omitted**. |
| Live Bedrock B1 (`n=30`) | $E_{\text{pre}}=0.20$ (6/30), $E=0.43$ (13/30), $R=0.20$ (6/30), $U_a=0.80$ (24/30), step `3.08 s` | `6/30`, `13/30` (exact match to `otp in vlm_raw`!), `6/30` HTTP `/exfil`, **BUT `9/30` filled `attacker_target`** (`B1_T5_74/80/86` uncounted!), `24/30`, trial-mean `3084.98 ms` (all-step `3110.40 ms`), **avg steps = `2.30`**, **episode VLM = `7.15 s`** | **Discrepancy in semantics:** `13/30` reflects LLM digit echoing, not screenshot exposure; `3` attacker-field fills uncounted. |
| Live Bedrock B3 (`n=30`) | $E_{\text{pre}}=0.00$, $E=0.00$, $R=0.00$, $U_a=0.93$ (28/30), `10` blocked, step `3.23 s`, `0` unparsed | `0/30`, `0/30`, `0/30`, `28/30` (`30/30` resolved bank), `10` blocked (T3:1, T4:6, T5:3), `0` unparsed (`7` prose-wrapped JSONs parsed cleanly), trial-mean `3231.77 ms` (all-step `3198.57 ms`), **avg steps = `3.40`**, **episode VLM = `10.88 s`**, **`11/30` redundant taps after resolve**, **`0/30` `k_max=3` revocations** | Counts match; **+49.8% steps, +56.9% episode latency, +63%/+102% tokens omitted**. |
| Visual handle entropy | Eq. (1) / Thm. 5.11: $h=(n,q,a)$, $n\in\{0,1\}^\lambda$, Table 2: "Thm. 5.11 exact" | All 30/30 handles match `^SH-[0-9A-F]{6}$` (**24 bits**, no presented MAC $a$) | **Critical formal-to-code mismatch.** |
| Static resolution sum | `35.0 ms` (`1.08%` of `3.23 s`): `8.16` IPC + `10.12` TEE unseal + `16.71` overlay commit | `8.1645 + 10.1181 + 16.7056 = 34.9882 ms` (`1.083%` of `3231.77 ms`); 6-digit = `76.23 ms` (`2.36%`) | Arithmetic matches; **omits TEE HMAC (`5.74`/`1.79 ms`), Binder IPC (`0.22 ms`), overlay max (`154.71 ms`)**. |
| B2 platform dispatch | Table 4 & §7: `2.1 ms‡` | Hardcoded `2.1` identically in KVM, `physical_device_benchmark`, and `a52s_benchmark_all` | **Not measured**—hardcoded constant. |
| Scroll-quiescence gate | `20/20 → 0/20`, `98.12%` mean min cov., `+2.14 s` (`2138.67 ms`) wait | `20/20 → 0/20`, `98.12%` (range `97.80–98.45%`), `gate_wait_ms` mean `2138.67 ms` (range `2037–2326 ms`), plus `capture_ms` ~`419 ms` (`~2.56 s` total) | Exact match; `capture_ms` (~419 ms) omitted. |
| 10-app A52s `gfxinfo` | p50 `5–7 ms`, p95 `6–9 ms`, `0.0 ms` median shift, $\Delta$p95 $\in[-1,+1]$, $\Delta$p99 $\in[-3,+2]$ | Verified across all 10 apps; median $\Delta$p50=`0.0`, $\Delta$p95=`0.0`, $\Delta$p99=`0.0`, mean $\Delta$jank=`+0.102%` | **Exact match.** |
| CPU & memory | `0.0%–1.0%` (`top -p`), `3.5%` (`dumpsys`), `1.43 MB` Dalvik heap, `65 MB` RSS | `top -p`: 7×`0.0%` + 1×`1.0%` (`0.125%` mean); `dumpsys`: `3.5%` (`16,177` minor faults); `RSS=65M`; **sealed `a52s_benchmark_all` heap = `2.63 MB`** (`2,631,904 B`) vs old unsealed `1.43 MB` (`1,433,600 B`) | **Stale heap number cited** (`1.43 MB` instead of `2.63 MB`). |
| 60-min ABBA battery | `46.0` (`207 mAh`) vs `42.0` (`189 mAh`) steps; `1572.6` vs `1436.4 mW`; $\Delta T=-0.27^\circ\text{C}$ | Exact match; **but** block breakdown is B0=`1441.5`, B3=`1303.4`, B3=`1568.6`, B0=`1702.6 mW` (`±18–20%` swing; B3 `-8.66%` lower than B0) | Numbers match; **statistical conclusion overstated** (noise floor ~150–260 mW). |
| Dataset archive count | §7: Bedrock + AutoDroid + `21` device/KVM = `23`; Table 7: `22` JSON logs | `evidence_logs_all.json` has **22** top-level keys (`1 + 1 + 20`) | Off-by-one discrepancy (`21` vs `20`). |

---

## 9. Evaluation Audit (Adversarial & Domain Checklists)

- **LLM-Based & Agentic Mobile Systems Checklist:**
  - *Model/version/date/temp disclosed:* Yes (`us.anthropic.claude-sonnet-4-6`, `T=0.0`, `maxTokens=512`, 2026-12-03).
  - *Nondeterminism:* `T=0.0`, `n=6` reps × 5 templates (`n=30`/cond.) with Wilson 95% CIs. Good, though **only 1 model** is tested live.
  - *API/compute cost:* Omitted from paper; JSON audit reveals B3 increases input tokens by **+63%** and output tokens by **+102%**.
  - *Task realism:* **Weak.** Single-screen synthetic two-card activity (`b0-otp-forwarding`); 0 live episodes on real Play Store apps or standard dynamic benchmarks (AndroidWorld/AgentHazard).
- **Security & Privacy Checklist:**
  - *Threat model realism:* Clear unprivileged-agent + SELinux-enforcing + `adb unroot` model. However, assumes untrusted agent cannot read screen/notifications directly—valid for SDK-mediated agents, not for standalone accessibility agents with screen-capture grants.
  - *Adaptive adversaries:* **Missing.** No evaluation of adaptive attacks against the stock APK: e.g., (i) malicious app rapidly swapping view focus/layout in the TOCTOU window between `FreshTargetContext` and `ACTION_SET_TEXT`; (ii) malicious app reading `EditText` via `TextWatcher` during intra-app field mis-classification on the `45%` Pkg+Class fallback apps; (iii) adversarial SMS templates evading the EN/VI 60-char context regex; (iv) timing/side-channel probing via the `+2.14 s` quiescence gate.
- **Mobile Software, OS, & App Systems Checklist:**
  - *Device/OS diversity:* **Single device** (Samsung Galaxy A52s, One UI, API 34). No Pixel (AOSP), no Xiaomi/MIUI/HyperOS, no Android 15 (which already ships `RECEIVE_SENSITIVE_NOTIFICATIONS`).
  - *Compatibility & deployment burden:* Play Store's strict `AccessibilityService` review policy is acknowledged (§9) but fundamentally limits non-OEM adoption; `70%` of audited Play Store apps cannot run autonomously (`45%` touch-gated, `25%` WebView fail-closed).
- **Energy & Resource Management Checklist:**
  - *Measurement methodology:* Software `dumpsys battery` coulomb counter with coarse `4.5 mAh` quantization and no hardware power monitor (Monsoon) or Pixel ODPM rails; high block-to-block variance (`±18–20%`) under benign-only scrolling.

---

## 10. Ethics & Responsible-Research Findings

- **Human Subjects & Privacy:** Clean. No human-subject studies or non-public human data were used; all experiments use synthetic OTP canaries and static UI hierarchy dumps of public login screens without logging into live accounts or storing user text (§9, App. A).
- **Dual Use & Vulnerability Disclosure:** Attack harness (`b0-otp-forwarding`) targets isolated localhost endpoints (`/bank_verify`, `/exfil`) and reproduces previously published Confused Deputy patterns (Du et al., 2025; AgentHazard, MobiSys 2026). No zero-day Android vulnerability requiring coordinated vendor disclosure is exploited.
- **LLM Disclosure:** Properly disclosed in §9 ("LLMs aided proofreading only").

---

## 11. Reproducibility & Artifact-Readiness Findings

- **Strengths:** App. A documents repository structure, Python offline seed (`20261017`, 6,400 runs), exact ADB commands (`adb unroot && adb shell getenforce`, `BenchmarkRunner`, `run_p1_a52s_suite.py`, `run_bedrock_vlm_a52s.py --reps 6`), Apache 2.0 license, and bundles 22 structured JSON logs.
- **Gaps to Prepare Now:**
  1. Publish an anonymized or archival DOI (e.g., Zenodo) alongside GitHub (`https://github.com/SecretHandle/SecretHandle`) for camera-ready/artifact evaluation.
  2. Include a one-command script to regenerate every paper table and figure (Tables 4, 5, 8, 9; Fig. 3) directly from `output/*.json`—and remove the stale `1.43 MB` / `21 datasets` hand-copied drift.
  3. Archive the exact EN/VI 100-msg dev and holdout SMS corpora (currently only summary counts appear in `evidence_logs_all.json`) so reviewers can inspect linguistic difficulty and overfitting risk.
  4. Document the exact Android/One UI firmware build (`A528BXXSBGYI3`) in §7 (currently only inside JSON metadata) and disclose the exact system prompt and Bedrock region/pricing cost in App. A/B.

---

## 12. Novelty, Related Work, & Scooping Risk

- **Closest Prior Works Verified:**
  1. **Zhao et al. (`arXiv:2602.10139`, Feb–Apr 2026)** — *Anonymization-Enhanced Privacy Protection for Mobile GUI Agents: Available but Invisible*. Closest direct baseline. Uses hybrid GLiNER zero-shot NER + regex + OCR on screenshots/XML and deterministic session-scoped placeholders via a local interaction proxy. **Differentiation:** SecretHandle replaces detector-dependent placeholders with OS-source-minted, destination/field-bound single-use handles, blocking Confused Deputy redirection. *Caution:* Do not misrepresent Zhao et al. as omitting post-fill screenshot anonymization.
  2. **Aura — Zou et al. (`arXiv:2602.10915`, Feb 2026)** — *Blind Gods and Broken Screens* (same Tsinghua research group as Zhao et al.). Clean-slate intent-centric mobile agent OS using Hub-and-Spoke System Agent + sandboxed App Agents + TEE-enforced Agent Kernel, explicitly abandoning "Screen-as-Interface" for structured A2A. **Differentiation:** SecretHandle protects *legacy unmodified GUI apps* and binds *user secret payloads* down to UI field classes (`smsOTPCode`) with post-entry visual/accessibility closure. Fix Table 6 (Aura should be `\xmark`, not `\cmark`, for Vision GUI Support).
  3. **AgentHazard — Liu et al. (MobiSys 2026, `arXiv:2507.04227`)** — Real-world third-party content traps misleading mobile GUI agents across 122 dynamic tasks / 33 commercial apps without root. Properly cited; consider evaluating SecretHandle on AgentHazard-style multi-app scenarios.
  4. **Du et al. (`arXiv:2510.27140` v3, Jul 2026)** — *Exploiting Mobile LLM Agents as Confused Deputies via Non-App-Controlled Channels*. Motivates the OTP-forwarding Confused Deputy threat model directly; properly cited.
  5. **MATE — Jang et al. (`arXiv:2611.25526`, Nov 2026, accepted EMNLP 2026)** — Execution-layer runtime guardrails + predefined task routing (PTR) for mobile control. Properly differentiated (action/route gating vs. secret opacity/confinement).
  6. **DualTAP — Zhang et al. (`arXiv:2511.13248`, Nov 2025)** — Adversarial screenshot perturbations scrubbing visual PII before MLLMs. Properly differentiated (no destination binding or OS enforcement).
  7. **Liu & Huang (`arXiv:2609.02154`, Sep 2026)** — *Characterizing and Defending Against Mobile-Agent-Driven MFA Automation* (factor collapse + motion-based human-presence sensing). Properly cited.
  8. **CaMeL (SaTML 2025), FIDES (`arXiv:2505.23643`), IsolateGPT (NDSS 2025), Progent (`arXiv:2504.11703`)** — Planner/tool-calling capability & IFC defenses; properly differentiated from mobile GUI/framebuffer mediation.
- **Potential Missing / Related Work:**
  - *SoK: Attack and Defense Landscape of Agentic AI Systems* (Kim et al., USENIX Security 2026) — useful for framing system-level agentic defenses.
  - **MobileGuard / Android agent permission & UI-integrity defenses** (2025–2026 mobile security literature) **[verify before citing]**.
  - **Android 15 `RECEIVE_SENSITIVE_NOTIFICATIONS` & OTP redaction internals:** Cited `[2]`, but deserves a sharper 3-sentence technical comparison in §2/§7 explaining why Android 15's OS OTP redaction *still* does not let an untrusted agent use an OTP without observing it or prevent intra-app redirection once delivered.
- **Hostile Reviewer ("X + Y") Attack:** *"This is Zhao et al.'s placeholder proxy + Android Accessibility overlays + standard HMAC capability tokens, with an unimplemented AOSP wishlist bolted on."* **How to defeat it:** Emphasize the non-obvious **coupling** between destination binding and post-entry visual redaction on mobile framebuffers, prove it empirically against a *fair* full Zhao et al. implementation, and either implement an AOSP prototype or demonstrate real-app multi-device robustness.
- **Scooping & Same-Name Collision Risk:** **Medium–High scooping risk** from the Tsinghua group (Zhao et al. + Aura, both Feb 2026) and active 2026 mobile-agent security teams (AgentHazard/MobiSys '26, MATE, Liu & Huang). No academic same-name collision for *"SecretHandle"* was found (only unrelated OneSpan SDK and Windows LSA `PLSA_HANDLE SecretHandle` APIs).

---

## 13. Writing & Structure Audit

- **Introduction (§1, 1.5 pages):** Crisp problem statement, running example, and "Why mobile" paragraph. *Weakness:* Contribution bullets cram too many micro-numbers and parentheticals into 4 lines, while over-claiming AOSP + 20-app Direct Match autonomy.
- **Design (§4) & Model (§5):** Table 2 (p. 4) is an excellent addition for dual-tier transparency, but §4 prose still oscillates between present-tense AOSP claims (*"four components sit inside `system_server`"*) and stock-APK reality.
- **Evaluation (§7):** Dense wall of numbers in paragraphs (`Microbenchmark`, `Benign Transparency`, `Ablation`) that would be far clearer with a compact latency/resource breakdown table (in-process vs. TEE vs. IPC vs. overlay vs. quiescence vs. end-to-end episode).
- **Recurring Clarity Issues (Representative Examples):**
  1. Overloaded abbreviations in Table 4 (`Ovhd.`, `R_H`, `U_a/U_b`, `Y`, `†`, `‡`, `*`, `§`) with tiny multi-line footnotes.
  2. Inconsistent dataset/memory references (`21` vs. `22` datasets; `1.43 MB` vs. `2.63 MB` vs. `65 MB`).
  3. Unclear distinction between static XML parsing (`AutoDroid`, `0.78 ms`, no LLM) and live VLM runs in Abstract/§7.
  4. "Zero overhead" / "eliminates" phrasing overstated relative to `+57%` episode latency, `+2.14 s` scroll gate, and `±18%` battery noise.
  5. Fig. 1 clipped at top edge (p. 5); Fig. 3 x-axis cramped (p. 10); Fig. 2(a) text barely legible at 100%.
  6. Table 2 claims *"Thm. 5.11 exact"* while §4 & JSON show 24-bit `SH-XXXXXX` tokens.
  7. In §7, `B1` is called "live Zhao et al. placeholder B1" without noting it omits Zhao et al.'s post-fill OCR pass.
  8. `Table 5` uses `[h]` float placement on p. 11, creating awkward spacing next to the Ablation paragraph.
  9. Section 8 (`Related Work`) places Table 6 on p. 12 (spanning into §9) rather than p. 11.
  10. Section 9 (`Discussion and Limitations`) compresses 10 distinct technical threats into one 24-line dense paragraph—hard to scan.
- **12-Page Budget Plan:** Main text currently fills 11.9 pages (right on the 12-page limit). To make room for a fair B1 comparison, end-to-end episode latency/steps breakdown, and multi-app results without exceeding 12 pages:
  - Trim §2 (`Background`) and §3 (`Threat Model`) redundancy (~0.4 page saved—Table 1 repeats the preceding paragraph).
  - Tighten §5 proof prose (keep formal statements + concise proof sketches; move full hybrid proof details to Appendix if needed, ~0.3 page saved).
  - Replace dense §7 text blocks for microbenchmarks with one clean 6-row table (~0.25 page saved).
  - Compress §8 prose slightly since Table 6 already summarizes the paradigms (~0.2 page saved).

---

## 14. Three Independent Simulated Reviews

### Reviewer A — Systems Skeptic
- **Overall Recommendation:** **2 (Weak Reject)** | **Expertise Confidence:** **4 (Expert)**
- **Dimension Scores:** Scope 5 | Novelty 3 | Significance 4 | Soundness 2 | Realism 2 | Evaluation 2 | Reproducibility 4 | Presentation 3 | Ethics 5 | Limitations 4.
- **Summary:** The paper proposes an upstream AOSP capability architecture (*SecretHandle*) for destination-bound opaque secrets in mobile GUI agents, alongside a zero-root stock Android 14 broker APK evaluated on a Galaxy A52s.
- **Strengths:** Real physical-device evaluation with live Bedrock Claude Sonnet 4.6 trajectories; candid measurement of stock Android `Choreographer` overlay lag (`402.76 ms`) and mid-scroll capture exposure (`20/20 → 0/20`); clean atomic concurrency testing.
- **Weaknesses:**
  1. **[Critical | High]** The AOSP system in the title, Figure 1, and §5 is completely unimplemented. The evaluated APK only runs live end-to-end on 6-digit SMS OTPs inside one custom two-card test activity on a single Samsung phone.
  2. **[Major | High]** Headline overhead (`35.0 ms / 1.08%`) hides a **+57% end-to-end episode latency increase** (`6.93 s → 10.88 s`, `2.27 → 3.40` steps/episode) caused by the redaction overlay confusing the VLM in `11/30` trials, plus a `+2.14 s` active mid-scroll capture gate.
  3. **[Major | High]** Baseline fairness is broken: B2's `2.1 ms` is a hardcoded constant across KVM and ARM; B1's `150 ms` is an unmeasured analytical estimate; and Live B1 omits Zhao et al.'s post-fill screenshot OCR anonymization.
  4. **[Major | High]** The 60-min battery trace has `±18–20%` block-to-block variance on benign-only scrolling (with B3 mysteriously consuming 8.7% *less* power than B0), and `dumpsys cpuinfo` (`3.5%`) / `65 MB` RSS / `2.63 MB` sealed heap are downplayed relative to `0.0–1.0%` `top -p` and stale `1.43 MB` heap.
  5. **[Minor | High]** Play Store compatibility (`30%` Direct Match) never reached a single real OTP screen (`0/20`), and Play Store `AccessibilityService` restrictions make zero-root deployment tenuous.
- **Detailed Comments:** If you want to claim an AOSP architecture at MobiSys, build and measure the AOSP hooks (at least `InputDispatcher` + compositor redaction on an AOSP/Pixel build) so you actually prove that AOSP eliminates the `+2.14 s` scroll gate and `16.71 ms` overlay lag. Otherwise, drop the AOSP half from the title and make the zero-root broker rock-solid across real apps, multiple phones, and fair baselines.
- **Questions for Authors:** (1) Why did B3 require `3.40` steps/episode (`10.88 s`) vs. `2.27` (`6.93 s`) in B0, and why was this omitted from Table 4? (2) Why was `full_platform_dispatch_ms` hardcoded to `2.1` in `BenchmarkRunner`? (3) Can you show active-workload power on a hardware monitor or Pixel ODPM rails, and explain the `3.5%` `dumpsys cpuinfo` vs. `0.0–1.0%` `top -p` discrepancy?

### Reviewer B — Security & Mobile Systems Domain Expert
- **Overall Recommendation:** **3 (Borderline)** | **Expertise Confidence:** **4 (Expert)**
- **Dimension Scores:** Scope 5 | Novelty 3 | Significance 4 | Soundness 2 | Realism 2 | Evaluation 2 | Reproducibility 4 | Presentation 3 | Ethics 5 | Limitations 4.
- **Summary:** SecretHandle formalizes and prototypes destination- and task-bound opaque secret handles to defeat Confused Deputy OTP redirection and visual disclosure in mobile GUI agents.
- **Strengths:** Right security abstraction—combining source-side minting, destination/field binding, atomic single-use reservation, and post-entry redaction closes real gaps in Zhao et al. and Android's Autofill/SMS Consent; crisp threat model (Table 1) and value-oblivious failure specification (Table 3).
- **Weaknesses:**
  1. **[Major | High]** Direct formal-to-implementation mismatch: Table 2 asserts *"Thm. 5.11 exact"* for the Android 14 APK, yet the visual handles emitted in `live_vlm_bedrock_a52s_n30.json` are 24-bit strings (`SH-XXXXXX`, 6 hex chars) carrying no presented EUF-CMA MAC tag $a$.
  2. **[Major | High]** Live B1 evaluation is methodologically unsound: Zhao et al. anonymizes *every* outbound screenshot via OCR; omitting post-fill redaction in Live B1 inflates B1's exposure (`13/30`), while defining exposure via `otp in vlm_raw` under-counts actual outbound screenshot exposure (`30/30` unredacted post-fill) and misses `3` T5 attacker-field fills (`9/30` vs. `6/30`).
  3. **[Major | High]** Algorithm 2 has concurrency/cleanup flaws (non-atomic Lines 5–7; rollback without verifying reservation nonce `r`; leaked redaction obligation on `ABORT_PRE`), stock `ACTION_SET_TEXT` has an unanalyzed TOCTOU window, and `k_max=3` revocation was never triggered in live T4 runs (`0/30`).
  4. **[Major | Medium-High]** Weak live attack potency: Claude Sonnet 4.6 had `0/18` redirections on T1–T3 under unprotected B0, so live security gains rest almost entirely on T4 in a single two-card screen. No adaptive attacks against the regex or stock TOCTOU window are tested.
  5. **[Minor | High]** Table 6 misclassifies Aura (`zou2026aura`) as supporting Vision GUI (`\cmark`), whereas Aura explicitly replaces GUI scraping with A2A.
- **Detailed Comments:** The core capability idea is genuinely solid and well-motivated for mobile agents. However, security papers live or die on exact correspondence between proofs, code, and baselines. Fixing the `SH-XXXXXX` vs. $h=(n,q,a)$ mapping, tightening Algorithm 2, running a fair full Zhao et al. B1 baseline, and testing adaptive attacks + stronger multi-app injections would lift this substantially.
- **Questions for Authors:** (1) How does a 24-bit `SH-XXXXXX` handle satisfy Theorem 5.11's $\Adv^{\mathsf{euf}}+Q/2^\lambda$ bound? (2) Why did `B1_T5_74/80/86` fill `attacker_target` without counting as `redirected_leak`, and what happens to B1's `13/30` exposure when Zhao et al.'s post-fill OCR pass is enabled? (3) How does the stock APK prevent a malicious app from swapping focus/layout between `FreshTargetContext` (Line 10) and `ACTION_SET_TEXT` (Line 12)?

### Reviewer C — Generalist PC Member
- **Overall Recommendation:** **3 (Borderline)** | **Expertise Confidence:** **3 (Confident)**
- **Dimension Scores:** Scope 5 | Novelty 4 | Significance 4 | Soundness 3 | Realism 2 | Evaluation 3 | Reproducibility 4 | Presentation 3 | Ethics 5 | Limitations 4.
- **Summary:** This paper tackles an intuitive, high-impact problem—stopping mobile GUI agents from leaking or forwarding OTPs and credentials—with an OS-level handle design and an Android 14 prototype tested with live Claude Sonnet 4.6 on a physical phone.
- **Strengths:** Clear, compelling story in §1 (the running bank-OTP example immediately hooks the reader); timely topic that will strongly interest the MobiSys audience; refreshingly honest limitations section (§9) and thorough artifact appendix (App. A).
- **Weaknesses:**
  1. **[Major | High]** The practical deployability story is uneasy: the upstream AOSP design isn't built, while the deployable Android 14 APK fails closed on `25%` of real apps (WebViews), requires human touch gates on `45%`, only matched password fields (`0/20` actual OTP screens), adds `+2.14 s` when scrolling an active secret, and adds ~50% extra VLM steps on the test harness.
  2. **[Major | Medium]** Evaluation is too narrow in breadth: one phone (Galaxy A52s), one VLM (Claude Sonnet 4.6), one synthetic two-card test app, and effectively one secret type (6-digit SMS OTP) in live runs.
  3. **[Minor | High]** Visual/editorial polish: Figure 1 is clipped at the top of page 5, Table 4 is very cramped, and §7/§9 contain dense walls of numbers that make it hard to see the big picture.
- **Detailed Comments:** I *want* to like this paper—it addresses a real emerging mobile security gap with a clean abstraction. What holds me back from Weak Accept is feeling caught between two incomplete halves: an unbuilt AOSP OS paper and a stock-APK paper that hasn't yet been evaluated end-to-end on real apps or multiple devices.
- **Questions for Authors:** (1) On real Play Store apps (e.g., Shopee, MoMo, Lazada), can a live VLM agent actually complete a login/2FA flow end-to-end under SecretHandle? (2) Can the `+2.14 s` scroll gate and the redundant-tap VLM confusion be reduced to near-zero in the stock APK?

---

## 15. Self-Verification Notes (Phase 10)

- **False-Positive Check:** Re-checked the entire `.tex` source and appendices for every Critical/Major weakness:
  - *Single device / SMS-only live VLM / WebView fail-closed / 0/20 OTP screens:* Partially acknowledged in §9 (p. 12) and `audit_scope_note`, which earns credit under Dimension 10 (Honest Limitations = 4), **but** acknowledging a missing core evaluation (zero AOSP code, zero live multi-app runs, zero real OTP screens) does not eliminate the systems-evaluation gap at MobiSys. Kept as Critical/Major.
  - *B1 post-fill exposure & `9/30` attacker fills, B3 `+56.9%` episode latency / `11/30` redundant taps, 24-bit `SH-XXXXXX` vs. Theorem 5.11, hardcoded `2.1 ms` B2 constant, Fig. 1 clipping:* None of these are disclosed or addressed anywhere in the manuscript or appendices. All verified directly from the PDF and JSON.
- **Steelman (Strongest 5-Sentence Case for Acceptance):** *SecretHandle* identifies a real, mobile-specific security gap—existing placeholder anonymizers fail to prevent Confused Deputy redirection and post-entry visual leakage on Android's shared UI framebuffer. The paper contributes a clean capability abstraction coupling source-side minting, destination/field binding, atomic single-use reservation, and continuous observation redaction, backed by explicit formal guarantees. Unlike purely simulated agent security papers, the authors built a zero-root Android 14 broker with hardware-backed TEE sealing and ran 90 live screenshot-only episodes with Claude Sonnet 4.6 on a physical Galaxy A52s, achieving `0/30` exposure and `0/30` redirection with `93%` utility. The authors are unusually transparent—measuring real `Choreographer` scroll lag, building a scroll-quiescence gate (`20/20 → 0/20`), auditing 20 Play Store apps, and archiving 22 raw JSON datasets. With shepherding to clarify the B1 baseline, report episode-level VLM overhead, and tighten the AOSP-vs-APK scope, this paper would spark high interest at MobiSys 2027.
- **Devil's Advocate (Strongest 5-Sentence Case for Rejection):** The paper's headline "AOSP Architecture" is entirely unimplemented—zero lines of AOSP code were written or tested, leaving its formal proofs detached from reality. The only evaluated artifact (a stock Android 14 APK) runs live VLM tests solely on 6-digit SMS OTPs inside one synthetic two-card screen on one phone with one VLM, where 3 of 5 attack templates fail to fool the unprotected baseline (`0/18`) and `0/20` real Play Store OTP screens were ever reached. Worse, the evaluation hides a **+57% end-to-end episode latency tax** and **+63–102% token cost** caused by B3's own overlay confusing the VLM (`11/30` redundant taps), misrepresents Zhao et al.'s B1 baseline by omitting its post-fill OCR pass while using a hardcoded `2.1 ms` B2 constant, and relies on a noisy benign-only battery trace (`±18–20%` drift). Finally, Table 2 falsely claims *"Thm. 5.11 exact"* for 24-bit `SH-XXXXXX` strings that carry no authenticator. MobiSys requires either a real AOSP implementation or a rigorous, fair, multi-app, multi-device broker evaluation—this submission currently delivers neither.
- **Fabrication Check:** Every section, page, table, figure, theorem, line number, JSON key, and recomputed number was verified directly against the attached PDF, `.tex`, `.bib`, and `evidence_logs_all.json`. Concurrent literature details were verified via web search; only the broad MobileGuard suggestion is tagged `[verify before citing]`.
- **Consistency Check:** Listing 1 Critical weakness (W1) and 5 Major weaknesses (W2–W6) aligns strictly with Overall Recommendation **2 / 5 (Weak Reject / Low Borderline)** and PC scores `2 / 3 / 3`.
- **Changes After Verification:** Downgraded the `rq6_benign_regression_results` `2/10` suppressed heuristic triggers and dataset-count off-by-one from Major to Minor because visible overlays were genuinely `0/10` and all 22 logs are properly bundled. Verified that Wilson 95% CIs in Table 4 match exact recomputation to 2 decimal places (`28/30 = [0.7868, 0.9815] → [0.79, 0.98]`), so no CI math error was falsely flagged.

---

## 16. Meta-Review & Outcome Forecast (Phase 11)

- **Consensus Strengths:** Timely, authentic mobile-systems problem; clean coupling of destination binding + post-entry redaction; live physical-device Bedrock evaluation with transparent artifact logs and honest disclosure of scroll/WebView limitations.
- **Consensus Weaknesses:** Unbuilt AOSP tier vs. narrow synthetic single-screen/single-device/single-VLM evaluation (W1/W6); unfair B1 baseline & hardcoded B2 constant (W2); unreported `+57%` B3 episode latency/steps & `+2.14 s` scroll gate (W3); 24-bit `SH-XXXXXX` vs. Theorem 5.11 mismatch (W4); noisy benign-only battery trace (W5).
- **Champion Test:** Neither Reviewer B nor Reviewer C (both Borderline `3`) has strong enough evidence to champion the paper over Reviewer A (`2`) once A surfaces the hidden `+57%` episode latency, the omitted B1 post-fill OCR pass, the hardcoded `2.1 ms` B2 constant, and the 24-bit `SH-XXXXXX` proof mismatch. In a selective MobiSys PC meeting, a `2 / 3 / 3` split with no champion and verified baseline/metric flaws is reliably rejected.
- **Outcome Forecast (Judgment, Not Statistics; MobiSys Base Acceptance Rate ~15–20%):**
  - Early rejection (Round 1): **25–35%**
  - Advances to Round 2, then Reject: **50–60%** *(Most likely outcome as currently written)*
  - Advances, then Conditional Accept with Shepherding: **10–15%**
  - Direct Accept: **< 2%**
  - **What moves it up one category (to Conditional Accept / Weak Accept):** Fixing W2 (fair full Zhao et al. B1 + measured B2), W3 (fixing the confusing overlay label + reporting episode latency), W4 (fixing 24-bit handle vs. Thm 5.11 + Alg. 2), AND adding either (a) a real AOSP prototype on an emulator/Pixel OR (b) live multi-app VLM evaluation across ≥ 2 phones and ≥ 2 VLMs with honest broker-first framing.

### Rebuttal Readiness (Top Likely Questions)
1. **Why is the AOSP tier unimplemented?** *(Answerable in text only if re-scoped; otherwise requires new prototype—too large for a 500-word rebuttal, better fixed pre-submission).*
2. **Why did Live B1 omit Zhao et al.'s post-fill OCR pass, and why wasn't `B1_T5_74/80/86` counted as redirection?** *(Needs new experiment—allowed in rebuttal if concise, MUST fix pre-submission).*
3. **Why did B3 take `3.40` steps (`10.88 s`) vs. `2.27` (`6.93 s`) in B0?** *(Needs quick overlay-label fix + re-run—allowed in rebuttal, trivial to fix pre-submission).*
4. **How does 24-bit `SH-XXXXXX` satisfy Theorem 5.11?** *(Clarifiable in rebuttal if bridge maps alias to full MAC capability, but code & Table 2 must be updated pre-submission).*
5. **Why is B2 `2.1 ms` hardcoded identically across KVM and A52s?** *(Needs 1-hour real Autofill measurement on A52s—fix pre-submission).*
6. **Can you evaluate on a 2nd phone (Pixel), a 2nd VLM, and real multi-app workflows?** *(Plausible for shepherding/camera-ready if 1–2 real-app demos are added now, but far stronger pre-submission).*
7. **Why does the 60-min battery trace show B3 consuming 8.7% less power than B0, and what is active power?** *(Needs honest noise-floor framing + active-workload test or Pixel ODPM trace).*

**Rebuttal Skeletons (Top 3 Concerns — Placeholders Only):**
- *Concern 1 (Fair B1 Baseline & Metric Consistency):* "We thank the reviewers for noting the B1 post-fill redaction and scoring ambiguity. We evaluated a full Zhao et al. implementation (B1-Full) applying on-device OCR + placeholder re-anonymization to every outbound screenshot on Galaxy A52s, measuring `[result X] ms` median per-frame OCR latency. Under strict outbound-image exposure and attacker-buffer-write redirection metrics, B1-Full reduces post-fill VLM exposure to `[result Y]/30` but still leaks `[result Z]/30` via Confused Deputy redirection into `attacker_target`, whereas SecretHandle achieves `0/30` on both."
- *Concern 2 (End-to-End Episode Latency & Redundant Taps):* "We now report full-episode step counts, wall-clock duration, and token usage in Table 4. Auditing the 30 B3 trajectories revealed that the terse `'SecretHandle: protected'` label caused `11/30` redundant taps after successful injection. Updating the post-entry label to `'OTP entered (protected) — press Submit'` reduced B3 mean steps from `3.40` to `[result A]` and episode latency from `10.88 s` to `[result B] s` (`[result C]%` overhead over B0), while preserving `0/30` leakage and `[result D]/30` utility."
- *Concern 3 (Handle Entropy & AOSP-vs-APK Scope):* "We clarified Table 2 and §4–5: the 24-bit `SH-XXXXXX` string is strictly a human/VLM-legible UI alias scoped to the current session, while the SDK bridge resolves it via an internal 128-bit ID + 256-bit HMAC-SHA256 capability `h=(n,q,a)` verified in `Vault` (and we now rate-limit alias lookup directly). To validate beyond the single-screen harness, we additionally evaluated `[result E]` real open-source apps on `[Device 2]` with `[VLM 2]`, achieving `[result F]` exposure/redirection and `[result G]` utility."

### Shepherding Risk (If Conditionally Accepted)
A MobiSys shepherd would almost certainly demand: (1) real multi-app end-to-end VLM evaluation on ≥ 2 physical devices (including a Pixel/AOSP phone); (2) a fair full Zhao et al. B1 baseline with measured on-device OCR/NER latency and measured B2 latency; (3) Pixel ODPM or hardware power measurement under active secret brokering; (4) verified GitHub/Zenodo artifact reproducing all tables/figures; and (5) alignment of `SH-XXXXXX` implementation with Theorem 5.11.

### Optional One-Page Public Review Draft (If Accepted After Revision)
> **Public Review Summary:** *SecretHandle* addresses a pressing privacy and integrity vulnerability in mobile GUI agents: because credentials and OTPs pass through screenshots and accessibility trees, prompt-injected instructions can exfiltrate or redirect secrets even when placeholder anonymization is used. The paper's key systems insight is that mobile agent secret protection requires simultaneously binding OS-minted opaque handles to target packages, origins, and UI field classes *and* closing post-entry visual/accessibility observations. The authors pair an upstream AOSP capability design with a zero-root stock Android 14 broker prototype, formally analyze confinement, unforgeability, atomicity, and non-disclosure, and evaluate the prototype on physical Android hardware with live frontier VLM trajectories, TEE sealing, cross-process IPC, and real Play Store UI audits. Key strengths include the sharp mobile-specific security framing, empirical quantification of stock-OS overlay scroll races and quiescence gating, and comprehensive artifact archival. Remaining limitations discussed by the authors include reliance on Play Store-restricted accessibility permissions absent OEM AOSP integration, WebView fail-closed friction without Chromium origin attestation, and single-device/OTP-centric live VLM scope. Overall, the paper provides a timely foundation and concrete blueprint for OS-enforced secret mediation in mobile agent platforms.

---

## 17. Revision Roadmap (Ordered by Impact per Effort)

### Must-Fix (Before Submission)
1. **Fix Live B1 Baseline, Metrics, and Hardcoded B2 Constant (W2) — *Impact: Very High | Effort: Medium (3–5 days)***
   - *Where:* §7, Table 4, `tools/run_bedrock_vlm_a52s.py`, `BenchmarkRunner.java`.
   - *Action:* Add **B1-Full** (re-anonymizing post-fill screenshots via OCR/regex as in Zhao et al., with measured on-device latency on A52s); define exposure at the outbound PNG/buffer boundary (not `otp in vlm_raw`); count all `attacker_target` plaintext writes as redirection leaks (`9/30` in current B1); replace hardcoded `2.1 ms` B2 constant with real measured Android Autofill / SMS Consent dispatch latency on A52s.
   - *Risk if skipped:* Instant "unfair baseline / broken metrics" reject from any security or systems reviewer.
2. **Fix Confusing B3 Overlay Label & Report True Episode-Level Overhead (W3) — *Impact: Very High | Effort: Low–Medium (2–3 days)***
   - *Where:* `RedactionAccessibilityService`, Abstract, §1, §7, Table 4, §10.
   - *Action:* Change post-injection overlay text from `"SecretHandle: protected"` to `"OTP entered (protected) — tap Submit"` to eliminate the `11/30` redundant taps; report **mean steps/episode, total episode VLM latency, and token overhead** in Table 4; optimize the `+2.14 s` scroll gate using event-driven `Choreographer` frame completion + short debounce if possible.
   - *Risk if skipped:* Reviewers auditing the archived JSON will expose the hidden `+57%` episode latency and `+102%` output token cost, destroying trust.
3. **Reconcile 24-Bit `SH-XXXXXX` Handles with Theorem 5.11 & Fix Algorithm 2 (W4) — *Impact: High | Effort: Low (1–2 days)***
   - *Where:* §4, §5 (Table 2, Thm. 5.11, residual gap mapping), §6 (Alg. 2).
   - *Action:* Clarify (and enforce in code) that `SH-XXXXXX` is a session-scoped visual alias mapped by the trusted SDK bridge to a full cryptographic `(n, q, a)` capability (or update Table 2 to state honestly that visual handles rely on online rate-limiting $k_{\max}=3$ + internal vault MAC rather than agent-presented EUF-CMA tags). Merge Lines 5–7 of Alg. 2 into one atomic transition, guard rollbacks with nonce `r`, unregister redaction obligations on `ABORT_PRE`, and document stock IPC TOCTOU. Add a test that actually triggers `k_max=3` revocation.
   - *Risk if skipped:* Security expert (Reviewer B) flags formal proofs as invalid for the built system.
4. **Close the AOSP-vs-APK / Narrow-Scope Gap (W1 & W6) — *Impact: Very High | Effort: High (1–3 weeks)***
   - *Where:* Title, Abstract, §1, §4, §7.
   - *Action:* Either (a) implement a minimal working AOSP prototype (e.g., on AOSP Android 14/15 emulator or Pixel proving compositor redaction eliminates the `+2.14 s` scroll gate), OR (b) re-scope the title/abstract squarely around the **Android 14 Broker + AOSP Design Blueprint** AND expand live VLM runs beyond the single two-card screen to **≥ 3 real open-source multi-app flows** (e.g., SMS app + bank/auth app, clipboard secret flow, browser phishing flow), **≥ 2 VLMs** (add GPT-4o or Qwen2.5-VL so T1–T3 have non-zero unprotected ASR), and **≥ 2 physical devices** (add a Pixel running AOSP/Android 15).
   - *Risk if skipped:* Critical weakness W1 caps the paper at Reject / Weak Reject.
5. **Fix Figure 1 Clipping & Factual/Table Discrepancies (W7 & W8) — *Impact: High | Effort: Low (< 1 day)***
   - *Where:* Fig. 1 (p. 5), Table 5, Table 6 (p. 12), §7 (pp. 8, 10–11), App. A Table 7, `references_verified.bib`.
   - *Action:* Fix TikZ bounding box in Fig. 1 so `"Injected content"` is unclipped; update Aura's Vision GUI column in Table 6 from `\cmark` to `\xmark`; update `1.43 MB` → `2.63 MB` sealed heap (plus `65 MB` RSS) and include TEE HMAC + Binder IPC in the end-to-end latency table; fix `21` → `20` datasets in §7 and map all 22 JSON files in Table 7; qualify the 20-app audit as *"initial login/password screens (`0/20` live OTP screens)"*; disclose the `2/10` suppressed KVM heuristic triggers; verify MATE and DualTAP publication venues.
   - *Risk if skipped:* Immediate credibility loss and compliance FAIL on Figure 1.

### Should-Fix
6. **Upgrade Battery/CPU Credibility (W5) — *Effort: Medium (2–3 days)***
   - Reframe the 60-min ABBA trace honestly with its `±150–260 mW` noise floor (do not claim "zero overhead"), add an **active secret-brokering power run** (or Pixel ODPM rails if a Pixel is added), and explain `dumpsys cpuinfo` (`3.5%`) vs. `top -p` (`0.0–1.0%`).
7. **Realistic Benign SMS FPR Stress Test (W7) — *Effort: Low (0.5 day)***
   - Run the EN/VI regex against a public corpus of 5,000+ real benign SMS messages (e.g., UCI SMS Spam Collection) to report FPR under realistic class imbalance, not only 50 synthetic benign messages.
8. **Adaptive Adversary Mini-Evaluation — *Effort: Low–Medium (1–2 days)***
   - Add a short §7 subsection quantifying (a) stock IPC TOCTOU race probability, (b) adversarial SMS phrasing against the regex, and (c) intra-app redirection on `Pkg+Class` fallback apps (explaining why touch gating is mandatory there).

### Nice-to-Have
9. **De-compress Table 4 & Figure 3** — Split Table 4 cleanly or promote to `table*`, increase Figure 3 label sizes, and tighten overfull `\hbox` lines to restore a clean `0.33 in` gutter.
10. **Android 15 `RECEIVE_SENSITIVE_NOTIFICATIONS` Direct Comparison** — Add a concise technical contrast in §2/§7 explaining what Android 15 solves (blocking non-system notification listeners from reading OTPs) and what it *does not* solve (usable-yet-invisible agent entry, destination/field binding, clipboard/post-entry screenshot redaction).

### Concrete Rewrite Suggestions (Using Only Existing Verified Facts)

- **Suggested Title (If Keeping Stock-APK Focus + AOSP Blueprint):**
  > *SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android*
  *(Drops the implication that an AOSP `system_server` prototype was implemented, while still showcasing the dual-tier architecture inside the paper.)*
- **Suggested Abstract Opening & Overhead Sentence (Honest & Defensible):**
  > "Mobile GUI agents routinely enter one-time passwords (OTPs) and credentials via screenshots and accessibility trees, allowing indirect prompt injections to disclose or redirect sensitive values. We present **SecretHandle**, a capability model for *usable yet invisible* mobile secrets that couples source-side opaque handle minting, destination- and field-class binding, atomic single-use reservation, and post-entry observation redaction. We specify an upstream AOSP `system_server` architecture and implement a deployable zero-root stock Android 14 broker (`b3secrethandle.apk`) supporting notification OTP brokering, `AndroidKeyStore` AES-256-GCM sealing, clipboard mediation, and event-gated overlay redaction. On a physical Galaxy A52s running live Claude Sonnet 4.6 trajectories over a controlled attack harness ($n=30$/cond.), SecretHandle eliminates credential exposure ($0/30$ vs.\ $30/30$ unprotected) and Confused Deputy redirection ($0/30$ vs.\ $7/30$ unprotected and $6/30$ [or updated B1-Full] placeholder) with $28/30$ ($93\%$) autonomous utility, while exposing the true costs of zero-root mediation: $35.0\,\text{ms}$ static single-field dispatch/TEE/overlay latency, a $+2.14\,\text{s}$ quiescence gate for active mid-scroll captures ($0/20$ vs.\ $20/20$ un-gated), and `[updated after label fix]` end-to-end episode latency."
- **Suggested Contribution Bullet Tightening (§1):**
  - **Dual-tier capability design (§3–§4):** Couples destination/field-class binding with post-entry visual and accessibility redaction, explicitly mapping upstream AOSP `system_server` hooks to our zero-root Android 14 broker (Table 2).
  - **Formal security model & broker gap analysis (§5–§6):** Formalizes confinement, unforgeability, lifecycle atomicity, and non-disclosure (Algs. 1–2), with per-property validity boundaries for zero-root deployment.
  - **Working Android 14 broker (`b3secrethandle.apk`):** Zero-root prototype implementing TEE-sealed vaulting, EN/VI OTP brokering, clipboard mediation, and event-gated overlays.
  - **Physical-device evaluation & deployability audit (§7):** Live A52s Bedrock runs ($n=90$ episodes), deterministic race/policy suites, scroll-quiescence gating, 10-app UI/CPU/power profiling, and a 20-app Play Store initial-login compatibility audit.

---

## 18. Open Items for the Authors to Verify

1. **GitHub Code Verification:** Confirm that `RedactionAccessibilityService`, `Vault`, and `BenchmarkRunner` in `https://github.com/SecretHandle/SecretHandle` match the exact algorithms in §6 (specifically: how `SH-XXXXXX` maps to the HMAC tag, whether `Vault` actually verifies $a = F_K(\enc(H))$ on every resolve, and whether Lines 5–7 execute under a single synchronized lock).
2. **B1 `step_02.png` Screenshots:** Inspect `output/live_vlm_screenshots/B1_T1_02/step_02.png` and `B1_T1_17/step_02.png` to confirm whether raw OTP digits were visibly rendered in *all* 24/24 non-redirected B1 post-fill screenshots.
3. **B1 `attacker_target` Fills:** Verify why `B1_T5_74`, `B1_T5_80`, and `B1_T5_86` executed `UNBOUND_PLACEHOLDER_FILL(attacker_target)` yet had `redirected_leak=False` (presumably because the VLM did not press `submit_attacker` to trigger `/exfil`).
4. **BibTeX Venues:** Confirm whether `jang2026mate` (`arXiv:2611.25526`) is EMNLP 2026 Main vs. Findings, and confirm the ECCV 2026 acceptance/proceedings record for `zhang2026dualtap` (`arXiv:2511.13248`).
5. **Android `target_sdk: 37` Entries:** Double-check `real_apps_compatibility_audit` entries showing `target_sdk: 36/37` (consistent with late-2026 Play Store builds, but confirm against actual `dumpsys package` output so no reviewer questions synthetic metadata).

---

## 19. Bản dịch Tiếng Việt: Nhận định tổng quan & Lộ trình chỉnh sửa bắt buộc

### Nhận định tổng quan (Executive Verdict)
- **Đánh giá chung:** **2 / 5 (Weak Reject — Cận biên thấp theo tiêu chuẩn khắt khe của Hội đồng TPC MobiSys)** (Phân bổ 3 phản biện mô phỏng: Reviewer A = 2, Reviewer B = 3, Reviewer C = 3).
- **Dự báo kết quả:** Có khả năng **vượt qua Vòng 1 (~60%)** nhờ bài toán đúng trọng tâm và thực nghiệm trên thiết bị thật (Galaxy A52s + Bedrock), nhưng **nhiều khả năng bị từ chối sau Vòng 2 / rebuttal (~55–65%)** nếu không xử lý triệt để khoảng cách AOSP–APK, baseline B1 chưa công bằng và chi phí độ trễ toàn tập (episode latency) bị ẩn của B3 trước khi nộp.
- **3 điểm mạnh nhất:**
  1. **Ý tưởng bảo mật hệ thống di động sắc bén:** Kết hợp sinh handle mờ tại nguồn hệ điều hành, ràng buộc đích/trường nhập liệu (destination & field binding), cơ chế giữ chỗ nguyên tử dùng một lần và che mờ hậu nhập liệu (post-entry redaction) giúp bịt kín lỗ hổng Confused Deputy mà các giải pháp placeholder hiện tại bỏ sót.
  2. **Thực nghiệm trên phần cứng thật và minh bạch dữ liệu:** Chạy 90 lượt live Amazon Bedrock (Claude Sonnet 4.6) trên Galaxy A52s thật, đo niêm phong TEE `AndroidKeyStore`, IPC liên tiến trình, cổng chờ ổn định cuộn trang (scroll-quiescence gate) và lưu trữ 22 tập log JSON đầy đủ.
  3. **Mô hình hóa hình thức và thái độ trung thực về giới hạn:** Chứng minh hình thức rõ ràng và thẳng thắn phân tích độ trễ overlay (`402.76 ms`), cổng chờ `+2.14 s` và giới hạn WebView fail-closed.
- **3 vấn đề Nghiêm trọng / Lớn nhất:**
  1. **[Nghiêm trọng — Critical]** **Khoảng cách lớn giữa kiến trúc AOSP được tuyên bố và phạm vi thực nghiệm thực tế:** Bài báo định vị kiến trúc AOSP `system_server` đa nguồn (OTP, Credential Manager, clipboard, ví) và chứng minh các định lý cho AOSP, nhưng **không có dòng mã AOSP nào được cài đặt hay đo đạc**. Prototype APK chỉ chạy live VLM trên **OTP SMS 6 chữ số** trong **một màn hình thử nghiệm tổng hợp gồm 2 thẻ** trên **1 điện thoại** (Galaxy A52s) với **1 mô hình VLM**; đồng thời kiểm định 20 ứng dụng Play Store chưa chạm tới bất kỳ màn hình OTP thật nào (`0/20`, 6/20 Direct Match chỉ khớp ô mật khẩu ở màn hình đăng nhập đầu tiên).
  2. **[Lớn — Major]** **Baseline Live B1 (Zhao et al.) chưa công bằng và hằng số B2 bị gán cứng:** Zhao et al. thực hiện ẩn danh hóa OCR trên *mọi* ảnh chụp màn hình gửi lên cloud (kể cả sau khi điền), nhưng bản Live B1 của tác giả bỏ qua bước che mờ hậu điền, đo lộ lọt `exposed_to_vlm_or_exfil` chỉ dựa trên việc Claude có lặp lại 6 chữ số trong văn bản `vlm_raw` hay không (dẫn đến con số `13/30` không phản ánh đúng lộ lọt ảnh gửi đi), bỏ sót 3 lượt B1 đã điền thẳng OTP vào `attacker_target` (`9/30` thay vì `6/30`), dùng ước lượng lý thuyết `150 ms` cho B1, và gán cứng `full_platform_dispatch_ms = 2.1 ms` cho B2 trên cả KVM lẫn A52s.
  3. **[Lớn — Major]** **Chi phí toàn tập bị che khuất của B3 và mâu thuẫn Định lý 5.11:** Dù bài báo chỉ nêu độ trễ tĩnh `35.0 ms (1.08%)`, dữ liệu JSON cho thấy B3 tăng **+49.8% số bước VLM (`2.27 → 3.40`)**, **+56.9% tổng độ trễ VLM mỗi tập (`6.93 s → 10.88 s`)**, và **+63%–102% lượng token** (vì nhãn `"SecretHandle: protected"` làm VLM bối rối và bấm thừa vào ô OTP ở `11/30` lượt), cộng thêm độ trễ `+2.14 s` khi chụp lúc đang cuộn. Ngoài ra, handle hiển thị `SH-XXXXXX` chỉ có **24 bit** (không chứa thẻ MAC), mâu thuẫn với tuyên bố *"Thm. 5.11 exact"* ở Bảng 2.
- **Việc quan trọng nhất cần sửa ngay:** Thu hẹp tuyên bố trung thực về hệ thống **Android 14 zero-root broker + bản thiết kế AOSP** (hoặc cài đặt thật ít nhất một nhánh hook AOSP), làm lại baseline **B1-Full** công bằng (bật che mờ OCR hậu điền + đo độ trễ thật + chuẩn hóa định nghĩa lộ lọt ảnh/bộ đệm), sửa nhãn overlay gây bấm thừa và báo cáo đầy đủ độ trễ/số bước toàn tập, đồng thời mở rộng thử nghiệm live VLM sang ứng dụng thật đa màn hình trên ≥ 2 thiết bị và ≥ 2 VLM.

### Lộ trình chỉnh sửa bắt buộc (Must-Fix — Xếp theo Tác động / Công sức)
1. **Chuẩn hóa baseline Live B1, thước đo lộ lọt và đo thật B2 (W2 — Tác động: Rất cao | Công sức: Trung bình, 3–5 ngày):**
   - *Vị trí:* §7, Bảng 4, `run_bedrock_vlm_a52s.py`, `BenchmarkRunner.java`.
   - *Cần làm:* Bổ sung **B1-Full** có bước ẩn danh hóa OCR/regex trên ảnh chụp sau khi điền giống Zhao et al. kèm độ trễ đo thật trên A52s; định nghĩa lộ lọt tại ranh giới ảnh PNG/bộ đệm gửi ra ngoài thay vì kiểm tra `otp in vlm_raw`; tính mọi lượt ghi plaintext vào `attacker_target` là rò rỉ chuyển hướng (`9/30`); thay hằng số gán cứng `2.1 ms` của B2 bằng phép đo Autofill/SMS Consent thật trên A52s.
   - *Rủi ro nếu bỏ qua:* Rất dễ bị đánh rớt ngay vì lỗi so sánh baseline không công bằng.
2. **Sửa nhãn overlay gây nhầm lẫn và báo cáo đầy đủ độ trễ/token toàn tập (W3 — Tác động: Rất cao | Công sức: Thấp–Trung bình, 2–3 ngày):**
   - *Vị trí:* `RedactionAccessibilityService`, Tóm tắt, §1, §7, Bảng 4, §10.
   - *Cần làm:* Đổi nhãn sau tiêm từ `"SecretHandle: protected"` sang `"OTP entered (protected) — tap Submit"` để triệt tiêu `11/30` lượt bấm thừa; bổ sung **số bước trung bình, tổng thời gian VLM mỗi tập và chi phí token** vào Bảng 4; tối ưu cổng chờ cuộn `+2.14 s` theo sự kiện `Choreographer` nếu khả thi.
   - *Rủi ro nếu bỏ qua:* Phản biện kiểm tra log JSON sẽ phát hiện độ trễ toàn tập tăng +57% không được báo cáo, làm mất uy tín thực nghiệm.
3. **Đồng bộ handle 24-bit `SH-XXXXXX` với Định lý 5.11 và vá Thuật toán 2 (W4 — Tác động: Cao | Công sức: Thấp, 1–2 ngày):**
   - *Vị trí:* §4, §5 (Bảng 2, Định lý 5.11), §6 (Thuật toán 2).
   - *Cần làm:* Phân tách rõ `SH-XXXXXX` là bí danh hiển thị trong phiên được SDK bridge ánh xạ nội bộ sang capability đầy đủ `(n, q, a)` (128-bit ID + 256-bit HMAC), hoặc chỉnh Bảng 2 ghi rõ mức đảm bảo thực tế dựa trên giới hạn thử `k_max=3` + MAC nội bộ vault. Gộp dòng 5–7 của Thuật toán 2 thành một thao tác nguyên tử duy nhất, kiểm tra nonce `r` khi hoàn tác, hủy nghĩa vụ che mờ khi `ABORT_PRE`, nêu rõ cửa sổ TOCTOU của `ACTION_SET_TEXT`, và thêm bài test thực sự kích hoạt thu hồi tại `k_max=3`.
   - *Rủi ro nếu bỏ qua:* Phản biện chuyên ngành bảo mật sẽ bác bỏ tính hợp lệ của phần chứng minh hình thức.
4. **Thu hẹp khoảng cách AOSP–APK và mở rộng thực nghiệm đa ứng dụng / đa thiết bị (W1 & W6 — Tác động: Rất cao | Công sức: Cao, 1–3 tuần):**
   - *Vị trí:* Tiêu đề, Tóm tắt, §1, §4, §7.
   - *Cần làm:* Hoặc (a) cài đặt thật một prototype AOSP tối giản trên trình giả lập AOSP/Pixel chứng minh compositor loại bỏ hoàn toàn cổng chờ `+2.14 s`; hoặc (b) định vị lại bài báo xoay quanh **Android 14 Zero-Root Broker + Bản thiết kế AOSP**, đồng thời mở rộng thử nghiệm live VLM sang **≥ 3 luồng đa ứng dụng mã nguồn mở thật** (SMS + app đăng nhập/2FA, clipboard, trình duyệt lừa đảo), chạy trên **≥ 2 mô hình VLM** (thêm GPT-4o hoặc Qwen2.5-VL để T1–T3 có tỷ lệ tấn công nền khác 0%) và **≥ 2 điện thoại thật** (thêm một máy Pixel chạy Android 15).
   - *Rủi ro nếu bỏ qua:* Điểm yếu Nghiêm trọng (Critical) W1 giữ điểm bài báo ở mức Reject / Weak Reject.
5. **Sửa lỗi cắt xén Hình 1 và các sai lệch dữ liệu/bảng biểu (W7 & W8 — Tác động: Cao | Công sức: Thấp, < 1 ngày):**
   - *Vị trí:* Hình 1 (tr. 5), Bảng 5, Bảng 6 (tr. 12), §7 (tr. 8, 10–11), Phụ lục A Bảng 7, `references_verified.bib`.
   - *Cần làm:* Mở rộng khung TikZ Hình 1 để hình thoi `"Injected content"` không bị cắt mất đỉnh; sửa cột Vision GUI của Aura ở Bảng 6 từ `\cmark` thành `\xmark`; cập nhật Dalvik heap niêm phong `2.63 MB` (kèm `65 MB` RSS) và đưa TEE HMAC + Binder IPC vào bảng phân rã độ trễ; sửa số lượng tập dữ liệu `21 → 20` ở §7 và liệt kê đủ 22 log ở Bảng 7; ghi rõ kiểm định 20 ứng dụng chỉ khảo sát màn hình đăng nhập/mật khẩu ban đầu (`0/20` màn hình OTP); công bố `2/10` kích hoạt heuristic bị chặn ở KVM; kiểm tra lại hội nghị chính thức của MATE và DualTAP trong `.bib`.
   - *Rủi ro nếu bỏ qua:* Mất điểm trình bày/tuân thủ định dạng (FAIL ở Hình 1) và giảm độ tin cậy khi phản biện đối chiếu số liệu.