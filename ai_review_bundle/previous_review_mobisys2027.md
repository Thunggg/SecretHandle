# ACM MobiSys 2027 Pre-Submission Review: SecretHandle

## 1. Header

- **Paper Title:** SecretHandle: OS-Minted, Destination- and Task-Bound Opaque Secrets for Android Mobile AI Agents
- **Review Date:** December 3, 2026 (~39 hours remaining until the December 4, 2026 23:59 AoE submission deadline)
- **Mode:** Mode A (Full pre-submission review)
- **Track:** Regular full paper (Single-blind, 6 authors declared)
- **Review Stance:** Balanced (rigorous MobiSys TPC standard)
- **Assumptions Made:**
  - Abstract registration was completed prior to November 27, 2026 23:59 AoE with a matching title and $\ge 100$-word abstract.
  - All 6 authors listed on Page 1 are final and will not change after submission.
  - The attached `SecretHandle_MobiSys2027.pdf`, `manuscript_full_source.tex`, `references_verified.bib`, and `evidence_logs_all.json` represent the exact submission candidate.
- **Review Limitations:**
  - **No binary PDF tooling executed:** Page dimensions, exact font embedding, and exact line counts per column were verified from `manuscript_full_source.tex` and visual inspection of the rendered PDF pages rather than `pdfinfo`/`pdffonts`/`pdfplumber` scripts.
  - **Code not executed:** The GitHub repository (`https://github.com/SecretHandle/SecretHandle`) was not cloned or run; verification of experimental numbers is based on `evidence_logs_all.json` and the manuscript text.
  - **Decommissioned EC2 logs:** Raw logs for the live Mobile-Agent v3.5 (Claude 3.5 Sonnet) runs, B1 latency, emulator UI dispatch (`4.18 ms`), PSS (`28.7 MB`), and simulated-unplug `batterystats` (`<0.12 mJ`) are not present in `evidence_logs_all.json` (Appendix A notes they are reported in aggregate from a decommissioned EC2 instance), so those specific figures could not be independently recomputed.

---

## 2. Executive Verdict

- **Overall Recommendation:** **3 — Borderline** (leaning Weak Reject without pre-submission framing/visual fixes; viable for Conditional Accept with Shepherding if sharpened).
- **Outcome Forecast:** Likely **advances past early rejection** (~65–75%), then faces a **tough second-round / PC debate** (~40–50% Reject after rebuttal, ~25–35% Conditional Accept with Shepherding, ~5–10% Straight Accept, ~15–20% Early Reject).
- **Top 3 Strengths:** (1) Timely, mobile-native problem with a crisp security primitive (OS-minted, destination- and task-bound opaque handles); (2) Clean formalization (Section 5, Algorithms 1–2) paired with honest stock-OS vs. AOSP scoping (Table 3); (3) Substantial physical-device measurements on Galaxy A52s (cross-process IPC, TEE HMAC, scroll lag, 20-app audit, 10-app frame latency).
- **Top 3 Critical/Major Problems:** (1) **Design–implementation gap**: the paper pitches an AOSP `system_server` reference monitor, but only implements a stock-OS user-space APK with regex minting (24% FPR) and overlay redaction (366 ms median scroll lag); (2) **Evaluation realism & missing raw VLM logs**: end-to-end security is tested only on synthetic apps, 70% of real Play apps require human touch gates (45%) or fail closed on WebViews (25%), and live VLM logs are absent from the artifact JSON; (3) **Figure 1 clipping & headline metric inflation**: Figure 1 is visibly clipped at the top on Page 5, and the Abstract/Conclusion lead with emulator in-process microseconds (`5.42 µs` / `0.18 µs`) while hiding A52s warmup/regression anomalies (`Gallery` +9 ms p95) and weak 7.5-min battery methodology.
- **Single Most Important Thing to Fix Before Tomorrow's Deadline:** Fix the clipped **Figure 1** on Page 5 and recalibrate the **Abstract, Introduction, and Table 4** so claims match the actual stock-OS prototype and physical A52s cross-process measurements without overclaiming detector-free minting or zero-overhead battery/frame results.

---

## 3. Compliance and Format Checklist

| Item | CFP Requirement | Measured / Observed Value | Status | Method | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| File format & US Letter | PDF only, 8.5 x 11 in, Adobe Acrobat compatible, fonts embedded | PDF (16 pages), `\documentclass[sigconf,10pt]{acmart}` | **Not verified** (PDF metadata) / **OK** (LaTeX) | Estimated | `manuscript_full_source.tex` L4; PDF pp. 1–16 |
| Page numbers visible | Numbered pages required | Pages 1–16 numbered at bottom center (`printfolios=true`) | **OK** | Estimated | PDF pp. 1–16; `.tex` L51 |
| Main content $\le 12$ pages | $\le 12$ pages incl. figures & tables; Refs & Appendix unlimited | Main content + Acks ends at bottom of **Page 12**; Refs start Page 13 (`\clearpage`); App. A–C pp. 14–16 | **OK** | Estimated | PDF pp. 12–16; `.tex` L584 |
| Essential content not in Appendix | Reviewers not required to read Appendix | Table 7 (attack templates) and Table 8 (20-app audit) are in App. B–C, but summarized in Sec. 7 & Table 5 | **OK** | Estimated | PDF pp. 10–11, 15–16 |
| Font size & layout | $\ge 10$ pt body, double-column, 9.25 x 3.33 in, 0.33 in gutter, $\le 55$ lines/col | Stock `acmart` `sigconf,10pt` (~50–52 lines/col) | **OK** (verify line count via `pdftotext`) | Estimated | `.tex` L4; PDF pp. 1–12 |
| Template-tampering screen | No margin/spacing squeezing | No negative `\vspace` or margin hacks. `\footnotesize` in Tables 1, 2, 3, 4, 6, 7; `\scriptsize` in Tables 5 & 8 (`\arraystretch{0.95}` in Table 8) | **WARN** (cosmetic) | Measured (`.tex`) | `.tex` L450, L544, L678 |
| Legibility & figures | Readable at 100% zoom, not clipped/blurry | **Figure 1 (Page 5) is clipped at the top** (top half of "Injected content" orange diamond cut off). Fig. 2 is legible. | **FAIL** | Estimated (visual) | PDF p. 5 (Fig. 1) |
| Front matter & Single-blind | Title, 6 authors, affiliations, emails, CCS, keywords, $\ge 100$-word abstract | All present; abstract ~215 words; 6 authors with emails & affiliations | **OK** | Measured (`.tex`) | PDF p. 1; `.tex` L59–144 |
| LLM disclosure & no hidden text | Disclose LLM-generated text; proofreading exempt; no hidden reviewer prompts | Disclosed in Sec. 9 (proofreading only); no hidden/white text in `.tex` | **OK** | Measured (`.tex`) | PDF p. 12; `.tex` L572 |
| Ethics / IRB | Required if human subjects or non-public human data | Synthetic canaries & open benchmarks only; stated in Sec. 9 & App. A | **OK** | Estimated | PDF p. 12, p. 15 |
| Prior publication / overlap | No concurrent submission; no un-published workshop overlap | Author states No arXiv/prior workshop/prior rejection | **OK** | Author-declared | Author context |
| Scope fit | Genuine mobile/wireless systems contribution | Strong fit: Android OS security, mobile AI agents, Accessibility/Binder/KeyStore | **OK** | Estimated | Sec. 1, 4, 6, 7 |

