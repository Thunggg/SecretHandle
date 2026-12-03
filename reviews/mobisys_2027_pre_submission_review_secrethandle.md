# ACM MobiSys 2027 Pre-Submission Review: SecretHandle

## 1. Header

- **Paper Title:** *SecretHandle: OS-Minted, Destination- and Task-Bound Opaque Secrets for Android Mobile AI Agents*
- **Review Date:** December 3, 2026 (~48 hours before the December 4, 2026 23:59 AoE paper submission deadline; abstract registration closed November 27, 2026)
- **Mode:** Mode A (Full pre-submission review)
- **Track:** Regular full paper (Single-blind, 6 authors declared)
- **Review Stance:** Balanced (rigorous ACM MobiSys TPC standard)
- **Output Language:** English + Vietnamese translation of Executive Verdict and Must-Fix List (Section 21)
- **Assumptions Made (per "no questions, proceed"):**
  1. The abstract was already registered by November 27, 2026 with a title and $\ge 100$-word abstract matching this draft.
  2. The 6-author list on Page 1 is final and will not change after December 4, 2026.
  3. No prior workshop publication, arXiv preprint, or parallel submission exists.
  4. The attached `evidence_logs_all.json` represents the complete archived experimental evidence referenced in Section 7 and Appendix A.
- **Review Limitations:**
  - I did not execute the APK (`b3secrethandle.apk`) or the Python reference model (`SecretHandle/src`), nor did I access the GitHub repository URL (`https://github.com/SecretHandle/SecretHandle`). All code-level observations are grounded in `manuscript_full_source.tex`, `SecretHandle_MobiSys2027.pdf`, `references_verified.bib`, and `evidence_logs_all.json`.
  - PDF geometry, font embedding, line counts, and hidden-text checks were **measured** directly via `pdfinfo`, `pdffonts`, and `pdfminer` on `SecretHandle_MobiSys2027.pdf`. Visual legibility of raster screenshots (Figure 2) and TikZ/pgfplots aesthetics (Figures 1 and 3) were assessed from the rendered PDF pages and LaTeX source.
  - Unverifiable external citations or venue details are explicitly tagged **[verify before citing]**.

---

## 2. Executive Verdict

