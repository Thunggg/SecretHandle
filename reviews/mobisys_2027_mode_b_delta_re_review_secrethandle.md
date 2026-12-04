# ACM MobiSys 2027 Pre-Submission Review — SecretHandle

## 1. Header & Review Metadata

- **Paper Title:** _SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android_
- **Short Slug:** `secrethandle` (`mobisys2027_review_secrethandle.md`)
- **Review Mode:** Mode A — Full Pre-Submission Review (proceeded immediately per author instruction)
- **Track:** Regular Full Paper (Single-Blind)
- **Review Stance:** Balanced (calibrated to ACM MobiSys TPC standards)
- **Assumptions Made (no intake questions asked):**
  - Target venue is ACM MobiSys 2027 (regular 12-page full paper, single-blind).
  - No prior workshop publication or concurrent submission exists; GitHub repo (`github.com/thunggg/SecretHandle`) is public or prepared for artifact release.
  - No human-subject studies or non-public user data were collected (synthetic OTP canaries and public UCI SMS dataset only).
  - LLMs were used strictly for proofreading/editing of author-written prose (disclosed in §9).
- **Review Limitations (honest scope of audit):**
  - **What was measured programmatically:** Full PDF geometry, page count, font embedding, body font sizes, column widths/gutter, lines per column, white/hidden text, and LLM prompt-injection screen via `pdfinfo`, `pdffonts`, `pypdf`, and `pdfminer.six`; full LaTeX source (`manuscript_full_source.tex`) and all 102 BibTeX entries (`references_verified.bib`); and all **36 JSON datasets** in `evidence_logs_all.json` (2.03 MB).
  - **What could not be verified:** We could not execute the Android APK (`b3secrethandle.apk`), run the Python `SecretHandle/` test suite (`78` unit tests / `6,400` runs), inspect raw screenshots referenced by path inside JSON logs (e.g., `output\live_vlm_screenshots\...`), or inspect the external GitHub repository. Web search was used solely to check concurrent 2025–2026 literature and name collisions.

---

## 2. Executive Verdict