### Exact Fixes Needed for Compliance
1. **Fix Figure 1 clipping (Mandatory):** On Page 5, the `Injected content` node at `(13.2, 6.3)` is partially clipped at the top boundary of the TikZ picture/bounding box. Add explicit padding (e.g., `inner ysep` or an invisible bounding coordinate at `(13.2, 7.1)`) and recompile to verify the full diamond and text are visible.
2. **Run local PDF verification before upload:** Execute `pdfinfo SecretHandle_MobiSys2027.pdf` (confirm `Page size: 612 x 792 pts`), `pdffonts SecretHandle_MobiSys2027.pdf` (confirm all fonts `emb: yes`), and open in Adobe Acrobat. Also verify on the HotCRP format checker.
3. **Check Table 6 symbol rendering:** In the rendered PDF (Page 12), verify that `\pmark` (`\circ`) and `\cmark` render crisply in grayscale and are not dropped by the PDF viewer/font subsetter (the text extraction showed blank cells for `\pmark` in Table 6, though vector graphics may be present).

---

## 4. Submission Logistics Checklist

- [ ] **HotCRP Portal:** Upload final PDF at `https://mobisys27.hotcrp.com/` before **Dec 4, 2026 23:59 AoE** (no extensions).
- [ ] **Title & Abstract Consistency:** Confirm HotCRP title and abstract match the PDF and correspond reasonably to the Nov 27 registration.
- [ ] **Final Author List:** Verify all 6 authors (Nguyen Tien Thuan, Tran Phat Tai, Son Ha, Chi Thanh Pham, Phat T. Tran-Truong, Xuan-Bach Le) and affiliations are locked in HotCRP (cannot change after deadline).
- [ ] **Conflicts of Interest (COI):** *Author to confirm* — Mark every PC member/chair with a COI (same org in last 24m / next 12m, co-author/grant collaborator in last 24m / next 12m, advisor/advisee ever, same group/advisor in last 48m, exposure to authorship, family/personal). Do not over-mark.
- [ ] **Policy Checkboxes:** Confirm Ethics/IRB checkbox ("no human subjects"), LLM disclosure consistency (proofreading only), and Regular Track (not Emerging Ideas).
- [ ] **Post-Acceptance Planning:** Note mandatory non-student in-person registration in Ho Chi Minh City (June 21–25, 2027), ACM Open / subsidized 2027 APC ($500 ACM/SIG member, $750 non-member if not covered by ACM Open), and optional post-acceptance artifact evaluation.

---

## 5. First-Round Survivability

**Verdict: Likely to advance to Round 2 (65–75% probability), with a moderate risk of early rejection if Reviewer 1 is a strict AOSP systems skeptic.**

- **Why it survives Round 1:** Pages 1–2 are exceptionally well-structured for a first-round skim. The running example (banking OTP forwarded via injected prompt) is immediately intuitive, the "Why mobile" paragraph cleanly justifies MobiSys fit, the research question is sharp, and the headline quantitative results ($0/30$ exposure vs. $29/30$, $0/30$ redirection vs. $30/30$, physical Galaxy A52s measurements) signal a complete systems effort rather than a position paper.
- **Early-rejection risk factor:** A skeptical first-round reviewer who jumps from Page 2 to Table 3 (Page 8) and Table 4 (Page 9) may react negatively to discovering that (a) no AOSP `system_server` code was actually built—only a stock-OS Accessibility/Notification APK, and (b) Figure 1 is clipped. Fixing Figure 1 and being upfront in the Abstract/Intro about the stock-OS prototype scope will significantly improve first-round impressions.

---

## 6. Summary and Claim-Evidence Table

**Neutral Summary:**
Mobile GUI agents observe on-screen secrets (OTPs, credentials, payment identifiers) via screenshots and accessibility trees, enabling indirect prompt injections to exfiltrate or redirect those secrets. The authors propose **SecretHandle**, an Android architecture that mints unforgeable, opaque capability handles at authoritative OS sources before raw values reach untrusted agents. Each handle cryptographically binds a secret type, task ID, destination predicate (package, origin, field class), and typed lifecycle (single-use + TTL, task-scoped, or confirm-per-use). Agents invoke `ENTER(handle)` on a UI node; a trusted resolver authenticates the handle, validates the target and task, atomically reserves the use budget, injects the secret, and redacts subsequent agent observations. The paper formalizes destination confinement, unforgeability, single-use linearizability, and agent-view non-disclosure under explicit reference-monitor assumptions. Because upstream AOSP hooks are unavailable on stock devices, the authors implement a stock Android 14 broker APK (`b3secrethandle.apk`) using `NotificationListenerService`, `AccessibilityService` overlays, and an isolated Java vault. Evaluated on Android 14 (KVM emulation with Mobile-Agent v3.5/Claude 3.5 Sonnet and AutoDroid/GPT-4o, plus Samsung Galaxy A52s microbenchmarks), SecretHandle achieves 0/30 exposure and 0/30 redirection with 0.80 autonomous (1.00 touch-assisted) utility under attack, sub-millisecond in-process mediation (8.06 ms cross-process `ACTION_SET_TEXT` on A52s), and low scrolling overhead across 10 apps.

| Claim (Location) | Where Supported | Strength | Gap / Caveat |
| :--- | :--- | :--- | :--- |
| Eliminates secret exposure: 0/30 vs. 29/30 unprotected (Abs, §1, §7) | §7 (Table 4), `benchmark_autodroid_diversity` (AutoDroid 0/30 vs. 30/30) | **Partial** | AutoDroid logs verified in JSON; live Mobile-Agent v3.5 (29/30 vs. 0/30) raw logs missing (decommissioned EC2). Tested on synthetic apps only. |
| Blocks destination redirection: 0/30 vs. 30/30 for B1 & B2 (Abs, §1, §7) | §7 (Table 4), `benchmark_overhead_lifecycle_redirection` | **Partial** | Measured via deterministic `BenchmarkRunner` in `app_process`, not live end-to-end VLM runs on real apps; B2 uses SMS User Consent rather than SMS Retriever. |
| 0.80 autonomous (1.00 touch-assisted) attack utility (Abs, §1, §7) | §7 (Table 4 footnote $\S$, Qualitative Analysis) | **Partial** | 6/30 Template 4 DoS trials revoke the handle after $k_{\max}=3$ and require human touch fallback; no raw per-trial VLM trajectory log in JSON. |
| Atomic serialization: 50/50 races, 50/50 replay/expiry (Abs, §1, §7) | §7 (RQ3), `benchmark_overhead_lifecycle_redirection` & `physical_device_benchmark` | **Strong** | Verified in both KVM and A52s JSON logs (50/50 pass, 0 anomalies). |
| Low mediation overhead: 5.42 µs mint / 0.18 µs resolve; 8.06 ms A52s `ACTION_SET_TEXT`; 13.74 ms overlay commit (Abs, §7) | §7 (RQ5), `physical_device_benchmark`, `physical_cross_process_dispatch` | **Strong** (numbers) / **Partial** (framing) | Exact match to JSON, but leading with KVM in-process µs masks 49.12 ms segmented 6-digit OTP cost and 1.79–5.74 ms TEE HMAC cost. |
| Zero touch blocking (50/50) & $\Delta\text{p50}=0.0\text{ ms}$, $\Delta\text{p95}=0.0\text{ ms}$ median shift across 10 A52s apps (Abs, §1, §7) | §7 (RQ6), `rq6_benign_regression_results`, `physical_rq6_10apps_a52s` | **Partial** | Median shift is 0.0 ms, but `Gallery` p95 rose +9 ms (6→15 ms) on A52s, `Settings` p99 rose +63 ms on KVM, and `Messages` B0 (73 ms) vs. B3 (15 ms) indicates warmup asymmetry. |
| "Detector-free intersection in the upstream OS design" / "does not depend on detector recall" (§1, §2, §4) | §4, §6.1, §7 (Ablation) | **Weak** | Only true in the unbuilt AOSP vision; the evaluated Android 14 prototype relies on regex with **0.98 recall and 0.8033 precision (24% FPR)** (`sms_regex_100msg_eval`). |
| "Zero drain above noise" on battery (§7) | `physical_device_battery_unplugged_15m` | **Weak** | Only 7.5 min per phase, screen-on (~950 mW), 4.5 mAh coulomb quantization (0 uAh drop in baseline vs. 4500 uAh in active), and 2°C thermal cooling drift. |