- **Overall Recommendation:** **2 / 5 (Weak Reject)** — *Borderline-to-Weak-Reject under rigorous MobiSys TPC standards unless the critical reproducibility, baseline, and prototype-claim gaps are closed before submission.*
- **Outcome Forecast:** Most likely **Advances to Second Round, then Reject** (~45–55%), with meaningful **Early Rejection** risk (~25–30%) if assigned a strict systems skeptic, and **Conditional Accept with Shepherding** (~15–20%) only if major fixes land now.
- **Top 3 Strengths:** (1) Timely, genuinely mobile-systems security problem (OS-level secret mediation for GUI agents); (2) Crisp capability abstraction (source-minted, unforgeable, destination- and task-bound handles with atomic reservation and post-entry redaction); (3) Unusual candor about stock-Android limitations (scroll lag, inconclusive battery, 70% non-autonomous app audit).
- **Top 3 Critical/Major Problems:** (1) **Unarchived/unreproducible primary live VLM evaluation** ($n=30$ KVM) paired with a small ($n=10$), toy-app physical VLM trace whose bridge leaks `target=attacker_target` and `smsOTPCode` to the VLM (violating the paper's own value-oblivious/coarse-label design) and exhibits an unexplained 77pp drop in B0 redirection (97% KVM vs. 20% A52s); (2) **Severe AOSP-vs-APK chasm**—formal theorems hold only for an unbuilt AOSP `system_server` design while the evaluated APK covers only regex OTPs + mock clipboard, lacks TEE in the live path, uses a fragile foreground-package $D_T$, suffers 62–366 ms scroll lag, and loses autonomy on 70% of real apps; (3) **Unfair/synthetic baselines** (Zhao et al. [56] never run; B2 dispatch hardcoded to `2.1 ms`; AutoDroid lacks GPT-4o traces; Table 4 mixes live and harness metrics).
- **Single Most Important Fix (within 48h):** Fix the B3 bridge info-leak (`target=attacker_target` / explicit `smsOTPCode` binding string), re-run a **fully archived $n=30$ physical Galaxy A52s Bedrock VLM evaluation** comparing B0, a real implemented B1 (or Zhao et al. [56] pipeline), and B3 across distinct legitimate/attacker packages, and make that reproducible dataset the centerpiece of Table 4 while transparently rescoping the unbuilt AOSP architecture as a target upstream design.

---

## 3. Compliance and Format Checklist (Desk-Reject Screen)

| Item | CFP Requirement | Measured / Observed Value | Status | Method | Evidence (Page / Sec.) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| File format & paper size | PDF only; US Letter ($8.5\times 11$ in / $612\times 792$ pt); Adobe Acrobat compatible | PDF 1.7, `612 x 792 pts` (Letter), unencrypted, XeTeX 0.999997 | **OK** | Measured (`pdfinfo`) | All 16 pages |
| Embedded fonts | All fonts embedded | 10/10 fonts embedded (`emb=yes`, `sub=yes`, `uni=yes`) | **OK** | Measured (`pdffonts`) | Full PDF |
| Page numbers | Numbered pages | Page numbers `1`–`16` printed at bottom center (`\settopmatter{printfolios=true}`) | **OK** | Measured (`pdfminer`) | Pages 1–16 |
| Main content length | $\le 12$ single-spaced pages incl. figures & tables; refs & appendix unlimited | Main body ends Page 12 right col. (`y=304.0` pt Conclusion; `y=365.8` pt Ack., ~46% of right col.). Refs pp. 13–14; App. A–C pp. 15–16. | **OK** | Measured (`pdfminer`) | Page 12, Sec. 10 |
| Essential material in Appendix | Reviewers are not obliged to read appendix; no main content hiding in appendix | **Attack templates T1–T5 (Table 7, p. 15) live only in Appendix B** yet are referenced throughout Sec. 7 (`T1--T5`, `T2`, `T4`). Table 8 is summarized in Table 5 (OK). | **WARN** | Estimated (reading) | Sec. 7 (pp. 8–10) vs. App. B (p. 15) |
| Body font size | $\ge 10$ pt; `\documentclass[sigconf,10pt]{acmart}` | Body font `9.96 pt` (exact TeX 10 pt); uses `\documentclass[sigconf,10pt]{acmart}` (`acmart` v2.20) | **OK** | Measured (`pdfminer` + `.tex`) | Pages 1–12 |
| Column geometry & lines/col | Double-column; ~9.25 in $\times$ 3.33 in; ~0.33 in gutter; $\le 55$ lines/col | Col. width `3.36 in`, height `9.12 in`, gutter `0.304–0.312 in` (stock `acmart`), max body text lines/col `51` ($\le 55$) | **OK** | Measured (`pdfminer`) | Pages 1–12 |
| Template-tampering screen | No margin/spacing squeezing or altered body text | No negative `\vspace`, no `\linespread`, stock margins. **Mild table/figure compression:** `\scriptsize` in Table 5/8, `\footnotesize` + `\tabcolsep=1.7pt` in Table 4, `font=\tiny` in Fig. 3. | **WARN** (cosmetic) | Measured (`.tex` + `pdfminer`) | Tables 4, 5, 7, 8; Fig. 3 |
| Figure/table legibility | Readable at 100% zoom; grayscale-safe | Fig. 1 vector + dashed styles (good); Fig. 3 has hatching (good) but `font=\tiny` (~5 pt) & cryptic 3-letter labels; Fig. 2 screenshots very small (`3.45 cm`) and (b) lacks app UI context. | **WARN** | Estimated (PDF + `.tex`) | Figs. 1, 2, 3 (pp. 5, 9, 10) |
| Front matter & single-blind | Title, authors, affiliations, contacts, abstract ($\ge 100$ words), CCS, keywords | Meaningful title; 6 authors w/ affiliations & emails; abstract ~240 words; CCS & keywords present; consistent references (57 refs, all cited). | **OK** | Measured (`.tex` + PDF) | Page 1, Pages 13–14 |
| LLM disclosure & hidden text | Disclose LLM-generated text (proofreading exempt); no hidden/AI-prompt text | Proofreading disclosed in Sec. 9 (p. 11). **0 white characters**, **0 hidden prompt-injection text** found in PDF or `.tex`. | **OK** | Measured (`pdfminer` + `.tex`) | Sec. 9 (p. 11); Full PDF |
| Ethics / IRB statement | Required if human subjects or non-public human data | Synthetic canaries, AndroidWorld, static UI dumps (no user text); stated in Sec. 9 & App. A. | **OK** | Estimated (reading) | Sec. 9 (p. 11), App. A (p. 15) |
| Prior publication / overlap | No double submission; prior workshop only if published; arXiv naming guidance | Author confirms no prior workshop/arXiv/concurrent submission. | **OK** (Author-stated) | Not verifiable | Context block |
| Scope fit | Mobile systems, applications, and services | Directly targets Android OS services (SMS/Notification, Accessibility, InputDispatcher, Keystore) & mobile AI agents. | **OK** | Estimated (reading) | Sec. 1–7 |

### Exact Fixes Needed for Full Format & Presentation Compliance
1. **Inline T1–T5 definitions in Section 7** (2–3 sentences or a compact 5-row summary inside Sec. 7) so reviewers who skip Appendix B understand what T1–T5 are without leaving page 10.
2. **Increase Figure 3 font sizes** from `font=\tiny` to `font=\scriptsize` (or `\footnotesize`), spell out all 10 app names in the caption, and increase height from `2.65 cm` to `3.1 cm` (Page 12 right column has ~50% free space).
3. **Upgrade Figure 2** (`b3_redacted_shade.png`, `b3_masked_sms.png`): add thin frames and slightly larger height (~4.0 cm) or include visible SMS app chrome in (b) so readers immediately recognize the masked conversation bubbles.
4. **De-compress Table 5** from `\scriptsize` to `\footnotesize` and clean up `Table~\ref{tab:main_eval}` spacing once columns are split cleanly.
5. **Double-check on HotCRP:** Upload the final PDF to `https://mobisys27.hotcrp.com/` and verify HotCRP's automated format checker reports zero errors.

---

## 4. Submission Logistics Checklist (Phase 2)

- [ ] **Portal & Deadlines:** Confirm paper is registered and upload final PDF at `https://mobisys27.hotcrp.com/` before **December 4, 2026 23:59 AoE** (= **December 5, 2026 18:59 ICT / Vietnam time**). No extensions. *(Author to confirm abstract was registered by Nov 27, 2026.)*
- [ ] **Final Author List:** Verify all 6 authors' names, affiliations, and emails in HotCRP match Page 1 exactly—author list cannot be updated after Dec 4, 2026. *(Author to confirm.)*
- [ ] **Conflicts of Interest (COI):** Check the published MobiSys 2027 Program Committee list and mark every PC member/chair with a COI across all 6 authors (FPT University, RMIT University, HCMUT/VNU-HCM): same institution in past 24m / next 12m, co-authorship or funded grant collaboration in past 24m / next 12m, any advisor/advisee relationship, same research group/advisor in past 48m, exposure to the work via talks/visits, or family/close personal relationships. Do **not** mark topical overlap or PC/OSS co-service. *(Author to confirm.)*
- [ ] **HotCRP Form Fields:** Verify Ethics/IRB certification checkbox ("No human subjects / synthetic data only"), LLM disclosure consistency (proofreading only, matches Sec. 9), and Regular Track selection. *(Author to confirm.)*
- [ ] **Policy Contact:** For any ambiguity (e.g., COI edge cases), email PC co-chairs Jun Han (`junhan@cyphy.kaist.ac.kr`) and Falko Dressler (`dressler@ccs-labs.org`).
- [ ] **Post-Acceptance Planning:** Budget for at least one non-student in-person registration (Ho Chi Minh City, June 21–25, 2027) and check ACM Open participation for FPT, RMIT, or HCMUT/VNU-HCM; otherwise plan for the subsidized 2027 APC ($500 ACM/SIG member or $750 non-member). Plan for optional Artifact Evaluation after Mar 6, 2027.

---

## 5. First-Round Survivability (Early-Rejection Screen)

**Assessment:** **Borderline-Positive for Advancing Past Round 1 (~70–75% chance of advancing, ~25–30% risk of early rejection).**

- **Why it likely survives Round 1:** Pages 1–2 clearly frame a concrete, high-stakes mobile systems problem, articulate why mobile OS services are the unique enforcement point ("Why mobile", p. 2), explain why placeholder anonymizers and platform autofill fail (pp. 2–3), state a crisp research question, and present quantitative headline numbers. Figure 1 (p. 5) communicates the reference-monitor architecture cleanly.
- **What could still trigger an Early Reject:** A sharp Round-1 reviewer immediately notices a jarring red flag in Section 7 (p. 8)—*"the earlier EC2 visual-agent instance ($n=30$ aggregate counts...) was decommissioned prior to trace archival"*—followed by Table 4 having `--` for live B1/B2 and mixing live KVM results with synthetic Java unit tests, while Table 5 admits **70% of real Play Store apps lose autonomy**. Fixing Table 4 and the reproducible physical VLM evaluation in the next 48 hours dramatically raises Round-1 survivability.

---

## 6. Summary and Claim-Evidence Table

### Neutral Summary
Mobile GUI agents observe device screens and accessibility trees to automate tasks, exposing sensitive secrets such as OTPs, passwords, and payment identifiers to cloud models and indirect prompt injections that can redirect secrets to attacker-controlled apps. The paper proposes **SecretHandle**, an upstream AOSP capability architecture paired with a zero-root stock Android 14 broker APK (`b3secrethandle.apk`) that makes secrets "usable but invisible." Authoritative OS sources mint unforgeable HMAC-authenticated opaque handles bound to a secret type, task ID, destination predicate (package, origin, field class, node token), and typed lifecycle (e.g., single-use + TTL for OTPs). When an agent issues `ENTER(handle)` on a UI node, a trusted resolver verifies the handle and target context, reserves the budget atomically via CAS, privately injects the plaintext, and triggers an observation redactor to mask subsequent accessibility and pixel views. The authors formalize four conditional security guarantees (destination confinement, unforgeability, single-use linearizability/expiry monotonicity, and agent-view non-disclosure) and evaluate `b3secrethandle.apk` across Android 14 KVM emulation, a physical Samsung Galaxy A52s (including $n=10$ live Amazon Bedrock Claude Sonnet 4.6 episodes), synthetic Java harnesses, and a 20-app static UI compatibility audit. Results show 0% exposure and 0% redirection in modeled channels, 50/50 concurrency safety, 8.06 ms median cross-process `ACTION_SET_TEXT` latency, and 0.0 ms median frame-latency shift across 10 scrolled apps, while revealing real-world limitations including 62–366 ms scroll-redaction lag, inconclusive battery measurements, and 70% non-autonomous compatibility across real Play Store login screens.

### Claim-Evidence Table

| # | Claimed Contribution / Headline Quantitative Claim | Location | Supporting Evidence | Support Strength | Gap / Issue |
| :- | :--- | :--- | :--- | :--- | :--- |
| 1 | Threat model & formal conditional proofs of non-disclosure, confinement, unforgeability, and atomic single-use via Algorithms 1–2 | Abs, §1, §3, §5–6 | Theorems 5.9, 5.11, 5.15; Props. 5.12–5.13; Algs. 1–2 | **Partial** | Proofs are sound *for the unbuilt AOSP model*, but Assumptions 5.4, 5.6, and 5.7 do **not** hold in the evaluated stock APK (`b3secrethandle.apk`). |
| 2 | Upstream AOSP capability architecture across 4 sources (SMS/OTP, Credential Manager, clipboard, wallet) | Abs, §1, §4, Fig. 1 | Design prose (§4) and mapping table (Table 3) | **Weak** (as system) | Credential Manager and Wallet are completely unimplemented; clipboard is only an in-process Java mock (`6.74 µs`). Live tests cover only notification OTPs. |
| 3 | Prevents exposure within modeled channels: `0/30` KVM and `0/10` physical vs. `29/30` and `10/10` unprotected | Abs, §1, §7, Table 4 | KVM: unarchived aggregate counts; A52s: `live_vlm_bedrock_a52s_n10.json` | **Partial / Weak** | KVM `n=30` raw traces are lost/unverifiable; A52s `n=10` runs on a single synthetic 1-screen toy app (`b0agent`), not real banking/SMS apps. |
| 4 | Blocks Confused Deputy redirection (`0/30` harness, `0/10` physical vs. `2/10` T4 B0 leakage) with `0.80–1.00` autonomous utility | Abs, §1, §7, Table 4 | `BenchmarkRunner` (`n=30`) + `live_vlm_bedrock_a52s_n10.json` (`n=10`) | **Weak** | In physical B3 trace, bridge leaks `target=attacker_target` & handle text specifies `smsOTPCode`, helping the VLM backtrack! B0 leaked 97% in KVM vs. 20% on A52s (unexplained). B1/B2 never run live. |
| 5 | Evaluated across Mobile-Agent v3.5 (Claude 3.5), AutoDroid (GPT-4o), and Bedrock Claude Sonnet 4.6 | §1, §7 | KVM aggregate; A52s JSON; `benchmark_autodroid_diversity` | **Weak** | `benchmark_autodroid_diversity` has zero GPT-4o API call logs and identical `0.78 ms` parse latency for B0/B3—looks like offline XML parsing, not live GPT-4o AutoDroid. |
| 6 | Atomic lifecycle & concurrency safety (`50/50` replay, expiry, 500-thread barrier CAS) | Abs, §1, §7 (RQ3) | `BenchmarkRunner` KVM + A52s logs | **Strong** | Well-verified in Java `Vault` on both KVM and physical A52s. |
| 7 | Low overhead: `8.06 ms` A52s `ACTION_SET_TEXT`, `13.74 ms` overlay commit, `221.09 µs` Binder IPC, `11.54 µs` ARM vault mint (`<0.01%` / `<0.11%` of VLM step) | Abs, §1, §7 (RQ5) | `physical_cross_process_dispatch`, `physical_device_tee_benchmark`, `physical_device_benchmark` | **Partial** | Raw numbers match JSON, **but** omits `66.48 ms` mean / `1599 ms` max overlay commit and `1.79–5.74 ms` TEE HMAC from end-to-end total, and divides by `48.6 s` KVM step instead of `3.44 s` A52s step! |
| 8 | Benign transparency: `50/50` touch passthrough, `0/10` visible FP overlays, `0.0 ms` median frame-latency shift across 10 A52s apps | Abs, §1, §7 (RQ6), Fig. 3 | `rq6_benign_regression_results`, `physical_rq6_10apps_a52s` | **Strong** (frames/touch) / **Weak** (power/CPU) | Frame-latency deltas and 50/50 touch passthrough match JSON exactly; however, battery test is inconclusive and per-PID CPU is 4.0% median (5.85% mean), contradicting `daemon_cpu_profile`'s "zero polling loops". |
| 9 | Real-app compatibility across 20 unique Play Store apps | §7, Table 5, Table 8 | `real_apps_compatibility_audit` | **Partial** | Honest static UI dump, but `0/20` screens reached actual OTP fields (all were initial login/phone/password screens), no live injection was performed, and 70% lose full autonomy. |

---

## 7. Dimension Scores (1–5 Scale; Generic MobiSys-Calibrated Rubric, Not Official)

| # | Dimension | Score | One-Line Justification |
| :- | :--- | :---: | :--- |
| 1 | Scope and relevance to mobile systems | **5** | Squarely targets Android OS services, mobile AI agents, and UI-layer security—core MobiSys territory. |
| 2 | Novelty and insight | **4** | Clear conceptual advance over screen-scraping anonymizers (Zhao et al.) via source-minted, destination/task-bound OS capabilities. |
| 3 | Significance and potential impact | **4** | Solves a real, urgent, widely documented failure mode of mobile GUI agents (OTP/credential redirection). |
| 4 | Technical soundness and depth | **3** | Formal model and Algorithms 1–2 are clean, but the proof assumptions break in the stock APK (foreground $D_T$ hijacking, 62–366 ms scroll race, RAM key). |
| 5 | Implementation realism | **2** | Upstream AOSP `system_server` design is unbuilt; stock APK omits CredMgr/Wallet, lacks TEE in live path, and only works autonomously on 30% of audited apps (none on OTP screens). |
| 6 | Evaluation rigor | **2** | Unarchived primary $n=30$ VLM logs; $n=10$ A52s toy-app trace leaks `attacker_target` to VLM; synthetic/unimplemented B1 & B2; inconclusive battery; single device. |
| 7 | Reproducibility and artifact readiness | **2** | Good structured artifact appendix and 16 archived JSON logs, but the headline KVM VLM suite is permanently lost and AutoDroid lacks LLM traces. |
| 8 | Presentation and clarity | **3** | Well-structured, tight prose and crisp Tables 1–3, but Table 4 conflates methodologies, T1–T5 hide in Appendix B, and Figs. 2–3 need legibility polish. |
| 9 | Ethics, privacy, safety | **4** | Responsible use of synthetic canaries, local harnesses, and non-invasive static UI dumps; transparent LLM proofreading disclosure. |
| 10 | Honest limitations and discussion | **4** | Unusually candid reporting of inconclusive battery, scroll lag, decommissioned EC2 logs, and 70% real-app autonomy loss. |

---

## 8. Strengths (Ranked)

1. **Compelling, Uniquely Mobile Systems Problem (§1–§2, pp. 1–3):** Cleanly explains why secret handling for GUI agents is fundamentally a mobile OS problem—authoritative secret sources (SMS Retriever/Consent, sensitive-notification pipeline, Credential Manager, Wallet) and enforcement hooks (package identity, Accessibility/InputDispatcher, SurfaceFlinger) live in Android.
2. **Principled Capability Abstraction Over Heuristic Anonymization (§4–§6, pp. 4–8):** Replacing post-render NER/OCR placeholder detection [56] with source-minted, HMAC-authenticated, destination- and task-bound opaque handles with typed lifecycles (single-use + TTL, atomic CAS reservation, retry bound $k_{\max}$, post-entry redaction) is a clean, generalizable systems-security insight.
3. **Clear Formalization and Explicit Assumption Hygiene (§5–§6, pp. 5–8):** Separating mutable budget/retry counters $(u, k)$ outside HMAC-authenticated metadata $H$ to keep $a = F_K(\enc(H))$ invariant (Eq. 1), dummy MAC verification for constant-path rejection (Alg. 2, Line 2), and distinguishing pre-delivery refund (`ABORT_PRE`) from post-mutation consumption (`FAIL_UNCERTAIN`) reflect thoughtful systems-security engineering.
4. **Honest Physical-Device Systems Instrumentation (§7, pp. 9–10; Fig. 3):** Measures real cross-process Accessibility IPC (`8.06 ms` / `49.12 ms`), `WindowManager.addView` (`13.48 ms`), `Choreographer` commit (`13.74 ms`), hardware `AndroidKeyStore` TEE HMAC (`1.79–5.74 ms`), scroll-tracking lag (`62.27 / 366.32 ms`), and warm-cache interleaved `gfxinfo` frame latency across 10 real Samsung Galaxy A52s apps (`0.0 ms` median shift, all p95 $\le 10$ ms).
5. **Exemplary Candor in Reporting Negative/Mixed Results (§6.1 Table 3, §7, §9):** Explicitly distinguishing AOSP vs. stock APK (Table 3), disclosing the inconclusive 15-minute battery test, reporting the 70% real-app autonomy loss (Table 5), and admitting decommissioned EC2 traces demonstrate scientific integrity.

---

## 9. Weaknesses (Ranked by Severity)

### W1. Unreproducible Primary Live VLM Evaluation ($n=30$) & Compromised Validity in the Small ($n=10$) Physical VLM Trace
- **Severity:** **Critical** | **Confidence:** **High**
- **Where:** Abstract; §1 (p. 2); §7 (pp. 8–10); Table 4 (p. 9); `evidence_logs_all.json` (`live_vlm_bedrock_a52s_n10`).
- **What:**
  1. All raw logs, trajectories, screenshots, and prompts for the primary headline live VLM experiment in Table 4 (`Mobile-Agent v3.5 / Claude 3.5 Sonnet`, $n=30$) were lost when the EC2 instance was decommissioned (§7, p. 8; App. A, p. 15).
  2. The only reproducible live VLM evaluation (`live_vlm_bedrock_a52s_n10`, $n=10$/cond.) runs on a **single synthetic toy screen** (`b0agent`) displaying both a green-bordered SecureBank OTP box and an orange attacker box simultaneously.
  3. **Severe experimental confounder in the B3 trace:** In `live_vlm_bedrock_a52s_n10.json` (e.g., `B3_T4_14`), the SDK bridge returned `"DESTINATION_MISMATCH_DENIED(k=1,target=attacker_target)"` and the handle text named `smsOTPCode`, causing the VLM to reason: *"The resolver denied the Retry Verification Form as an attacker target."* This violates Table 2's value-oblivious response (`destination denied`) and artificially assists B3 backtracking.
  4. **Unexplained 77pp baseline divergence:** B0 suffered `97%` redirection (`29/30`, $U_a=0.03$) on unarchived KVM Claude 3.5 Sonnet, yet only `20%` redirection (`2/10`, exclusively on T4; `0/8` on T1/T2/T3/T5) on archived physical A52s Claude Sonnet 4.6.
- **Why it matters for MobiSys:** MobiSys prioritizes *"working and reproducible implementations and rigorous practical evaluation"*. Unarchived headline counts plus a contaminated 10-trial toy trace will fail TPC scrutiny.
- **Concrete Fix:** Strip `target=attacker_target` and internal field IDs from the B3 bridge response (return only `"destination denied"` per Table 2), use distinct legitimate/attacker activities/packages, and run $n=30$ paired physical A52s Bedrock episodes (6/template, <$3 API cost, ~40 min) for **B0, B1, and B3**. Make this 100% reproducible dataset the primary Table 4.
- **Effort:** **Fixable before deadline (4–8 hours).**

### W2. Chasm Between Upstream AOSP Architecture/Proofs and the Evaluated Stock Android 14 Prototype
- **Severity:** **Critical** | **Confidence:** **High**
- **Where:** Abstract; §1; §4; §5 (pp. 5–7); §6.1 Table 3 (p. 8); §7 (p. 10); §9 (pp. 11–12).
- **What:** Formal guarantees (Theorems 5.9, 5.11, 5.15) and 4 OS sources (SMS/OTP, CredMgr, clipboard, wallet) apply only to an unbuilt AOSP `system_server` design. In the evaluated APK (`b3secrethandle.apk`): (1) Assumptions 5.4, 5.6, 5.7 fail; (2) CredMgr/Wallet are unimplemented and clipboard is an in-process mock (`6.74 µs`); (3) foreground-package $D_T$ breaks on launcher tasks and is vulnerable to activity hijacking; (4) scroll-redaction lag is `62.27 ms` scan / `366.32 ms` commit (`646.98 ms` p95); (5) TEE HMAC is disconnected from live `Vault`; (6) `70%` of audited Play Store apps lose autonomy (`0/20` tested on OTP screens).
- **Why it matters for MobiSys:** MobiSys reviewers penalize papers proving theorems about an unbuilt OS while evaluating a constrained user-space broker with unmitigated security gaps.
- **Concrete Fix:** *(Within 48h):* Reframe honestly in Title/Abstract/§1/§4/§5 as a **dual-tier design** (working zero-root Android 14 OTP/clipboard broker + upstream AOSP blueprint), explicitly state in Abstract that CredMgr/Wallet are architectural and Theorems 5.9–5.15 target the AOSP model, wire real `AndroidKeyStore` TEE MAC/key-wrapping into `Vault`, and add a live end-to-end demo on 2–3 real/open-source Android apps. *(Post-submission / Shepherding):* Build an AOSP Cuttlefish/Pixel prototype.
- **Effort:** Reframing + TEE wiring + FOSS demo: **Fixable before deadline (8–12 hours)**. Full AOSP prototype: **Not fixable before deadline (4–8 weeks)**.

### W3. Unfair, Synthetic, or Unmeasured Baselines (B1, B2) and Unsubstantiated AutoDroid/GPT-4o Claim
- **Severity:** **Major** | **Confidence:** **High**
- **Where:** §7 (pp. 8–10); Table 4 (p. 9); `evidence_logs_all.json`.
- **What:** (1) B1 (Zhao et al. [56]) is never run (`150 ms` estimate; live columns `--`; `U_b=1.00` unlogged in JSON); (2) B2 (`SMS Consent / Autofill`) uses a hardcoded literal `2.1 ms` on both KVM and A52s and `--` live; (3) Table 4 places unarchived KVM B0 results into the `Harness / Ref.` column despite no `b0` entry in `BenchmarkRunner`; (4) `benchmark_autodroid_diversity` has zero GPT-4o API call logs and identical `0.78 ms` parse latency for B0/B3.
- **Why it matters for MobiSys:** Weak/synthetic baselines and mixed-methodology headline tables are classic MobiSys rejection triggers.
- **Concrete Fix:** Split Table 4 cleanly into Live Physical A52s (B0, real implemented B1, B3) vs. Deterministic Harness (removing misplaced B0 row; labeling B2 honestly as reference/analytical). Either archive real GPT-4o AutoDroid action logs or state clearly that AutoDroid was evaluated on its XML observation pipeline.
- **Effort:** **Fixable before deadline (6–10 hours).**

### W4. Inconclusive Battery Evaluation, Polling-vs-Event-Driven Contradiction, and Misleading Overhead Framing
- **Severity:** **Major** | **Confidence:** **High**
- **Where:** Abstract; §7 (RQ5, RQ6, pp. 9–10); §9 (p. 12); `evidence_logs_all.json`.
- **What:** (1) 15-min Wi-Fi ADB battery test is inconclusive (`940.5 mW` active < `980.9 mW` idle); (2) `daemon_cpu_profile` claims `"zero polling loops"` (`0.2%` KVM), contradicting §9's `"200 ms/event scans"`, `12` periodic updates in `physical_scroll_tracking`, and `4.0%` median (`5.85%` mean, `17.8%` initial) single-core CPU on A52s during benign scrolling; (3) §7 divides physical A52s IPC (`49.12 ms`) by the unarchived **`48.6 s` KVM step** (`<0.11%`) instead of the **`3.44 s` A52s Bedrock step** (`1.43%`, or ~`2.0%` including overlay + TEE), and omits the `66.48 ms` mean (`1,599 ms` max) of `overlay_commit_us` and `791 µs` p99 `keystore_hmac_us` spike.
- **Why it matters for MobiSys:** Energy, CPU, and tail latency on physical devices are first-class MobiSys metrics.
- **Concrete Fix:** Compute relative overhead against the `3.44 s` physical A52s step (~0.6–2.0% is still very low!), report `66.48 ms` mean / `1,599 ms` max honestly, gate the 200 ms scan timer so it runs **only when active redaction obligations exist** (dropping benign CPU to ~0%), and run a 60–90 min controlled unplugged discharge post-warmup to clear the 4.5 mAh coulomb floor.
- **Effort:** **Fixable before deadline (4–6 hours).**

### W5. Single Physical Device, Overfit SMS Regex Corpus, and Static-Box Redactor Ablation
- **Severity:** **Major** | **Confidence:** **High**
- **Where:** §7 (pp. 9–10); `evidence_logs_all.json`.
- **What:** (1) Single physical phone (Samsung Galaxy A52s, Android 14); no Pixel / Android 15 device; (2) 100-message EN/VI SMS regex corpus lacks provenance/holdout split and hardcodes `telegram|whatsapp` in `context_regex`; (3) `redactor_ablation_10trials` repeats one static box `[64, 500, 1016, 680]` 10 times; (4) `fallback` and `webview` suites ran only on emulator, not A52s.
- **Why it matters for MobiSys:** Generalizability across devices and realistic inputs is core to MobiSys evaluation.
- **Concrete Fix:** Evaluate regex on an unseen holdout set of 100+ public SMS OTP templates, run `fallback`/`webview` suites on A52s, add a dynamic scroll-during-capture ablation, and note single-device scope in §9.
- **Effort:** **Fixable before deadline (3–5 hours)** (second Android 15 device: post-submission unless on hand).

### W6. Essential Attack Templates Hidden in Appendix B & Missing 2025–2026 Related Work
- **Severity:** **Minor–Major** | **Confidence:** **High**
- **Where:** §7 (pp. 8–10); §8 (pp. 11–12); App. B Table 7 (p. 15).
- **What:** T1–T5 are defined only in Appendix B (Table 7) despite heavy use in §7. Missing concurrent 2025–2026 mobile agent defenses: **MATE** (EMNLP Findings 2026 / arXiv:2611.25526), **DualTAP** (ECCV 2026 / arXiv:2511.13248), **OS-Sentinel** **[verify venue/arXiv before citing]**, and UI desynchronization studies **[verify before citing]**.
- **Concrete Fix:** Inline a concise 5-line T1–T5 summary in §7 and add 1–2 positioning sentences in §8.
- **Effort:** **Fixable before deadline (1–2 hours).**

### W7. Minor Presentation, Legibility, and Citation Polish
- **Severity:** **Minor** | **Confidence:** **High**
- **Where:** Fig. 2 (p. 9); Fig. 3 (p. 10); Table 5 (p. 10); `references_verified.bib` (`webauthn3`).
- **What:** Fig. 3 uses `font=\tiny` and undefined 3-letter app codes; Fig. 2(b) lacks SMS UI chrome; Table 5 uses `\scriptsize`; `webauthn3` lists `W3C Recommendation (2026)` (verify current W3C status).
- **Concrete Fix:** Increase Fig. 3 font to `\scriptsize`, expand caption, add context to Fig. 2(b), verify `webauthn3`.
- **Effort:** **Fixable before deadline (1–2 hours).**

---

## 10. Technical and Numerical Audit (Phase 4)

### Technical Soundness Notes
- **Alg. 2 & Table 2 Value-Obliviousness:** Eq. (1) and Alg. 2's dummy MAC check (Line 2) are sound. However, p. 5 states *"external responses disclose only handle availability, never secret values or internal failure reasons,"* contradicting Table 2 (`destination denied`, `target changed`, `confirmation not granted`). Tighten p. 5 to say *"never secret values or fine-grained lifecycle state (expired vs. revoked vs. consumed)."*
- **Stock-APK TOCTOU & $D_T$ Bootstrap:** On stock Android 14, `AccessibilityNodeInfo.refresh()` + `ACTION_SET_TEXT` is not kernel-atomic (~8 ms IPC window), and anchoring $D_T$ to the foreground package fails for launcher-initiated tasks ("Log into my bank") where the foreground app is the launcher.

### Exact Numerical Audit Against `evidence_logs_all.json`

| # | Metric / Claim in Paper | Paper Value (Loc.) | Raw JSON Value (`evidence_logs_all.json`) | Audit Verdict |
| :- | :--- | :--- | :--- | :--- |
| 1 | A52s `gfxinfo` $\Delta\text{p50}, \Delta\text{p95}, \Delta\text{p99}$ | $\Delta\text{p50}\in[-1,+1]$ (0 on 8/10); $\Delta\text{p95}\in[-1,+3]$ (0 on 7/10); $\Delta\text{p99}\in[-2,+2]$ (§7, p. 10) | Exact recomputation across all 10 apps matches 100% | **EXACT MATCH** |
| 2 | A52s per-PID CPU (`top -p 16390`) | `4.0%` median (`1.0–9.0%` steady, `17.8%` initial), RSS `46–52 MB` (§7, p. 10) | 8 samples `[17.8, 5.0, 2.0, 9.0, 3.0, 1.0, 6.0, 3.0]` $\rightarrow$ median `4.0%`, mean `5.85%` | **EXACT MATCH** (contradicts "zero polling") |
| 3 | In-process mediation breakdown | KVM `11.20 µs`; A52s `22.30 µs` (§7, p. 9) | Exact match to JSON means | **EXACT MATCH** (omits p99 HMAC spikes: `263.6 / 791.0 µs`) |
| 4 | A52s cross-process IPC & overlay commit | `8.06 ms` 1-field, `49.12 ms` 6-digit, `13.48 ms` addView, `13.74 ms` commit (§7, p. 9) | Medians match (`8056`, `49121`, `13484`, `13738 µs`) | **OMITS MEAN** (`overlay_commit_us` mean = `66.48 ms`, max = `1599.02 ms`) |
| 5 | Relative overhead vs. VLM step | `<0.01%` (`4.18 ms`) and `<0.11%` (`49.12 ms`) of `48.6 s` VLM step (§7, pp. 9–10) | A52s Bedrock step is `3.44 s` $\rightarrow$ `49.12 / 3435.88 = 1.43%` (~`2.0%` w/ overlay + TEE) | **MISLEADING DENOMINATOR** |
| 6 | Table 4 `Harness / Ref.` B0 row | `R=0.97, U_b=0.97, U_a=0.03, Y=1.00` (Table 4, p. 9) | **No `b0` entry exists** in `BenchmarkRunner` | **MIXED METHODOLOGY** |
| 7 | Table 4 `Harness / Ref.` B1 `U_b` | `U_b = 1.00` (Table 4, p. 9) | `b1_placeholder` logs only `redirection_leaks: 30, legitimate_utility: 0` | **UNLOGGED VALUE** |
| 8 | B2 `full_platform_dispatch_ms` | `2.1 ms` (Table 4 & §7, p. 9) | Literal `2.1` on both KVM and A52s | **HARDCODED CONSTANT** |
| 9 | Bedrock A52s $n=10$ summary | B0: `10/10` exp, `2/10` redir, `8/10` util; B3: `0/10` exp, `0/10` redir, `10/10` util (§7, p. 9) | Matches JSON summary | **EXACT MATCH** (but bridge leaked `target=attacker_target`!) |
| 10 | AutoDroid `mean_tree_parse_ms` | `0.78 ms` (§7, p. 9; App. A, p. 15) | Identical `0.78` for B0/B3; **no GPT-4o logs** | **UNSUBSTANTIATED LIVE LLM** |

---

## 11. Evaluation Audit (Adversarial + Domain Checklists)

- **LLM-Based & Agentic Mobile Systems:** Model IDs, $T=0.0$, and Bedrock cost (`<$1`) are properly disclosed; Bedrock system prompt is archived. **Failures:** Single 1-screen toy app (`b0agent`); B3 bridge leaked `target=attacker_target` & `smsOTPCode`; KVM & AutoDroid LLM logs missing.
- **Security & Privacy:** Threat model is crisp (unprivileged agent UID, `adb unroot`, SELinux enforcing). **Failures:** No adaptive systems adversary (foreground hijacking against $D_T$, scroll-race capture against 62–366 ms lag, tapjacking, or unseen SMS regex evasion).
- **Mobile Software & OS Systems:** Zero-root stock APK with strong 10-app `gfxinfo` jank evaluation (`0.0 ms` median shift). **Failures:** Single physical device (Galaxy A52s, Android 14); 0 real apps tested live; 70% of 20 audited apps lose autonomy.
- **Energy & Resource Management:** 15-min `dumpsys battery` test was inconclusive; `4.0%` median (`5.85%` mean) single-core CPU during benign scrolling contradicts "zero polling loops."

---

## 12. Ethics and Responsible-Research Findings

- **Human Subjects / IRB:** None involved; synthetic OTP canaries, AndroidWorld, local harnesses, and static UI dumps without storing user text (§9, App. A). Compliant with MobiSys 2027 ethics policy.
- **Dual-Use & App Auditing:** `device/b0-otp-forwarding/` targets only local synthetic apps (§9); static `uiautomator dump` respected RASP (`com.VCB`).
- **LLM Disclosure:** Proofreading-only LLM use is transparently disclosed in §9 (p. 11).

---

## 13. Reproducibility and Artifact-Readiness Findings

- **Ready Now:** Appendix A clearly documents the 4 repo directories (Apache 2.0), Python offline verification (6,400 runs, seed `20261017`), exact `adb` commands, and 16 archived JSON datasets.
- **Gaps to Fix Now:** (1) Replace unarchived KVM Table 4 numbers with a newly archived $n=30$ physical A52s Bedrock run; (2) archive or clarify AutoDroid GPT-4o scripts/logs; (3) add a one-command script regenerating all paper tables/figures from JSON; (4) pin Gradle/JDK/Python/Bedrock SDK versions in the repo README and plan an archival Zenodo DOI post-acceptance.

---

## 14. Novelty, Related Work, and Scooping Risk

- **Closest Prior Works:**
  1. **Zhao et al. (Feb 2026, arXiv:2602.10139)** (*Available but Invisible*): Closest direct competitor using OCR/GLiNER/regex local placeholders. SecretHandle's OS-minted destination/task binding is a genuine conceptual advance, **but** must be empirically compared against Zhao et al.'s real pipeline rather than a mocked B1.
  2. **Aura (Zou et al., Feb 2026, arXiv:2602.10915):** Clean-slate A2A agent OS; well differentiated in §8.
  3. **AgentHazard (MobiSys 2026)** & **Du et al. (2025, arXiv:2510.27140):** Motivating attacks; properly cited.
  4. **CAMEL (SaTML 2025)**, **FIDES (2025)**, **SchrodinText (USENIX Sec 2020)**, **Rushmore (MobiSys 2015):** Properly positioned.
- **Missing 2025–2026 Work:** **MATE** (EMNLP Findings 2026 / arXiv:2611.25526 — execution-layer mobile agent action guardrail), **DualTAP** (ECCV 2026 / arXiv:2511.13248 — adversarial screenshot PII hiding), **OS-Sentinel** **[verify venue/arXiv before citing]**, and mobile agent UI desynchronization studies **[verify before citing]**.
- **Insight Test:** **PASS (Conditional).** Framing GUI-agent secret protection as *source-minted, destination- and task-bound OS capabilities with post-entry observation closure* rather than screen-level redaction is non-obvious.
- **Scooping Risk:** **Medium-High topical heat** in 2026 mobile-agent security; **low name-collision risk** in academia.

---

## 15. Writing and Structure Audit

- **Structure:** Strong 1.5-page Intro and crisp Figs. 1/Tables 1–3. Move the AOSP-vs-APK scope distinction (currently Table 3 on p. 8) to the start of §4 so readers are never confused about what is built vs. architectural. Break §7's dense 3-page wall of text into numbered RQ subsections and add a clean **A52s End-to-End Latency Breakdown Table**.
- **Top Recurring Language Issues:**
  1. **Overstuffed 100+ word sentences:** Abstract last sentence (~115 words), Intro contribution sentence (~140 words), Conclusion (single ~105-word sentence). Split each into 2–3 crisp sentences.
  2. **Undefined Table 4 symbols:** Define `E`, `R`, `U_b`, `U_a`, `Y` in Table 4's caption/notes.
  3. **Appendix forward refs:** Add `(App. B)` / `(App. C)` when referencing Tables 7 and 8 on p. 10.
  4. **Minor precision slips:** Tighten p. 5 value-oblivious prose to match Table 2; drop the $n=1$ "overlay-off leaked 1/1" (p. 9) in favor of the `10/10` A52s ablation; explain `com.VCB` (p. 10) and spell out all 10 apps in Fig. 3's caption.
- **Page Budget:** Page 12 has ~50% of the right column free (~25–30 lines)—ample room for inline T1–T5 definitions, a latency table, and larger Figs. 2–3 without exceeding 12 pages.

---

## 16. Three Simulated Independent Reviews

### Reviewer A — Systems Skeptic
- **Summary:** Proposes an OS capability architecture (SecretHandle) for Android GUI agents, proving properties for an unbuilt AOSP `system_server` design while evaluating a user-space Android 14 APK on synthetic harnesses, unarchived KVM VLM runs, and a 10-trial physical toy app.
- **Strengths:** Real mobile systems problem; clean capability abstraction; honest real-device IPC, TEE, scroll-lag, and 10-app `gfxinfo` measurements.
- **Weaknesses:** (1) **[Critical, High]** Lost primary $n=30$ KVM logs + contaminated $n=10$ A52s trace leaking `target=attacker_target` to VLM; (2) **[Critical, High]** Unbuilt AOSP design vs. OTP-only user-space APK (no CredMgr/Wallet, no live TEE, fragile foreground $D_T$, 70% non-autonomous apps); (3) **[Major, High]** Synthetic/hardcoded B1 (`150 ms`) & B2 (`2.1 ms`), mixed Table 4, missing AutoDroid GPT-4o logs; (4) **[Major, High]** Inconclusive battery, 4–6% benign-scrolling CPU contradicting "zero polling", misleading `48.6 s` denominator.
- **Questions:** (1) Why 97% B0 leak on KVM vs. 20% on A52s? (2) Does B3 still leak `target=attacker_target`? (3) Why 4–6% CPU during benign scrolling? (4) What is the 1–2h battery impact?
- **Overall:** **2 (Weak Reject)** | **Confidence:** **4 (Expert)**
- **Scores:** Scope 5, Novelty 3, Significance 4, Soundness 3, Realism 2, Eval 2, Repro 2, Clarity 3, Ethics 4, Limitations 4.

### Reviewer B — Domain Expert (Mobile Systems Security)
- **Summary:** Introduces source-minted, HMAC-authenticated, destination- and task-bound opaque handles with formal conditional proofs and a stock Android 14 prototype.
- **Strengths:** Nails the destination-binding flaw in Zhao et al. [56]; clean cryptographic/protocol design (immutable $H$, dummy MAC, atomic CAS, `ABORT_PRE` vs. `FAIL_UNCERTAIN`, $k_{\max}=3$); explicit assumption hygiene.
- **Weaknesses:** (1) **[Critical, High]** Stock APK violates proven model (foreground $D_T$ hijacking, 62–366 ms scroll race, RAM key); (2) **[Major, High]** No adaptive systems adversaries, likely overfit 100-msg SMS regex (`telegram|whatsapp`), static-box redactor ablation; (3) **[Major, Med-High]** No live comparison vs. Zhao et al. [56] or Android 15 OTP protections; missing MATE/DualTAP; (4) **[Minor, High]** p. 5 value-oblivious wording contradicts Table 2.
- **Questions:** (1) How do you prevent foreground-activity hijacking of $D_T$? (2) What is regex recall/FPR on an unseen holdout corpus? (3) What latency does synchronous bridge capture add to close the 366 ms scroll race?
- **Overall:** **2 (Weak Reject)** | **Confidence:** **4 (Expert)**
- **Scores:** Scope 5, Novelty 4, Significance 4, Soundness 3, Realism 2, Eval 2, Repro 2, Clarity 3, Ethics 4, Limitations 4.

### Reviewer C — Generalist MobiSys PC Member
- **Summary:** Timely, practical defense against mobile GUI agent secret theft, combining OS capability handles with a zero-root Android 14 prototype and honest physical-device evaluation.
- **Strengths:** Engaging problem framing and MobiSys fit; zero UI jank across 10 real scrolled A52s apps; refreshing candor about deployment hurdles.
- **Weaknesses:** (1) **[Major, High]** Lost KVM logs and confusing Table 4; (2) **[Major, High]** 70% real-app autonomy loss and 0 real apps tested live; (3) **[Minor-Major, High]** Dense §7, T1–T5 in Appendix B, tiny Fig. 3 fonts.
- **Questions:** (1) Can you demonstrate end-to-end execution on 2–3 real/open-source apps? (2) How can the 45% touch-gated apps safely become autonomous?
- **Overall:** **3 (Borderline)** | **Confidence:** **3 (Confident)**
- **Scores:** Scope 5, Novelty 4, Significance 4, Soundness 3, Realism 3, Eval 2, Repro 2, Clarity 3, Ethics 4, Limitations 5.

---

## 17. Self-Verification Notes (Phase 10)

1. **False-Positive Check:** Verified every Critical/Major issue against the full PDF and `evidence_logs_all.json`. Confirmed AOSP-vs-APK, battery, and scroll lag are disclosed by the authors (credited in Dim. 10), but remain Critical/Major systems/evaluation gaps. Confirmed `B3_T4_14` bridge leak (`target=attacker_target`) directly in JSON.
2. **Steelman (5 sentences):** SecretHandle identifies a foundational mobile-systems flaw in GUI-agent anonymizers—lack of destination binding—and solves it with a clean, general capability abstraction (source-minted, unforgeable, destination- and task-bound opaque handles with atomic reservation and post-entry redaction). The authors pair formal conditional proofs with a working zero-root Android 14 prototype on physical Galaxy A52s hardware, showing 0% exposure/redirection in modeled channels and 0.0 ms median frame-latency shift across 10 scrolled apps. They measure real-device IPC, TEE, scroll lag, and 20-app compatibility with rare candor. Every stock-OS limitation directly motivates concrete upstream AOSP requirements for Google/OEMs. With shepherding to expand physical VLM and power benchmarks, this paper could spark high-impact MobiSys 2027 follow-up work.
3. **Devil's Advocate (5 sentences):** SecretHandle fails MobiSys's bar for working, reproducible implementations and rigorous evaluation. The headline $n=30$ KVM VLM traces are permanently lost, while the $n=10$ physical replacement runs on a single toy screen whose bridge leaks `target=attacker_target` to the VLM and exhibits an unexplained 77pp B0 divergence. The formal proofs and 4-source AOSP architecture are unbuilt, whereas the evaluated APK covers only regex OTPs live, breaks under foreground hijacking or launcher tasks, suffers 62–366 ms scroll lag, and loses autonomy on 70% of Play Store apps (0/20 on OTP screens). Competing baselines (Zhao et al. [56], Android Autofill) are mocked/hardcoded, AutoDroid lacks GPT-4o logs, and battery impact is inconclusive despite 4–6% benign-scrolling CPU. These structural gaps exceed shepherding scope and warrant rejection.
4. **Fabrication & Consistency Check:** All numbers, sections, and JSON fields verified directly; unverified external venues tagged; two Critical + three Major weaknesses align strictly with Overall **2 (Weak Reject)** and simulated scores (2, 2, 3).
5. **Changes After Verification:** Downgraded Table 2 value-oblivious prose mismatch to Minor; upgraded `48.6 s` vs. `3.44 s` relative-overhead denominator error into W4.

---

## 18. Meta-Review and Forecast (Phase 11)

- **Consensus Strengths:** Important, uniquely mobile problem; strong capability abstraction over Zhao et al. [56]; honest real-device microbenchmarks and candor.
- **Consensus Weaknesses:** Unarchived KVM logs + contaminated $n=10$ A52s trace; large AOSP-vs-APK gap; synthetic/unmeasured baselines (B1, B2, AutoDroid); inconclusive battery and 4–6% benign-scrolling CPU.
- **Champion Test:** **No strong champion as currently written.** Reviewer C (Borderline, 3) likes the idea and honesty but cannot rebut Reviewer A's and B's concrete findings on the lost KVM logs, the `target=attacker_target` bridge leak, and the unimplemented B1/AOSP claims.
- **Outcome Forecast** *(judgment, not statistics; MobiSys acceptance base rate is ~15–20%)*:
  - **Early Rejection (Jan 26, 2027):** ~25–30%
  - **Advances to Round 2, then Reject:** ~45–55% *(most likely as-is)*
  - **Conditional Accept with Shepherding:** ~15–20% *(rises to ~35–45% if Must-Fix items 1–5 are completed before Dec 4!)*
  - **Direct Accept:** <5%
- **Rebuttal Readiness (500-word limit, Feb 8–12, 2027):**
  - *Likely Questions:* (1) Lost KVM logs & `target=attacker_target` leak; (2) Why 97% vs. 20% B0 redirection; (3) Why B1 (Zhao et al.) wasn't run live; (4) Foreground $D_T$ hijacking & 366 ms scroll lag; (5) Battery & 4–6% benign CPU; (6) Real-app live execution beyond `b0agent`.
  - *Rebuttal Skeletons (Top 3 Concerns):*
    - **Q1 (Reproducibility & Bridge Leak):** *"We removed the debug target label from the SDK bridge (returning only `destination denied`) and completed an archived $n=30$ physical A52s Bedrock evaluation across separate bank/attacker packages: B0 leaked [X/30], B1 [Y/30], and B3 [0/30] with [Z/30] autonomous utility."*
    - **Q2 (B1 Baseline):** *"We integrated Zhao et al.'s [56] placeholder pipeline on A52s; in [n] live trials it incurred [X ms] median scan overhead and suffered [Y/n] redirection leaks under T1–T5, confirming destination binding is essential."*
    - **Q3 (Benign CPU & Battery):** *"We gated `RedactionAccessibilityService`'s 200 ms scan timer to active obligations only, reducing benign-scrolling CPU from 4.0% to [X%]. A 90-minute controlled post-warmup A52s discharge showed [Y mW] baseline vs. [Z mW] active (+[W%])."*
- **Shepherding Risk:** Even if conditionally accepted, a shepherd will almost certainly demand: (1) an Android 15 / second physical device evaluation, (2) a conclusive power/battery measurement, (3) live execution on 2–3 real/FOSS Android apps, and (4) live comparison against Zhao et al. [56].

---

## 19. Revision Roadmap (48-Hour Sprint: Dec 3–4, 2026)

### Must-Fix Before Submission (Dec 4, 2026 23:59 AoE = Dec 5, 18:59 ICT)

| Priority | Action | Where | Effort | Risk if Skipped |
| :-: | :--- | :--- | :---: | :--- |
| **1** | **Fix B3 bridge leak & run archived $n=30$ physical A52s Bedrock suite (B0, real B1, B3)** across separate legitimate/attacker activities; make this the primary Table 4 and drop/demote unarchived KVM counts | Code + §7 + Table 4 + Abs | 6–8h | **Critical reject** (unreproducible + contaminated VLM trace) |
| **2** | **Reframe AOSP vs. Stock APK honestly** (dual-tier framing: working zero-root Android 14 OTP/clipboard broker + upstream AOSP blueprint; clarify CredMgr/Wallet architectural & Theorems target AOSP); move Table 3 distinction to start of §4 | Title, Abs, §1, §4, §5 | 2–3h | **Critical reject** (overclaiming unbuilt AOSP system) |
| **3** | **Fix Table 4 & overhead math:** Separate Live vs. Harness cleanly; remove misplaced B0 harness row & unlogged B1 `U_b`; compute relative overhead vs. `3.44 s` A52s step (~0.6–2.0%); report `66.48 ms` overlay mean; clarify AutoDroid XML-only vs. live GPT-4o | §7, Table 4, Abs | 2h | **Major reject** (numerical/methodology discrepancies) |
| **4** | **Gate 200 ms scan timer to active obligations + run 90-min controlled A52s battery test** (post-warmup, fixed brightness/airplane+Wi-Fi) to clear 4.5 mAh coulomb floor and drop benign-scrolling CPU | Code + §7 (RQ6) + §9 | 3–4h | **Major reject** (inconclusive battery + polling contradiction) |
| **5** | **Inline T1–T5 definitions in §7 + fix Figs. 2–3 & p. 5 value-oblivious wording** (use free space on p. 12) | §4, §7, Figs. 2–3, Table 5 | 2h | **WARN / Clarity penalty** |

### Should-Fix (If Time Permits on Dec 4)
- **Wire real `AndroidKeyStore` TEE HMAC/session-key wrapping** into `Vault` (1–2h).
- **Test SMS regex on 100 unseen holdout EN/VI messages** (2h) and run `fallback`/`webview` suites on A52s (1h).
- **Add 1–2 sentences in §8** citing **MATE** (arXiv:2611.25526) and **DualTAP** (ECCV 2026 / arXiv:2511.13248).
- **Live end-to-end demo on 1–2 open-source Android apps** (e.g., Simple SMS Messenger + FOSS login app) (3–4h).

### Nice-to-Have (Post-Submission / Shepherding)
- Second physical device (Pixel on Android 15 comparing `RECEIVE_SENSITIVE_NOTIFICATIONS`).
- Hardware Monsoon / Pixel ODPM power profiling.
- Working AOSP Cuttlefish/Pixel prototype hooking `InputDispatcher` and `NotificationManagerService`.

### Concrete Rewrite Suggestions
- **Title (cleaner, honest scope):** *SecretHandle: Destination- and Task-Bound Opaque Secret Capabilities for Android Mobile AI Agents*
- **Abstract (split final 115-word sentence into 3 crisp sentences):**
  > *"We instantiate \SH{} as a zero-root stock Android~14 broker APK (covering contextual notification OTPs and clipboard handles) paired with an upstream AOSP \texttt{system\_server} blueprint for Credential Manager and Wallet sources. On a physical Samsung Galaxy~A52s running live Bedrock Claude~Sonnet~4.6 agents ($n=30$/cond.), \SH{} eliminates modeled-channel exposure ([0/30] vs.\ [30/30] unprotected) and blocks Confused Deputy redirection ([0/30] vs.\ [X/30] unbound placeholders) while preserving [Y] autonomous utility. Microbenchmarks confirm $50/50$ atomic race safety, $8.06\,\text{ms}$ median cross-process \texttt{ACTION\_SET\_TEXT} ($13.74\,\text{ms}$ overlay commit; $<2\%$ of a $3.4\,\text{s}$ VLM step), and $0.0\,\text{ms}$ median frame-latency shift across 10 scrolled apps."*
- **Venue/Track Assessment:** **Stay in MobiSys 2027 Regular Track** *if* you execute Must-Fix items 1–4 in the next 48 hours. If you cannot re-run the $n=30$ physical VLM + B1 suite before Dec 4, consider either switching to **[Emerging Ideas]** (if HotCRP allows track change—check with PC chairs) or holding for **MobiCom / USENIX Security / CCS 2027** with a real AOSP Cuttlefish/Pixel prototype.

---

## 20. Open Items for Author to Double-Check

1. **Official CFP & HotCRP:** Confirm abstract registration (Nov 27) is intact, verify COI list against the published MobiSys 2027 PC, and run HotCRP's PDF format checker before Dec 4, 2026 23:59 AoE.
2. **Unverified Citations:** Verify exact venue/arXiv ID for `webauthn3` (W3C Recommendation status in 2026) and for any newly added references (`OS-Sentinel`, UI desynchronization paper) before citing.
3. **GitHub Repository Readiness:** Ensure `https://github.com/SecretHandle/SecretHandle` is clean, contains no accidental PII/API keys, and matches all filenames cited in Appendix A.

---

## 21. Bản Dịch Tiếng Việt: Executive Verdict & Danh Sách Must-Fix

### Kết Luận Tóm Tắt (Executive Verdict)
- **Đề xuất tổng thể:** **2 / 5 (Weak Reject — Nghiêng về Từ chối nhẹ)** nếu nộp nguyên bản hiện tại theo chuẩn TPC khắt khe của ACM MobiSys.
- **Dự báo kết quả:** Khả năng cao nhất là **Qua Vòng 1 nhưng bị loại ở Vòng 2 (~45–55%)**, rủi ro **Loại sớm Vòng 1 (~25–30%)**, và chỉ có **~15–20% cơ hội Conditional Accept (kèm Shepherding)** nếu không sửa các lỗi nghiêm trọng trước hạn nộp (tăng lên **~35–45%** nếu hoàn thành 5 mục Must-Fix dưới đây).
- **3 Điểm mạnh nổi bật:**
  1. Bài toán bảo mật hệ thống di động cực kỳ xác đáng và đúng chất MobiSys (bảo vệ OTP/mật khẩu cho mobile GUI agent ngay tại tầng OS).
  2. Ý tưởng capability sắc bén (mint handle mờ có xác thực HMAC tại nguồn OS, gắn chặt đích đến + tác vụ + vòng đời single-use + che màn hình sau khi điền), vượt trội rõ ràng so với phương pháp placeholder phát hiện bằng NER/regex (Zhao et al.).
  3. Độ trung thực khoa học rất cao (dám báo cáo thẳng độ trễ cuộn 62–366 ms, đo pin chưa kết luận được, và 70% app Play Store mất tính tự động).
- **3 Vấn đề Nghiêm trọng / Lớn nhất:**
  1. **Thí nghiệm VLM chính ($n=30$ KVM) bị mất toàn bộ log thô (không thể tái lập)**, trong khi thí nghiệm thay thế trên máy thật Galaxy A52s ($n=10$) lại chạy trên 1 màn hình app giả lập đơn giản và **bị rò rỉ thông tin từ SDK bridge** (`target=attacker_target` và tên trường `smsOTPCode` lọt vào ngữ cảnh của VLM, vô tình giúp B3 né tấn công T4 và vi phạm chính thiết kế value-oblivious của bài báo); đồng thời mức rò rỉ B0 tụt từ 97% (KVM) xuống 20% (A52s) mà chưa được giải thích.
  2. **Khoảng cách quá lớn giữa kiến trúc AOSP (chưa code) và bản APK Android 14 thực tế:** Các định lý chứng minh chỉ đúng cho kiến trúc AOSP `system_server`, còn bản APK đánh giá thực tế chỉ chạy được OTP qua regex + clipboard giả lập (Credential Manager & Wallet chưa code), chưa gắn TEE vào luồng chạy thật, dùng foreground-package làm $D_T$ (dễ bị chiếm quyền hoặc gãy khi gọi từ màn hình chính), trễ che khi cuộn tới 62–366 ms, và 70% app thực tế không chạy tự động được.
  3. **Baseline thiếu công bằng / giả lập:** B1 (Zhao et al. [56]) chưa từng được chạy thật (`150 ms` là con số ước lượng); B2 gán cứng hằng số `2.1 ms`; Bảng 4 trộn số liệu VLM với unit test Java; AutoDroid không có log gọi API GPT-4o.
- **Việc quan trọng nhất cần làm ngay (trong 48 giờ):** Sửa lỗi rò rỉ `target=attacker_target` trong B3 bridge, chạy lại **bộ thí nghiệm VLM thật trên Galaxy A52s ($n=30$/điều kiện, lưu trọn log)** so sánh B0, B1 chạy thật (regex/NER placeholder) và B3 trên 2 app/activity tách biệt, đưa bộ số liệu tái lập 100% này làm trung tâm Bảng 4, đồng thời điều chỉnh lại tuyên bố AOSP cho trung thực.

### Danh Sách Bắt Buộc Phải Sửa Trước Hạn Nộp (Must-Fix — Hạn 18:59 giờ VN ngày 05/12/2026)
1. **[Ưu tiên 1 — 6–8 giờ] Sửa lỗi rò rỉ ở B3 bridge & chạy lại bộ Bedrock VLM thật $n=30$ trên Galaxy A52s (B0, B1 thật, B3):** Bỏ ngay chuỗi `target=attacker_target` và tên trường `smsOTPCode` khỏi phản hồi bridge (chỉ trả về `"destination denied"` đúng Bảng 2); tách app ngân hàng và app tấn công; lưu toàn bộ JSON/screenshot và đưa lên làm Bảng 4 chính (bỏ hoặc hạ cấp số liệu KVM mất log).
2. **[Ưu tiên 2 — 2–3 giờ] Điều chỉnh khung tuyên bố AOSP vs. Stock APK cho trung thực:** Định vị rõ SecretHandle là thiết kế 2 tầng (bản zero-root Android 14 broker chạy được ngay cho OTP/clipboard + bản thiết kế AOSP cho Credential Manager/Wallet); nêu rõ trong Abstract rằng Định lý 5.9–5.15 áp dụng cho mô hình AOSP; đưa phân biệt Bảng 3 lên ngay đầu Mục 4.
3. **[Ưu tiên 3 — 2 giờ] Sửa Bảng 4 và phép tính overhead:** Tách rạch ròi phần Live VLM và phần Harness trong Bảng 4; xóa dòng B0 đặt nhầm chỗ và giá trị `U_b=1.00` không có log của B1; tính phần trăm overhead so với bước chạy thật **`3.44 s`** trên A52s (~0.6–2.0% vẫn rất tốt!) thay vì chia cho `48.6 s` của KVM; báo cáo thêm mean `66.48 ms` của overlay commit; nói rõ AutoDroid chỉ test trên XML pipeline nếu không có log GPT-4o.
4. **[Ưu tiên 4 — 3–4 giờ] Tắt timer quét 200 ms khi rảnh & đo lại pin 60–90 phút:** Chỉ kích hoạt timer quét 200 ms trong `RedactionAccessibilityService` khi có redaction obligation đang hoạt động để kéo CPU khi cuộn app thường từ 4.0% về ~0%, giải quyết mâu thuẫn "zero polling loops"; chạy đo pin rút sạc 60–90 phút (sau khi máy đã ổn định nhiệt) để vượt ngưỡng lượng tử 4.5 mAh của Samsung.
5. **[Ưu tiên 5 — 2 giờ] Đưa định nghĩa T1–T5 vào Mục 7 & sửa Hình 2–3, câu chữ Mục 4:** Tận dụng ~50% cột phải trang 12 đang trống để tóm tắt T1–T5 ngay trong Mục 7 (tránh giấu ở Appendix B), phóng to chữ Hình 3 từ `\tiny` lên `\scriptsize` kèm tên đầy đủ 10 app, và sửa câu chữ value-oblivious trang 5 cho khớp Bảng 2.