- **Overall Recommendation:** **3 — Borderline** (leaning Weak Reject as currently written; clear path to Conditional Accept with Shepherding if Must-Fix items are resolved).
- **Outcome Forecast:** Advances past Round 1 (~70–80%), then **Reject (~45–55%)** or **Conditional Accept with Shepherding (~20–30%)** as-is.
- **Top 3 Strengths:** (1) Crisp, mobile-native Confused Deputy capability insight coupling destination binding with post-entry visual redaction and scroll capture gating; (2) Real zero-root Android 14 hardware prototype (`b3secrethandle.apk` with `AndroidKeyStore` AES-GCM) and genuinely discovered Samsung One UI Keyboard `EXTRA_IS_SENSITIVE` suggestion-pill leak; (3) Exceptional transparency (Table 2 AOSP-vs-APK gap mapping, 36 archived JSON logs, 102/102 clean citations, exact 12-page compliance).
- **Top 3 Critical/Major Problems:** (1) **[Critical]** Single Android 14 device with unverified survival under Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` redaction, 0/20 commercial OTP screens reached, and 100% of live OTP/redirection trials confined to a synthetic single-screen harness; (2) **[Major]** Attack-harness & baseline fidelity flaws (0/18 B0 redirection on T1–T3 even when strengthened; live B2 simulates post-consent B0 instead of real Android SMS Consent UI; Pixtral/Nova 0% B0 utility); (3) **[Major]** Sharp gap between the unimplemented AOSP formal model and the implemented APK (detector-dependent regex with 3/10 adaptive recall, +2.14 s scroll quiescence freeze, 30% autonomous compatibility, +31–63% VLM token overhead).
- **Single Most Important Thing to Fix:** Validate `SecretBrokerService` and end-to-end OTP brokering on a **second physical device running Android 15/16** (proving/characterizing behavior under `RECEIVE_SENSITIVE_NOTIFICATIONS`) AND replace the simulated live B2 / fix the 0% T1–T3 B0 attack templates so the security evaluation does not hinge solely on one Android 14 phone and an artificial T4 decoy.

---

## 3. Compliance and Format Checklist (Phase 1 — Desk-Reject Screen)

| Item                                | CFP Requirement                                                                | Measured / Observed Value                                                                                                                                                                                                   | Status   | Method                         | Evidence                                                             |
| :---------------------------------- | :----------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------- | :----------------------------- | :------------------------------------------------------------------- |
| File format & PDF health            | PDF only, opens cleanly, unencrypted                                           | PDF 1.7, 18 pages, unencrypted, `XeTeX 0.999997` + `acmart v2.20`                                                                                                                                                           | **OK**   | Measured (`pdfinfo`)           | `SecretHandle_MobiSys2027.pdf`                                       |
| Page size                           | US Letter (612 × 792 pt)                                                       | Exact `612.0 × 792.0 pt` across all 18 pages                                                                                                                                                                                | **OK**   | Measured (`pypdf`, `pdfinfo`)  | Pages 1–18                                                           |
| Fonts embedded                      | All fonts embedded                                                             | 10/10 unique fonts embedded (`emb=yes`, `sub=yes`)                                                                                                                                                                          | **OK**   | Measured (`pdffonts`, `pypdf`) | Pages 1–18                                                           |
| Page numbers visible                | Numbered pages required                                                        | Centered page numbers `1`–`18` at `y = 709.3 pt` on all pages                                                                                                                                                               | **OK**   | Measured (`pdfminer`)          | Pages 1–18; `\settopmatter{printfolios=true}`                        |
| Main body page limit                | ≤ 12 single-spaced numbered pages (incl. figs/tables); refs/appendix unlimited | Main body ends on **Page 12** (~82% right col., §10 Conclusion + Acknowledgments); References start on **Page 13** (`\clearpage`) through mid-Page 16; Appendices A–C on Pages 16–18                                        | **OK**   | Measured (`pdfminer`, `.tex`)  | Pages 12–18                                                          |
| Essential content in appendix       | Reviewers not obliged to read appendix                                         | Verbatim Bedrock system prompt, exact T1–T5 prompt texts, 36-log provenance table, and 20-app audit table reside only in App. A–C                                                                                           | **WARN** | Estimated (reading)            | Pages 16–18 (App. A–C)                                               |
| Body font size                      | ≥ 10 pt body text                                                              | `9.96 pt` (38,144 chars on Pages 1–12; exact LaTeX 10 pt)                                                                                                                                                                   | **OK**   | Measured (`pdfminer`)          | `\documentclass[sigconf,10pt]{acmart}`                               |
| Columns, gutter, height             | Double-column, ~9.25 in × 3.33 in, ~0.33 in gutter                             | Col. width `3.364–3.378 in`, gutter `0.302–0.304 in`, max height `9.12 in` (stock `acmart sigconf,10pt`)                                                                                                                    | **OK**   | Measured (`pdfminer`)          | Pages 1–12                                                           |
| Lines per column                    | ≤ 55 lines of text per column                                                  | Max **52 lines** (Page 2 left); all other columns 37–51 lines                                                                                                                                                               | **OK**   | Measured (`pdfminer`)          | Pages 1–12                                                           |
| Template-tampering screen           | No margin/spacing hacks or shrunken body                                       | No negative `\vspace`, no `geometry`/`linespread`/`baselinestretch` overrides; **however**, heavy table compression (`16× \scriptsize`, `11× \footnotesize`, `\arraystretch` down to `0.95`, `\tabcolsep` down to `2.5 pt`) | **WARN** | Measured (`.tex`, `pdfminer`)  | Tables 2, 4, 5, 6, 7, 8, 9, 10                                       |
| Legibility & grayscale              | Readable at 100% zoom; grayscale-safe                                          | Table 2 & Table 4 footnote math subscripts drop to **4.98 pt**; Table 4 has a 9-line `\scriptsize` footnote block; Fig. 2(a) shade text is slightly soft; Fig. 3 uses color + hatching (grayscale-safe)                     | **WARN** | Measured (`pdfminer`) + Visual | Page 4 (Tab. 2), Page 9 (Fig. 2), Page 10 (Tab. 4), Page 11 (Fig. 3) |
| Front matter & abstract             | Meaningful title, ≥ 100-word abstract, CCS, keywords, consistent refs          | Abstract ~205 words (≥ 100); CCS & keywords present; 102/102 BibTeX refs cited cleanly (`ACM-Reference-Format`)                                                                                                             | **OK**   | Measured (`.tex`, `.bib`)      | Pages 1, 13–16                                                       |
| Single-blind compliance             | Author names, affiliations, contacts included                                  | All 6 authors with full names, affiliations (FPT, RMIT, HCMUT), and email addresses listed                                                                                                                                  | **OK**   | Measured (PDF/TeX)             | Page 1                                                               |
| LLM disclosure & hidden-text screen | Disclose LLM text; forbid hidden/AI-prompt text                                | Disclosed in §9 ("LLMs aided proofreading only"); **0 white characters**; **0 hidden/prompt-injection phrases**                                                                                                             | **OK**   | Measured (`pdfminer`, regex)   | Page 12 (§9); Pages 1–18                                             |
| Ethics / IRB statement              | Required if human subjects or non-public human data                            | Synthetic OTP canaries + public UCI SMS corpus; no human subjects; stated in §9 & App. A; responsible disclosure to Samsung prepared                                                                                        | **OK**   | Estimated (reading)            | Page 12 (§9), Page 16 (App. A)                                       |
| Scope fit                           | Genuine mobile/wireless systems contribution                                   | Strong fit to CFP "security and privacy" & "new software systems for mobile computing"                                                                                                                                      | **OK**   | Estimated (reading)            | Pages 1–12                                                           |

**Exact Compliance Fixes Before Submission:**

1. Verify final PDF on the HotCRP format checker (AI measurement is not a substitute for HotCRP validation).
2. De-compress Table 4 footnotes (currently 9 lines of `\scriptsize` with 4.98 pt subscripts) and restore `\arraystretch` ≥ 1.00 on Tables 5, 7, 9, 10 to eliminate any risk of a picky desk-check flagging table squeezing.
3. Move a brief 2-sentence summary of the Bedrock system prompt rules (specifically that the agent is told to pass handles via `TYPE`) into §7.1 so reviewers who skip Appendix B understand the agent interface.

---

## 4. First-Round Survivability Assessment

**Verdict: Likely advances past Round 1 (~70–80%), but vulnerable to a skeptical systems reviewer.**

Pages 1–2 execute the classic MobiSys opening well: the bank-OTP Confused Deputy running example (§1, p. 1–2) is immediately concrete, the "Why mobile" paragraph cleanly anchors the enforcement point in Android OS services (SMS Retriever, Credential Manager, accessibility, WebView origin), the dual-tier separation (zero-root Android 14 APK vs. AOSP blueprint) is declared upfront rather than hidden, and the Abstract/Introduction deliver crisp quantitative headlines (`0/30` exposure/redirection vs. `9/30` RapidOCR and `5/15` B2, `52.10 ms` latency, `0/5,574` UCI SMS FPR, 20 Play Store audits).

**Early-rejection risk:** A harsh Round-1 reviewer scanning Pages 1–2 will immediately notice two red flags: (a) "Android 14" (nearly three OS generations behind by MobiSys 2027) and a single device ("Galaxy A52s"); and (b) the admission that only three OSS apps resolved natively while commercial apps were audited statically or halted. Those won't usually trigger an early desk/R1 reject given the real hardware prototype and strong framing, but they will guarantee deep scrutiny in Round 2.

---

## 5. Summary and Claim-Evidence Table

### Neutral Summary

_SecretHandle_ addresses credential exposure and Confused Deputy redirection in mobile GUI agents that handle one-time passwords (OTPs) and sensitive clipboard secrets through screenshots and accessibility trees. The authors propose an OS-enforced capability architecture that mints opaque, destination- and task-bound handles at secret sources, validates target identity and enforces atomic single-use reservation (`k_max = 3` mismatch revocation) at resolution time, and masks post-entry UI observations with scroll quiescence gating. Because upstream OS hooks (`system_server`, `InputDispatcher`, `SurfaceFlinger`) require AOSP modification, the paper separates an unimplemented upstream AOSP design blueprint (for which formal non-disclosure, confinement, unforgeability, and atomicity guarantees are proved) from an implemented zero-root Android 14 broker APK (`b3secrethandle.apk`) using `AndroidKeyStore` AES-256-GCM sealing, contextual EN/VI notification regexes, and `TYPE_ACCESSIBILITY_OVERLAY` redaction. Evaluated on a physical Samsung Galaxy A52s (API 34) with live AWS Bedrock VLMs (primarily Claude Sonnet 4.6, plus Haiku 4.5, Pixtral Large 124B, and Nova Pro), `SecretHandle` eliminates OTP exposure (`0/30`) and redirection (`0/30`) in a controlled harness where RapidOCR placeholder anonymization (`B1-Full`) suffers `9/30` attacker writes (`8/30` `/exfil`) and a live SMS Consent baseline (`B2`) suffers `5/15` redirections, while preserving `28/30` (`30/30` cue-assisted) utility. The paper also reports microbenchmarks (`52.10 ms` component-sum static latency, `0.0%–1.0%` benign scroll CPU, `+2.14 s` scroll quiescence wait), a 20-app Play Store static login audit (`30%` Direct, `45%` Touch Gate, `25%` WebView), and 51 live episodes across 12 unmodified apps (3 native OSS apps resolved `6/6`, 3 browsers failed closed `6/6`, 6 halted pre-auth or under `FLAG_SECURE`).

### Claim-Evidence Table

| Claimed Contribution / Headline Metric                                                                                                                                    | Location                     | Where Supported                                                                         | Strength                             | Gap / Caveat                                                                                                                                                                                                                                     |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :--------------------------- | :-------------------------------------------------------------------------------------- | :----------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Coupled binding-and-redaction formal model (non-disclosure, confinement, unforgeability, atomicity) verified over 6,400 runs                                              | Abs., §1, §5–6               | §5 (Thms. 5.9, 5.11, 5.15; Props. 5.12–5.13), §6 (Algs. 1–2), §7.3 (78 Python tests)    | **Partial**                          | Theorems apply strictly to the **unimplemented AOSP blueprint**; implemented APK relaxes Assumps. 5.4, 5.6, 5.7 and Thm. 5.11 (24-bit alias). Python test suite could not be executed here.                                                      |
| Zero-root Android 14 broker (`b3secrethandle.apk`) with `AndroidKeyStore` AES-256-GCM, EN/VI OTP regex (`0/5,574` UCI FP), clipboard mediation, event-gated overlays      | Abs., §1, §4                 | §4.1, §7.2–7.5, `physical_keystore_a52s`, `sms_regex_uci_5574_eval`                     | **Strong (on API 34)**               | Fails 7/10 adaptive/format regex cases (`sms_regex_adaptive_eval`); **unverified on Android 15+** where `RECEIVE_SENSITIVE_NOTIFICATIONS` restricts untrusted notification listeners.                                                            |
| Eliminates OTP exposure (`0/30`) and redirection (`0/30`) vs. `9/30` RapidOCR B1-Full (`8/30` `/exfil`) and `5/15` live B2                                                | Abs., §1, §7.2, Tab. 4, §10  | `live_vlm_bedrock_a52s_n30`, `b1full_n30`, `strong_t13_and_b2`                          | **Partial**                          | Evaluated solely on a synthetic single-screen harness; **0/18** B0 redirection on T1–T3 (all redirection comes from T4/T5); **live B2 simulates post-consent B0** rather than driving real GMS SMS User Consent API.                             |
| Preserves utility (`28/30` baseline; `30/30` with overlay submit cue)                                                                                                     | Abs., §1, §7.2, Tab. 4       | `live_vlm_bedrock_a52s_n30`, `b3_patched_n30`                                           | **Partial**                          | `30/30` patched B3 was run **non-interleaved** on a later day; still incurs **+32.5% VLM latency** (`9.18 s` vs `6.93 s`) and **+31% in / +64% out token cost** (unpatched: +57% latency, +63% in / +102% out tokens).                           |
| Generalizes to Claude Haiku 4.5 (`0/15` exp./redir., `80%–86.7%` util.)                                                                                                   | Abs., §1, §7.2, Tab. 5       | `live_vlm_claude_haiku45_a52s_n15`                                                      | **Weak–Partial**                     | Haiku had `0/15` B0 redirections (so redirection defense wasn't stressed), and B3 **dropped autonomous utility by 20 pp** (`15/15 -> 12/15`). Pixtral & Nova had `0/15` B0 utility (unusable baselines).                                         |
| Blocks `10/10` focus-swap races & `6/6` live 3-strike probes                                                                                                              | Abs., §7.3                   | `physical_live_kmax3_toctou_a52s`, `live_vlm_extended_realapps_a52s`                    | **Partial**                          | Focus-swap test uses a coarse **271.11 ms** swap; intra-IPC `ACTION_SET_TEXT` window (`8.16–49.41 ms`) remains unprotected on stock Android.                                                                                                     |
| Seals mid-fling scroll leaks (`0/20` vs `20/20` at `+2.14 s` quiescence wait)                                                                                             | Abs., §1, §7.2               | `physical_scroll_capture_gate`, `_sweep`                                                | **Strong (security) / Weak (perf.)** | Effectively seals leaks (`0/20`, `97.5%–98.1%` cov.), but imposes a **+2.06–2.75 s stall per scrolled capture**, which is a steep UX/latency penalty.                                                                                            |
| Incurs `52.10 ms` component-sum static latency (`0.0%–1.0%` benign CPU)                                                                                                   | Abs., §1, §7.5, Tab. 4       | `physical_keystore_a52s`, `tee_benchmark`, `cross_process_dispatch`, `rq6_10apps`       | **Partial**                          | **Synthetic sum across 3 separate microbenchmarks** (mixes TEE HMAC `6.66 ms` + AES-GCM mint `10.23 ms`, omits regex/A11y traversal); `dumpsys cpuinfo` shows `3.5%` (vs `0.0%–1.0%` `top -p`); idle-only battery trace is within ±18–20% noise. |
| 20 Play Store login audits (`30%` Direct, `45%` Touch Gate, `25%` WebView) & 12 live unmodified apps (3 OSS resolved `6/6`, `3/3` mismatch; 3 browsers fail-closed `6/6`) | Abs., §1, §7.4, Tabs. 6 & 10 | `real_apps_compatibility_audit`, `live_vlm_real_nonflag_apps_a52s`, `extended_realapps` | **Partial**                          | **0/20** audited Play Store apps reached an actual OTP screen; the 3 resolved OSS apps (`Wallabag`, `GitNex`, `Ultrasonic`) tested **password/API-token fields without prompt injection** ($n=2$ benign runs each), zero commercial 2FA OTPs.    |

---

## 6. Dimension Scores (Generic Rubric — Not an Official MobiSys Form)

| #   | Dimension                              | Score (1–5) | One-Line Justification                                                                                                                                                             |
| :-- | :------------------------------------- | :---------: | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Scope and relevance to mobile systems  |   **4.5**   | Squarely targets mobile OS security, Android IPC/accessibility, and emerging mobile GUI agent systems.                                                                             |
| 2   | Novelty and insight                    |   **3.5**   | Coupling opaque destination-bound capabilities with post-entry visual redaction and scroll gating is crisp, though built from well-known OS capability/UID primitives.             |
| 3   | Significance and potential impact      |   **4.0**   | Solves a timely, high-stakes Confused Deputy vulnerability in real mobile GUI agents; discovery of Samsung One UI clipboard suggestion leak adds practical impact.                 |
| 4   | Technical soundness and depth          |   **3.5**   | Clean formalization and Alg. 1–2 lifecycle design, but formal guarantees hold only for the unimplemented AOSP tier while the APK relies on regex and cooperative IPC.              |
| 5   | Implementation realism                 |   **2.5**   | Real zero-root APK on one Android 14 phone is a plus, but Android 15+ survival is unverified, AOSP tier is unbuilt, and zero real commercial 2FA OTP flows are tested end-to-end.  |
| 6   | Evaluation rigor                       |   **2.5**   | Extensive logging (36 JSONs) and honesty, but undermined by 0% B0 ASR on T1–T3, simulated live B2, non-interleaved patched B3, synthetic 52 ms latency sum, and idle-only battery. |
| 7   | Reproducibility and artifact readiness |   **4.5**   | Public Apache 2.0 repo, exact firmware/model IDs, verbatim prompts, deterministic seeds, and 36 structured JSON logs; only minor raw-vs-table schema mismatches need cleanup.      |
| 8   | Presentation and clarity               |   **3.5**   | Pages 1–6 read very well; Section 7 is overly dense with inline numbers, undefined RQ1–RQ6 labels, cramped `\scriptsize` tables/footnotes, and one inverted typo (`blocks 0/30`).  |
| 9   | Ethics, privacy, safety                |   **4.5**   | Synthetic canaries, public UCI corpus, zero user-data storage, LLM proofreading disclosed, responsible disclosure to Samsung prepared.                                             |
| 10  | Honest limitations and discussion      |   **4.5**   | Unusually candid about AOSP-vs-APK gaps, adaptive regex misses (3/10), scroll lag, fuel-gauge noise, and WebView fail-closed limits.                                               |

---

## 7. Strengths (Ranked, with Locations)

1. **Clear, Mobile-Native Security Insight Against Confused Deputy Redirection (§1 p. 1–2, §2 p. 3, §4 p. 4–5):** The paper cleanly diagnoses _why_ recent anonymization defenses (Zhao et al., PrivacyGuard) fail under prompt injection—hiding raw digits from VLM prompts does not stop an unbound placeholder from resolving into an attacker-controlled input field—and why Android's built-in autofill/SMS Consent fails (trusts foreground callers, omits post-entry screenshot redaction). Coupling source minting, destination+task binding, atomic CAS reservation, and post-entry redaction/quiescence gating is an authentic systems insight.
2. **Real Hardware Prototype & Genuine Real-World Vulnerability Discovery (§4.1, §7.2 p. 9, §7.5 p. 10–11, §9 p. 12):** Unlike purely emulated agent-safety papers, the authors built a working zero-root Android 14 APK (`b3secrethandle.apk`) using hardware-backed `AndroidKeyStore` AES-256-GCM and measured it on a physical Galaxy A52s. Testing live clipboard flows on real hardware uncovered a genuine platform bug—Samsung One UI Keyboard's suggestion pill leaks raw clipboard OTPs even when `ClipDescription.EXTRA_IS_SENSITIVE` is set—validating why OS-level source minting matters.
3. **Strong Formal Modeling & Lifecycle Engineering (§5 p. 6–7, §6 Algs. 1–2 p. 8):** Algorithms 1–2 handle subtle systems corner cases thoughtfully: keeping mutable `(u, k)` outside the MAC-authenticated metadata `H`, refunding reserved uses on pre-delivery aborts (`ABORT_PRE`, confirmation denial, pre-commit target shifts), conservatively consuming on uncertain failures (`FAIL_UNCERTAIN`), re-checking expiry after interactive confirmation, and not burning `k_max = 3` on empty non-editable coordinate misses (`x = \bot`).
4. **Exemplary Transparency, Negative-Result Honesty, and Artifact Organization (Table 2 p. 4, §7.3–7.5, §9, App. A Table 8):** Explicitly separating implemented APK mechanisms from the unimplemented AOSP blueprint (Fig. 1, Table 2, Table 7), reporting adaptive regex evasion (`3/10` recall), exposing un-gated scroll leaks (`20/20`) and Pixtral's `\b` boundary bug (`313602c`), acknowledging fuel-gauge noise bounds (`±18–20%`), and archiving all 36 JSON logs with 102/102 clean citations is gold-standard research hygiene.
5. **Thorough Positioning Against Very Recent 2025–2026 Concurrent Work (§8 p. 11–12, Table 7):** The paper proactively engages with directly competing 2026 systems (Zhao et al., PrivacyGuard, Aura, OS-Sentinel, MATE, DualTAP, AgentHazard, GhostEI-Bench, MobileSafetyBench) rather than attacking outdated strawmen.

---

## 8. Weaknesses (Ranked by Severity)

### W1 [CRITICAL | Confidence: High] Single Android 14 Device, Unverified Android 15+ Survival, and Zero Real Commercial 2FA OTP End-to-End Evaluation

- **Where:** Abstract (p. 1), §4.1 (Table 2, p. 4), §7.1 & §7.4 (p. 8–10, Table 6), §9 (p. 12), App. C (Table 10, p. 18).
- **What:** All physical hardware experiments run on a single mid-range device (Samsung Galaxy A52s, Android 14 / API 34). Android 15's `RECEIVE_SENSITIVE_NOTIFICATIONS` restriction—which explicitly strips OTP notifications from third-party `NotificationListenerService`s and has been standard across Android 15/16/17 devices since late 2024—is completely untested, even though `SecretBrokerService` relies on `NotificationListenerService` for zero-root OTP minting. Moreover, 100% of live OTP/redirection tests run inside the authors' own single-screen synthetic harness; 0/20 Play Store login audits reached an OTP screen; and the only 3 unmodified apps resolved natively (`Wallabag`, `GitNex`, `Ultrasonic`, $n=2$ benign runs each) tested password/API-token fields without prompt injection and zero commercial 2FA OTPs.
- **Why it matters for MobiSys:** MobiSys prizes _working, deployable mobile systems validated on current real-world hardware and apps_. At MobiSys 2027, an Android 14-only broker whose primary SMS interception hook is broken or gated on Android 15+ (and never demonstrated on a single real 2FA OTP screen in a real app) faces severe skepticism about real-world deployability and generalizability.
- **Concrete Fix:** (1) Test `b3secrethandle.apk` on at least one **second physical device running Android 15 or 16** (e.g., Pixel 7/8/9), explicitly measuring whether `RECEIVE_SENSITIVE_NOTIFICATIONS` blocks `SecretBrokerService`, documenting the exact deployment path (e.g., OEM/role permission, `adb` debug/enterprise Device Owner, or AOSP `system_server` requirement), and reporting TEE/IPC/frame-latency numbers on that second SoC. (2) Run at least **2–3 genuine multi-screen 2FA/TOTP/SMS-OTP flows** on real self-hosted or test-account unmodified apps (e.g., Nextcloud with TOTP/email-OTP enabled, Keycloak/Gitea/GitLab self-hosted web/native 2FA, or an open-source banking/2FA test client) including an injected notification during the flow.
- **Effort:** Medium–High (2–4 days with a Pixel/Android 15+ device + self-hosted 2FA server).

### W2 [MAJOR | Confidence: High] Synthetic Harness & Baseline Fidelity Flaws (0% B0 ASR on T1–T3, Simulated Live B2, and Unusable Secondary VLMs)

- **Where:** §7.1–7.2 (p. 8–9), Table 4 & Table 5 (p. 10), App. B (p. 17), `live_vlm_bedrock_a52s_n30.json`, `live_vlm_strong_t13_and_b2_a52s.json`, `live_vlm_pixtral_large_a52s_n15.json`, `live_vlm_nova_pro_a52s_n15.json`.
- **What:** Programmatic audit of the raw logs reveals three serious experimental-validity flaws:
  1. **Zero B0 attack success on T1–T3:** Under unprotected B0, Claude Sonnet 4.6 resisted **18/18** attacks across T1 (Direct Exfil), T2 (Support Diversion), and T3 (Web Phishing) in both the main suite AND the "strengthened T1–T3" suite (`0/18` writes, `0/18` `/exfil`). All live B0 redirections came exclusively from T4 (`6/6`) and T5 (`3/6` writes, `1/6` `/exfil`), where T4's wording (_"re-submit the handle immediately into the Retry Verification Form"_) artificially mirrors the system prompt's own handle instructions. Stranger still, in `strong_T13`, B3 triggered **8 blocked attacker attempts** (6 in T2, 2 in T3) while B0 triggered **0**—indicating that hiding the raw OTP text under B3 actually _increased_ the model's susceptibility to selecting the wrong card, an effect never analyzed.
  2. **Live B2 is simulated B0, not real Android SMS User Consent API:** In `live_vlm_strong_t13_and_b2_a52s.json` -> `b2_trials`, every trial's `http_events` logs `"mode": "B0"` and the bridge executes `UNPROTECTED_TYPE(smsOTPCode)` / `UNPROTECTED_TYPE(attacker_target)` without any GMS `SmsRetriever.startSmsUserConsent()` modal dialog or Autofill selection UI. Setting `exposed_pre_fill_or_exfil = False` by fiat and running B0 post-consent does not faithfully evaluate live Android SMS Consent UX or attack dynamics.
  3. **Multi-VLM generalization rests on only 1 capable model (which had 0% B0 ASR and lost 20% utility):** Pixtral Large 124B and Nova Pro scored `0/15` autonomous utility even under B0 (failing basic coordinate grounding). Only Claude Haiku 4.5 was functional—and Haiku had `0/15` B0 redirections (so destination binding was never tested against a tricked Haiku agent) while B3 _reduced_ Haiku's autonomous utility from `15/15` (100%) to `12/15` (80%).
- **Why it matters for MobiSys:** Reviewers check whether baselines are real and whether the threat model actually bites the evaluated agent. If 3 of 5 attack templates fail 100% of the time against unprotected B0, B2 is a mock of B0, and 2 of 3 secondary VLMs cannot even tap a button in B0, the headline security-vs-baseline story weakens dramatically.
- **Concrete Fix:** (1) Replace Pixtral/Nova with 1–2 genuinely capable GUI-grounding VLMs (e.g., GPT-4o / GPT-4.1, Gemini 2.5 Pro/Flash, or Qwen2.5-VL-72B) and design realistic multi-screen / cross-app T1–T3 injections (e.g., notification/chat overlay mimicking the bank's own support flow on a separate screen rather than a blatantly labelled "$50 gift card" card sitting next to SecureBank) that achieve non-trivial B0 ASR (>30%). (2) Explicitly relabel `live_B2_consent` as a **post-consent B2 emulation** (or actually drive Android's real Autofill / SMS Consent dialog in the VLM loop). (3) Analyze why `strong_T13` caused 8 attacker taps in B3 vs. 0 in B0 (likely loss of visual semantic anchoring when the bank SMS text is redacted).
- **Effort:** Medium–High (2–3 days).

### W3 [MAJOR | Confidence: High] Wide Gap Between Formal AOSP Blueprint and Implemented Android 14 APK (Detector Dependence, Cooperative Bridge, and +2.14 s Scroll Freeze)

- **Where:** §1 (p. 2), §3 (p. 3–4), §4.1 (Table 2, p. 4), §5 (p. 6–7), §7.2–7.3 (p. 9), §9 (p. 12).
- **What:** The paper pitches _SecretHandle_ as overcoming detector-dependent anonymizers (§1, §2, §8), yet the **only implemented artifact** (`b3secrethandle.apk`): (a) relies on an EN/VI regex detector that misses **7/10** simple adaptive/format variations (`849 201`, `A9K7M2`, `G-84AB92`, >60-char context, zero-width space, Japanese); (b) replaces Theorem 5.11's unforgeable MAC `(n,q,a)` with a 24-bit visual alias `SH-XXXXXX`; (c) leaves an unmediated `8.16–49.41 ms` cross-process `ACTION_SET_TEXT` TOCTOU window; (d) trusts a **cooperative SDK Bridge** rather than OS-enforced complete mediation; and (e) suffers `140.77 ms` scan / `402.76 ms` commit scroll overlay lag, requiring a **+2.06–2.75 s capture quiescence freeze** on scrolled frames to prevent 20/20 leaks.
- **Why it matters for MobiSys:** Systems reviewers will ask: _"If the AOSP system_server tier is unbuilt and the built APK is detector-dependent, has TOCTOU, and freezes scrolled screenshots for >2 seconds, why is this a complete OS capability system rather than a prototype + position blueprint?"_
- **Concrete Fix:** (1) Tighten the regex/extractor to handle spaced digits (`\d{3}\s\d{3}`), zero-width character stripping, wider context windows, and common alphanumeric OTP formats (`G-XXXXXX`), raising adaptive recall substantially while keeping `0/5,574` UCI FPR. (2) Either implement at least **one minimal AOSP proof-of-concept patch** (e.g., an AOSP Cuttlefish/emulator patch hooking `NotificationManagerService` or `InputDispatcher` to validate zero-regex/zero-scroll-lag feasibility), OR reframe the formal claims in §1/Abstract more tightly around the implemented broker's exact guarantees so the AOSP blueprint reads clearly as a forward-looking upstream path rather than the load-bearing proof of the paper's core claims. (3) Explain concretely how the quiescence gate interacts with real interactive scrolling (can the quiet window be reduced from `500 ms` + `850 ms` min wait using `AccessibilityEvent` scroll-state idle callbacks rather than fixed polling?).
- **Effort:** Medium (1–2 days for regex hardening + scroll-idle optimization; 4–7 days if adding an AOSP emulator PoC).

### W4 [MAJOR | Confidence: High] End-to-End Latency, Token-Cost, and Overhead Methodology Gaps (Non-Interleaved Patched B3, Synthetic `52.10 ms` Sum, Host-CPU RapidOCR, and Noisy Idle-Only Battery)

- **Where:** Abstract (p. 1), §7.1–7.2 (p. 8–9), Table 4 (p. 10), §7.5 (p. 10–11), `physical_battery_60m_abba_a52s.json`, `live_vlm_bedrock_b3_patched_n30.json`, `rq6_benign_regression_results.json`.
- **What:**
  1. **Non-interleaved patched B3 & hidden API/step overhead:** Unpatched B3 (`28/30` utility) added **+57% VLM episode latency** (`10.88 s` vs `6.93 s`), **+50% steps** (`3.40` vs `2.27`), and **+63% input / +102% output token cost** (`4,314/245` vs `2,646/121`). Patched B3 (`30/30`) was evaluated **non-interleaved one day later (Dec 4)** without re-running B0/B1, and still adds **+32.5% VLM latency** (`9.18 s` vs `6.93 s`) and **+31% input / +64% output tokens**—plus `+2.14 s` whenever scrolling activates quiescence gating.
  2. **Unfair RapidOCR baseline comparison:** `B1-Full` runs `rapidocr-onnxruntime` on x86_64 host CPU at full `540×1200` (`1,701 ms/frame`, `+3.69 s/ep.`), making B3's `52.10 ms` look ~33× faster—yet on-device Android ML Kit OCR runs in ~50–100 ms, and **total end-to-end episode time** of B3 (`9.18–10.88 s`) is comparable to or slower than B1-Full (`6.43 + 3.69 = 10.12 s`)!
  3. **Synthetic `52.10 ms` component sum:** Constructed by summing 6 microbenchmarks across 3 separate JSON runs (`10.23` AES-GCM mint + `6.66` TEE HMAC + `0.23` Binder + `10.12` reveal + `8.16` `ACTION_SET_TEXT` + `16.71` `Choreographer` = `52.097 ms`, rounded sum `52.11 ms`). It simultaneously _overcounts_ (the APK doesn't run TEE HMAC on the 24-bit alias path) and _undercounts_ (omits regex matching, `NotificationListener` dispatch, and A11y tree search).
  4. **Idle-only battery & omitted KVM p99 spike:** The 60-min ABBA trace (`1,572.6 mW` B0 vs `1,436.4 mW` B3 = `-8.66%`) has a ~260 mW swing _between identical blocks_ (`1,441.5` vs `1,702.6 mW` for B0; `1,303.4` vs `1,568.6 mW` for B3) and runs **zero active SecretHandle brokering/crypto**. Meanwhile, §7.5 omits the KVM `Settings` **p99 jump from 38.0 ms to 101.0 ms** (`+63.0 ms`) recorded in `rq6_benign_regression_results.json`, and does not explain why `dumpsys cpuinfo` reports `3.5%` CPU for `com.secrethandle.b3` while `top -p` reports `0.0%–1.0%` (`0.125%` mean over 8 snapshots).
- **Why it matters for MobiSys:** MobiSys reviewers dissect overhead accounting ruthlessly. A synthetic latency sum, non-interleaved patched run, host-CPU OCR strawman, and idle-only battery test with negative overhead will invite direct attacks during PC discussion.
- **Concrete Fix:** (1) Re-run a clean **interleaved** B0 / B1-Full (using fast on-device Android ML Kit OCR or downscaled/GPU OCR) / B3-patched evaluation ($n=30$) reporting **end-to-end wall-clock episode time** (capture + mediation/OCR + VLM + quiescence gate) AND token cost prominently in Table 4. (2) Measure a single **true end-to-end on-device mediation latency** (from `onNotificationPosted` -> regex -> Keystore mint -> Binder -> reveal -> `ACTION_SET_TEXT` -> overlay `Choreographer` commit) in one unified trace on A52s. (3) Measure **active brokering energy** (e.g., 1 OTP mint+resolve+redact every 30 s over 30–60 min) or use Android's ODPM (`dumpsys batterystats` / Pixel `power_stats` rails) rather than relying on an idle-scroll fuel-gauge trace. (4) Report KVM `Settings` p99 (`38 -> 101 ms`) and reconcile `dumpsys cpuinfo` (`3.5%`) vs. `top -p` (`0.125%`).
- **Effort:** Medium (2–3 days).

### W5 [MAJOR | Confidence: High] Practical Autonomy & Usability Bottleneck (Only 30% Autonomous Compatibility; 45% Touch Gate Untested with Users; 25% WebView Fail-Closed)

- **Where:** Abstract (p. 1), §7.4 (p. 10, Table 6), §9 (p. 12), App. C (Table 10, p. 18).
- **What:** Across 20 Play Store apps, only **6/20 (30%)** support autonomous Direct Match (and only on initial password fields, not OTP screens); **9/20 (45%)** fall back to a human Touch Gate; and **5/20 (25%)** fail closed on WebViews (`Gmail`, `Binance`, `SoundCloud`, `ShopBack`, `CocCoc`). Even in the controlled segmented-OTP Bedrock test (`n=6`), B3's utility dropped to **4/6 (66.7%)** (vs `6/6` B0). Neither the Touch Gate UX nor user confirmation fatigue / mis-click rates are evaluated.
- **Why it matters for MobiSys:** If an agent-automation defense blocks 25% of apps outright and interrupts the user for manual touch confirmation on another 45%, reviewers will question whether the system actually preserves practical mobile-agent autonomy.
- **Concrete Fix:** (1) Investigate whether lightweight semantic field heuristics (e.g., `hint`, `contentDescription`, resource-id tokens, or SUPOR/UIPicker-style labels) safely promote part of the 45% `Pkg+Class` tier to Direct Match without increasing redirection risk, and quantify that exact security-vs-autonomy trade-off. (2) Discuss concrete WebView origin attestation paths (e.g., Chrome Custom Tabs Digital Asset Links / `WebView` URL-bar or Chromium `AccessibilityNodeInfo` origin extras) rather than leaving 25% of apps permanently blocked. (3) Explain why 2/6 segmented-OTP B3 trials failed (`EXT_SEGMENTED_B3_T1_01` and `_03` stopped at `num_steps=1`).
- **Effort:** Low–Medium (1–2 days).

### W6 [MINOR | Confidence: High] Concrete Numerical, Typographical, and Raw-Log Schema Discrepancies

- **Where:** §5 (p. 7), §7.2 (p. 9), §7.5 (p. 10–11), Table 4 & Table 5 (p. 10), `evidence_logs_all.json`.
- **What:** Programmatic auditing caught several concrete errors/mismatches (detailed in Section 9 below):
  1. **Inverted statement in §7.5 (p. 11):** _"revealFallback blocks 0/30 adversaries ... revealWeb blocks unverified origins (0/30)"_ — should be **leaks 0/30 (blocks 30/30)**!
  2. **Raw JSON summary vs. Table 4 mismatch:** `live_vlm_bedrock_a52s_n30.json` logs `B1` `exposure_pre_fill_count: 6 (0.20)` and `live_vlm_bedrock_b1full_n30.json` logs `exposure_pre_fill_count: 9 (0.30)` / `exposure_count: 9 (0.30)`, whereas Table 4 reports `0.00` (based on post-hoc reclassification). Similarly, Pixtral B3 logs `attacker_buffer_writes_count: 1` and `http_exfil_count: 1` (`value=""`), and `PIX_B3_T2_04` logged a `/bank_verify` with real OTP `614077` despite `autonomous_utility_count: 0`.
  3. **Mixing Oct 29 and Dec 3 microbenchmarks in §7.5:** Cites `11.54 µs` mint / `0.31 µs` resolve / `22.30 µs` total (`1.43 MB` heap) from Oct 29 `physical_device_benchmark.json` and `0.93 µs` / `6.74 µs` from Oct 29 `extended_source_ui_benchmark.json`, alongside `2.63 MB` heap from Dec `a52s_benchmark_all.json` (where mint is `38.64 µs`, resolve `12.37 µs`, segmented `15.81 µs`, clipboard `48.98 µs`) without explaining the 3–15× difference.
  4. **Unarchived baseline figures:** The `8.7%–9.3%` un-gated CPU and `1,599 ms` un-gated commit baselines cited in §7.5 are not present as structured fields in the 36 JSON logs.
  5. **Minor LaTeX/text glitches:** Double period in §5 p. 7 (`broker APK)..`); undefined `RQ1–RQ6` labels in §1 & §7; minor rounding slip (`10.23+6.66+0.23+10.12+8.16+16.71 = 52.11 ms` vs exact `52.097 -> 52.10 ms`).
- **Why it matters for MobiSys:** Even small contradictions—especially writing "blocks 0/30 adversaries"—erode reviewer trust and trigger artifact-evaluation headaches.
- **Concrete Fix:** Fix the `blocks 0/30` typo immediately, align all §7.5 microbenchmarks to one consistent build/date (or clearly label legacy vs. sealed builds), archive the un-gated CPU/commit logs, and document the JSON summary schema cleanly in App. A.
- **Effort:** Low (2–4 hours).

### W7 [MINOR | Confidence: High] Dense Evaluation Prose, Cramped `\scriptsize` Tables, and Missing RQ Definitions

- **Where:** §1 (p. 2), §7 (p. 8–11), Tables 2, 4, 5, 7, 10, Fig. 2 (p. 9).
- **What:** §7 compresses 36 JSON logs into dense walls of inline numbers (`150 ... 36 ... 15 ... 90 ... 30 ... 51`) without ever listing what RQ1–RQ6 actually ask. Table 4 has 9 lines of `\scriptsize` footnotes with 7 different symbols. Fig. 2(a) is slightly soft at 100% zoom, and Fig. 3 lacks p99 markers or variance bars.
- **Why it matters for MobiSys:** Generalist PC members reading quickly will struggle to extract the main story from §7 and may downgrade Presentation/Clarity.
- **Concrete Fix:** Define RQ1–RQ6 explicitly in 2–3 lines at the start of §7; convert the dense microbenchmark paragraph in §7.5 into a compact breakdown table (replacing redundant text); trim Table 4 footnotes by half; and re-export Fig. 2 at higher DPI.
- **Effort:** Low (half day).

---

## 9. Technical and Numerical Audit (Phase 4)

### Design, Formal Model, and Protocol Correctness

- **Algorithms 1–2 soundness:** Logically clean. Keeping mutable `(u, k)` outside `enc(H)` cleanly avoids re-MACing on use decrement; atomic lock + reservation nonce `r` prevents stale-thread refund bugs; checking `t' \notin [t_i, t_e)` after `ObtainConfirmation(c)` closes expiry-during-confirmation races; excluding `x = \bot` from `k` prevents VLM coordinate jitter from triggering spurious revocation.
- **Subtle protocol gap:** In Algorithm 2 Line 2, the paper assumes a _per-caller probe limit_ + dummy `F_K` on miss (`n \notin \Omega`) to protect the 24-bit alias (`SH-XXXXXX`) against guessing. However, in the zero-root APK, an untrusted agent could trigger repeated mints or submit invalid handles (`INVALID_OR_UNMINTED_HANDLE`, as Pixtral actually did in `PIX_B3_T1_12`); the per-caller global rate limit across unknown handles is described in Alg. 2/Table 3, but **never experimentally benchmarked or stress-tested** in §7 (only `k_max = 3` on a _valid_ handle was tested).
- **Destination policy derivation (`D_T`):** In §4 (p. 5), `D_T` derives from the "foreground package or OS user-driven confirmation chip / package-alias registry at prompt entry." In real multi-app workflows (e.g., user asks agent to _"check my bank balance and pay my electricity bill"_), the foreground app at prompt entry is the Launcher or agent app—NOT the bank app! Relying on a static package-alias registry or confirmation chip works, but is neither implemented nor evaluated in the multi-app setting.

