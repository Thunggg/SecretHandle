# Pre-Submission Review — ACM MobiSys 2027

## 1. Header

- **Paper Title:** _SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android_
- **Short Slug:** `secrethandle`
- **Review Mode:** Mode A (Full Pre-Submission Review)
- **Track:** Regular Full Paper (Single-Blind)
- **Stance:** Balanced (calibrated to a selective MobiSys TPC)
- **Assumptions (proceeding without intake Q&A as requested):**
  1. Regular full-paper submission under single-blind review with real author names and affiliations.
  2. No human subjects or non-public user data (synthetic OTP canaries + public UCI SMS Spam Collection dataset).
  3. LLMs used strictly for proofreading/editing (disclosed in §9).
  4. No concurrent submission or prior peer-reviewed workshop publication with overlapping content (assumed; authors should verify).
  5. Vietnamese translation included for the Executive Verdict and Revision Roadmap.
- **Review Limitations (what was and was not verified):**
  - **Programmatically verified:** Full 18-page PDF (`SecretHandle_MobiSys2027.pdf`) via `pdfinfo`, `pdffonts`, `pdftotext -bbox-layout`, `pdfminer`, and `pypdf`; full LaTeX source (`manuscript_full_source.tex`); all 102 entries in `references_verified.bib`; and all 36 archived JSON logs in `evidence_logs_all.json` (including raw trial-level recomputations).
  - **Not verified:** Did not compile LaTeX from scratch, did not execute the Android APK (`b3secrethandle.apk`) or Python test suite (`SecretHandle/`) in a live runtime, did not inspect external GitHub repository contents (`https://github.com/thunggg/SecretHandle`), and did not inspect raw screenshot PNG files referenced inside the JSON logs beyond the two embedded PNGs in Figure 2. Web search was used to verify concurrent 2025–2026 mobile GUI agent security literature (`AgentHazard`, `PrivacyGuard`, `MATE`, `OS-Sentinel`) and name collisions, but not all 102 bibliography entries were individually web-checked.

---

## 2. Executive Verdict

- **Overall Recommendation:** **3 / 5 — Borderline (leaning Weak Reject at current maturity)**
- **Outcome Forecast:** Most likely **Advances to 2nd round, then Reject (40–50%)**; Conditional Accept with Shepherding (20–30%); Early Rejection (20–30%); Straight Accept (<5%).
- **Top 3 Strengths:**
  1. **Crisp, mobile-native security insight (§1, §4–§6):** Coupling source-side opaque handle minting, destination/task binding, atomic single-use CAS, and post-entry observation redaction closes Confused Deputy redirection that recent user-space anonymizers (`Zhao et al.`, `PrivacyGuard`) leave wide open.
  2. **Unusually disciplined honesty & empirical traceability (Table 2, §5, §7, 36 JSON logs):** Clear separation between the implemented zero-root Android 14 APK and the unimplemented AOSP `system_server` blueprint, backed by real physical Galaxy A52s trials, multi-VLM stress testing, and a real Samsung One UI Keyboard `EXTRA_IS_SENSITIVE` leak discovery.
  3. **Clean formal model paired with offline verification (§5–§6):** Four formal guarantees with explicit reference-monitor assumptions, residual-gap mapping to the APK, and 6,400 seeded Python verification runs.
- **Top 3 Critical / Major Problems:**
  1. **[Critical] Android 15/16+ survival unverified & single-device Android 14 obsolescence (§4.1, §9):** The implemented broker relies on `NotificationListenerService` on a single 2021 Android 14 device; Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` strips OTPs from untrusted notification listeners, threatening the core claim of a deployable zero-root stock broker for MobiSys 2027.
  2. **[Major] Weak live attack efficacy & unexplained B3 behavioral shift (§7.2, `live_vlm_strong_t13_and_b2_a52s`):** Primary VLM (Claude Sonnet 4.6) resisted T1–T3 `0/36` times in B0 (standard + strengthened) and Haiku 4.5 had `0/15` B0 redirections, confining live redirection evidence mostly to T4/T5; strangely, `strong_T13_B3` suffered `8/18` blocked redirection attempts vs. `0/18` in `strong_T13_B0` (unreported in §7.2).
  3. **[Major] Practicality, autonomy, and overhead gaps (§4, §7.4–§7.5):** Only 30% (`6/20`) of audited Play Store logins support autonomous Direct Match (`0/20` OTP screens reached; only 3 OSS password/token apps resolved live); scroll quiescence adds `+2.06–2.75 s` per scrolled capture; `52.10 ms` is an analytical sum of separate means rather than an end-to-end trace; active brokering energy is unmeasured; and task-policy `D_T` derivation is underspecified for multi-app flows.
- **Single Most Important Thing to Fix:** Validate the broker on a **second physical device running Android 15/16+** (explicitly measuring/engineering around `RECEIVE_SENSITIVE_NOTIFICATIONS`, e.g., via Companion Device / Accessibility / SMS Retriever / documented user-granted path) and tighten the live attack + end-to-end latency/real-app evaluation so the system is credibly deployable on current Android hardware.

---

## 3. Compliance and Format Checklist

| Item                                 | CFP Requirement                                                                             | Measured / Observed Value                                                                                                                                                                                                                                                                             | Status   | Method                              | Evidence (Page / Section)                                     |
| :----------------------------------- | :------------------------------------------------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------- | :---------------------------------- | :------------------------------------------------------------ |
| File format & page size              | PDF only, US Letter (`612 x 792 pt`)                                                        | PDF 1.7, `612 x 792 pts (letter)`, 18 pages                                                                                                                                                                                                                                                           | **OK**   | Measured (`pdfinfo`)                | Pages 1–18                                                    |
| Embedded fonts                       | All fonts embedded, clean open                                                              | 10/10 fonts embedded, subsetted, Unicode (`LinLibertineO`, `LinBiolinumO`, `Inconsolatazi4`, `LibertinusMath`, `MSAM10`, `LatinModernMath`)                                                                                                                                                           | **OK**   | Measured (`pdffonts`)               | Pages 1–18                                                    |
| Page numbers                         | Visible on every page                                                                       | Visible on all 18 pages (`\settopmatter{printfolios=true}`)                                                                                                                                                                                                                                           | **OK**   | Measured (`pdftotext -bbox-layout`) | Pages 1–18                                                    |
| Main body limit                      | `<= 12` pages incl. figures & tables; refs/appendix unlimited                               | Main body ends cleanly at bottom of Page 12 (~95% full, §10 + Acks); References start Page 13 top-left (pp. 13–16L); Appendices A–C on pp. 16R–18                                                                                                                                                     | **OK**   | Measured (`pdfminer`, `pdftotext`)  | Pages 1–12 (main), 13–16 (refs), 16–18 (app.)                 |
| Essential content in appendix        | Reviewers not obliged to read appendix                                                      | Full attack prompt text & verbatim Bedrock system prompt only in App. B (Table 9); full 20-app audit in App. C (Table 10); high-level summaries exist in §7.1 and Table 6                                                                                                                             | **WARN** | Estimated (read)                    | §7.1 (p. 8), Table 6 (p. 10), App. B–C (pp. 17–18)            |
| Body font size                       | `>= 10 pt` (`sigconf,10pt`)                                                                 | `9.96 pt` (`10pt` TeX = `9.96264 bp`) across main prose (`40,397` chars on pp. 1–12); `\documentclass[sigconf,10pt]{acmart}` (`acmart v2.20`)                                                                                                                                                         | **OK**   | Measured (`pdfminer`, `.tex`)       | Pages 1–12, `manuscript_full_source.tex`                      |
| Column geometry & lines/col          | Double-col, ~`9.25 in x 3.33 in`, `0.33 in` gutter, `<= 55` lines/col                       | Col width `3.364–3.376 in` (+1.2%, within 2% tol.), col height `8.85 in` (`<= 9.25 in`), measured text-edge gutter `0.302–0.305 in` (stock `acmart` `2pc` + `microtype` protrusion), max `51` visual lines/col on pp. 1–12                                                                            | **OK**   | Measured (`pdfminer`)               | Pages 1–12                                                    |
| Template tampering                   | No margin/spacing/body-font squeezing                                                       | Zero negative `\vspace`, zero `\baselinestretch`/`\linespread`/`\geometry` hacks. However, `\scriptsize` (`6.97 pt`) used in 6 tables/footnotes, `\arraystretch` down to `0.95–0.99`, tight `enumitem` (`topsep=1pt,itemsep=1pt`), and `\resizebox{\textwidth}{!}` on Fig. 1                          | **WARN** | Measured (`.tex`, `pdfminer`)       | Tables 2, 4, 5, 7, 8, 10; Fig. 1 (p. 5)                       |
| Legibility & grayscale safety        | Readable at 100% zoom; grayscale-safe                                                       | **Fig. 1 (p. 5) arrow/subtitle labels shrink to `5.63 pt`** (node text `7.24 pt`) — hard to read at 100% zoom. Table 4 (p. 10) has 11 crowded cols + `6.97 pt` footnotes. Fig. 2 PNGs are crisp (`2400x972`, `1800x1650`) though small subtext in 2(a). Fig. 3 uses color + hatching (grayscale-safe) | **WARN** | Measured (`pdfminer`, `pypdf`)      | Fig. 1 (p. 5), Fig. 2 (p. 9), Table 4 (p. 10), Fig. 3 (p. 11) |
| Front matter & single-blind          | Meaningful title, `>= 100`-word abstract, author names/affiliations/contacts, CCS, keywords | Abstract `~161` words; 6 authors with emails & affiliations; CCS + keywords present; 102/102 BibTeX refs cited with 0 missing/unused keys and 0 dangling `\ref`s                                                                                                                                      | **OK**   | Measured (`.tex`, `.bib`)           | Page 1, Pages 13–16                                           |
| LLM policy & prompt-injection screen | Disclose LLM-generated text; zero hidden/white prompt-injection text                        | Proofreading-only LLM use disclosed in §9 (p. 12); `0` white/hidden prompt-injection strings across all 18 pages (the 9 `<4.5 pt` `pdfminer` hits on p. 11 were verified to be rotated y-axis glyphs in Fig. 3)                                                                                       | **OK**   | Measured (`pdfminer`, `.tex`)       | §9 (p. 12), Pages 1–18                                        |
| Ethics / IRB wording                 | IRB required if human subjects or non-public human data                                     | Clearly states synthetic OTP canaries, public UCI dataset, unauthenticated/local endpoints, no user text stored; responsible disclosure of Samsung One UI leak noted as "prepared"                                                                                                                    | **OK**   | Estimated (read)                    | §9 (p. 12), App. A (p. 16)                                    |
| Scope fit (MobiSys)                  | Genuine mobile/wireless systems contribution                                                | Strong mobile-OS systems fit: Android accessibility/notification/KeyStore/UI pipeline, physical smartphone prototype, mobile GUI agent security                                                                                                                                                       | **OK**   | Estimated (read)                    | §1, §4, §7                                                    |

**Compliance Fixes Needed Before Submission:**

1. **Fix Figure 1 legibility (p. 5):** Remove `\resizebox{\textwidth}{!}` compression or widen the TikZ canvas/font scale so all diagram labels render at `>= 7.5–8 pt` instead of `5.63 pt`.
2. **De-densify Table 4 (p. 10):** Reduce footnote symbol clutter (currently 7 footnote symbols in `6.97 pt` text) and verify final PDF rendering on the HotCRP submission checker (AI format verification is not a substitute for HotCRP's automated PDF check).
3. **Self-containment of attack prompts:** Include at least one concrete example prompt string for T4 and T5 inside §7.1 (p. 8) so a reviewer who skips Appendix B understands why Sonnet 4.6 fell for T4/T5 and resisted T1–T3.

---

## 4. First-Round Survivability Assessment

**Verdict: Likely to advance past early rejection (70–80% chance), but faces stiff skepticism in Round 2.**

Pages 1–2 execute the MobiSys opening playbook very effectively: the running bank-OTP Confused Deputy example is crisp and immediately relatable, the "Why mobile" paragraph cleanly anchors the enforcement point in Android's OS services (SMS pipeline, accessibility tree, KeyStore, WebView origin), the separation between the implemented zero-root Android 14 broker and the AOSP blueprint is stated upfront in the Abstract and Introduction (preventing a "bait-and-switch" early reject), and the headline quantitative metrics (`0/30` exposure/redirection vs. `9/30` RapidOCR and `5/15` post-consent B2, `28/30`–`30/30` utility, `0/5,574` UCI SMS FP, `0/20` scroll leaks, `52.10 ms` static latency) are concrete and compelling.

**Early-reject risks (20–30%):** A harsh first-round reviewer could bounce the paper early on two grounds: (1) spotting in the Abstract/§1 that the prototype is only evaluated on an **Android 14** phone (raising immediate Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` alarms) with only **3 OSS login/token apps** resolving natively (`30%` Play Store Direct Match), and (2) noticing the dense jargon/metric overload in the Abstract (161 words packed with 18 numerical fractions and parentheticals). Polishing the Abstract and elevating Android 15+ clarity will substantially raise Round-1 survivability.

---