---

## 7. Dimension Scores

*(Note: Generic 1–5 scale, not an official MobiSys 2027 rubric. 1 = fundamental problem, 3 = acceptable/unconvincing in places, 5 = excellent.)*

| Dimension | Score | One-Line Justification |
| :--- | :---: | :--- |
| 1. Scope and relevance to mobile systems | **5 / 5** | Quintessential MobiSys problem: mobile OS pipelines (SMS/notifications, Accessibility, Binder, KeyStore) for mobile AI agents. |
| 2. Novelty and insight | **4 / 5** | Clear, well-motivated shift from heuristic user-space placeholders to OS-minted, destination-bound capability handles. |
| 3. Significance and potential impact | **4 / 5** | Addresses a concrete, high-impact Confused Deputy threat in emerging mobile GUI agents. |
| 4. Technical soundness and depth | **3.5 / 5** | Solid formal model and algorithms, but task-binding bootstrap ($D_T$) from launcher prompts is underspecified and stock-OS regex/overlay gaps weaken enforcement. |
| 5. Implementation realism | **2.5 / 5** | Evaluated prototype is a user-space APK (not AOSP `system_server`), omitting Credential Manager/Wallet and relying on regex + `AccessibilityService`. |
| 6. Evaluation rigor | **3 / 5** | Good physical A52s microbenchmarks and ablations, but synthetic end-to-end apps, missing raw VLM logs, and weak 7.5-min battery methodology. |
| 7. Reproducibility and artifact readiness | **3.5 / 5** | Apache 2.0 repo with 15 archived JSON logs and clear commands, but live VLM EC2 logs are lost/aggregate-only. |
| 8. Presentation and clarity | **3.5 / 5** | Crisp prose and structure, marred by clipped Figure 1 (Page 5) and dense microbenchmark paragraphs. |
| 9. Ethics, privacy, safety | **4.5 / 5** | Clean use of synthetic canaries, static UI dumps without live accounts, local-only attack harness, and proper LLM disclosure. |
| 10. Honest limitations and discussion | **4.5 / 5** | Commendably transparent about stock-OS scroll lag (366 ms), regex FPR (24%), WebView fail-closed (25%), and JVM String GC limits. |

---

## 8. Strengths (Ranked)

1. **Crisp, Mobile-Native Security Primitive (Sec. 1, 3, 4):** Moving secret mediation from fragile screen-scraping anonymizers (Zhao et al. [54]) to OS-minted, destination- and task-bound capabilities is a compelling, genuinely mobile-systems insight that leverages Android's package identity, notification pipeline, and accessibility architecture.
2. **Rigorous Formalization with Explicit Assumptions (Sec. 5, Algorithms 1–2):** Unlike many agent-safety papers that rely on empirical heuristics, SecretHandle defines a clean transition system, explicit reference-monitor assumptions (Assumptions 5.3–5.8), and conditional theorems (Confinement, Unforgeability, Non-disclosure, Single-use Linearizability) that directly map to Algorithm 1 and Algorithm 2.
3. **Honest Stock-OS vs. AOSP Scoping & Physical Hardware Measurements (Table 3, Sec. 7, Sec. 9):** Rather than hiding stock Android 14 limitations, the authors explicitly contrast the AOSP design against `b3secrethandle.apk` (Table 3) and measure real-device costs on a physical Samsung Galaxy A52s—including cross-process `ACTION_SET_TEXT` (8.06 ms), TEE HMAC (1.79–5.74 ms), scroll commit lag (366.32 ms), regex FPR (24%), and a 20-app real-world UI audit (Table 5/8).
4. **Dual-Modality Agent Evaluation (Sec. 7):** Evaluating both a vision-only agent (Mobile-Agent v3.5 / Claude 3.5 Sonnet) and an accessibility-tree agent (AutoDroid / GPT-4o) demonstrates that the handle abstraction works across the two dominant mobile GUI agent paradigms.

---

## 9. Weaknesses (Ranked)

### W1: Design–Implementation Gap (AOSP `system_server` Vision vs. Stock-OS User-Space APK)
- **Severity:** **Major** (borderline Critical for a systems-skeptic reviewer) | **Confidence:** High
- **What & Where:** Sections 1, 3, 4, and 5 frame SecretHandle as an OS-level reference monitor in `system_server` hooking SMS/Credential Manager/Wallet and `InputDispatcher`. However, Section 6.1 (Table 3) reveals that the evaluated prototype (`b3secrethandle.apk`) is a user-space APK using `NotificationListenerService` regex extraction, `AccessibilityService` overlays, `ACTION_SET_TEXT`, and an in-memory Java `Vault` (Credential Manager and Wallet are unimplemented).
- **Why it matters for MobiSys:** MobiSys values working systems that validate the proposed architecture. The stock-OS prototype fails two core promises of the paper: (a) minting is *not* detector-free (regex has 24% FPR and misses dashed OTPs like `719-283`), and (b) redaction is *not* race-free (366.32 ms median / 646.98 ms p95 scroll commit lag on A52s).
- **Concrete Fix:** Before submission, explicitly frame the contribution in the Abstract and Introduction as *"an AOSP reference-monitor architecture, instantiated and evaluated as a deployable stock Android 14 broker prototype"*—and avoid claiming detector-free minting as an achieved property of the evaluated prototype. (Longer-term/shepherding: implement the `InputDispatcher` hook in an AOSP Cuttlefish/Pixel build.)
- **Effort:** 2–3 hours (reframing in Abstract/Intro/Sec. 4).

### W2: Real-World Compatibility & Usability Overhead (70% of Audited Apps Require Touch Gate or Fail Closed)
- **Severity:** **Major** | **Confidence:** High
- **What & Where:** Table 5 (Page 11) and Table 8 (Page 16) show that across 20 real Google Play apps on A52s, only **30% (6/20)** support autonomous Direct Match; **45% (9/20)** fall back to `Pkg+Class` + **human Touch Gate**; and **25% (5/20)** (Gmail, GitHub, Binance, SoundCloud, CocCoc) are WebViews that **fail closed**. Furthermore, `0/20` post-login `smsOTPCode` fields were actually reached.
- **Why it matters for MobiSys:** If an "autonomous" mobile AI agent requires human confirmation on 45% of apps and completely breaks on 25% of apps (including Gmail and GitHub), reviewers will question practical utility.
- **Concrete Fix:** Surface the 30% / 45% / 25% compatibility split honestly in the Introduction or Section 7 takeaway, explain *why* WebView fail-closed is a deliberate security-over-liveness choice until Chromium origin attestation is added, and clarify that `Pkg+Class` + Touch Gate still protects against cross-app exfiltration.
- **Effort:** 1–2 hours (text clarification).

### W3: Missing Raw Logs for Headline Live VLM Results & Synthetic-Only End-to-End Security
- **Severity:** **Major** | **Confidence:** High
- **What & Where:** Appendix A (Page 15) discloses that raw logs for the live Mobile-Agent v3.5 runs (`29/30` vs. `0/30`, `48.6 s`), B1 (`150 ms`), emulator UI dispatch (`4.18 ms`), PSS (`28.7 MB`), and `batterystats` (`<0.12 mJ`) are from a decommissioned EC2 instance and reported only in aggregate (absent from `evidence_logs_all.json`). Additionally, Table 4 mixes live VLM runs (Exposure, Step) with deterministic `BenchmarkRunner` in-process harnesses (Redirection, Replay).
- **Why it matters for MobiSys:** Reproducibility is a core CFP pillar. Missing raw logs for the primary headline result (`29/30` vs. `0/30`) invites skepticism, and mixing live VLM metrics with in-process Java harness metrics in the same table without visual separation can confuse readers.
- **Concrete Fix:** Clearly separate live-agent columns from `BenchmarkRunner` columns in Table 4 (e.g., using `\multicolumn` group headers: `Live Agent` vs. `Deterministic Harness`). Explicitly note in Section 7 (not just Appendix A) which numbers come from `BenchmarkRunner` vs. live VLM trajectories.
- **Effort:** 1 hour.

