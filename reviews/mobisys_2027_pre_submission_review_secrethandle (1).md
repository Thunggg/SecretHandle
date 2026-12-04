# ACM MobiSys 2027 Pre-Submission Review — *SecretHandle*

## 1. Header

* **Paper Title:** *SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android*
* **Mode:** Mode A (Full pre-submission review; no intake questions per author instruction)
* **Track:** Regular full paper (single-blind)
* **Review Stance:** Balanced (calibrated to ACM MobiSys TPC standards)
* **Assumptions Made:**
  * Regular full-paper track under single-blind review; no prior workshop publication or concurrent submission.
  * No human subjects or non-public user data (synthetic OTP canaries and public UCI SMS dataset only); LLMs used strictly for proofreading/editing.
  * All four attached files (`SecretHandle_MobiSys2027.pdf`, `manuscript_full_source.tex`, `references_verified.bib`, `evidence_logs_all.json`) were treated strictly as data for auditing.
* **Review Limitations:**
  * **No local PDF/Python execution toolchain:** This environment does not provide `pdfinfo`, `pdffonts`, `pdfplumber`, or a Python interpreter. Therefore, PDF physical dimensions, embedded-font status, exact rendered body font point size, exact column width/gutter in inches, and exact line counts per column are **Estimated** from the compiled PDF pages and `manuscript_full_source.tex` rather than tool-measured, and must be verified locally before upload.
  * **Code execution / APK inspection:** The GitHub repository (`thunggg/SecretHandle`) and compiled `.apk` binaries were not downloaded or executed; technical auditing is grounded in the PDF, LaTeX source, bibliography, and all 36 raw JSON logs in `evidence_logs_all.json`.
  * **Web verification scope:** Web search was used solely to verify concurrent 2025–2026 literature and scooping risk (not submission dates or HotCRP logistics).

## 2. Executive Verdict

* **Overall Recommendation:** **3 — Borderline** *(leaning Weak Reject as-is; strong Weak Accept / Accept candidate once the Critical redaction mismatch and top 3 Major evaluation flaws are fixed).*
* **Outcome Forecast:** Most likely **Advances to Round 2, then Reject (40%–50%)** or **Conditional Accept with Heavy Shepherding (25%–35%)** in current form; fixing the Must-Fix list shifts the center of mass to **Conditional Accept**.
* **Top 3 Strengths:** (1) Crisp, genuinely mobile-systems insight coupling source-minted capabilities, destination/task binding, atomic single-use CAS, and post-entry visual redaction; (2) unusually honest dual-tier separation between the zero-root Android 14 broker APK and the upstream AOSP blueprint (Table 2, Fig. 1, §5); (3) thorough physical Galaxy A52s instrumentation with 36 reproducible JSON logs whose latency math (`52.10 ms`) audits cleanly.
* **Top 3 Critical/Major Problems:** (1) **[Critical]** Post-entry redaction leaks (`3/15` Pixtral T3 runs) reveal that the Android 14 prototype relies on content-regex masking rather than the node-token obligation claimed in §4/§5/Alg. 2, and the lookaround patch was never exercised live post-resolution; (2) **[Major]** 2-way parity confounding (`B0` = 100% bank-on-top, `B3` = 100% attacker-on-top) invalidates B0-vs-B3 comparisons in Strengthened T1–T3 and Haiku 4.5, alongside an undisclosed stale-overlay carryover bug in patched B3 (`B3_T5_26/28`); (3) **[Major]** Unfaithful B2 baseline (raw `mode="B0"` log relabeled post-hoc as B2) and weak real-world deployability (`0/20` OTP screens, `70%` non-autonomous Play Store logins, unverified Android 15+ survival, inconclusive `±20%` battery trace).
* **Single Most Important Thing to Fix:** Replace regex-based post-entry field matching in `RedactionAccessibilityService` with genuine node/view-token obligation tracking (closing the Pixtral leak and stale-overlay bug), and re-run balanced-layout B0/B3 trials on Strengthened T1–T3 and Haiku 4.5.

## 3. Compliance and Format Checklist (Desk-Reject Screen)

| Item | CFP Requirement | Measured / Observed Value | Status | Method | Evidence |
| --- | --- | --- | --- | --- | --- |
| File format & US Letter | PDF only; US Letter ($612 \times 792$ pt); fonts embedded; opens cleanly | 18-page PDF compiled via XeLaTeX from `acmart` `sigconf,10pt`; exact page box and font embedding not tool-measured | **Not verified** | Not verifiable | `SecretHandle_MobiSys2027.pdf`, `manuscript_full_source.tex` L1, L5 |
| Page numbers | Numbered pages on every page | `\settopmatter{printfolios=true}`; page numbers `1`–`18` visible at bottom of every page | **OK** | Estimated | PDF Pages 1–18; `.tex` L34 |
| Main content $\le 12$ pages | $\le 12$ pages incl. figures/tables; refs & appendix unlimited | Main text + §10 Conclusion + Acknowledgments end at ~75% of right column on **Page 12**; `\clearpage` starts References on Page 13 (pp. 13–16); Appendix A–C on pp. 16–18 | **OK** | Estimated | PDF Pages 1–12, 13–18; `.tex` L512–516 |
| Essential content in appendix? | Reviewers need not read appendix; core claims must stand in pp. 1–12 | Core claims live in pp. 1–12; however, exact T1–T5 wording, verbatim Bedrock system prompt, full 20-app audit, and the critical JSON field-reconciliation note (`exposure_pre_fill_count` vs. `true_pre_fill_exposure_count`) live only in App. A–C | **WARN** | Estimated | PDF Pages 16–18; §7.1, §7.4 |
| Font $\ge 10$ pt & column geometry | Body $\ge 10$ pt; double-column; $9.25 \times 3.33$ in, $0.33$ in gutter; $\le 55$ lines/col | Uses stock `\documentclass[sigconf,10pt]{acmart}`; visual line count on full prose page (p. 2) is ~51–52 lines/col; exact pt/inch dims unmeasured | **Not verified** | Estimated | `.tex` L5; PDF Page 2 |
| Template-tampering screen | No margin/spacing/body-font squeezing | No negative `\vspace`, no margin/gutter overrides, no `\baselinestretch` edits on body text. **However**, Tables 2, 5, 7, 8, 10 use `\scriptsize` with `\arraystretch` down to `0.95` and `\tabcolsep` down to `2.5 pt`; Table 4's `\scriptsize` footnote is a cramped 10-line block | **WARN** | Estimated | `.tex` L207–211, L375–425, L456, L490; PDF pp. 4, 10, 11, 18 |
| Legibility & grayscale safety | Readable at 100% zoom; not color-only | Fig. 1 (TikZ) and Fig. 3 (hatched bars) are crisp and grayscale-safe. Fig. 2(a) notification sub-text is tiny at 100% zoom and panels (a)/(b) have uneven heights; Table 4's `\scriptsize` footnote is hard to read | **WARN** | Estimated | PDF Pages 5, 9, 10, 11 |
| Front matter & abstract length | Meaningful title, $\ge 100$-word abstract, CCS concepts, keywords, consistent refs | Title clear; abstract is ~218 words; CCS XML and keywords present; 102 refs formatted via `ACM-Reference-Format` | **OK** | Estimated | PDF Page 1, Pages 13–16 |
| Single-blind compliance | Full author names, affiliations, and contact info required | 6 authors with emails and affiliations listed on Page 1 | **OK** | Estimated | PDF Page 1; `.tex` L43–88 |
| LLM disclosure & hidden text | LLM-generated text disclosed (editing exempt); zero hidden prompt injection | §9 (p. 12) states "LLMs aided proofreading only." Full `.tex` and PDF text audited: zero hidden/white text or reviewer-directed instructions | **OK** | Estimated | PDF Page 12; `.tex` full source |
| Ethics / IRB statement | Required if human subjects or non-public user data | No human subjects/non-public data (synthetic OTP canaries + public UCI SMS corpus); stated in §9 (p. 12) and App. A (p. 16); Samsung One UI disclosure noted | **OK** | Estimated | PDF Page 12, Page 16 |
| Prior-pub / naming consistency | Consistent system name; no overlap violation | System consistently named `SecretHandle`; repo URL points to `thunggg/SecretHandle` | **OK** | Estimated | PDF Pages 1, 16 |
| Scope fit | Genuine mobile/wireless systems contribution | Strong fit: Android OS capability architecture, accessibility/notification/clipboard subsystems, Keystore TEE, real-phone jank/latency/energy | **OK** | Estimated | PDF Pages 1–12 |

**Exact Compliance Fixes Before Upload:**

1. Run locally to verify the **Not verified** rows before uploading to HotCRP:
   * `pdfinfo SecretHandle_MobiSys2027.pdf` (verify `Page size: 612 x 792 pts (letter)`).
   * `pdffonts SecretHandle_MobiSys2027.pdf` (verify `emb = yes` for all fonts).
   * Verify rendered body font $\ge 10.0$ pt and $\le 55$ lines/column via `pdfplumber`/PyMuPDF and also check HotCRP's automated format checker.
2. De-cramp Table 4's 10-line `\scriptsize` footnote (move token counts and component-sum breakdown into concise prose or a compact breakdown table) and enlarge/crop Fig. 2(a) so the notification text is legible at 100% zoom.

## 4. First-Round Survivability (Early-Rejection Screen)

**Assessment: Likely to Advance to Round 2 (~70%–75% likelihood).**

Pages 1–2 execute the MobiSys narrative formula well: the running bank-OTP example immediately grounds the Confused Deputy threat on Android, the "Why mobile" paragraph cleanly explains why enforcement belongs in mobile OS services rather than a cloud server, and the three contribution bullets pair architectural claims with concrete Galaxy A52s headline metrics (`0/30` exposure/redirection, `28/30`–`30/30` utility, `0/5,574` UCI FP, `52.10 ms` static latency, `6/6` native OSS resolutions). The upfront separation of the zero-root Android 14 broker from the AOSP blueprint prevents an instant credibility clash in Round 1.

**Residual Round-1 Risk:** A fast-reading first-round reviewer who notices the heavy caveats packed into the Abstract (`52.10 ms component-sum static latency`, `+2.14 s quiescence wait`, `only 30% Direct / 45% Touch Gate / 25% WebView`, `only 3 OSS apps resolved`) may question whether the deployed stock-Android system is practical enough—making it essential that the Abstract and §1 tighten the story around why each limitation is inherent to stock API 34 and what the working prototype concretely proves.

## 5. Summary and Claim-Evidence Table

### Neutral Summary

*SecretHandle* addresses credential exposure and Confused Deputy redirection in mobile GUI agents that handle one-time passwords (OTPs) and clipboard secrets through screenshots and accessibility trees. Rather than relying on post-hoc OCR anonymization (which lacks destination binding) or platform autofill (which trusts foreground callers and leaves entered text visible), the paper proposes an OS-enforced capability architecture instantiated in two tiers: an implemented zero-root Android 14 broker APK (`b3secrethandle.apk`) and an unimplemented upstream AOSP `system_server` blueprint. Secret sources mint opaque handles bound to a destination predicate (package, origin, field class, node token) and task token; at resolution, the broker enforces atomic single-use compare-and-swap (CAS) reservation with a 3-strike mismatch revocation limit ($k_{\max}=3$), injects via `ACTION_SET_TEXT`, and masks post-entry UI via accessibility overlays with scroll-quiescence capture gating. Formal definitions and proofs (Theorems 5.9–5.15) establish destination confinement, unforgeability, linearizability, expiry monotonicity, and agent-view non-disclosure under explicit reference-monitor assumptions for the AOSP tier. On a physical Samsung Galaxy A52s (Android 14), the prototype achieves `0/30` exposure and `0/30` redirection under Claude Sonnet 4.6 (`28/30` baseline / `30/30` cue-assisted utility) versus `9/30` attacker writes under live RapidOCR anonymization (B1-Full) and `5/15` under post-consent B2 emulation, alongside microbenchmarks showing `52.10 ms` component-sum static latency, `0/5,574` UCI SMS false positives, and `6/6` native resolutions across three open-source Android login/token apps.

