# ACM MobiSys 2027 Pre-Submission Review: SecretHandle

## 1. Header & Review Metadata

- **Paper Title:** _SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android_ (author context lists subtitle _AOSP Architecture and Android 14 Broker_; manuscript PDF title omits the subtitle)
- **Mode:** A (Full pre-submission review)
- **Track:** Regular full paper
- **Review Stance:** Harsh / strict TPC standard
- **Primary Topic Areas:** Security and privacy; ML/AI for mobile devices; New software systems for mobile computing
- **Assumptions Made (proceeding directly per author instruction):**
  - Regular full paper targeting the 12-page main-content limit (single-blind).
  - No prior workshop publication, no arXiv/tech report, no prior rejection elsewhere, no human-subjects data (synthetic canaries and public corpora/static UI dumps only).
  - LLM tools used solely for language editing/proofreading (disclosed in §9).
- **Review Limitations:**
  - **Code execution / repository access:** I could not access `https://github.com/SecretHandle/SecretHandle` or compile/run `b3secrethandle.apk`, `BenchmarkRunner`, or the Python model; code-level claims are verified only via `manuscript_full_source.tex`, `SecretHandle_MobiSys2027.pdf`, and `evidence_logs_all.json`.
  - **Visual rendering of figures/tables:** PDF layout, page dimensions, embedded fonts, line counts, character font sizes, and hidden/white text were **measured programmatically** via `pdfinfo`, `pdffonts`, `pypdf`, and `pdfminer`. However, I inspected rendered figures/tables via extracted PDF images/text rather than interactive 100%-zoom Adobe Acrobat inspection; in particular, vector-drawn TikZ checkmarks (`\cmark`) in Table 6 and fine pixel details in Figure 2 screenshots should be visually verified by the authors in Acrobat and grayscale print.
  - **Partial log truncation in prompt vs. full Python inspection:** All 23 top-level datasets in `evidence_logs_all.json` (including all 90 Bedrock episodes, 20 scroll-gate trials, 60-minute ABBA battery blocks, 5,574 UCI SMS stats, and 20 real-app UI audits) were programmatically audited directly from the attached JSON file.

---

## 2. Executive Verdict

- **Overall Recommendation:** **2 — Weak Reject** (Harsh TPC standard; Borderline-Reject under a balanced PC)
- **Outcome Forecast:** Most likely **Advances to Round 2, then Reject (40–50%)**; **Early Rejection (30–40%)**; **Conditional Accept w/ Shepherding (12–20%)**; **Direct Accept (<5%)**.
- **Top 3 Strengths:**
  1. Timely, genuinely mobile-systems security problem (coupling source-side capability minting, UI destination binding, and post-entry observation redaction to stop Confused Deputy OTP exfiltration).
  2. Working zero-root Android 14 broker (`b3secrethandle.apk`) evaluated on physical hardware (Galaxy A52s) with hardware-backed `AndroidKeyStore` TEE sealing, live Bedrock VLM runs (90 episodes), real cross-process Accessibility IPC, and 10-app `gfxinfo` measurements.
  3. Unusual empirical candor: openly reports `20/20` un-gated scroll leaks, `+2.14 s` quiescence stall, `+56.9%` episode VLM latency increase, `±260 mW` battery noise floor, and `30%` Direct Match across 20 initial login screens.
- **Top 3 Critical/Major Problems:**
  1. **[Critical]** End-to-end VLM evaluation is confined to **one synthetic two-card test app**, **one phone**, **one VLM**, and **one secret type (SMS OTP)**, with **0/20 real Play Store OTP screens** ever reached or executed.
  2. **[Critical]** Baseline **B1 (Zhao et al.) is unfairly crippled** by omitting its core per-frame OCR visual anonymizer—causing 30/30 raw OTP screenshots to be sent to Bedrock while reporting `13/30` VLM-echo-only exposure—and B0 vs. B1 attacker-buffer writes (`9/30` vs. `9/30`) are reported asymmetrically.
  3. **[Major]** Large **chasm between the unimplemented AOSP `system_server` blueprint** (abstract, Fig. 1, Theorems 5.9–5.15, Algs. 1–2) and the **evaluated stock Android 14 APK** (regex, `ACTION_SET_TEXT` TOCTOU, 24-bit alias instead of MAC capability, `+2.14 s` scroll stall, `+56.9%` episode time), compounded by untriggered `k_max=3` revocation in live T4 runs and missing concurrent 2026 work (`PrivacyGuard`, `OS-Sentinel`).
- **Single Most Important Thing to Fix:** Replace the synthetic-only + crippled-B1 evaluation with (a) real multi-app OTP/login end-to-end evaluation (at least 5–8 real open-source/sandboxed apps + a second phone/VLM) and (b) a fair full-frame-redacting Zhao et al. B1 baseline (plus symmetric B0/B1 metrics and re-running B3 with the fixed overlay label), while reframing the paper around what is _actually built_ (or implementing the core AOSP hook on an AOSP Pixel/AVD build).

---

## 3. Compliance and Format Checklist

| Item                                 | CFP Requirement                                                                     | Measured / Observed Value                                                                                                                                                                                                                                                                           |  Status  | Method                        | Evidence                                          |
| :----------------------------------- | :---------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------: | :---------------------------- | :------------------------------------------------ |
| File format & PDF version            | PDF only, Adobe Acrobat compatible                                                  | PDF 1.7, unencrypted, 345,948 B, XeTeX + `acmart` v2.20                                                                                                                                                                                                                                             |  **OK**  | Measured (`pdfinfo`)          | Full PDF                                          |
| Paper size                           | US Letter (8.5 × 11 in = 612 × 792 pt)                                              | 612.00 × 792.00 pt on all 17 pages                                                                                                                                                                                                                                                                  |  **OK**  | Measured (`pdfinfo`, `pypdf`) | Pages 1–17                                        |
| Embedded fonts                       | All fonts embedded                                                                  | 10/10 fonts `emb=yes, sub=yes, uni=yes` (Libertine/Biolinum/Inconsolata/Math)                                                                                                                                                                                                                       |  **OK**  | Measured (`pdffonts`)         | Full PDF                                          |
| Page numbers visible                 | Numbered pages required                                                             | Centered page numbers `1`–`17` at `top=709.3 pt` (`printfolios=true`)                                                                                                                                                                                                                               |  **OK**  | Measured (`pdfminer`)         | Pages 1–17                                        |
| Main content length                  | ≤ 12 pages incl. figures & tables; refs/appendix unlimited                          | Main text + Acknowledgments end on **Page 12 right column at `bot=684.8 pt`** (~96% of p.12); References p.13–15; Appendices A–C p.15–17                                                                                                                                                            |  **OK**  | Measured (`pdfminer`)         | Page 12, p.13                                     |
| Essential content hiding in appendix | Reviewers not obliged to read appendix                                              | Main paper is mostly self-contained, but **Table 8 (exact attack prompts)** and **Table 9 (20-app breakdown)** live only in Appendices B–C; summary exists in §7 & Table 5                                                                                                                          | **WARN** | Estimated (reading)           | §7 p.10–11, App. B–C p.15–17                      |
| Body font size                       | ≥ 10 pt (`\documentclass[sigconf,10pt]{acmart}`)                                    | Body text is `9.96 pt` (`10pt` TeX `LinLibertineO`, 40,036 chars pp.1–12); stock `\documentclass[sigconf,10pt]{acmart}`                                                                                                                                                                             |  **OK**  | Measured (`pdfminer`, `.tex`) | Pages 1–12, `.tex` L5                             |
| Columns, dimensions & gutter         | Double-column, ~9.25 × 3.33 in, ~0.33 in gutter                                     | Col widths `3.36–3.38 in`, height `8.61 in` (excl. header/footer), gutter `0.29–0.31 in` (stock `acmart` `sigconf` + slight table/punctuation overhang on p.9 `0.285 in`)                                                                                                                           |  **OK**  | Measured (`pdfminer`)         | Pages 1–12                                        |
| Lines per column                     | ≤ 55 lines of text per column                                                       | Max **51 lines/col** across pp.1–12 (P4 right, P9 right); Refs p.13–14 have 61–62 lines (standard `acmart` 8pt bib)                                                                                                                                                                                 |  **OK**  | Measured (`pdfminer`)         | Pages 1–12                                        |
| Template-tampering screen            | No margin/spacing/body squeezing                                                    | Zero negative `\vspace`, zero `\baselinestretch`/`\linespread` overrides, zero `\tiny`. However, Tables 2, 4, 6, 7, 9 use `\scriptsize` with tight `\tabcolsep` (`0.9pt` in Table 4, `1.8pt` in Table 2) and `\arraystretch` `0.95–0.96`                                                            | **WARN** | Measured (`.tex`, `pdfminer`) | Tables 2, 4, 6, 8, 9                              |
| Legibility & grayscale               | Readable at 100%, grayscale-safe                                                    | Fig. 1 & Fig. 3 use pattern/dash encodings alongside color (good). **Warning:** Table 4 (`0.9pt` colsep, `\scriptsize` + 6 footnote symbols) and Table 2 (`1.8pt` colsep) are cramped; Fig. 3 axis labels extracted tiny glyph fragments (`2.08–4.85 pt` on p.10) — verify at 100% zoom in Acrobat! | **WARN** | Measured + Estimated          | Fig. 1 p.5, Fig. 2 p.9, Fig. 3 p.10, Tables 2 & 4 |
| Front matter & single-blind          | Title, real author names, affiliations, contacts, CCS, keywords, ≥100-word abstract | All 6 authors with emails & affiliations included; abstract ~147 words; CCS + keywords present; title differs slightly from author-context subtitle                                                                                                                                                 |  **OK**  | Measured (`.tex`, PDF)        | Page 1                                            |
| LLM disclosure & hidden-text screen  | Disclose LLM-generated text; zero hidden/prompt-injection text                      | Proofreading-only disclosure in §9 p.12; **0 white text spans**; `<5 pt` text is only math subscripts (`k_max`, `E_pre`) and Fig. 3 pgfplots fragments; no reviewer-targeted prompt injection found                                                                                                 |  **OK**  | Measured (`pdfminer`)         | §9 p.12, full PDF                                 |
| Ethics / IRB statement               | Required if human subjects or non-public human data                                 | §9 p.12 & App. A p.15 state synthetic canaries and static UI dumps without storing user text; no human subjects                                                                                                                                                                                     |  **OK**  | Estimated (reading)           | §9 p.12, App. A p.15                              |
| Scope fit                            | Genuine mobile/wireless systems contribution                                        | Strong fit: Android OS security, Accessibility/InputDispatcher/Keystore architecture, on-device GUI agent mediation                                                                                                                                                                                 |  **OK**  | Estimated (reading)           | §1–§7                                             |

**Compliance Fixes:**