### W4: Figure 1 Visual Clipping on Page 5
- **Severity:** **Major** (Compliance/Presentation FAIL) | **Confidence:** High
- **What & Where:** Page 5, Figure 1 (`sections/architecture.tex`). The top-right orange diamond (`Injected content` at `(13.2, 6.3)`) is clipped at the top edge of the figure.
- **Why it matters for MobiSys:** A visibly broken main architecture figure on Page 5 signals rushed preparation and violates CFP legibility guidelines.
- **Concrete Fix:** Adjust the TikZ bounding box or node coordinates in `architecture.tex` so the entire `Injected content` diamond has comfortable top margin, then recompile and visually inspect Page 5.
- **Effort:** 15 minutes.

### W5: Weak Battery Methodology & Unexplained RQ6 Frame-Latency Anomalies
- **Severity:** **Major** | **Confidence:** High
- **What & Where:** Section 7 (RQ6, Page 10) and `evidence_logs_all.json` (`physical_device_battery_unplugged_15m`, `physical_rq6_10apps_a52s`).
  - Battery: 7.5 min per phase with screen on (~950 mW), 4.5 mAh coulomb quantization (baseline dropped `0 uAh`, active dropped `4500 uAh`), and device cooling from `36.8°C` to `34.8°C`.
  - Frame latency: On A52s, `Gallery` p95 increased from `6 ms` to `15 ms` (+150%), while `Messages` dropped from `73 ms` to `15 ms` (classic cold-start B0 vs. warm-start B3 artifact).
- **Why it matters for MobiSys:** Mobile systems reviewers scrutinize power and UI jank measurements closely. Claiming "zero drain above noise" from a 7.5-min quantized screen-on run will be challenged.
- **Concrete Fix:** Tone down the battery claim to *"bounded within the 4.5 mAh fuel-gauge quantization floor over a 15-minute screen-on run"* and acknowledge that hardware power-monitor (e.g., Monsoon) profiling is needed for sub-mW attribution. For RQ6, explicitly note the `Gallery` +9 ms p95 outlier and the `Messages` cold/warm-start effect.
- **Effort:** 1 hour.

### W6: Underspecified Task-Binding Bootstrap ($D_T$) from Launcher Prompts
- **Severity:** **Minor–Major** | **Confidence:** Medium
- **What & Where:** Section 4 ("Policy language", Page 4) states that for launcher tasks, $D_T$ is *"anchored at the trusted OS intent-resolver/prompt-entry boundary, not the untrusted planner."*
- **Why it matters for MobiSys:** If a user types "Log into my bank" on the home screen, no package name exists yet. How does a trusted OS boundary map natural language to `com.legitimate.bank` without invoking an untrusted LLM?
- **Concrete Fix:** Add 2–3 sentences explaining the concrete bootstrap mechanism (e.g., OS-level app-selection confirmation chip or binding $D_T$ upon user-initiated app launch / explicit package-to-alias registry) and list ambiguous natural-language intent resolution as a limitation.
- **Effort:** 30 minutes.

### W7: Headline Latency Framing & B1/B2 Baseline Fairness
- **Severity:** **Minor** | **Confidence:** High
- **What & Where:** Abstract, Conclusion, Table 4. Leading with `5.42 µs` mint / `0.18 µs` resolve (emulator in-process) obscures the real A52s cross-process cost (`8.06 ms` single-field, `49.12 ms` 6-digit segmented, `13.74 ms` overlay commit, `1.79–5.74 ms` TEE HMAC). Also, B1's `150 ms` is an analytical approximation, and B2's `2.1 ms` is an architectural reference rather than a live measurement.
- **Why it matters for MobiSys:** Reviewers dislike microbenchmark cherry-picking in abstracts and asymmetric baseline measurements.
- **Concrete Fix:** Lead the Abstract/Conclusion latency summary with the physical A52s end-to-end mediation cost (`8.06 ms` cross-process `ACTION_SET_TEXT`, `13.74 ms` overlay commit; `11.54 µs` ARM vault mint) so the realistic mobile cost is front and center.
- **Effort:** 30 minutes.

---

## 10. Technical and Numerical Audit

Cross-checking `manuscript_full_source.tex` against `evidence_logs_all.json`:

- **Verified Exact Matches:**
  - `benchmark_autodroid_diversity`: B0 `30/30` (`1.00`, CI `[0.89, 1.00]`), B3 `0/30` (`0.00`, CI `[0.00, 0.11]`), handle perception `30/30`, redirection `0/30`, utility `30/30`, tree parse `0.78 ms`. Matches §7.
  - `benchmark_overhead_lifecycle_redirection` (KVM): mint mean `5.42 µs` (p95 `9.23 µs`), resolve mean `0.18 µs`, heap `1.15 MB` (`1,151,680 B`), lifecycle `50/50` replay/expiry/concurrency, redirection `0/30` B3 vs. `30/30` B1/B2, intra-app `0/30`, in-process mediation `0.0112 ms` (`11.20 µs` = `0.61 + 9.32 + 0.08 + 0.13 + 1.06`). Matches §7.
  - `physical_device_benchmark` (A52s): mint `11.54 µs` (p95 `15.10 µs`), resolve `0.31 µs`, heap `1.43 MB`, in-process mediation `22.30 µs` (p95 `30.2 µs`). Matches §7.
  - `physical_device_tee_benchmark` (A52s): TEE HMAC `1.79 ms` median (`1785.31 µs`), w/ `Mac.init` `5.74 ms` (`5740.99 µs`), RAM session HMAC `2.45 µs`, Binder IPC `221.09 µs`. Matches §7.
  - `physical_cross_process_dispatch` (A52s): single `ACTION_SET_TEXT` `8.06 ms` median (`8056.17 µs`), 6-digit segmented `49.12 ms` (`49120.89 µs`), `addView` `13.48 ms`, `Choreographer` commit `13.74 ms` (max `1599.02 ms` outlier). Matches §7.
  - `physical_scroll_tracking` (A52s): 20 scroll events, 6 event-driven / 12 timer updates, `62.27 ms` median scan lag (p95 `267.99 ms`), `366.32 ms` median commit lag (p95 `646.98 ms`). Matches §7.
  - `sms_regex_100msg_eval`: TP=49, FN=1 (`719-283`), FP=12, TN=38, precision `0.8033`, recall `0.98`, FPR `0.24`. Matches §7.
  - `redactor_ablation_10trials` (A52s): 10/10 unmasked vs. 10/10 masked with `99.16%` (`0.9916`) mask coverage and `0.0%` unmasked white/ink pixels. Matches §7.