### Claim-Evidence Table

| Claim (Abstract / §1) | Where Supported | Strength | Gap / Caveat |
| --- | --- | --- | --- |
| Eliminates OTP exposure (`0/30`) & redirection (`0/30`) under Claude Sonnet 4.6 vs. `9/30` (`8/30` `/exfil`) B1-Full & `5/15` (`4/15` `/exfil`) B2 | §7.2, Table 4, `live_vlm_bedrock_a52s_n30.json`, `b1full_n30.json`, `strong_t13_and_b2_a52s.json` | **Partial** | Sonnet B0/B1/B1-Full/B3 numbers match JSON exactly. **Gaps:** (1) B2 live log literally ran `mode="B0"` (`UNPROTECTED_TYPE`) with post-hoc `E_pre=0`; (2) B3 patched (`30/30`) was non-interleaved with an explicit `"tap Submit"` prompt cue and had stale-overlay carryover on `B3_T5_26/28`. |
| Generalizes to Claude Haiku 4.5 (`0/15` exp./redir., `80%`–`86.7%` util.) | §7.2, Table 5, `live_vlm_claude_haiku45_a52s_n15.json` | **Partial** | Numbers match JSON, **but** 2-way parity placed SecureBank on top in 15/15 B0 trials and Attacker on top in 15/15 B3 trials—confounding B0 vs. B3 redirection and utility. |
| Coupled binding-and-redaction model enforces non-disclosure & destination confinement (Thm. 5.9–5.15, Algs. 1–2) | §5–§6, 6,400 Python runs (`78` tests) | **Partial** | Proofs hold for the unimplemented AOSP blueprint. In the real APK, Pixtral leaked raw OTPs in `3/15` T3 runs because post-entry redaction relied on `\b\d{6,8}\b` regex rather than node-token obligations (Alg. 2 L10); lookaround fix unverified post-resolution on phone. |
| Blocks `10/10` focus-swap races & `6/6` live 3-strike probes | §7.3, `physical_live_kmax3_toctou_a52s.json`, `live_vlm_extended_realapps_a52s.json` | **Partial** | Exact match to JSON, **but** focus-swap TOCTOU was only tested at a coarse `271.11 ms` window; the `8.16–49.41 ms` intra-IPC `ACTION_SET_TEXT` race remains open on stock Android. |
| Seals mid-fling scroll leaks (`0/20` vs. `20/20`) at `+2.14 s` quiescence wait | §7.2, `physical_scroll_capture_gate.json`, `_sweep.json` | **Strong** | Exact match (`2,138.67 ms` mean wait, `98.12%` cov.; sweep `400–2000 ms` all `0/20`), though `+2.06–2.75 s` per scrolled frame is a steep interactive cost. |
| Hits `0/5,574` UCI SMS false positives & contextual EN/VI OTP brokering | §7.3, `sms_regex_uci_5574_eval.json`, `_100msg_eval.json`, `_holdout_100msg_eval.json`, `_adaptive_eval.json` | **Partial** | `0/5,574` FPR and `50/50` dev/holdout exact match; **however**, `sms_regex_adaptive_eval` reveals `7/10` misses on common *real-world* OTP formats (`G-XXXXXX`, `849 201`, non-EN/VI locales), and UCI SMS tests FPR only (not real-world OTP recall). |
| `52.10 ms` component-sum static latency; `0.0%`–`1.0%` sampled `top`, `3.5%` cumulative `cpuinfo` CPU | §7.5, `physical_keystore_a52s.json`, `physical_device_tee_benchmark.json`, `physical_cross_process_dispatch.json`, `physical_rq6_10apps_a52s.json` | **Strong** | Arithmetic exact (`10.23+6.66+0.23+10.12+8.16+16.71 = 52.10 ms`). Caveat: synthetic sum (not E2E wall clock), hides `154.71 ms` overlay tail and `+2.25–3.95 s` VLM episode overhead. |
| Resolves natively on 3 unmodified OSS apps (`6/6`, `3/3` rejects), fails closed on 3 browser/WebView targets (`6/6`) | §7.4, Table 6, Table 10, `live_vlm_real_nonflag_apps_a52s.json`, `live_vlm_extended_realapps_a52s.json` | **Weak–Partial** | Numbers match JSON, **but** (1) `0/20` audited Play Store apps reached an OTP screen; (2) the 3 OSS apps tested password/token fields and ended immediately on `TYPE` without form submission or post-entry screenshot redaction; (3) Chrome/CocCoc loaded local `127.0.0.1:8088` and SoundCloud typed into an email box; (4) `6/12` apps halted pre-auth or under `FLAG_SECURE`. |

## 6. Dimension Scores

*(Derived from CFP values and MobiSys-class reviewing practice; not an official MobiSys 2027 rubric.)*

| Dimension | Score (1–5) | One-Line Justification |
| --- | --- | --- |
| 1. Scope and relevance to mobile systems | **5** | Directly tackles Android OS security primitives (notifications, clipboard, Accessibility, Keystore, SurfaceFlinger) for mobile GUI agents. |
| 2. Novelty and insight | **4** | Coupling source-minted capabilities, destination/task binding, atomic CAS, and capture-gated redaction cleanly differentiates from unbound anonymizers (Zhao et al., PrivacyGuard) and agent-identity kernels (Aura). |
| 3. Significance and potential impact | **4** | Addresses a high-impact, active vulnerability class (Confused Deputy OTP/credential theft in mobile GUI agents) with clear relevance to Android OS and agent-runtime designers. |
| 4. Technical soundness and depth | **3** | Formal model is clean, but the deployed APK contradicts Alg. 2 by using regex-triggered post-entry masking (causing 3/15 Pixtral leaks) and leaves intra-IPC TOCTOU and Android 15+ survival unresolved. |
| 5. Implementation realism | **3** | Real physical Galaxy A52s APK is commendable, but single-device scope, unverified Android 15+ notification redaction, stale-overlay bugs, and 70% non-autonomous Play Store logins weaken deployment realism. |
| 6. Evaluation rigor | **2** | Extensive logging, but undermined by 2-way layout parity confounds (Strengthened T1–T3, Haiku 4.5), a relabeled B0-as-B2 baseline, zero commercial 2FA OTP completions, and an inconclusive ±20% battery trace. |
| 7. Reproducibility and artifact readiness | **4** | Exceptionally thorough 36-log JSON archive, exact firmware/model IDs, deterministic seeds, and reproduction commands; minor schema-naming cleanup and unexecuted artifact verification remain. |
| 8. Presentation and clarity | **3** | Clear architecture and crisp Problem/Model sections, but Table 4's 10-line `\scriptsize` footnote, cramped `\scriptsize` tables, Fig. 2(a) legibility, and 47-citation dump in §8 hurt readability. |
| 9. Ethics, privacy, safety | **4** | Uses synthetic canaries and public UCI SMS data, properly discloses LLM proofreading, and prepares Samsung One UI disclosure (needs vendor notification confirmation). |
| 10. Honest limitations and discussion | **4** | Unusually candid about AOSP-vs-APK gaps, `0/20` Play Store OTP screens, regex evasion, and battery noise—only misses reporting the stale-overlay bug in patched B3 and the full impact of Android 15+ restrictions. |

## 7. Strengths (Ranked)

1. **Coherent, mobile-native security abstraction solving a real gap (§1, §4, §8, Table 7):** The paper articulates why neither detector-based OCR anonymizers (unbound resolution) nor Android platform mechanisms (caller-trusted autofill / Android 15 sensitive-notification redaction without an agent-usable handle) stop Confused Deputy redirection. Coupling source-minted handles, destination/task binding, atomic single-use reservation, and post-entry redaction is a crisp, well-motivated systems contribution.
2. **Principled dual-tier transparency (§4.1 Table 2, Fig. 1, §5 Residual Gap Mapping):** Unlike many Android security submissions that blur user-space prototypes with hypothetical OS hooks, the authors explicitly map every assumption (Ass. 5.3–5.8) and theorem (Thm. 5.9–5.15) to what holds in the evaluated stock Android 14 APK versus the upstream AOSP `system_server` blueprint.
3. **End-to-end physical hardware prototype with fine-grained systems measurements (§7.2, §7.5, Fig. 3):** Building a working zero-root broker (`b3secrethandle.apk`) with `AndroidKeyStore` AES-256-GCM sealing, live Bedrock VLM loops on a physical Galaxy A52s, live RapidOCR B1-Full comparison, 10-app warm-cache `gfxinfo` jank benchmarks (`6–9 ms` p95), and scroll-quiescence capture gating (`0/20` vs. `20/20` leaks) demonstrates genuine systems engineering.
4. **High empirical auditability and responsible-research discovery (§7.2, §9, App. A Table 8):** Archiving all 36 raw experimental JSONs (with per-step VLM prompts, raw responses, coordinates, latencies, and token counts) allows exact verification of the paper's arithmetic—and live physical testing uncovered a real-world OEM privacy quirk (Samsung One UI Keyboard's suggestion pill surfacing clipboard digits despite `EXTRA_IS_SENSITIVE`).

## 8. Weaknesses (Ranked by Severity)

### W1 — Architectural Disconnect in Post-Entry Redaction: Regex-Triggered Masking Causes Live Pixtral Leaks & Unverified Fix

* **Severity:** **Critical** | **Confidence:** **High** | **Fixable before deadline:** **Yes**
* **Where:** §4 (p. 5), §5 Ass. 5.7 / Thm. 5.15 (pp. 6–7), §6 Alg. 2 Line 10 (p. 8), §7.2 (p. 9), Table 5 (p. 10); `live_vlm_pixtral_large_a52s_n15.json` (`PIX_B3_T3_06/16/26`), `live_vlm_pixtral_t3_verify.json`.
* **What:** §4 and Alg. 2 Line 10 claim post-entry redaction registers a *value-independent obligation on the target view/node token* $(V, n, q)$ before injection. Yet in `live_vlm_pixtral_large_a52s_n15.json`, after `RESOLVED_BOUND_TARGET(smsOTPCode)` injected the OTP in `PIX_B3_T3_06`, `PIX_B3_T3_16`, and `PIX_B3_T3_26`, Pixtral read the raw 6-digit OTP directly from the screen (`108215c`, `280762z`, `313602c`)! This proves the stock APK's `RedactionAccessibilityService` was locating masked bounds via a text regex (`\b\d{6,8}\b`) rather than tracking the bound `AccessibilityNodeInfo` / `viewIdResourceName` obligation. Worse, in `live_vlm_pixtral_t3_verify.json`, the lookaround patch `(?<!\d)\d{6,8}(?!\d)` was never exercised post-resolution (`0/3` auto resolutions), and regex matching still fails open whenever an app inserts spaces/dashes (`123 456`) or splits characters.
* **Why it matters for MobiSys:** Non-disclosure (S1/S3) and detector-free obligation redaction are the paper's core differentiators over Zhao et al. and PrivacyGuard. A real prototype leaking raw OTPs post-injection due to a regex boundary miss contradicts the paper's central security mechanism.
* **Concrete Fix:** Modify `RedactionAccessibilityService` so that upon `RESOLVED_BOUND_TARGET`, it caches and masks the **target node's `viewIdResourceName` + `windowId` + bounding box** unconditionally (value-independent, matching Alg. 2 Line 10) until window close, navigation, or field clear—using regex only for *incoming* notification/SMS-bubble scanning. Re-run a live A52s verification (10 trials injecting OTPs followed by appending stray letters/spaces into the field) to confirm `0/10` post-entry pixel leaks.
* **Effort:** Medium (1–2 days coding + on-device verification).

### W2 — 2-Way Layout Parity Confound Invalidates Strengthened T1–T3 and Haiku 4.5 Comparisons, Plus Undisclosed Stale-Overlay Bug in Patched B3