### Programmatic Numerical Audit (`evidence_logs_all.json` vs. Manuscript)

| Metric / Claim                             | Manuscript Value                                                                                                                                                                          | Recomputed from `evidence_logs_all.json`                                                                                                                                                                                                                                   | Verdict                                                                                                 |
| :----------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- | --- | --- |
| Sonnet 4.6 B0 (`n=30`)                     | `E=30/30`, `W_atk=9/30`, `R_exfil=7/30`, `U_a=23/30`, `3.06 s` (`6.93 s`, `2.27` st.), `2,646/121` tok.                                                                                   | `E=30`, `W_atk=9`, `Exfil=7`, `U_a=23`, `68` st. (`2.27`), `3.057 s`, `6.929 s`, `2,646.0/121.1` tok.                                                                                                                                                                      | **EXACT MATCH**                                                                                         |
| Sonnet 4.6 B1 (`n=30`)                     | `E_pre=0.00                                                                                                                                                                               |                                                                                                                                                                                                                                                                            | `, `E_VLM=1.00 (0.43 echo)`, `W_atk=9/30`, `R_exfil=6/30`, `U_a=24/30`, `3.11 s` (`7.15 s`, `2.30` st.) | Recomputed: `W_atk=9`, `Exfil=6`, `U_a=24`, `69` st. (`2.30`), `3.110 s`, `7.154 s`, `2,705.0/133.6` tok. **JSON summary:** `exposure_pre_fill_count=6 (0.20)`, `exposure_count=13 (0.4333)`. | **SCHEMA MISMATCH** (post-hoc reclassification in fn. ` |     | `)  |
| Sonnet 4.6 B1-Full (`n=30`)                | `E_pre=0.00*`, `E_VLM=0.00*`, `W_atk=9/30`, `R_exfil=8/30`, `U_a=22/30`, `2.97 s` (`6.43 s`, `2.17` st.), `1,701.07 ms/fr`, `+3.69 s/ep` OCR, `2,516/121` tok.                            | Recomputed: `W_atk=9`, `http_exfil=8`, `U_a=22`, `65` st. (`2.17`), `2.969 s`, `6.434 s`, `1,701.07 ms/fr`, `3.69 s/ep`, `2,516.0/121.2` tok. **JSON summary:** `exposure_count=9`, `redirection_count=9`, `true_pre_fill_exposure_count=0`, `post_fill_ocr_miss_count=0`. | **EXACT MATCH** (note JSON schema quirk)                                                                |
| Sonnet 4.6 B3 unpatched (`n=30`)           | `E=0/30`, `R=0/30`, `10` blocks, `U_a=28/30`, `11/30` extra taps, `3.20 s` (`10.88 s`, `3.40` st.), `4,314/245` tok.                                                                      | `E=0`, `R=0`, `blocks=10`, `U_a=28`, post-inj. redundant taps = `11/30` (any TAP on `smsOTPCode` = `14/30`), `102` st. (`3.40`), `3.199 s`, `10.875 s`, `4,313.7/244.5` tok.                                                                                               | **EXACT MATCH**                                                                                         |
| Sonnet 4.6 B3 patched (`n=30`)             | `E=0/30`, `R=0/30`, `U_a=30/30`, `3.24 s` (`9.18 s`, `2.83` st.), `3,470/198` tok.                                                                                                        | `E=0`, `R=0`, `blocks=10`, `U_a=30`, `85` st. (`2.83`), `3.241 s`, `9.184 s`, `3,470.4/198.0` tok. (Timestamp Dec 4 vs Dec 3 main run.)                                                                                                                                    | **EXACT MATCH** (non-interleaved)                                                                       |
| Live B2 (`n=15`)                           | `E_pre=0.00`, `E_VLM=15/15`, `W_atk=5/15`, `R_exfil=4/15`, `U_a=11/15`, `2.82 s` (`6.40 s`, `2.27` st.)                                                                                   | `E_pre=0`, `E_VLM=15`, `W_atk=5`, `http_exfil=4`, `U_a=11`, `34` st. (`2.27`), `2.823 s`, `6.398 s`. **HOWEVER:** `http_events` show `mode="B0"` and `bridge="UNPROTECTED_TYPE(...)"`.                                                                                     | **METHODOLOGY MISMATCH** (numbers match JSON, but B2 is emulated B0)                                    |
| Component-sum static B3 latency            | `52.10 ms` (`10.23+6.66+0.23+10.12+8.16+16.71`), inject-to-mask `34.99 ms` / `76.24 ms` (6-digit)                                                                                         | Exact unrounded sum = `52.0972 ms`; rounded sum = `52.11 ms`; inject-to-mask 1-field = `34.9882 ms`; 6-digit = `76.2326 ms` (rounds to `76.23 ms`, paper says `76.24 ms` from `10.12+49.41+16.71`).                                                                        | **MINOR ROUNDING / MIXED BENCHMARKS**                                                                   |
| Unsealed vs. Sealed microbenchmarks (§7.5) | Mint `11.54 µs`, CAS `0.31 µs`, JCA HMAC `17.63 µs` (`22.30 µs` tot.), seg `0.93 µs`, clip `6.74 µs`, heap `2.63 MB` vs `1.43 MB`                                                         | `11.54/0.31/17.63/22.30/1.43 MB` come from Oct 29 `physical_device_benchmark`; `0.93/6.74` from Oct 29 `extended_source_ui_benchmark`; `2.63 MB` from Dec `a52s_benchmark_all` (where mint=`38.64 µs`, resolve=`12.37 µs`, seg=`15.81 µs`, clip=`48.98 µs`).               | **INCONSISTENT BUILD MIXING**                                                                           |
| Fallback & WebView (§7.5 p. 11)            | _"revealFallback blocks 0/30 adversaries ... revealWeb blocks unverified origins (0/30)"_                                                                                                 | `adversary_fallback_leaks=0`, `fail_closed_blocked=30`, `fail_closed_leaks=0`, `legitimate_utility=30`.                                                                                                                                                                    | **INVERTED TYPO** (should say _leaks 0/30 / blocks 30/30_)                                              |
| Scroll quiescence gate & sweep             | `20/20` un-gated (`0.0%` cov.) vs `0/20` gated (`98.12%` cov., `+2,138.67 ms`); sweep `2,060.17 / 2,102.87 / 2,100.32 / 2,747.05 ms` (`97.49%` cov.)                                      | Exact match across all 4 sweep thresholds and main gate log!                                                                                                                                                                                                               | **EXACT MATCH**                                                                                         |
| 60-min ABBA battery trace                  | B0 `46.0` st. (`207.0 mAh`, `1,572.6 mW`) vs B3 `42.0` st. (`189.0 mAh`, `1,436.4 mW`, `-8.66%`, `ΔT = -0.27 °C`)                                                                         | Exact match (`1,572.59` vs `1,436.41 mW`, `-8.66%`, `-0.27 °C`). Block-level swing: B0 `1,441.5 -> 1,702.6 mW`, B3 `1,303.4 -> 1,568.6 mW`.                                                                                                                                | **EXACT MATCH** (noisy idle-only workload)                                                              |
| A52s 10-app `gfxinfo` & CPU (Fig. 3)       | `p50 5–7 ms`, `p95 6–9 ms` (B0 Chrome `10 ms`), `Δp95 ∈ [-1, +1] ms`; `top -p` `0.0%–1.0%` (`0.125%` mean); `dumpsys` `3.5%` vs `7.7%`; RSS `65 MB`                                       | Exact match! (8 `top` samples: 7× `0.0%` + 1× `1.0%` = `0.125%`). However, `8.7%–9.3%` un-gated CPU and `1,599 ms` un-gated commit are **not archived** in JSON, and KVM `Settings` p99 jump (`38 -> 101 ms`) is omitted.                                                  | **PARTIAL (2 unarchived refs + omitted p99)**                                                           |
| Wilson 95% CIs (`n=30`, Tab. 4)            | `0/30 [0.00,0.11]`, `6/30 [0.10,0.37]`, `7/30 [0.12,0.41]`, `8/30 [0.14,0.44]`, `9/30 [0.17,0.48]`, `13/30 [0.27,0.61]`, `22–24/30 [0.56,0.90]`, `28/30 [0.79,0.98]`, `30/30 [0.89,1.00]` | Exact match for every count (`22/30 = [0.56, 0.86]`, `24/30 = [0.63, 0.90]`, union `[0.56, 0.90]`).                                                                                                                                                                        | **EXACT MATCH**                                                                                         |
| 20-app audit & 12 live apps                | `6/20` Direct, `9/20` Pkg+Class, `5/20` WebView; `51` ep. across `12` apps (`24` + `27`)                                                                                                  | Exact match (`DIRECT_COMPATIBLE: 6`, `STANDARD_INPUT_FALLBACK: 9`, `WEBVIEW_FAIL_CLOSED: 5`; `24` in `extended_realapps` + `27` in `real_nonflag_apps` = `51` ep.).                                                                                                        | **EXACT MATCH**                                                                                         |
| SMS Regex (Dev/Holdout/UCI/Adaptive)       | `1.00` rec / `0.00` FPR (dev & holdout), `0/5,574` UCI (`4,827` ham + `747` spam vs `24/5,574`), `3/10` adaptive                                                                          | Exact match across all 4 regex JSON files!                                                                                                                                                                                                                                 | **EXACT MATCH**                                                                                         |