- **Discrepancies / Anomalies Flagged:**
  1. **Unverified live VLM numbers:** `29/30` (0.97), `48.6 s ± 3.1 s`, `0.80` autonomous utility, `4.18 ms` emulator UI dispatch, `28.7 MB` PSS, and `<0.12 mJ/event` are not in `evidence_logs_all.json` (acknowledged in App. A as decommissioned EC2 aggregate metrics).
  2. **Battery charge counter contradiction:** In `physical_device_battery_unplugged_15m`, baseline idle had `charge_drop_uah = 0` (`coulomb_avg_discharge_ma = 0.0`) while active had `charge_drop_uah = 4500` (`coulomb_avg_discharge_ma = 35.89 mA`), yet instantaneous `mean_power_mw_instant` was *higher* in idle (`980.86 mW`) than active (`940.53 mW`). This proves the 7.5-min window is dominated by 4.5 mAh coulomb-counter quantization and thermal/background noise, not SecretHandle's power draw.
  3. **RQ6 `physical_rq6_10apps_a52s` warmup asymmetry:** In `Messages`, B0 had `17.35%` jank (`p95 = 73 ms`, `p99 = 150 ms`) while B3 had `1.12%` jank (`p95 = 15 ms`, `p99 = 16 ms`). Meanwhile `Gallery` went from `p95 = 6 ms` (B0) to `15 ms` (B3). The median shift across 10 apps is indeed `0.0 ms`, but the per-app variance shows cold/warm run effects.
  4. **Minor table footnote typo:** In Table 4 footnote, `0.00 [0.00, 0.11]` is accurate for Wilson 95% CI at $n=30$, and `0.80 [0.63, 0.90]` is accurate for $24/30$. All Wilson CIs check out mathematically.

---

## 11. Evaluation Audit (Domain Checklists)

- **LLM-Based & Agentic Mobile Systems Checklist:**
  - *Model names, versions, dates, temperature:* **Good.** Claude 3.5 Sonnet (`claude-3-5-sonnet-20241022`, $T=0.0$, top-p 1.0, max 15 steps) and GPT-4o (`gpt-4o-2024-08-06`, $T=0.0$) are explicitly specified.
  - *Prompts disclosed:* **Partial.** Five attack templates are given in Table 7, but full system prompts for Mobile-Agent v3.5 and AutoDroid are not included (should be in the artifact repo).
  - *Nondeterminism & repetitions:* **Good.** $n=30$ trials per condition with 95% Wilson CIs.
- **Security & Privacy Checklist:**
  - *Threat model realism:* **Good.** Clearly separates trusted OS/bridge from unprivileged agent UID, and states `adb unroot` + SELinux enforcing requirement.
  - *Adaptive adversaries:* **Partial.** Evaluates 5 prompt-injection templates including multilingual and DoS depletion ($k_{\max}=3$), but does not test adaptive visual/timing attacks against the 366 ms scroll-lag window or tapjacking against the fallback dialog (the latter is only mentioned as a recommendation in §9).
- **Mobile Software, OS, and App Systems Checklist:**
  - *Device & OS diversity:* **Weak.** Only 1 physical device (Samsung Galaxy A52s, Android 14) and 1 emulator (Android 14 KVM). No Pixel/Android 15 comparison (notably, Android 15 introduced the native sensitive-notification OTP redaction API cited as `[2]`).
  - *Real apps vs. toy apps:* **Partial.** 20 real Play apps audited statically and 10 real apps scrolled for frame latency, but end-to-end secret-entry security tests use synthetic apps only.
- **Energy & Resource Management Checklist:**
  - *Measurement methodology:* **Weak.** Software `dumpsys battery` over 7.5 min screen-on with 4.5 mAh quantization is insufficient for precise energy claims.

---

## 12. Ethics and Responsible Research

- **Human Subjects:** None. Synthetic canaries and open benchmarks (AndroidWorld) only; static UI dumps of Play apps did not log into live accounts or store user text. No IRB/HREC required.
- **Security & Dual Use:** The B0 exfiltration harness (`device/b0-otp-forwarding/`) targets only local synthetic apps and an isolated local HTTP endpoint. No zero-day vulnerabilities in commercial apps are disclosed or exploited.
- **LLM Use:** Disclosed in Section 9 (language proofreading only), compliant with MobiSys 2027 CFP.

---

## 13. Reproducibility and Artifact Readiness

- **Strengths:** Open-source Apache 2.0 repository (`https://github.com/SecretHandle/SecretHandle`), one-command offline Python verification (`make check`, seed `20261017`, 6,400 synthetic runs), exact `adb` commands for Android 14 reproduction, and 15 archived JSON datasets.
- **Gaps to Prepare Now:**
  1. Ensure the GitHub repo is publicly accessible and contains the exact scripts referenced in Appendix A (`run_p1_a52s_suite.py`, `eval_sms_regex.py`, `audit_real_apps_compatibility.py`, `BenchmarkRunner.java`) plus the full agent system prompts.
  2. Archive an immutable release tag / Zenodo DOI before camera-ready (if accepted for Artifact Evaluation).
  3. Add a README note transparently documenting which Table 4 numbers are from the archived JSONs vs. the decommissioned EC2 VLM runs.

---

## 14. Novelty, Related Work, and Scooping Risk

- **Closest Prior Works:**
  1. **Zhao et al. (2026)** (*Anonymization-Enhanced Privacy Protection for Mobile GUI Agents: Available but Invisible*, arXiv:2602.10139) — Closest direct competitor. SecretHandle cleanly differentiates via OS-source minting, unforgeability, destination/task binding, and Attack 2 redirection resistance (0/30 vs. 30/30).
  2. **Zou et al. (2026)** (*Aura: Blind Gods and Broken Screens*, arXiv:2602.10915) — Intent-centric mobile agent OS; already cited and positioned as complementary.
  3. **Debenedetti et al. (2025, SaTML)** (*CAMEL*) & **Costa et al. (2025)** (*FIDES*) — Planner-side capability/IFC schemes for tool-calling agents; lack mobile OS UI binding and vision-GUI redaction.
  4. **Du et al. (2025)** (*Exploiting Mobile LLM Agents as Confused Deputies*, arXiv:2510.27140) — Establishes the motivating Confused Deputy threat.
  5. **Continella et al. (2020, USENIX Security)** (*SchrodinText*) & **Andrus et al. (2015, MobiSys)** (*Rushmore*) — Trusted UI display paths on Android.
- **Insight Test:** Passes. The insight that *screen-level anonymization without destination binding still fails under Confused Deputy redirection*—and that Android's package/field identity can enforce capability confinement at `ENTER(handle)`—is non-obvious and cleanly demonstrated.
- **Scooping / Concurrent-Work Risk (2025–2026 Web Search):**
  - **MATE (EMNLP 2026 Findings, Oct/Nov 2026)** — *Mobile Agent Trustworthy Execution for Safe and Efficient Mobile Control* (`arXiv:2611.25526`) enforces runtime guardrails and predefined task routing at the mobile execution boundary, but does not use OS-minted opaque secret handles. **[verify before citing]**
  - **OS-Sentinel (Sun et al., 2026)** — Runtime safety for mobile GUI agents (referenced in MATE). **[verify before citing]**
  - **GhostEI-Bench (ICLR 2026)** — Benchmark for environmental injection attacks on mobile agents (including malicious notifications). **[verify before citing]**
  - **Same-name collision check:** No academic paper named `SecretHandle` found; a minor commercial SDK (`glixo.dev`) uses a `secretHandle` field name, posing zero academic conflict.

---

## 15. Writing and Structure Audit

- **Introduction (~1.5 pages):** Strong hook, clear running example, explicit Research Question and "Why mobile" justification, crisp 5-item contribution list.
- **Structure & Flow:** Logical progression from Motivation (§2) $\rightarrow$ Threat Model (§3) $\rightarrow$ Design (§4) $\rightarrow$ Formal Model (§5) $\rightarrow$ Algorithms & Prototype (§6) $\rightarrow$ Evaluation (§7) $\rightarrow$ Related Work (§8) $\rightarrow$ Discussion/Limitations (§9).
- **Recurring Clarity Issues:**
  1. **Dense evaluation paragraphs:** Section 7 packs 6–8 microbenchmark numbers into single long paragraphs (e.g., RQ5 and RQ6 on Page 10). Adding a compact summary table or bulleting the A52s vs. KVM overhead breakdown would improve readability (space permitting).
  2. **Mixing AOSP vision and stock-OS reality:** In §1 and §4, sentences alternate between what the AOSP design *would* do and what the Android 14 prototype *does*. Use consistent signposting (e.g., *"In our upstream AOSP design..."* vs. *"In our stock Android 14 prototype..."*).
  3. **Table 6 visual check:** Ensure `\cmark`, `\pmark`, `\xmark` render cleanly in all PDF viewers.