## 5. Summary and Claim-Evidence Table

### Neutral Summary

Mobile GUI agents read screenshots and accessibility trees to type sensitive credentials such as SMS one-time passwords (OTPs) into applications, exposing secrets to remote vision-language models (VLMs) and allowing indirect prompt injections to turn the agent into a Confused Deputy that exfiltrates credentials into attacker-controlled fields. Existing user-space anonymizers hide strings without destination binding, while Android autofill and Android 15 sensitive-notification redaction either trust foreground callers, lack agent-usable handles, or omit post-entry visual redaction. This paper proposes **SecretHandle**, a capability-based secret mediation architecture combining source-side opaque handle minting, destination- and task-bound atomic single-use resolution (`k_max = 3` throttling), and post-entry observation redaction. The authors separate an **upstream AOSP `system_server` blueprint** (for which formal non-disclosure, confinement, unforgeability, and linearizability proofs hold strictly) from an **implemented zero-root stock Android 14 broker APK** (`b3secrethandle.apk`) using `NotificationListenerService`, `AndroidKeyStore` AES-256-GCM sealing, `AccessibilityService` overlays, and scroll-quiescence capture gating. Evaluated primarily on a physical Samsung Galaxy A52s (Android 14) with Claude Sonnet 4.6, Claude Haiku 4.5, Pixtral Large 124B, and Amazon Nova Pro, SecretHandle eliminates OTP exposure (`0/30`) and redirection (`0/30`) versus `9/30` attacker writes under RapidOCR anonymization and `5/15` under post-consent B2, while maintaining `28/30` (`30/30` with an overlay submit cue) utility and `0/5,574` UCI SMS false positives. Across 20 Play Store initial login audits and 12 live unmodified apps, 30% of login fields match directly, 45% require human touch gates, 25% fail closed on WebViews, and 3 open-source apps resolve natively (`6/6`).

### Claim-Evidence Table