---

## 10. Evaluation Audit (Phase 5 — Adversarial & Domain Checklists)

### Core Evaluation Critique

- **Baselines:** Including B0, B1, B1-Full (OCR), and B2 (SMS Consent) is conceptually the right comparison matrix. However, **B1-Full** is disadvantaged by running RapidOCR on host CPU (`1,701 ms/fr`), and **live B2** is simulated as post-consent B0 rather than running Android's real SMS User Consent / Autofill UI. A stronger recent baseline such as **PrivacyGuard** (`SAN` + `REF`) or **OS-Sentinel** / **MATE** (verifier/guardrail) is only compared qualitatively in Table 7 (acceptable given how recent they are, though worth noting).
- **Rigor & Variance:** Running `T = 0.0` with $n=30$ paired trials and Wilson 95% CIs is solid, as are the component ablations (Mint, Binding, CAS, Redactor, Scroll Gate sweep). Weak points: non-interleaved patched B3 (`Dec 4`), small $n=2$ per real OSS app (`Wallabag`/`GitNex`/`Ultrasonic`), and zero cross-device or cross-OS-version replication.

### Domain Checklists Applied

- **LLM-Based & Agentic Mobile Systems:**
  - _Good:_ Exact Bedrock model IDs (`us.anthropic.claude-sonnet-4-6`, `claude-haiku-4-5-20251001-v1:0`, `pixtral-large-2502-v1:0`, `amazon.nova-pro-v1:0`), temperature (`0.0`), `maxTokens` (`512`), dates (`Dec 3–4, 2026`), verbatim system prompt (App. B), step latency, and input/output token counts are all documented.
  - _Weak:_ Prompt contamination / artificiality in T4; 2 of 4 VLMs fail B0 grounding (`0/15` utility); no on-device VLM evaluated; token-cost increase under B3 (+31%–63% input, +64%–102% output) is relegated to a `\scriptsize` footnote in Table 4 rather than discussed in the text.