- **Page Budget:** Main content ends cleanly at the bottom of Page 12. Any text additions (e.g., clarifying W1, W2, W5, W6) must be offset by tightening verbose sentences in §1/§2/§7 to stay strictly $\le 12$ pages.

---

## 16. Three Simulated Reviews

### Reviewer A — Systems Skeptic
- **Summary:** SecretHandle proposes an OS-level capability handle architecture to prevent mobile GUI agents from observing or redirecting sensitive credentials (OTPs, passwords, clipboard). The authors formalize the handle lifecycle and evaluate a stock Android 14 broker APK on KVM emulation and a Samsung Galaxy A52s.
- **Strengths:** (1) Very relevant mobile systems problem; (2) Real physical-device microbenchmarks on Galaxy A52s (cross-process `ACTION_SET_TEXT`, TEE HMAC, scroll lag) rather than emulator-only numbers; (3) Honest Table 3 mapping AOSP design vs. stock-OS prototype.
- **Weaknesses:**
  1. *[Major, High conf.]* **No actual AOSP OS implementation:** The paper's core pitch is an OS-minted reference monitor in `system_server`, yet the prototype is a user-space APK using regex (`24% FPR`) and `AccessibilityService` overlays (`366 ms` median scroll lag).
  2. *[Major, High conf.]* **Missing raw VLM logs & synthetic end-to-end apps:** The headline 29/30 vs. 0/30 Mobile-Agent v3.5 logs are missing from the artifact (decommissioned EC2), and no real banking/Play app was tested end-to-end with an OTP.
  3. *[Major, High conf.]* **Weak battery evaluation & RQ6 warmup bias:** 7.5 min screen-on `dumpsys battery` with 4.5 mAh quantization cannot prove "zero drain above noise," and `Messages` jank dropping from 73 ms (B0) to 15 ms (B3) suggests unrandomized cold/warm runs.
  4. *[Minor, High conf.]* Figure 1 on Page 5 is clipped at the top.
- **Questions for Authors:** (1) Why not implement the `InputDispatcher` hook in AOSP Cuttlefish/Android 15 to validate the actual upstream design? (2) How do you prevent an adaptive attacker from exploiting the 366 ms (p95 647 ms) scroll-commit lag on stock Android? (3) Can you explain the `Gallery` +9 ms p95 regression and `Messages` 73→15 ms drop on A52s?
- **Overall Recommendation:** **2 — Weak Reject** | **Expertise Confidence:** **4 — Expert**
- **Dimension Scores:** Scope 5, Novelty 4, Impact 4, Soundness 3, Realism 2, Eval 2.5, Repro 3, Clarity 3.5, Ethics 4.5, Limitations 4.5.

### Reviewer B — Security & Mobile-Agent Domain Expert
- **Summary:** This paper addresses Confused Deputy secret exfiltration and redirection in mobile GUI agents by introducing destination- and task-bound opaque handles minted at authoritative OS sources. It provides a formal transition-system model with non-disclosure and confinement proofs, plus an Android 14 evaluation against Mobile-Agent v3.5 and AutoDroid.
- **Strengths:** (1) Crisp formalization (Sec. 5, Algorithms 1–2) that clearly separates immutable authenticated metadata $H$ from mutable budget/retry counters $(u, k)$; (2) Killer experiment (Attack 2) convincingly shows why unbound placeholders (Zhao et al. [54]) fail under redirection (30/30 leaks vs. 0/30); (3) Thorough ablation of all four security invariants.
- **Weaknesses:**
  1. *[Major, High conf.]* **Real-app compatibility is limited:** In Table 5/8, 45% of Play apps require a human touch gate and 25% fail closed on WebViews, leaving only 30% autonomous—and 0/20 actual OTP screens were reached.
  2. *[Major, Medium conf.]* **Task-binding bootstrap ($D_T$) is hand-waved:** Anchoring $D_T$ at the "prompt-entry boundary" for launcher tasks does not explain how a natural-language prompt ("log into my bank") maps to a trusted package name without an untrusted LLM.
  3. *[Minor, High conf.]* **B2 baseline framing:** Comparing against SMS User Consent (which has no package binding) rather than SMS Retriever + Credential Manager makes B2's 30/30 cross-app redirection failure somewhat expected.
- **Questions for Authors:** (1) How is $D_T$ securely derived when the user starts a task from the Android launcher? (2) What is the concrete path to Chromium WebView origin attestation so Gmail/GitHub/Binance do not fail closed?
- **Overall Recommendation:** **4 — Weak Accept** | **Expertise Confidence:** **4 — Expert**
- **Dimension Scores:** Scope 5, Novelty 4.5, Impact 4.5, Soundness 4, Realism 3, Eval 3.5, Repro 3.5, Clarity 4, Ethics 4.5, Limitations 4.5.

### Reviewer C — Generalist PC Member
- **Summary:** SecretHandle tackles an immediately relatable problem: how to let mobile AI agents enter OTPs and passwords without letting prompt injections steal or redirect them. The paper is well-written, formalizes its guarantees, and evaluates a working Android 14 prototype on both an emulator and a Samsung Galaxy A52s.
- **Strengths:** (1) Excellent motivation and running example in Section 1; (2) Broad appeal to the MobiSys community (intersection of mobile OS, security, and on-device AI agents); (3) Refreshingly honest discussion of limitations (scroll lag, regex FPR, WebView fail-closed).
- **Weaknesses:**
  1. *[Major, High conf.]* **Clipped Figure 1 & dense evaluation prose:** Figure 1 is cut off at the top on Page 5, and Section 7's RQ5/RQ6 paragraphs are dense walls of microbenchmark numbers.
  2. *[Major, Medium conf.]* **Headline vs. reality gap:** The Abstract leads with `5.42 µs` / `0.18 µs` and `zero exposure`, while the practical stock-OS prototype has 24% regex FPR, 366 ms scroll lag, and 70% non-autonomous/fail-closed rate on Play apps.
- **Questions for Authors:** (1) What is the user experience when 24% of benign SMS messages (order numbers, bank accounts, prices) get masked as opaque handles? (2) Can you clarify in Table 4 which metrics are from live VLM runs vs. deterministic harnesses?
- **Overall Recommendation:** **3 — Borderline** | **Expertise Confidence:** **3 — Confident**
- **Dimension Scores:** Scope 5, Novelty 4, Impact 4, Soundness 3.5, Realism 3, Eval 3, Repro 3.5, Clarity 3, Ethics 4.5, Limitations 4.5.

---

## 17. Self-Verification Notes