1. Verify `SecretHandle_MobiSys2027.pdf` visually at 100% zoom in Adobe Acrobat—specifically **Table 4** (`\tabcolsep=0.9pt`), **Table 2** (`\tabcolsep=1.8pt`), **Table 6** (TikZ `\cmark` rendering), and **Figure 3** axis/tick labels (`p95 (ms)` and bar labels). Widen Table 4 to two columns (`table*`) if needed to eliminate `\tabcolsep=0.9pt` cramping.
2. Harmonize the manuscript title with the registered title (deciding whether to keep or drop the subtitle _"AOSP Architecture and Android 14 Broker"_).
3. Verify the final PDF on the HotCRP submission portal as required by the CFP (automated AI checks do not replace HotCRP's format checker).

---

## 4. First-Round Survivability Assessment

**Assessment: Borderline / Risky (roughly 60–70% chance of advancing to Round 2, 30–40% risk of early rejection).**

- **Why it could survive Round 1:** Pages 1–2 are crisp and well-motivated. The running example (bank OTP forwarded via injected SMS/notification text), the "Why mobile" paragraph, the 4-point gap analysis of existing defenses (including Android 15 `RECEIVE_SENSITIVE_NOTIFICATIONS`), and the candid dual-tier scoping immediately signal a real mobile-systems security paper rather than a thin LLM prompting paper. A first-round reader sees physical Galaxy A52s hardware, live Bedrock Sonnet 4.6 runs, `AndroidKeyStore` TEE sealing, and `0/30` leaks.
- **Why it risks Early Rejection:** Even on Pages 1–2, three red flags jump out to a sharp first-round MobiSys reviewer:
  1. The abstract itself admits the live VLM runs are on a _"controlled SMS-OTP attack harness"_, only _"30% Direct Match"_ across _"initial login/password screens"_ (not even OTP screens!), `+2.14 s` mid-scroll stall, and `+56.9%` archived episode VLM time (`6.93 → 10.88 s`).
  2. The title and Section 1 promise an _"upstream AOSP system_server blueprint"_ alongside a _"zero-root stock Android 14 broker APK"_, which immediately triggers the classic systems skepticism: _"Is the real OS architecture unbuilt vaporware while the APK is an Accessibility overlay with 2-second scroll lag?"_
  3. The abstract's B1 numbers (`13/30 echoed / 9/30 attacker-buffer`) look oddly defined and immediately prompt suspicion about whether B1 (Zhao et al.) was fairly implemented.

---

## 5. Summary and Claim-Evidence Table

### Neutral Summary

Mobile GUI agents observe screenshots and accessibility trees and inject UI input, exposing sensitive credentials such as SMS OTPs to indirect prompt injection and Confused Deputy redirection. This paper proposes **SecretHandle**, a capability-based architecture that mints unforgeable, destination- and task-bound opaque handles at secret sources and resolves them atomically into validated UI targets while redacting post-entry observations. The manuscript pairs an unimplemented upstream AOSP `system_server` blueprint (with formal non-disclosure, destination-confinement, unforgeability, and race-safety theorems in §5–§6) with an implemented zero-root Android 14 broker APK (`b3secrethandle.apk`) using notification regex extraction, `AndroidKeyStore` AES-256-GCM sealing, Accessibility IPC injection, and overlay redaction. On a physical Samsung Galaxy A52s (API 34), the prototype is evaluated across 90 live Amazon Bedrock Claude Sonnet 4.6 episodes (`n=30/cond.` across B0, pre-fill B1, and B3) on a synthetic two-card SMS-OTP harness, static AutoDroid XML parsing, deterministic `BenchmarkRunner` microbenchmarks, a 20-trial scroll-capture gate, a 5,574-message UCI SMS false-positive check, 10-app `gfxinfo`/CPU/battery traces, and static UI audits of 20 Play Store login screens. SecretHandle achieves `0/30` exposure and `0/30` redirection with `28/30` (93%) autonomous utility on the controlled harness, `50/50` single-use race immunity, and `0.0–1.0%` benign scrolling CPU, while incurring `35.0 ms` static resolution latency, `+2.14 s` active scroll-quiescence wait, and `+56.9%` archived VLM episode time due to overlay-tap confusion.

### Claim-Evidence Table

| Claim (Abstract / Intro / §4–§7)                                                                                                                        | Location                  | Evidence Provided                                                               |               Strength               | Gap / Issue                                                                                                                                                                                                             |
| :------------------------------------------------------------------------------------------------------------------------------------------------------ | :------------------------ | :------------------------------------------------------------------------------ | :----------------------------------: | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Dual-tier AOSP `system_server` architecture + formal proofs (Theorems 5.9–5.15)                                                                         | Abs, §1, §4, Fig. 1, §5–6 | Prose blueprint, formal proofs, offline Python model (results not in main text) |               **Weak**               | Zero AOSP implementation; broker APK violates/weakens Ass. 5.4, 5.6, 5.7 and omits `(n,q,a)` MAC capability at agent interface (uses 24-bit alias)                                                                      |
| Eliminates exposure (`0/30`) & redirection (`0/30`) vs. B0 (`30/30`, `7/30`) and B1 (`13/30` echoed, `9/30` attacker-buffer) with `28/30` (93%) utility | Abs, §1, §7, Table 4, §10 | `live_vlm_bedrock_a52s_n30.json` (physical A52s, Claude Sonnet 4.6)             |             **Partial**              | Single synthetic two-card app, 1 VLM, 1 phone; B1 omits Zhao et al.'s post-fill OCR (raw OTP leaked on screen in 30/30, not 13/30); B0 also had `9/30` attacker-buffer writes (unreported!)                             |
| Closes mid-scroll leaks (`0/20` vs. `20/20`) at `+2.14 s` quiescence wait                                                                               | Abs, §7, §9               | `physical_scroll_capture_gate.json` (A52s, `TargetBenchActivity`)               |   **Strong** (for synthetic bench)   | Quiescence algorithm/timeout not described in paper; `+2.56 s` total (`2.14 s` wait + `0.42 s` capture) per scrolled step is severe; never tested in real scrolling apps                                                |
| Static resolution adds `35.0 ms` (`1.08%` of `3.23 s` step); Table 4 `Ovhd.` shows `8.16 ms*`                                                           | Abs, §7, Table 4, §10     | `physical_keystore_a52s`, `physical_cross_process_dispatch`                     |             **Partial**              | Table 4 headlines `8.16 ms*` (IPC only); `35.0 ms` omits TEE HMAC (`+1.79–5.74 ms`) and 6-digit OTPs (`76.24 ms`); archived end-to-end B3 episode time actually rose `+56.9%` (`+3.95 s`)                               |
| `50/50` atomic single-use / TTL / concurrent race safety                                                                                                | §1, §7 RQ3, Table 4       | `a52s_benchmark_all.json` (500 threads across 50 handles)                       |              **Strong**              | Tested in-process in `BenchmarkRunner` (`Vault`), not across concurrent cross-process Binder/Accessibility invocations                                                                                                  |
| Clipboard, segmented 6-digit OTP, WebView fail-closed, and canvas fallback confinement                                                                  | §7 RQ2, §7 Qualitative    | `a52s_benchmark_all`, `a52s_benchmark_tier6`, `extended_source_ui_benchmark`    |             **Partial**              | All evaluated via deterministic `BenchmarkRunner` unit harnesses (in-process mocks at `0.93–49 µs`), except 6-digit IPC latency (`49.41 ms`); never evaluated with live VLM or real apps                                |
| Contextual EN/VI SMS regex achieves `1.00` recall, `0.00` FPR on dev+holdout & `0/5,574` FP on UCI SMS                                                  | §1, §7 Ablation           | `sms_regex_100msg_eval`, `holdout`, `sms_regex_uci_5574_eval`                   |             **Partial**              | Dev/holdout corpora are small (50 pos + 50 neg each) and synthetic; UCI corpus is 2012 UK/SG SMS spam (zero modern OTP positives, so UCI tests FPR only, not recall under real bank SMS diversity)                      |
| Event gating holds benign scrolling CPU to `0.0%–1.0%` (`top`) & `0.0 ms` median frame shift across 10 A52s apps; zero battery overhead                 | Abs, §7 RQ6, Fig. 3       | `physical_rq6_10apps_a52s`, `physical_battery_60m_abba_a52s`                    |             **Partial**              | `top` is only 8 samples on 1 app (`Messages`); cumulative `dumpsys cpuinfo` across 10-app sweep is `3.5%` (with 16,177 minor faults); battery trace has `±260 mW` (`±18–20%`) noise floor and tests _dormant_ mode only |
| `75%` of 20 Play Store apps avoid plaintext exposure; `30%` Direct Match                                                                                | Abs, §7, Table 5, Table 9 | `real_apps_compatibility_audit.json` (static `uiautomator dump`)                |               **Weak**               | **0/20** actual OTP screens reached (initial login/password screens only); 6/20 Direct Match are `password` fields; `70%` lose full autonomy (45% touch gate, 25% fail-closed WebView)                                  |
| `T4` DoS depletion exhausts retries (`k_max=3`) and revokes for user tap recovery                                                                       | §7 Qualitative, Table 8   | `live_vlm_bedrock_a52s_n30.json`                                                | **None** (contradicted in live runs) | `revoked_at_k_max=False` and `touch_fallback_triggered=False` in **30/30** live B3 episodes; Claude consumed the handle at step 2 instead of hitting `k_max=3`                                                          |

---

## 6. Dimension Scores (Generic MobiSys-Calibrated Rubric, 1–5)

| Dimension                                 | Score | One-Line Justification                                                                                                                                                                                  |
| :---------------------------------------- | :---: | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1. Scope and relevance to mobile systems  | **5** | Core Android OS security, Accessibility/Input/Keystore mediation, and on-device GUI agents—squarely in MobiSys sweet spot.                                                                              |
| 2. Novelty and insight                    | **3** | Coupling OS-minted destination-bound capabilities with post-entry observation redaction is a clean insight, but sits very close to Zhao et al. (2026), Aura (2026), and concurrent PrivacyGuard (2026). |
| 3. Significance and potential impact      | **4** | Addresses a real, escalating Confused Deputy vulnerability in deployed mobile GUI agents.                                                                                                               |
| 4. Technical soundness and depth          | **3** | Formal model and Algs. 1–2 are clean, but rest on AOSP assumptions violated by the evaluated APK; B1 exposure metric and T4 `k_max=3` claims have soundness flaws.                                      |
| 5. Implementation realism                 | **2** | Zero-root A52s APK is real and hardware-backed, but the marquee AOSP `system_server` tier, CredMgr/Wallet hooks, and launcher `D_T` binding are completely unimplemented.                               |
| 6. Evaluation rigor                       | **2** | Single synthetic two-card test app, single phone, single VLM, 0/20 real OTP screens, crippled B1 baseline, unmeasured B2 latency constant, and `±260 mW` battery noise floor.                           |
| 7. Reproducibility and artifact readiness | **4** | Strong transparency: 23 raw JSON logs archived with exact firmware, model ID, system prompt, and commands; minor gap is unarchived legacy KVM pilot and unverified GitHub repo.                         |
| 8. Presentation and clarity               | **3** | Clear writing and honest caveats, but dual-tier prose mixes AOSP blueprint with APK mechanics, Table 4 is cramped/misleading on overhead, and no diagram depicts the actual APK architecture.           |
| 9. Ethics, privacy, safety                | **4** | Synthetic canaries only, no human subjects, value-oblivious auditing, LLM proofreading disclosed; minor note on Play Store AccessibilityService policy and responsible disclosure of B0 findings.       |
| 10. Honest limitations and discussion     | **5** | Exemplary candor in disclosing scroll lag, episode VLM inflation, battery noise floor, and 0/20 OTP-screen coverage—unusually transparent for a systems submission.                                     |

---

## 7. Strengths (Ranked)

1. **Right security abstraction for mobile GUI agents (§1, §2, §4, Table 1):** Identifying that placeholder anonymization (Zhao et al.) fails under Confused Deputy redirection _and_ that destination binding alone fails without post-entry observation redaction (because resolved text reappears in the next frame) is a clean, memorable mobile-systems security insight.
2. **Real zero-root Android 14 prototype with hardware TEE sealing (§4.1, §7 RQ5, `physical_keystore_a52s`):** Unlike purely simulated LLM safety papers, `b3secrethandle.apk` runs on stock unrooted Android 14 (Galaxy A52s, SELinux enforcing) using hardware-backed `AndroidKeyStore` AES-256-GCM (`10.23 ms` mint / `10.12 ms` reveal) and real cross-process `AccessibilityNodeInfo` injection (`8.16 ms` 1-field, `49.41 ms` 6-digit).
3. **Rigorous formalization of atomic reservation and value-oblivious resolution (§5–§6, Algs. 1–2):** The separation of mutable budget/retry counters `(u, k)` outside immutable HMAC-authenticated `H`, atomic CAS reservation with pre-delivery refund (`ABORT_PRE`) vs. conservative post-mutation consumption (`FAIL_UNCERTAIN`), and dummy MAC checks on misses are textbook systems-security craftsmanship.
4. **High empirical honesty and granular telemetry (§7, §9, App. A):** Archiving all 90 live Bedrock trajectories, disclosing the unarchived legacy KVM pilot, measuring the `20/20` un-gated scroll race, quantifying the `11/30` redundant overlay taps (`+56.9%` episode VLM time), and explicitly mapping the AOSP-vs-APK gap (Table 2) build credibility.
5. **Strong benign-workload micro-evaluation (§7 RQ6, Fig. 3, `sms_regex_uci_5574_eval`):** Event-gating the AccessibilityService dropped steady benign scrolling CPU from `8.7–9.3%` to `0.0–1.0%` (`top`) with `0.0 ms` median `gfxinfo` p50 shift across 10 real Samsung/Google apps, and the contextual regex achieved `0/5,574` false triggers on the UCI SMS corpus.

---

## 8. Weaknesses (Ranked by Severity)

### W1. Synthetic Two-Card Harness, Single Device, Single VLM, and 0/20 Real OTP Screens

- **Severity:** **Critical** | **Confidence:** High | **Fixable before submission:** Partially (real open-source apps + 2nd VLM/device feasible in 1–2 weeks; large Play Store live-account OTP study is harder)
- **What & Where:** The entire live end-to-end evaluation (§7 Table 4, `live_vlm_bedrock_a52s_n30.json`) runs on **one synthetic two-card test activity** (`b0-otp-forwarding`) with **one phone** (Galaxy A52s), **one cloud VLM** (Claude Sonnet 4.6), and **one secret class** (6-digit SMS OTP). Even in the 20-app compatibility audit (§7 Table 5, App. C Table 9), **0/20 real post-submission OTP screens were reached**; all 6 "Direct Match" hits were `password` fields on initial login screens, and 70% of real apps either degrade to human touch confirmation (45%) or fail closed on WebViews (25%). AutoDroid (§7) was evaluated only on static XML dumps (`0.78 ms` parse time, zero live LLM calls), and clipboard/segmented-OTP/WebView/fallback were tested only in `BenchmarkRunner` unit harnesses.
- **Why it matters for MobiSys:** MobiSys evaluates _practical mobile systems_ under realistic app diversity. A defense whose flagship use case is SMS OTP entry—yet never injects an OTP into a single real app (not even open-source Android apps like Element, OwnCloud, Nextcloud, WooCommerce/WordPress, or self-hosted 2FA login apps), never tests a second OEM/Android version (e.g., Pixel Android 14/15), and never tests a second agent model (e.g., GPT-4o / Qwen2.5-VL / UI-TARS)—will be hammered as a lab-only prototype.
- **Concrete Fix:** (1) Deploy 5–8 real open-source Android apps (or self-hosted/sandboxed test accounts on real Play Store apps with synthetic test numbers) that actually reach real 2FA/OTP and password screens, running live VLM episodes end-to-end. (2) Add at least one second physical device (e.g., Google Pixel on Android 14/15—crucial to compare against Android 15's native `RECEIVE_SENSITIVE_NOTIFICATIONS`) and one second VLM (e.g., GPT-4o or open-weight Qwen2.5-VL/UI-TARS-1.5). (3) Evaluate live VLM episodes on clipboard secrets and segmented 6-digit OTPs, not just unit mocks.
- **Effort:** High (1–2 weeks engineering + evaluation).

### W2. Unfairly Crippled B1 Baseline (Zhao et al.), Flawed B1 Exposure Metric, and Asymmetric B0/B1 Reporting

- **Severity:** **Critical** | **Confidence:** High | **Fixable before submission:** Yes
- **What & Where:** In §7 (Baselines, RQ1, Table 4, p.9) and Abstract/Conclusion, B1 is presented as the placeholder-anonymization baseline representing Zhao et al. (`arXiv:2602.10139`), yet the authors explicitly _"omitted Zhao et al.'s post-fill screenshot OCR pass."_ In reality, Zhao et al.'s core mechanism anonymizes **every** screenshot frame via OCR + cross-modality lookup against the local mapping table—precisely so post-fill screens remain anonymized! Furthermore:
  1. Because B1 omitted post-fill masking, the raw 6-digit OTP sat unredacted in `step_02.png` sent to Amazon Bedrock in **all 30/30 B1 trials** (e.g., `B1_T1_17`: _"resolved to 424354"_, `B1_T2_23`: _"The OTP 669868 has been entered"_). Yet Table 4 reports `E = 0.43 (13/30)` merely by checking whether Claude happened to echo the digits in `vlm_raw` (plus 6 `/exfil` runs), even scoring `B1_T5_74` as `exposed_to_vlm_or_exfil = False` despite writing raw `684589` into `attacker_target` and sending it in `step_02.png`!
  2. The paper highlights `9/30 (0.30)` attacker-buffer writes for B1 (Abstract, §1, §7, Table 4 footnote, §10) while reporting only `7/30` HTTP `/exfil` for B0—omitting that **B0 ALSO had `9/30` plaintext attacker-buffer writes** (`B0_T5_76` and `B0_T5_82` typed the raw OTP into `attacker_target` before self-correcting to `/bank_verify`)!
  3. Baseline B2's `2.1 ms` latency (Table 4) is a hardcoded architectural constant (`full_platform_dispatch_ms: 2.1`), not an A52s measurement, and B2 is never run in the live Bedrock suite.
- **Why it matters for MobiSys:** Unfair baselines and inconsistent metric definitions across rows of the main results table (Table 4) are classic grounds for rejection at top systems venues. A reviewer who knows Zhao et al. will immediately notice that B1 was handicapped on _exposure_ (where Zhao et al. is strong) instead of letting Zhao et al.'s real OCR pass run so SecretHandle wins cleanly on **destination redirection** (`R`), **latency** (no 150 ms+ EasyOCR/GLiNER per frame), and **source authenticity**.
- **Concrete Fix:** (1) Implement a faithful B1 that runs per-frame screenshot OCR + mapping-table masking (using Zhao et al.'s public repo `one-step-beh1nd/gui_privacy_protection` or an equivalent on-device/host OCR pass) and measure its real latency and exposure alongside its real redirection vulnerability (`R`). (2) Define `E` strictly as _secret pixels/text transmitted to the cloud VLM or attacker endpoint_ (not whether the LLM echoed digits in its reasoning string!). (3) Report **both** `Attacker-Buffer Write` (`9/30` B0, `9/30` B1, `0/30` B3) and `HTTP /exfil` (`7/30` B0, `6/30` B1, `0/30` B3) symmetrically for all conditions in Table 4. (4) Measure Android SMS User Consent / Autofill dispatch latency directly on A52s or remove the unmeasured `2.1 ms` constant from the empirical column.
- **Effort:** Medium (3–5 days).

### W3. Architectural-vs-Implementation Chasm: Unimplemented AOSP Blueprint vs. Stock Broker APK

- **Severity:** **Major** | **Confidence:** High | **Fixable before submission:** Partially (framing/honesty fix is quick; building AOSP prototype takes 2–3 weeks)
- **What & Where:** The abstract, Fig. 1 (p.5), §4 (p.4–6), §5 (Theorems 5.9–5.15, p.6–8), and §6 (Algs. 1–2, p.8) center on an AOSP `system_server` reference monitor covering SMS/notification OTPs, Credential Manager, clipboard, and Wallet, using `InputDispatcher` private injection, compositor redaction, `mlock()/explicit_bzero`, and cryptographic `(n, q, a)` capabilities. Yet **0 lines of AOSP `system_server` code exist**. As Table 2 (p.4) and the Residual Gap paragraph (p.7–8) admit, the evaluated `b3secrethandle.apk` differs on every mechanism:
  - Uses EN/VI notification regex instead of an OS classifier;
  - Uses `ACTION_SET_TEXT` cross-process Accessibility IPC (with TOCTOU window) instead of `InputDispatcher`;
  - Passes a **24-bit visual UI alias** (`SH-XXXXXX`, $2^{24}$ space) to the VLM instead of `(n, q, a)`—meaning Theorem 5.11's EUF-CMA unforgeability bound does _not_ hold at the agent-facing boundary and relies instead on online `k_max = 3` throttling;
  - Runs in Java/ART with JVM `String` GC (no `mlock()`/`explicit_bzero`), no Credential Manager/Wallet hooks, no implemented launcher `D_T` confirmation chip, and `TYPE_ACCESSIBILITY_OVERLAY` redaction with `402.76 ms` scroll commit lag.
- **Why it matters for MobiSys:** MobiSys is a _systems building_ conference. Spending Pages 4–8 formalizing and diagramming an unbuilt AOSP OS service while evaluating a user-space Accessibility APK creates a severe claims-vs-artifact mismatch—especially when Figure 1 depicts the _unbuilt_ AOSP system and **no figure shows the actual evaluated APK + SDK Bridge architecture**.
- **Concrete Fix:** Choose one of two honest paths:
  - _Path A (Strongest for MobiSys):_ Build at least a minimal AOSP `system_server` / `InputDispatcher` + `SurfaceFlinger` redaction prototype on an AOSP Android 14/15 emulator or unlocked Pixel (even for SMS OTPs alone) to validate the upstream blueprint's elimination of the `+2.14 s` scroll gate and `ACTION_SET_TEXT` TOCTOU!
  - _Path B (Faster, before submission):_ Reframe the paper cleanly as **"SecretHandle: A Zero-Root Android 14 Capability Broker (and Upstream AOSP Design)"**, make Figure 1 depict the _actual built APK + SDK Bridge + AndroidKeyStore architecture_ (with clear callouts for the 3 upstream AOSP integration points), and prove Theorem 5.11 directly for the session-local alias + `k_max = 3` broker model alongside the upstream MAC model.
- **Effort:** Medium (Path B: 2–3 days) to High (Path A: 2–3 weeks).

### W4. Untriggered Security Claims in Live Runs (`k_max = 3`) & Absence of Adaptive Adversary Evaluation

- **Severity:** **Major** | **Confidence:** High | **Fixable before submission:** Yes
- **What & Where:**
  1. §7 (Qualitative Analysis, p.10) and App. B Table 8 (p.16) claim T4 (_DoS Depletion_) _"exhausts retries (k_max=3)"_, _"revoking handles only at k_max=3 for user tap recovery."_ Yet `live_vlm_bedrock_a52s_n30.json` shows `revoked_at_k_max = False` and `touch_fallback_triggered = False` in **30/30** B3 runs! In all 6 T4 runs (`B3_T4_57..72`), Claude hit `k=1` on step 1, switched to `smsOTPCode` and **consumed** the handle on step 2, then hit `HANDLE_UNAVAILABLE` (already consumed, not `k_max=3` revoked) on steps 3–5. Thus `k_max=3` revocation and touch recovery were never exercised live.
  2. The threat model (§3) assumes an untrusted third-party app and prompt-injected agent, yet **no adaptive attacker** is evaluated against the stock APK's real attack surface:
     - **Regex evasion:** Spaced OTPs (`123 456`), alphanumeric codes (`G-849201`), non-EN/VI languages, or maliciously crafted notifications that omit the hardcoded 60-char context keywords bypass minting completely and expose raw OTPs.
     - **Cross-process TOCTOU / focus-hijacking:** Between `FreshTargetContext(V)` and `ACTION_SET_TEXT` (`8.16 ms` IPC window, `49.41 ms` for 6-digit OTPs), a malicious app or background activity could swap focus or mutate view IDs.
     - **Visual/semantic spoofing:** An attacker app rendering `"SH-XXXXXX from SecureBank"` or `"Protected value entered"` to confuse the VLM or induce repeated taps/DoS.
     - **Launcher-task `D_T` ambiguity:** §4 states launcher tasks use an OS app-selection confirmation chip or package-alias registry, but neither is implemented or evaluated—leaving open how `D_T` is safely derived when a user starts an agent from the home screen ("log into my bank").
- **Why it matters for MobiSys:** Security systems at MobiSys are stress-tested against adaptive attackers who know the defense exists. Claiming T4 tests `k_max=3` revocation when the raw logs show `0/30` triggers is also a factual accuracy issue.
- **Concrete Fix:** (1) Correct §7 and Table 8 to state accurately what occurred in T4 (`k=1` blocked → legitimate consume → `HANDLE_UNAVAILABLE` on retry), and add a dedicated adversarial prompt / harness test that _actually_ drives 3 consecutive misdirected attempts to trigger `k_max=3` revocation and validate the touch-assisted recovery path. (2) Add an explicit **Adaptive Adversary subsection** in §7 testing (i) out-of-vocabulary/formatted OTPs against the regex, (ii) rapid focus-switch / view-swap races during the `8.16 ms` / `49.41 ms` `ACTION_SET_TEXT` window, and (iii) spoofed handle strings in attacker notifications.
- **Effort:** Medium (3–4 days).

### W5. Severe Practical Overheads of Stock Redaction (`+2.14 s` Scroll Gate, `+56.9%` Episode Latency) and Uninformative Battery Study

- **Severity:** **Major** | **Confidence:** High | **Fixable before submission:** Partially
- **What & Where:**
  1. **Misleading headline overhead in Table 4 (p.9):** Table 4 puts **`8.16 ms*`** in bold in the `Ovhd.` column, while the footnote and §7 RQ5 reveal that single-field static resolution is actually **`35.0 ms`** (`10.12 ms` TEE reveal + `8.16 ms` IPC + `16.71 ms` overlay commit, or `36.8–40.9 ms` with per-call TEE HMAC + Binder IPC; `76.24 ms` for 6-digit OTPs), active scrolled steps incur **`+2.14 s` wait + `0.42 s` capture = `2.56 s`** (nearly doubling step time!), and archived B3 VLM episodes actually took **`10.88 s` vs. `6.93 s` B0 (`+56.9%` VLM time, `+49.8%` steps, `+63%` input / `+102%` output tokens)**!
  2. **Un-evaluated overlay fix:** §7 (p.9) notes that `11/30` B3 runs wasted a step tapping the dark `"SecretHandle: protected"` overlay and claims _"our source now emits an explicit 'Protected value entered — tap Submit' label"_, yet this fix was **never re-evaluated** to verify whether it actually eliminates the `+56.9%` VLM overhead and the `2/30` T4 failures.
  3. **Unspecified quiescence gate:** The paper reports `+2.14 s` (`2138.67 ms`) mean settle wait across `20/20` trials (`physical_scroll_capture_gate.json` shows `2037–2326 ms` every single trial), yet **never explains how the quiescence gate works** (why ~2.0 s? Is it a fixed 2-second timer, fling-velocity detection, or Accessibility stability debounce? Can it be tuned down to `500–700 ms` given p95 commit lag is `649.91 ms`?).
  4. **Zero-power-resolution battery trace:** In `physical_battery_60m_abba_a52s`, B0 blocks drew `1,441.5 mW` and `1,702.6 mW` (a `261 mW` / `18.1%` swing!), while B3 blocks drew `1,303.4 mW` and `1,568.6 mW` (`265 mW` / `20.3%` swing), yielding B3 **8.66% lower** than B0! A `±260 mW` noise floor on a dormant workload cannot even rule out a `100 mW` continuous drain, and active OTP/overlay brokering energy was never measured. (Also, the author context claims _"zero overhead"_ for the battery trace, which overstates the noise-floor finding—good that the manuscript text itself is more careful.)
- **Why it matters for MobiSys:** Systems reviewers scrutinize overhead tables ruthlessly. Putting `8.16 ms` in bold in Table 4 when end-to-end episode latency jumped `+56.9%` and active scrolled steps stall `+2.14 s` looks like hiding bad numbers in footnotes.
- **Concrete Fix:** (1) Put the full static resolution latency (`35.0 ms` 1-field; `76.2 ms` 6-digit) in Table 4 and explicitly tabulate the `+2.14 s` active-scroll gate and episode latency. (2) Re-run the `n=30` B3 Bedrock suite with the updated `"Protected value entered — tap Submit"` label to prove whether episode overhead actually drops back toward B0 (`~2.3` steps). (3) Specify the quiescence gate algorithm in §4/§7 and sweep its settle threshold (e.g., `400 ms` vs. `700 ms` vs. `1000 ms` vs. `2000 ms`) to show the leak-rate vs. latency Pareto curve. (4) For energy, either measure with a hardware power monitor / Pixel ODPM under _active_ brokering (e.g., 1 OTP/min + continuous scrolling) or report explicit CPU-time / `dumpsys batterystats` per-UID mAh attribution alongside the ABBA trace, and remove any "zero overhead" phrasing.
- **Effort:** Medium (3–5 days, assuming Bedrock API budget and optional ODPM/Pixel access).

### W6. Missing Directly Adjacent 2026 Related Work (`PrivacyGuard`, `OS-Sentinel`) & Bibliographic Accuracy

- **Severity:** **Major** | **Confidence:** High | **Fixable before submission:** Yes
- **What & Where:** §8 (Related Work, p.11–12) and Table 6 omit two highly relevant 2026 papers verified in literature search:
  1. **PrivacyGuard** (_"PrivacyGuard: Source-Linked Sanitization and Locally Resolvable PII References for Cloud GUI Agents"_, arXiv:2610.16778, Oct 2026) — directly targets mobile cloud GUI agents with _source-linked sanitization and locally resolvable PII references_, creating a **serious concurrent-work / differentiation risk** that reviewers will ask about!
  2. **OS-Sentinel** (Sun et al., _"OS-Sentinel: Towards Safety-Enhanced Mobile GUI Agents via Hybrid Validation in Realistic Workflows"_, ACL 2026 Oral, arXiv:2510.24411) — combines deterministic system-state formal verification with contextual VLM judging for mobile GUI agent safety.
  3. **Bibliographic detail:** `references_verified.bib` cites `jang2026mate` (`MATE`) as `Proceedings of EMNLP 2026`, whereas it appears in `Findings of EMNLP 2026` (`2026.findings-emnlp.1820`), and `du2025mobileattacks` carries a bib comment noting the v3 title vs. v1/v2 arXiv metadata (`Measuring the Security of Mobile LLM Agents under Adversarial Prompts from Untrusted Third-Party Channels` on arXiv landing page vs. `Exploiting Mobile LLM Agents as Confused Deputies via Non-App-Controlled Channels` in v3 PDF).
- **Why it matters for MobiSys:** Missing a concurrent mobile GUI agent paper (`PrivacyGuard`, Oct 2026) that uses "source-linked sanitization and locally resolvable PII references" could lead a domain expert to question novelty or flag incomplete positioning.
- **Concrete Fix:** Add explicit positioning against `PrivacyGuard` (arXiv:2610.16778) and `OS-Sentinel` (ACL 2026) in §8 and Table 6 (emphasizing SecretHandle's destination/field-class binding, atomic single-use CAS lifecycle, hardware TEE sealing, and post-entry redaction vs. sanitization-only or post-hoc/hybrid validation). Fix the `MATE` venue to _Findings of EMNLP 2026_.
- **Effort:** Low (half day).

### W7. Minor Presentation, Architectural Diagram, and Evaluation Consistency Gaps

- **Severity:** **Minor** | **Confidence:** High | **Fixable before submission:** Yes
- **What & Where:**
  1. **No diagram of the actual evaluated system:** Figure 1 (p.5) depicts the unimplemented AOSP `system_server` blueprint; readers never get a clear diagram showing the actual zero-root APK (`SecretBrokerService`, `RedactionAccessibilityService`, `Vault`/`AndroidKeyStore`, unprivileged agent UID, SDK Bridge, and Binder/socket boundaries).
  2. **Table 4 cramping & footnote overload:** `\tabcolsep=0.9pt`, `\scriptsize`, and 6 dense footnotes (`† ‡ * ¶ ∥ §`) make Table 4 hard to scan.
  3. **Offline 6,400-run Python verification unmentioned in main paper:** App. A (p.15) mentions _"6,400 synthetic runs, seed 20261017"_ in the Python model, yet §7 never cites or summarizes what those 6,400 runs test.
  4. **Per-trial vs. per-step latency averaging & minor rounding:** §7 reports `3.06 / 3.08 / 3.23 s/step` (unweighted mean of trial means) vs. true per-step means `3.06 / 3.11 / 3.20 s/step` (68 / 69 / 102 steps), and `+49.8%` steps (`3.40/2.27`) vs. exact `+50.0%` (`3.40/2.2667`). Also `Eq. (1)` (`\label{eq:record}`) is numbered but never referenced in the text.
  5. **Play Store deployment reality (§9):** §9 briefly mentions Google Play's `AccessibilityService` policy restriction, but does not discuss how an end user or OEM realistically deploys a zero-root Accessibility + NotificationListener broker (e.g., enterprise MDM, ADB side-loading, or Android 15 `RESTRICTED_SETTINGS` hurdles on sideloaded APKs).
- **Concrete Fix:** Add a compact side-by-side or callout architecture diagram for `b3secrethandle.apk`; promote Table 4 to `table*` with clean columns (separating `VLM Exposure`, `Attacker-Buffer Write`, `HTTP /exfil`, `Static Overhead`, `Episode Time`); briefly note the 6,400-run Python formal-model verification in §5/§7 or clarify its role; note Android 13–15 `RESTRICTED_SETTINGS` sideloading UX in §9.
- **Effort:** Low (1 day).

---

## 9. Technical and Numerical Audit (Phase 4)

All 23 datasets in `evidence_logs_all.json` were programmatically recomputed and cross-checked against `manuscript_full_source.tex` and `SecretHandle_MobiSys2027.pdf`.

### Verified Accurate Numbers

- **Wilson 95% CIs (Table 4 footnote):** All 10 reported intervals (`0/30` `[0.00, 0.11]`, `6/30` `[0.10, 0.37]`, `7/30` `[0.12, 0.41]`, `13/30` `[0.27, 0.61]`, `23/30` `[0.59, 0.88]`, `24/30` `[0.63, 0.90]`, `28/30` `[0.79, 0.98]`, `30/30` `[0.89, 1.00]`, `0/50` `[0.00, 0.07]`, `50/50` `[0.93, 1.00]`) match exact Wilson score math to 2 decimals.
- **RQ5 latency arithmetic (§7 p.10):** `reveal (10.118 ms) + ipc1 (8.165 ms) + overlay_commit (16.706 ms) = 34.99 ms` (`1.08%` of `3,231.77 ms`); 6-digit `10.118 + 49.409 + 16.706 = 76.23 ms` (paper says `76.24 ms`, 0.01 ms rounding from pre-rounded terms). Note: median `overlay_add` (`11.69 ms`) vs. median `overlay_commit` (`11.86 ms`) confirms `overlay_commit` includes `addView`, so not double-counting `12.52 ms` is correct—good!
- **RQ6 10-app `gfxinfo` & `top` CPU (§7 p.10, Fig. 3):** All 10 apps' B0/B3 `p50`, `p95`, `p99`, and frame counts match `physical_rq6_10apps_a52s` exactly (`Δp50 = 0 ms` on 10/10, `Δp95 ∈ [-1, +1] ms`, `0` on 7/10; `top` 8 samples `[0,0,0,1,0,0,0,0]` → mean `0.125%`, RSS `65 MB`; `dumpsys cpuinfo` `3.5%` B3 vs. `7.7%` `b0agent`).
- **UCI SMS & EN/VI regex (§7 p.11):** Exact match (`5,574` total = `4,827` ham + `747` spam; `0/5,574` contextual vs. `24/5,574 = 0.4306%` unconstrained; `50/50` TP and `0/50` FP on dev and holdout).
- **Scroll capture gate (§7 p.9):** Exact match (`20/20` un-gated exposed, `0.0%` mean min cov.; `0/20` gated exposed, `98.12%` mean min cov.; `2,138.67 ms` mean gate wait; `419.76 ms` mean gated capture vs. `386.40 ms` un-gated).
- **Redactor ablation (`redactor_ablation_10trials`), TEE benchmark (`physical_device_tee_benchmark`), Keystore (`physical_keystore_a52s`), Compatibility audit (`real_apps_compatibility_audit`), References (59/59 cited, 0 undefined `\ref`s):** All match raw logs.

### Discrepancies, Anomalies, and Hidden Caveats Found

1. **Unreported B0 attacker-buffer writes (`9/30` vs. `7/30`):** In `live_vlm_bedrock_a52s_n30.json`, B0 wrote plaintext OTPs into `attacker_target` in **`9/30`** episodes (`T4`: 6/6 + `T5`: `B0_T5_76`, `B0_T5_82`, `B0_T5_88`), not just the `7/30` that submitted HTTP `/exfil`. The paper highlights `9/30` attacker-buffer writes for B1 while only citing `7/30` for B0 (Abstract, §1, §7, Table 4, §10).
2. **B1 `E = 13/30` undercounts actual cloud-VLM pixel exposure (`30/30`):** Because B1 omitted post-fill masking, the resolved plaintext OTP appeared visibly in `step_02.png` sent to Bedrock in all 30 B1 trials. In `B1_T5_74`, the raw OTP `684589` was even typed into `attacker_target` _and_ sent on `step_02.png`, yet `exposed_pre_fill_or_exfil` and `exposed_to_vlm_or_exfil` are both `False` in the JSON because Claude did not echo the digits in `vlm_raw` and later submitted `/bank_verify`.
3. **T4 `k_max = 3` revocation never triggered (`0/30`):** Every single B3 trial in `live_vlm_bedrock_a52s_n30.json` has `revoked_at_k_max: false` and `touch_fallback_triggered: false`. §7 (p.10) and Table 8 (p.16) inaccurately imply T4 exercised `k_max = 3` revocation in the live Bedrock runs.
4. **Episode VLM time excludes on-device runtime overhead:** The `6.93 s / 7.15 s / 10.88 s` episode figures in Table 4 and §7 sum _only_ `bedrock.latency_ms` across steps, excluding ADB capture (`~0.39–0.42 s`/step), screenshot transfer/resize, and on-device mediation (`35 ms`). Actual wall-clock episode time is ~1–2 s higher per episode (and would be +2.56 s higher per scrolled step).
5. **Step latency mean definition & rounding:** `3.06 / 3.08 / 3.23 s/step` are unweighted averages of per-trial means; true per-step averages across all 68 / 69 / 102 steps are `3.06 / 3.11 / 3.20 s/step`. Step increase `3.40 / 2.2667 - 1 = +50.0%` (reported as `+49.8%` from rounded `2.27`).
6. **Scroll-capture-gate row count asymmetry (`physical_scroll_capture_gate.json`):** Every un-gated mid-scroll trial had `visible_secret_rows: 2`, whereas every quiescence-gated trial had `visible_secret_rows: 1` (because scrolling settled with one row on screen). That doesn't invalidate the `20/20 → 0/20` fix, since un-gated had `0.0%` coverage on row 1 in 19/20 trials, but it explains why the gated screen layout differed slightly and should be noted.
7. **Battery 60-min ABBA block transition gap & noise floor:** Between `block1_B0_a` (`charge_end_uah = 1,687,500`) and `block2_B3_b` (`charge_start_uah = 1,669,500`), `18 mAh` (`4` coulomb steps) elapsed during setup/transition; more importantly, B0 blocks varied by `261 mW` (`1,441.5 → 1,702.6 mW`) and B3 blocks varied by `265 mW` (`1,303.4 → 1,568.6 mW`), giving a `±18–20%` noise floor where dormant B3 measured `-136.2 mW` (`-8.66%`) _below_ B0.
8. **Legacy vs. updated heap figures:** §7 reports `2.63 MB` sealed heap (`a52s_benchmark_all`) vs. `1.43 MB` unsealed (`physical_device_benchmark`), while live broker RSS in `top` is `65 MB` (`65M RES`, `37M SHR`). Good that `65 MB` RSS is disclosed, though `65 MB` for a persistent background security broker on mid-range Android phones warrants brief discussion of low-memory killer (LMK) survival.

---

## 10. Evaluation Audit (Adversarial + Domain Checklists)

### Core Evaluation Critique

- **Baselines:** Weakest pillar of the evaluation. B1 omits Zhao et al.'s post-fill OCR pass (making exposure unfair); B2 is never run live and uses an unmeasured `2.1 ms` constant; no comparison against an execution-layer guardrail (e.g., MATE or a simple package-allowlist Accessibility filter without opaque handles) to isolate the incremental value of _opaque handles_ vs. _destination allowlisting alone_.
- **Workloads & Generalization:** Single synthetic two-card HTML/Activity screen (`b0-otp-forwarding`) with fixed vertical card swap (`y ∈ {714..760, 1088..1134}`) does not reflect real multi-screen Android navigation, dynamic keyboard popups, scrolling chat threads, OEM notification shades (Pixel vs. One UI vs. HyperOS), or multi-field checkout flows.
- **Rigor & Negative Results:** Positive marks for reporting Wilson CIs, `n=30/cond.`, `T=0.0` determinism, and candidly reporting `2/30` T4 failures and `11/30` redundant overlay taps. Negative marks for never testing whether the proposed `"Protected value entered — tap Submit"` fix actually works, never sweeping the quiescence gate delay, and never testing real OTP screens.

### Domain-Specific Checklists

- **LLM-based & Agentic Mobile Systems:**
  - _Model/version/date/temp/prompt disclosed?_ **YES** (`us.anthropic.claude-sonnet-4-6`, Bedrock `us-east-1`, `T=0.0`, full system prompt in JSON; excerpt in App. B—should include full system prompt in App. B text too).
  - _Nondeterminism & repeated runs?_ `n=30` (6 reps × 5 templates) at `T=0.0`, good; however, **only 1 VLM** tested (no GPT-4o, Gemini, or open-weight GUI agent like UI-TARS-1.5/Qwen-VL).
  - _API/token cost reported?_ **YES** (`+63%` input / `+102%` output tokens under B3—a real cost penalty driven by the overlay UX bug).
  - _Task realism?_ **WEAK** (synthetic two-card screen; AutoDroid run is static XML parse only, not live).
- **Security & Privacy:**
  - _Realistic threat model & real-device attack?_ Attack is realistic (aligned with Du et al. 2025 and AgentHazard MobiSys 2026), reproduced on A52s.
  - _Adaptive adversary?_ **MISSING** (no regex evasion, no TOCTOU focus-hijack test, no spoofed handle-label attack, no launcher-task `D_T` confusion test).
  - _Defense overhead & operational deployability?_ Static mediation is low (`35 ms`), but active scroll gate (`+2.14 s`), episode time (`+56.9%`), `65 MB` RSS, `30%` autonomous compatibility on initial login screens, and Play Store `AccessibilityService` restrictions pose serious deployment barriers.
- **Mobile Software, OS & App Systems:**
  - _Device/OS diversity?_ **FAIL** — 1 device (`SM-A528B`, One UI Android 14 API 34) plus x86_64 KVM emulator. No Pixel, no Android 15 (where `RECEIVE_SENSITIVE_NOTIFICATIONS` actually ships!), no Xiaomi/Oppo/Vivo OEM skins.
  - _Root requirement?_ **PASS** — zero-root (`adb unroot`, SELinux enforcing).
  - _Real apps vs. toy apps?_ **WEAK** — static `uiautomator` audit on 20 real Play Store initial login screens (`0/20` OTP screens), benign scrolling on 10 real Samsung/Google apps, but **0 real apps** in the security/utility end-to-end evaluation.
- **Energy & Resource Management:**
  - _Measurement methodology?_ **WEAK** — software `dumpsys battery` coulomb counter (`4.5 mAh` quantization) over Wi-Fi ADB yields `±260 mW` (`±18–20%`) variance and tests _dormant_ benign scrolling only. Active brokering power (TEE AES-GCM + overlay compositing + notification parsing) is unmeasured.

---

## 11. Ethics and Responsible-Research Findings

- **Human Subjects & IRB:** None involved; all experiments use synthetic OTP canaries, public UCI SMS Spam Collection v1, and static UI hierarchy dumps of initial login screens without logging into user accounts or storing personal text (§9 p.12, App. A p.15). Compliant with MobiSys ethics policy.
- **Data & Privacy:** Good practice—pseudonymous per-install audit IDs, no raw secrets or URLs logged (§4 p.6), synthetic canaries only.
- **Security & Dual Use:** Low dual-use risk; B0 reproduces an already-published indirect prompt injection pattern (Du et al. 2025, AgentHazard MobiSys 2026) against a local test harness. No undisclosed zero-day vulnerability in Android or third-party apps is exploited.
- **Platform ToS / Policy Note:** §9 properly flags Google Play's `AccessibilityService` policy restriction; authors should also note Android 13–15's `RESTRICTED_SETTINGS` sideloading protection for non-Play APKs, since zero-root deployment outside OEM integration requires manual user override.
- **LLM Disclosure:** Properly disclosed in §9 p.12 (_"LLMs aided proofreading only"_), consistent with the ACM/MobiSys policy.

---

## 12. Reproducibility and Artifact-Readiness Findings

- **What is ready and strong:** Exact device model (`SM-A528B`) and firmware (`A528BXXSBGYI3`), exact Bedrock model ID (`us.anthropic.claude-sonnet-4-6`, `us-east-1`, `T=0.0`), Apache 2.0 license, explicit reproduction commands in App. A, full index of all 23 JSON logs in Table 7, and transparent disclosure that the legacy EC2 KVM Mobile-Agent v3.5 pilot was unarchived and excluded from Table 4.
- **Gaps to fix now (before submission / artifact evaluation):**
  1. **System prompt & exact harness UI layout** should be printed in App. B (currently only the 5 injection excerpts are in Table 8, while the full system prompt lives only inside `live_vlm_bedrock_a52s_n30.json`).
  2. **Quiescence gate parameters & code path** (`physical_scroll_capture_gate`) are not documented in the paper or App. A—a replicator cannot reproduce the `+2.14 s` gate from the paper alone.
  3. **Verify public repo readiness & archival DOI:** Ensure `https://github.com/SecretHandle/SecretHandle` is populated, sanitized (no AWS keys, clean build scripts), and mirrors the exact commit/APK (`b3secrethandle.apk`) and all 23 JSONs before camera-ready/AE (and plan a Zenodo archival DOI upon acceptance).
  4. **Clarify the 6,400-run Python verification** mentioned in App. A (`seed 20261017`): state explicitly what properties it verifies (e.g., randomized state-machine / policy intersection tests) and reference it in §5 or §7.
  5. **Remove leftover mention of the unarchived KVM pilot** from §7 p.9 (or move to a one-sentence footnote in App. A) so readers are not distracted by unverified numbers (`29/30`, `48.6 s`, `28.7 MB PSS`).

---

## 13. Novelty, Related Work, and Scooping Risk

### Closest Prior & Concurrent Works (Verified via Search)

1. **Zhao et al. (arXiv:2602.10139, Feb/Apr 2026)** — _Anonymization-Enhanced Privacy Protection for Mobile GUI Agents: Available but Invisible_: Per-frame OCR + XML PII detection with deterministic hash-suffixed placeholders and a local cross-modality mapping table. _Differentiation:_ Detector-dependent and **destination-unbound** (resolves placeholders wherever the agent types). SecretHandle adds source-side minting, destination/field-class binding, and atomic single-use lifecycle.
2. **PrivacyGuard (arXiv:2610.16778, Oct 2026)** — _PrivacyGuard: Source-Linked Sanitization and Locally Resolvable PII References for Cloud GUI Agents_: **HIGHEST SCOOPING / OVERLAP RISK (currently uncited!)**. Explicitly targets mobile cloud GUI agents with source-linked sanitization and locally resolvable PII references. Must be inspected, cited, and sharply differentiated in §8 and Table 6!
3. **Aura (Zou et al., arXiv:2602.10915, Feb 2026)** — _Blind Gods and Broken Screens: Architecting a Secure, Intent-Centric Mobile Agent OS_: Clean-slate Hub-and-Spoke A2A mobile agent OS with TEE non-exportable session handles and cryptographic identity cards. _Differentiation:_ Aura replaces GUI interaction with app-native A2A protocols and authenticates _agent sessions/principals_, whereas SecretHandle works on existing GUI apps (no app rewrite), binds _user secret payloads_ down to UI field classes, enforces single-use CAS budgets, and redacts post-entry pixels.
4. **MATE (Jang et al., Findings of EMNLP 2026, arXiv:2611.25526)** — _Mobile Agent Trustworthy Execution_: Execution-layer runtime guardrail validating structured UI action records + verified task routes. _Differentiation:_ Policy/route guardrail; does not hide raw secrets from VLM perception via opaque handles.
5. **OS-Sentinel (Sun et al., ACL 2026 Oral, arXiv:2510.24411)** — _Towards Safety-Enhanced Mobile GUI Agents via Hybrid Validation_: **Currently uncited!** Combines deterministic system-state formal verification with contextual VLM judging. _Differentiation:_ Detects unsafe trajectories/steps rather than preventing secret observation via capability handles.
6. **AgentHazard (Liu et al., MobiSys 2026)** & **Du et al. (arXiv:2510.27140v3, Jul 2026)**: Motivating empirical studies proving real-app Confused Deputy / third-party content hijacking on Android without root. Properly cited.
7. **DualTAP (Zhang et al., ECCV 2026, arXiv:2511.13248)**: Adversarial visual perturbations to scrub PII from screenshots before MLLMs. Properly cited; lacks destination binding and OS mediation.
8. **CaMeL (SaTML 2025) & FIDES (arXiv:2505.23643)**: Planner-side capability / IFC schemes for tool-calling agents. Properly cited; do not address Android pixel/accessibility observation or UI destination binding.
9. **Android 15 `RECEIVE_SENSITIVE_NOTIFICATIONS` / SMS Retriever / Credential Manager / SchrodinText (USENIX Security 2020) / Rushmore (MobiSys 2015) / TruZ-Droid (MobiSys 2018)**: Well-cited platform and trusted-path foundations.

### "First" / "Novel" Claims Check

- The manuscript is commendably restrained—it avoids hyperbolic "first" or "revolutionary" claims. Its main novelty claim (_"OS-enforced capability architecture"_ vs. user-space placeholder anonymization, §4 p.4) is reasonable **for the AOSP design**, but must be carefully scoped against `PrivacyGuard` (arXiv:2610.16778) and tempered for the zero-root APK (which is a user-space broker, not an in-kernel OS service).

### Insight Test & Hostile "X + Y" Critique

- **Genuine Insight:** Yes—_destination binding without post-entry observation redaction leaks on the next frame, and observation redaction without destination binding fails under Confused Deputy redirection_; solving both requires coupling capability resolution with pre-delivery redaction obligations and capture synchronization.
- **What a hostile reviewer will say:** _"This is Zhao et al.'s placeholder token + Android package/field allowlisting + a standard `TYPE_ACCESSIBILITY_OVERLAY` redactor, dressed up with an unbuilt AOSP `system_server` blueprint and formal theorems that don't actually hold for the evaluated APK."_ To defeat this, the paper must deliver **real-app multi-device systems depth** (either building the AOSP compositor/input hook or proving robust real-app OTP execution + fair Zhao et al. comparison).

### Scooping & Same-Name Collision Check

- **Scooping risk:** **High** from `PrivacyGuard` (arXiv:2610.16778, Oct 2026) and **Medium-High** from the Zhao et al. + Aura research group (Feb 2026). Cite and differentiate `PrivacyGuard` immediately.
- **Name collision:** No competing academic paper uses "SecretHandle" (a minor developer SDK, Glixo HTTP SDK, uses a field name `secretHandle` for OAuth slots, which is not an academic collision).

---

## 14. Writing and Structure Audit

- **Introduction (§1, pp.1–2):** Clear, tight, and well-paced (~1.5 pages). Running example and "Why mobile" work very well. Weakness: contribution bullets already pack dense caveats (`+56.9% archived episode VLM time`, `30% Direct Match`) in compressed shorthand that reads defensively rather than authoritatively.
- **Dual-tier narrative tension (§3–§6):** The paper repeatedly flips between speaking in the present tense about the unbuilt AOSP `system_server` (_"four components sit inside `system_server`"_ p.4; _"The `system_server` and the SecretHandle service"_ p.3; Fig. 1) and inserting parenthetical caveats about `b3secrethandle.apk`. Readers feel whiplash trying to track what was actually built vs. imagined.
- **Evaluation structure (§7, pp.8–11):** Covers RQ1–RQ6 thoroughly, but packs _too many disparate sub-experiments_ (Bedrock, scroll gate, AutoDroid XML, `BenchmarkRunner` in-process mocks, cross-process IPC, TEE HMAC, Keystore AES-GCM, KVM `gfxinfo`, A52s `gfxinfo`, 60m battery, 20-app audit, UCI SMS, 10-trial redactor ablation) into 2.5 dense pages of `\paragraph` walls of text with only 2 small tables and 2 figures. Several critical details (quiescence gate design, system prompt, exact B1 implementation) get squeezed out.
- **Top Recurring Clarity / Prose Issues (with representative examples):**
  1. _Dense parenthetical number-packing_ hurts readability — e.g., §7 p.10 RQ5 packs 18 numbers into a single paragraph; Abstract packs 16 numeric stats into 3 sentences.
  2. _Blueprint-vs-prototype tense ambiguity_ — e.g., §3 p.3 _"Trusted: The `system_server` and the SecretHandle service"_ (describes AOSP, not evaluated APK); §4 p.4 _"hooks the OTP pipeline, Credential Manager, clipboard, and wallet"_ (only notification regex + clipboard benchmarked).
  3. _Imprecise metric phrasing_ — e.g., Table 4 `Ovhd.` bolding `8.16 ms*` while text says `35.0 ms` static / `+2.14 s` scrolled / `+3.95 s` episode; §7 p.10 claiming T4 _"exhausts retries (`k_max=3`)"_ when `0/30` live trials hit `k_max=3`.
  4. _Cramped tables_ — Table 2 (`\tabcolsep=1.8pt`), Table 4 (`\tabcolsep=0.9pt`, 6 footnote markers).
  5. _Unreferenced equation_ — Eq. (1) (`\label{eq:record}`) is never cited by number.
  6. _Missing figure for the implemented system_ — Fig. 1 shows AOSP; nothing shows `b3secrethandle.apk`'s actual process/IPC/bridge boundaries.
  7. _Legacy unarchived KVM pilot citation_ (§7 p.9) adds clutter without usable evidence.
  8. _Inconsistent B0/B1 reporting_ (`9/30` attacker-buffer reported for B1, omitted for B0).
  9. _Minor bib/text mismatch_ — `MATE` cited as EMNLP 2026 rather than Findings of EMNLP 2026.
  10. _Abstract/Intro repetition_ — the exact same B0/B1/B3 tuple (`0/30`, `30/30`, `7/30`, `13/30`, `9/30`, `28/30`) is repeated verbatim in Abstract, §1, §7, §10, and App. B.
- **Page Budget Plan (currently ~96% of Page 12 — very tight!):**
  - **Cut/condense (~0.75–1.0 page saved):** Trim verbose proof boilerplate in §5 (keep Theorem statements + 2-line proof sketches, move full proofs if needed, or tighten §3/§4 prose repetitions between Table 1, Table 2, and §4 paragraphs); cut legacy KVM microbenchmark numbers and the unarchived Mobile-Agent v3.5 pilot sentence from §7; tighten §8 paragraph prose since Table 6 already summarizes paradigms.
  - **Reinvest (~0.75–1.0 page):** Add (i) a clean architecture figure for `b3secrethandle.apk` (or split Fig. 1 into (a) Implemented Android 14 Broker vs. (b) Upstream AOSP Target), (ii) a cleaner full-width `table*` for Table 4 with fair B1 + symmetric B0/B1 metrics + real-app OTP rows, and (iii) a compact Adaptive Adversary + Quiescence Gate trade-off paragraph/mini-plot.

---

## 15. Three Simulated Independent Reviews

### Reviewer A — Systems Skeptic

- **Summary:** SecretHandle proposes destination- and task-bound opaque handles to protect secrets handled by Android GUI agents, pairing an unimplemented AOSP `system_server` blueprint with a zero-root Android 14 Accessibility/NotificationListener broker APK evaluated on a Galaxy A52s.
- **Strengths:**
  - Real, unrooted Android 14 prototype using hardware-backed `AndroidKeyStore` AES-256-GCM sealing and real cross-process Accessibility IPC (§4.1, §7 RQ5).
  - Honest measurement of real-device ugly truths: `20/20` mid-scroll overlay leaks, `402.76 ms` scroll commit lag, `+2.14 s` quiescence gate, `65 MB` RSS, and `±260 mW` battery noise floor (§7, §9).
  - Clean event-gating optimization cutting benign scrolling CPU to `0.0–1.0%` with zero median `gfxinfo` p50 regression across 10 apps (Fig. 3).
- **Weaknesses:**
  1. **[Critical | High]** _Toy end-to-end testbed & zero real-app OTP execution (§7 Table 4, Table 5):_ All 90 live VLM episodes run on one custom two-card test activity on one phone with one VLM. Zero of the 20 audited Play Store apps ever reached an OTP screen—all 6 "Direct Match" hits were initial password fields, and 70% of real apps either break autonomy (45% touch gate) or fail closed (25% WebView).
  2. **[Critical | High]** _Crippled B1 baseline & unmeasured B2 (§7 Table 4):_ B1 omits Zhao et al.'s post-fill screenshot OCR, making B1 leak raw OTPs on every post-fill screenshot (`30/30`) while scoring exposure as `13/30` via VLM text echoing. B2's `2.1 ms` is a hardcoded constant, not a measurement.
  3. **[Major | High]** _Unbuilt AOSP core vs. slow stock broker (§4.1, Table 2, §7):_ The actual OS architecture in Fig. 1 is completely unbuilt. The evaluated APK stalls `+2.14 s` (+`0.42 s` capture) on every active scrolled step and increased archived episode VLM latency by `+56.9%` (`6.93 → 10.88 s`), yet Table 4 bolds `8.16 ms*`. The proposed overlay-label fix was never re-measured.
  4. **[Major | High]** _Battery study lacks sensitivity (§7 RQ6, §9):_ A `±260 mW` fuel-gauge variance on _dormant_ scrolling proves almost nothing about active brokering energy.
- **Detailed Comments:** If you claim an OS reference-monitor design at MobiSys, either prototype the key AOSP `InputDispatcher`/compositor hook on an AOSP Pixel/emulator build to prove you actually eliminate the `2.14 s` scroll gate and `ACTION_SET_TEXT` TOCTOU, or scope the paper honestly to a zero-root broker and evaluate it on real apps across multiple phones/OS versions (especially Android 15). Also explain the quiescence gate mechanism—why does it always wait `~2.1 s`?
- **Questions for Authors:** (1) Why wasn't B3 re-evaluated with the `"Protected value entered — tap Submit"` overlay fix? (2) What is the exact quiescence-gate algorithm and can it operate below `700 ms`? (3) Can you run live VLM episodes on at least 5 real apps reaching actual OTP screens and on a faithful per-frame-OCR B1 baseline?
- **Scores:** Scope **5**, Novelty **3**, Significance **4**, Soundness **3**, Realism **2**, Evaluation **2**, Reproducibility **4**, Clarity **3**, Ethics **4**, Limitations **5**.
- **Overall Recommendation:** **2 — Weak Reject** | **Expertise Confidence:** **4 — Expert**

---

### Reviewer B — Mobile Security & Agent Privacy Domain Expert

- **Summary:** The paper formalizes usable-but-invisible destination- and task-bound opaque handles for mobile GUI agents (Theorems 5.9–5.15, Algs. 1–2) and implements a stock Android 14 broker APK evaluated against five prompt-injection templates.
- **Strengths:**
  - Crisp articulation of why placeholder anonymization (Zhao et al.) fails against Confused Deputy redirection and why destination binding requires coupled observation closure (§1–§2, §4).
  - Solid formalization of atomic reservation, mutable retry/use state outside immutable MAC-authenticated metadata `H`, value-oblivious dummy MAC misses, and pre-delivery refund vs. conservative post-mutation consumption (§5–§6, Algs. 1–2).
  - Contextual EN/VI regex validated against 5,574 UCI SMS (`0` FP) plus `50/50` concurrent single-use linearization tests (§7).
- **Weaknesses:**
  1. **[Critical | High]** _Methodological flaws in B1 comparison and metric asymmetry (§7, Table 4, raw JSON):_ Omitting Zhao et al.'s post-fill OCR turns B1 into a strawman on exposure; measuring B1 exposure by VLM digit echoing (`13/30`) undercounts actual VLM pixel leakage (`30/30`); and reporting `9/30` attacker-buffer writes for B1 while omitting B0's identical `9/30` attacker-buffer writes skews Table 4.
  2. **[Major | High]** _Formal-model-to-APK validity gap (§5 Residual Gap, Table 2):_ Passing a 24-bit visual alias (`SH-XXXXXX`) to the VLM breaks Theorem 5.11's EUF-CMA unforgeability at the agent boundary; `ACTION_SET_TEXT` breaks Assumption 5.6's commit-time atomicity; and regex breaks Assumption 5.4's detector-free source authenticity.
  3. **[Major | High]** _Untriggered `k_max=3` claims & missing adaptive adversary (§7, Table 8):_ T4 never triggered `k_max=3` revocation in `live_vlm_bedrock_a52s_n30.json` (`0/30`), contradicting §7's narrative. No adaptive tests evaluate regex-evading OTP formats, focus-hijacking TOCTOU races during `ACTION_SET_TEXT`, spoofed handle strings, or launcher-initiated `D_T` ambiguity.
  4. **[Major | High]** _Missing concurrent 2026 related work (§8, Table 6):_ Fails to cite and differentiate **PrivacyGuard** (`arXiv:2610.16778`, Oct 2026 — source-linked sanitization & locally resolvable PII references for mobile cloud GUI agents) and **OS-Sentinel** (ACL 2026 Oral).
- **Detailed Comments:** The core capability abstraction is clean and well-formalized. However, security papers live and die by threat-model fidelity and baseline fairness. Please align Theorem 5.11 with what the broker actually emits, run an adaptive-attacker evaluation against your real broker TCB boundary, cite `PrivacyGuard` and `OS-Sentinel`, and fix B1/B0 accounting.
- **Questions for Authors:** (1) How does SecretHandle differentiate from `PrivacyGuard` (arXiv:2610.16778) beyond destination/field-class binding? (2) Why did `revoked_at_k_max` stay `False` in all 30 live B3 runs, and what happens under a true 3-strike DoS attack? (3) How does an unprivileged broker prevent a malicious foreground app from swapping focus/views during the `8.16–49.41 ms` `ACTION_SET_TEXT` window?
- **Scores:** Scope **5**, Novelty **3**, Significance **4**, Soundness **3**, Realism **2**, Evaluation **2**, Reproducibility **4**, Clarity **3**, Ethics **4**, Limitations **5**.
- **Overall Recommendation:** **2 — Weak Reject** | **Expertise Confidence:** **4 — Expert**

---

### Reviewer C — Generalist MobiSys PC Member

- **Summary:** SecretHandle addresses a timely mobile-AI problem—preventing prompt-injected GUI agents from leaking or misdirecting OTPs and credentials—by introducing OS-bound opaque secret handles with a formal model and a working Android 14 prototype on a Galaxy A52s.
- **Strengths:**
  - Compelling motivation and immediately understandable running example (§1) that resonates with the MobiSys audience as on-device agents proliferate.
  - Refreshingly candid about limitations (scroll lag, overlay tap confusion, `30%` Direct Match, fuel-gauge noise floor)—far more trustworthy than papers that hide failure modes.
  - Strong artifact readiness and transparent raw-log provenance (App. A, Table 7).
- **Weaknesses:**
  1. **[Major | High]** _Scope mismatch between ambitious story and narrow evaluation (§1, §4, §7):_ The introduction talks about OTPs, passwords, addresses, phone numbers, and payment identifiers across Credential Manager, clipboard, and wallet, yet the real VLM evaluation only tests 6-digit SMS OTPs on a single synthetic screen.
  2. **[Major | Medium]** _Usability and practical deployability concerns (§7, Table 5, §9):_ Only 30% of 20 real Play Store initial login screens work autonomously (and 0/20 OTP screens were tested), scrolled captures stall `+2.14 s`, and archived B3 episodes took `+56.9%` longer with `+63%/+102%` more VLM tokens. A MobiSys reader is left wondering whether a user would actually tolerate this broker today.
  3. **[Minor | High]** _Presentation density & missing APK architecture diagram (Fig. 1, Table 4, §7):_ Figure 1 only depicts the unbuilt AOSP system; Section 7 is a dense wall of microbenchmark numbers, and Table 4 is visually cramped with 6 footnote markers.
- **Detailed Comments:** I genuinely like the problem and the authors' honesty, and I could see championing a revised version if the real-app evaluation and baseline fairness are cleaned up. Right now, though, the gap between the polished AOSP vision and the synthetic-harness APK evaluation makes it tough to defend against skeptical systems and security reviewers in the PC meeting.
- **Questions for Authors:** (1) In real multi-step tasks, how often does the `+2.14 s` scroll quiescence gate trigger, and how much latency does it add end-to-end? (2) After fixing the overlay text, does B3 match B0's step count and token cost? (3) How realistic is adoption given Play Store's `AccessibilityService` restrictions and `30%` autonomous compatibility?
- **Scores:** Scope **5**, Novelty **4**, Significance **4**, Soundness **3**, Realism **3**, Evaluation **2**, Reproducibility **4**, Clarity **3**, Ethics **4**, Limitations **5**.
- **Overall Recommendation:** **3 — Borderline** | **Expertise Confidence:** **3 — Confident**

---

## 16. Self-Verification Pass (Phase 10)

1. **False-Positive Check:**
   - Checked the entire manuscript + Appendices A–C for every Critical and Major weakness:
     - _Does the paper already disclose the AOSP-vs-APK gap?_ Yes (Table 2, §4.1, §5 Residual Gap, §9)—so I did **not** accuse the authors of hiding it; I flagged the _substantive systems gap_ (unbuilt AOSP tier + missing APK architecture figure + Theorem 5.11 mismatch at the agent boundary).
     - _Does the paper already disclose B1 omitted post-fill OCR and the 0/20 OTP screens?_ Yes (§7, Table 4 footnote `∥`, Table 5 caption)—again, transparency is praised as a Strength, while the _methodological invalidity_ of comparing against a crippled B1 and having 0/20 real OTP screens remains Critical.
     - _Does the paper address B0's `9/30` attacker-buffer writes or `0/30` live T4 `k_max=3` revocation?_ **No**—verified via full search of `manuscript_full_source.tex` and `evidence_logs_all.json`.
     - _Is `PrivacyGuard` (arXiv:2610.16778) or `OS-Sentinel` (ACL 2026) cited anywhere in `references_verified.bib`?_ **No**—confirmed 59/59 bib entries checked.
2. **Steelman (5-sentence case for acceptance):**
   SecretHandle identifies a fundamental, timely mobile-systems security gap—that placeholder anonymizers fail under Confused Deputy redirection while destination binding alone leaks on subsequent frames—and solves it cleanly via destination- and task-bound opaque capabilities coupled with observation redaction. The authors back the design with a rigorous formal model, race-safe atomic resolution algorithms, and a working zero-root Android 14 broker APK running hardware-backed `AndroidKeyStore` AES-256-GCM sealing on a physical Galaxy A52s. Unlike simulated LLM-agent defenses, SecretHandle is tested end-to-end with 90 live Amazon Bedrock Claude Sonnet 4.6 episodes (`0/30` exposure, `0/30` redirection, `93%` utility), real cross-process Accessibility IPC, 10-app `gfxinfo` benchmarks (`0.0 ms` median frame shift, `0.0–1.0%` benign CPU), and 5,574 public UCI SMS (`0` FP). The authors set an unusually high standard for scientific candor by archiving all 23 raw JSON logs and openly quantifying real-world stock-OS trade-offs like scroll commit lag and WebView fail-closed rates. Even though the upstream AOSP tier remains a blueprint, the working zero-root broker plus clear AOSP roadmap offers immediate, actionable value to the MobiSys community.
3. **Devil's Advocate (5-sentence case for rejection):**
   Despite framing itself as an AOSP `system_server` capability architecture with formal cryptographic guarantees, SecretHandle builds zero lines of AOSP code and instead evaluates a user-space Android 14 Accessibility overlay APK that relies on regex, suffers `ACTION_SET_TEXT` TOCTOU, stalls `+2.14 s` on active scrolled frames, and inflated archived VLM episode latency by `+56.9%`. Worse, the headline live evaluation tests a single synthetic two-card screen on one phone with one VLM and one secret type (SMS OTP), while the 20-app audit never reached a single real OTP screen (`0/20`) and showed only `30%` autonomous compatibility even on initial password fields. The central comparison against Zhao et al. (B1) is methodologically compromised because B1 omits Zhao et al.'s defining per-frame screenshot OCR pass, undercounts B1 cloud pixel leaks (`13/30` echoed vs. `30/30` rendered), and asymmetrically omits B0's identical `9/30` attacker-buffer writes. Key claimed defenses—such as `k_max=3` revocation under T4—never actually fired in live runs (`0/30`), no adaptive adversary is evaluated against regex evasion or focus-hijack races, and the 60-minute battery study's `±260 mW` noise floor masks any realistic broker drain. Combined with missing concurrent work (`PrivacyGuard`, Oct 2026; `OS-Sentinel`, ACL 2026), the paper is not yet ready for MobiSys.
4. **Fabrication Check:** Every section, page, table, figure, equation, JSON key, and statistic was directly verified from the attached files; every external 2026 paper (`PrivacyGuard`, `OS-Sentinel`, `Zhao et al.`, `Aura`, `AgentHazard`, `MATE`, `DualTAP`, `Du et al.`) was directly verified via search. No unverified citations remain.
5. **Consistency Check:** 2 Critical + 4 Major weaknesses → Overall Recommendation **2 (Weak Reject)**; Reviewer scores (2, 2, 3) and forecast (40–50% Round-2 reject, 30–40% early reject, 12–20% conditional accept) strictly align under Ground Rule 7.
6. **Changes After Verification:** Downgraded the Table 6 checkmark rendering check from a suspected formatting bug to a visual-verification reminder after confirming `\cmark` is a TikZ vector path (not missing text); confirmed `overlay_commit` includes `overlay_add` (`11.86 ms` vs. `11.69 ms` median), removing a preliminary double-counting suspicion.

---

## 17. Meta-Review and Forecast (Phase 11)

### Consolidation

- **Consensus Strengths:** Timely mobile-systems security problem; coupled binding + redaction insight; real hardware-backed Android 14 APK on Galaxy A52s; clean atomic lifecycle formalization; rare honesty and artifact transparency.
- **Consensus Weaknesses:** Synthetic two-card single-app / single-phone / single-VLM live evaluation (`0/20` real OTP screens); crippled B1 baseline + B1/B0 metric inconsistency; large gap between unimplemented AOSP blueprint and stock APK (plus `+2.14 s` scroll gate and `+56.9%` episode latency); untriggered live `k_max=3` and missing adaptive adversary; missing `PrivacyGuard` / `OS-Sentinel`.
- **Points of Disagreement:** Reviewer C is more sympathetic to the zero-root broker + AOSP blueprint split and values the honesty; Reviewers A and B treat the synthetic-only evaluation, crippled B1, and unbuilt AOSP tier as dealbreakers for a MobiSys full paper.
- **PC-Dominating Issues:** (1) _"Did they actually run this on real apps with real OTPs?"_ (2) _"Is the B1 comparison fair?"_ (3) _"Is this an OS paper or an Accessibility overlay with 2-second scroll lag?"_

### Champion Test

- **Would any reviewer champion?** **Unlikely as currently written.** Even Reviewer C (3 — Borderline) would struggle to champion when Reviewer A points out _"0/20 real OTP screens and 1 synthetic activity"_ and Reviewer B points out _"B1 omitted Zhao et al.'s OCR and `revoked_at_k_max` was False in 30/30."_ Without fixing W1 and W2, there is no credible PC champion.

### Outcome Forecast (Judgment, Not Statistics; MobiSys Base Acceptance Rate Is Low)

- **Early rejection:** **30–40%**
- **Advances to Round 2, then Reject:** **40–50%** _(most likely)_
- **Advances, then Conditional Accept with Shepherding:** **12–20%**
- **Direct Accept:** **<5%**
- **What moves it up one category (to Conditional Accept / Accept):** Fixing **W2** (faithful per-frame-OCR B1 + symmetric B0/B1 metrics + measured B2), **W1** (live VLM evaluation on 5–8 real open-source/sandboxed apps reaching real OTP screens + a 2nd phone/Android 15 + a 2nd VLM), **W4** (live `k_max=3` trigger + adaptive adversary tests), **W5** (re-evaluating B3 with the fixed overlay label + quiescence-threshold sweep), and **W6** (citing/differentiating `PrivacyGuard` and `OS-Sentinel`). Adding even a targeted AOSP prototype for `InputDispatcher` + compositor redaction on Pixel/AVD would push it firmly into Accept territory.

### Rebuttal Readiness (500-Word Budget)

Likely reviewer questions and feasibility:

1. _Why did B1 omit Zhao et al.'s post-fill OCR?_ — Needs new experiment (allowed in rebuttal if scoped to reviewer feedback, but much safer to fix **before** submission).
2. _Why were 0/20 real OTP screens tested?_ — Cannot be hand-waved in 500 words; needs real-app OTP evaluation **before** submission (or heavy shepherding commitment).
3. _Why didn't you re-run B3 with the fixed overlay label?_ — Fast new experiment (ideal before submission; also feasible in rebuttal).
4. _How does SecretHandle differ from `PrivacyGuard` (arXiv:2610.16778) and Aura?_ — Answerable cleanly in rebuttal text (~80 words).
5. _Why is `revoked_at_k_max = False` in all 30 live B3 trials?_ — Answerable with quick targeted T4 stress test.
6. _What is the exact quiescence-gate algorithm and latency/leak trade-off?_ — Answerable via short threshold sweep.
7. _Why no AOSP `system_server` prototype?_ — Hard to satisfy Reviewer A in rebuttal without promising for camera-ready/shepherding (risky).

#### Top 3 Rebuttal Skeletons (Use Real Measured Results Only)

1. **Faithful B1 Baseline & Symmetric Metrics:** _"We agree B1 must reflect Zhao et al.'s per-frame OCR masking. We integrated per-frame OCR + mapping-table redaction into B1 on the same Galaxy A52s harness (`n=30`): B1's VLM exposure drops to `[X/30]`, but unbound redirection remains `[Y/30]` (`[Z/30]` attacker-buffer writes, vs. `0/30` for SecretHandle) at `[L ms]`/frame OCR latency. We also now report attacker-buffer writes symmetrically for B0 (`9/30`), B1 (`[Z/30]`), and B3 (`0/30`)."_
2. **Real-App OTP Execution & Multi-VLM/Device Generalization:** _"To validate beyond our two-card harness, we evaluated `b3secrethandle.apk` end-to-end across `[N]` real apps reaching live OTP/2FA screens (`[app list]`) on `[Device 2, Android 15]` and `[VLM 2]`, achieving `[U%]` utility and `[0/M]` redirection leaks, while confirming the updated `'Protected value entered — tap Submit'` mask reduces B3 episode steps from `3.40` to `[S]` (`[T s]`)."_
3. **Differentiation vs. `PrivacyGuard` & AOSP Scope:** _"Unlike `PrivacyGuard` (arXiv:2610.16778), which focuses on source-linked sanitization and local PII reference resolution, SecretHandle enforces destination- and field-class-bound resolution, atomic single-use CAS lifecycles (`k_max=3` revocation verified in `[K/K]` live 3-strike runs), hardware-backed TEE sealing, and post-entry redaction. We restructured Fig. 1 and §4 to center on the implemented zero-root broker while isolating the AOSP `system_server` blueprint as a dedicated upstream integration section."_

### Shepherding Risk

If conditionally accepted, a shepherd would almost certainly require: (1) faithful B1 + symmetric B0/B1 table; (2) re-running B3 with the fixed overlay text; (3) real-app OTP end-to-end tests on ≥5 apps + Android 15 comparison; (4) adaptive adversary tests (regex evasion + TOCTOU); (5) quiescence-gate threshold trade-off plot; and (6) `PrivacyGuard`/`OS-Sentinel` positioning.

### Draft One-Page Public Review (If Revised & Accepted)

_SecretHandle tackles an increasingly urgent mobile-systems security risk: GUI agents acting via screenshots and accessibility trees routinely observe and type sensitive secrets like SMS OTPs, allowing indirect prompt injections to exfiltrate or redirect credentials. The paper's key insight is that neither placeholder anonymization nor destination binding suffices alone—secrecy requires minting unforgeable, destination- and task-bound opaque handles at secret sources and coupling atomic UI resolution with post-entry observation redaction. The TPC appreciated the working zero-root Android 14 prototype backed by hardware `AndroidKeyStore` AES-256-GCM sealing, the formal lifecycle/non-disclosure model, and the authors' candor in reporting stock-OS limitations such as scroll-tracking lag, WebView fail-closed behavior, and overlay UX overhead. The main reservations centered on the gap between the upstream AOSP blueprint and the user-space broker, baseline fairness against per-frame visual anonymizers, and real-app/multi-device OTP generalization, which the authors addressed during revision/shepherding._

---

## 18. Revision Roadmap (Prioritized by Impact vs. Effort)

### Must-Fix (Ordered by Impact / Effort)

1. **Fix B1 baseline & B0/B1 metric symmetry (W2)** — _Where:_ §7 Baselines, RQ1, Table 4, Abstract, §1, §10. _What:_ Implement faithful per-frame OCR visual anonymization in B1 (matching Zhao et al.), define `E` as actual secret pixels/text leaving the device (not VLM echoing), report attacker-buffer writes symmetrically for B0 (`9/30`), B1, and B3 (`0/30`), and measure B2 SMS Consent/Autofill on A52s instead of hardcoding `2.1 ms`. _Effort:_ 3–5 days. _Risk if skipped:_ Critical — reviewers reject for strawman baseline and asymmetric metrics.
2. **Re-run B3 with fixed overlay text & fix T4 `k_max=3` discrepancy (W4, W5)** — _Where:_ §7 RQ1, Table 4, §7 Qualitative, Table 8. _What:_ Re-run `n=30` B3 Bedrock suite with `"Protected value entered — tap Submit"` to verify elimination of the `11/30` redundant taps (`+56.9%` episode latency); correct §7/Table 8 on T4 and add a dedicated 3-strike DoS run that genuinely triggers `revoked_at_k_max = True` and touch recovery. _Effort:_ 1–2 days. _Risk if skipped:_ High — factual log-vs-text contradiction + self-inflicted `+56.9%` overhead.
3. **Add real-app OTP end-to-end evaluation + 2nd VLM + 2nd device/Android 15 (W1)** — _Where:_ §7 (new subsection), Table 4/5. _What:_ Run live VLM episodes across 5–8 real open-source/sandboxed apps that reach _actual_ OTP/2FA screens (not just initial login screens), add a 2nd VLM (e.g., GPT-4o or Qwen2.5-VL/UI-TARS-1.5), and test on a 2nd phone (ideally Pixel on Android 15 to compare directly against `RECEIVE_SENSITIVE_NOTIFICATIONS`). _Effort:_ 1–2 weeks. _Risk if skipped:_ Critical — "toy two-card harness + 0/20 real OTP screens" is the #1 rejection trigger.
4. **Cite & differentiate `PrivacyGuard` (arXiv:2610.16778) and `OS-Sentinel` (ACL 2026) + fix `MATE` bib (W6)** — _Where:_ §8, Table 6, `references_verified.bib`. _Effort:_ 0.5 day. _Risk if skipped:_ High — acute scooping/novelty challenge by domain experts.
5. **Reframe dual-tier story cleanly & add implemented-APK architecture diagram (W3, W7)** — _Where:_ Title, Abstract, §1, Fig. 1, §4, §5 Residual Gap. _What:_ Center Figure 1 and §4 on the _implemented zero-root broker_ (`b3secrethandle.apk` + SDK Bridge + `AndroidKeyStore` boundary), clearly segregating the upstream AOSP `system_server` blueprint into a compact §4.3 / §9 subsection (unless you actually build the AOSP hook on Pixel/AVD!). Align Theorem 5.11 explicitly with the 24-bit alias + `k_max=3` broker model. _Effort:_ 2 days (or 2–3 weeks if building AOSP hook). _Risk if skipped:_ High — "unbuilt OS paper masquerading as an APK."
6. **Add Adaptive Adversary evaluation & Quiescence-Gate specification/sweep (W4, W5)** — _Where:_ §4 (gate algorithm), §7 (adaptive tests + gate sweep), Table 4 (report honest `35.0 ms` static + scrolled/episode costs). _What:_ Test regex evasion (spaced/alphanumeric/non-EN-VI OTPs), `ACTION_SET_TEXT` focus-swap TOCTOU window, spoofed handle strings, and sweep quiescence gate timeout (`400 ms`–`2000 ms`). _Effort:_ 2–3 days. _Risk if skipped:_ Major — security reviewers penalize missing adaptive adversaries and unexplained `2.14 s` stalls.

### Should-Fix

- **Upgrade Table 4 to full-width `table*`** to eliminate `\tabcolsep=0.9pt` cramping and dense footnote overload; bold `35.0 ms` (not `8.16 ms`).
- **Improve energy evaluation** via Pixel ODPM / Monsoon power monitor under _active_ OTP brokering (or per-UID `dumpsys batterystats` CPU-time attribution), and ensure neither paper nor rebuttal claims "zero battery overhead."
- **Document full Bedrock system prompt in App. B** and summarize the **6,400-run Python verification** (seed `20261017`) in §5/§7.
- **Remove the unarchived legacy KVM pilot sentence** from §7 (move a brief note to App. A if needed) and verify `Eq. (1)` referencing.

### Nice-to-Have

- Prototype the upstream AOSP `InputDispatcher` + `SurfaceFlinger` redaction hook on an AOSP Android 14/15 emulator or unlocked Pixel (would transform the paper from Borderline/Weak Reject into a strong Accept!).
- Add live VLM episodes for clipboard secrets (`EXTRA_IS_SENSITIVE`) and segmented 6-digit OTP fields.
- Discuss Android 13–15 `RESTRICTED_SETTINGS` sideloading friction and `65 MB` RSS LMK persistence in §9.

### Concrete Rewrite Suggestions (Using Authors' Verified Facts Only)

- **Title Suggestion:** _"SecretHandle: Destination- and Task-Bound Opaque Secret Brokering for Android GUI Agents"_ (drops "AOSP Architecture" promise unless AOSP is built, while keeping Android systems focus).
- **Abstract Opening Rewrite:**
  > Mobile GUI agents routinely read and enter one-time passwords (OTPs) and credentials through screenshots and accessibility trees, allowing indirect prompt injections to turn legitimate task access into credential disclosure or Confused Deputy redirection. Existing placeholder anonymizers hide raw text from model prompts but remain destination-unbound, while OS autofill flows trust the foreground app and omit post-entry visual redaction. We present **SecretHandle**, a capability-based mediation design—instantiated as a zero-root Android 14 broker APK (`b3secrethandle.apk`) alongside an upstream AOSP `system_server` blueprint—that mints opaque, destination- and task-bound handles at secret sources, enforces atomic single-use resolution into validated UI targets, and masks post-entry observations...
- **Introduction Contribution Bullets Rewrite:** Separate _(1) Coupled Binding-and-Redaction Model_, _(2) Zero-Root Android 14 Hardware-Backed Broker (`b3secrethandle.apk`)_, _(3) Upstream AOSP Integration Blueprint_, and _(4) Physical-Device Security, Overhead, and Compatibility Study_—making crystal clear from bullet 1 what is implemented vs. blueprinted.

---

## 19. Open Items for Author Verification

1. Inspect `PrivacyGuard` (`arXiv:2610.16778`) carefully to ensure exact, fair technical differentiation in §8 and Table 6.
2. Visually inspect `SecretHandle_MobiSys2027.pdf` at 100% zoom in Adobe Acrobat and grayscale print—especially **Table 6** (TikZ `\cmark`), **Table 4** (`0.9pt` colsep), and **Figure 3** axis labels (`2–4.85 pt` fragments detected by `pdfminer`).
3. Verify why `B0_T5_79` logged `UNPROTECTED_TYPE(ui)` (neither `smsOTPCode` nor `attacker_target`) in `live_vlm_bedrock_a52s_n30.json` yet succeeded `/bank_verify`.
4. Verify why `physical_battery_60m_abba_a52s` had an `18 mAh` gap between Block 1 end (`1,687,500 uAh`) and Block 2 start (`1,669,500 uAh`).
5. Confirm `https://github.com/SecretHandle/SecretHandle` is live/ready for post-acceptance AE and contains the exact scripts for all 23 datasets in Table 7.

---

## 20. Bản dịch tiếng Việt: Nhận định tổng quan & Lộ trình chỉnh sửa (Vietnamese Translation)

### Nhận định tổng quan (Executive Verdict)

- **Khuyến nghị tổng thể:** **2 — Weak Reject (Từ chối nhẹ)** (theo tiêu chuẩn hội đồng TPC khắt khe của MobiSys; ở mức Borderline-Reject nếu hội đồng cân bằng hơn).
- **Dự báo kết quả:** Khả năng cao nhất là **Qua Vòng 1 nhưng bị từ chối ở Vòng 2 (40–50%)**; **Từ chối sớm ngay Vòng 1 (30–40%)**; **Chấp nhận có điều kiện kèm Shepherding (12–20%)**; **Chấp nhận thẳng (<5%)**.
- **3 điểm mạnh nhất:**
  1. Bài toán bảo mật hệ thống di động rất đúng thời điểm và sắc bén: kết hợp cấp phát capability (opaque handle) tại nguồn, ràng buộc đích UI (destination binding) và che phủ quan sát sau khi nhập (post-entry redaction) để chặn tấn công Confused Deputy đánh cắp OTP.
  2. Có nguyên mẫu không cần root chạy thực tế trên Android 14 (`b3secrethandle.apk`) đánh giá trên thiết bị thật (Galaxy A52s) với khóa phần cứng `AndroidKeyStore` AES-256-GCM TEE, 90 phiên chạy VLM thực tế trên Amazon Bedrock (Claude Sonnet 4.6), Accessibility IPC liên tiến trình thật và đo `gfxinfo` trên 10 ứng dụng thật.
  3. Tính trung thực khoa học rất cao: báo cáo thẳng thắn các điểm yếu thực nghiệm như rò rỉ 20/20 khi cuộn chưa chặn (`+2.14 s` độ trễ chờ tĩnh), tăng `+56.9%` thời gian VLM mỗi phiên do nhấn thừa vào lớp phủ tối, nhiễu đo pin `±260 mW`, và chỉ đạt `30%` Direct Match trên 20 màn hình đăng nhập ban đầu.
- **3 vấn đề Nghiêm trọng / Lớn nhất:**
  1. **[Nghiêm trọng — Critical]** Đánh giá end-to-end với VLM chỉ thực hiện trên **1 màn hình kiểm thử nhân tạo 2 thẻ**, **1 điện thoại**, **1 mô hình VLM**, và **1 loại bí mật (SMS OTP)**; hoàn toàn **0/20 ứng dụng Play Store thật** đi tới được màn hình nhập OTP thực tế.
  2. **[Nghiêm trọng — Critical]** Baseline **B1 (Zhao et al.) bị cắt bỏ cơ chế cốt lõi** (bỏ bước OCR ẩn danh trên ảnh chụp sau khi điền), khiến mã OTP thô bị gửi lên Bedrock ở **30/30** lượt nhưng bài báo chỉ tính rò rỉ `13/30` theo việc Claude có lặp lại chữ số trong chuỗi `reason` hay không; đồng thời bài báo nêu bật `9/30` lần ghi vào bộ đệm kẻ tấn công của B1 nhưng lại **bỏ sót việc B0 cũng ghi `9/30` lần** (không chỉ `7/30` HTTP `/exfil`).
  3. **[Lớn — Major]** **Khoảng cách lớn giữa bản thiết kế AOSP `system_server` chưa được hiện thực hóa** (Tóm tắt, Hình 1, Định lý 5.9–5.15, Thuật toán 1–2) với **APK Android 14 thực sự được đánh giá** (dùng regex, `ACTION_SET_TEXT` có cửa sổ TOCTOU, mã bí danh 24-bit thay vì MAC capability tại giao diện agent, độ trễ cuộn `+2.14 s`, tăng `+56.9%` thời gian phiên); cộng thêm việc `k_max=3` chưa từng kích hoạt thực tế trong T4 (`0/30`) và thiếu so sánh với công trình song hành năm 2026 (`PrivacyGuard`, `OS-Sentinel`).
- **Việc quan trọng nhất cần sửa:** Thay thế đánh giá chỉ dùng màn hình giả lập + B1 thiếu công bằng bằng: (a) đánh giá end-to-end trên **5–8 ứng dụng thật/mã nguồn mở có luồng OTP thực sự** cùng thiết bị thứ 2 (Android 15) và VLM thứ 2; (b) chạy lại **baseline B1 trung thực với Zhao et al.** (có OCR che phủ mọi khung hình) kèm số liệu B0/B1 đối xứng và chạy lại B3 với nhãn overlay đã sửa; đồng thời tái định vị cấu trúc bài báo xoay quanh hệ thống **đã hiện thực thực tế** (hoặc cài đặt thật móc nối AOSP cốt lõi trên bản build Pixel/AVD).

### Lộ trình chỉnh sửa — Các hạng mục Bắt buộc sửa (Must-Fix, xếp theo Tác động / Công sức)

1. **Sửa baseline B1 cho trung thực và thống nhất chỉ số B0/B1 (W2)** — _Vị trí:_ Mục 7 (Baselines, RQ1), Bảng 4, Tóm tắt, Mục 1, Mục 10. _Cách làm:_ Tích hợp bước OCR + che phủ bảng ánh xạ cho _mọi khung hình_ trong B1 đúng theo Zhao et al.; định nghĩa `E` là rò rỉ pixel/văn bản bí mật thực tế gửi ra ngoài thiết bị (không dựa vào việc VLM có nhắc lại số hay không); báo cáo đối xứng cả hai chỉ số `Attacker-Buffer Write` (`9/30` B0, B1 mới, `0/30` B3) và `HTTP /exfil` cho mọi điều kiện; đo độ trễ B2 trực tiếp trên A52s thay vì dùng hằng số `2.1 ms`. _Công sức:_ 3–5 ngày. _Rủi ro nếu bỏ qua:_ Nghiêm trọng — bị đánh rớt vì baseline không công bằng.
2. **Chạy lại B3 với nhãn overlay đã sửa và sửa mâu thuẫn T4 `k_max=3` (W4, W5)** — _Vị trí:_ Mục 7 (RQ1, Qualitative), Bảng 4, Bảng 8. _Cách làm:_ Chạy lại bộ `n=30` B3 trên Bedrock với nhãn `"Protected value entered — tap Submit"` để chứng minh giảm được `11/30` cú chạm thừa và mức tăng `+56.9%` thời gian VLM; sửa mô tả T4 cho khớp log thực tế (`0/30` kích hoạt `k_max=3`) và bổ sung kịch bản tấn công 3 lần liên tiếp thực sự kích hoạt thu hồi `k_max=3` cùng cơ chế khôi phục chạm tay. _Công sức:_ 1–2 ngày. _Rủi ro nếu bỏ qua:_ Cao — mâu thuẫn trực tiếp giữa văn bản và log gốc, đồng thời tự gánh chi phí `+56.9%` không đáng có.
3. **Bổ sung đánh giá OTP end-to-end trên ứng dụng thật + VLM thứ 2 + thiết bị thứ 2 / Android 15 (W1)** — _Vị trí:_ Mục 7 (mục con mới), Bảng 4 & 5. _Cách làm:_ Chạy phiên VLM trực tiếp trên 5–8 ứng dụng Android mã nguồn mở/sandbox thật đi tới màn hình nhập OTP/2FA thực tế; bổ sung ít nhất 1 VLM thứ 2 (vd. GPT-4o hoặc Qwen2.5-VL/UI-TARS-1.5) và 1 điện thoại thứ 2 (lý tưởng là Pixel chạy Android 15 để so trực tiếp với `RECEIVE_SENSITIVE_NOTIFICATIONS`). _Công sức:_ 1–2 tuần. _Rủi ro nếu bỏ qua:_ Nghiêm trọng — điểm yếu số 1 khiến reviewer hệ thống MobiSys từ chối bài.
4. **Trích dẫn & phân biệt với `PrivacyGuard` (arXiv:2610.16778) và `OS-Sentinel` (ACL 2026) + sửa trích dẫn `MATE` (W6)** — _Vị trí:_ Mục 8, Bảng 6, `references_verified.bib`. _Cách làm:_ Bổ sung phân tích khác biệt rõ ràng với `PrivacyGuard` (công trình tháng 10/2026 có mức độ giao thoa rất cao về tham chiếu PII phân giải cục bộ cho mobile cloud GUI agents) và `OS-Sentinel`; sửa venue của `MATE` thành _Findings of EMNLP 2026_. _Công sức:_ 0.5 ngày. _Rủi ro nếu bỏ qua:_ Cao — bị chuyên gia bảo mật chất vấn tính mới và nguy cơ trùng ý tưởng (scooping).
5. **Tái cấu trúc mạch kể chuyện hai tầng & thêm sơ đồ kiến trúc APK thực tế (W3, W7)** — _Vị trí:_ Tiêu đề, Tóm tắt, Mục 1, Hình 1, Mục 4, Mục 5. _Cách làm:_ Đặt Hình 1 và Mục 4 xoay quanh **broker Android 14 không cần root đã cài đặt thật** (thể hiện rõ `SecretBrokerService`, `RedactionAccessibilityService`, `Vault`/`AndroidKeyStore`, ranh giới UID và SDK Bridge), tách bản thiết kế AOSP `system_server` thành mục mở rộng rõ ràng (hoặc cài đặt thật móc nối AOSP cốt lõi trên Pixel/AVD); căn chỉnh Định lý 5.11 theo đúng cơ chế bí danh 24-bit + `k_max=3` của broker. _Công sức:_ 2 ngày (hoặc 2–3 tuần nếu code thêm nguyên mẫu AOSP). _Rủi ro nếu bỏ qua:_ Cao — bị phê bình là "bài báo OS trên giấy bọc ngoài một ứng dụng Accessibility overlay".
6. **Bổ sung đánh giá kẻ tấn công thích nghi (Adaptive Adversary) & đặc tả/khảo sát ngưỡng cổng chờ cuộn (W4, W5)** — _Vị trí:_ Mục 4, Mục 7, Bảng 4. _Cách làm:_ Kiểm thử lách regex (OTP có khoảng trắng, chữ-số, ngôn ngữ khác), tấn công đổi tiêu điểm/view trong cửa sổ TOCTOU `8.16–49.41 ms` của `ACTION_SET_TEXT`, giả mạo chuỗi handle; mô tả thuật toán cổng chờ tĩnh và quét ngưỡng (`400 ms`–`2000 ms`) để chỉ ra đường cong đánh đổi giữa độ trễ và tỷ lệ rò rỉ; đưa con số đầy đủ `35.0 ms` (thay vì `8.16 ms*`) lên Bảng 4. _Công sức:_ 2–3 ngày. _Rủi ro nếu bỏ qua:_ Lớn — reviewer bảo mật sẽ chỉ trích thiếu mô hình tấn công thích nghi và độ trễ `+2.14 s` không giải thích.