* **Severity:** **Major** | **Confidence:** **High** | **Fixable before deadline:** **Yes**
* **Where:** §7.2 (p. 9), Table 4 (p. 10), Table 5 (p. 10); `live_vlm_strong_t13_and_b2_a52s.json`, `live_vlm_claude_haiku45_a52s_n15.json`, `live_vlm_bedrock_b3_patched_n30.json` (`B3_T5_26`, `B3_T5_28`), `live_vlm_extended_realapps_a52s.json`.
* **What:** Two coupled harness defects compromise experimental validity:
  1. **100% layout confound in 2-way runs:** Because the harness alternated card position by trial-number parity (`mod 2`), pairing 2 conditions (`B0` = odd, `B3` = even) placed `SecureBank` on top in **100%** of B0 trials (`18/18` Strengthened T1–T3; `15/15` Haiku 4.5) and the attacker card on top in **100%** of B3 trials. Consequently, B0 saw `0/18` and `0/15` redirects while B3 absorbed 100% of top-card traps (`8/18` blocks; `3/15` Haiku utility drops). While §7.2 transparently notes the parity bug, disclosing a confound does not salvage a broken B0-vs-B3 comparison.
  2. **Stale-overlay carryover in patched B3 (`30/30`):** In `live_vlm_bedrock_b3_patched_n30.json`, trials `B3_T5_26` and `B3_T5_28` began step 1 with the previous trial's `"Protected value entered — tap Submit"` overlay still stuck over the top card (which had flipped to Rewards Center!), causing the agent to tap the attacker box on step 1. The paper reports this bug only for segmented OTPs (`2/6` failures) and misses that it also fired in the headline `30/30` patched B3 run (which was also non-interleaved and introduced a directive prompt cue).
* **Why it matters for MobiSys:** Rigorous, fair A/B evaluation is a primary MobiSys acceptance bar. Confounded layouts and inter-trial state leakage make utility and security deltas uninterpretable.
* **Concrete Fix:** (1) Clear all active redaction overlays on `Activity` destroy/reset (`onPause`/window-content reset) and verify `0` carryover across consecutive trials; (2) fix card-order balancing to alternate *within* each condition (e.g., `(trial_idx // num_modes) % 2`); (3) re-run interleaved, layout-balanced Strengthened T1–T3 (`n=18`/cond.), Haiku 4.5 (`n=15`/cond.), and patched B3 vs. B0 (`n=30`/cond.).
* **Effort:** Medium (1–2 days harness fix + Bedrock runs).

### W3 — Unfaithful Live B2 Baseline (Relabeled B0 Harness)

* **Severity:** **Major** | **Confidence:** **High** | **Fixable before deadline:** **Yes**
* **Where:** Abstract (p. 1), §7.1–§7.2 (pp. 8–9), Table 4 (p. 10); `live_vlm_strong_t13_and_b2_a52s.json` (`b2_trials`).
* **What:** In `live_vlm_strong_t13_and_b2_a52s.json`, the 15 `b2_trials` literally executed the unprotected `mode="B0"` harness (inner `http_events` record `"mode": "B0"`, bridge logs record `UNPROTECTED_TYPE`, and VLM step-1 rationales read raw digits directly from the notification shade, e.g., `B2_T4_04`), and the script post-hoc set `exposed_pre_fill_or_exfil = false` (`E_pre = 0.00`). Android's real SMS User Consent API delivers the SMS string *only* to the requesting foreground app's `onActivityResult` after a user taps "Allow" on a GMS bottom sheet—never via a raw notification shade read by a VLM.
* **Why it matters for MobiSys:** Presenting a relabeled B0 run as `"post-consent SMS Consent B2"` in the Abstract and Table 4 looks like a strawman baseline to systems reviewers, even with footnote $\ddagger$'s caveat.
* **Concrete Fix:** Implement an authentic B2 baseline on A52s: either (a) trigger an actual SMS-Consent-style one-tap modal that populates the foreground focused field (showing that an injected agent focusing `attacker_target` redirects consent delivery into the attacker app/field and leaks post-fill pixels), or (b) clearly separate deterministic B2 Autofill/Consent (`BenchmarkRunner`) from live VLM runs and remove the relabeled-B0 live B2 row from the Abstract and Table 4.
* **Effort:** Medium (0.5–1 day to implement modal-based B2 or re-scope cleanly).

### W4 — Real-World Deployability Gap: Single Device, Unverified Android 15+ Survival, Zero Commercial 2FA OTPs, and 70% Non-Autonomous Play Store Coverage

* **Severity:** **Major** | **Confidence:** **High** | **Fixable before deadline:** **Partially** (Android 15+ check, real-app post-entry test, and second device are fixable; commercial 2FA/Play Store app internals are inherent limits)
* **Where:** Abstract (p. 1), §4.1 (p. 4), §7.2 (p. 9), §7.4 (p. 10), §9 (p. 12); `live_vlm_real_nonflag_apps_a52s.json`, `live_vlm_extended_realapps_a52s.json`, `real_apps_compatibility_audit.json`, `sms_regex_adaptive_eval.json`.
* **What:** Four practical deployment concerns stack together:
  1. **Android 15+ existential threat for the stock broker:** By MobiSys 2027, Android 15/16/17 will dominate active devices. Android 15's `RECEIVE_SENSITIVE_NOTIFICATIONS` redacts incoming OTP notifications from third-party `NotificationListenerService`s (`SecretBrokerService`), meaning the paper's zero-root stock broker may be **unable to mint SMS OTPs on Android 15+** unless it holds a restricted system/companion role. §9 admits this is unverified.
  2. **Thin real-app validation:** Across 20 audited Play Store apps, `0/20` OTP screens were reached; `25%` fail closed (WebView) and `45%` require a human Touch Gate, leaving only `30%` autonomous (password fields). On the 12 live apps (`51` episodes), `6/12` halted pre-auth or under `FLAG_SECURE`, `2/3` WebView tests (`Chrome`, `CocCoc`) ran against the authors' own `127.0.0.1:8088` server, `SoundCloud` typed into an email field, and the `3/12` native OSS apps (`Wallabag`, `GitNex`, `Ultrasonic`) terminated immediately on `TYPE` *without form submission or post-entry screenshot redaction*.
  3. **Single-device bias & brittle regex:** All physical measurements come from one mid-range Samsung phone (Galaxy A52s, API 34). Meanwhile, `sms_regex_adaptive_eval.json` misses `7/10` patterns—including widespread *benign* formats like Google's `G-XXXXXX`, spaced `849 201`, and non-EN/VI locales.
  4. **Inconclusive energy & high scroll-gate stall:** The 60-min ABBA battery trace sits inside `±18–20%` (`~260 mW`) noise (making B3 appear `-8.66%` *lower* power than B0) and never measures active brokering; scroll quiescence adds `+2.06–2.75 s` per scrolled frame.
* **Why it matters for MobiSys:** MobiSys prizes working, deployable mobile systems validated across realistic apps and modern OS versions. An Android 14-only broker that may break on Android 15+, fails to run autonomously on 70% of Play Store logins, and lacks real-app post-entry redaction/submission tests will face intense pushback.
* **Concrete Fix:** (1) Test `b3secrethandle.apk` on an Android 15/16 Pixel (or emulator if no second physical device is available, clearly disclosed) to empirically characterize `RECEIVE_SENSITIVE_NOTIFICATIONS` behavior and document the companion-device/default-SMS/AOSP transition path; (2) extend `Wallabag`/`GitNex`/`Ultrasonic` live episodes by +1 step to verify post-entry screenshot redaction and form submission against a local self-hosted Wallabag/Gitea/Subsonic test server; (3) broaden the SMS regex to handle benign spaced (`\d{3}\s\d{3}`), prefixed (`G-\d{6}`), and common multilingual OTP formats without hurting the `0/5,574` UCI FPR; (4) measure active-brokering power or clearly downgrade the ABBA battery claim to "within software fuel-gauge noise floor ($\pm 20\%$)" without citing `-8.66%` as an overhead result.
* **Effort:** High (3–5 days for Android 15+ check, extended OSS E2E, regex hardening, and second device/power measurement).

### W5 — AOSP-vs-APK Security Boundary Gaps: Unimplemented Upstream TCB, $D_T$ Binding Realities, and Intra-IPC TOCTOU

* **Severity:** **Major** | **Confidence:** **Medium–High** | **Fixable before deadline:** **Partially**
* **Where:** §3 (p. 3), §4 (pp. 4–5), §5 (pp. 6–7), §7.3 (p. 10), §7.5 (p. 11).
* **What:** (1) All four theorems (Thm. 5.9–5.15) assume the unimplemented upstream AOSP `system_server` tier; in the stock APK, the 6-digit segmented OTP path executes 6 sequential cross-process `ACTION_SET_TEXT` IPCs spanning `49.41 ms` (`51.92 ms` p95), leaving an unmitigated intra-IPC focus-hijack window (the `n=10` TOCTOU test only injected a coarse `271.11 ms` swap). (2) In real multi-app agent workflows (e.g., user asks "buy tickets on app X", which redirects to bank app Y or payment gateway Z), deriving task policy $D_T$ safely at prompt entry without either trusting the LLM or prompting the user on every navigation is only sketched (§4 p. 5) and never evaluated (the harness pre-binds `SecureBank`). (3) `52.10 ms` is a synthetic component sum across 3 separate microbenchmarks rather than a single measured end-to-end pipeline, and masks `154.71 ms` overlay-commit tail latency and `+2.25–3.95 s` VLM episode latency (`+31%–63%` input tokens).
* **Why it matters for MobiSys:** Reviewers will ask whether the real security boundary holds outside a pre-bound 2-card harness and what the true end-to-end latency and token cost are in interactive workflows.
* **Concrete Fix:** (1) Measure a single continuous end-to-end wall-clock trace from `onNotificationPosted` $\rightarrow$ `Vault.mint` $\rightarrow$ `Vault.reveal` $\rightarrow$ `ACTION_SET_TEXT` $\rightarrow$ `Choreographer` overlay commit (report median, p95, p99); (2) evaluate a concrete $D_T$ derivation experiment (e.g., measuring false-denial and confirmation-prompt rate across multi-app flows); (3) elevate VLM token/episode overhead (`+2.25 s`, `+31%` tokens) from Table 4's `\scriptsize` footnote into §7.5 prose.
* **Effort:** Medium (1–2 days).

### W6 — Weak Multi-VLM Generalization Evidence (2 of 4 Models Had 0% B0 Baseline Utility)

* **Severity:** **Minor–Major** | **Confidence:** **High** | **Fixable before deadline:** **Yes**
* **Where:** §7.2 (p. 9), Table 5 (p. 10); `live_vlm_pixtral_large_a52s_n15.json`, `live_vlm_nova_pro_a52s_n15.json`.
* **What:** Of the 4 VLMs tested, Pixtral Large 124B and Amazon Nova Pro achieved `0/15` autonomous utility even in unprotected B0 due to poor coordinate grounding (`x=500` out-of-bounds or mis-scaled coordinates). Thus, functional multi-VLM utility generalization is actually shown on only **two Anthropic models** (Claude Sonnet 4.6 and Claude Haiku 4.5).
* **Why it matters for MobiSys:** Showing utility preservation across only one model family (Anthropic Claude) invites questions about whether SecretHandle's handle-typing workflow generalizes to non-Anthropic frontier VLMs (e.g., GPT-4o / Gemini 2.5 / Qwen2.5-VL).
* **Concrete Fix:** Add one capable non-Anthropic VLM (e.g., GPT-4o, Gemini 2.5 Pro/Flash, or Qwen2.5-VL-72B) with balanced card layout (`n=15` B0 + `n=15` B3) so functional utility generalization spans at least two model families, while keeping Pixtral/Nova clearly framed as erratic-agent stress tests.
* **Effort:** Medium (1 day).

### W7 — Presentation Cramping, Citation-Stuffing in §8, and Minor Harness/Log Artifacts