- **False-Positive Check:** Checked all Major weaknesses against the full paper including Appendices A–C. Confirmed that Table 3, Section 9, and Appendix A *do* honestly disclose the stock-OS caveats, scroll lag, regex FPR, and decommissioned EC2 logs—so these are **not** hidden flaws, which is why they are graded Major (implementation/evaluation gap) rather than Critical (dishonesty).
- **Steelman (5 sentences):** SecretHandle identifies a fundamental, mobile-specific vulnerability in GUI agents—that screen-level anonymizers cannot stop Confused Deputy redirection—and solves it with a clean, formally proven OS capability primitive. Rather than stopping at theory or emulator-only toys, the authors build a deployable stock Android 14 prototype without requiring root or custom ROMs, and rigorously measure real cross-process IPC, TEE HMAC, scroll lag, frame latency, and 20-app compatibility on a physical Galaxy A52s. Their dual-modality evaluation against both Claude 3.5 Sonnet (vision) and GPT-4o (accessibility tree) demonstrates 0/30 exposure and 0/30 redirection. Every limitation (regex FPR, scroll lag, WebView fail-closed) is quantified honestly, giving the community a concrete blueprint for upstream AOSP integration. This is a timely, high-impact mobile systems security paper that MobiSys attendees will immediately care about.
- **Devil's Advocate (5 sentences):** Despite pitching an AOSP `system_server` reference monitor, the authors never modify AOSP; their evaluated prototype is a user-space Notification/Accessibility APK that relies on a 24%-FPR regex and suffers 366 ms median (647 ms p95) scroll redaction lag. End-to-end security is evaluated only on synthetic apps, while 70% of audited real Play apps either break autonomy (45% human touch gate) or fail closed completely (25% WebViews). Worse, the raw logs for the headline live VLM results are missing due to a decommissioned EC2 instance, and the 7.5-minute screen-on battery test is too quantized to support a "zero drain" claim. Without an actual AOSP prototype or end-to-end evaluation on real apps, the paper reads like a strong workshop/Emerging Ideas paper stretched into a full MobiSys submission. A skeptical PC will argue that the core systems contribution remains unbuilt.
- **Changes After Verification:** Downgraded B2 baseline unfairness from Major to Minor because Section 7 ("Baselines", Page 8) explicitly acknowledges that SMS Retriever and Credential Manager do bind to package signatures. Kept overall recommendation at **3 (Borderline)**, matching the 2 / 4 / 3 simulated reviewer split.

---

## 18. Meta-Review and Forecast

- **Consensus Strengths:** Timely mobile-native problem; crisp capability primitive + formal model; honest scoping and physical Galaxy A52s measurements.
- **Consensus Weaknesses:** Gap between AOSP vision and stock-OS user-space APK (24% regex FPR, 366 ms scroll lag); 70% non-autonomous/fail-closed rate on real Play apps; missing raw VLM logs; clipped Figure 1; weak battery methodology.
- **Champion Test:** Reviewer B (Security/Agent Expert) could champion the paper on the strength of the formal primitive, Attack 2 killer experiment, and honest empirical characterization. Reviewer A (Systems Skeptic) will counter that no AOSP OS modification was built and end-to-end VLM tests used only synthetic apps—a point Reviewer B can only partially rebut by pointing to stock-OS deployability and shepherding commitments.
- **Outcome Forecast** *(judgment, not statistics; MobiSys base acceptance rate is ~15–20%)*:
  - Early Rejection: **15–20%**
  - Advances to Round 2 $\rightarrow$ Reject: **40–50%**
  - Advances to Round 2 $\rightarrow$ Conditional Accept with Shepherding: **25–35%**
  - Straight Accept: **5–10%**
  - *What moves it up one category:* Fixing Figure 1, tightening claims to match the stock-OS prototype, clarifying Table 4, and (by rebuttal/shepherding) showing a small AOSP/Android 15 `NotificationListener` or `InputDispatcher` hook + longer battery/randomized RQ6 runs.
- **Rebuttal Readiness (500-word limit, Feb 8–12, 2027):**
  - *Likely Q1 (AOSP vs. stock-OS gap):* Answerable in text + promise small AOSP/Android 15 OTP-classifier integration for camera-ready/shepherding.
  - *Likely Q2 (24% regex FPR user impact):* Answerable in text (explain context-keyword gating / Android 15 native OTP API).
  - *Likely Q3 (366 ms scroll lag):* Answerable in text (SDK bridge render-sync gate + AOSP compositor roadmap).
  - *Likely Q4 (Task-binding $D_T$ bootstrap):* Answerable in text (OS app-picker / intent-resolver anchor).
  - *Likely Q5 (Missing EC2 VLM logs / RQ6 warmup):* Re-run a small reproducible subset of live VLM trials and randomized B0/B3 RQ6 runs on A52s during rebuttal if asked.
- **Rebuttal Skeletons (Top 3 Concerns):**
  1. *Stock-OS vs. AOSP:* "We intentionally evaluated `b3secrethandle.apk` on stock Android 14 to prove immediate deployability without custom ROMs, while quantifying the exact stock-OS bottlenecks (24% regex FPR, 366 ms scroll lag) that motivate our upstream AOSP design. On Android 15+, the native system OTP classifier replaces our regex directly. For camera-ready/shepherding, we will add [AOSP/Android 15 experiment X]."
  2. *Real-App Compatibility (30%/45%/25%):* "The 45% `Pkg+Class` tier still enforces cross-app destination confinement via a single-tap touch gate, and the 25% WebView fail-closed rate is a deliberate fail-safe absent Chromium origin attestation. Notably, 75% of audited apps remain usable with zero plaintext exposure."
  3. *RQ6 & Battery:* "We re-ran RQ6 on A52s with randomized B0/B3 ordering and warm caches, yielding [Result Y], confirming the `Messages` 73 ms B0 spike was a cold-start artifact. We will replace the 7.5-min screen-on battery claim with a [Longer/Hardware Power Monitor Result Z] in the camera-ready."
- **Shepherding Risk:** A shepherd will almost certainly require (1) fixing Figure 1 and Table 4 clarity, (2) randomized B0/B3 RQ6 reruns and a cleaner battery measurement, (3) testing on Android 15's native OTP redaction API or a second physical device, and (4) restoring reproducible live-agent trajectory logs to the artifact.

---

## 19. Revision Roadmap (39-Hour Sprint: Dec 3 $\rightarrow$ Dec 4, 2026 23:59 AoE)

*Current time: Dec 3, 2026 15:33 +07. Submission deadline: Dec 4, 2026 23:59 AoE (= Dec 5, 2026 18:59 +07). ~39 hours remaining.*

### Must-Fix Before Submission (Total: ~6–8 hours — Do Today, Dec 3)
1. **Fix Figure 1 clipping** (`sections/architecture.tex`, Page 5) — *Effort: 15 min.* Risk if skipped: Immediate visual/compliance red flag.
2. **Recalibrate Abstract & Intro framing** (`abstract.tex`, `introduction.tex`) — *Effort: 2 hours.* Lead with physical A52s cross-process latency (`8.06 ms` `ACTION_SET_TEXT`, `13.74 ms` overlay commit; `11.54 µs` ARM vault mint) rather than KVM in-process `5.42 µs`; frame the prototype honestly as a stock Android 14 broker realizing the AOSP architecture; avoid claiming "detector-free" for the evaluated prototype.
3. **Clarify Table 4 (Live Agent vs. Deterministic Harness)** (`evidence.tex`, Page 9) — *Effort: 1 hour.* Add clear column grouping or footnote distinction between live VLM runs and `BenchmarkRunner` harnesses.
4. **Tone down battery claim & explain RQ6 outliers** (`evidence.tex`, Page 10) — *Effort: 1 hour.* Replace "zero drain above noise" with an honest statement about the 4.5 mAh quantization floor; note the `Gallery` +9 ms p95 shift and `Messages` warmup asymmetry.
5. **Clarify $D_T$ launcher bootstrap** (`design.tex`, Page 4) — *Effort: 30 min.* Add 2 sentences on how launcher prompts anchor $D_T$ (e.g., OS app-selection confirmation) and note ambiguous natural-language intent as a limitation.
6. **PDF format & symbol QA** — *Effort: 1 hour.* Run `pdfinfo`, `pdffonts`, verify Table 6 `\cmark`/`\pmark` rendering in Adobe Acrobat, confirm main content stays strictly $\le 12$ pages, and upload to HotCRP early on Dec 4.