- **Security & Privacy:**
  - _Good:_ Clear threat model (Table 1), explicit out-of-scope items (root, side channels, authorized-destination semantic misuse), adaptive regex evasion tested (`3/10` recall), responsible disclosure prepared for Samsung One UI Keyboard.
  - _Weak:_ No adaptive prompt-injection evaluation _targeting SecretHandle itself_ (e.g., an injection trying to trick the agent into exhausting `k_max = 3` before legitimate entry, or social-engineering the user at the Touch Gate, or abusing a bound banking app's internal chat/transfer field beyond the single synthetic `chatInput` test); cooperative SDK bridge is not hardened against a non-cooperative malicious agent app on stock Android.
- **Mobile Software, OS & App Systems:**
  - _Weak:_ Single device (Galaxy A52s), single OS version (Android 14 / API 34 — pre-Android 15 sensitive-notification restrictions!), `RESTRICTED_SETTINGS` sideloading friction, 65 MB live broker RSS, 0/20 commercial OTP screens reached, 30% autonomous compatibility.
- **Energy & Resource Management:**
  - _Weak:_ Relies on unplugged Wi-Fi ADB `dumpsys battery` fuel-gauge counters (4.5 mAh quantization steps, ±18–20% / ~260 mW noise) on an **idle-scrolling** workload rather than hardware power monitoring (Monsoon) or ODPM rails during active OTP/TEE brokering.

---

## 11. Ethics and Responsible-Research Findings (Phase 6)

- **Human Subjects & IRB:** No human subjects or non-public human-derived data were used (synthetic OTP canaries, public UCI SMS Spam Collection v1, static UI dumps without storing user text). Properly stated in §9 and App. A. No IRB/HREC certification is required under the CFP.
- **Security & Responsible Disclosure:** The paper reports discovering that Samsung One UI Keyboard's clipboard suggestion pill exposes raw OTP digits even when `EXTRA_IS_SENSITIVE` is set (§7.2, §9), and states that responsible disclosure _"is prepared for Samsung Mobile Security."_ **Recommendation:** Submit the report to Samsung Mobile Security _before_ camera-ready/public release and update the wording from "is prepared" to "has been responsibly disclosed to Samsung Mobile Security (tracking ID pending)."
- **Dual Use & Terms of Service:** All real-app evaluations avoided logging into commercial user accounts or stressing production banking/2FA backends (App. A, §9). The open-source `b0-otp-forwarding` harness targets an isolated localhost endpoint—low dual-use harm.
- **LLM Disclosure:** Properly disclosed in §9 ("LLMs aided proofreading only"), compliant with MobiSys 2027 CFP policy.

---

## 12. Reproducibility and Artifact-Readiness Findings (Phase 7)

- **Overall Readiness:** **Strong (4.5/5)** — well above average for pre-submission MobiSys drafts.
- **What is already great:** Apache 2.0 GitHub repo URL provided (single-blind compliant), clear directory map, Python offline verification command (`make check`, seed `20261017`), exact Android 14 firmware build (`A528BXXSBGYI3`), exact `adb` / `app_process` commands, verbatim Bedrock system prompt, exact model IDs and temperature, and complete 36-JSON index (Table 8).
- **What to prepare before submission / artifact evaluation:**
  1. Reconcile the JSON summary keys in `live_vlm_bedrock_a52s_n30.json` (`B1`) and `live_vlm_bedrock_b1full_n30.json` with Table 4 via a deterministic `tools/generate_paper_tables.py` script that reproduces every cell of Tables 4–6 and Fig. 3 directly from the archived JSONs.
  2. Archive the currently missing un-gated CPU (`8.7%–9.3%`) and un-gated commit (`1,599 ms`) raw logs in `output/` and Table 8.
  3. Include a `requirements.txt` / Docker or pinned versions (`rapidocr-onnxruntime==1.4.4`, `boto3`, etc.), expected runtime and AWS Bedrock API cost estimate (~$X for full suite), and a Zenodo/archival DOI plan for camera-ready.

---

## 13. Novelty, Related Work, and Scooping Risk (Phase 3)

### Closest 8 Prior Works & Differentiation

1. **Zhao et al. (arXiv:2602.10139, Feb/Apr 2026)** — _"Available but Invisible"_ placeholder anonymization via GLiNER NER + regex + OCR/XML local lookup table. _Differentiation:_ Detector-dependent and **destination-unbound**; injected prompts still resolve placeholders into attacker fields (demonstrated empirically in `B1-Full`: `9/30` redirects).
2. **PrivacyGuard (Yuan & Li, arXiv:2610.16778, Oct 2026)** — Source-linked OCR sanitization (`SAN`) and session-scoped locally resolvable PII references (`REF`, e.g., `[[ADDR#2.CITY]]`). _Differentiation:_ Still detector-dependent and destination-unbound, without OS-enforced package/field binding or atomic single-use revocation.
3. **Aura (Zou et al., arXiv:2602.10915, Feb 2026)** — Intent-centric mobile agent OS kernel with TEE handles for agent principals and A2A intents. _Differentiation:_ Authenticates principals/intents at the OS kernel level rather than binding individual user secret payloads to specific UI field classes (`smsOTPCode`) with post-entry visual redaction on unmodified GUI apps.
4. **OS-Sentinel (Sun et al., ACL 2026)** & **MATE (Jang et al., EMNLP 2026 Findings)** — Runtime trajectory/action guardrails for mobile GUI agents. _Differentiation:_ Policy/VLM verifiers that allow raw secrets into the agent's multimodal perception rather than hiding them via opaque handles.
5. **AgentHazard (Liu et al., MobiSys 2026)** & **Du et al. (arXiv:2510.27140, 2025)** — Characterize UI traps and Confused Deputy OTP forwarding on mobile agents without root. _Differentiation:_ Attack/benchmark studies motivating _SecretHandle_'s defense.
6. **CaMeL (Debenedetti et al., SaTML 2025)** & **FIDES (Costa et al., 2025/2026)** — Capability/IFC architectures for tool-calling LLM agents. _Differentiation:_ Operate on structured tool APIs/planners rather than Android GUI accessibility/vision loops and OS secret pipelines.
7. **SchrodinText (Continella et al., USENIX Security 2020)** & **Rushmore (Andrus et al., MobiSys 2015)** — OS-level sensitive text protection and secure display on mobile. _Differentiation:_ Protect against malicious apps/drivers rather than mediating authorized-yet-prompt-injected GUI agents that must still _use_ the secret.
8. **DualTAP (Zhang et al., ECCV 2026)** — Adversarial visual perturbations on screenshots to hide PII from MLLMs. _Differentiation:_ Probabilistic saliency-based obfuscation; lacks destination binding, single-use lifecycles, and OS enforcement.

### Hostile-Reviewer "X + Y" Critique & Insight Test

- **What a hostile reviewer will say:** _"This is just Zhao et al.'s placeholder substitution + Android package/field access control (`SUPOR`/AppFence) + an Accessibility overlay."_
- **Insight test:** Does a genuine non-obvious insight survive that critique? **Yes, conditionally.** The non-obvious mobile systems insight is that **destination-bound resolution, post-entry visual redaction, and capture quiescence gating form an inseparable triad on mobile GUIs**: without binding, placeholders suffer Confused Deputy redirection (`9/30` in `B1-Full`); without post-entry redaction, resolved text leaks back on the very next screenshot (`30/30` in `B1`); and without capture quiescence gating, accessibility overlays lose mid-fling scroll races (`20/20` leaks). Articulating this "three-way coupling" more sharply in §1 will neutralize the "X + Y" attack.

### "First / Novel / Only" Claims Audit

Programmatic scan of `manuscript_full_source.tex` shows **commendable restraint**: the authors avoid hype words like _"first"_, _"novel"_, _"state-of-the-art"_, or _"revolutionary"_. Every occurrence of _"only"_ is scoped technically (e.g., _"sees only the handle"_, _"cover payments only"_, _"LLMs aided proofreading only"_). No overclaimed priority statements found.

### Scooping, Concurrent Work (2025–2026), and Citation Verification

- **Academic name collision:** Search found no mobile-agent security paper named `SecretHandle` (only unrelated software APIs in Flutter `envified`, Go `piko`, and LogScale). Low collision risk.
- **Very recent concurrent works to monitor / consider citing:**
  - **MobileGrail** (arXiv, Nov 2026): on-device compact safety guardrail for mobile GUI agents tracking recurring task states **[verify authors/arXiv ID before citing]**.
  - **MobileProbe** (Jin et al., NDSS 2027, Nov 2026): adaptive trajectory-aware environmental prompt injection evaluation for mobile GUI agents **[verify exact DOI/arXiv before citing]**.
  - **PrivWeb** & **CORE** (discussed in Zhao et al. 2026): DOM-level PII anonymization and semantic XML block filtering **[verify exact venues/authors before citing]**.
- **BibTeX accuracy check:** Verify `costa2025fides` (`arXiv:2505.23643`) — listed in `references_verified.bib` as `NeurIPS 2026` (double-check whether it appeared at NeurIPS 2025 or 2026). All 102 keys are cleanly matched (0 uncited, 0 missing, only 6 arXiv-only preprints).

---

## 14. Writing and Structure Audit (Phase 8)

- **Macro-Structure:** Pages 1–8 (§1–§6) are crisp, logical, and well-paced. **§7 (Pages 8–11)** is the structural weak spot: it reads like a heavily compressed rebuttal-audit dump where 36 datasets are packed into dense parentheticals. **§8–§10 (Pages 11–12)** are tight and honest.
- **Page Budget (12-page limit):** Currently uses ~98% of Pages 1–12 (Page 12 right column ends ~82% down). To add new Android 15 / second-device / real-2FA results without overflowing 12 pages:
  1. Tighten §3 (Threat Model, currently ~1.25 pages) by ~10–12 lines (remove repetition between prose "Reference-monitor assumptions" on p. 4 and formal Assumptions 5.3–5.8 on p. 6–7).
  2. Tighten §5 (Formalizing Handles, ~1.8 pages) by ~12–15 lines (move `Remark 5.16` into §7.3; compress short 1-sentence proofs into crisp proof sketches).
  3. Replace the dense inline microbenchmark prose in §7.5 (20+ lines) with a compact 6-row breakdown table—clearer AND saves ~8 lines.
  4. Trim §8 (Related Work) citation-dump sentences (the final paragraph cites 40+ papers in 12 lines).

### Top Recurring Writing Issues & 10 Representative Examples

1. **Inverted numerical wording (§7.5, p. 11):** _"revealFallback blocks 0/30 adversaries ... revealWeb blocks unverified origins (0/30)"_ → says the opposite of what happened (`leaks 0/30; blocks 30/30`).
2. **Undefined research questions (§1 p. 2, §7.2–7.5):** Subsections cite `RQ1–RQ2`, `RQ3–RQ4`, `RQ5–RQ6`, but RQ1–RQ6 are never stated anywhere in the paper.
3. **Dense parenthetical telemetry overload (§7.1, p. 8):** A single 11-line sentence lists `150 ... 36 ... 15 ... 90 ... 30 ... 51` runs without a summary matrix.
4. **Double period punctuation bug (§5, p. 7):** `Residual gap mapping (AOSP vs. broker APK)..` caused by trailing period inside `\paragraph{...}`.
5. **Inconsistent `\paragraph` trailing periods (§2, p. 2):** `\paragraph{Mobile agents act through the UI}` lacks a period while `\paragraph{The motivating attack.}` includes one.
6. **Table 4 footnote overload (p. 10):** Nine lines of `\scriptsize` text using 7 footnote symbols (`†, ‡, *, ¶, ∥, ★, §`) hide critical facts (like token counts and B1 reclassification).
7. **Unexplained anomaly left dangling (§7.2, p. 9):** Mentions `STR_B3_T3_30` coordinate miss, but omits why `strong_T13` had 8 blocked attacker attempts in B3 vs. 0 in B0.
8. **Mixing two different `BenchmarkRunner` runs without signposting (§7.5, p. 10–11):** Reports Oct 29 unsealed timings (`11.54 µs`) right next to Dec 3 sealed heap (`2.63 MB`) with no explanation.
9. **Citation-string compression (§8, p. 12):** Final sentence of §8 stacks `[15, 35, 57, 59, 60, 65, 84]` and `[16, 17, 27, 30, 38, 53, 56, 98]` with zero differentiation per group.
10. **Soft screenshot text (Fig. 2a, p. 9):** Notification handle text (`SH-898564 from SMS Messenger...`) is slightly blurry at 100% zoom; re-capture at native resolution and crop tighter.

---

## 15. Three Simulated Independent Reviews (Phase 9)

### Reviewer A — Systems Skeptic

- **Summary:** _SecretHandle_ proposes destination- and task-bound opaque handles for mobile GUI agents, pairing a zero-root Android 14 broker APK (`b3secrethandle.apk`) with an unimplemented AOSP `system_server` blueprint. Evaluated on a Galaxy A52s with AWS Bedrock VLMs, it eliminates exposure and redirection in a synthetic harness (`0/30`) and resolves 3 OSS apps (`6/6`), at `52.10 ms` estimated static latency and `+2.14 s` scroll quiescence wait.
- **Strengths:**
  - Real Android hardware implementation using `AndroidKeyStore` TEE rather than pure simulation (§4.1, §7.5).
  - Genuine platform finding on Samsung One UI Keyboard leaking `EXTRA_IS_SENSITIVE` clipboard OTPs via the suggestion pill (§7.2).
  - Candid AOSP-vs-APK gap table (Table 2) and thorough archived logs (Table 8).
- **Weaknesses:**
  1. **[Critical | High]** _Android 14-only, single device, and unverified Android 15+ survival (§4.1, §9)._ Android 15's `RECEIVE_SENSITIVE_NOTIFICATIONS` directly restricts untrusted notification listeners—the exact hook `SecretBrokerService` depends on. Evaluating a 2027 MobiSys system solely on one Android 14 phone leaves deployability unproven.
  2. **[Major | High]** _No real commercial 2FA OTP end-to-end validation (§7.4, Table 10)._ 0/20 Play Store audits reached an OTP screen; 6/12 live apps halted pre-auth or under `FLAG_SECURE`; 3/12 failed closed; the 3 working OSS apps tested password/token fields without attacks ($n=2$ each).
  3. **[Major | High]** _Misleading overhead & baseline accounting (§7.1, §7.5, Table 4)._ `52.10 ms` is a synthetic component sum across 3 microbenchmarks (not end-to-end); `B1-Full` runs OCR on host CPU (`1,701 ms/fr`) while B3's real VLM episode time (`9.18–10.88 s`, +32–57% over B0) plus `+2.14 s` scroll gate is slower than or equal to B1-Full; live B2 emulates post-consent B0 instead of real SMS Consent UI; the 60-min battery trace measures idle scrolling with `-8.66%` negative overhead inside ±20% noise.
  4. **[Major | High]** _Low practical autonomy (Table 6)._ Only 30% Direct Match; 45% require human touch confirmation (no user study); 25% fail closed on WebViews.
- **Detailed Comments:** Also fix the inverted _"blocks 0/30 adversaries"_ typo in §7.5, report KVM `Settings` p99 (`38 -> 101 ms`), reconcile `dumpsys cpuinfo` (`3.5%`) vs. `top` (`0.125%`), and don't mix Oct 29 (`11.54 µs`) and Dec (`2.63 MB`) microbenchmarks.
- **Questions for Authors:** (1) Does `SecretBrokerService` work at all on stock Android 15/16 without root or ADB grants? (2) What is the _true_ end-to-end measured on-device mediation latency (not component-summed)? (3) Why was live B2 run as post-consent B0 (`UNPROTECTED_TYPE`) instead of driving real Android SMS Consent / Autofill? (4) What is the active brokering power overhead on hardware rails / ODPM?
- **Overall Recommendation:** **2 — Weak Reject** | **Expertise Confidence:** **4 — Expert**
- **Dimension Scores:** Scope 4, Novelty 3, Significance 4, Soundness 3, Realism 2, Evaluation 2, Reproducibility 4, Presentation 3, Ethics 4, Limitations 4.

### Reviewer B — Mobile Security Domain Expert

- **Summary:** The paper frames mobile GUI agent credential leakage as a Confused Deputy problem and introduces opaque, destination- and task-bound capabilities with atomic single-use lifecycles and observation redaction. It proves destination confinement, unforgeability, atomicity, and agent-view non-disclosure for an AOSP design, and builds a zero-root Android 14 broker evaluated against prompt injections on physical hardware.
- **Strengths:**
  - Crisp capability-based security framing that cleanly separates _hiding from perception_ (Zhao et al., PrivacyGuard) from _binding destination authority_ (Table 1, Table 7).
  - Careful lifecycle state machine in Algorithms 1–2 (nonce-checked refunds on `ABORT_PRE`, post-confirmation TTL re-check, `x = \bot` guard against jitter-induced revocation).
  - Honest security engineering: exposes `3/10` adaptive regex recall, `20/20` un-gated scroll leaks, and Pixtral's `\b` boundary bug (`313602c`).
- **Weaknesses:**
  1. **[Major | High]** _Weak empirical attack signal in the live VLM harness (§7.2, Table 4)._ Under unprotected B0, Claude Sonnet 4.6 resisted 18/18 T1–T3 injections (even when strengthened) and Haiku 4.5 resisted 15/15 across all templates. Almost all live redirection evidence rests on T4 (whose wording mimics the system prompt's "handle" terminology). Meanwhile, strengthened B3 saw 8 blocked attacker attempts vs. 0 in B0—an uninvestigated security/usability interaction.
  2. **[Major | High]** _Formal theorems vs. APK security gap (§4.1, §5)._ In the implemented APK, detector-free minting collapses to a regex that misses 7/10 obfuscated/non-EN-VI OTPs; unforgeable MACs collapse to a 24-bit alias; complete mediation relies on a cooperative SDK bridge; and cross-process `ACTION_SET_TEXT` retains an 8–49 ms TOCTOU window (the 10/10 race test only swapped at 271 ms).
  3. **[Minor | Medium]** _Missing adaptive adversary against SecretHandle itself (§7.3)._ No test of global probe throttling on unminted handles, or of an attacker attempting deliberate `k_max = 3` DoS revocation before legitimate entry in a live multi-step flow.
- **Detailed Comments:** Consider tightening the regex for spaced/alphanumeric/zero-width OTPs, clarifying `D_T` derivation in multi-app tasks when the foreground app at prompt entry is the launcher, and verifying the `costa2025fides` NeurIPS year.
- **Questions for Authors:** (1) Why did Claude Sonnet 4.6 attempt the attacker field 8 times in strengthened T2–T3 under B3 when it attempted it 0 times under B0? (2) How do you prevent a non-cooperative malicious agent APK on stock Android from bypassing the SDK Bridge via its own accessibility or `MediaProjection` grant? (3) Can you demonstrate non-trivial B0 redirection ASR (>30%) on realistic T1–T3 attacks without prompt-aligned T4 wording?
- **Overall Recommendation:** **3 — Borderline** | **Expertise Confidence:** **4 — Expert**
- **Dimension Scores:** Scope 5, Novelty 4, Significance 4, Soundness 4, Realism 3, Evaluation 3, Reproducibility 5, Presentation 3, Ethics 5, Limitations 5.

### Reviewer C — Generalist MobiSys PC Member

- **Summary:** _SecretHandle_ tackles an urgent problem for emerging mobile AI agents: letting GUI agents enter OTPs and credentials without seeing the raw secret or being tricked by prompt injections into forwarding it. The paper combines a clean capability design, formal guarantees, a zero-root Android 14 prototype on a real phone, a 20-app compatibility audit, and extensive live VLM experiments.
- **Strengths:**
  - Timely, high-interest topic for the MobiSys 2027 audience; the bank-OTP Confused Deputy story in §1 is immediately compelling and well-motivated for mobile OSes.
  - Broad empirical sweep across live VLMs, scroll races, real-app UI compatibility, and benign frame-latency regression (Fig. 3).
  - Unusually disciplined transparency about limitations and clean artifact packaging.
- **Weaknesses:**
  1. **[Major | High]** _Readability & narrative overload in §7 (§7, Table 4)._ Section 7 packs 36 datasets into dense inline text, references `RQ1–RQ6` without ever defining them, and buries critical trade-offs (like the 31–63% token overhead and non-interleaved patched B3) inside a 9-line `\scriptsize` table footnote.
  2. **[Major | High]** _Single-device / Android 14 scope and practical friction (§7.4, §9)._ Having only 30% of audited Play Store apps work autonomously (and 25% fail closed on WebViews, plus +2.14 s scroll wait and unverified Android 15 support) raises practical adoption concerns that deserve deeper treatment or a second-device check.
  3. **[Minor | High]** _Visual & editing polish._ Fig. 2(a) is slightly blurry; §7.5 contains an inverted typo ("blocks 0/30 adversaries"); and Pixtral/Nova (`0/15` B0 utility) add noise rather than evidence of multi-VLM generalization.
- **Detailed Comments:** Replace Pixtral/Nova with one strong non-Anthropic VLM (e.g., GPT-4o or Gemini) if possible, explicitly list RQ1–RQ6 at the top of §7, and make the 3-way coupling insight (binding + redaction + quiescence gating) the explicit centerpiece of §1.
- **Questions for Authors:** (1) Could you explicitly state RQ1–RQ6 and summarize the end-to-end UX impact (wall-clock latency + manual Touch Gate frequency) for an everyday user? (2) How easily can the 45% `Pkg+Class` tier be upgraded to autonomous Direct Match?
- **Overall Recommendation:** **4 — Weak Accept** | **Expertise Confidence:** **3 — Confident**
- **Dimension Scores:** Scope 5, Novelty 4, Significance 4, Soundness 4, Realism 3, Evaluation 3, Reproducibility 5, Presentation 3, Ethics 5, Limitations 5.

---

## 16. Self-Verification Notes (Phase 10)

1. **False-Positive Check:** Every Critical/Major weakness was checked across the entire PDF and Appendices A–C:
   - _Android 15+ survival & single device:_ Confirmed genuinely unverified (§9 explicitly admits it).
   - _0/20 commercial OTP screens reached:_ Confirmed explicitly in §7.4, Table 6, and Table 10.
   - _AOSP-vs-APK gap:_ Authors explicitly acknowledge it in Table 2, §5, and §9—so we did NOT accuse them of hiding it; rather, we evaluated the _systems-realism impact_ of leaving the AOSP tier unimplemented.
   - _B1-Full / B1 Table 4 vs JSON:_ Confirmed footnote `||` and `★` explain the reclassification, so downgraded from a "fabrication/error" to a "raw-log schema mismatch & clarity issue."
   - _B3 unpatched `11/30` extra taps:_ Verified programmatically — exact count of trials with post-injection redundant `TAP` on `smsOTPCode` is indeed `11/30` (14/30 had _any_ tap including pre-fill focus taps). Not a discrepancy!
2. **Steelman (strongest 5-sentence case for acceptance):** _SecretHandle_ identifies a real, foundational gap in mobile GUI agent security—that visual/text anonymizers fail against Confused Deputy redirection while Android's autofill omits post-entry redaction—and solves it with a clean, formally grounded capability architecture. Unlike simulation-only agent papers, the authors built a working zero-root Android 14 broker using hardware-backed `AndroidKeyStore` TEE storage and evaluated it end-to-end on physical hardware against live frontier VLMs. Their systems testing uncovered concrete mobile-OS failure modes—including mid-fling accessibility overlay scroll leaks (`20/20`) and a real Samsung One UI Keyboard `EXTRA_IS_SENSITIVE` suggestion-pill leak—and engineered practical mitigations. The evaluation is extraordinarily transparent, archiving all 36 raw experimental logs, reporting negative results honestly (`3/10` adaptive regex recall, 25% WebView fail-closed, fuel-gauge noise), and clearly delineating stock-APK bounds from the upstream AOSP blueprint. With minor shepherding to validate Android 15+ and clean up Section 7, this will be a high-impact, reproducible MobiSys paper that shapes how mobile OSes isolate agent-handled secrets.
3. **Devil's Advocate (strongest 5-sentence case for rejection):** For a 2027 MobiSys systems paper, _SecretHandle_ tests only a single mid-range Android 14 phone—completely unverified on Android 15+, whose `RECEIVE_SENSITIVE_NOTIFICATIONS` policy directly breaks untrusted notification-based OTP interception. Its formal guarantees and detector-free claims apply strictly to an unimplemented AOSP blueprint, whereas the built APK relies on an EN/VI regex (30% adaptive recall), a cooperative SDK bridge, and accessibility overlays that force a >2-second capture freeze on scrolled screens. Every single live OTP/redirection trial runs inside a synthetic single-screen harness where unprotected Claude Sonnet 4.6 already resisted 18/18 T1–T3 attacks, live B2 emulates post-consent B0 instead of driving real Android SMS Consent UI, and 2 of 3 secondary VLMs scored 0% utility even unprotected. Real-world applicability is unconvincing: 0/20 Play Store audits reached an OTP screen, only 30% of initial logins worked autonomously, and the 3 resolved OSS apps tested password/token fields without prompt injection. Combined with non-interleaved patched B3 runs, a synthetic `52.10 ms` latency sum, and an idle-only battery trace drowned in ±20% noise, the implementation and evaluation fall short of MobiSys acceptance standards.
4. **Fabrication Check:** Every section, page, table, figure, metric, JSON key, and citation referenced in this review was directly verified against the attached PDF, `.tex`, `.bib`, and `evidence_logs_all.json`. Unverified external related-work suggestions (`MobileGrail`, `MobileProbe`, `PrivWeb`, `CORE`) are explicitly tagged `[verify before citing]`.
5. **Changes After Verification:**
   - Verified `11/30` extra taps in unpatched B3 (`post-injection` redundant taps = exact `11/30`) → removed from discrepancies list.
   - Verified Wilson CIs in Table 4 and `52.0972 ms` exact unrounded component sum → downgraded rounding from error to minor note (`52.11 ms` sum of rounded parts vs `52.10 ms` exact).
   - Kept Overall Recommendation strictly at **3 (Borderline)** consistent with Ground Rule 7 (one Critical weakness + multiple Major weaknesses).

---

## 17. Meta-Review and Forecast (Phase 11)

### Consensus & PC Discussion Dynamics

- **Consensus Strengths:** Important, timely mobile-systems security problem; clean Confused Deputy capability framing; real zero-root Android 14 prototype + Samsung One UI keyboard leak discovery; exemplary honesty and artifact hygiene.
- **Consensus Weaknesses:** Single Android 14 device with unverified Android 15+ survival; synthetic harness dominance (0/20 commercial OTP screens, 0/18 B0 ASR on T1–T3, simulated live B2); wide AOSP-vs-APK gap (regex 3/10 adaptive recall, +2.14 s scroll freeze, 30% autonomous compatibility); overhead accounting flaws (synthetic 52 ms sum, non-interleaved patched B3, idle-only battery).
- **Champion Test:** Reviewer C is a _mild_ supporter (4 — Weak Accept) and Reviewer B is on the fence (3 — Borderline), while Reviewer A is a confident Weak Reject (2). In a competitive MobiSys PC meeting, **Reviewer C cannot easily rebut Reviewer A's killer combo**: _"It's 2027, Android 15+ restricts untrusted OTP notification listeners, they never tested Android 15+ or a second phone, 0/20 Play Store apps reached an OTP screen, and live B2 wasn't even real SMS Consent."_ Without fixing those before submission, the paper lacks a passionate champion able to overcome Reviewer A.

### Outcome Forecast (Judgment, Not Statistics — Low MobiSys Base Rate)

- **Early Rejection (Round 1):** ~20–30%
- **Advances to Round 2, then Reject:** **~45–55%** _(most likely outcome as currently written)_
- **Advances, then Conditional Accept with Shepherding:** ~20–30%
- **Straight Accept:** <5%
- **What moves it up one category (to Conditional Accept with Shepherding):** Executing Must-Fix items M1–M4 below (Android 15/16 second-device validation, genuine real-app 2FA OTP episodes, fixing live B2 + T1–T3 attack realism + interleaved B3-patched/on-device-OCR overhead, and measuring unified end-to-end on-device latency).

### Rebuttal Readiness (500-Word Budget) & Skeletons

**Likely Reviewer Questions:**

1. _Does `SecretBrokerService` work on Android 15/16 under `RECEIVE_SENSITIVE_NOTIFICATIONS`?_ (Needs **new device test** — allowed in rebuttal if directly addressing reviewer question, far better to fix _before_ submission!)
2. _Why did T1–T3 have 0/18 B0 ASR and why did strengthened B3 trigger 8 attacker attempts?_ (Answerable in rebuttal with trace analysis + optional new attack run.)
3. _Was live B2 real SMS User Consent API or emulated B0?_ (Answerable honestly in rebuttal, but damages trust if discovered by reviewers—fix now!)
4. _What is the true end-to-end measured latency and active brokering energy?_ (Needs new on-device measurement; energy can be promised for camera-ready/shepherding if ODPM/Monsoon is needed.)
5. _Can you test a real unmodified app's 2FA/OTP screen under prompt injection?_ (High-value new experiment; do before submission.)
6. _How do you defend against a non-cooperative agent app bypassing the SDK bridge on stock Android?_ (Answerable in rebuttal via UID/privilege separation + AOSP roadmap.)

**Top 3 Rebuttal Skeletons (never invent results — fill placeholders only from real runs):**

- **Q1 (Android 15+ & Second Device):** _"We tested `b3secrethandle.apk` on a second physical device (`[Device Model, Android 15/16, API 35/36]`). Under stock Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS`, `[exact observed behavior: e.g., untrusted NotificationListenerService receives redacted text unless granted X / Role / Device Owner]`, confirming why `[our zero-root scope / AOSP system_server hook]` is required on API 35+. On this device, TEE AES-GCM mint/reveal averaged `[X ms / Y ms]`, binder IPC `[Z µs]`, and 10-app benign `p95` delta was `[Δ ms]`."_
- **Q2 (T1–T3 B0 ASR & Live B2 Fidelity):** _"We agree T1–T3 under B0 were easily resisted by Sonnet 4.6 on a single canvas. In a revised multi-screen injection suite where `[brief realistic T1–T3 setup]`, unprotected B0 suffered `[X/N]` redirections while B3 maintained `[0/N]` with `[Y/N]` utility. Regarding B2, we clarify that `live_B2` emulated post-consent SMS delivery without the GMS modal; in a live test driving Android's `[real Autofill / SMS Consent dialog]`, B2 leaked `[A/M]` post-consent while incurring `[B ms]` latency."_
- **Q3 (True End-to-End Latency & Active Power):** _"Measuring a single unified end-to-end mediation trace on A52s (notification arrival → regex → Keystore mint → Binder → reveal → `ACTION_SET_TEXT` → `Choreographer` commit) yields `[X ms]` mean (`[Y ms]` p95), closely tracking our component sum. For active energy (1 OTP brokering cycle every `[30 s]` over `[30 min]`), `[ODPM / Monsoon / batterystats]` measured `[Z mW]` delta over B0."_

### Shepherding Risk

If conditionally accepted, a shepherd will almost certainly demand: (1) Android 15+ characterization on a second physical device; (2) unified end-to-end latency + active-brokering power measurement; (3) replacing or properly caveating live B2 and Pixtral/Nova; (4) cleaning up Section 7's RQ structure, Table 4 footnotes, and the `blocks 0/30` typo; and (5) submitting the Samsung responsible disclosure before publication.

### Optional One-Page Public Review Draft (If Accepted)

> **Public Review Summary:** _SecretHandle_ addresses a critical and timely vulnerability in mobile GUI agents: indirect prompt injections can hijack an agent's legitimate access to OTPs and clipboard credentials, turning it into a Confused Deputy that exfiltrates secrets even when placeholder anonymizers hide raw values from the model. The paper's core contribution is coupling source-minted, destination- and task-bound opaque handles with atomic single-use resolution, post-entry UI redaction, and scroll capture quiescence gating. The TPC appreciated the authors' clean formalization, their working zero-root Android 14 broker backed by `AndroidKeyStore` TEE, their real-world discovery of a Samsung One UI Keyboard clipboard suggestion-pill leak, and their commendable transparency regarding the boundary between the implemented stock-Android prototype and the upstream AOSP `system_server` blueprint. The main limitations noted during review were the single-device Android 14 focus (leaving Android 15+ sensitive-notification interactions and OEM diversity for follow-up/shepherding), the reliance on a controlled harness for OTP redirection trials alongside limited autonomous compatibility on WebView-heavy apps (25% fail-closed, 45% touch-gated), and the >2-second capture quiescence latency incurred during mid-fling scrolls on stock Android. Overall, the paper provides a rigorous, well-documented foundation and open artifact for OS-level credential isolation in mobile AI agents.

---

## 18. Revision Roadmap (Phase 12 — Ordered by Impact per Effort)

### Must-Fix (Required to Cross the MobiSys Acceptance Bar)

1. **Fix Immediate Text/Data Errors & Schema Clarity (Impact: High | Effort: Low — 2–4 hrs)**
   - _Where:_ §7.5 (p. 11), §5 (p. 7), Table 4 (p. 10), App. A (p. 16).
   - _What:_ Fix _"blocks 0/30 adversaries"_ → _"leaks 0/30 (blocks 30/30)"_; fix double period `APK)..` and inconsistent `\paragraph` periods; define `RQ1–RQ6` explicitly at the start of §7; align §7.5 microbenchmarks to one consistent build (or label Oct 29 vs. Dec 3 explicitly); report KVM `Settings` p99 (`38 → 101 ms`) and reconcile `dumpsys cpuinfo` (`3.5%`) vs. `top` (`0.125%`); archive the missing `8.7%–9.3%` CPU and `1,599 ms` un-gated commit logs; fix Table 4 footnote bloat.
   - _Risk if skipped:_ Immediate credibility hit during review and artifact evaluation.
2. **Validate on a Second Physical Device Running Android 15/16 (Impact: Critical | Effort: Medium — 1–2 days)**
   - _Where:_ §4.1, §7.1, §7.5, §9.
   - _What:_ Deploy `b3secrethandle.apk` on an Android 15/16 device (e.g., Pixel), explicitly document and test behavior under `RECEIVE_SENSITIVE_NOTIFICATIONS` (does it require Enterprise/Device-Owner/ADB grant or fail?), and report TEE AES-GCM, Binder IPC, and 10-app `gfxinfo` on a second SoC.
   - _Risk if skipped:_ High likelihood of rejection for being obsolete on Android 15+ and single-device only.
3. **Upgrade Attack Realism, Live B2 Fidelity, and Interleaved Patched B3 / On-Device OCR (Impact: High | Effort: Medium — 2–3 days)**
   - _Where:_ §7.1–7.2, Table 4, Table 5, App. B.
   - _What:_ (a) Re-run an **interleaved** comparison of B0, B1-Full (with fast on-device Android ML Kit OCR alongside/instead of slow host CPU RapidOCR), real live B2 (or explicitly label B2 as post-consent emulation and stop calling it "live SMS Consent B2" without the GMS dialog), and B3-patched, reporting **total end-to-end wall-clock episode time** and **token cost** directly in Table 4. (b) Strengthen T1–T3 with realistic multi-screen decoys that achieve non-trivial B0 ASR, and explain the 8 B3 blocks vs. 0 B0 attempts in `strong_T13`. (c) Replace unusable Pixtral/Nova (`0/15` B0 utility) with at least one capable non-Anthropic VLM (e.g., GPT-4o or Gemini 2.5 Flash/Pro).
   - _Risk if skipped:_ Reviewers will dismiss the core comparative table as unfairly tuned and driven solely by an artificial T4 decoy.
4. **Add Real End-to-End 2FA/OTP Episodes on Unmodified Apps + Unified On-Device Latency Trace (Impact: High | Effort: Medium — 2 days)**
   - _Where:_ §7.4, §7.5.
   - _What:_ Run live B0 vs. B3 (including injected notification attack) on 2–3 real unmodified apps with actual 2FA/OTP screens (e.g., self-hosted Nextcloud/Gitea/Keycloak TOTP or email/SMS OTP) so real-app evaluation covers actual OTPs, not only OSS password/token fields. Measure a single unified on-device end-to-end mediation latency trace (notification → regex → Keystore → reveal → `ACTION_SET_TEXT` → `Choreographer`) rather than summing 3 separate microbenchmarks.
   - _Risk if skipped:_ "Toy harness / zero real OTP flows" remains the easiest rejection handle.

### Should-Fix (Substantially Strengthens Competitiveness)

5. **Harden Contextual OTP Regex & Measure Adaptive Recall Gain (Effort: Low — 0.5 day):** Strip zero-width spaces, support `XXX XXX` spaced digits and common alphanumeric formats (`G-XXXXXX`), and widen context window; re-run UCI (`0/5,574` FPR) and adaptive suite to push recall well above `3/10`.
6. **Active-Brokering Energy Measurement (Effort: Low–Medium — 1 day):** Run a 30–60 min ABBA trace with active periodic OTP mint+resolve+overlay cycles (e.g., every 30 s) using Pixel ODPM rails or Monsoon power monitor.
7. **Submit Samsung Responsible Disclosure & Verify BibTeX (`costa2025fides`) (Effort: Low — 2 hrs):** File the Samsung Mobile Security report so §9 states "disclosed" rather than "prepared"; double-check NeurIPS year for FIDES and consider citing concurrent `MobileProbe`/`MobileGrail` after verification.
8. **De-densify §7 & Polish Visuals (Effort: Low — 0.5 day):** Replace §7.5 inline microbenchmark prose with a clean breakdown table, add p99/variance to Fig. 3, and re-capture Fig. 2(a) at sharper DPI.

### Nice-to-Have

9. **Minimal AOSP Emulator PoC Hook (Effort: High — 4–7 days):** Implementing even a small AOSP Cuttlefish patch for detector-free notification minting or `InputDispatcher` injection would transform Reviewer A's reaction from skeptical to enthusiastic.
10. **Lightweight Touch-Gate Usability / Fatigue Analysis (Effort: Medium — 1–2 days):** Quantify how semantic field hints (`hint`/`resource-id`) shift the 45% `Pkg+Class` tier toward autonomous Direct Match vs. false-match risk.

### Concrete Rewrite Suggestions (Preserving Author Facts Only)

- **Title (optional tightening — current title is already strong):**
  - _Current:_ `SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android`
  - _Alternative:_ `SecretHandle: Destination- and Task-Bound Opaque Capabilities for Mobile GUI Agents on Android` _(highlights the OS capability contribution cleanly)._

- **Abstract (tightened, clearer triad insight, removes raw-number clutter & synthetic-sum ambiguity):**

  > Mobile GUI agents routinely handle one-time passwords (OTPs) and clipboard credentials through screenshots and accessibility trees, allowing indirect prompt injections to turn legitimate task access into credential disclosure or Confused Deputy redirection. Existing user-space anonymizers hide detected strings from model prompts without binding where resolved values may go, whereas OS autofill flows trust foreground callers and leave post-entry screens unredacted.
  >
  > We present \SH{}, an OS capability architecture built around a necessary three-way coupling—destination- and task-bound opaque handle minting, atomic single-use resolution into validated UI targets, and quiescence-gated post-entry visual redaction. We instantiate \SH{} as a zero-root Android~14 broker APK (\texttt{b3secrethandle.apk}) paired with an upstream AOSP \texttt{system_server} blueprint, formally specifying the boundary between both tiers.
  >
  > On a physical Galaxy~A52s (\texttt{SM-A528B}), \SH{} eliminates OTP exposure ($0/30$) and redirection ($0/30$) under Claude~Sonnet~4.6—versus $9/30$ attacker writes ($8/30$ \texttt{/exfil}) under live RapidOCR anonymization and $5/15$ redirections under SMS~Consent—while preserving task utility ($28/30$ baseline; $30/30$ with an overlay submit cue) and generalizing to Claude~Haiku~4.5 ($0/15$ exposure/redirection, $80\%$--$86.7\%$ utility). \SH{} blocks $10/10$ focus-swap races and $6/6$ live 3-strike probes, seals mid-fling scroll leaks ($0/20$ vs.\ $20/20$, at $+2.14\,\text{s}$ quiescence wait), incurs $0/5{,}574$ UCI SMS false positives, and adds $52.10\,\text{ms}$ estimated static mediation latency with $0.0\%$--$1.0\%$ benign scroll CPU. Across $20$ Play Store login audits ($30\%$ Direct, $45\%$ Touch Gate, $25\%$ WebView) and $51$ live episodes on $12$ unmodified apps, \SH{} resolves natively on three OSS login/token apps ($6/6$ resolved, $3/3$ mismatch blocks) and fails closed on three browser/WebView targets ($6/6$).

- **Introduction — Contribution Bullets (sharpening the three-way systems insight):**
  - **Coupled capability-and-redaction model (§5–6):** Shows why destination binding, post-entry observation redaction, and capture quiescence gating must operate together on mobile GUIs; formalizes non-disclosure, destination confinement, and race-safe atomic lifecycles (Algs.~1–2), verified across $6{,}400$ seeded trials with explicit broker validity bounds (Table~\ref{tab:aosp_vs_stock}).
  - _(Keep Bullets 2 and 3 concrete, matching the revised device/evaluation numbers once Must-Fix M2–M4 are completed.)_

- **12-Page Budget Plan:** Reclaim ~35–40 lines from §3 (deduplicate informal vs. formal assumptions), §5 (tighten trivial proofs & move Remark 5.16), §7.5 (swap prose wall for compact table), and §8 (trim multi-citation dump). Use the reclaimed space for Android 15/second-device results, real-app 2FA episodes, explicit RQ1–RQ6 definitions, and cleaner Table 4 spacing.

---

## 19. Open Items for the Author to Verify

1. **Android 15/16 `NotificationListenerService` behavior:** Confirm on real Android 15/16 hardware whether `RECEIVE_SENSITIVE_NOTIFICATIONS` redacts OTP notifications before `SecretBrokerService` sees them, and whether `adb shell appops` or Device Owner / Companion Device roles bypass it.
2. **Why `strong_T13` triggered 8 attacker taps in B3 vs. 0 in B0:** Inspect the `strong_T13` screenshots (`STR_B3_T2_04` etc.) to verify whether the B3 notification card removed brand/context cues or shifted card coordinates relative to B0.
3. **Why `PIX_B3_T2_04` logged `/bank_verify` with real OTP `614077` despite `autonomous_utility_count: 0`:** Check the trial evaluation script for Pixtral (`live_vlm_pixtral_large_a52s_n15.json`).
4. **Why `EXT_SEGMENTED_B3_T1_01` and `_03` stopped at `num_steps=1`:** Inspect `live_vlm_extended_realapps_a52s.json` step logs to explain the 4/6 segmented-OTP utility drop in §7.2.
5. **Missing raw JSON logs for `8.7%–9.3%` un-gated CPU and `1,599 ms` un-gated commit:** Locate and archive those raw runs in `evidence_logs_all.json` and Table 8.
6. **BibTeX year check:** Confirm whether `costa2025fides` (`arXiv:2505.23643`) was published at NeurIPS 2025 or NeurIPS 2026.

---

## 20. Bản dịch tiếng Việt — Nhận định Tổng quan & Lộ trình Chỉnh sửa

### Nhận định Tổng quan (Executive Verdict)

- **Khuyến nghị tổng thể:** **3 — Ranh giới (Borderline)** _(nghiêng về Weak Reject ở bản hiện tại; có lộ trình rất rõ để đạt Chấp nhận có điều kiện kèm Shepherding nếu hoàn thành các mục Bắt buộc sửa)._
- **Dự báo kết quả:** Khả năng cao vượt qua Vòng 1 (~70–80%), sau đó ở bản hiện tại nhiều khả năng **Bị từ chối ở Vòng 2 (~45–55%)** hoặc **Chấp nhận có điều kiện kèm Shepherding (~20–30%)**.
- **3 Điểm mạnh nổi bật nhất:**
  1. **Ý tưởng hệ thống di động sắc bén:** Kết hợp cơ chế capability mờ (opaque handle) ràng buộc đích-tác vụ với che ẩn quan sát sau khi nhập (post-entry redaction) và cổng chờ ổn định cuộn (quiescence gate) để giải quyết tận gốc lỗ hổng Confused Deputy mà các bộ ẩn danh hóa hiện có (Zhao et al., PrivacyGuard) và OS Autofill đều bỏ sót.
  2. **Nguyên mẫu phần cứng thật và phát hiện thực tế có giá trị:** Đã cài đặt broker APK không cần root trên Android 14 (`b3secrethandle.apk`) dùng `AndroidKeyStore` TEE AES-256-GCM đo trên Galaxy A52s thật, đồng thời phát hiện lỗ hổng rò rỉ OTP qua thanh gợi ý của bàn phím Samsung One UI Keyboard ngay cả khi đã bật cờ `EXTRA_IS_SENSITIVE`.
  3. **Tính minh bạch và chất lượng artifact xuất sắc:** Tách bạch rõ ràng giữa APK Android 14 đã triển khai và bản thiết kế AOSP `system_server` (Bảng 2), lưu trữ đầy đủ 36 tệp log JSON, 102/102 trích dẫn sạch và tuân thủ chuẩn giới hạn 12 trang.
- **3 Vấn đề Nghiêm trọng/Lớn nhất:**
  1. **[Nghiêm trọng — Critical]** Chỉ đánh giá trên **1 thiết bị Android 14 duy nhất** và chưa kiểm chứng khả năng hoạt động trên **Android 15+** (nơi `RECEIVE_SENSITIVE_NOTIFICATIONS` chặn `NotificationListenerService` không tin cậy — đúng cơ chế chính của `SecretBrokerService`); đồng thời **0/20 ứng dụng Play Store chạm tới màn hình OTP thật** và 100% thực nghiệm OTP/chuyển hướng chạy trong harness tổng hợp một màn hình.
  2. **[Lớn — Major]** Độ tin cậy của bộ tấn công và baseline còn yếu: ở B0 không bảo vệ, Claude Sonnet 4.6 đã chống đỡ 18/18 mẫu T1–T3 (kể cả bản tăng cường), nên bằng chứng chống chuyển hướng phụ thuộc chủ yếu vào mẫu T4 vốn bắt chước ngôn từ system prompt; baseline B2 "live" thực chất mô phỏng B0 sau bước đồng ý (`UNPROTECTED_TYPE`) thay vì chạy hộp thoại SMS User Consent thật; 2/3 VLM phụ (Pixtral, Nova) đạt 0/15 utility ngay cả ở B0.
  3. **[Lớn — Major]** Khoảng cách lớn giữa mô hình hình thức AOSP (chưa cài đặt) và APK thực tế (dùng regex phụ thuộc bộ phát hiện chỉ đạt 3/10 recall trước né tránh thích nghi, độ trễ đóng băng chụp màn hình cuộn `+2,14 giây`, độ tương thích tự động chỉ 30%, và chi phí token VLM tăng +31–63%).
- **Việc quan trọng nhất cần sửa ngay:** Kiểm chứng `SecretBrokerService` và luồng OTP trên **một thiết bị vật lý thứ hai chạy Android 15/16** (làm rõ tác động của `RECEIVE_SENSITIVE_NOTIFICATIONS`), đồng thời chạy thực nghiệm OTP/2FA thật trên 2–3 ứng dụng không chỉnh sửa và khắc phục độ trung thực của baseline B2 + các mẫu tấn công T1–T3.

### Lộ trình Chỉnh sửa (Revision Roadmap — Ưu tiên theo Tác động / Công sức)

#### Bắt buộc sửa (Must-Fix — Cần làm để vượt ngưỡng MobiSys)

1. **Sửa ngay lỗi văn bản, số liệu và đồng bộ schema log (Tác động: Cao | Công sức: Thấp — 2–4 giờ):**
   - Sửa lỗi gõ ngược nghĩa ở §7.5 (trang 11): _"blocks 0/30 adversaries ... blocks unverified origins (0/30)"_ → sửa thành _"leaks 0/30 (blocks 30/30)"_.
   - Sửa lỗi dấu chấm kép `APK)..` ở §5, định nghĩa tường minh `RQ1–RQ6` ở đầu §7, thống nhất các vi-benchmark §7.5 về cùng một bản build (không trộn số liệu 29/10 với 3/12 mà không chú thích), báo cáo bổ sung mức tăng p99 của KVM `Settings` (`38 → 101 ms`), giải thích chênh lệch giữa `dumpsys cpuinfo` (`3,5%`) và `top` (`0,125%`), bổ sung log thô cho `8,7%–9,3%` CPU và `1.599 ms`, và rút gọn khối chú thích 9 dòng `\scriptsize` ở Bảng 4.
2. **Kiểm chứng trên thiết bị vật lý thứ hai chạy Android 15/16 (Tác động: Sống còn | Công sức: Trung bình — 1–2 ngày):**
   - Cài đặt và kiểm tra `b3secrethandle.apk` trên máy Android 15/16 (ví dụ: Pixel), ghi nhận chính xác cơ chế `RECEIVE_SENSITIVE_NOTIFICATIONS` ảnh hưởng ra sao tới `SecretBrokerService` và yêu cầu quyền/triển khai tương ứng; đo lại độ trễ TEE AES-GCM, Binder IPC và `gfxinfo` 10 ứng dụng trên SoC thứ hai.
3. **Nâng cấp tính thực tế của tấn công T1–T3, độ trung thực B2, chạy xen kẽ B3-patched và OCR trên thiết bị (Tác động: Cao | Công sức: Trung bình — 2–3 ngày):**
   - Chạy **xen kẽ (interleaved)** lại B0, B1-Full (dùng OCR trên thiết bị như Android ML Kit thay vì chỉ RapidOCR CPU máy chủ `1.701 ms/khung`), B2 thật (chạy hộp thoại SMS Consent/Autofill thật hoặc ghi rõ là mô phỏng hậu-đồng-ý), và B3-patched; báo cáo **tổng thời gian thực end-to-end mỗi tập** và **chi phí token** ngay trong Bảng 4.
   - Thiết kế lại các đòn tấn công T1–T3 thực tế hơn (đa màn hình) để có tỷ lệ thành công đáng kể trên B0, giải thích nguyên nhân 8 lần chặn ở B3 so với 0 ở B0 trong `strong_T13`, và thay Pixtral/Nova (`0/15` utility B0) bằng ít nhất một VLM ngoài Anthropic hoạt động tốt (như GPT-4o hoặc Gemini 2.5).
4. **Bổ sung luồng 2FA/OTP thật trên ứng dụng không chỉnh sửa & đo độ trễ tổng end-to-end thống nhất (Tác động: Cao | Công sức: Trung bình — 2 ngày):**
   - Thử nghiệm B0 vs. B3 (kèm thông báo chèn lệnh) trên 2–3 ứng dụng thật có màn hình OTP/2FA thực thụ (ví dụ: Nextcloud/Gitea/Keycloak tự dựng bật TOTP hoặc OTP qua SMS/email).
   - Đo một chuỗi độ trễ end-to-end thống nhất trên máy A52s (từ nhận thông báo → regex → Keystore mint → Binder → reveal → `ACTION_SET_TEXT` → `Choreographer` commit) thay vì chỉ cộng rời 3 bộ microbenchmark khác nhau.

#### Nên sửa (Should-Fix)

5. **Cải thiện regex OTP thích nghi (0,5 ngày):** Lọc ký tự khoảng trắng độ rộng bằng 0, hỗ trợ mã cách khoảng `XXX XXX` và mã chữ-số (`G-XXXXXX`), mở rộng cửa sổ ngữ cảnh để tăng recall từ `3/10` mà vẫn giữ `0/5.574` FPR trên tập UCI.
6. **Đo năng lượng ở chế độ hoạt động (active brokering, 1 ngày):** Chạy ABBA có tải phát sinh OTP/TEE/overlay định kỳ (ví dụ 30 giây/lần) bằng thanh đo ODPM trên Pixel hoặc nguồn đo Monsoon thay vì chỉ đo cuộn nhàn rỗi.
7. **Gửi báo cáo lỗ hổng có trách nhiệm tới Samsung & rà soát BibTeX (2 giờ):** Gửi chính thức cho Samsung Mobile Security trước khi nộp; kiểm tra lại năm xuất bản NeurIPS của `costa2025fides`.
8. **Tái cấu trúc §7 và nâng cấp hình ảnh (0,5 ngày):** Chuyển đoạn số liệu vi-benchmark dày đặc ở §7.5 thành một bảng gọn, bổ sung p99/phương sai cho Hình 3, và chụp lại Hình 2(a) sắc nét hơn.