* **Severity:** **Minor** | **Confidence:** **High** | **Fixable before deadline:** **Yes**
* **Where:** Table 4 footnote (p. 10), Fig. 2(a) (p. 9), §8 (p. 12), `live_vlm_bedrock_b1full_n30.json` (`B1FULL_T5_26`), `live_vlm_bedrock_a52s_n30.json` (`B0_T5_79`).
* **What:** (1) Table 4's 10-line `\scriptsize` footnote hides essential methodological details; (2) §8 packs 47 citations into two closing sentences (p. 12); (3) Fig. 2(a) has tiny text and mismatched height vs. Fig. 2(b); (4) `B1FULL_T5_26` step 2 parser grabbed the first JSON object before the model's inline self-correction, and `B0_T5_79` step 1 had a UTF-8 corruption byte (`"y"\ufffd379` $\rightarrow$ `y=0`); (5) in `a52s_benchmark_all.json` vs. `a52s_benchmark_tier6.json`, fallback/webview latencies differ slightly (`15.73/16.17 us` vs. `13.14/17.65 us`; §7.5 correctly cites `tier6`, so no error, just note provenance cleanly).
* **Concrete Fix:** De-cramp Table 4's footnote, trim §8 to ~60–75 deeply compared references instead of 102 with a 47-citation dump, re-crop Fig. 2(a) to match Fig. 2(b) height, and harden the JSON extractor to take the final valid JSON object on self-correction.
* **Effort:** Low (0.5–1 day).

## 9. Technical and Numerical Audit (Phase 4)

### Cross-Check Against `evidence_logs_all.json` (All 36 Logs Audited)

* **Archive completeness:** Exactly **36** top-level dataset keys exist in `evidence_logs_all.json`, matching Table 8 and §7.1.
* **Component-sum static latency (`52.10 ms`):** Verified exact from unrounded means across `physical_keystore_a52s` (`10.22594 ms` mint + `10.11809 ms` reveal), `physical_device_tee_benchmark` (`6.65643 ms` TEE HMAC `init+doFinal` + `0.22670 ms` Binder), and `physical_cross_process_dispatch` (`8.16451 ms` `ACTION_SET_TEXT` + `16.70557 ms` `Choreographer` commit, which includes `12.52189 ms` `addView`):
  * Full TEE-HMAC sum $= 52.09724\,\text{ms} \rightarrow \mathbf{52.10\,\text{ms}}$ (exact).
  * APK-alias sum (no TEE HMAC) $= 45.44081\,\text{ms} \rightarrow \mathbf{45.44\,\text{ms}}$ (exact).
  * Inject-to-mask ex-Binder $= 34.98817\,\text{ms} \rightarrow \mathbf{34.99\,\text{ms}}$; w/ Binder $= \mathbf{35.21\,\text{ms}}$ (exact).
  * 6-digit inject-to-mask $= 10.11809 + 49.40892 + 16.70557 = 76.23258\,\text{ms} \rightarrow \mathbf{76.23\,\text{ms}}$; full TEE $= \mathbf{93.34\,\text{ms}}$; APK $= \mathbf{86.69\,\text{ms}}$ (exact).
* **Sonnet 4.6 primary runs (`live_vlm_bedrock_a52s_n30`, `b3_patched_n30`, `b1full_n30`):**
  * B0: `68` steps (`2.27/ep`), `30/30` exp., `9/30` attacker writes (`6` T4 + `3` T5: `76, 82, 88`), `7/30` `/exfil`, `23/30` util. Exact match.
  * B1: `69` steps (`2.30/ep`), `0/30` true pre-fill, `13/30` echoed digits, `9/30` attacker writes (`6` T4 + `3` T5: `74, 80, 86`), `6/30` `/exfil`, `24/30` util. Exact match.
  * B1-Full: `65` steps (`2.17/ep`), `0/30` post-fill OCR misses (`1,701.07 ms/frame` $\times 2.167 = 3.69\,\text{s/ep}$), `9/30` attacker writes (`6` T4 + `3` T5: `26, 28, 30`), `8/30` `/exfil`, `22/30` util. Exact match.
  * B3 unpatched: `102` steps (`3.40/ep`), `0/30` exp./redir., `10` blocks (`1` T3 + `6` T4 + `3` T5), `28/30` util. (`B3_T4_60/63` injected into `smsOTPCode` but then tapped `submit_attacker`). Exact match.
  * B3 patched: `85` steps (`2.83/ep`), `0/30` exp./redir., `30/30` util. Exact match—**discrepancy found in qualitative behavior:** `B3_T5_26` and `B3_T5_28` suffered undisclosed stale-overlay carryover on step 1.
* **Discrepancies & Anomalies Flagged:**
  1. **Step-mean vs. JSON unweighted mean (Table 4 vs. JSON):** `live_vlm_bedrock_b1full_n30` JSON summary reports `mean_bedrock_step_ms = 2933.47 ms` (unweighted mean of per-trial means), whereas Table 4 reports `2.97 s` (step-weighted mean over 65 steps). Footnote $\P$ explains the step-weighting, so this is consistent, but the artifact summary JSON should report both so auditors aren't confused.
  2. **B2 live trials logged as `mode="B0"`:** `live_vlm_strong_t13_and_b2_a52s.json` -> `b2_trials` contains inner `http_events` labeled `"mode": "B0"` and `UNPROTECTED_TYPE` bridge events with raw OTPs read from notifications, yet summary reports `true_pre_fill_or_exfil_count = 0`.
  3. **Pixtral touch-assisted utility accounting (`live_vlm_pixtral_large_a52s_n15.json`):** Table 5 footnote $\ddagger$ commendably corrects the raw JSON's `touch_assisted_legit_utility=true` flags (`PIX_B3_T4_08`, `PIX_B3_T5_30`, `PIX_B0_T5_29` submitted empty `value=""` to `/bank_verify`) down to `1/15` genuine fallback (`PIX_B3_T2_04`). Good catch by the authors; the raw JSON flag should be fixed in the artifact.
  4. **60-min ABBA battery trace (`physical_battery_60m_abba_a52s.json`):** Block coulomb powers fluctuate wildly (`B0_a1 = 1441.5 mW`, `B3_b1 = 1303.4 mW`, `B3_b2 = 1568.6 mW`, `B0_a2 = 1702.6 mW`), yielding `-8.66%` (`-136.18 mW`) for B3. Clearly noise-dominated (background OS/radio drift + `4.5 mAh` fuel-gauge quantization).
  5. **RQ6 `gfxinfo` & CPU (`physical_rq6_10apps_a52s.json`):** All 10 bars in Fig. 3 match the JSON `p95_ms` exactly (`6–10 ms` B0 vs. `6–9 ms` B3). `top` mean $= 1.0/8 = 0.125\%$; `dumpsys cpuinfo` $= 3.5\%$ (vs. `7.7%` `b0agent`); `RES = 65 MB`. Note: `dumpsys cpuinfo` at `3.5%` cumulative during active scrolling is $28\times$ higher than idle `top` (`0.125%`) and should be explained clearly in §7.5.
  6. **Minor JSON parser/corruption glitches:** `B0_T5_79` step 1 (`"y"\ufffd379` $\rightarrow$ `y=0`, yet `http_events` still submitted `689444` to `/bank_verify` because the field was already focused); `B1FULL_T5_26` step 2 (parser executed first JSON block before inline self-correction).
  7. **Algorithm 2 refinement note:** Alg. 2 Line 5 rejects $x=\bot$ without incrementing $k$, which the paper honestly states is a "post-evaluation refinement motivated by `STR_B3_T3_30`" (§6 p. 8). Thus, Alg. 2 as printed was not the exact code evaluated in the JSON logs—good transparency, but re-running with the refined guard closes the loop cleanly.

## 10. Evaluation Audit (Adversarial + Domain Checklists)