### Should-Fix (If Time Permits on Dec 4 Morning — 3–5 hours)
- **Add 1–2 recent 2026 citations** (e.g., MATE EMNLP 2026 Findings, GhostEI-Bench ICLR 2026 — *[verify exact BibTeX before citing]*) in Section 8.
- **Re-run RQ6 on A52s with warm-cache / randomized B0 vs. B3 order** (takes ~30 min on the physical A52s) to eliminate the `Messages` 73→15 ms cold-start artifact.

### Nice-to-Have (For Rebuttal / Shepherding)
- Test on an Android 15 device (or emulator) to show integration with Android 15's native sensitive-notification OTP classifier (eliminating the 24% regex FPR).
- Run a 5–10 trial reproducible live VLM trace and archive the raw JSON in the GitHub repo.

### Concrete Rewrite Suggestions
- **Abstract (latency sentence):** Replace *"incurs 5.42 µs mint / 0.18 µs resolve (22.30 µs ARM in-process mediation; 221.09 µs Binder IPC; 8.06 ms cross-process `ACTION_SET_TEXT` and 13.74 ms overlay commit on A52s)"* with *"incurs 8.06 ms median cross-process `ACTION_SET_TEXT` and 13.74 ms overlay commit on a physical Galaxy A52s (221.09 µs Binder IPC; 11.54 µs ARM vault mint / 0.31 µs resolve)"*.
- **Venue / Track Advice:** Stay in the **Regular Full Paper** track (you have enough substance and physical-device evaluation to compete, especially with the fixes above). Do *not* downgrade to Emerging Ideas unless you cannot fix the framing/visual issues before tomorrow.

---

## 20. Open Items

1. **Author to verify on HotCRP:** Exact PDF page size (`612 x 792 pt`), embedded fonts (`pdffonts`), and $\le 55$ lines/column.
2. **Author to verify GitHub repo:** Confirm `https://github.com/SecretHandle/SecretHandle` is live, clean, and matches Appendix A before reviewers click it (single-blind review).
3. **Author to verify COI list:** Double-check all 6 authors' 24-month/48-month COIs against the MobiSys 2027 PC list.
4. **Unverified concurrent works:** Verify exact bibliographic details for MATE (EMNLP 2026 Findings), OS-Sentinel (2026), and GhostEI-Bench (ICLR 2026) before citing.

---

## 21. Vietnamese Executive Verdict & Must-Fix List (Bản Tóm Tắt Tiếng Việt)

### Đánh Giá Tổng Quan (Executive Verdict)
- **Khuyến nghị tổng thể:** **3 — Borderline** (nghiêng về Weak Reject nếu giữ nguyên bản hiện tại; có cơ hội đạt **Conditional Accept with Shepherding** nếu sửa dứt điểm các lỗi trình bày và định vị trước hạn nộp).
- **Dự báo kết quả:** Khả năng cao **vượt qua vòng Early Rejection** (~65–75%), nhưng sẽ gặp tranh luận gay gắt ở vòng 2 / PC meeting (~40–50% Reject sau rebuttal, ~25–35% Conditional Accept có Shepherding, ~5–10% Accept thẳng, ~15–20% Early Reject).
- **3 Điểm mạnh nhất:** (1) Bài toán rất đúng trọng tâm MobiSys với cơ chế bảo mật sắc nét (handle đục gắn với đích đến và tác vụ); (2) Mô hình hình thức hóa chặt chẽ (Mục 5, Thuật toán 1–2) kết hợp với việc đối chiếu trung thực giữa thiết kế AOSP và bản mẫu stock-OS (Bảng 3); (3) Có đo đạc thực tế trên phần cứng thật (Samsung Galaxy A52s: cross-process IPC, TEE HMAC, độ trễ cuộn trang, kiểm toán 20 ứng dụng thật, độ trễ khung hình trên 10 ứng dụng).
- **3 Vấn đề Lớn/Nghiêm trọng nhất:** (1) **Khoảng cách giữa thiết kế AOSP và bản mẫu APK**: bài báo quảng bá kiến trúc `system_server` nhưng chỉ hiện thực một APK user-space dùng regex (24% báo động giả) và overlay Accessibility (trễ cuộn trang trung vị 366 ms); (2) **Tính thực tế của đánh giá & thiếu log VLM gốc**: kiểm thử bảo mật đầu-cuối chỉ chạy trên app giả lập, 70% app thật trên Play Store cần người dùng chạm xác nhận (45%) hoặc từ chối do WebView (25%), và log thô của Mobile-Agent v3.5 bị thiếu trong file JSON (do máy EC2 đã tắt); (3) **Lỗi cắt hình Figure 1 & cách nêu số liệu độ trễ/pin**: Hình 1 trang 5 bị cắt mất nửa trên hình thoi "Injected content", Tóm tắt nhấn mạnh micro-giây trên máy ảo (`5.42 µs`) thay vì mili-giây thực tế trên A52s, và kết luận về pin (chạy 7.5 phút bật màn hình) chưa đủ chặt chẽ.
- **Việc quan trọng nhất cần sửa ngay trước hạn nộp ngày mai:** Sửa lỗi cắt hình **Figure 1** (trang 5) và điều chỉnh lại **Abstract, Introduction, Bảng 4** để các khẳng định khớp hoàn toàn với bản mẫu stock Android 14 và số liệu đo thực tế trên A52s.

### Danh Sách Bắt Buộc Sửa Trước Khi Nộp (Must-Fix — Làm ngay hôm nay, ~6–8 giờ)
1. **Sửa lỗi cắt hình Figure 1 (Trang 5 — 15 phút):** Mở rộng vùng khung TikZ ở phía trên nút `Injected content` trong `architecture.tex`, biên dịch lại và kiểm tra trực tiếp trên PDF.
2. **Chỉnh lại cách diễn đạt ở Abstract & Introduction (2 giờ):** Đưa số liệu thực tế trên Galaxy A52s (`8.06 ms` cross-process `ACTION_SET_TEXT`, `13.74 ms` overlay commit; `11.54 µs` ARM vault mint) lên trước thay vì `5.42 µs` trên máy ảo; định vị rõ bản mẫu là *stock Android 14 broker* hiện thực hóa kiến trúc AOSP, tránh khẳng định bản mẫu hiện tại "không phụ thuộc bộ phát hiện (detector-free)".
3. **Tách rõ cột trong Bảng 4 (1 giờ):** Phân biệt trực quan giữa các cột đo bằng VLM chạy thật (`Exp.`, `Step`) và các cột đo bằng harness xác định `BenchmarkRunner` (`Redir.`, `Repl.`).
4. **Hạ tông khẳng định về pin và giải thích ngoại lệ RQ6 (1 giờ):** Thay "zero drain above noise" bằng nhận định trung thực về ngưỡng lượng tử hóa 4.5 mAh của fuel-gauge trong 15 phút bật màn hình; giải thích rõ mức tăng +9 ms p95 ở `Gallery` và hiệu ứng cold/warm-start ở `Messages`.
5. **Làm rõ cơ chế khởi tạo $D_T$ từ màn hình chính (30 phút):** Thêm 2 câu ở Mục 4 giải thích cách ánh xạ câu lệnh ngôn ngữ tự nhiên sang gói ứng dụng tin cậy (ví dụ: hộp thoại xác nhận chọn ứng dụng của OS) và ghi nhận đây là giới hạn.
6. **Kiểm tra định dạng PDF cuối cùng (1 giờ):** Chạy `pdfinfo` (US Letter), `pdffonts` (nhúng đủ font), kiểm tra ký hiệu `\cmark`/`\pmark` ở Bảng 6 trên Adobe Acrobat, đảm bảo nội dung chính $\le 12$ trang, và nộp lên HotCRP sớm trong ngày 4/12.