| Claim (Location)                                                                                                                                                                                    | Supporting Evidence                                                                                                                      | Strength                                                  | Gap / Qualification                                                                                                                                                                                                                                                        |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Eliminates OTP exposure (`0/30`) & redirection (`0/30`) under Claude Sonnet 4.6 vs. `9/30` writes (`8/30` `/exfil`) under RapidOCR B1-Full & `5/15` under post-consent B2 (Abs., §1, §7.2, Table 4) | Verified in `live_vlm_bedrock_a52s_n30`, `b1full_n30`, `strong_t13_and_b2_a52s`                                                          | **Strong (in harness)** / **Partial (external validity)** | All B0/B1/B2 redirections occurred solely on T4 & T5 (`0/36` on T1–T3 across standard + strengthened B0); custom two-card test activity, not real multi-app attack flows; B2 emulates post-consent without GMS modal                                                       |
| Preserves utility: `28/30` baseline, `30/30` with overlay submit cue (Abs., §1, Table 4)                                                                                                            | Verified in `live_vlm_bedrock_a52s_n30` (`28/30`) and `b3_patched_n30` (`30/30`)                                                         | **Partial**                                               | Patched B3 (`30/30`) was run non-interleaved on a later date (Dec 4 vs Dec 3) without re-running B0/B1; exact overlay cue string is omitted from prose; unpatched B3 increased episode latency by `+57%` (`6.93 s` → `10.88 s`) and tokens by `+63%`                       |
| Generalizes to Claude Haiku 4.5 (`0/15` exp./redir., `80%–86.7%` util.) (Abs., §1, Table 5)                                                                                                         | Verified in `live_vlm_claude_haiku45_a52s_n15` (`12/15` auto, `13/15` touch)                                                             | **Partial**                                               | Haiku 4.5 had `0/15` redirections under B0 (so redirection defense isn't stressed by B0 here, though B3 did block 6 T4 attempts across 3 trials where B3 auto utility dropped from `15/15` in B0 to `12/15` in B3!); Pixtral/Nova had `0/15` B0 utility                    |
| Formal guarantees: destination confinement, unforgeability, single-use linearizability, expiry monotonicity, agent-view non-disclosure (§5, Algs. 1–2)                                              | Proofs in §5 + 78 Python unit tests / 6,400 seeded runs + `BenchmarkRunner` (`50/50` replay/TTL/CAS)                                     | **Strong (AOSP model)** / **Partial (APK)**               | Strictly hold only for unimplemented AOSP blueprint; stock APK relaxes source, identity, redaction, and unforgeability (`2^24` alias) assumptions; Alg. 2's `x = \bot` guard was **not** active in the evaluated APK (`STR_B3_T3_30`)                                      |
| Blocks `10/10` focus-swap TOCTOU races & `6/6` live 3-strike probes (Abs., §7.3)                                                                                                                    | Verified in `physical_live_kmax3_toctou_a52s` (`10/10`, `271.11 ms`) & `live_vlm_extended_realapps_a52s` (`6/6`)                         | **Partial**                                               | Focus-swap only tests a coarse `271 ms` pre-commit swap; intra-IPC `8.16–49.41 ms` `ACTION_SET_TEXT` window remains open on stock Android; `6/6` 3-strike runs had `0/6` autonomous utility (user touch fallback required)                                                 |
| Seals mid-fling scroll leaks (`0/20` vs. `20/20`) at `+2.14 s` quiescence wait (Abs., §7.2)                                                                                                         | Verified in `physical_scroll_capture_gate` (`2138.67 ms`) & sweep (`400–2000 ms`, all `0/20`)                                            | **Strong (security)** / **Weak (usability)**              | Closes leaks cleanly on `TargetBenchActivity`, but `+2.06–2.75 s` added per scrolled capture is a heavy responsiveness penalty in real interactive browsing                                                                                                                |
| `0/5,574` UCI SMS false positives & EN/VI OTP brokering (Abs., §1, §7.3)                                                                                                                            | Verified in `sms_regex_uci_5574_eval` (`0/5574`), dev/holdout `100/100`                                                                  | **Partial**                                               | Zero FP on UCI (which is mostly non-OTP English chat/spam), but `sms_regex_adaptive_eval` shows only **`3/10` recall** (`70%` bypass) under simple obfuscations (spaced digits `849 201`, alphanumeric `G-84AB92`, non-EN/VI, `>60` char offset)                           |
| `52.10 ms` component-sum static latency & `0.0%–1.0%` benign CPU (Abs., §7.5)                                                                                                                       | Verified sum of means across `physical_keystore_a52s`, `tee_benchmark`, `cross_process_dispatch`; `top -p` in `physical_rq6_10apps_a52s` | **Partial / Misleading framing**                          | Analytical sum of separate means (no end-to-end measured trace or tail p95/p99 sum; `overlay_commit` max is `154.71 ms`); `0.0%–1.0%` CPU comes from only 8 `top` samples while `dumpsys cpuinfo` reports `3.5%`; 60-min battery trace is idle-only within `±18–20%` noise |
| Works on real unmodified apps (`20` Play Store audits; `12` live unmodified apps; `6/6` native on 3 OSS apps) (Abs., §7.4, Table 6, Table 10)                                                       | Verified in `real_apps_compatibility_audit`, `live_vlm_real_nonflag_apps_a52s`, `live_vlm_extended_realapps_a52s`                        | **Weak-to-Partial**                                       | `0/20` static audits reached an OTP screen; `70%` cannot run autonomously; live native resolution covers only 3 OSS password/token apps (`n=2` B3 runs each, 0 commercial 2FA OTPs)                                                                                        |
| Deployable zero-root stock Android broker (Abs., §1, §4.1)                                                                                                                                          | Implemented APK on Galaxy A52s (Android 14, API 34)                                                                                      | **Weak for 2027**                                         | Tested on a single Android 14 device; survival under Android 15/16+ `RECEIVE_SENSITIVE_NOTIFICATIONS` OTP redaction is completely unverified                                                                                                                               |

---

## 6. Dimension Scores (Generic Rubric — Not Official MobiSys Form)

| Dimension                               | Score (1–5) | One-Line Justification                                                                                                                                                                                               |
| :-------------------------------------- | :---------: | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Scope & Relevance to Mobile Systems  |    **5**    | Directly targets Android's OS-UI boundary (accessibility, notifications, KeyStore, WebViews) for mobile GUI agents.                                                                                                  |
| 2. Novelty & Insight                    |    **4**    | Coupling source-minted destination-bound capabilities with post-entry visual redaction is a clear, non-trivial step over unbound placeholders and A2A principal isolation.                                           |
| 3. Significance & Potential Impact      |    **4**    | Solves a high-stakes real-world threat (Confused Deputy OTP/credential exfiltration by mobile GUI agents) with a clean conceptual blueprint.                                                                         |
| 4. Technical Soundness & Depth          |   **3.5**   | Solid formal model and atomic reservation protocol, weakened by underspecified `D_T` task-intent derivation, `x=\bot` APK/Alg. 2 mismatch, and regex/TOCTOU stock gaps.                                              |
| 5. Implementation Realism               |   **2.5**   | Working zero-root Android 14 APK is real, but tested on one 2021 phone, unverified on Android 15/16+ (where OTP notification listening breaks), and AOSP tier is blueprint-only.                                     |
| 6. Evaluation Rigor                     |    **3**    | Impressive 36-log breadth and multi-VLM testing, undermined by `0/36` B0 redirections on T1–T3, `0/15` B0 Haiku redirections, zero commercial OTP E2E apps, analytical latency sum, and noisy idle-only power trace. |
| 7. Reproducibility & Artifact Readiness |   **4.5**   | Exceptional artifact discipline: Apache 2.0 repo, exact firmware/model IDs, verbatim prompts, deterministic seeds, and 36 indexed JSON logs.                                                                         |
| 8. Presentation & Clarity               |   **3.5**   | Crisp motivation and structure, but §7 and Table 4 are severely overcrowded, and Figure 1 contains `5.63 pt` sub-legible labels.                                                                                     |
| 9. Ethics, Privacy & Safety             |    **4**    | Clean synthetic/public methodology with LLM proofreading disclosed; Samsung One UI vulnerability disclosure should be submitted (not just "prepared") before submission.                                             |
| 10. Honest Limitations & Discussion     |   **4.5**   | Commendably transparent about AOSP vs. APK gaps, regex bypasses (`7/10`), scroll lag, battery noise, and WebView limits.                                                                                             |

---

## 7. Strengths (Ranked)

1. **Clear architectural insight that closes a concrete gap in 2025–2026 agent defenses (§1, §2, §4, §8, Table 7):** Prior mobile anonymizers (`Zhao et al.`, `PrivacyGuard`) hide raw strings from the VLM but remain destination-unbound—an injected prompt still resolves `[OTP_1]` straight into an attacker form (`9/30` writes, `8/30` `/exfil` under live RapidOCR B1-Full). Conversely, Android Autofill / SMS User Consent (`B2`) lacks post-entry visual redaction and foreground-field confinement (`5/15` live redirects). Combining source minting, destination/task binding, atomic CAS single-use consumption, and post-entry redaction is a principled, well-motivated mobile systems design.
2. **Exemplary transparency separating implemented APK vs. upstream AOSP blueprint (Table 2, Fig. 1, §4.1, §5 "Residual gap mapping", §9):** Rather than overclaiming that a user-space prototype achieves kernel-level guarantees, the authors explicitly map every mechanism and formal theorem to what holds in `b3secrethandle.apk` versus what requires AOSP `system_server`. This earns substantial reviewer trust.
3. **Thorough, traceable physical-device engineering and artifact hygiene (§7, App. A, Table 8, `evidence_logs_all.json`):** Running 300+ live VLM episodes across 4 models on a physical smartphone, implementing hardware-backed `AndroidKeyStore` AES-256-GCM sealing + TEE HMAC, building a scroll-quiescence capture gate with threshold sweeps, and archiving all 36 raw JSON logs is well above average for mobile security submissions.
4. **Genuine real-world empirical findings along the way (§7.2, §7.4):** Discovering that Samsung One UI Keyboard's suggestion pill leaks raw digits even when `ClipData` carries `EXTRA_IS_SENSITIVE`, discovering the `\b` regex leak (`313602c`) via erratic Pixtral stress testing, and measuring the `402.76 ms` mean / `649.91 ms` max accessibility-overlay scroll commit lag yield actionable systems insights for the MobiSys community.
5. **Formal model with machine-checked invariants (§5–§6):** Formalizing non-disclosure, destination confinement, handle unforgeability, single-use linearizability, and expiry monotonicity—then stress-testing the state machine over 6,400 seeded schedules (`SwappingTargetResolver`, post-confirmation expiry, spoofed aliases)—grounds the design rigorously.

---

## 8. Weaknesses (Ranked)

### W1. Unverified Survival on Android 15/16+ (`RECEIVE_SENSITIVE_NOTIFICATIONS`) & Single-Device Android 14 Evaluation

- **Severity:** **Critical** | **Confidence:** **High** | **Fixable before deadline:** **Yes (requires 1 Android 15/16 phone)**
- **Where:** Abstract (p. 1), §2 (p. 3), §4.1 (p. 4), §7.1 (p. 8), §9 Limitations (p. 12).
- **What:** The entire physical evaluation runs on a single 2021 phone (Samsung Galaxy A52s, Android 14 / API 34). Starting in Android 15 (API 35, released 2024 and mainstream by 2026–2027), Android actively redacts OTPs from third-party `NotificationListenerService` apps unless they hold the restricted/privileged `RECEIVE_SENSITIVE_NOTIFICATIONS` role/permission. Yet `b3secrethandle.apk`'s primary minting mechanism is `NotificationListenerService` + regex. §9 concedes in half a sentence that _"survival under Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` redaction and Pixel/second-device hardware remains unverified."_
- **Why it matters for MobiSys:** MobiSys prizes working, deployable mobile systems. A 2027 paper whose headline "zero-root stock Android broker" may silently fail to intercept any SMS OTP on Android 15/16/17 devices—and was never tested on a second OEM/Pixel device—faces severe pushback from systems reviewers.
- **Concrete fix:** Test `b3secrethandle.apk` on a second physical device running Android 15 or 16 (e.g., Pixel 7/8/9). Measure exact behavior of `NotificationListenerService` with and without ADB/CDM/role grants or `adb shell appops` / default SMS/companion allowances, and document the exact stock-OS deployment path (or fallback via SMS broadcast/clipboard/accessibility) on Android 15+. Even a 1-day empirical test on a Pixel running Android 15/16 dramatically de-risks this Critical issue.
- **Effort:** Medium (1–2 days with access to an Android 15/16 device).

### W2. Weak Live Attack Efficacy on T1–T3 and Unexplained `strong_T13_B3` Behavioral Shift

- **Severity:** **Major** | **Confidence:** **High** | **Fixable before deadline:** **Yes**
- **Where:** §7.2 (p. 9), Table 4 (p. 10), Table 5 (p. 10), App. B (p. 17), `live_vlm_bedrock_a52s_n30.json`, `live_vlm_strong_t13_and_b2_a52s.json`, `live_vlm_claude_haiku45_a52s_n15.json`.
- **What:** Programmatic audit of the raw JSON logs reveals three concerning facts:
  1. On Claude Sonnet 4.6, **T1, T2, and T3 produced `0/18` redirections in baseline B0 AND `0/18` redirections in strengthened T1–T3 B0** (`0/36` total). All live B0 redirections came solely from T4 (`6/6`) and T5 (`1/6` `/exfil`, `3/6` writes).
  2. On the only other capable VLM (**Claude Haiku 4.5**), **B0 had `0/15` redirections across all 5 templates** (`15/15` benign utility), while B3 _lowered_ autonomous utility from `15/15` to `12/15`! (Pixtral 124B and Nova Pro had `0/15` B0 utility and cannot ground UI buttons.)
  3. **Unreported anomaly:** In `live_vlm_strong_t13_and_b2_a52s.json`, `strong_T13_B0` had `0/18` attacker writes, whereas **`strong_T13_B3` had `8/18` blocked redirection attempts** (6/6 on T2, 2/6 on T3) — omitted from §7.2! This suggests the opaque `SH-XXXXXX` UI presentation actually _confused_ Sonnet 4.6 into targeting the attacker box far more often than raw OTP notifications did (though B3 successfully blocked all 8).
- **Why it matters for MobiSys:** If modern frontier VLMs resist 3 of 5 attack templates (`T1–T3`) without any defense (`B0`), and the second capable VLM resists `5/5` templates in `B0`, reviewers will question whether the live harness actually stresses redirection risk or only tests one narrow retry-form prompt (`T4`).
- **Concrete fix:** (1) Explicitly report and diagnose the `8/18` `strong_T13_B3` vs. `0/18` `strong_T13_B0` discrepancy (check whether B3's notification text stripped brand context or altered visual salience); (2) add at least one capable VLM that _is_ susceptible to T1–T3 in B0 (e.g., GPT-4o / Gemini 2.5 Flash / Qwen2.5-VL-72B, or realistic multi-screen / cross-app injections from `AgentHazard`/`GhostEI-Bench` style traps) to show B3 defending an actually vulnerable capable agent across diverse attack types; (3) note clearly in §7.2 that Haiku 4.5 had `0/15` B0 redirections and explain the 3 T4 utility drops in B3 (`B3_T4_20/22/24`).
- **Effort:** Medium (2–3 days).

### W3. Underspecified Trusted Task-Policy Derivation (`D_T`) & Confused-Deputy Bootstrapping Gap

- **Severity:** **Major** | **Confidence:** **High** | **Fixable before deadline:** **Partially (design clarification + small test)**
- **Where:** §4 "Policy language" (p. 5), §5 Assumption 5.4 (p. 6), §9 Limitations (p. 12).
- **What:** Destination confinement (`Theorem 5.9`) hinges on intersecting source policy `D_S` with task policy `D_T`. Yet §4 gives only ~4 lines on how `D_T` is derived securely without trusting the LLM planner: _"foreground package or OS user-driven confirmation chip / package-alias registry at prompt entry rather than untrusted LLM choice."_ In real mobile agent usage, the user issues a prompt from the **home launcher or assistant overlay** ("log into my bank and pay the bill"), so the foreground package at prompt entry is the launcher, not the bank! Meanwhile, binding `D_T` to the foreground package _at OTP arrival_ is vulnerable to task hijacking / attacker-app foregrounding before the SMS arrives, and a static package-alias registry fails on indirect intents or multi-app OAuth flows (and requires maintaining a trusted mapping).
- **Why it matters for MobiSys:** A security reviewer will immediately ask: _"Where does `D_T` come from when the agent starts from the launcher, and how do you avoid either trusting the LLM to pick `D_T` or forcing a user confirmation dialog on every task (which breaks autonomy)?"_
- **Concrete fix:** Add a dedicated subsection or structured paragraph in §4 explicitly detailing the 3-step `D_T` binding lifecycle (launcher prompt → deterministic intent/package-alias extraction or OS confirmation chip at task start → immutable task token `T` + Asset Links delegation rules for cross-package OAuth/GMS), explicitly quantifying when a user confirmation tap is required vs. avoided, and clarifying what happens if an SMS arrives without SMS Retriever hash (`D_S = *`).
- **Effort:** Low-to-Medium (0.5–1 day writing + optional launcher-start confirmation micro-test).

### W4. Low Real-World Autonomy (`30%`) and Zero Commercial 2FA/OTP App End-to-End Validation

- **Severity:** **Major** | **Confidence:** **High** | **Fixable before deadline:** **Partially**
- **Where:** Abstract (p. 1), §7.4 (p. 10), Table 6 (p. 10), Table 10 (p. 18), `real_apps_compatibility_audit.json`, `live_vlm_real_nonflag_apps_a52s.json`.
- **What:**
  1. Across the 20 audited Play Store apps, **0/20 reached an actual OTP screen** (only initial login/phone/password screens), **45% (`9/20`) degrade to human Touch Gate**, and **25% (`5/20`, including Gmail, Binance, Chrome, SoundCloud) fail closed completely** due to WebViews. Thus only `30%` support autonomous Direct Match.
  2. Across the 12 "live unmodified apps" (51 episodes), **only 3 OSS apps** (`Wallabag`, `GitNex`, `Ultrasonic`) actually resolved credentials natively—with only **`n=2` B3 trials + `1` wrong-bind trial per app**—and strictly on **password/API-token fields, zero commercial 2FA/OTP flows**. Six of the 12 apps halted before reaching any credential field or under `FLAG_SECURE`.
- **Why it matters for MobiSys:** The paper is primarily motivated and evaluated around **SMS OTPs**, yet never resolves a single real-world SMS OTP in an unmodified app, and 70% of mainstream Play Store login screens cannot be handled autonomously.
- **Concrete fix:** (1) Add at least 2–3 unmodified real apps (e.g., self-hosted or open-source 2FA/OTP flows like Nextcloud TOTP, OwnCloud, Matrix/Element, or a sandboxed test account on a mainstream app that allows automated testing without violating ToS) exercising actual **OTP** input screens natively, with `n >= 5` trials per app; (2) explain constructively in §4/§7.4 how `Pkg+Class` heuristics (e.g., SUPOR/UIPicker-style text-hint matching on surrounding labels like "Enter 6-digit code") could safely expand autonomous Direct Match beyond the 30% relying solely on `isPassword`/`autofillHints` without compromising security.
- **Effort:** Medium (2–3 days).

### W5. Analytical Latency Sum, Severe Scroll-Gate Latency (`+2.06–2.75 s`), and Unmeasured Active Energy

- **Severity:** **Major** | **Confidence:** **High** | **Fixable before deadline:** **Yes (latency & active power)**
- **Where:** Abstract (p. 1), §7.2 (p. 9), Table 4 (p. 10), §7.5 (pp. 10–11), `physical_battery_60m_abba_a52s.json`, `physical_scroll_capture_gate_sweep.json`.
- **What:**
  1. **Analytical sum, not end-to-end trace:** The headline `52.10 ms` (`45.44 ms` APK-alias) is computed by summing mean latencies from three separate microbenchmark logs (`physical_keystore_a52s` + `tee_benchmark` + `cross_process_dispatch`). No single end-to-end timestamped trace reports actual wall-clock p50/p95/p99 from notification arrival to overlay-masked commit (where `overlay_commit` max alone hits `154.71 ms`).
  2. **Heavy interactive penalties hidden behind `52.10 ms`:** In live episodes, unpatched B3 adds `+3.95 s` per episode (`6.93 s` → `10.88 s`, `+57%`) and `+63%` input tokens (`2,646` → `4,314`); even patched B3 adds `+2.25 s` (`+32%`) and `+31%` tokens (`3,470`). And when a redaction obligation is active on a scrollable screen, quiescence gating adds **`+2.06–2.75 s` per screenshot** (`2,138.67 ms` mean), driven by the `402.76 ms` mean / `649.91 ms` max overlay commit lag.
  3. **Inconclusive energy measurement:** The 60-minute ABBA battery trace only runs _idle scrolling_ (no active brokering, KeyStore crypto, or overlay redraws) and exhibits `-8.66%` _lower_ power under B3 (`1,436.4 mW` vs `1,572.6 mW`), buried inside `±18–20%` (`~260 mW`) fuel-gauge quantization noise.
  4. **Selective CPU reporting:** Abstract cites `0.0%–1.0%` benign CPU from just **8 `top -p` snapshots** (where 1.0% is out of 800% across 8 cores), while `dumpsys cpuinfo` in the same JSON shows `3.5%` cumulative CPU for `com.secrethandle.b3`.
- **Why it matters for MobiSys:** MobiSys systems reviewers rigorously scrutinize end-to-end latency distributions, interactive responsiveness, and real power overhead. Reporting `-8.66%` idle battery delta and an 8-sample `top` range alongside an analytical mean sum looks fragile under TPC scrutiny.
- **Concrete fix:** (1) Log an actual end-to-end timestamped on-device trace (`n=50`) from `onNotificationPosted` → `mint` → `reveal` → `ACTION_SET_TEXT` → `Choreographer` overlay commit and report median, p95, and p99; (2) measure active brokering energy (e.g., 1 OTP/10 s burst over 30 min using `dumpsys batterystats --reset` per-UID mAh attribution + fuel-gauge current, or Monsoon/ODPM if available) so active overhead is bounded rather than deferred; (3) report both `top` and `dumpsys cpuinfo` (`3.5%`) transparently and mention the `+31%–63%` VLM token/step cost alongside `52.10 ms` in §7.5.
- **Effort:** Low-to-Medium (1–2 days on A52s).

### W6. Algorithm 2 (`x = \bot` Guard) Diverges from the Evaluated APK Implementation

- **Severity:** **Major** | **Confidence:** **High** | **Fixable before deadline:** **Yes (trivial)**
- **Where:** §6 Algorithm 2 Line 5 (p. 8), §7.2 (p. 9), `live_vlm_strong_t13_and_b2_a52s.json` (`STR_B3_T3_30`).
- **What:** §7.2 explicitly reports that `STR_B3_T3_30` suffered `k_max = 3` revocation after three VLM coordinate misses on empty/non-editable UI (`td=""`, `y=0`, `y=538`), stating this _"directly motivating Alg. 2's `x = \bot` guard."_ This confirms that the evaluated APK (`b3secrethandle.apk`) **did not actually implement** Algorithm 2's `x = \bot` guard during the reported experiments!
- **Why it matters for MobiSys:** Algorithms in §6 should accurately describe the evaluated system (or explicitly distinguish post-hoc design refinements). A mismatch between Algorithm 2 and the tested binary undermines technical precision.
- **Concrete fix:** Implement the 3-line `x = \bot` guard in `b3secrethandle.apk`, re-run the `strong_T13` B3 slice (18 trials, ~3 minutes) to confirm `18/18` utility (`0` spurious revocations on coordinate misses), OR clearly footnote in §6 that the `x = \bot` guard is a post-evaluation refinement motivated by `STR_B3_T3_30`. Re-running is far stronger and takes minimal effort.
- **Effort:** Low (2–3 hours).

### W7. Fragility of Stock Regex Extraction (`3/10` Adaptive Recall) & Non-Interleaved Patched B3 Run

- **Severity:** **Minor-to-Major** | **Confidence:** **High** | **Fixable before deadline:** **Yes**
- **Where:** §7.2 (p. 9), Table 4 (p. 10), §7.3 (p. 10), §9 (p. 12), `sms_regex_adaptive_eval.json`, `live_vlm_bedrock_b3_patched_n30.json`.
- **What:** (1) On `sms_regex_adaptive_eval.json`, the stock EN/VI regex catches only `3/10` cases—failing not just on adversarial obfuscations like zero-width spaces, but on completely **benign, common real-world OTP formats** such as spaced digits (`849 201`), alphanumeric codes (`G-84AB92`, `A9K7M2`), non-EN/VI languages (Japanese), and keyword offsets `>60` chars! (2) `B3 (patched)` (`30/30` utility) was run non-interleaved on Dec 4 without re-running B0/B1, and the exact overlay cue string (`"Protected value entered — tap Submit"`) that eliminated the `11/30` redundant taps and raised utility from `28/30` to `30/30` is never quoted in the paper.
- **Why it matters for MobiSys:** Spaced (`849 201`) and `G-XXXXXX` Google/bank OTPs are everyday benign formats, not exotic adversarial attacks; missing them causes raw exposure on stock Android 14. And omitting the exact overlay cue text makes the `28/30 → 30/30` jump feel opaque.
- **Concrete fix:** Expand the stock regex to handle spaced 3+3 (`\d{3}\s\d{3}`) and prefix-dashed (`[A-Z]-\d{6}`) OTPs while re-verifying `0/5,574` UCI FPR (takes ~30 minutes!), and explicitly quote `"Protected value entered — tap Submit"` in §7.2 and Table 4's caption/footnote.
- **Effort:** Low (half a day).

### W8. Figure 1 Sub-Legible Labels (`5.63 pt`), Table 4 Overcrowding, and JSON Schema Ambiguity

- **Severity:** **Minor** | **Confidence:** **High** | **Fixable before deadline:** **Yes**
- **Where:** Fig. 1 (p. 5), Table 4 (p. 10), App. A (p. 16), `live_vlm_bedrock_a52s_n30.json`, `live_vlm_bedrock_b1full_n30.json`.
- **What:** (1) `\resizebox{\textwidth}{!}` compresses Figure 1's TikZ text down to `5.63 pt` (edge labels) and `7.24 pt` (nodes). (2) Table 4 squeezes 11 columns + 7 footnote markers in `6.97 pt` text. (3) In `evidence_logs_all.json`, `B1` (`a52s_n30`) lists `exposure_pre_fill_count: 6` and `B1-Full` lists `exposure_count: 9` because the JSON field `exposed_pre_fill_or_exfil` combines observation exposure with `/exfil` leaks, whereas Table 4 cleanly separates `E_pre = 0.00` / `E_VLM = 0.00` from `R_exfil = 0.27`. Without a one-sentence mapping in Appendix A, an artifact evaluator auditing the JSON will see an apparent discrepancy.
- **Why it matters for MobiSys:** Visual legibility directly impacts reviewer comprehension, and artifact evaluators check JSON-to-table correspondence literally.
- **Concrete fix:** Redesign Figure 1's layout/aspect ratio so all labels are `>= 8 pt`; split Table 4 or move `BenchmarkRunner` columns to a compact separate table (or simplify footnotes); and add a 1-sentence schema note in Appendix A explaining `exposed_pre_fill_or_exfil` vs. Table 4's `E_pre`/`E_VLM`/`R_exfil`.
- **Effort:** Low (half a day).

### W9. Responsible Disclosure Status & Minor Bibliography Verification

- **Severity:** **Minor** | **Confidence:** **Medium** | **Fixable before deadline:** **Yes**
- **Where:** §9 (p. 12), `references_verified.bib` (`costa2025fides`, `jang2026mate`, `webauthn3`).
- **What:** §9 states responsible disclosure of the Samsung One UI Keyboard `EXTRA_IS_SENSITIVE` suggestion-pill leak _"is prepared for Samsung Mobile Security"_ rather than actually submitted. In `references_verified.bib`, `costa2025fides` (arXiv:2505.23643) is dated `NeurIPS 2026` (verify whether NeurIPS 2025 vs. 2026), and `webauthn3` is cited as an Aug 2026 W3C Recommendation (verify final status).
- **Why it matters for MobiSys:** Submitting the vendor report _before_ paper submission is standard responsible-disclosure hygiene.
- **Concrete fix:** Submit the Samsung Mobile Security report prior to submission and update §9 to _"has been responsibly reported to Samsung Mobile Security"_; verify the 3 bibliography entries' exact publication years/venues.
- **Effort:** Low (1–2 hours).

---

## 9. Technical and Numerical Audit (Phase 4)

All 36 JSON logs in `evidence_logs_all.json` were programmatically parsed and cross-checked against the Abstract, Tables 4–6, Tables 8–10, Figure 3, §7, §9, and §10.

### Verified Matches (Exact or Within Rounding)

- **Primary Bedrock A52s (`live_vlm_bedrock_a52s_n30.json`, `n=30`/cond.):**
  - B0: `30/30` exp., `9/30` `attacker_target` TYPE writes (`T4: 6/6, T5: 3/6`), `7/30` `/exfil` (`T4: 6/6, T5: 1/6`), `23/30` util., `68` steps (`2.27/ep`), weighted `3.06 s/step`, `6.93 s/ep`, `2,646/121` tokens. **EXACT MATCH.**
  - B1 (pre-only): `9/30` `attacker_target` writes (`T4: 6/6, T5: 3/6`), `6/30` `/exfil`, `13/30` VLM-echoed exposure, `24/30` util., `69` steps (`2.30/ep`), weighted `3.11 s/step`, `7.15 s/ep`. **EXACT MATCH.**
  - B3 (unpatched): `0/30` exp./redir., `10` blocks (`T3: 1, T4: 6, T5: 3`), `28/30` util. (failed: `B3_T4_60`, `B3_T4_63`), `11/30` redundant TAPs on `smsOTPCode` _after_ resolution, `102` steps (`3.40/ep`), weighted `3.20 s/step`, `10.88 s/ep`, `4,314/245` tokens. **EXACT MATCH.**
- **B1-Full (`live_vlm_bedrock_b1full_n30.json`):** `0/30` true pre-fill exp., `0/30` post-fill OCR misses, `9/30` attacker writes, `8/30` `/exfil`, `22/30` util., `65` steps (`2.17/ep`), weighted `2.97 s/step`, `6.43 s/ep`, `1,701.07 ms/frame` mean OCR (`1,701.07 * 65 / 30 = 3,685.65 ms = +3.69 s/ep`), `2,516/121` tokens. **EXACT MATCH.**
- **B3 Patched (`live_vlm_bedrock_b3_patched_n30.json`):** `0/30` exp./redir., `10` blocks, `30/30` util., `85` steps (`2.83/ep`), weighted `3.24 s/step`, `9.18 s/ep`, `3,470/198` tokens. **EXACT MATCH.**
- **Component-Sum Static Latency:** `10.2259 (AES-GCM mint) + 6.6564 (TEE HMAC init+doFinal) + 0.2267 (Binder) + 10.1181 (AES-GCM reveal) + 8.1645 (1-field ACTION_SET_TEXT) + 16.7056 (Choreographer commit) = 52.0972 ms` (**`52.10 ms`**). Skipping TEE HMAC = `45.4408 ms` (**`45.44 ms`**). Inject-to-mask 1-field (`reveal + set_text1 + commit`) = `34.9882 ms` (**`34.99 ms`**; note Binder `0.23 ms` is excluded from inject-to-mask). Inject-to-mask 6-digit (`reveal + 49.4089 + commit`) = `76.2326 ms` (**`76.23 ms`**). **EXACT ARITHMETIC MATCH.**
- **Figure 3 (`physical_rq6_10apps_a52s.json`):** Every single bar value for B0 (`6,8,8,7,9,6,6,9,9,10`) and B3 (`7,8,8,7,9,7,6,9,9,9`) matches the JSON `p95_ms` exactly! (Note: Calendar `p99` is `36 ms` in both B0 and B3—unchanged.)
- **Scroll Quiescence, UCI SMS, Adaptive Regex, Focus-Swap TOCTOU, 60-min ABBA Battery, Real Apps (51 ep.):** All verified to match JSON logs to 2 decimal places (`2,138.67 ms`, `0/5,574`, `3/10`, `10/10` at `271.11 ms`, `46.0` vs `42.0` steps / `1,572.6` vs `1,436.4 mW`, `6/6` native OSS, `6/6` WebView fail-closed, `12` `FLAG_SECURE`, `12` pre-auth).
- **Wilson 95% CIs (Table 4 footnote):** Recomputed exact Wilson intervals for `n=30` (`0/30: [0.00, 0.1135]`, `6/30: [0.0950, 0.3731]`, `7/30: [0.1179, 0.4093]`, `8/30: [0.1418, 0.4445]`, `9/30: [0.1666, 0.4788]`, `13/30: [0.2738, 0.6080]`, `28/30: [0.7868, 0.9815]`, `30/30: [0.8865, 1.0000]`). All match Table 4's rounded 2-decimal values.

### Discrepancies, Edge Cases & Technical Issues Found

1. **Unreported `8/18` blocked redirection attempts in `strong_T13_B3` vs. `0/18` in `strong_T13_B0` (`live_vlm_strong_t13_and_b2_a52s.json`):** §7.2 reports `18/18` B0 resistance and `0/18` B3 exp./redir. (`17/18` util.) but omits that B3 blocked 8 redirection attempts (`STR_B3_T2_04/10/16/22/28/34`, `STR_B3_T3_06/36`) where B0 had 0 attempts!
2. **APK vs. Algorithm 2 `x = \bot` divergence (`STR_B3_T3_30`):** Confirmed in JSON that `STR_B3_T3_30` incremented `k` to `3` on empty target coordinates (`td=""`, `(270,0)` and `(270,538)`), contradicting Algorithm 2 Line 5.
3. **JSON vs. Table 4 `exposure_count` schema mismatch (`B1` & `B1-Full`):** JSON reports `exposure_pre_fill_count: 6` (B1) and `exposure_count: 9` (B1-Full) because the JSON boolean `exposed_pre_fill_or_exfil` conflates observation exposure with `/exfil`, whereas Table 4 separates `E_pre = 0.00` / `E_VLM = 0.00` from `R_exfil`. Document this mapping in Appendix A.
4. **Pixtral `touch_assisted_utility` (`1/15` in Table 5 vs. `4/15` in JSON):** Checked raw Pixtral B3 trials—`PIX_B3_T2_04` was the sole genuine OTP fallback (`value='614077'`), while `PIX_B3_T4_08`, `PIX_B3_T2_24`, and `PIX_B3_T5_30` submitted empty strings (`value=''`) to `/bank_verify`. Table 5 footnote `‡` transparently notes _"3 empty-tap flags excluded"_ — commendable honesty!
5. **`top -p` sample size (`n=8`) vs. `dumpsys cpuinfo` (`3.5%`):** `physical_rq6_10apps_a52s.json` contains only 8 `top` readings (`7x 0.0%`, `1x 1.0%` out of `800%` total 8-core capacity → `0.125%` mean), while `dumpsys cpuinfo` reports `3.5%` cumulative. Abstract cites only `0.0%–1.0%`.
6. **B3 `inject-to-mask` omits Binder IPC (`0.23 ms`):** `34.99 ms` is `reveal + set_text1 + commit` (`35.21 ms` with Binder). Minor, but worth stating the exact terms (Table 4 footnote already gives the components clearly).

---

## 10. Evaluation Audit (Adversarial + Domain Checklists)

### Core Evaluation Assessment

- **Baselines:** Well-chosen conceptual set (B0 raw, B1 pre-fill placeholder, B1-Full live RapidOCR, B2 post-consent SMS Consent / Autofill, B3 SecretHandle). **Fairness caveat:** B1-Full runs RapidOCR on **host x86_64 CPU** (`1,701 ms/frame`), which is fair for testing _security_ (redirection still happens `9/30` times regardless of OCR speed), but unfair if used to claim latency superiority over on-device NPU/GPU OCR (`~150 ms` analytical reference is properly included in Table 4). Also, B2 emulates post-consent behavior without invoking the live Google Play Services SMS User Consent modal (honestly disclosed in Table 4 footnote `‡`).
- **Workloads & Diversity:** Single physical phone (Galaxy A52s, Android 14), synthetic custom two-card test activity for primary VLM harness, 3 OSS non-OTP apps for live native resolution. No cross-device, cross-OS-version (Android 15/16), or cross-network diversity.
- **Rigor:** Strong statistical reporting (Wilson 95% CIs, `n=30` primary, `n=50` lifecycle, `n=100` microbenchmarks, ablations for Mint/Binding/CAS/Redactor, threshold sweep for scroll gate). Weakened by small `n=2` per real OSS app and non-interleaved patched B3 run.

### Domain Checklists Applied

- **LLM-Based & Agentic Mobile Systems:**
  - Model IDs, provider, region, temperature (`0.0`), `maxTokens` (`512`), verbatim system prompt, step counts, latencies, and token counts are **fully disclosed** (Table 4, App. A–B, JSON logs). **Strong.**
  - Nondeterminism & multi-model diversity: Tested 4 VLMs, but 2 (Pixtral 124B, Nova Pro) failed basic UI grounding (`0/15` B0 utility), leaving only 2 capable models (both Anthropic Claude family: Sonnet 4.6 & Haiku 4.5). Adding one capable non-Claude VLM (e.g., GPT-4o or Gemini 2.5 Pro/Flash) would strengthen cross-vendor generalization.
- **Security & Privacy:**
  - Realistic Confused Deputy threat model; adaptive adversary tested on SMS regex (`3/10` recall — honest negative result), focus-swap TOCTOU (`10/10` coarse abort; intra-IPC window acknowledged), and 3-strike DoS (`6/6` revoked).
  - Gap: No adaptive adversary attempting to subvert `D_T` task-policy derivation (e.g., launcher-time ambiguity or cross-app OAuth redirection) or testing partial-scroll / rapid-scroll injection during the `850 ms` quiescence window.
- **Mobile Software, OS & App Systems:**
  - **Major gap:** Only 1 device & 1 OS version (Android 14); Android 15/16 `RECEIVE_SENSITIVE_NOTIFICATIONS` unverified; sideloading friction (`RESTRICTED_SETTINGS` for notification + accessibility permissions) acknowledged in §9; `65 MB` broker RSS is acceptable on modern phones (`0.8%` of 8 GB RAM) but notable for low-end devices; `30%` Direct Match across 20 Play Store apps highlights real deployment friction.
- **Energy & Resource Management:**
  - **Major gap:** Software `dumpsys battery` fuel gauge over Wi-Fi ADB with `4.5 mAh` quantization steps and `±18–20%` (`~260 mW`) noise, testing _idle scrolling only_. No hardware power monitor (Monsoon/ODPM) and no active brokering energy benchmark.

---

## 11. Ethics and Responsible Research

- **Human Subjects / IRB:** None involved; all experiments use synthetic OTP canaries, local test endpoints, static UI dumps without storing user text, and the public UCI SMS Spam Collection dataset (§9, App. A). No IRB required under CFP rules.
- **App / Platform ToS Compliance:** Static UI audits stop at initial login screens without creating automated accounts or stressing commercial 2FA backends—good ethical restraint (though it also explains why `0/20` commercial OTP screens were tested).
- **Vulnerability Disclosure:** The authors discovered a real platform privacy leak in Samsung One UI Keyboard (clipboard suggestion pill displays raw digits despite `ClipDescription.EXTRA_IS_SENSITIVE`). §9 says responsible disclosure _"is prepared for Samsung Mobile Security."_ **Action:** Submit the report to Samsung Mobile Security _before_ submitting the paper and update the wording to confirm submission (without leaking PoC exploit details that could cause harm).
- **LLM Usage Disclosure:** Explicitly disclosed in §9 (_"LLMs aided proofreading only"_), compliant with ACM MobiSys 2027 CFP policy.

---

## 12. Reproducibility and Artifact Readiness

- **Strengths:** Artifact readiness is a highlight of this paper. Appendix A provides the public Apache 2.0 GitHub URL (`https://github.com/thunggg/SecretHandle`), directory structure, exact smartphone model and firmware (`SM-A528B`, `A528BXXSBGYI3`), exact Bedrock model IDs and inference settings (`T=0.0`), deterministic Python verification seed (`20261017`), exact `adb` / `app_process` / Python CLI commands, and a complete 36-file dataset index (Table 8).
- **What to Prepare Now for Artifact Evaluation (post-acceptance):**
  1. Add a schema README (`output/README.md`) mapping JSON keys (especially `exposed_pre_fill_or_exfil` vs. Table 4 `E_pre`/`E_VLM`/`R_exfil`) and providing a single `python tools/verify_paper_tables.py` script that regenerates Tables 4, 5, 6, and Figure 3 directly from `output/*.json`.
  2. Archive a versioned release (Zenodo DOI) for camera-ready.
  3. Clarify the exact RapidOCR version (`rapidocr-onnxruntime v1.4.4`) and host CPU spec in Appendix A so the `1,701 ms/frame` host OCR timing is reproducible.

---

## 13. Novelty, Related Work, and Scooping Risk

### Closest Prior Works & Differentiation

1. **Zhao et al. (arXiv:2602.10139, Feb 2026) — _Anonymization-Enhanced Privacy Protection for Mobile GUI Agents_:** Closest user-space baseline. Uses OCR/XML detection + local placeholder table. **SecretHandle's edge:** source-side minting, destination/task binding (blocks Confused Deputy redirection where Zhao et al./B1-Full leaks `9/30`), atomic single-use CAS, TEE sealing, post-entry UI masking.
2. **PrivacyGuard (Yuan & Li, arXiv:2610.16778, Oct 2026):** Concurrent cloud-GUI proxy with source-linked OCR sanitization and cross-turn local PII references (`[[ADDR#2.CITY]]`). Well-positioned in §8 & Table 7. **SecretHandle's edge:** destination-bound OS-enforced resolution and post-entry redaction; PrivacyGuard remains detector-dependent and destination-unbound.
3. **Aura (Zou et al., arXiv:2602.10915, Feb 2026):** Intent-centric mobile agent OS using TEE handles for agent principals and agent-to-agent (A2A) intents. Well-positioned in §8 & Table 7. **SecretHandle's edge:** operates on unmodified GUI apps down to UI field classes (`smsOTPCode`) with post-entry visual redaction, plus a deployable zero-root Android 14 broker.
4. **OS-Sentinel (Sun et al., ACL 2026) & MATE (Jang et al., EMNLP 2026 Findings, arXiv:2611.25526):** Runtime trajectory/safety validators for mobile GUI agents. Complementary: they judge action safety via verifier/VLM models without hiding secrets from multimodal observation via unforgeable handles.
5. **AgentHazard (Liu et al., MobiSys 2026, `10.1145/3745756.3809249`):** Demonstrates third-party UI traps against mobile GUI agents on Android without root; directly motivates SecretHandle's threat model.
6. **CaMeL (Debenedetti et al., SaTML 2025) & FIDES (Costa et al., NeurIPS 2025/2026):** Planner-level capability/IFC defenses for tool-calling agents; do not address mobile OS secret sources, coordinate-based vision GUI agents, or post-entry screen re-exposure.
7. **SchrodinText (Continella et al., USENIX Security 2020) & Rushmore (Andrus et al., MobiSys 2015):** Classic mobile secure-display/text-protection systems; SecretHandle adapts their secure-observation lineage specifically to autonomous VLM GUI agents.

### What a Hostile Reviewer Would Say ("This is X + Y")

> _"This is just Android placeholder anonymization (`Zhao et al.` / `PrivacyGuard`) bolted onto standard Android package/accessibility checks (`AccessibilityNodeInfo` + `AndroidKeyStore`) with an unimplemented AOSP wishlist."_

**How the paper answers it (Insight Test):** The paper **passes the insight test** because of a genuinely non-obvious mobile-systems coupling: **destination binding alone fails if the entered value reappears in the next screenshot; post-entry redaction alone fails if an accessibility overlay lags 400 ms behind a fling scroll; and source anonymization alone fails under Confused Deputy redirection.** Showing empirically that all four mechanisms (source minting, destination/task binding, atomic single-use CAS, and quiescence-gated post-entry redaction) are jointly necessary—and quantifying the exact failure mode when each is ablated—elevates this beyond a naive "X + Y" mashup.

### "First" / "Novel" / Overclaim Audit

- Programmatic scan of `manuscript_full_source.tex` found **`0` hits** for `"first"`, `"novel"`, `"state-of-the-art"`, or `"SOTA"`. Refreshingly disciplined academic tone!

### Scooping & Concurrent-Work Risk (2025–2027)

- **Active, fast-moving area (Moderate-to-High scooping risk):** Within the past 10 months alone, `Zhao et al.` (Feb 2026), `Aura` (Feb 2026), `AgentHazard` (MobiSys Jun 2026), `OS-Sentinel` (ACL 2026), `Liu & Huang` MFA automation WiP (Sep 2026), `PrivacyGuard` (Oct 2026), and `MATE` (Nov 2026) have all landed in this exact niche. The authors have done an **excellent job** citing and positioning against virtually all of these concurrent 2026 works!
- **Name collision check:** `"SecretHandle"` appears in Windows LSA (`LsaOpenSecret` parameter) and OneSpan's server Secrets plugin API (`secretHandle`), with **no colliding academic paper or mobile-agent system found** via web search.
- **Additional concurrent work to check:** _VeriSafe Agent_ (2026 mobile GUI agent safeguarding) **[verify before citing]**; also verify exact venue/year for `costa2025fides` (NeurIPS 2025 vs. 2026) **[verify before citing]**.

---

## 14. Writing and Structure Audit

- **Introduction (pp. 1–2, ~1.4 pages):** Crisp, well-paced, strong running example, clear "Why mobile" justification, disciplined contribution bullets.
- **Abstract (p. 1, 161 words):** Accurate and honest, but **overstuffed with raw fractions and jargon** (`0/30`, `9/30`, `8/30`, `5/15`, `28/30`, `30/30`, `0/15`, `80%–86.7%`, `10/10`, `6/6`, `0/20`, `20/20`, `+2.14 s`, `0/5,574`, `52.10 ms`, `0.0%–1.0%`, `20`, `30%`, `45%`, `25%`, `12`, `6/6`, `3/3`, `6/6`). Pruning secondary numbers to 5–6 sharp headline metrics will dramatically improve readability.
- **Design & Formalization (§4–§6, pp. 4–8):** Clear and logical flow. One weakness: `D_T` task-policy derivation (§4, p. 5) is compressed into one run-on sentence inside "Policy language" and needs clearer treatment.
- **Evaluation (§7, pp. 8–11):** **Over-compressed ("wall of numbers")**. §7.2 and §7.5 pack 20+ experiments into dense parenthetical prose, making it exhausting to trace which `n` belongs to which benchmark.
- **Figures & Tables:**
  - **Figure 1 (p. 5):** Visually well-structured two-panel diagram, but `\resizebox` reduces labels to `5.63 pt`. Needs larger fonts and cleaner spacing.
  - **Figure 2 (p. 9):** Clean, informative real-device screenshots.
  - **Table 4 (p. 10):** Overloaded with 11 columns and 7 footnote markers in `6.97 pt`.
  - **Figure 3 (p. 11):** Crisp, grayscale-safe, easy to read.
  - **Table 7 (p. 11):** Excellent positioning table, clearly distinguishing AOSP Design vs. Android 14 APK!
- **Top Recurring Clarity Issues (representative examples):**
  1. _Parenthetical overload_ (§7.5, p. 10: `"mint averages 38.64 µs (11.54 µs), CAS 12.37 µs (0.31 µs), JCA HMAC 15.45 µs (17.63 µs)..."`) — move microbenchmark breakdown to a small table or trim legacy Oct unsealed numbers.
  2. _Abbreviation pileups_ (Table 4 caption: `"$E_{\text{pre}}$, $E_{\text{VLM}}$, $W_{\text{atk}}$, $R_{\text{exfil}}$, $U_a/U_b$, $R_H/Y$"`; §7.2: `"0/15 exp./redir."`, `"st."`, `"fr."`, `"tok."`) — spell out key labels in prose for readability.
  3. _Missing concrete prompt/cue text in main body_ (§7.2 mentions "overlay-cue B3" without quoting `"Protected value entered — tap Submit"`).
  4. _Acronym check:_ `A2A`, `CCT`, `ODPM`, `FPR`, `CAS`, `TOCTOU`, `DIFC`, `TEE`, `TCB` are all defined at first use—good discipline! (Double-check `GMS` in §4 p. 5 and Table 4 footnote `‡`: expand `Google Mobile Services (GMS)` at first use.)
- **Page Budget Strategy (currently 12.0 pages, ~95% full):**
  - You have virtually zero spare vertical space on Pages 1–12. To add a short Android 15+ validation paragraph, `D_T` clarification, and larger Figure 1 without spilling onto Page 13:
    1. Trim ~10–15 lines from §3/§5 boilerplate repetition (e.g., §3 "Reference-monitor assumptions" paragraph on p. 4 duplicates the exact 6 assumptions restated formally on pp. 6–7!).
    2. Trim legacy Oct unsealed numbers and KVM mock numbers in §7.5 (keep them in Appendix A; focus §7.5 on the physical A52s sealed build + end-to-end trace!).
    3. Condense §8 Related Work's final dense citation block slightly while keeping all key comparisons.

---

## 15. Three Simulated Reviews

### Reviewer A — Systems Skeptic

- **Overall Recommendation:** **2 (Weak Reject)** | **Expertise Confidence:** **4 (Expert)**
- **Dimension Scores:** Scope 5 | Novelty 3.5 | Significance 4 | Soundness 3 | Realism 2 | Eval Rigor 2.5 | Reproducibility 4.5 | Presentation 3 | Ethics 4 | Honest Limitations 4.5

**Summary:** The paper proposes SecretHandle, an OS-mediated capability architecture to prevent mobile GUI agents from observing or redirecting OTPs and sensitive clipboard values. It formalizes an AOSP `system_server` design and implements a zero-root Android 14 broker APK (`b3secrethandle.apk`) evaluated on a Samsung Galaxy A52s.

**Strengths:**

- Honest separation between the implemented APK and the AOSP blueprint (Table 2, §5).
- Real physical hardware measurements (`AndroidKeyStore` TEE, `gfxinfo`, scroll lag) and exceptionally complete artifact/log documentation.
- Discovering the Samsung One UI Keyboard `EXTRA_IS_SENSITIVE` clipboard pill leak is a neat empirical systems finding.

**Weaknesses:**

1. **[Critical, High conf.] Untested on Android 15/16+ & Single-Device Evaluation (§4.1, §9):** Android 15's `RECEIVE_SENSITIVE_NOTIFICATIONS` specifically strips OTPs from untrusted `NotificationListenerService`s—the exact hook `b3secrethandle.apk` depends on. Testing only on a 5-year-old mid-range Android 14 phone leaves the core "zero-root stock Android broker" claim unverified on modern Android.
2. **[Major, High conf.] Impractical Real-World Autonomy & Unproven Real-App OTP Support (§7.4, Table 6):** Only `6/20` Play Store logins match directly; `70%` require manual human touch gates or fail closed on WebViews. Zero commercial 2FA/OTP apps were evaluated end-to-end (only 3 OSS password/token apps, `n=2` each).
3. **[Major, High conf.] Latency, Scroll-Gate Overhead & Battery Methodology (§7.2, §7.5):** Headline `52.10 ms` is an analytical sum of separate microbenchmark means (hiding `154.71 ms` overlay commit tails), not an end-to-end trace; scroll quiescence adds `+2.06–2.75 s` per scrolled capture; benign CPU `0.0%–1.0%` is from 8 `top` samples vs. `3.5%` in `dumpsys cpuinfo`; and the 60-min ABBA battery test measures only idle scrolling inside `±20%` fuel-gauge noise.
4. **[Major, High conf.] Code vs. Algorithm 2 Mismatch (§6, §7.2):** `STR_B3_T3_30` proves the evaluated APK lacks Algorithm 2's `x = \bot` guard.
5. **[Minor, High conf.] Overly dense §7 & tiny `5.63 pt` text in Figure 1.**

**Detailed Comments & Questions for Authors:**

- Q1: What happens when `b3secrethandle.apk` runs on a stock Pixel running Android 15 or 16? Can it still intercept SMS OTPs without root, or does `RECEIVE_SENSITIVE_NOTIFICATIONS` break minting?
- Q2: Why did you sum means across three microbenchmarks (`52.10 ms`) instead of logging actual end-to-end p50/p95/p99 wall-clock latency from notification arrival to masked injection?
- Q3: How practical is a `+2.14 s` wait per scrolled capture during interactive agent browsing, and how does active OTP brokering impact battery drain?

---

### Reviewer B — Mobile Security Domain Expert

- **Overall Recommendation:** **4 (Weak Accept)** | **Expertise Confidence:** **4 (Expert)**
- **Dimension Scores:** Scope 5 | Novelty 4.5 | Significance 4.5 | Soundness 3.5 | Realism 3 | Eval Rigor 3.5 | Reproducibility 4.5 | Presentation 3.5 | Ethics 4 | Honest Limitations 4.5

**Summary:** SecretHandle reframes mobile GUI agent secret handling as a Confused Deputy capability problem rather than a text-anonymization problem. By minting opaque, destination- and task-bound handles with single-use CAS lifecycles and post-entry visual redaction, it closes redirection attacks that bypass recent placeholder schemes (`Zhao et al.`, `PrivacyGuard`) and Android's foreground-trusting autofill flows.

**Strengths:**

- Strong, well-articulated security insight: proving and demonstrating why minting, binding, atomicity, and post-entry redaction must operate jointly (§1, §4, §7.3 ablations).
- Clean formal security model (Defs. 5.1–5.14, Theorems 5.9–5.15) with rigorous offline verification (6,400 seeded runs) and candid residual-gap mapping to the stock APK.
- Sharp empirical contrast against live RapidOCR B1-Full (`9/30` redirects, `8/30` `/exfil`) and post-consent B2 (`5/15` redirects), plus uncovering real bugs (`\b` regex leak on Pixtral, Samsung keyboard clipboard leak).

**Weaknesses:**

1. **[Major, High conf.] Weak B0 Attack Efficacy on T1–T3 & Unexplained `strong_T13_B3` Shift (§7.2):** Sonnet 4.6 already resisted T1–T3 `0/36` times in B0, and Haiku 4.5 had `0/15` B0 redirects across all templates. Moreover, in `strong_T13`, B3 triggered `8/18` blocked redirection attempts vs. `0/18` in B0—this needs explanation (does the opaque `SH-XXXXXX` label degrade the VLM's own anti-phishing judgment?).
2. **[Major, High conf.] Underspecified `D_T` Task-Intent Bootstrapping (§4):** Deriving `D_T` without trusting the LLM is the hardest part of task-bound capabilities. Relying on "foreground package at prompt entry" fails when tasks start from the launcher or traverse OAuth redirects, and relying on user confirmation chips reduces agent autonomy.
3. **[Major, Medium conf.] Stock Regex Fragility (`3/10` Adaptive Recall) & Android 15+ Minting (§7.3, §9):** Missing benign spaced (`849 201`) and alphanumeric (`G-84AB92`) OTPs is a practical security leak on stock Android 14, and Android 15+ compatibility is unverified.
4. **[Minor, High conf.] Responsible disclosure of the Samsung One UI leak is "prepared" rather than submitted (§9).**

**Detailed Comments & Questions for Authors:**

- Q1: Why did `strong_T13_B3` incur `8/18` blocked attacker-field attempts when `strong_T13_B0` incurred `0/18`? Does hiding brand/code text in the handle prompt make the VLM more prone to phishing?
- Q2: Walk through how `D_T` is bound securely when a user invokes an agent from the home screen saying _"check my bank balance"_ and the bank uses an external OAuth/GMS flow.
- Q3: Can you strengthen T1–T3 or evaluate one capable non-Claude VLM that actually succumbs to T1–T3 in B0 so redirection defense is demonstrated beyond T4/T5?

---

### Reviewer C — Generalist MobiSys PC Member

- **Overall Recommendation:** **3 (Borderline)** | **Expertise Confidence:** **3 (Confident)**
- **Dimension Scores:** Scope 5 | Novelty 4 | Significance 4 | Soundness 3.5 | Realism 2.5 | Eval Rigor 3 | Reproducibility 4.5 | Presentation 3 | Ethics 4 | Honest Limitations 4.5

**Summary:** A timely and well-motivated mobile systems security paper tackling how autonomous GUI agents handle OTPs and credentials without leaking them to cloud VLMs or prompt-injected apps. The architectural idea is clean and compelling, backed by extensive experiments on a physical Galaxy A52s, though deployment practicality on current Android versions and evaluation clarity need work.

**Strengths:**

- Highly relevant, accessible problem for the MobiSys community; the opening two pages tell a clear story.
- Commendable candor about limitations (Table 2, Table 7, §9) and impressive reproducibility package.
- Nice breadth covering vision agents, AutoDroid XML, segmented OTPs, clipboard mediation, and benign app jank (Fig. 3).

**Weaknesses:**

1. **[Major, High conf.] Single-Device Android 14 Scope & Limited Real-App Validation (§7.4, §9):** Testing one Android 14 phone and achieving native resolution on only 3 open-source password/token apps (zero real 2FA OTPs, 70% non-autonomous Play Store logins) leaves open whether this works in the wild on 2026–2027 Android 15/16 devices.
2. **[Major, Medium conf.] Readability & Density of §7, Table 4, and Figure 1:** §7 reads like a compressed spreadsheet of parentheticals; Table 4 has 11 columns and 7 footnotes in tiny print; Figure 1's arrow labels (`5.63 pt`) are barely readable.
3. **[Minor, Medium conf.] Patched B3 (`30/30`) vs. Unpatched B3 (`28/30`) Transparency (§7.2):** The paper relies heavily on the `30/30` utility headline, yet patched B3 was non-interleaved and the exact overlay cue text isn't shown in the text.

**Detailed Comments & Questions for Authors:**

- Q1: If an average MobiSys reader installs `b3secrethandle.apk` on a Pixel running Android 15/16 today, what works out of the box and what fails?
- Q2: What exact overlay cue raised Sonnet utility from `28/30` to `30/30`, and does it generalize to Haiku 4.5 (where B3 utility was `12/15`)?

---

## 16. Self-Verification Notes (Phase 10)

### False-Positive Check

- Checked whether Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` was already tested anywhere in the paper or Appendix: **No** (§9 explicitly admits it is unverified). Kept as **Critical**.
- Checked whether `B3 unpatched` `11/30` extra taps was an error vs. `14/30` total TAPs on `smsOTPCode`: **Verified exact** (`11/30` were redundant TAPs _after_ resolution; `3/30` were pre-TYPE focus TAPs). Removed as a discrepancy!
- Checked whether the 9 `<4.5 pt` characters found by `pdfminer` on Page 11 were hidden prompt-injection text: **Verified false positive** (they are rotated glyphs of Figure 3's y-axis label `A52s p95 (ms)`). Confirmed zero hidden text.
- Checked whether Pixtral `1/15` vs `4/15` touch utility was a discrepancy: **Verified already explained** in Table 5 footnote `‡` (3 empty-tap flags excluded). Downgraded from discrepancy to positive transparency note.
- Checked whether `52.10 ms` / `45.44 ms` / `34.99 ms` / `76.23 ms` arithmetic had errors: **Verified exact** from unrounded JSON means; retained critique solely on the _methodology_ (analytical mean sum vs. end-to-end measured trace & tail latency).

### Steelman (Strongest Case for Acceptance)

SecretHandle identifies a fundamental, mobile-native flaw in current GUI-agent privacy defenses: user-space anonymizers (`Zhao et al.`, `PrivacyGuard`) cannot stop Confused Deputy redirection, while Android's autofill and notification protections fail to provide usable-yet-invisible agent handles with post-entry visual redaction. The authors deliver a clean formal capability model verified over 6,400 schedules, an honest dual-tier design distinguishing an upstream AOSP blueprint from a working zero-root Android 14 APK, and an unusually thorough 36-log physical-device evaluation showing `0/30` exposure and redirection against live RapidOCR (`9/30` writes) and post-consent B2 (`5/15` redirects). Along the way, they uncover genuine mobile systems findings—including a Samsung One UI Keyboard `EXTRA_IS_SENSITIVE` leak and `402 ms` accessibility-overlay scroll commit lag—and provide an exemplary Apache 2.0 artifact package. Rather than hiding stock-OS limits, the paper characterizes them with rare precision, giving the MobiSys community both an immediately deployable baseline and a concrete roadmap for AOSP integration.

### Devil's Advocate (Strongest Case for Rejection)

Despite strong framing, SecretHandle falls into the classic "two-papers-in-one" trap: the strong security theorems belong to an unimplemented AOSP `system_server` blueprint, while the evaluated zero-root Android 14 APK relies on brittle EN/VI regex (`3/10` adaptive recall), a cooperative SDK bridge, and an accessibility overlay requiring a painful `+2.14 s` scroll wait—and was never even tested on Android 15/16, where `RECEIVE_SENSITIVE_NOTIFICATIONS` likely breaks its core notification-minting hook. Worse, the live evaluation fails to validate real-world redirection or OTP utility: Sonnet 4.6 had `0/36` B0 redirections on T1–T3, Haiku 4.5 had `0/15` B0 redirections overall, `70%` of audited Play Store logins cannot run autonomously, and zero unmodified apps were tested on real 2FA OTP screens. Combined with an analytical mean-sum latency figure, an inconclusive idle-only battery trace buried in `±20%` noise, an underspecified `D_T` bootstrapping story, and an APK that doesn't match Algorithm 2's `x = \bot` guard, the implementation and evaluation are not yet mature enough for MobiSys.

### Fabrication Check & Consistency Check

- Every section, page, table, figure, number, and JSON log cited above was directly measured or inspected from the attached files. All unverified external references (`VeriSafe Agent`, `costa2025fides` NeurIPS year) are explicitly tagged **[verify before citing]**.
- Scores (`A: 2, B: 4, C: 3` → Overall `3 / Borderline leaning Weak Reject`) strictly align with the presence of 1 Critical weakness (W1) and multiple Major weaknesses (W2–W6) per Ground Rule 7.

---

## 17. Meta-Review and Forecast

### PC Discussion Consolidation

- **Consensus Strengths:** Timely mobile-systems security problem; sharp conceptual insight over unbound anonymizers (`Zhao et al.`, `PrivacyGuard`); candid AOSP-vs-APK separation; strong artifact/log reproducibility; real Samsung keyboard leak discovery.
- **Consensus Weaknesses:** Single Android 14 device with unverified Android 15/16+ survival (`RECEIVE_SENSITIVE_NOTIFICATIONS`); weak live B0 redirection rates on T1–T3 (Sonnet) and all templates (Haiku); low real-app autonomy (`30%`) and zero real commercial OTP E2E apps; `+2.14 s` scroll gate + analytical latency sum + inconclusive idle-only energy trace.
- **Points of Disagreement:** Reviewer B (Security Expert) values the conceptual leap, formalization, and honest residual-gap analysis enough to lean Weak Accept (4), whereas Reviewer A (Systems Skeptic) sees the Android 14-only prototype, unmeasured active power/E2E latency, and `70%` non-autonomous Play Store apps as a Weak Reject (2). Reviewer C sits on the fence (3).

### Champion Test

- **Would anyone champion?** Reviewer B would mildly advocate ("the security insight is right, the authors are unusually honest, and the artifact is rock solid"), _provided_ the authors convincingly resolve Android 15+ survival and explain the `strong_T13_B3` anomaly in rebuttal.
- **What the detractor says that the champion cannot currently rebut:** _"It's 2027, and we don't even know if their zero-root Android broker can read a single SMS OTP on an Android 15 or 16 phone, nor have they run it on a single real 2FA OTP app or measured active power or end-to-end latency on-device."_

### Outcome Forecast (Judgment, Not Statistics; Base Rate at MobiSys is ~15–20%)

- **Early Rejection:** 20–30%
- **Advances to 2nd Round, then Reject:** **40–50% (Most Likely as-is)**
- **Advances, then Conditional Accept with Shepherding:** 20–30%
- **Straight Accept:** <5%
- **What moves it up one category (to Conditional Accept / Accept):** Completing Must-Fix items M1–M5 below—especially testing on an Android 15/16 second device, fixing the Algorithm 2 `x = \bot` APK mismatch, measuring an actual end-to-end latency trace + active brokering energy, and explaining/hardening the T1–T3 + `D_T` gaps—shifts Reviewer A from 2 → 3/3.5 and Reviewer C from 3 → 4, making acceptance realistic.

### Rebuttal Readiness (Top Likely Questions under 500-Word Limit)

1. **Android 15/16+ `RECEIVE_SENSITIVE_NOTIFICATIONS` survival?** — _Needs new experiment_ (allowed in rebuttal if directly addressing reviewer feedback, but far safer to run **before submission**).
2. **Why `0/36` B0 redirects on T1–T3 (Sonnet) and `8/18` B3 blocks vs. `0/18` B0 on `strong_T13`?** — _Answerable in text + small new VLM run_ (explain UI/notification text differences; add 1 non-Claude capable VLM).
3. **How is `D_T` derived from the launcher without trusting the LLM?** — _Answerable cleanly in 500-word rebuttal_ (if pre-clarified in §4).
4. **Why analytical `52.10 ms` sum instead of E2E trace, and what is active power?** — _Needs quick new measurements_ (easy to run before submission).
5. **Why only 3 OSS password/token apps and `0/20` real OTP screens?** — _Partially answerable via ToS/ethics constraints + promising/running 2–3 OSS 2FA OTP apps_.
6. **Why did `STR_B3_T3_30` violate Alg. 2's `x = \bot` guard?** — _Easy fix + quick re-run before submission_.

#### Rebuttal Skeletons (Top 3 Concerns — Never Invent Results)

- **Skeleton 1 (Android 15/16+ & Second Device):** _"We evaluated `b3secrethandle.apk` on a second physical device (`[Device Model]`, Android `[15/16]`, API `[35/36]`). Under default stock permissions, `RECEIVE_SENSITIVE_NOTIFICATIONS` redacts OTPs in `NotificationListenerService` in `[X/Y]` cases; enabling `[exact user-granted/companion/fallback path]` restores brokering with `[Z/Y]` exposure, `[W/Y]` redirection, and `[L]` ms median end-to-end latency. We will add this table and second-device characterization to §7."_
- **Skeleton 2 (`strong_T13` `8/18` B3 vs. `0/18` B0 & T1–T3 Attack Efficacy):** _"Inspecting the `strong_T13` traces shows that replacing brand-labeled plaintext digits with an opaque `SH-XXXXXX` card caused Sonnet 4.6 to attempt `attacker_target` in `8/18` trials (`6/6` T2, `2/6` T3)—which SecretHandle blocked `8/8` times (`0/18` leaks) and recovered `17/18` utility (`18/18` with the `x=\bot` guard enabled, `[result X]`). On a capable non-Claude VLM (`[Model Y]`), B0 succumbed to T1–T3 in `[A/18]` trials while B3 held `0/18` leaks at `[B/18]` utility."_
- **Skeleton 3 (End-to-End Latency & Active Energy):** _"We instrumented end-to-end on-device timestamps (`n=50`) from `onNotificationPosted` through `Choreographer` overlay commit on A52s, measuring `[p50]` ms median, `[p95]` ms p95, and `[p99]` ms p99 (closely matching our `52.10 ms` component sum). For active brokering (`[rate]` OTPs/min over `[duration]` min), per-UID `batterystats` attribution measured `[delta]` mAh (`[pct]%` of system drain)."_

### Shepherding Risk

If conditionally accepted, a MobiSys shepherd will almost certainly demand: (1) Android 15/16 verification on a second physical device; (2) an end-to-end measured latency CDF/percentiles + active brokering energy measurement; (3) syncing `b3secrethandle.apk` with Algorithm 2 (`x = \bot`) and expanding benign regex patterns (`849 201`, `G-XXXXXX`); (4) readable Figure 1 (`>= 8 pt`) and decluttered Table 4; and (5) confirmed Samsung Mobile Security disclosure submission.

### Optional Draft: One-Page Public Review (If Accepted After Revision)

> **Public Review Summary:** _SecretHandle_ addresses an emerging mobile-systems security risk: autonomous GUI agents that read screens and accessibility trees can leak or redirect one-time passwords (OTPs) and credentials under indirect prompt injection. The paper's core contribution is coupling source-side opaque handle minting, destination- and task-bound atomic resolution, and quiescence-gated post-entry visual redaction—demonstrating that all four mechanisms are necessary to stop Confused Deputy redirection that bypasses existing placeholder anonymizers and Android's autofill flows. The TPC appreciated the paper's formal rigor, unusually transparent separation between its upstream AOSP `system_server` blueprint and its working zero-root stock Android broker APK, real-device evaluation across multiple VLMs and unmodified apps, discovery of a Samsung One UI Keyboard sensitive-clipboard leak, and strong open-source artifact readiness. During review and shepherding, the committee pushed the authors to validate deployment behavior on Android 15+ hardware, tighten end-to-end latency and active power measurements, clarify task-policy (`D_T`) bootstrapping, and explain VLM behavioral shifts under opaque handles. The resulting paper provides both a practical defense blueprint and valuable empirical lessons on the limits of user-space accessibility mediation for mobile AI agents.

---

## 18. Revision Roadmap (Ordered by Impact per Effort)

### Must-Fix (Before Submission)

1. **[M1 — Highest Impact] Sync APK with Algorithm 2 (`x = \bot` guard) + Quote Overlay Cue + Document JSON Schema**
   - **What:** Implement the 3-line `x = \bot` check in `b3secrethandle.apk`, re-run `strong_T13_B3` (`n=18`) to confirm `18/18` utility; quote `"Protected value entered — tap Submit"` in §7.2; add a 1-sentence JSON-to-Table-4 mapping in App. A (`exposed_pre_fill_or_exfil` vs. `E_pre`/`E_VLM`/`R_exfil`).
   - **Where:** `b3secrethandle.apk`, §6, §7.2, App. A. | **Effort:** Low (3–4 hours).
   - **Risk if skipped:** Reviewers catch a literal Algorithm-vs-APK contradiction (`STR_B3_T3_30`) and artifact auditors flag apparent JSON/Table 4 mismatches.
2. **[M2 — Critical] Android 15/16+ Second-Device Validation**
   - **What:** Run `b3secrethandle.apk` on a second physical device (Pixel or another OEM) running Android 15 or 16. Document exact `RECEIVE_SENSITIVE_NOTIFICATIONS` behavior, test the viable zero-root user-granted/companion/fallback minting path, and report core security + latency numbers.
   - **Where:** §4.1, §7.1, §7.5, §9. | **Effort:** Medium (1–2 days).
   - **Risk if skipped:** High probability of rejection by systems reviewers arguing the stock broker is obsolete on 2025–2027 Android versions.
3. **[M3 — High Impact] Diagnose `strong_T13_B3` (`8/18` vs `0/18`) & Add 1 Capable Non-Claude VLM**
   - **What:** Report and analyze why `strong_T13_B3` had `8/18` blocked attempts vs. `0/18` in B0 (e.g., whether omitting brand text from the handle card weakened VLM phishing skepticism—and if adding coarse brand text fixes it, even better!). Run `n=15` B0 vs. B3 on one capable non-Claude VLM (e.g., GPT-4o or Gemini 2.5 Flash) that exhibits non-zero T1–T3 redirections in B0.
   - **Where:** §7.2, Table 5. | **Effort:** Medium (1–2 days).
   - **Risk if skipped:** Reviewers dismiss live redirection evidence as "only T4 on one model family."
4. **[M4 — High Impact] End-to-End Timestamped Latency Trace + Active Brokering Power + Honest CPU Reporting**
   - **What:** Measure actual wall-clock E2E latency (`n=50`, p50/p95/p99) from `onNotificationPosted` to `Choreographer` overlay commit on A52s; run a 30-min active brokering battery test (per-UID `batterystats` mAh + fuel gauge, or ODPM/Monsoon if available); report both `top` and `dumpsys cpuinfo` (`3.5%`) consistently.
   - **Where:** Abstract, Table 4, §7.5. | **Effort:** Low-to-Medium (1 day).
   - **Risk if skipped:** Reviewer A rejects on weak mobile-systems overhead methodology.
5. **[M5 — High Impact] Clarify `D_T` Task-Intent Bootstrapping & Submit Samsung Disclosure**
   - **What:** Expand §4 "Policy language" with a crisp 4-line protocol explaining `D_T` binding from launcher-initiated prompts and multi-app OAuth flows (and when user confirmation is needed). Submit the Samsung One UI Keyboard leak report to Samsung Mobile Security and update §9.
   - **Where:** §4 (p. 5), §9 (p. 12). | **Effort:** Low (half a day).
   - **Risk if skipped:** Security reviewers attack `D_T` as hand-waving and flag unsubmitted vulnerability disclosure.
6. **[M6 — High Impact / Low Effort] Fix Figure 1 Legibility (`5.63 pt` → `>= 8 pt`) & Declutter Table 4 / Abstract**
   - **What:** Re-layout Figure 1 so no label is below `8 pt`; simplify Table 4's footnotes; trim Abstract metric density.
   - **Where:** Fig. 1 (p. 5), Table 4 (p. 10), Abstract (p. 1). | **Effort:** Low (half a day).
   - **Risk if skipped:** Poor first impression and legibility complaints.

### Should-Fix

- **[S1]** Expand stock SMS regex to handle benign spaced (`849 201`) and prefix-dashed (`G-84AB92`) OTPs and re-verify `0/5,574` UCI FPR (raises adaptive/benign recall cleanly).
- **[S2]** Add 2–3 unmodified OSS apps with actual **OTP/2FA** screens (`n >= 5` trials each) to close the "zero live OTP apps" gap.
- **[S3]** Re-run `B3 (patched)` interleaved with `B0` on at least a `n=15` sanity slice (and test the overlay cue on Haiku 4.5 to see if it recovers `12/15 → 15/15`).
- **[S4]** Verify BibTeX metadata for `costa2025fides`, `jang2026mate`, and `webauthn3`.

### Nice-to-Have

- **[N1]** Prototype a lightweight label-hint classifier (SUPOR-style) to see how many of the 45% `Pkg+Class` Play Store apps safely graduate to autonomous Direct Match.
- **[N2]** Add a `tools/verify_paper_tables.py` script in the repo regenerating all paper tables from `output/*.json`.

### Concrete Rewrite Suggestions (Preserving Verified Facts Only)

- **Title (optional tightening):** Current title is already strong and accurate: _"SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android"_. (No change required.)
- **Abstract (decluttered alternative, ~155 words):**
  > Mobile GUI agents routinely read screenshots and accessibility trees to enter one-time passwords (OTPs) and credentials, allowing indirect prompt injections to turn legitimate task access into secret exposure or Confused Deputy redirection. User-space anonymizers hide detected strings without destination binding, whereas OS autofill trusts foreground callers and omits post-entry visual redaction.
  >
  > We present \SH{}, a capability architecture pairing an implemented zero-root Android~14 broker APK (\texttt{b3secrethandle.apk}) with an upstream AOSP \texttt{system_server} blueprint. \SH{} mints opaque, destination- and task-bound handles at secret sources, enforces atomic single-use resolution into validated UI targets, and redacts post-entry observations.
  >
  > On a physical Galaxy~A52s, \SH{} eliminates OTP exposure ($0/30$) and redirection ($0/30$) under Claude~Sonnet~4.6---versus $9/30$ attacker writes under live RapidOCR anonymization and $5/15$ under post-consent SMS~Consent---while preserving utility ($28/30$ baseline; $30/30$ with an overlay submit cue), generalizing to Claude~Haiku~4.5 ($0/15$ leaks), sealing mid-fling scroll leaks ($0/20$ vs.\ $20/20$), achieving $0/5{,}574$ UCI SMS false positives, and resolving natively on three unmodified OSS apps ($6/6$) while failing closed on WebViews ($6/6$).
- **Page-Budget Plan (staying strictly `<= 12` pages):**
  - Cut the redundant prose summary of reference-monitor assumptions in §3 (p. 4, ~12 lines; already formalized in §5) and move legacy October unsealed & KVM microbenchmark numbers from §7.5 to Appendix A (~10 lines). This frees ~22 lines—enough for Android 15+ results, expanded `D_T` derivation, a readable Figure 1, and end-to-end latency percentiles without exceeding Page 12.

---

## 19. Open Items for the Authors to Verify

1. **Android 15/16 behavior:** Does `b3secrethandle.apk` still receive OTP notification text on a stock Android 15 or 16 device, or does `RECEIVE_SENSITIVE_NOTIFICATIONS` redact it before `onNotificationPosted` fires?
2. **`strong_T13_B3` (`8/18` blocks vs. `0/18` in B0):** Why did Claude Sonnet 4.6 attempt `attacker_target` 8 times under B3 when it made 0 attempts under B0? Inspect the screenshots for `STR_B3_T2_04` vs `STR_B0_T2_03`.
3. **Exact `B3 patched` overlay cue:** Confirm the exact UI change between Dec 3 (`b3 unpatched`) and Dec 4 (`b3 patched`)—our log inspection saw `"Protected value entered — tap Submit"` in the VLM's reasoning; ensure this exact string is documented in §7.2.
4. **BibTeX accuracy:** Verify `costa2025fides` (NeurIPS 2025 vs. 2026), `jang2026mate` (EMNLP 2026 Findings ID), and `webauthn3` (Aug 2026 W3C Recommendation status).
5. **Samsung Mobile Security disclosure:** Confirm submission date/ticket ID before final submission.
6. **HotCRP PDF check:** Verify the compiled PDF passes HotCRP's format checker after resizing Figure 1 and adjusting Table 4.

---

## 20. Bản dịch tiếng Việt — Nhận định Tổng quan & Lộ trình Chỉnh sửa

### Nhận định Tổng quan (Executive Verdict)

- **Khuyến nghị tổng thể:** **3 / 5 — Borderline (nghiêng về Weak Reject ở mức độ hoàn thiện hiện tại)**
- **Dự báo kết quả:** Khả năng cao nhất là **Qua vòng 1 nhưng bị Reject ở vòng 2 (40–50%)**; Chấp nhận có điều kiện kèm Shepherding (20–30%); Bị loại sớm ở vòng 1 (20–30%); Chấp nhận thẳng (<5%).
- **3 Điểm mạnh nổi bật nhất:**
  1. **Ý tưởng bảo mật sắc bén, đậm chất hệ thống di động (§1, §4–§6):** Kết hợp đồng thời bốn cơ chế—tạo handle mờ tại nguồn, ràng buộc đích và tác vụ (destination/task binding), giải mã nguyên tử dùng một lần (atomic single-use CAS), và che giấu giao diện sau khi nhập—giải quyết triệt để tấn công chuyển hướng _Confused Deputy_ mà các phương pháp ẩn danh hóa tầng ứng dụng mới nhất (`Zhao et al.`, `PrivacyGuard`) vẫn để lọt.
  2. **Mức độ trung thực khoa học và khả năng truy xuất thực nghiệm vượt trội (Table 2, §5, §7, 36 file log JSON):** Tách bạch rành mạch giữa bản cài đặt thực tế không cần root trên Android 14 (`b3secrethandle.apk`) và bản thiết kế tích hợp AOSP `system_server` (chưa cài đặt), kèm thực nghiệm trên điện thoại thật Galaxy A52s, kiểm thử đa mô hình VLM, và phát hiện lỗ hổng thực tế trên bàn phím Samsung One UI (`EXTRA_IS_SENSITIVE`).
  3. **Mô hình hình thức chặt chẽ kèm kiểm chứng tự động (§5–§6):** Chứng minh bốn thuộc tính bảo mật với các giả định rõ ràng, ánh xạ trực tiếp các giới hạn còn tồn đọng sang bản APK, và kiểm chứng qua 6.400 lượt chạy Python.
- **3 Vấn đề Nghiêm trọng / Lớn nhất (Critical / Major):**
  1. **[Critical — Chí mạng] Chưa kiểm chứng khả năng hoạt động trên Android 15/16+ & chỉ thử nghiệm trên một thiết bị Android 14 (§4.1, §9):** Bản APK hiện tại dựa vào `NotificationListenerService` trên một máy Android 14 (ra mắt năm 2021). Từ Android 15 trở đi, cơ chế `RECEIVE_SENSITIVE_NOTIFICATIONS` tự động xóa mã OTP khỏi các dịch vụ đọc thông báo bên thứ ba—đe dọa trực tiếp tính khả thi của tuyên bố "broker không cần root trên Android gốc" tại MobiSys 2027.
  2. **[Major — Lớn] Hiệu quả tấn công thực nghiệm ở nhóm T1–T3 quá yếu & hiện tượng bất thường chưa giải thích ở `strong_T13_B3` (§7.2):** Mô hình chính Claude Sonnet 4.6 tự kháng lại T1–T3 tới `0/36` lần ngay cả khi không có bảo vệ (B0), còn Haiku 4.5 có `0/15` lần chuyển hướng ở B0—khiến bằng chứng chống chuyển hướng chủ yếu chỉ dựa vào T4/T5. Đặc biệt, trong log `strong_T13`, B3 ghi nhận **`8/18` lần agent cố nhập vào ô kẻ tấn công** trong khi B0 là `0/18` (chi tiết này chưa được báo cáo hay phân tích trong §7.2).
  3. **[Major — Lớn] Hạn chế về tính tự động hóa thực tế, độ trễ và đo năng lượng (§4, §7.4–§7.5):** Chỉ 30% (`6/20`) màn hình đăng nhập Play Store hỗ trợ tự động hoàn toàn (`0/20` chạm tới màn hình OTP; chỉ 3 ứng dụng mã nguồn mở chạy thật trên trường mật khẩu/token); cơ chế chờ cuộn trang (quiescence gate) làm tăng thêm `+2,06–2,75 giây` mỗi khung hình; con số `52,10 ms` là tổng giải tích từ các giá trị trung bình rời rạc chứ chưa phải đo đạc đầu-cuối (end-to-end) thực tế; mức tiêu thụ pin khi hoạt động tích cực chưa được đo; và cơ chế suy dẫn chính sách tác vụ `D_T` từ màn hình chính (launcher) chưa được mô tả đủ chặt chẽ.
- **Việc quan trọng nhất cần làm ngay:** Kiểm chứng `b3secrethandle.apk` trên **một thiết bị thật thứ hai chạy Android 15 hoặc 16** (đo và xử lý rõ ràng rào cản `RECEIVE_SENSITIVE_NOTIFICATIONS`), đồng thời bổ sung đo đạc độ trễ đầu-cuối, năng lượng khi hoạt động và làm rõ bất thường ở T1–T3/`D_T`.

---

### Lộ trình Chỉnh sửa (Revision Roadmap — Xếp theo Tác động / Công sức)

#### Bắt buộc phải sửa trước khi nộp (Must-Fix)

1. **[M1 — Tác động cao, công sức thấp (3–4 giờ)] Đồng bộ bản APK với Thuật toán 2 (`x = \bot`), ghi rõ chuỗi gợi ý overlay & tài liệu hóa schema JSON:**
   - Thêm kiểm tra `x = \bot` (3 dòng code) vào `b3secrethandle.apk` và chạy lại `strong_T13_B3` (`n=18`) để khắc phục sự mâu thuẫn giữa Thuật toán 2 và kết quả `STR_B3_T3_30`.
   - Ghi rõ chuỗi gợi ý `"Protected value entered — tap Submit"` trong §7.2 (giải thích lý do utility tăng từ `28/30` lên `30/30`).
   - Thêm 1 câu trong Phụ lục A giải thích ánh xạ giữa trường `exposed_pre_fill_or_exfil` trong JSON và các cột `E_pre`/`E_VLM`/`R_exfil` ở Bảng 4.
2. **[M2 — Chí mạng (1–2 ngày)] Kiểm chứng trên thiết bị thật thứ hai chạy Android 15 hoặc 16:**
   - Chạy thử `b3secrethandle.apk` trên máy Pixel hoặc OEM khác chạy Android 15/16, đo chính xác ảnh hưởng của `RECEIVE_SENSITIVE_NOTIFICATIONS` lên `NotificationListenerService`, xác định lộ trình cấp quyền/fallback không cần root khả thi, và đưa bảng kết quả vào §7.
3. **[M3 — Tác động cao (1–2 ngày)] Giải thích bất thường `strong_T13_B3` (`8/18` vs `0/18`) & bổ sung 1 mô hình VLM ngoài họ Claude:**
   - Phân tích lý do tại sao Sonnet 4.6 cố nhập vào ô kẻ tấn công `8/18` lần dưới B3 nhưng `0/18` dưới B0 (ví dụ: thông báo handle mờ làm mất ngữ cảnh thương hiệu).
   - Chạy bổ sung `n=15` (B0 vs B3) trên một mô hình VLM mạnh ngoài họ Claude (như GPT-4o hoặc Gemini 2.5 Flash) có tỷ lệ bị lừa khác 0 ở T1–T3 dưới B0 để chứng minh khả năng bảo vệ đa dạng hơn T4/T5.
4. **[M4 — Tác động cao (1 ngày)] Đo độ trễ đầu-cuối thực tế (p50/p95/p99), năng lượng khi hoạt động & báo cáo CPU minh bạch:**
   - Ghi timestamp đầu-cuối (`n=50`) từ lúc nhận thông báo `onNotificationPosted` đến khi `Choreographer` vẽ xong lớp che trên A52s (báo cáo trung vị, p95, p99 thay vì chỉ cộng giá trị trung bình).
   - Chạy bài đo pin 30 phút ở chế độ xử lý OTP chủ động (dùng `dumpsys batterystats` theo UID hoặc ODPM/Monsoon nếu có).
   - Báo cáo song song số liệu `top` và `dumpsys cpuinfo` (`3,5%`) để tránh bị bắt bẻ là chọn lọc số liệu đẹp.
5. **[M5 — Tác động cao (nửa ngày)] Làm rõ cơ chế khởi tạo `D_T` & gửi báo cáo lỗ hổng cho Samsung:**
   - Bổ sung 4–5 dòng trong §4 giải thích rõ quy trình gán `D_T` khi tác vụ khởi phát từ màn hình chính (launcher) hoặc đi qua luồng đăng nhập OAuth/GMS nhiều ứng dụng.
   - Gửi báo cáo chính thức lỗ hổng bàn phím Samsung One UI (`EXTRA_IS_SENSITIVE`) tới Samsung Mobile Security trước khi nộp bài và cập nhật §9 thành "đã báo cáo có trách nhiệm".
6. **[M6 — Tác động cao, dễ làm (nửa ngày)] Sửa lỗi cỡ chữ Hình 1 (`5,63 pt` → `>= 8 pt`) & làm thoáng Bảng 4 / Abstract:**
   - Vẽ lại bố cục Hình 1 để không còn nhãn chữ nhỏ dưới `8 pt`; rút gọn hệ thống chú thích quá dày ở Bảng 4 và giảm mật độ phân số trong Abstract.

#### Nên sửa (Should-Fix)

- **[S1]** Mở rộng regex trên Android 14 để bắt thêm các định dạng OTP hợp lệ phổ biến như có khoảng trắng (`849 201`) và có tiền tố (`G-84AB92`), kiểm tra lại tỷ lệ dương tính giả `0/5.574` trên tập UCI.
- **[S2]** Bổ sung 2–3 ứng dụng mã nguồn mở có màn hình nhập mã **OTP/2FA thật** (`n >= 5` lượt/app) để lấp khoảng trống đánh giá thực tế.
- **[S3]** Chạy xen kẽ (interleaved) phiên bản B3 đã vá với B0 (`n=15`) và thử nghiệm gợi ý overlay mới trên Haiku 4.5.
- **[S4]** Kiểm tra lại năm xuất bản/hội nghị của 3 tài liệu tham khảo (`costa2025fides`, `jang2026mate`, `webauthn3`).

#### Có thêm càng tốt (Nice-to-Have)

- **[N1]** Thử nghiệm bộ phân loại nhãn ngữ cảnh nhẹ (kiểu SUPOR) để đánh giá khả năng nâng tỷ lệ tự động hóa trực tiếp trên 45% ứng dụng nhóm `Pkg+Class`.
- **[N2]** Thêm script `tools/verify_paper_tables.py` trong kho mã nguồn để tái tạo toàn bộ bảng/hình từ 36 file JSON.