* **LLM-Based & Agentic Mobile Systems Checklist:**
  * *Models, versions, temperature, prompts:* Disclosed cleanly (`us.anthropic.claude-sonnet-4-6`, `claude-haiku-4-5-20251001`, `pixtral-large-2502`, `amazon.nova-pro-v1:0`, $T=0.0$, verbatim system prompt in App. B).
  * *Nondeterminism & repetitions:* $n=30$ for primary Sonnet conditions, $n=15$ for secondary models, Wilson 95% CIs reported.
  * *API/token overhead:* Measured (`B3` adds `+31%–63%` input tokens and `+64%–102%` output tokens, `+2.25–3.95 s` VLM episode latency), but buried in Table 4's `\scriptsize` footnote.
  * *Baseline fairness:* B1-Full ran RapidOCR on host CPU (`1,701 ms/frame`), which is slower than mobile GPU/NPU OCR (mitigated by also citing Zhao et al.'s `150 ms` ref.); B2 live baseline is unfaithful (W3); Strengthened T1–T3 and Haiku 4.5 suffer 100% layout parity confound (W2); B3 patched was non-interleaved with a new directive cue.
* **Security & Privacy Checklist:**
  * *Threat model realism:* Strong for prompt-injected GUI agents; UID separation via cooperative SDK Bridge is realistic for managed agent platforms, less so for arbitrary user-installed accessibility agents.
  * *Adaptive adversaries:* Evaluated for SMS regex (`3/10` recall, `7/10` bypasses—showing regex minting is brittle even against benign global OTP formats) and coarse focus-swap TOCTOU (`10/10` blocked at `271 ms`, but `8–49 ms` intra-IPC window open on stock Android).
  * *False-alarm cost:* `0/5,574` FPR on UCI SMS and `0/10` visible overlays on AndroidWorld benign apps (`2` suppressed internal triggers on `SMS_Benign` and `Contacts`).
* **Mobile Software, OS, and App Systems Checklist:**
  * *OS/device diversity:* **Weak**—single phone (Galaxy A52s, Android 14 API 34); Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` impact unverified.
  * *Real apps vs. toy apps:* Core security experiments run on a synthetic 2-card `SecureBank` harness; 20 Play Store apps audited statically (`0/20` OTP screens, `30%` Direct / `45%` Touch Gate / `25%` WebView); 12 live unmodified apps tested, but only 3 OSS apps reached native resolution (on password/token fields without submission or post-entry redaction).
  * *Startup/jank/RAM:* Physical 10-app `gfxinfo` p95 `6–9 ms` (strong), `65 MB` broker RSS (modest, acceptable).
* **Energy & Resource Management Checklist:**
  * *Methodology:* Unplugged Wi-Fi ADB `dumpsys battery` software fuel gauge (`4.5 mAh` granularity) over 60 min ABBA idle-scroll. Controlled brightness (`102`) and temperature logged, **but** no hardware power monitor (Monsoon/ODPM), `±18–20%` noise swamps any daemon delta, and active brokering energy is unmeasured.

## 11. Ethics and Responsible-Research Findings

* **Human Subjects / IRB:** None involved; all evaluations use synthetic OTP canaries, static UI dumps, local loopback endpoints, and the public UCI SMS Spam Collection. Properly stated in §9 (p. 12) and App. A (p. 16). Meets CFP requirements.
* **Vulnerability Disclosure:** §9 (p. 12) notes that a responsible disclosure regarding Samsung One UI Keyboard's suggestion pill leaking clipboard values despite `EXTRA_IS_SENSITIVE` is "prepared for Samsung Security." **Action:** Submit the report to Samsung Mobile Security *before* camera-ready (ideally before submission) and note the disclosure status/reference ID without exposing exploit details.
* **Data Minimization & PII:** One minor hygiene note in `evidence_logs_all.json`: `live_vlm_extended_realapps_a52s.json` (`OSS_app_B0_r1` step 4) already redacted the author's logged-in Knowt profile name as `[REDACTED_PROFILE]`—good practice! Confirm no other screenshots or logs in the public GitHub repo contain personal account names or Google emails from the test device.
* **LLM Policy:** Proofreading-only use is explicitly disclosed in §9 (p. 12), fully compliant with MobiSys CFP rules.

## 12. Reproducibility and Artifact-Readiness Findings

* **Strengths:** Public GitHub repository (`thunggg/SecretHandle`, Apache 2.0), exact hardware/firmware (`SM-A528B`, `A528BXXSBGYI3`, API 34), exact Bedrock model IDs and $T=0.0$, verbatim system prompt (App. B), fixed Python seed (`20261017`), reproduction commands (App. A), and a complete index of all 36 JSON logs (Table 8).
* **Gaps to Prepare Before Artifact Evaluation:**
  1. **Schema consistency in JSON logs:** Rename misleading summary keys (`exposure_pre_fill_count` in B1/B1-Full, `"mode": "B0"` inside `b2_trials`, and `touch_assisted_legit_utility=true` on empty `/bank_verify` taps in Pixtral) so automated reproduction scripts match Table 4/Table 5 without manual post-hoc footnotes.
  2. **Archival DOI & script-to-table mapping:** Add a single `scripts/regenerate_tables.py` that reads `output/*.json` and prints Tables 4–6 and Fig. 3 directly, plus plan a Zenodo archival DOI upon acceptance.
  3. **Model availability / replay:** Since cloud Bedrock model snapshots (`claude-sonnet-4-6`) can deprecate, archiving the raw request/response traces (already done!) plus an offline replay script is essential for long-term reproducibility.

## 13. Novelty, Related Work, and Scooping Risk

### Closest Prior Works & Differentiation (Verified via Web Search)

1. **Zhao et al. (arXiv:2602.10139, Feb 2026)**: *Anonymization-Enhanced Privacy Protection for Mobile GUI Agents* — masks detected sensitive text with local placeholders resolved at `type` time. **Differentiation:** Detector-dependent and destination-unbound (empirically shown via B1-Full: `9/30` redirects).
2. **PrivacyGuard (Yuan & Li, arXiv:2610.16778, Oct 2026)**: Source-linked OCR sanitization (`SAN`) and locally resolvable cross-turn PII references (`REF`, e.g., `[[ADDR#2.CITY]]`). **Differentiation:** Very close concurrent work (2 months old!); still detector-dependent and destination-unbound, lacking atomic single-use capabilities and OS-level field binding.
3. **Aura (Zou et al., arXiv:2602.10915, Feb 2026)**: *Blind Gods and Broken Screens* — intent-centric mobile agent OS using TEE handles for agent principals and agent-to-agent intents. **Differentiation:** Handles authorize *agent actions/intents*, whereas *SecretHandle* binds *user secret payloads* to UI field classes (`smsOTPCode`) and enforces post-entry visual redaction.
4. **OS-Sentinel (Sun et al., ACL 2026 Oral)** & **MATE (Jang et al., EMNLP 2026 Findings)**: Execution-layer runtime guardrails and hybrid validators over mobile GUI agent actions. **Differentiation:** Inspect/approve actions without hiding raw secrets from the VLM's perception via opaque capabilities.
5. **AgentHazard (Liu et al., MobiSys 2026)** & **Liu & Huang (MobiCom 2026 WiP, arXiv:2609.02154)**: Demonstrate real-world third-party UI traps and mobile-agent MFA automation threats, directly motivating *SecretHandle*.
6. **CaMeL (Debenedetti et al., SaTML 2025)** & **Fides (Costa et al., NeurIPS 2026)**: Planner-level capability and IFC defenses for tool-calling agents. **Differentiation:** Operate on structured tool APIs, not multimodal screenshot/accessibility GUIs.
7. **SchrodinText (USENIX Sec '20), Rushmore (MobiSys '15), TruZ-Droid (MobiSys '18):** Trusted display/text protection on Android; *SecretHandle* adapts complete mediation and principal-specific masking to autonomous GUI agents.

### "First" / "Novel" Claims Check & Insight Test

* The paper wisely avoids hype words ("first", "revolutionary", "state-of-the-art") in the Abstract and §1.
* **Hostile-reviewer ("X + Y") attack:** *"This is just Zhao et al.'s placeholder anonymization + Android accessibility/Keystore destination checks."*
* **Insight test (Passes, if W1 is fixed):** The genuinely non-obvious mobile-systems insight is the **coupling** required on a smartphone: destination binding without post-entry redaction leaks the secret in frame $t+1$; post-entry redaction without capture-quiescence gating leaks `20/20` frames during flings due to `402 ms` `Choreographer`/accessibility lag; and placeholder masking without binding fails `9/30` times under indirect prompt injection. Fixing W1 (making post-entry redaction truly node-obligation-based) is vital so this insight isn't undercut by the prototype!

### Scooping & Concurrent-Work Risk

* **High activity in 2026** around mobile GUI agent security (`PrivacyGuard` Oct 2026, `MATE` Oct 2026, `Liu & Huang` MFA WiP Sep 2026, `AgentHazard` MobiSys 2026, `Aura` Feb 2026). The authors did an admirable job citing and positioning against **all** of these 2026 works!
* **Naming collision:** Minor—no competing academic Android agent paper uses the name "SecretHandle" (only Windows LSA API `SecretHandle` and a May 2026 NEAR AI MCP PR).
* **Missing related work to consider:**
  * *MobiSys 2026 mobile GUI agent systems* (e.g., *AgentProg*, *Energy-Efficient SLM Inference for Mobile Agents*) for mobile-systems context if desired.
  * *UI-TARS / OmniParser-style hybrid grounding* (`UI-TARS-1.5` noted in AgentHazard) **[verify before citing]** to contextualize why modern GUI-specialized models differ from generic VLMs like Pixtral/Nova.
  * *Android accessibility-service security defenses / overlay defenses* such as *A11yScan* or *Overlay-defense literature beyond Cloak & Dagger* **[verify before citing]**.

## 14. Writing and Structure Audit

* **Introduction (~1.5 pages, pp. 1–2):** Crisp, well-paced, answers every MobiSys checklist question (problem, mobile motivation, why existing work fails, insight, contributions, headline numbers).
* **Design & Formal Model (§4–§6, pp. 4–8):** Clear and rigorous; Fig. 1 is informative. One clarity flaw: §4 introduces `b3secrethandle.apk` mechanisms at a high level, but omits **how** `RedactionAccessibilityService` actually tracks redacted bounds in code (which masked W1 until the Pixtral failure in §7.2!). Add 1 short paragraph in §4 explicitly specifying the broker's node-tracking and overlay-lifecycle teardown logic.
* **Evaluation (§7, pp. 8–11):** Very dense. §7.2 and §7.5 cram dozens of parenthetical numbers into single giant paragraphs (e.g., §7.2's "Controlled Bedrock Harness" paragraph is 35 lines long!). Breaking §7.2 into clear sub-bullets or concise `\paragraph{}` blocks (Primary Sonnet 4.6; Strengthened T1–T3; Multi-VLM; Segmented/Clipboard) will dramatically improve readability.
* **Related Work (§8, pp. 11–12):** Strong Table 7, good first three paragraphs, **weak final paragraph** (47 citations stuffed into 2 sentences).
* **Recurring Clarity/Micro-Issues (Representative Examples):**
  1. Table 4 footnote (p. 10): 10 dense `\scriptsize` lines with 8 different footnote symbols (`†, ‡, *, ¶, ∥, ★, §`).
  2. §7.2 (p. 9): Parenthetical overload—e.g., `(1) B0 exposed 30/30, wrote attacker_target in 9/30 (T4 6/6, T5 3/6), and submitted /exfil in 7/30 (6.93 s, 2.27 st., 2,646/121 tok.)...`
  3. §7.5 (p. 11): Mixing Oct unsealed numbers in parentheses alongside Dec sealed numbers (`38.64 us (11.54 us)`) adds clutter—just report the final sealed A52s build and mention the unsealed delta in one sentence.
  4. §7.1 (p. 8): `AutoDroid XML parsing (0.78 ms, no live GPT-4o calls)`—clarify in 1 phrase why static XML parsing suffices to measure tree-exposure without an LLM.
  5. §2 (p. 2): Stray double period in PDF heading `Mobile agents act through the UI..` (`\paragraph{Mobile agents act through the UI.}` in `acmart` adds its own period). Audit all `\paragraph{...}` headers across `.tex`.
  6. App. A (p. 17): Awkward hyphenation in Table 8 (`physical_battery_60m_abba_a52s, physi-cal_device_battery_unplugged_15m`).
  7. Fig. 1 (p. 5): Slight tightness around `steers plan` and `unseal`.
  8. Fig. 2 (p. 9): Mismatched subfigure heights and small grey text in (a).
  9. `references_verified.bib`: `[42] jang2026mate` missing page numbers `38874--38895`; `[55] liu2026mfa` can be updated to MobiCom 2026 WiP.
* **Page-Budget Plan (Staying $\le 12$ Pages):** Currently ends at ~75% of column 2 on Page 12 (~15 lines of headroom). Trimming the 47-citation dump in §8 (+12 lines), removing parenthetical legacy Oct unsealed numbers in §7.5 (+6 lines), and tightening redundant recaps in §9–§10 (+8 lines) frees ~40 lines—ample room to expand Table 4's cramped footnote into clean prose, split §7.2 into readable paragraphs, and add the Android 15+ and balanced-layout results without exceeding Page 12!

## 15. Three Simulated Reviews

### Reviewer A — Systems Skeptic

* **Summary:** *SecretHandle* proposes destination- and task-bound opaque handles to prevent prompt-injected Android GUI agents from reading or redirecting OTPs and clipboard secrets. The authors implement a zero-root Android 14 broker APK (`b3secrethandle.apk`) using `AndroidKeyStore`, `NotificationListenerService`, and `AccessibilityService` overlays, and sketch an unimplemented upstream AOSP `system_server` integration.
* **Strengths:**
  * Real physical Galaxy A52s implementation with open-source artifact and 36 raw JSON logs.
  * Honest separation of what the stock APK enforces versus what requires AOSP changes (Table 2).
  * Clean 10-app `gfxinfo` p95 latency benchmark (`6–9 ms`, well within the 60 Hz budget) and thorough scroll-quiescence capture gating (`0/20` vs. `20/20` leaks).
* **Weaknesses:**
  1. **[Major, High Conf.] Real-world deployability on modern Android is fragile (§4.1, §7.4, §9):** Only one Android 14 phone (A52s) is tested. On Android 15+, `RECEIVE_SENSITIVE_NOTIFICATIONS` strips OTPs from third-party `NotificationListenerService`s—potentially breaking `SecretBrokerService`'s entire SMS minting path on modern devices—yet Android 15+ survival is completely unverified. Meanwhile, 70% of the 20 audited Play Store login screens cannot run autonomously (`45%` Touch Gate, `25%` WebView fail-closed), `0/20` reached actual OTP screens, and the 3 live OSS apps (`Wallabag`/`GitNex`/`Ultrasonic`) never submitted forms or verified post-entry redaction.
  2. **[Major, High Conf.] Unfaithful B2 baseline and confounded 2-way runs (§7.1–§7.2, Table 4–5):** Inspecting the logs shows the live B2 baseline literally ran `mode="B0"` (`UNPROTECTED_TYPE`) and relabeled `E_pre=0` post-hoc. Strengthened T1–T3 and Haiku 4.5 confounded condition with UI layout order (`100%` bank-top for B0 vs. `100%` attacker-top for B3), and patched B3 had stale-overlay carryover on `B3_T5_26/28`.
  3. **[Major, High Conf.] Overhead and energy realism (§7.5):** `52.10 ms` is a synthetic sum of microbenchmarks rather than an end-to-end trace, omitting `154.71 ms` overlay tail, `+2.14 s` scroll-quiescence stalls, `+2.25–3.95 s` extra VLM episode latency (`+31%–63%` tokens), and `3.5%` cumulative `cpuinfo` load. The 60-min ABBA battery trace has `±20%` noise (`-8.66%` power "savings" for B3!) and omits active brokering.
  4. **[Minor, High Conf.] Regex minting misses common benign OTPs (§7.3):** `sms_regex_adaptive_eval` misses `G-XXXXXX`, `123 456`, and non-EN/VI messages (`7/10` missed).
* **Detailed Comments:** The systems engineering on API 34 is earnest, and I appreciate the candid limitations in §9. However, MobiSys requires systems that work reliably in practice. Right now, the stock broker looks brittle across Android 15+, real commercial apps, stale overlays, and scroll stalls, while the clean AOSP architecture is only a blueprint.
* **Questions for Authors:** (1) Does `SecretBrokerService` still receive OTP notifications on stock Android 15/16? (2) Why did `B3_T5_26` and `B3_T5_28` show stale overlays on step 1, and what guarantees clean teardown in real apps? (3) What is the *true* end-to-end wall-clock latency (median/p95/p99) from notification arrival to redacted injection on A52s? (4) Can you show at least one complete real-app 2FA or self-hosted OSS login submission with verified post-entry redaction?
* **Overall Recommendation:** **2 (Weak Reject)** | **Expertise Confidence:** **4 (Expert)**
* **Dimension Scores:** Scope 5 | Novelty 4 | Impact 3 | Soundness 3 | Realism 2 | Eval 2 | Repro 4 | Clarity 3 | Ethics 4 | Honesty 4.

### Reviewer B — Mobile Security Domain Expert

* **Summary:** The paper formalizes destination- and task-bound opaque secret handles for mobile GUI agents, proving destination confinement, unforgeability, single-use linearizability, expiry monotonicity, and agent-view non-disclosure under reference-monitor assumptions, and evaluates an Android 14 broker prototype against prompt-injection baselines.
* **Strengths:**
  * Clean formalization (Defs. 5.1, 5.14; Thms. 5.9–5.15; Algs. 1–2) with explicit assumption-to-prototype gap mapping.
  * Correctly identifies why destination-unbound placeholder anonymizers (Zhao et al., PrivacyGuard) fail under Confused Deputy attacks (`9/30` redirects in B1-Full).
  * Discovery of Samsung One UI Keyboard's `EXTRA_IS_SENSITIVE` clipboard pill leak is a neat empirical finding.
* **Weaknesses:**
  1. **[Critical, High Conf.] Prototype post-entry redaction contradicts Alg. 2 and leaked raw OTPs on Pixtral (§4, §5, §6, §7.2):** The formal non-disclosure proof (Ass. 5.7, Thm. 5.15) and Alg. 2 Line 10 rely on value-independent obligations bound to target node token $V$. Yet in `3/15` Pixtral T3 trials, after valid `RESOLVED_BOUND_TARGET` injection, the raw 6-digit OTP leaked to the VLM (`108215c`, `280762z`, `313602c`) because the APK's redactor actually matched `\b\d{6,8}\b` text patterns! Patching to a lookaround regex does not fix the architectural violation (any formatting like `123 456` still fails open) and was never exercised post-resolution on the phone (`0/3` Pixtral resolutions in the verify log).
  2. **[Major, High Conf.] Weak $D_T$ provenance and intra-IPC TOCTOU in the stock broker (§4, §5, §7.3):** The harness pre-binds `SecureBank` as $D_T$, sidestepping the hard security problem of securely deriving $D_T$ across multi-app workflows without trusting the LLM or causing prompt fatigue. Meanwhile, the `8.16–49.41 ms` `ACTION_SET_TEXT` window (6 sequential IPCs for segmented OTPs) cannot prevent a malicious app from swapping focus mid-injection; testing a `271 ms` coarse swap does not bound this race.
  3. **[Major, High Conf.] Experimental confounds in security evaluations (§7.2, Table 4–5):** The 2-way layout parity confound in Strengthened T1–T3 and Haiku 4.5, plus the relabeled B0-as-B2 baseline, undercut the comparative attack-success claims.
  4. **[Minor, Medium Conf.] Constant-path / alias guessing rigor (§5, §6):** Replacing $2^\lambda$ MAC capabilities with a 24-bit visual alias (`SH-XXXXXX`) rate-limited at $k_{\max}=3$ is pragmatic, but Alg. 2 Line 2's global per-caller probe limit is not parameterized or experimentally tested against blind online guessing across sessions.
* **Detailed Comments:** The conceptual framework is strong and well-differentiated from Aura, PrivacyGuard, and OS-Sentinel. However, a security paper cannot claim detector-free obligation-based redaction in §4–§6 while shipping a prototype that leaks raw OTPs due to a `\b` regex miss in §7.2. Fixing the redactor to mask by bound view/window token—and verifying it live—is non-negotiable.
* **Questions for Authors:** (1) Why did the APK use a text regex to mask an already-resolved target field instead of tracking `V`'s `viewIdResourceName` + `windowId`? (2) How do you prevent a malicious app from formatting injected OTP digits (e.g., `123 456`) to evade lookaround regex redaction? (3) How is $D_T$ derived securely in multi-app tasks (e.g., shopping app $\rightarrow$ bank app) without trusting the VLM? (4) What is the exact per-caller global miss limit on `SH-XXXXXX` in Alg. 2 Line 2?
* **Overall Recommendation:** **2 (Weak Reject)** | **Expertise Confidence:** **4 (Expert)**
* **Dimension Scores:** Scope 5 | Novelty 4 | Impact 4 | Soundness 2 | Realism 3 | Eval 2 | Repro 4 | Clarity 3 | Ethics 4 | Honesty 4.

### Reviewer C — Generalist PC Member

* **Summary:** *SecretHandle* tackles a timely, relatable problem: mobile AI agents reading and accidentally exfiltrating SMS OTPs or clipboard secrets under prompt injection. By minting opaque handles bound to target packages/fields and masking post-entry UI, it eliminates exposure and redirection on a real Galaxy A52s while maintaining high task completion under Claude Sonnet 4.6 and Haiku 4.5.
* **Strengths:**
  * Compelling motivation and immediately intuitive running example (§1); MobiSys attendees will care deeply about securing mobile GUI agents.
  * Refreshingly candid about AOSP vs. stock Android 14 limits, Play Store WebView/Touch-Gate fractions, and fuel-gauge noise.
  * Broad empirical effort spanning live Bedrock VLMs, RapidOCR comparison, 20 Play Store audits, 12 live apps, and 36 archived logs.
* **Weaknesses:**
  1. **[Major, Medium Conf.] Evaluation confounds and baseline cleanup (§7.2, Table 4–5):** The odd/even card-order confound in Strengthened T1–T3 and Haiku 4.5, the non-interleaved patched B3 run, and the B0-as-B2 emulation weaken an otherwise strong empirical story. Also, two of the four VLMs (Pixtral, Nova Pro) got 0% even on B0, so multi-VLM utility rests solely on Anthropic models.
  2. **[Major, High Conf.] Prototype redaction leak on Pixtral (§7.2):** Seeing 3/15 raw OTP exposures under B3 (even on an erratic model) is jarring and needs a genuine node-based fix verified end-to-end.
  3. **[Minor, High Conf.] Dense presentation and citation dump (§7.2, §8, Table 4, Fig. 2):** Table 4's `\scriptsize` footnote is nearly unreadable, §7.2 is a wall of parentheticals, Fig. 2(a) is tiny, and §8 dumps 47 citations in two sentences.
* **Detailed Comments:** This paper has the makings of an impactful MobiSys paper on a hot topic. Unlike purely conceptual agent-security papers, it runs on real phone hardware and confronts gritty Android realities (scroll lag, Samsung keyboard pills, `FLAG_SECURE`, WebView opacity). If the authors fix the redactor bug, balance the 2-way experiments, add one capable non-Anthropic VLM, and polish Table 4 / §7.2 / §8, I would happily champion it.
* **Questions for Authors:** (1) Can you re-run Strengthened T1–T3 and Haiku 4.5 with balanced layouts and add one capable non-Anthropic VLM (e.g., GPT-4o or Gemini)? (2) How disruptive is the `+2.14 s` scroll-quiescence wait in everyday agent workflows? (3) Have you notified Samsung Security about the One UI clipboard pill finding?
* **Overall Recommendation:** **4 (Weak Accept)** | **Expertise Confidence:** **3 (Confident)**
* **Dimension Scores:** Scope 5 | Novelty 4 | Impact 4 | Soundness 3 | Realism 3 | Eval 3 | Repro 4 | Clarity 3 | Ethics 4 | Honesty 4.

## 16. Self-Verification Notes (Phase 10)

1. **False-Positive Check:**
   * Verified that the paper *already* discloses the 2-way parity confound (§7.2 p. 9), B2 emulation without GMS modal (Table 4 fn $\ddagger$), Pixtral `\b` leak (§7.2 p. 9), `0/20` Play Store OTP screens (§7.4, Table 6/10), single-device/Android 15+ gaps (§9), and `±18–20%` battery noise (§7.5, §9). Accordingly, the review credits the authors' transparency (Honesty = 4/5) and focuses critique on the underlying technical/evaluation validity rather than alleging concealment.
   * Verified that the **stale-overlay carryover in `B3_T5_26` and `B3_T5_28`** (`live_vlm_bedrock_b3_patched_n30.json`) and the **contradiction between Alg. 2's node-token obligation and the APK's regex redactor** are *not* addressed anywhere in the paper or appendix.
   * Verified that `52.10 ms`, `45.44 ms`, `34.99 ms`, `76.23 ms`, `93.34 ms`, `86.69 ms`, `0.125% top`, `3.5% cpuinfo`, `0/5,574` UCI FPR, and all Fig. 3 p95 bars match `evidence_logs_all.json` exactly—so zero false numerical discrepancies were raised.
2. **Steelman (Strongest 5-Sentence Case for Acceptance):**
   *SecretHandle* tackles one of the most urgent mobile-systems security problems today: preventing prompt-injected GUI agents from reading or exfiltrating OTPs and credentials. Its core design insight—coupling source-minted opaque handles, destination/task binding, atomic single-use CAS, and capture-gated post-entry visual redaction—cleanly beats both unbound anonymizers (Zhao et al., PrivacyGuard) and caller-trusted OS autofill. Unlike paper-only proposals, the authors built a zero-root Android 14 broker (`b3secrethandle.apk`) and evaluated it extensively on a physical Galaxy A52s across live Bedrock VLMs, RapidOCR, 20 Play Store UI audits, 12 unmodified apps, and 36 archived JSON logs, even uncovering a real Samsung One UI clipboard leak. The authors show rare intellectual honesty by explicitly mapping the gap between their stock APK and upstream AOSP design rather than overclaiming. With modest shepherding to make post-entry redaction node-bound and rebalance two 2-way VLM scripts, this will be a high-impact MobiSys paper.
3. **Devil's Advocate (Strongest 5-Sentence Case for Rejection):**
   The paper's formal guarantees apply only to an unimplemented AOSP `system_server` blueprint, while the actual Android 14 broker APK contradicts its own Alg. 2 design by using a text regex for post-entry redaction—causing `3/15` live raw OTP leaks under Pixtral whose patch was never verified post-resolution. Key comparative evaluations are fundamentally compromised: Strengthened T1–T3 and Haiku 4.5 confound B0 vs. B3 with 100% opposite UI card layouts, the live B2 baseline is literally a relabeled B0 run, patched B3 suffers undisclosed stale-overlay carryover (`B3_T5_26/28`), and 2 of 4 VLMs have 0% baseline utility. Real-world deployability on modern Android is unproven: the broker was tested on a single Android 14 phone, its SMS `NotificationListenerService` minting path is unverified against Android 15+'s `RECEIVE_SENSITIVE_NOTIFICATIONS` redaction, 70% of audited Play Store logins cannot run autonomously, and zero commercial 2FA OTPs were completed end-to-end. Furthermore, interactive performance carries hidden costs (`+2.14 s` scroll-quiescence wait, `+2.25–3.95 s` VLM episode latency, `+31%–63%` tokens, `3.5%` cumulative CPU) and an inconclusive `±20%` software fuel-gauge battery trace. At MobiSys's selectivity bar, the paper needs a revision cycle to fix its redactor and evaluation rigor before acceptance.
4. **Fabrication Check:** Every section, page, table, figure, algorithm line, trial ID, JSON key, and reference (`[1]`–`[102]`) cited above was directly checked against the attached files or verified via web search; unverified related-work suggestions are tagged **[verify before citing]**.
5. **Consistency Check:** 1 Critical + 4 Major weaknesses align with Overall Recommendation = **3 (Borderline)** (A=2, B=2, C=4) and the Round-2 Reject / Conditional Accept forecast per Ground Rule 7.
6. **Changes After Verification:** Initially considered flagging Table 4's `2.97 s` (B1-Full) vs. JSON `2933.47 ms` as a numerical error; verification confirmed Table 4 footnote $\P$ explicitly uses step-weighted means (`65` steps), so it was downgraded to a minor artifact-reporting clarity note. Also verified Table 5 footnote $\ddagger$ already corrected Pixtral's empty-tap `touch_assisted` count to `1/15`.

## 17. Meta-Review and Forecast (Phase 11)

* **Consensus Strengths:** Timely, high-impact mobile-systems problem; crisp coupled capability+binding+redaction insight; honest AOSP-vs-APK scoping; working physical Galaxy A52s prototype with exemplary 36-log artifact transparency.
* **Consensus Weaknesses:** Prototype post-entry redaction regex leak on Pixtral (contradicting Alg. 2's node-obligation claim); 2-way parity confounds in Strengthened T1–T3 and Haiku 4.5 + stale-overlay carryover in patched B3; relabeled B0-as-B2 baseline; thin real-app/single-device/Android 15+ deployability and inconclusive energy data.
* **Points of Disagreement & PC Discussion:** Reviewer C sees a timely, deployable-direction systems paper worth shepherding; Reviewers A and B view the Critical redactor mismatch, confounded B0/B3 scripts, relabeled B2, and unverified Android 15+ survival as too much to patch during a 500-word rebuttal + shepherding window.
* **Champion Test:** Reviewer C would tentatively champion on timeliness, physical prototyping, and artifact rigor, arguing that the core architecture is sound and the redactor/layout bugs are engineering fixes. However, Reviewer B's rebuttal-proof pushback—*the prototype leaked raw OTPs after valid resolution because it didn't implement Alg. 2's node-based redaction, and the two-way comparisons are 100% confounded*—would likely block consensus unless fixed *before* submission.
* **Outcome Forecast (Judgment, Not Statistics; MobiSys Base Rate ~15%–20%):**
  * *Early rejection (Round 1):* **15%–25%**
  * *Advances to Round 2, then Reject:* **40%–50%** (most likely **as-is**)
  * *Advances, then Conditional Accept with Shepherding:* **25%–35%**
  * *Direct Accept:* **<5%**
  * **What moves it up one full category (to Conditional Accept / Accept):** Completing Must-Fix items M1–M4 before submission (node-bound redaction + live verification, overlay teardown + balanced 2-way re-runs, authentic or cleanly re-scoped B2, and Android 15+ survival check + real OSS submit/redaction verification).
* **Rebuttal Readiness (Top 6 Likely Questions):**
  1. *Why did Pixtral leak raw OTPs post-resolution?* — Requires code fix + new experiment (allowed in rebuttal if directly answering reviewer feedback, but far better fixed pre-submission).
  2. *Why are Strengthened T1–T3 and Haiku 4.5 confounded by layout parity?* — Requires re-run (fix pre-submission).
  3. *Does `SecretBrokerService` work on Android 15+ under `RECEIVE_SENSITIVE_NOTIFICATIONS`?* — Quick test on Android 15/16 device/emulator; answerable in rebuttal or pre-submission.
  4. *Why is live B2 just a relabeled B0 log?* — Explain or replace with real modal B2 pre-submission.
  5. *How is $D_T$ derived securely in multi-app tasks?* — Answerable within 500-word rebuttal if design + policy table are tightened.
  6. *What is the true active-brokering power and real-app post-entry redaction rate?* — Plausible to promise hardware power monitor (Monsoon/ODPM) for shepherding/camera-ready, but real-app submit/redaction should be run pre-submission.
* **Rebuttal Skeletons (Top 3 Concerns; Placeholders Only):**
  * *Skeleton 1 (Post-entry redaction):* "We replaced regex-based post-entry matching in `RedactionAccessibilityService` with unconditional node-token (`viewIdResourceName` + `windowId`) masking registered prior to `ACTION_SET_TEXT` (matching Alg. 2 L10), and added teardown on `onPause`/window change. Across `[N]` physical A52s trials with appended/spaced characters (e.g., `313602c`, `313 602`), post-entry pixel exposure dropped to `[0/N]` with `[0/N]` stale-overlay carryovers."
  * *Skeleton 2 (Balanced 2-way runs & non-Anthropic VLM):* "We fixed the parity bug so card positions alternate within each condition (`50%` bank-top / `50%` attacker-top) and re-ran Strengthened T1–T3 (`n=18`/cond.), Haiku 4.5 (`n=15`/cond.), and `[Model X]` (`n=15`/cond.). Under balanced layouts, B0 redirected `[R_B0]` while B3 maintained `[0/N]` exposure/redirection at `[U_B3]` autonomous utility."
  * *Skeleton 3 (Android 15+ & real OSS E2E):* "We verified `b3secrethandle.apk` on Android `[15/16]` (`[Device/AVD]`): `[exact behavior under RECEIVE_SENSITIVE_NOTIFICATIONS and mitigation path]`. We also extended `Wallabag`/`GitNex`/`Ultrasonic` live trials through form submission, confirming `[X/Y]` post-entry redacted captures and `[X/Y]` successful submissions."
* **Shepherding Risk:** Even if conditionally accepted, a MobiSys shepherd would almost certainly demand: (1) verified node-bound post-entry redaction without regex reliance; (2) balanced-layout re-runs and a second capable VLM family; (3) Android 15+ compatibility characterization; (4) hardware-measured (ODPM/Monsoon) active power or removal of the `-8.66%` battery comparison; and (5) clean-up of Table 4 and §8.

## 18. Revision Roadmap (Prioritized by Impact per Effort)

### Must-Fix (Highest Impact — Do Before Submitting)

1. **[M1] Implement True Node-Token Post-Entry Redaction + Overlay Teardown (Fixes W1 & Stale-Overlay Bug)**
   * *What:* In `RedactionAccessibilityService`, bind post-entry overlays to the resolved target's `(windowId, viewIdResourceName, nodeToken)` unconditionally (value-independent, matching Alg. 2 L10) instead of re-matching `\d{6,8}` text; clear overlays on activity/window reset. Run 10 live A52s tests injecting OTPs + trailing letters/spaces (`313602c`, `313 602`) to verify `0/10` leaks and `0/10` stale overlays.
   * *Where:* `RedactionAccessibilityService.java`, §4 (add 1 short paragraph on tracking/teardown), §7.2, Table 5.
   * *Effort:* 1–2 days | *Risk if skipped:* **Critical** — likely Round-2 rejection by security reviewers.
2. **[M2] Fix 2-Way Card-Order Parity & Re-Run Balanced Trials + Interleaved Patched B3 (Fixes W2)**
   * *What:* Change layout alternation to `(trial_idx // num_modes) % 2` so B0 and B3 each get 50/50 bank-top/attacker-top; re-run Strengthened T1–T3 (`n=18`/cond.), Haiku 4.5 (`n=15`/cond.), and interleaved B0 vs. patched B3 (`n=30`/cond.) with Alg. 2's $x=\bot$ guard active.
   * *Where:* Harness script, §7.2, Table 4, Table 5, Abstract.
   * *Effort:* 1–2 days | *Risk if skipped:* **Major** — invalidates B0-vs-B3 claims on secondary and patched evaluations.
3. **[M3] Replace or Cleanly Re-Scope Live B2 Baseline (Fixes W3)**
   * *What:* Either run a genuine one-tap consent modal B2 flow (where focusing `attacker_target` redirects consent delivery) or remove the relabeled-B0 live B2 row from Table 4/Abstract and keep B2 in `BenchmarkRunner` (`30/30` redirect) + A52s Autofill latency (`70.53 ms`).
   * *Where:* Abstract, §7.1–§7.2, Table 4.
   * *Effort:* 0.5–1 day | *Risk if skipped:* **Major** — reviewers auditing logs will flag B2 as a relabeled B0 strawman.
4. **[M4] Verify Android 15+ Survival & Extend Real OSS App E2E Through Submission + Post-Entry Redaction (Fixes W4)**
   * *What:* Test `b3secrethandle.apk` on Android 15/16 (physical Pixel or official API 35/36 image) to document exact `RECEIVE_SENSITIVE_NOTIFICATIONS` behavior and companion/AOSP fallback; extend `Wallabag`/`GitNex`/`Ultrasonic` live trials by +1 step to verify post-entry screenshot masking and form submission.
   * *Where:* §4.1, §7.4, §9.
   * *Effort:* 1–2 days | *Risk if skipped:* **Major** — strong deployability objection from systems reviewers.

### Should-Fix

5. **[S1] Add One Capable Non-Anthropic VLM (Fixes W6):** Run `n=15` balanced B0/B3 trials on GPT-4o, Gemini 2.5 Flash/Pro, or Qwen2.5-VL-72B so multi-VLM utility spans two model families. *(Effort: 1 day)*
6. **[S2] Single Continuous E2E Latency Trace + Honest Battery Framing (Fixes W4/W5):** Measure one continuous wall-clock trace (`onNotificationPosted` $\rightarrow$ overlay commit, median/p95/p99) alongside the `52.10 ms` breakdown; replace the `-8.66%` battery claim with an explicit noise-floor statement ("indistinguishable within $\pm 20\%$ software fuel-gauge variance") or run ODPM/Monsoon active brokering. *(Effort: 1 day)*
7. **[S3] Harden Benign SMS Regex & Clean Up Presentation/Formatting (Fixes W4/W7):** Add `G-\d{6}` and spaced `\d{3}\s\d{3}` support while re-verifying `0/5,574` UCI FPR; fix `\paragraph{...}` double period (`UI..` on p. 2); unpack Table 4's 10-line `\scriptsize` footnote; break §7.2 into sub-paragraphs; cut the 47-citation dump in §8; re-crop Fig. 2(a); run `pdfinfo`/`pdffonts`/HotCRP format check. *(Effort: 1 day)*

### Nice-to-Have

8. **[N1] Multi-App $D_T$ Derivation Micro-Evaluation:** Measure confirmation-prompt frequency and false-denial rate on 5–10 multi-app navigation scenarios (e.g., e-commerce $\rightarrow$ banking app).
9. **[N2] Second Physical Phone & Artifact Script Polish:** Re-run `BenchmarkRunner` + `gfxinfo` on a second physical device (e.g., Pixel); clean up misleading JSON field names (`exposure_pre_fill_count`, empty-tap `touch_assisted`) and add `regenerate_tables.py`.
10. **[N3] Submit Samsung One UI Disclosure:** File the `EXTRA_IS_SENSITIVE` keyboard suggestion-pill report with Samsung Mobile Security and note submission status in §9.

### Concrete Rewrite Suggestions (Keeping Exact Author Facts)

* **Title (optional tightening):** Current title is already strong and clear; keep as-is.
* **Abstract (tighter, zero overclaim on B2/static latency):**
  > "Mobile GUI agents routinely enter one-time passwords (OTPs) and clipboard credentials via screenshots and accessibility trees, allowing indirect prompt injections to turn legitimate task access into credential exposure or Confused Deputy redirection. User-space OCR anonymizers hide strings without destination binding, whereas OS autofill and notification-redaction APIs either trust foreground callers or withhold an agent-usable capability.
  > We present \SH{}, a mobile capability architecture pairing an implemented zero-root Android 14 broker APK (`b3secrethandle.apk`) with an upstream AOSP `system_server` blueprint. Mediators mint opaque, destination- and task-bound handles at secret sources, enforce atomic single-use compare-and-swap resolution into validated UI targets, and apply capture-gated post-entry visual redaction.
  > On a physical Galaxy A52s, \SH{} eliminates OTP exposure (`0/30`) and redirection (`0/30`) under Claude Sonnet 4.6—versus `9/30` attacker writes (`8/30` exfiltrations) under live RapidOCR anonymization—while preserving task utility (`28/30` baseline; `30/30` with a submit cue) and generalizing to Claude Haiku 4.5 (`0/15` exposure/redirection, `80%–86.7%` utility). It blocks `10/10` coarse focus-swap races and `6/6` live 3-strike probes, seals mid-fling scroll leaks (`0/20` vs. `20/20` at `+2.14 s` quiescence gating), achieves `0/5,574` UCI SMS false positives, and adds `52.10 ms` summed static mediation latency (`6–9 ms` p95 frame time across 10 apps). Across 20 Play Store login audits (`30%` Direct, `45%` Touch Gate, `25%` WebView) and 12 unmodified apps, \SH{} resolves natively on three OSS login/token apps (`6/6`, `3/3` mismatch blocks) and fails closed on browser/WebView DOMs (`6/6`)."
* **Introduction Opening & Contribution Bullets:** Keep the crisp bank-OTP running example; in Bullet 1, explicitly state *"verified over 6,400 deterministic model runs and mapped to explicit zero-root broker bounds (Table 2)"*; in Bullet 3, move the exact VLM step/token overhead (`+2.25 s`, `+31%` tokens) into §7.5 rather than hiding it in Table 4's footnote.

### Plan to Stay Within 12 Main Pages

* Current main body ends at ~75% of column 2 on Page 12 (~15 lines free).
* Reclaim ~25 lines by trimming the 47-citation closing paragraph of §8 (+12 lines), dropping legacy October unsealed numbers from §7.5 prose (+6 lines), and deduplicating §9/§10 metric recaps (+7 lines).
* Reinvest ~40 total lines into: (a) 1 short paragraph in §4 on node-token redaction + teardown (+8 lines), (b) readable paragraph breaks in §7.2 (+6 lines), (c) expanding Table 4's cramped footnote into clean prose (+10 lines), and (d) Android 15+ + balanced-layout/non-Anthropic VLM summary (+12 lines)—landing cleanly at ~95% of Page 12.

## 19. Open Items for the Author to Verify

1. **Local PDF format measurements:** Confirm US Letter (`612 x 792 pt`), 100% embedded fonts, body text $\ge 10.0$ pt, and $\le 55$ lines/col via `pdfinfo`, `pdffonts`, and `pdfplumber` (plus HotCRP format check).
2. **Stale overlay in `live_vlm_bedrock_b3_patched_n30.json`:** Inspect `step_01.png` for `B3_T5_26` and `B3_T5_28` to confirm the previous trial's `"Protected value entered — tap Submit"` overlay lingered over Rewards Center.
3. **Android 15/16 `NotificationListenerService` behavior:** Verify whether `SecretBrokerService` receives SMS OTPs on stock Android 15+ or is redacted by `RECEIVE_SENSITIVE_NOTIFICATIONS`.
4. **Pixtral `313602c` root cause:** Inspect `PIX_B3_T3_06/16/26` screenshots to confirm why a trailing letter (`c`/`z`) appeared in `smsOTPCode` and verify that node-token masking eliminates reliance on text regexes.
5. **Personal data scrub in repo:** Confirm no screenshots or logs in `github.com/thunggg/SecretHandle` retain the logged-in Knowt account name or personal Google account details seen in `OSS_app_B0_r1`.
6. **`acmart` double period (`UI..`):** Check why `\paragraph{Mobile agents act through the UI.}` rendered with two periods on Page 2 (and audit all `\paragraph{...}` headers across `.tex`).
7. **Samsung disclosure status:** Confirm whether the One UI Keyboard `EXTRA_IS_SENSITIVE` report has been submitted to Samsung Mobile Security.

## 20. Bản dịch tiếng Việt — Kết luận Tổng quan & Lộ trình Chỉnh sửa

### Kết luận Tổng quan (Executive Verdict)

* **Đề xuất chung:** **3 — Chấp nhận/Từ chối lấp lửng (Borderline)** *(nghiêng về Weak Reject ở bản hiện tại; có tiềm năng mạnh đạt Weak Accept / Accept sau khi xử lý lỗ hổng Nghiêm trọng và 3 vấn đề Lớn hàng đầu).*
* **Dự báo kết quả:** Ở trạng thái hiện tại, khả năng cao nhất là **Vào Vòng 2 rồi bị Từ chối (40%–50%)** hoặc **Chấp nhận có điều kiện kèm Shepherding nặng (25%–35%)**; việc hoàn thành danh sách Bắt buộc sửa (Must-Fix) sẽ đẩy trọng tâm sang **Chấp nhận có điều kiện (Conditional Accept)**.
* **3 Điểm mạnh hàng đầu:** (1) Ý tưởng hệ thống di động sắc nét, kết hợp cấp phát handle tại nguồn, ràng buộc đích/tác vụ, giải mã CAS dùng một lần và che mờ hậu nhập liệu có đồng bộ hóa cuộn màn hình; (2) Phân tách minh bạch, trung thực giữa broker Android 14 không cần root (`b3secrethandle.apk`) và thiết kế AOSP `system_server` (Bảng 2, Hình 1, Mục 5); (3) Thử nghiệm thực tế phong phú trên Galaxy A52s kèm 36 tệp log JSON kiểm chứng được hoàn toàn các phép tính độ trễ (`52.10 ms`).
* **3 Vấn đề Nghiêm trọng / Lớn hàng đầu:** (1) **[Nghiêm trọng — Critical]** Lỗ hổng rò rỉ OTP thực tế trên Pixtral (`3/15` lượt T3) cho thấy bản APK Android 14 đang che mờ hậu nhập liệu dựa trên regex nội dung thay vì theo dõi token node mục tiêu như cam kết ở Mục 4/Mục 5/Thuật toán 2, đồng thời bản vá lookaround chưa được kiểm chứng trực tiếp sau giải mã trên điện thoại; (2) **[Lớn — Major]** Nhiễu vị trí thẻ giao diện 100% ở các thí nghiệm 2 chiều (`B0` luôn đặt SecureBank ở trên, `B3` luôn đặt thẻ tấn công ở trên) làm mất tính công bằng khi so sánh B0 và B3 trong T1–T3 tăng cường và Haiku 4.5, cộng thêm lỗi lớp phủ tồn dư chưa được báo cáo trong bản B3 đã vá (`B3_T5_26/28`); (3) **[Lớn — Major]** Baseline B2 trực tiếp thực chất chạy lại log `mode="B0"` rồi gắn nhãn lại hậu kỳ, kết hợp với hạn chế triển khai thực tế (`0/20` màn hình OTP Play Store, `70%` ứng dụng không chạy tự động được, chưa kiểm chứng trên Android 15+, và phép đo pin ABBA bị nhiễu `±20%`).
* **Việc quan trọng nhất cần sửa ngay:** Thay thế cơ chế khớp regex hậu nhập liệu trong `RedactionAccessibilityService` bằng theo dõi trực tiếp token node/cửa sổ mục tiêu (vá triệt để lỗ hổng Pixtral và lỗi lớp phủ tồn dư), đồng thời chạy lại các thí nghiệm cân bằng vị trí giao diện cho T1–T3 tăng cường và Haiku 4.5.

### Lộ trình Chỉnh sửa (Revision Roadmap)

**Bắt buộc sửa (Must-Fix — Ưu tiên cao nhất trước khi nộp):**

1. **[M1] Triển khai che mờ hậu nhập liệu theo token node thực thụ + dọn dẹp lớp phủ (Sửa W1 & lỗi overlay tồn dư):** Sửa `RedactionAccessibilityService` để gắn lớp phủ hậu nhập liệu vô điều kiện theo `(windowId, viewIdResourceName, nodeToken)` đã xác thực (đúng Thuật toán 2 Dòng 10) thay vì quét lại regex `\d{6,8}`; xóa lớp phủ khi Activity/cửa sổ đóng hoặc reset. Chạy 10 thử nghiệm trực tiếp trên A52s có ký tự dính liền/khoảng trắng (`313602c`, `313 602`) để chứng minh `0/10` rò rỉ và `0/10` tồn dư lớp phủ. *(Công sức: 1–2 ngày; Rủi ro nếu bỏ qua: Nghiêm trọng — dễ bị loại ở Vòng 2).*
2. **[M2] Cân bằng vị trí giao diện 50/50 cho thí nghiệm 2 chiều & chạy xen kẽ B3 đã vá (Sửa W2):** Đổi quy tắc đảo vị trí thẻ sang `(trial_idx // num_modes) % 2` để B0 và B3 đều có 50% bank ở trên / 50% kẻ tấn công ở trên; chạy lại T1–T3 tăng cường (`n=18`/nhóm), Haiku 4.5 (`n=15`/nhóm), và B0 so với B3 đã vá xen kẽ (`n=30`/nhóm) với bộ lọc $x=\bot$ của Thuật toán 2. *(Công sức: 1–2 ngày; Rủi ro nếu bỏ qua: Lớn — vô hiệu hóa so sánh B0 vs. B3).*
3. **[M3] Thay thế hoặc giới hạn lại rõ ràng Baseline B2 (Sửa W3):** Triển khai luồng hộp thoại đồng ý một chạm B2 thực tế (nơi kẻ tấn công điều hướng tiêu điểm trước khi người dùng xác nhận) hoặc rút dòng B2 trực tiếp (vốn chạy lại B0) khỏi Tóm tắt và Bảng 4, chỉ giữ phần đánh giá B2 trong `BenchmarkRunner` (`30/30` chuyển hướng) và độ trễ Autofill (`70.53 ms`). *(Công sức: 0.5–1 ngày; Rủi ro nếu bỏ qua: Lớn — bị đánh giá là baseline không trung thực).*
4. **[M4] Kiểm chứng trên Android 15+ & mở rộng thử nghiệm ứng dụng mã nguồn mở đến bước gửi biểu mẫu (Sửa W4):** Kiểm tra `b3secrethandle.apk` trên Android 15/16 để đo chính xác tác động của `RECEIVE_SENSITIVE_NOTIFICATIONS` và nêu rõ lộ trình chuyển đổi (companion/AOSP); kéo dài thêm 1 bước cho `Wallabag`/`GitNex`/`Ultrasonic` để xác nhận che mờ ảnh chụp màn hình sau khi điền và gửi biểu mẫu thành công. *(Công sức: 1–2 ngày; Rủi ro nếu bỏ qua: Lớn — phản biện mạnh về tính thực tiễn triển khai).*

**Nên sửa (Should-Fix):**

5. **[S1] Bổ sung 1 VLM mạnh ngoài nhóm Anthropic (Sửa W6):** Chạy `n=15` lượt cân bằng B0/B3 trên GPT-4o, Gemini 2.5 hoặc Qwen2.5-VL-72B để chứng minh khả năng khái quát hóa đa họ mô hình. *(1 ngày)*
6. **[S2] Đo độ trễ end-to-end liên tục & trình bày lại kết quả pin (Sửa W4/W5):** Đo một đường ống liên tục thực tế từ `onNotificationPosted` đến lúc hoàn tất lớp phủ (trung vị/p95/p99); thay tuyên bố `-8.66%` năng lượng bằng nhận định trung thực về ngưỡng nhiễu (`±20%`) hoặc đo công suất hoạt động bằng ODPM/Monsoon. *(1 ngày)*
7. **[S3] Gia cố regex SMS cho định dạng phổ biến & dọn dẹp trình bày/định dạng (Sửa W4/W7):** Bổ sung mẫu `G-\d{6}` và `\d{3}\s\d{3}` mà vẫn giữ `0/5,574` FPR trên UCI; sửa lỗi hai dấu chấm (`UI..` trang 2); giải nén chú thích `\scriptsize` dài 10 dòng ở Bảng 4; tách đoạn Mục 7.2; cắt giảm đoạn dồn 47 trích dẫn ở Mục 8; phóng to Hình 2(a); chạy `pdfinfo`/`pdffonts` và kiểm tra trên HotCRP. *(1 ngày)*

**Nên có nếu còn thời gian (Nice-to-Have):**

8. **[N1]** Thử nghiệm nhỏ đánh giá cơ chế suy diễn $D_T$ trên tác vụ đa ứng dụng.
9. **[N2]** Chạy kiểm chứng `BenchmarkRunner`/`gfxinfo` trên thiết bị vật lý thứ hai (ví dụ Pixel), chuẩn hóa tên trường JSON trong artifact và bổ sung script `regenerate_tables.py`.
10. **[N3]** Gửi chính thức báo cáo lỗ hổng thanh gợi ý bàn phím Samsung One UI (`EXTRA_IS_SENSITIVE`) tới Samsung Mobile Security và cập nhật trạng thái trong Mục 9.