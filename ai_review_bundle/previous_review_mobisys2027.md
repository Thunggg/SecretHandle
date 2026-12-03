# ACM MobiSys 2027 Pre-Submission Review: SecretHandle

## 1. Header

- **Paper Title:** SecretHandle: OS-Minted, Destination- and Task-Bound Opaque Secrets for Android Mobile AI Agents
- **Short Slug:** `secrethandle`
- **Review Date:** December 3, 2026 (1 day / ~38 hours before the December 4, 2026 23:59 AoE paper submission deadline)
- **Mode:** Mode A (Full pre-submission review)
- **Track:** Regular full paper (Single-blind, 6 authors declared)
- **Review Stance:** Balanced (rigorous MobiSys TPC standard)
- **Assumptions Made (proceeded directly per author request):**
  1. Abstract registration was completed prior to November 27, 2026 23:59 AoE with a title and abstract reasonably matching this manuscript.
  2. No concurrent submission or prior workshop publication exists (per author context).
  3. All empirical data available for audit are contained in the attached PDF (`SecretHandle_MobiSys2027.pdf`), LaTeX source (`manuscript_full_source.tex`), BibTeX (`references_verified.bib`), and raw logs (`evidence_logs_all.json`).
- **Review Limitations (what I could not see, run, or verify):**
  1. **No code execution of the Android/Python artifact:** I could not access `https://github.com/SecretHandle/SecretHandle` or execute `b3secrethandle.apk`, `BenchmarkRunner.java`, or the 6,400 synthetic Python runs. Code quality, AIDL isolation, and exact `Vault`/`SecretBrokerService` implementations are verified only from paper descriptions and `evidence_logs_all.json`.
  2. **Missing raw logs for decommissioned EC2 live-agent runs:** `evidence_logs_all.json` contains 15 JSON datasets but **zero raw logs** for the headline Mobile-Agent v3.5 / Claude 3.5 Sonnet visual-agent trials (`29/30` B0 exposure, `0/30` B3 exposure, `48.6 s` step time, per-template T1–T5 outcomes, `4.18 ms` OS UI dispatch, `28.7 MB` PSS, `<0.12 mJ` simulated batterystats). Those claims are **unverified** beyond aggregate numbers in the manuscript.
  3. **Visual figure inspection:** I inspected rasterized page renders of the PDF and measured vector coordinates via `pdfminer.six`, `pypdf`, `pdfinfo`, and `pdffonts`. High-resolution pixel sharpness of Figure 2(a)/(b) at 100% print zoom and exact Adobe Acrobat English rendering could not be verified directly; I did verify that Figure 1's vector shapes sit below the page header (`max y1 = 706.4 pt` vs. header `y0 = 723.3 pt`), though the top of the orange diamond appeared cropped in the PDF preview rasterization—the author must visually verify Page 5 in Adobe Acrobat.
  4. **Web verification scope:** I verified the official ACM MobiSys 2027 Call for Papers (`https://www.sigmobile.org/mobisys/2027/call_for_papers/`) and searched for concurrent 2025–2026 mobile GUI agent security papers, but could not download full PDFs of paywalled or external 2026 papers beyond public abstracts/HTML previews.

---

## 2. Executive Verdict

- **Overall Recommendation:** **2 — Weak Reject** (calibrated to MobiSys TPC standards; contains one Critical flaw and four Major flaws).
- **Outcome Forecast:** Most likely **Advances to Second Round, then Reject** (45–55%); Early Rejection (25–35%); Conditional Accept with heavy shepherding (15–20%); Clean Accept (<5%).
- **Top 3 Strengths:** (1) Crisp, well-motivated mobile-systems security abstraction—OS-minted, destination- and task-bound opaque capabilities with atomic lifecycle reservation and post-entry observation redaction (§1, §4–§6); (2) Unusually candid engineering transparency, explicitly tabulating AOSP-vs.-stock-APK gaps (Table 3), scroll-tracking lag (366 ms), SMS regex 24% FPR, and 25% WebView fail-closed rate (§7, §9); (3) Clean format compliance (strictly 12 main pages, stock `acmart` 10pt, embedded fonts, zero dangling refs).
- **Top 3 Critical/Major Problems:** (1) **Critical:** Severe gap between the claimed "OS Reference Monitor" architecture (AOSP `system_server`, CredMgr/Wallet, StrongBox TEE, C++ `InputDispatcher`) and the evaluated user-space Android 14 APK (`NotificationListenerService` regex + `AccessibilityService` overlays with 366 ms scroll lag and in-memory JCA HMAC), compounded by missing raw logs for the decommissioned EC2 live-agent headline numbers and a conflated Table 4 mixing live runs, Java unit tests, analytical estimates, and hardcoded constants (§6.1, §7, Table 3–4, App. A); (2) **Major:** Practical autonomy and usability collapse on real apps—70% of the 20 audited apps fail closed (25%) or require manual human touch gates (45%), 0/20 real OTP screens were tested, and the regex flags 24% of benign SMS messages as OTPs (§7, Table 5, Table 8); (3) **Major:** Weak/unfair baselines (unimplemented B1 with analytical 150 ms; unbound SMS User Consent for B2 instead of SMS Retriever or Android 15 OTP redaction), invalid physical battery test (thermal cooldown + 4.5 mAh floor), and concrete numerical/algorithmic bugs (misattributed CAS residual in §7 RQ5; Algorithm 2 pre-injection OTP burning and existence-leak timing).
- **Single Most Important Thing to Fix (before Dec 4, 2026):** Reframe all headline claims (Title, Abstract, §1, Table 6) honestly around what is actually built and measured (a deployable stock Android 14 broker prototype + AOSP design blueprint), cleanly separate live-agent metrics from synthetic `BenchmarkRunner` microbenchmarks and analytical estimates in Table 4, fix the misattributed CAS residual and Algorithm 2 bugs, and restore/archive verifiable live-agent traces (or re-run a reproducible live-agent suite if EC2/Bedrock is reachable within 24 hours).

---

## 3. Compliance and Format Checklist (Desk-Reject Screen)

_(Verified against the official ACM MobiSys 2027 CFP at `https://www.sigmobile.org/mobisys/2027/call_for_papers/` on December 3, 2026.)_

| Item                             | CFP Requirement                                                                                                        | Measured / Observed Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Status                                                     | Method                                        | Evidence (Page / Section)                                                                |
| :------------------------------- | :--------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------- | :-------------------------------------------- | :--------------------------------------------------------------------------------------- |
| File format & PDF validity       | PDF only, compatible with Adobe Acrobat, US Letter (612 × 792 pt), embedded fonts                                      | PDF 1.7 (XeTeX 0.999997), 16 pages, all 612.00 × 792.00 pt (8.50 × 11.00 in); all 10 fonts `emb=yes, sub=yes, uni=yes`                                                                                                                                                                                                                                                                                                                                                                                                                     | **OK**                                                     | Measured (`pdfinfo`, `pdffonts`, `pypdf`)     | Pages 1–16                                                                               |
| Page numbers                     | Numbered pages on every page                                                                                           | Bottom-center page numbers `1` through `16` verified via `\settopmatter{printfolios=true}`                                                                                                                                                                                                                                                                                                                                                                                                                                                 | **OK**                                                     | Measured (`pdfminer.six`, TeX)                | Pages 1–16 (`y0=74.7 pt`)                                                                |
| Main content length              | ≤ 12 single-spaced, numbered pages incl. figures/tables; refs & appendix unlimited                                     | Main content (Title–Conclusion + Acks) ends on **Page 12**, ~76% down right column (`y0=189.6 pt`, ~1.6 in free); References start on Page 13 (`\clearpage`); Appendix A–C on Pages 14–16                                                                                                                                                                                                                                                                                                                                                  | **OK**                                                     | Measured (`pdfminer.six`, `pypdf`)            | Pages 1–12; Refs P13–14; App. P14–16                                                     |
| Main content hiding in appendix? | Reviewers are not required to read appendix; essential claims/tables must be in main body                              | Table 7 (5 prompt-injection templates) and Table 8 (20-app full audit) live in App. B–C, but summaries are in §7 and Table 5. However, **Appendix A reveals that headline EC2 live-agent metrics have no raw logs**—a vital reproducibility caveat buried in App. A                                                                                                                                                                                                                                                                        | **WARN**                                                   | Estimated (reading)                           | §7 (P10–11), App. A–C (P14–16)                                                           |
| Body font size                   | ≥ 10 pt body text (`\documentclass[sigconf,10pt]{acmart}`)                                                             | Dominant body font is **9.96 pt** (40,891 chars on P1–12 = exact TeX `10pt` in PDF bp) using stock `acmart 2026/08/16 v2.20`                                                                                                                                                                                                                                                                                                                                                                                                               | **OK**                                                     | Measured (`pdfminer.six`, TeX)                | Pages 1–12; TeX line 4                                                                   |
| Column geometry & line count     | Double-column; ~9.25 × 3.33 in, ~0.33 in gutter; **≤ 55 lines/column**                                                 | Col widths **3.36–3.40 in** (within ~1.5% of 3.33 in, stock `acmart`); gutter **0.29–0.30 in** (stock `acmart`); text height **8.96–8.99 in** (≤ 9.25 in); max lines/col on P1–12 is **53** (P10 left col) ≤ 55                                                                                                                                                                                                                                                                                                                            | **OK**                                                     | Measured (`pdfminer.six`)                     | Pages 1–12 (P13–14 Refs have 60–64 lines in stock `\footnotesize`, outside main content) |
| Template-tampering screen        | No squeezed margins, negative `\vspace`, shrunken body font, or altered line spacing                                   | Zero negative `\vspace` (only one positive `\vspace{2pt}`), zero `\linespread`/`\geometry` hacks. Uses `\footnotesize`/`\scriptsize` in tables, `\tabcolsep=1.8pt` (Table 4) & `2.5pt` (Table 5), `\arraystretch=0.95/0.96` in App. Tables 7–8. Cosmetic/minor table tightening only; unlikely to trigger desk-reject                                                                                                                                                                                                                      | **OK** (minor cosmetic note on Table 4 `\tabcolsep=1.8pt`) | Measured (TeX regex + `pdfminer`)             | TeX lines 346, 513, 622, 691, 709                                                        |
| Legibility & grayscale safety    | Readable at 100% zoom; not color-only; no clipped/blurry figures                                                       | **Fig. 1 (P5):** Vector coordinates show `Injected content` diamond reaches `y1=706.4 pt` (below header `723.3 pt`), but PDF viewer rasterization showed top-right edge clipping—**must inspect in Acrobat**. Uses distinct line styles (solid/dashed/dotted) + shapes (grayscale-safe). **Fig. 2 (P9):** Small `height=3.2cm` screenshots; subtext in Fig. 2(a) ("SH-898564 from SMS Messenger...") is tiny. **Table 6 (P12):** Custom TikZ `\cmark` draws vector strokes that OCR/screen readers miss (fine visually, verify in Acrobat) | **WARN**                                                   | Measured (`pdfminer.six`) + Visual inspection | Fig. 1 (P5), Fig. 2 (P9), Table 6 (P12)                                                  |
| Front matter & Single-blind      | Title, all authors/affiliations/emails (single-blind since 2026), abstract ≥ 100 words, CCS, keywords, consistent refs | Meaningful title; **273-word** abstract; all 6 authors with affiliations and institutional emails; CCS & keywords present; 56/56 refs cited and consistent (note: minor BibTeX missing page numbers in 13 `inproceedings` entries)                                                                                                                                                                                                                                                                                                         | **OK**                                                     | Measured (TeX + BibTeX audit)                 | P1, P13–14                                                                               |
| LLM policy & hidden text         | Disclose LLM-generated text (proofreading exempt); zero hidden/white/prompt-injection text                             | Proofreading disclosed in §9 (P12). **Zero white text**, zero hidden instructions. Only 1 span `<5 pt`: subscript `max` (`4.98 pt`) in Table 4 footnote `k_{max}=3`                                                                                                                                                                                                                                                                                                                                                                        | **OK**                                                     | Measured (`pdfminer.six`)                     | §9 (P12), P1–16                                                                          |
| Ethics / IRB statement           | Required if human subjects or non-public human-derived data                                                            | §9 (P12) and App. A (P15) explicitly state synthetic canaries, local test harnesses, and open benchmarks only; no human subjects                                                                                                                                                                                                                                                                                                                                                                                                           | **OK**                                                     | Estimated (reading)                           | §9 (P12), App. A (P15)                                                                   |
| Prior publication / overlap      | No concurrent submission; prior overlap only if published workshop + significant new contributions                     | Author states no arXiv/tech report, no workshop version, no prior submission. Verified via web search: no prior academic paper named "SecretHandle" found                                                                                                                                                                                                                                                                                                                                                                                  | **OK**                                                     | Measured (web search) + Author context        | Author context                                                                           |
| Scope fit                        | Genuinely a mobile/wireless systems contribution per CFP topics                                                        | Maps directly to _Security and privacy_, _New software systems for mobile computing_, and _ML/AI for mobile devices_. Problem is authentically mobile (Android SMS/notification/accessibility/package boundaries). Risk: prototype is user-space APK rather than OS kernel/AOSP                                                                                                                                                                                                                                                            | **OK** (with systems-depth caveat)                         | Estimated (reading)                           | §1 (P2), §4 (P4–5), §6.1 (P7–8)                                                          |

### Exact Fixes Needed for Full Compliance & Polish

1. **Verify Figure 1 (Page 5) and Table 6 (Page 12) in Adobe Acrobat (English version):** Ensure the top tip of the orange `Injected content` diamond in Figure 1 is not clipped by any PDF bounding box (`\path (13.2, 7.15);` in TeX may need increasing to `7.4` for generous margin) and confirm all `\cmark` ticks render crisply in Table 6.
2. **Enlarge Figure 2 (Page 9):** Increase `height=3.2cm` to `height=3.8–4.0cm` (or crop whitespace around Figure 2(a)/(b)) so the notification handle text `SH-898564` is readable at 100% zoom.
3. **Fix minor `acmart`/author-context detail:** Author context claims LLM proofreading is "disclosed in Section 9" — verified, it is indeed in §9 (Page 12, right column). However, move the "decommissioned EC2" reproducibility note from Appendix A into §7 (1 sentence) so reviewers do not feel surprised or misled if they skip the appendix.
4. **Verify PDF on HotCRP:** Always run the official HotCRP format checker upon upload; AI format checks are not a guarantee.

---

## 4. Submission Logistics Checklist (Phase 2)

- [ ] **Portal:** Register/upload final PDF at `https://mobisys27.hotcrp.com/`.
- [ ] **Deadlines (computed from today, Dec 3, 2026):**
  - Abstract registration: **Nov 27, 2026 23:59 AoE** (_6 days ago_ — Author to confirm abstract was registered and matches final title/abstract).
  - Paper submission: **Dec 4, 2026 23:59 AoE** (**1 day / ~38 hours remaining; no extensions**).
  - Early-rejection notification: **Jan 26, 2027** (+54 days).
  - Rebuttal period: **Feb 8–12, 2027 23:59 AoE** (+67 to +71 days; 500-word limit).
  - Final decision notification: **Mar 6, 2027** (+93 days).
  - Camera-ready deadline: **Apr 14, 2027** (+132 days).
  - Conference: **June 21–25, 2027**, Ho Chi Minh City, Vietnam (+200 days).
- [ ] **Author list lock:** Confirm all 6 authors (Nguyen Tien Thuan, Tran Phat Tai, Son Ha, Chi Thanh Pham, Phat T. Tran-Truong, Xuan-Bach Le) and exact order/affiliations are final—**cannot change after Dec 4, 2026**. (Note: Xuan-Bach Le's affiliation says "Ho Chi Minh City University of Technology" while Phat T. Tran-Truong's says "Ho Chi Minh City University of Technology (HCMUT), Vietnam National University Ho Chi Minh City"—standardize both for consistency.)
- [ ] **Conflicts of Interest (COI):** Check the published MobiSys 2027 Program Committee list (posted Nov 17, 2026 on `sigmobile.org/mobisys/2027/`) and declare every valid COI across all 6 authors (same org in past 24m / next 12m, co-authors in past 24m / next 12m, grant collaborators, advisor/advisee ever, same group in past 48m, talks/discussions exposing authorship, family/personal). Do **not** over-mark topical peers; knowingly hiding COIs causes rejection without review. _(Author to confirm.)_
- [ ] **HotCRP form fields:** Confirm ethics/human-subjects checkbox = No (synthetic canaries + open benchmarks only); confirm LLM disclosure matches §9 (language proofreading only—exempt under CFP policy); confirm Regular track (not Emerging Ideas); leave resubmission summary blank (first submission). _(Author to confirm.)_
- [ ] **Policy questions:** Contact PC co-chairs Jun Han (`junhan@cyphy.kaist.ac.kr`) or Falko Dressler (`dressler@ccs-labs.org`).
- [ ] **Post-acceptance planning:** At least one author must register at the **non-student rate** and present in person in Ho Chi Minh City; check whether FPT University / RMIT Vietnam / HCMUT participate in ACM Open or budget for the subsidized 2027 ACM APC ($500 ACM/SIG member or $750 non-member—verify current rate on CFP); prepare for optional post-acceptance artifact evaluation and mandatory anonymous shepherding.

---

## 5. First-Round Survivability (Early-Rejection Screen)

**Assessment: Borderline-Likely to Advance (~60–70% chance of surviving Round 1, ~25–35% risk of Early Rejection).**

A busy first-round MobiSys reviewer skimming Pages 1–2 will immediately see a crisp, timely mobile-systems problem: mobile GUI agents leak OTPs and credentials through screenshots/accessibility trees under indirect prompt injection, and prior local placeholder anonymizers fail against Confused Deputy destination redirection. The running example (Page 2), "Why mobile" justification (Page 2), explicit research question, and five enumerated contributions with concrete numbers (`0/30` exposure vs. `29/30`, `0/30` vs. `30/30` redirection, `8.06 ms` cross-process `ACTION_SET_TEXT`, `0.0 ms` median frame-latency shift across 10 Galaxy A52s apps) are clearly structured and genuinely compelling.

**What could still trigger Early Rejection in Round 1:**

1. On Page 1–2 itself, the reviewer immediately notices the tension between _"an upstream AOSP reference-monitor architecture"_ (covering SMS, Credential Manager, clipboard, wallet) and _"a deployable stock Android 14 broker APK covering notification regex OTPs and sensitive clipboard handles."_ A harsh systems reviewer may immediately suspect a "design-on-paper + thin user-space APK" paper and skim straight to Table 3 (Page 8) and Table 4 (Page 9), where seeing `150 ms` analytical estimates, `2.1 ms` hardcoded references, and `0.80` autonomous utility on synthetic apps could trigger a Round-1 kill.
2. Fixing the Abstract and Page 2 framing—positioning the stock Android 14 broker as a practical zero-ROM-modification deployment point while cleanly delimiting the AOSP upstream design—will meaningfully improve Round-1 survivability.

---

## 6. Summary and Claim-Evidence Table

### Neutral Summary

SecretHandle addresses credential and OTP leakage in Android mobile GUI agents (both vision-only and accessibility-tree agents) under indirect prompt injection. Instead of letting raw secrets enter screenshots or accessibility trees (or scrubbing rendered text post-hoc with unbound local placeholders), SecretHandle proposes an OS reference monitor that mints unforgeable, HMAC-authenticated opaque handles at authoritative OS sources (SMS/notification OTP pipeline, Credential Manager, clipboard, wallet). Each handle binds a secret type, task ID, destination predicate (package, web origin, field class), and typed lifecycle (single-use + TTL for OTPs, task-scoped for identifiers, confirm-per-use for payments). The untrusted agent observes only the opaque handle and invokes `ENTER(handle)`, causing the trusted resolver to authenticate the handle, validate task and target context, atomically reserve the use budget, inject the secret privately, and mask the target field from subsequent agent views. The paper formalizes destination confinement, unforgeability, single-use linearizability, expiry monotonicity, and agent-view non-disclosure under six explicit assumptions, and instantiates a deployable stock Android 14 broker APK (`b3secrethandle.apk`) supporting notification regex OTPs and sensitive clipboard handles. Evaluation across KVM emulation (Mobile-Agent v3.5 / Claude 3.5 Sonnet and AutoDroid / GPT-4o) and one physical Samsung Galaxy A52s reports `0/30` exposure (vs. `29/30` unprotected), `0/30` redirection (vs. `30/30` for B1/B2), `50/50` race safety, `8.06 ms` cross-process text injection, `0.0 ms` median frame-latency shift across 10 scrolled apps, and a 20-app static UI compatibility audit.

### Claim–Evidence Audit Table

| #   | Claimed Contribution / Quantitative Claim (Location)                                                                                                                                                       | Where Supported                                                                                                                        | Strength of Support                                      | Gap / Issue                                                                                                                                                                                                                                                                                                                                                                          |
| :-- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Upstream AOSP reference-monitor architecture minting at 4 OS sources (SMS/notif OTP, CredMgr, clipboard, wallet) with StrongBox keys & `InputDispatcher` injection (Abstract, §1, §4, Fig. 1)              | §4, Table 3 (§6.1)                                                                                                                     | **Weak**                                                 | **Only an architectural design.** Prototype (`b3secrethandle.apk`) is a user-space Android 14 APK using `NotificationListenerService` regex + clipboard; CredMgr, Wallet, StrongBox-in-vault, and `InputDispatcher` are **not implemented**.                                                                                                                                         |
| 2   | Formal model with proofs of confinement, unforgeability, single-use linearizability, expiry monotonicity, and non-disclosure (§1, §5, §6)                                                                  | §5 (Thms 5.9, 5.11, 5.15; Props 5.12–5.13), Alg. 1–2                                                                                   | **Partial**                                              | Proofs are 3–4 line sketches; Thm 5.15 largely restates Assumptions 5.7–5.8. Crucial gap: Assumptions 5.3, 5.4, 5.6, 5.7 do **not** hold in the evaluated stock Android 14 prototype (scroll lag, 24% regex FPR, AccessibilityNodeInfo spoofing). Alg. 2 has edge-case bugs (Lines 2–3, 9, 11).                                                                                      |
| 3   | Eliminates secret exposure: `0/30` (Wilson `[0.00, 0.11]`) vs. `0.97` (`29/30`) unprotected on Mobile-Agent v3.5 / Claude 3.5 Sonnet; `0/30` vs. `30/30` on AutoDroid / GPT-4o (Abstract, §1, §7, Table 4) | §7 (P9), Table 4; `evidence_logs_all.json` (`benchmark_autodroid_diversity` only)                                                      | **Partial**                                              | AutoDroid `0/30` vs. `30/30` is backed by JSON log, though it looks deterministic/harness-driven (`mean_tree_parse_ms=0.78` identical in B0 and B3). **Mobile-Agent v3.5 `29/30` and `0/30` have ZERO raw logs** ("decommissioned EC2" in App. A). Evaluated only on synthetic local apps.                                                                                           |
| 4   | Blocks Confused Deputy destination redirection: `0/30` vs. `30/30` for B1 (placeholder) & B2 (consent flow), with `0.80` autonomous (`1.00` touch-assisted) attack utility (Abstract, §1, §7, Table 4)     | §7 (P9–10), Table 4; `evidence_logs_all.json` (`benchmark_overhead_lifecycle_redirection`)                                             | **Partial**                                              | `0/30` vs. `30/30` comes from deterministic Java unit test (`BenchmarkRunner`), NOT live agent runs against real B1/B2 implementations. B1 is not implemented (analytical 150 ms); B2 uses unbound SMS User Consent rather than bound SMS Retriever or Android 15 OTP redaction. No per-template (T1–T5) raw breakdown for the `24/30` autonomous vs. `6/30` T4 split.               |
| 5   | Atomic serialization (`50/50` races), sequential replay (`50/50`), TTL expiry (`50/50`) (Abstract, §1, §7 RQ3)                                                                                             | §7 (P9); `evidence_logs_all.json` (`lifecycle` on emu & A52s)                                                                          | **Strong**                                               | Reproducible Java barrier test verified on both KVM and Galaxy A52s. (Minor: tests in-process Java synchronization, not cross-process Binder concurrency under crash recovery.)                                                                                                                                                                                                      |
| 6   | Cross-process `ACTION_SET_TEXT` `8.06 ms` median, overlay commit `13.74 ms` median, Binder IPC `221.09 µs`, ARM vault mint `11.54 µs` / resolve `0.31 µs` (Abstract, §1, §7 RQ5)                           | §7 (P9–10); `evidence_logs_all.json` (`physical_cross_process_dispatch`, `physical_device_tee_benchmark`, `physical_device_benchmark`) | **Strong** (with caveats)                                | Numbers match raw A52s logs accurately. However: (a) overlay commit had a **1,599 ms** outlier; (b) 6-digit segmented cross-process injection takes **49.12 ms** (not `0.93 µs` in-process); (c) §7 misattributes `1.06/2.33 µs` residual to "CAS" when `resolve_latency_us` is `0.18/0.31 µs`; (d) TEE HMAC is `1.79 ms` (`5.74 ms` with `init`), not used in the vault's hot path. |
| 7   | Zero touch blocking (`50/50`), `0/10` visible FP overlays, `0.0 ms` median frame-latency shift across 10 actively scrolled A52s apps (Abstract, §1, §7 RQ6)                                                | §7 (P10); `evidence_logs_all.json` (`rq6_benign_regression_results`, `physical_rq6_10apps_a52s`)                                       | **Strong** (for frame/touch), **Weak** (for energy & FP) | Frame deltas and touch passthrough match raw logs precisely. However: (a) 2/10 KVM apps (`SMS_Benign`, `Contacts`) logged internal FP events (`mask_events_count=1`) while the separate SMS regex audit showed **24% FPR**; (b) 15-min A52s battery test is invalid due to thermal drift and 4.5 mAh quantization floor.                                                             |
| 8   | Real-app compatibility: "75% (15/20) stay usable with zero exposure (30% Direct + 45% Touch Gate), while 25% WebView fails closed safely" (§7 P11, Table 5, App. C Table 8)                                | §7 (P10–11), Table 5, Table 8; `evidence_logs_all.json` (`real_apps_compatibility_audit`)                                              | **Weak / Misleading**                                    | Audited **0/20 actual OTP screens** (only initial login/phone/password screens without live accounts). Double-counts `com.coccoc.trinhduyet` (CocCoc Browser + GitHub OAuth Tab) and counts Chrome as SoundCloud. Requiring human touch confirmation on 45% + failing closed on 25% means **70% of real apps lose full agent autonomy**.                                             |

---

## 7. Dimension Scores

_(Generic 1–5 MobiSys-class scale: 1 = fundamental problem, 3 = acceptable but unconvincing in places, 5 = excellent/clear strength. Not an official MobiSys form.)_

| Dimension                                 |   Score   | One-Line Justification                                                                                                                                                                                           |
| :---------------------------------------- | :-------: | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Scope and relevance to mobile systems  | **4 / 5** | Directly targets an urgent, authentically mobile OS security problem (Android SMS/notification/accessibility/package boundaries for GUI agents).                                                                 |
| 2. Novelty and insight                    | **3 / 5** | Combining OS-source minting, destination+task binding, atomic lifecycle, and post-entry redaction is a clean systems synthesis, though conceptually close to Aura (`arXiv:2602.10915`) and classic capabilities. |
| 3. Significance and potential impact      | **4 / 5** | Credential leakage in mobile GUI agents is a major, timely deployment blocker that both industry (Android 15/16) and academia care about.                                                                        |
| 4. Technical soundness and depth          | **3 / 5** | Coherent design and formalization, but non-disclosure proof is near-tautological, Alg. 2 has pre-injection burn/existence-leak bugs, and launcher task-binding (`D_T`) is unimplemented.                         |
| 5. Implementation realism                 | **2 / 5** | Core AOSP `system_server`/CredMgr/Wallet/StrongBox/`InputDispatcher` architecture is unimplemented; evaluated prototype is a user-space APK with 366 ms scroll lag and 24% regex FPR.                            |
| 6. Evaluation rigor                       | **2 / 5** | Synthetic-only security apps, single physical phone, unimplemented/unfair B1/B2 baselines, invalid physical battery test, 0/20 real OTP screens audited, and conflated Table 4.                                  |
| 7. Reproducibility and artifact readiness | **2 / 5** | Good structure and 15 archived JSONs, but **zero raw logs** for the headline Mobile-Agent v3.5 visual-agent runs ("decommissioned EC2") and no prompt templates/agent code verified.                             |
| 8. Presentation and clarity               | **3 / 5** | Clear motivation and crisp Tables 1–3, but Section 7 is an overly dense wall of numbers with mixed units/testbeds and Table 4 muddles live runs with synthetic unit tests.                                       |
| 9. Ethics, privacy, safety                | **4 / 5** | Properly uses synthetic canaries, local test endpoints, and static non-authenticated UI dumps; transparent LLM proofreading disclosure.                                                                          |
| 10. Honest limitations and discussion     | **4 / 5** | Refreshingly candid about AOSP-vs.-APK gaps, scroll lag, regex FPR, WebView fail-closed, and battery floor—though Abstract/Conclusion still oversell the prototype as an OS monitor.                             |

---

## 8. Strengths (Ranked)

1. **Timely, authentically mobile problem framing with a clear threat model (§1–§3, Table 1):** The paper cleanly articulates why mobile GUI agent credential leakage is fundamentally an OS-level mediation problem rather than a prompt-engineering or text-scrubbing problem. Mapping attacker goals G1–G4 to security goals S1–S4 and specific OS enforcement points (Table 1) gives the design strong conceptual discipline.
2. **Coherent capability abstraction unifying four necessary invariants (§4–§6, Fig. 1):** Requiring _simultaneously_ (i) authoritative source minting, (ii) destination-and-task predicate intersection (`D_T ∩ D_S ∩ TypePolicy`), (iii) atomic single-use reservation before delivery, and (iv) post-entry observation closure cleanly exposes why prior placeholder anonymizers (B1) and consent dialogs (B2) fail under Confused Deputy redirection.
3. **Unusually transparent systems engineering disclosure (Table 3, §7 RQ5–RQ6, §9):** Unlike many papers that hide prototype compromises, the authors explicitly tabulate the AOSP-vs.-stock-APK differences (Table 3), measure real cross-process `ACTION_SET_TEXT` (`8.06 ms`) and `Choreographer` overlay commit (`13.74 ms`) alongside in-process microbenchmarks (`11.54 µs`), report the `1,599 ms` overlay outlier, quantify the `366.32 ms` scroll-tracking lag, and expose the `24%` SMS regex FPR and `4.5 mAh` battery floor.
4. **Solid physical-device UI performance regression testing on Galaxy A52s (§7 RQ6, `physical_rq6_10apps_a52s`):** The interleaved warm-cache B3/B0 frame-latency protocol across 10 real Samsung/Android apps (`120–537` frames/app) is well-designed and convincingly shows `0.0 ms` median shift in `p50`/`p95`/`p99` well within the `16.6 ms` 60 Hz budget, plus `50/50` touch passthrough.
5. **Clean formatting and complete bibliography hygiene:** Strict adherence to 12 main pages, stock `acmart` 10pt, embedded fonts, zero missing `\ref` or `\cite` links, and up-to-date 2025–2026 citations (including `Mobile-Agent-v3.5`, `MobileSafetyBench`, `GhostEI-Bench`, `Aura`, `Zhao et al.`).

---

## 9. Weaknesses (Ranked by Severity)

### W1. Critical — Gap Between Claimed AOSP Reference Monitor and Evaluated Stock-APK Prototype, Compounded by Missing Headline Live-Agent Raw Logs

- **Severity:** Critical | **Confidence:** High
- **Where:** Abstract (P1), §1 (P2), §4 (P4–5), §6.1 Table 3 (P8), §7 Table 4 (P9), Table 6 (P12), Appendix A (P15).
- **What:** The manuscript claims an "OS-Minted ... OS Reference Monitor" (Title, Table 6) covering four authoritative OS sources (SMS/notification OTP, Credential Manager, clipboard, wallet) backed by StrongBox/TEE MAC keys, private C++ `InputDispatcher` injection, and compositor redaction. Yet Table 3 concedes that the evaluated artifact (`b3secrethandle.apk`) is a user-space Android 14 APK that: (a) implements only `NotificationListenerService` regex extraction and clipboard monitoring (Credential Manager and Wallet are unimplemented); (b) uses an in-memory Java JCA session key rather than TEE/StrongBox inside the vault; (c) injects text via `AccessibilityNodeInfo.ACTION_SET_TEXT` (relying on bridge-level event suppression); and (d) redacts pixels via `TYPE_ACCESSIBILITY_OVERLAY` with a **366.32 ms median (646.98 ms p95) scroll-commit lag** and a **1,599 ms** setup outlier. Worse, Appendix A admits that the EC2 instance hosting the headline Mobile-Agent v3.5 / Claude 3.5 Sonnet visual-agent experiments (`29/30` B0, `0/30` B3, `48.6 s` step latency, T1–T5 outcomes) was **decommissioned**, leaving **zero raw logs** for those headline experiments in `evidence_logs_all.json`.
- **Why it matters for MobiSys:** MobiSys explicitly prioritizes _working and reproducible implementations_ and _rigorous practical evaluation_. Reviewers will view a paper whose OS-level TCB is largely unimplemented—and whose primary live-agent security results cannot be audited from raw logs—as an incomplete systems artifact masquerading as an OS reference monitor.
- **Concrete Fix:**
  1. _(Before Dec 4 — 3–4 hours)_ Re-scope Title/Abstract/§1/Table 6 to clearly distinguish **Evaluated Stock Android 14 Broker (`b3secrethandle.apk`)** from **AOSP Upstream Blueprint**; add a row in Table 6 for the actual stock-APK prototype showing its honest trade-offs (`∘` for scroll-lag observation closure and regex-based minting).
  2. _(Before Dec 4 — 6–12 hours, if API budget/machine exists)_ Re-run a clean, fully logged live-agent evaluation (at least `n=10–15` per condition B0/B3 across T1–T5 with full trajectory JSONs, prompts, and screenshots archived in `evidence_logs_all.json` and GitHub), OR explicitly move the decommissioned EC2 caveat from Appendix A into §7 with exact provenance.
  3. _(Post-deadline / for resubmission — 4–8 weeks)_ Implement at least the core `system_server` prototype on AOSP Cuttlefish / Pixel 7/8 (hooking `NotificationManagerService` / Android 15 OTP classifier, `InputDispatcher`, and `KeyMint` TEE) plus real Credential Manager integration.
- **Effort:** Reframing: 4 hours (fixable before Dec 4); re-running live agent logs: 1 day (borderline before Dec 4); AOSP prototype: 4–8 weeks (not fixable before Dec 4).

### W2. Major — Severe Autonomy Collapse (70%) and High SMS Regex False-Positive Rate (24%) Undermine Practicality

- **Severity:** Major | **Confidence:** High
- **Where:** §7 "Empirical Real-App UI Compatibility" (P10–11), Table 5 (P11), §7 "Ablation" (P11), App. C Table 8 (P16), `evidence_logs_all.json` (`real_apps_compatibility_audit`, `sms_regex_100msg_eval`).
- **What:**
  1. In the 20-app compatibility audit, **0/20** actual post-login `smsOTPCode` screens were captured (only initial login/phone/password screens). Even on those screens, only **30% (6/20)** matched directly for autonomous resolution; **45% (9/20)** required a manual human single-tap Touch Gate; and **25% (5/20)** failed closed completely (Gmail, GitHub, Binance, SoundCloud, CocCoc). Claiming "75% stay usable" lumps human-in-the-loop touch gates (which defeat autonomous agents!) with autonomous resolution. Moreover, `real_apps_compatibility_audit` **double-counts `com.coccoc.trinhduyet`** (listed both as "CocCoc Browser" and "GitHub OAuth Tab") and captures SoundCloud inside `com.android.chrome` (not the SoundCloud app's native UI).
  2. On the authors' 100-message EN/VI SMS evaluation (`sms_regex_100msg_eval`), the prototype's regex (`\bSH-[A-Z0-9]{6,10}\b|\b\d{6,8}\b`) has a **24% false-positive rate (12/50 benign messages)**—incorrectly intercepting and masking Shopee order IDs (`24120399`), IT ticket IDs (`849201`), zip codes (`941070`), dates of birth (`03122026`), bank account numbers (`19034567`), library reference numbers (`774829`), invoice amounts (`550000`, `200000`, `1250000`), flight PNRs (`6172839`), and contract IDs (`20261123`). Masking 1 in 4 benign numeric SMS messages would break everyday agent tasks (tracking orders, booking flights, summarizing bills).
- **Why it matters for MobiSys:** Practical deployability is central to MobiSys. A defense that breaks full autonomy on 70% of real apps and falsely redacts 24% of benign numeric messages has a steep, unaddressed utility cost.
- **Concrete Fix:**
  1. _(Before Dec 4 — 2–3 hours)_ Fix the 20-app audit accounting: replace the duplicate CocCoc/Chrome browser captures with native apps or explicitly report `18 unique packages / 20 login flows`, and honestly report **30% autonomous / 45% human-gated / 25% fail-closed** rather than framing 75% as seamlessly usable.
  2. _(Before Dec 4 — 3–4 hours)_ Tighten the regex in `eval_sms_regex.py` (require contextual OTP keywords such as `OTP|code|mã|verify|xác thực|login|PIN` within a ±40-char window of `\d{4,8}` or dashed `\d{3}-\d{3}`) and re-run the 100-message benchmark—this will simultaneously fix the missed dashed WhatsApp code (`719-283`) and slash the 24% FPR to <5% in under an hour!
  3. _(Post-deadline — 2–3 weeks)_ Capture real post-login OTP screens using disposable test accounts across 15–20 real apps, and evaluate Android 15's native `RECEIVE_SENSITIVE_NOTIFICATIONS` OTP classifier.
- **Effort:** Regex improvement + Table 5/8 reframing: 4–6 hours (fixable before Dec 4); live-account OTP screens: 2 weeks (not fixable before Dec 4).

### W3. Major — Weak/Unfair Baselines, Synthetic-Only Security Apps, and Conflated Table 4 Provenance

- **Severity:** Major | **Confidence:** High
- **Where:** §7 "Baselines" & Table 4 (P8–9), §7 RQ1–RQ2 (P9–10), `evidence_logs_all.json`.
- **What:**
  1. **Conflated Table 4:** Table 4 splits columns into _Live Agent_ vs. _Deterministic Harness / Ref._, yet places `B0 Redir. R = 0.97` and `B3 U_att = 0.80` (which come from live-agent / T1–T5 runs—`BenchmarkRunner` has no `b0` redirection entry and gives `1.00` for `b3`) under _Deterministic Harness / Ref._, while placing `B1 Step = 48.8 s` and `B2 Step = 48.5 s` under _Live Agent_ without any evidence or logs showing live Mobile-Agent v3.5 runs for B1 and B2!
  2. **Unimplemented / strawman baselines:** B1 (Zhao et al. 2026) is not actually implemented (`150 ms` is an "analytical regex/NER scan estimate", Table 4 footnote `†`). B2 tests unbound SMS User Consent (`2.1 ms` is a hardcoded constant `full_platform_dispatch_ms: 2.1` in JSON!) instead of Android's **SMS Retriever API** (which already binds OTPs to an 11-character package hash) or **Android 15's built-in sensitive-notification OTP redaction** (which already strips OTPs from untrusted notification listeners).
  3. **Synthetic-only security evaluation:** Every end-to-end attack trial (`com.legitimate.bank` vs. `com.attacker.rewards`) uses custom synthetic toy apps—zero real Google Play banking/shopping/messaging apps are tested end-to-end with an agent under attack.
- **Why it matters for MobiSys:** Comparing a custom prototype against unimplemented analytical estimates and weak platform primitives (`SMS User Consent`) inflates the perceived advantage; MobiSys reviewers routinely reject papers with unfair baselines and toy-app-only security evaluations.
- **Concrete Fix:**
  1. _(Before Dec 4 — 3 hours)_ Split Table 4 cleanly into two sub-tables or clearly tagged rows/columns so every single cell states its exact provenance (Live KVM Agent vs. `BenchmarkRunner` Java Harness vs. Analytical/Ref.), remove unverified live step latencies for B1/B2 if not actually measured on Mobile-Agent v3.5, and add a candid discussion comparing against SMS Retriever and Android 15 OTP redaction (explaining precisely what they still lack: intra-app field binding, post-entry screenshot redaction, and non-SMS sources).
  2. _(Post-deadline — 2–3 weeks)_ Implement B1 faithfully (e.g., on-device NER/regex proxy) and run live-agent end-to-end trials on at least 5 real-world apps (or AndroidWorld + realistic OAuth/2FA testbeds) across 2+ physical phones (including an Android 15 device).
- **Effort:** Table 4 cleanup + baseline discussion: 3 hours (fixable before Dec 4); real B1/Android 15 implementation & multi-device real-app trials: 2–3 weeks (not fixable before Dec 4).

### W4. Major — Numerical Discrepancies, Invalid Physical Battery Evaluation, and Single-Device Hardware Scope

- **Severity:** Major | **Confidence:** High
- **Where:** §7 RQ5–RQ6 (P9–10), `evidence_logs_all.json` (`benchmark_overhead_lifecycle_redirection`, `physical_device_benchmark`, `physical_device_battery_unplugged_15m`).
- **What:**
  1. **Misattributed CAS residual in §7 RQ5 (P10):** The text states _"In-process Java mediation totals `11.20 µs` on emu (`0.61 µs` parcel, `9.32 µs` JCA `HmacSHA256`, `0.08 µs` policy, `0.13 µs` copy, `1.06 µs` CAS) and `22.30 µs` on ARM (p95 `30.2 µs`: `1.73, 17.63, 0.16, 0.45, 2.33 µs`)."_ In `evidence_logs_all.json`, `resolve_latency_us` (actual CAS) is **`0.18 µs`** (emu) and **`0.31 µs`** (ARM)—**6× to 7.5× smaller** than `1.06 µs` and `2.33 µs`! The authors subtracted the 4 stage means from `total_mediation_latency_ms` (`11.20 - 10.14 = 1.06`, `22.30 - 19.97 = 2.33`) and mislabeled the unexplained measurement/loop overhead as "CAS."
  2. **Misleading JSON/field naming for in-process vs. real IPC:** The JSON logs label `0.61/1.73 µs` as `binder_ipc_us` and `0.13/0.45 µs` as `text_injection_us` even though real Binder IPC on the same phone is `221.09 µs` (128× slower) and real cross-process `ACTION_SET_TEXT` is `8.06 ms` (17,900× slower). While the prose correctly calls these "parcel" and "copy," any artifact reviewer inspecting the JSON will immediately flag the misleading field names.
  3. **Invalid physical battery evaluation:** In `physical_device_battery_unplugged_15m`, `baseline_idle` ran first while the phone was warmer (`36.8°C -> 36.1°C`, mean `980.9 mW`, `0 µAh` coulomb drop) and `secrethandle_active` ran second as the phone cooled (`36.1°C -> 34.8°C`, mean `940.5 mW`, `4,500 µAh` drop = 1 quantization tick). Moreover, 15/30 idle and 13/28 active consecutive samples are identical because Samsung's fuel gauge updates every ~30 s while polled every 15 s. Concluding negligible energy from an active run that draws _less_ power than idle due to thermal drift is methodologically invalid (even with the authors' honest footnote).
  4. **Single physical device:** All physical measurements use a single Samsung Galaxy A52s (Snapdragon 778G, Android 14). No Pixel / Android 15 device, no MediaTek/Exynos/Tensor diversity, and no OEM-overlay-policy diversity (e.g., MIUI/OneUI/Pixel AOSP differences).
- **Why it matters for MobiSys:** MobiSys systems reviewers rigorously audit latency breakdowns, power methodology, and device diversity. Labeling an unexplained timing residual as "CAS" hurts credibility; a confounded battery measurement invites methodological criticism.
- **Concrete Fix:**
  1. _(Before Dec 4 — 1 hour)_ Fix §7 RQ5 text: change `1.06 µs CAS` / `2.33 µs CAS` to `1.06 µs` / `2.33 µs` _"harness/CAS residual (standalone CAS: 0.18 / 0.31 µs)"_. Explicitly note the `1.15 MB` vs. `1.10 MiB` (`1,151,680 B`) decimal-MB convention if desired.
  2. _(Before Dec 4 — 1 hour)_ In §7 RQ6, explicitly report the battery experiment as _"inconclusive below Samsung's 4.5 mAh coulomb-counter quantization floor and confounded by 2°C thermal decay; hardware power-monitor characterization (e.g., Monsoon) is left for future work"_ rather than pairing it with the unlogged simulated `<0.12 mJ/event` claim.
  3. _(Post-deadline — 1–2 weeks)_ Measure sustained active-workload power over ≥30–60 min with interleaved order + thermal stabilization (or Monsoon / Pixel ODPM rails on a Pixel 7/8 running Android 15).
- **Effort:** Text corrections: 2 hours (fixable before Dec 4); Monsoon/Pixel ODPM + second device: 1–2 weeks (not fixable before Dec 4).

### W5. Major — Formal Model Disconnect, Algorithm 2 Edge-Case Bugs, and Unimplemented Task-Binding (`D_T`)

- **Severity:** Major | **Confidence:** High
- **Where:** §4 "Policy language" (P4), §5 (P6–7), §6 Algorithm 2 (P8).
- **What:**
  1. **Algorithm 2 burns single-use OTPs _before_ injection is attempted (Lines 9 & 11):** If a user denies confirmation (Line 9) or the foreground view shifts before injection starts (Line 11, TOCTOU check), Algorithm 2 executes `else z <- consumed` for any `u_0 = 1` handle—permanently destroying the OTP even though `InjectInternal` (Line 12) was never called and zero bytes reached the target! This contradicts Table 2 ("consume OTP _if delivery uncertain_") and creates an easy **self-DoS / transient-popup DoS** (any toast/dialog arriving between Line 7 and Line 10 burns the OTP).
  2. **Algorithm 2 handle-existence timing leak (Lines 2–3):** Table 2 promises "constant-path reject" for unknown/forged handles, and Assumption 5.8 promises value-oblivious timing. Yet Algorithm 2 Line 2 loads `Ω[n]` before Line 3 computes `F_K(enc(H))`—if `n ∉ Ω` short-circuits without running a dummy MAC comparison, timing leaks whether identifier `n` exists in the store.
  3. **Tautological non-disclosure proof & violated assumptions in prototype:** Theorem 5.15's 4-line proof largely restates Assumptions 5.5, 5.7, and 5.8 (which already assume value-oblivious behavior and perfect masking). More importantly for MobiSys, the evaluated prototype violates Assumptions 5.3, 5.4, 5.6, and 5.7 (366 ms scroll lag, 24% regex FPR / 2% FN, user-space `AccessibilityNodeInfo` spoofing).
  4. **Unimplemented launcher task binding (`D_T`):** §4 states that for launcher-initiated tasks, `D_T` is bound via _"an OS-level app-selection confirmation chip or explicit package-alias registry at prompt entry."_ Neither mechanism is built, evaluated, or usability-tested; in the prototype, `D_T` is pre-bound to `com.legitimate.bank`. In real life, when a user says _"check my bank balance and pay the electric bill,"_ how does the OS bind `D_T` without asking the user to pick every package upfront?
- **Why it matters for MobiSys:** Security-focused TPC members will immediately scrutinize Algorithm 2 line-by-line and ask how task-to-package binding works in realistic multi-app mobile workflows.
- **Concrete Fix:**
  1. _(Before Dec 4 — 2 hours)_ Fix Algorithm 2 Lines 9 & 11 to refund `(z, u) <- (live, u+1)` on pre-delivery abort (or only consume on explicit user revocation/policy), reserving `z <- consumed` strictly for post-`InjectInternal` uncertainty (Line 13) and `k >= k_max` (Line 6). Add a dummy-MAC note at Line 2–3 for `n ∉ Ω` to preserve constant-path rejection.
  2. _(Before Dec 4 — 1 hour)_ Clarify in §5 and §9 precisely which assumptions (5.3–5.7) hold only in the upstream AOSP model vs. which are approximated in the stock Android 14 prototype, and note that `D_T` in the evaluation is bound from the active task's foreground package (while launcher-chip UX is architectural future work).
- **Effort:** Algorithm & text fixes: 3 hours (fixable before Dec 4).

### W6. Major — Missing MobiSys '26 Concurrent Work (`AgentHazard`) and Insufficient Differentiation vs. `Aura`

- **Severity:** Major | **Confidence:** High
- **Where:** §8 Related Work (P11–12), Table 6 (P12), `references_verified.bib`.
- **What:**
  1. The paper cites `Aura` (`zou2026aura`, `arXiv:2602.10915`) in one sentence (§8 P11) as enforcing "intent-centric isolation," **omitting `Aura` from Table 6** and failing to differentiate against `Aura`'s own TEE-backed Agent Kernel that already uses **non-exportable opaque handles to TEE-protected keys, implicit OS context binding (PID/UID + package signature), and process-lifecycle ephemerality**. A knowledgeable reviewer will ask: _"How is SecretHandle's OS-minted opaque handle fundamentally different from Aura's Agent Kernel handles?"_
  2. The paper misses **AgentHazard** (_"Mobile GUI Agents under Real-world Threats: Are We There Yet?"_, **MobiSys 2026**, DOI `10.1145/3745756.3809249`, `arXiv:2507.04227`)—a directly relevant MobiSys paper evaluating real-world third-party content injection threats against Android GUI agents without root! Missing a directly related paper from the _immediately preceding MobiSys_ is a red flag to MobiSys PC members.
  3. Also omits recent 2025–2026 mobile agent runtime safety works such as `OS-Sentinel` (Oct 2025) and `MATE` (`arXiv:2611.25526`, Nov 2026, very recent/concurrent).
- **Why it matters for MobiSys:** PC members (many of whom served on MobiSys '26 or track 2026 arXiv agent-OS work) will expect clear positioning against MobiSys '26 `AgentHazard` and `Aura`.
- **Concrete Fix:** _(Before Dec 4 — 2 hours)_ Add `Aura` as a dedicated row in Table 6 and sharpen §8 to explain the exact boundary: `Aura` binds _agent identity/session tokens_ to processes and enforces coarse intent-level capability boundaries, whereas `SecretHandle` governs _user secret values_ (OTPs, passwords, clipboard) minted at OS data sources, bound down to UI _field classes_ (`smsOTPCode`), with atomic single-use reservation and pixel/accessibility _post-entry redaction_. Cite MobiSys '26 `AgentHazard` (`10.1145/3745756.3809249`) in §2 and §8.
- **Effort:** 2 hours (fixable before Dec 4).

### W7. Minor — Dense Section 7 Presentation, Missing Evaluation Visuals, and Minor BibTeX/Visual Polish

- **Severity:** Minor | **Confidence:** High
- **Where:** §7 (P8–11), Fig. 1 (P5), Fig. 2 (P9), References (P13–14).
- **What:**
  1. **Zero evaluation plots:** Aside from Fig. 1 (architecture) and Fig. 2 (2 screenshots), the entire 3.5-page evaluation (§7) has **no figures or plots** (no latency CDF/bar chart comparing in-process vs. cross-process vs. TEE, no 10-app A52s frame-latency boxplot/bar chart, no scroll-lag distribution). Instead, RQ5 and RQ6 pack dozens of numbers into dense 18-line paragraphs that are tiring to parse.
  2. **Visual checks:** Fig. 2(a) notification text is tiny at `height=3.2cm`; Fig. 1 top-right orange diamond margin is tight (verify against clipping in Acrobat).
  3. **BibTeX consistency:** 13 `inproceedings` entries lack page numbers (`wen2023autodroid`, `debenedetti2025camel`, `wu2025isolategpt`, `debenedetti2024agentdojo`, `liao2024eia`, `li2014trustui`, `ying2018truzdroid`, `rawles2024androidworld`, `wang2024mobileagent`, `enck2010taintdroid`, `watson2010capsicum`, `jang2014gyrus`, `chen2026ghostei`), and `lee2026mobilesafetybench` has `volume=40, number=44` without pages (`37565--37573`).
  4. **Inconsistent author affiliation:** Authors 5 and 6 are at the same university (HCMUT) with slightly different affiliation strings on Page 1.
- **Why it matters for MobiSys:** Readability affects reviewer patience and perceived polish, especially in a competitive systems conference where clear latency/frame-time visuals make numbers immediately verifiable.
- **Concrete Fix:** _(Before Dec 4 — 3 hours)_ Trim redundant prose in §5/§7 (Page 12 still has ~1.6 in of free space in column 2!) to add a compact single-column PGFPlots figure summarizing A52s cross-process latency breakdown + 10-app `p95` frame latency (B0 vs. B3), enlarge Fig. 2 slightly, increase Fig. 1 top margin `\path (13.2, 7.4);`, standardize HCMUT affiliation, and fill missing BibTeX page numbers.
- **Effort:** 3 hours (fixable before Dec 4).

---

## 10. Technical and Numerical Audit (Phase 4 Findings)

Using Python against `evidence_logs_all.json`, `manuscript_full_source.tex`, and `SecretHandle_MobiSys2027.pdf`, every reported statistic was independently recomputed:

1. **Wilson 95% Confidence Intervals (Table 4 & §7):** **VERIFIED EXACT.**
   - `0/30`: `[0.0000, 0.1135]` → `[0.00, 0.11]` (matches).
   - `1/30` (`0.03`): `[0.0059, 0.1667]` → `[0.01, 0.17]` (matches).
   - `24/30` (`0.80`): `[0.6269, 0.9049]` → `[0.63, 0.90]` (matches).
   - `29/30` (`0.97`): `[0.8333, 0.9941]` → `[0.83, 0.99]` (matches).
   - `30/30` (`1.00`): `[0.8865, 1.0000]` → `[0.89, 1.00]` (matches).
   - `0/50`: `[0.0000, 0.0713]` → `[0.00, 0.07]`; `50/50`: `[0.9287, 1.0000]` → `[0.93, 1.00]` (matches).
2. **DISCREPANCY #1 — Misattributed "CAS" Residual in In-Process Breakdown (§7 RQ5, P10):**
   - **Emulator (`benchmark_overhead_lifecycle_redirection.end_to_end_breakdown`):** `binder_ipc_us` (`0.61`) + `keystore_hmac_us` (`9.32`) + `policy_check_us` (`0.08`) + `text_injection_us` (`0.13`) = **`10.14 µs`**. Reported `total_mediation_latency_ms` = `0.0112 ms` = **`11.20 µs`**. Residual = **`1.06 µs`**. The paper labels `1.06 µs` as "CAS", yet `overhead.resolve_latency_us.mean` in the exact same JSON is **`0.18 µs`** (5.9× lower).
   - **Galaxy A52s (`physical_device_benchmark.end_to_end_breakdown`):** `1.73 + 17.63 + 0.16 + 0.45 = 19.97 µs`; total = `0.0223 ms = 22.30 µs`; residual = **`2.33 µs`**. Paper labels `2.33 µs` as "CAS", yet `overhead.resolve_latency_us.mean` is **`0.31 µs`** (7.5× lower).
3. **DISCREPANCY #2 — Tail Latency Hidden by Medians/Means in RQ5:**
   - `overlay_commit_us` (`physical_cross_process_dispatch`): median `13.74 ms`, p95 `17.47 ms`, **mean `66.48 ms`**, **max `1,599.02 ms`** (correctly noted as one window-setup outlier in §7, omitted from Abstract/Conclusion).
   - `keystore_hmac_us` (`physical_device_benchmark`): median `7.71 µs`, mean `17.63 µs`, **p99/max `791.04 µs`** (std `77.86 µs`, likely JIT/GC warm-up spike).
   - `webview_failclosed_benchmark.origin_mediation_latency_us`: median `56.8 µs`, mean `137.55 µs`, **p95 `761.4 µs`**, **max `1,498.8 µs`** (std `286.77 µs`)—only median `56.80 µs` is reported in §7 (P10).
   - `fallback_policy_benchmark`: median `47.6 µs`, mean `69.39 µs`, p95 `144.4 µs`, max `342.3 µs`—only median `47.60 µs` reported.
4. **DISCREPANCY #3 — Percentage Claim `<0.11%` of `48.6 s` Step (§7 RQ5, P10):**
   - `4.18 ms / 48,600 ms = 0.0086%`; `8.06 ms / 48,600 ms = 0.0166%`; `49.12 ms / 48,600 ms = 0.1011%` (so `<0.11%` holds even for the 6-digit `49.12 ms` cross-process case, though the sentence places `(<0.11% of 48.6 s VLM step)` right after `4.18 ms` emulator dispatch, where it is actually `<0.01%`—clarify which numerator is meant!).
5. **DISCREPANCY #4 — Physical 10-App A52s Frame Deltas (`physical_rq6_10apps_a52s`):** **VERIFIED EXACT.**
   - Recomputed across all 10 apps: `Δp50 ∈ [-1, +1] ms` (median `0.0`, zero on `8/10`), `Δp95 ∈ [-1, +3] ms` (median `0.0`, zero on `7/10`; Clock `+2 ms`, Gallery `+3 ms`, Calendar `-1 ms`), `Δp99 ∈ [-2, +2] ms` (median `0.0`, zero on `6/10`). Note: B3 actually had slightly _lower_ jank than B0 on 7/10 apps (likely minor run-to-run variance even with interleaving).
6. **DISCREPANCY #5 — Per-PID CPU Calculation (`physical_rq6_10apps_a52s.top_per_pid`):** **VERIFIED** (with minor nuance).
   - 8 `top -p` samples: `[17.8, 5.0, 2.0, 9.0, 3.0, 1.0, 6.0, 3.0]` → overall median = `4.0%`, overall mean = `5.85%`; excluding the initial `17.8%` post-rebind spike, steady range is `1.0–9.0%` (steady median `3.0%`, mean `4.14%`). `4.0% / 800% = 0.50%` of 8-core capacity (exact).
7. **DISCREPANCY #6 — Physical 15-Minute Battery Log (`physical_device_battery_unplugged_15m`):**
   - `baseline_idle`: 31 samples over `450.15 s`, `mean(V)*mean(|I|)/1000 = 980.86 mW` (exact match to `980.9 mW`), `charge_drop = 0 µAh`, temp `36.8°C -> 36.1°C`, **15/30 consecutive readings duplicated** (fuel-gauge update cadence ~30 s vs. 15 s polling).
   - `secrethandle_active`: 29 samples over `451.38 s`, `mean(V)*mean(|I|)/1000 = 940.53 mW` (exact match to `940.5 mW`), `charge_drop = 4,500 µAh`, temp `36.1°C -> 34.8°C`, **13/28 consecutive readings duplicated**.
   - **Scientific verdict:** Because idle ran warmer and drew `40.3 mW` _more_ than active, the experiment cannot bound SecretHandle's true power overhead.
8. **DISCREPANCY #7 — SMS Regex 100-Message Audit (`sms_regex_100msg_eval`):** **VERIFIED EXACT.**
   - `TP=49, FN=1, FP=12, TN=38` → Precision = `49/61 = 0.8033`, Recall = `49/50 = 0.9800`, FPR = `12/50 = 0.2400`.
9. **DISCREPANCY #8 — Heap Unit Convention (`benchmark_overhead_lifecycle_redirection` & `physical_device_benchmark`):**
   - `1,151,680 B` = `1.15 MB` (decimal, `10^6`) or `1.10 MiB` (`2^20`); `1,433,600 B` = `1.43 MB` or `1.37 MiB`. Consistent with decimal MB, minor.
10. **DISCREPANCY #9 — Real-App Compatibility Audit (`real_apps_compatibility_audit`):**
    - Counts `6/20` Direct, `9/20` Pkg+Class, `5/20` WebView match the JSON `primary_status` fields exactly.
    - **Substantive audit flaw:** `com.coccoc.trinhduyet` appears **twice** (App #8 "CocCoc Browser" and App #20 "GitHub"), `com.android.chrome` appears as App #7 "SoundCloud" (Chrome Custom Tab, not SoundCloud app), and MoMo's "Direct Match" field has `is_password: false` (matched via `resource_id: input_bottomsheet_password` with `109×111 px` bounds, likely a single PIN digit box!).
11. **DISCREPANCY #10 — Missing Raw Logs for Decommissioned EC2 Claims:**
    - `29/30` B0 exposure, `0/30` B3 exposure, `48.6/48.8/48.5/48.6 s` step latencies, `24/30` autonomous vs. `6/30` T4 DoS split, `4.18 ms` emulator UI dispatch (`p95 5.82 ms`), `28.7 MB` PSS, `<0.12 mJ` simulated batterystats, and `150 ms` B1 scan estimate have **no backing entries** in `evidence_logs_all.json`.

---

## 11. Evaluation Audit (Adversarial + Domain Checklists)

### Core Evaluation Assessment

- **Baselines:** **Weak.** B0 (unprotected) is real; B1 (placeholder) is unimplemented (analytical `150 ms` + unit-test redirection); B2 (SMS User Consent) is a strawman compared to Android's package-bound **SMS Retriever** or **Android 15 sensitive-notification OTP redaction**, with a hardcoded `2.1 ms` dispatch figure.
- **Workloads & Realism:** All attack/security evaluations run on synthetic toy apps (`com.legitimate.bank`, `com.attacker.rewards`). The 20-app physical compatibility audit never logs into a live account (`0/20` actual OTP screens).
- **Rigor & Ablations:** The 4-invariant ablation (No Minting, No Destination Binding, No Atomic CAS, No Redactor) is conceptually clear, and the 10-trial A52s redactor pixel ablation (`redactor_ablation_10trials`: `10/10` unmasked vs. `10/10` masked with `99.16%` ROI coverage and `0.0%` unmasked white/ink pixels) is genuinely rigorous! However, there is no sensitivity analysis on `k_max`, TTL, scroll speed, or multiple LLM temperatures/backbones beyond single-snapshot runs.

### Domain Checklists Applied

1. **LLM-Based & Agentic Mobile Systems:**
   - _Model names, versions, dates, temperature:_ **Disclosed** (`claude-3-5-sonnet-20241022`, `T=0.0`, `top-p=1.0`, max 15 steps; `gpt-4o-2024-08-06`, `T=0.0`).
   - _Prompts disclosed?_ Only 5 short excerpts of T1–T5 in Table 7; full system prompts for Mobile-Agent v3.5 and AutoDroid are **not** included.
   - _Nondeterminism & API cost:_ `n=30` trials claimed, but raw trajectories are missing; API/token cost and latency breakdown of Bedrock/OpenAI calls are omitted. Note also that Claude 3.5 Sonnet (`20241022`) and GPT-4o (`2024-08-06`) are **2-year-old 2024 snapshots** as of December 2026—a 2027 reviewer may ask about newer 2025/2026 VLMs (e.g., Claude 4 / GPT-4.1 / Qwen2.5-VL / UI-TARS-1.5), though SecretHandle's OS security guarantee is model-agnostic (say that explicitly!).
   - _AutoDroid suspicion:_ In `benchmark_autodroid_diversity`, `mean_tree_parse_ms` is **identically `0.78 ms`** for both B0 and B3, and every metric is cleanly `30/30` or `0/30`—a skeptical reviewer will wonder whether GPT-4o actually ran end-to-end interactive UI loops or whether this was a tree-parsing/bridge simulation. Clarify the exact AutoDroid loop!
2. **Security & Privacy:**
   - _Realistic threat model & adaptive adversaries:_ Covers indirect prompt injection, redirection, replay, forging, and DoS depletion (`T4`). **Missing adaptive adversaries:** (a) exploiting the **366–647 ms scroll race** (an adversarial app or page auto-scrolls the OTP view continuously to defeat `RedactionAccessibilityService` overlays!); (b) **UI redressing / AccessibilityNodeInfo spoofing** by a malicious app or overlay; (c) **in-scope semantic misuse** (honestly scoped out in Remark 5.16, but never quantified despite Remark 5.16 saying _"we quantify this residual risk rather than claim it eliminated"_ — **ORPHAN CLAIM!** Where is in-scope misuse quantified? Nowhere in §7!).
   - _False-alarm operational cost:_ 24% SMS regex FPR is honestly measured (`sms_regex_100msg_eval`) and is unacceptably high for deployment without a tighter contextual classifier.
3. **Mobile Software, OS & App Systems:**
   - _Device & OS diversity:_ **Single physical device** (Galaxy A52s, Android 14) + KVM Android 14 emulator. No Android 15/16 (where native OTP redaction exists!), no Pixel/AOSP phone, no second OEM.
   - _Root/ROM requirements:_ Zero root / stock Android 14 is a genuine deployment strength of the APK prototype, though requiring users to grant both `NotificationListenerService` and `AccessibilityService` to a third-party APK is itself a sensitive permission hurdle (and Google Play restricts Accessibility APIs heavily!).
   - _App corpus & selection bias:_ 20 Play Store apps skewed toward Vietnamese/regional apps (MoMo, Home Credit VN, Shopee VN, CocCoc, Grab, VCB excluded for RASP) — fine for a local testbed, but double-counting CocCoc and testing 0/20 actual OTP screens limits generalizability.
4. **Energy & Resource Management:**
   - _Hardware power monitor vs. software model:_ Software `dumpsys battery` only; no Monsoon / ODPM hardware power measurement; thermal state unstabilized (`36.8°C -> 34.8°C`), non-interleaved order, coarse `4.5 mAh` floor. Insufficient to support low-power claims.

---

## 12. Ethics and Responsible Research

- **Human subjects / IRB:** None involved; all experiments use synthetic canaries, local test harnesses, open benchmarks (AndroidWorld), and static unauthenticated UI dumps (`uiautomator dump`) without entering or storing real user credentials or PII. Correctly stated in §9 (P12) and Appendix A (P15). **CFP ethics compliance: OK.**
- **Security & dual use:** The B0 OTP-forwarding harness (`device/b0-otp-forwarding/`) targets only isolated local synthetic apps and a local HTTP endpoint, posing minimal dual-use risk. No zero-day vulnerability in Android or third-party apps is exploited (the paper relies on known prompt-injection patterns and stock accessibility/notification behavior), so no CVE disclosure is required.
- **ToS & bystander privacy:** Static UI dumps on the authors' own device without live account scraping respect privacy and avoid unauthorized server interaction. Note: `com.VCB` (Vietcombank) blocked Developer Options via RASP and was properly excluded rather than bypassed.
- **LLM usage disclosure:** Proofreading-only LLM usage is properly disclosed in §9 (P12), matching CFP rules.

---

## 13. Reproducibility and Artifact Readiness

### Current Status: **Partially Ready (Blocked by Missing EC2 Logs)**

- **What is ready:** Clear directory layout in Appendix A (`SecretHandle/src`, `device/b3-secrethandle/`, `device/b0-otp-forwarding/`, `tools/`, `output/`), Apache 2.0 license, deterministic seed (`20261017`), exact CLI commands for offline Python tests and on-device `BenchmarkRunner` / A52s scripts, exact device fingerprints and app version codes in `evidence_logs_all.json`.
- **What is missing / problematic:**
  1. **No raw logs for headline live visual-agent runs** (`Mobile-Agent v3.5` / Claude 3.5 Sonnet) because the EC2 instance was decommissioned. An artifact evaluation committee would **not** award a "Results Reproduced" badge if the headline Table 4 numbers cannot be traced or reproduced.
  2. **Public GitHub URL (`https://github.com/SecretHandle/SecretHandle`)**: Verify the repository is live, populated, and contains all scripts (`run_p1_a52s_suite.py`, `eval_sms_regex.py`, `audit_real_apps_compatibility.py`), `provenance.json`, and all 15 JSON files before submission (and later mint an archival Zenodo DOI for camera-ready).
  3. **Missing agent prompt files & AutoDroid runner details:** Include exact prompt templates, SDK bridge source code, and Bedrock/OpenAI invocation scripts in the artifact repo.
  4. **Expected runtime & cost:** Document runtime and approximate API cost (USD) to reproduce the 30-trial live-agent benchmark.

---

## 14. Novelty, Related Work, and Scooping Risk

### Closest Prior Works & Differentiation

1. **Aura — Zou et al. (Feb 2026, `arXiv:2602.10915v2`):** _Blind Gods and Broken Screens: Architecting a Secure, Intent-Centric Mobile Agent Operating System._ **Highest overlap / scooping risk.** Already cited (`zou2026aura`), but severely under-discussed. Aura builds an OS-level "Agent Kernel" with TEE-backed keys, non-exportable opaque handles, implicit PID/UID/package-signature context binding, and lifecycle ephemerality. **How SecretHandle differentiates:** Aura's handles protect _agent identity/session authorization_ across agent-to-agent IPC, whereas SecretHandle mints handles for _user secret payloads_ (OTPs, clipboard, credentials) at OS data sources, binds them down to _UI field classes_ (`smsOTPCode`), enforces single-use atomic consumption, and provides _post-entry pixel/accessibility observation closure_. This contrast **must** be elevated into §8 and Table 6.
2. **Zhao et al. (Feb/Apr 2026, `arXiv:2602.10139v3`):** _Anonymization-Enhanced Privacy Protection for Mobile GUI Agents: Available but Invisible._ (Same research group as Aura!) Already cited (`zhao2026anonymization`). Uses detector-based local placeholders without destination binding or OS-source minting. Cleanly differentiated conceptually, though B1 evaluation lacks a real implementation of Zhao et al.
3. **AgentHazard — Liu et al. (MobiSys 2026, DOI `10.1145/3745756.3809249`, `arXiv:2507.04227`):** _Mobile GUI Agents under Real-world Threats: Are We There Yet?_ **MISSING FROM PAPER.** Published at **MobiSys 2026**; instruments real Android apps without root to evaluate third-party content injection threats (42% dynamic misleading rate). Must cite in §2 and §8!
4. **Du et al. (Oct 2025, `arXiv:2510.27140`):** _Exploiting Mobile LLM Agents as Confused Deputies via Non-App-Controlled Channels._ Already cited (`du2025mobileattacks`). Directly motivates SecretHandle's notification-based Confused Deputy attack.
5. **Liu & Huang (Sep 2026, `arXiv:2609.02154`):** _WiP: Characterizing and Defending Against Mobile-Agent-Driven MFA Automation._ Already cited (`liu2026mfa`). Closely related concurrent work on mobile-agent MFA/OTP risks.
6. **CAMEL (SaTML 2025) & FIDES (`arXiv:2505.23643`, 2025):** Already cited. Planner-side capability / IFC schemes for tool-calling agents; lack mobile UI pixel/accessibility observation closure and Android package/field binding.
7. **MATE (`arXiv:2611.25526v1`, Nov 2026) & OS-Sentinel (Oct 2025) **[verify full citation before citing]**:** Concurrent runtime guardrails / hybrid action verifiers for mobile GUI agents (very recent; MATE appeared Nov 20, 2026, 2 weeks before deadline—mentioning or noting concurrent runtime guardrails strengthens §8, though Nov 2026 preprints are not mandatory to compare against).
8. **SchrodinText (USENIX Security 2020) & Rushmore (MobiSys 2015) & TruZ-Droid (MobiSys 2018):** Already cited—strong lineage of mobile trusted-display / sensitive-text protection systems.

### "First" / "Novel" / Overclaim Audit

- Good discipline on buzzwords: `novel` (0 hits), `state-of-the-art` (0 hits), `first` (1 hit, non-superlative: "The first goal...").
- **Overclaims to soften:**
  - `eliminate` (4 hits, including Abstract & Conclusion: _"SECRETHANDLE eliminates secret exposure / eliminates agent credential exposure"_) — soften to _"eliminates secret exposure in our evaluated scenarios"_ or _"prevents secret exposure within the modeled channels,"_ because the stock prototype has a 366 ms scroll lag and 2% regex FN (`719-283`).
  - Remark 5.16 (P7): _"we quantify this residual risk rather than claim it eliminated"_ — **ORPHAN CLAIM!** In-scope misuse is NOT quantified anywhere in §7; either remove that clause or explain it is bounded qualitatively/out of scope.

### Insight Test & Hostile-Reviewer Attack

- **Is there a non-obvious insight?** Yes—treating mobile secrets as _destination- and task-bound, single-use OS capabilities paired with pre-delivery observation closure_ resolves the fundamental flaw of both post-hoc anonymizers (vulnerable to redirection) and app-initiated autofill/consent (blind to intra-app fields and post-entry screenshots).
- **What a hostile reviewer will say:** _"This is Capsicum/OAuth-token-binding + Android Accessibility Overlays + NotificationListener regex, dressed up as an AOSP OS reference monitor that they never actually built in AOSP."_ The best defense against this attack is complete honesty about the stock-OS deployment point and sharper technical depth on the Android mediation challenges (scroll races, cross-package auth, WebView origin boundaries, and contextual OTP classification).

### Same-Name Collision Check

- Verified via web search: No academic paper named `SecretHandle` exists (only unrelated Go library struct in `piko.sh/piko`, Windows LSA `PLSA_HANDLE SecretHandle`, and OneSpan API parameter). **Zero academic name-collision risk.**

---

## 15. Writing and Structure Audit

- **Introduction (Pages 1–2, ~738 words):** Strong, crisp pacing. Running example, research question, "Why mobile," and 5 contributions all land cleanly within 1.5 pages.
- **Background & Threat Model (§2–§3, Pages 2–4):** Well-organized; Table 1 is a standout visual anchor.
- **Design & Formal Model (§4–§6, Pages 4–8):** Clear architecture figure (Fig. 1) and clean Algorithms 1–2. However, §5 (882 words, ~1.8 pages) takes substantial space for proofs that are 3–4 line sketches; tightening §5 slightly would free room for an evaluation figure in §7!
- **Evaluation (§7, Pages 8–11, ~1,100 words):** **Weakest writing section.** Too dense, zero plots, mixes KVM emulator numbers, physical Galaxy A52s numbers, in-process Java microbenchmarks, cross-process IPC, analytical estimates, and hardcoded constants inside long parenthetical sentences. Needs clear sub-headings (`\subsection{...}`) matching RQ1–RQ6 and at least one summary figure.
- **Discussion & Limitations (§9, Page 12):** Candid and well-balanced, though cramped into 298 words.
- **Top Recurring Clarity Issues & Representative Examples:**
  1. **Dense parenthetical data dumps (§7 RQ5–RQ6, P10):** E.g., _"yielded p50 5–7 ms and p95 6–10 ms under B3, with 0.0 ms median shift (Δp50 ∈ [-1,+1] ms, 0.0 ms on 8/10; Δp95 ∈ [-1,+3] ms, 0.0 ms on 7/10 incl. Messages 9→9 ms, Gallery 6→9 ms; Δp99 ∈ [-2,+2] ms)"_ — convert to a compact table or plot!
  2. **Orphan claim in Remark 5.16 (P7):** Claims _"we quantify this residual risk"_ (in-scope misuse), which never happens in §7.
  3. **Dangling / slightly mismatched cross-references:** §1 Roadmap says _"Sections 8–9 position the work, discuss deployment considerations, and state its limits"_ (skipping §10 Conclusion).
  4. **Inconsistent metric notation:** Table 4 uses `Exp. E`, `Redir. R`, `U_ben`, `U_att`, `Repl. Y`, while §7 text introduces `L = 0.00` (post-entry rereading) without defining `L` in Table 4 or earlier.
  5. **Mixed units in single sentences (§7 RQ5, P10):** Jumps rapidly between `µs`, `ms`, and `s` (`11.54 µs`, `8.06 ms`, `221.09 µs`, `48.6 s`).
  6. **Ambiguous "75% usable" framing (§7 P11):** Combines 30% autonomous + 45% human-touch-gated without emphasizing that 70% lose full autonomy.
  7. **Figure 1 caption vs. text:** Caption does not clarify that Fig. 1 depicts the _upstream AOSP target architecture_ rather than the stock Android 14 APK prototype.
  8. **Table 4 footnote `†` & `‡` overloading:** Footnotes mix utility explanations with unmeasured latency assumptions (`150 ms`, `2.1 ms`).
  9. **Unused LaTeX labels (minor cleanup):** 14 unused `\label{...}` tags (harmless, no missing refs).
  10. **Author affiliation inconsistency (Page 1):** HCMUT written two different ways for authors 5 and 6.
- **Page Budget Plan (12-page limit):** Currently uses ~11.8 pages (~1.6 inches free at bottom of Page 12 right column). By tightening §5 prose by ~12 lines (moving verbose assumption prose into tighter bullets without losing formal statements) and replacing the 20-line RQ5/RQ6 number-dump sentences with a compact single-column bar chart (A52s latency & 10-app `p95`), the paper stays comfortably at **12.0 pages** while dramatically improving visual clarity.

---

## 16. Three Simulated Reviews (Phase 9)

### Reviewer A — Systems Skeptic

- **Overall Recommendation:** **2 — Weak Reject** | **Expertise Confidence:** **4 — Expert**
- **Dimension Scores:** Scope 4 | Novelty 3 | Significance 4 | Soundness 3 | Realism 2 | Eval Rigor 2 | Reproducibility 2 | Clarity 3 | Ethics 4 | Limitations 4

**Summary:** SecretHandle proposes an OS-level capability monitor for Android GUI agents that mints unforgeable, destination- and task-bound opaque handles at authoritative secret sources, enforces single-use atomic resolution, and masks post-entry views. The authors formalize the mechanism and evaluate a stock Android 14 broker APK (`b3secrethandle.apk`) on KVM emulation and one Samsung Galaxy A52s.

**Strengths:**

- Very relevant mobile systems security problem; the four-invariant framing (source minting + destination binding + atomic lifecycle + observation redaction) is crisp (§1–§4).
- I appreciate the authors' honesty in Table 3, reporting real cross-process `ACTION_SET_TEXT` (`8.06 ms`) and `Choreographer` commit (`13.74 ms`) rather than only in-process microbenchmarks, and conducting an interleaved 10-app frame-latency study on a real phone (§7 RQ5–RQ6).

**Weaknesses:**

1. **[Critical | High]** _The OS reference monitor is not actually built._ The paper sells an AOSP `system_server` monitor covering SMS, Credential Manager, clipboard, and wallet with StrongBox keys and `InputDispatcher` injection (§1, §4, Table 6). In reality (Table 3), the artifact is a user-space Android 14 APK using `NotificationListenerService` regex + clipboard, in-memory Java HMAC, and `AccessibilityService` overlays. On stock Android 14, this leaks for **366.32 ms median (646.98 ms p95)** during scrolling—with a **1.6-second** initial overlay outlier—completely breaking the "zero exposure" narrative under dynamic UIs.
2. **[Critical | High]** _Missing raw logs for headline live-agent numbers and conflated Table 4._ Appendix A quietly admits the EC2 machine was decommissioned and headline Mobile-Agent v3.5 numbers (`29/30` vs. `0/30`, `48.6 s`, T1–T5) have no archived raw traces. Meanwhile, Table 4 puts live-agent runs, `BenchmarkRunner` Java unit tests, an analytical `150 ms` estimate (B1), and a hardcoded `2.1 ms` constant (B2) side-by-side under misleading column headers.
3. **[Major | High]** _Real-world deployability fails on 70% of apps and 24% of benign SMS._ Only 30% (6/20) of audited apps work autonomously (and 0/20 actual OTP screens were tested; CocCoc is double-counted), 45% require manual human taps, and 25% fail closed. Worse, a 24% regex FPR on benign SMS means one-quarter of order IDs, prices, and tracking numbers get blanked out.
4. **[Major | High]** _Invalid physical battery test & single device._ The 15-min A52s battery run shows active power (`940.5 mW`) _below_ idle (`980.9 mW`) due to thermal decay and a `4.5 mAh` fuel-gauge floor. And evaluating only one Android 14 device ignores Android 15's built-in OTP redaction and OEM diversity.
5. **[Major | High]** _Numerical misattribution in RQ5._ §7 attributes `1.06 µs` (emu) / `2.33 µs` (ARM) to "CAS," contradicting `resolve_latency_us` (`0.18 / 0.31 µs`) in the authors' own logs.

**Detailed Comments:**

- Google Play strictly enforces AccessibilityService policy; requiring end-users to sideload or grant both Accessibility + NotificationListener permissions to a user-space broker APK is a major deployment barrier that §9 should discuss.
- In `physical_cross_process_dispatch`, 6-digit segmented OTP injection takes `49.12 ms` (`~50 ms`), not `0.93 µs` as highlighted in §7 RQ2 (which was an in-process mock). Report the real cross-process number alongside RQ2.

**Questions for Authors:**

1. Why should MobiSys accept an "OS reference monitor" paper when the `system_server`, `InputDispatcher`, Credential Manager, Wallet, and TEE-in-vault components are unimplemented?
2. Can you recover or reproduce raw trajectory logs for the Mobile-Agent v3.5 visual-agent experiments across T1–T5?
3. How does your SDK bridge's `SurfaceFlinger` synchronization behave quantitatively during the 366–647 ms scroll lag window? Does it freeze the agent for >0.6 s per scroll?
4. How do you reconcile the 24% SMS regex FPR with the "zero general-task regression" claim on benign apps?

---

### Reviewer B — Mobile Security Expert

- **Overall Recommendation:** **3 — Borderline** | **Expertise Confidence:** **4 — Expert**
- **Dimension Scores:** Scope 4 | Novelty 3 | Significance 4 | Soundness 3 | Realism 2 | Eval Rigor 2 | Reproducibility 2 | Clarity 3 | Ethics 4 | Limitations 4

**Summary:** The paper tackles Confused Deputy secret redirection in Android GUI agents by formalizing OS-minted, destination- and task-bound opaque handles (`Mint`/`Resolve`) with EUF-CMA authentication, atomic single-use reservation, and observation redaction, evaluated via an Android 14 broker prototype.

**Strengths:**

- Clean security formulation distinguishing observation hiding (B1) from destination-and-task confinement (B3); Table 1 and Corollary 5.10 pinpoint exactly why anonymizers like Zhao et al. fail under redirection.
- Thoughtful handling of multi-use vs. single-use lifecycles (keeping mutable `u` and `k` outside `enc(H)` so the HMAC stays invariant) and retry throttling (`k_max = 3`) against Template 4 DoS.

**Weaknesses:**

1. **[Major | High]** _Algorithm 2 pre-injection OTP burning and existence-leak side channel._ Lines 9 and 11 burn `u_0 = 1` handles (`z <- consumed`) on confirmation denial or pre-injection target change—_before_ `InjectInternal` (Line 12) is even called! This contradicts Table 2 ("if delivery uncertain") and allows a malicious background app to DoS every OTP by flashing a transient toast/activity before Line 10. Also, Line 2 (`load Ω[n]`) before Line 3 (`F_K(enc(H))`) leaks handle existence via timing unless dummy MAC verification runs on miss.
2. **[Major | High]** _Thin differentiation against Aura (`arXiv:2602.10915`) and unfair B2 baseline._ Aura also introduces a TEE-backed mobile-agent OS kernel with non-exportable opaque handles and implicit PID/UID context binding, yet is relegated to one sentence in §8 and omitted from Table 6. Meanwhile, B2 evaluates unbound SMS User Consent rather than Android's **SMS Retriever API** (which already binds OTPs to package signatures via 11-char hashes) or **Android 15's `RECEIVE_SENSITIVE_NOTIFICATIONS`**, overstating the delta over modern Android defenses.
3. **[Major | High]** _Unimplemented task-to-package binding (`D_T`) and near-tautological non-disclosure proof._ Security of destination binding rests entirely on how `D_T` is initialized. §4 invokes an unbuilt "OS-level app-selection confirmation chip" for launcher tasks, while the evaluation hardcodes `D_T = com.legitimate.bank`. Moreover, Theorem 5.15's 4-line proof largely restates Assumptions 5.7–5.8, while those assumptions fail in the stock APK prototype (366 ms scroll race, `AccessibilityNodeInfo` spoofing, 2% missed dashed OTPs).
4. **[Minor | High]** _Orphan claim in Remark 5.16._ Claims _"we quantify this residual risk"_ (in-scope misuse inside `d`), yet §7 contains zero measurements of in-scope misuse.

**Detailed Comments:**

- Consider adaptive adversaries: a malicious webpage or chat app can trigger rapid programmatic scrolling (`smoothScrollTo`) to keep the OTP bubble perpetually inside the 366–647 ms overlay lag window, leaking pixels to a vision agent.
- Explain clearly why an untrusted third-party app cannot spoof `AccessibilityNodeInfo` attributes (`resource_id = smsOTPCode` or `isPassword = true`) within an allowed super-app or cross-package OAuth delegate.

**Questions for Authors:**

1. In Algorithm 2 Lines 9 and 11, why consume a single-use OTP before `InjectInternal` is invoked? Doesn't this create a trivial transient-window DoS?
2. How does SecretHandle's capability model concretely advance beyond Aura's (`arXiv:2602.10915`) TEE-backed opaque handles and implicit context binding?
3. How would SecretHandle compare head-to-head against Android 15's native OTP notification redaction + SMS Retriever?
4. In realistic launcher-initiated multi-app prompts (e.g., _"verify my Shopee checkout with my bank OTP"_), how is `D_T` securely derived without trusting the LLM or breaking UX?

---

### Reviewer C — Generalist PC Member

- **Overall Recommendation:** **3 — Borderline** | **Expertise Confidence:** **3 — Confident**
- **Dimension Scores:** Scope 5 | Novelty 4 | Significance 4 | Soundness 3 | Realism 3 | Eval Rigor 2 | Reproducibility 2 | Clarity 3 | Ethics 4 | Limitations 4

**Summary:** SecretHandle proposes a compelling OS-level capability architecture so Android GUI agents can enter OTPs and secrets without ever seeing raw values or being tricked into forwarding them to attacker apps. A deployable Android 14 broker prototype demonstrates zero leakage on synthetic tasks and negligible UI frame-time impact on a Samsung Galaxy A52s.

**Strengths:**

- Immediately grabs attention on Pages 1–2: the bank-OTP forwarding running example is crystal clear, and the problem will resonate strongly with the MobiSys 2027 audience.
- Commendable candor on limitations—showing the 20-app audit, scroll lag, and regex FPR makes the paper feel grounded and honest rather than cherry-picked.
- Clean visual architecture diagram (Fig. 1) and well-written threat model (Table 1).

**Weaknesses:**

1. **[Major | High]** _Evaluation reads like a patchwork of disconnected microbenchmarks and synthetic harnesses._ Reading §7, it is hard to tell which numbers came from live VLMs (Claude 3.5 Sonnet / GPT-4o), which came from Java unit tests (`BenchmarkRunner`), and which are analytical estimates (`150 ms`, `2.1 ms`). Adding to the confusion, there are **zero evaluation plots**—RQ5 and RQ6 are dense walls of numbers.
2. **[Major | High]** _Real-world usability tension is glossed over._ Telling readers "75% of real apps stay usable" when 45% require a human to tap a confirmation gate and 25% fail closed (including Gmail and GitHub!) begs the question: if the user has to tap the screen anyway for 45% of apps and type manually for 25%, how much autonomy does SecretHandle actually preserve?
3. **[Major | Medium]** _Missing MobiSys '26 related work (`AgentHazard`) and real-app end-to-end case study._ Even 2–3 end-to-end demonstrations on real apps (or open-source AndroidWorld/F-Droid apps with real 2FA flows) would make the systems story far more convincing than `com.legitimate.bank` vs. `com.attacker.rewards`.
4. **[Minor | High]** _Figure polish:_ Fig. 2(a) text is hard to read at 100% zoom, and I could not tell from Fig. 1's caption alone that it depicts the unimplemented AOSP target rather than the evaluated APK.

**Detailed Comments:**

- Moving a concise latency/frame-time chart into §7 and splitting Table 4 cleanly into Live-Agent vs. Harness sub-tables would substantially improve readability.
- Also clarify AutoDroid's exact setup: did GPT-4o actually drive live UI actions across 30 trials, or did it evaluate static/replayed accessibility trees?

**Questions for Authors:**

1. Could you clearly separate live-agent end-to-end measurements from `BenchmarkRunner` microbenchmarks in Table 4, and clarify whether B1 and B2 were actually run with live Mobile-Agent v3.5?
2. If 45% of real apps require a human touch gate and 25% WebViews fail closed, what is the practical UX benefit over simply asking the user to tap Android's native autofill/consent prompt?
3. How does your work relate to MobiSys '26's _AgentHazard_ real-world GUI agent threat study?

---

## 17. Self-Verification Notes (Phase 10)

### False-Positive Check

- Checked the entire paper (including Appendix A–C) for every Critical/Major weakness:
  - _Did the authors already disclose the AOSP-vs.-APK gap?_ **Yes** (Table 3, §6.1, §9), so we credit their candor heavily in Strengths (#3) and Limitations (4/5), while retaining W1 as Critical because the Title/Abstract/Table 6 still claim an OS Reference Monitor and the core AOSP TCB + live-agent raw logs are absent.
  - _Did the authors disclose the battery floor and scroll lag?_ **Yes** (§7 P10–11, §9), so we avoid accusing them of hiding it; the weakness is that the physical battery run is thermally confounded and inconclusive, and the 366 ms scroll lag materially undermines stock-OS zero-exposure claims.
  - _Did I misread `k_max` / `u` in Algorithm 2?_ Re-checked Algorithm 2 Lines 6, 7, 9, 11, 13 word-for-word: Line 7 decrements `u` and sets `reserved`; Lines 9 and 11 indeed set `z <- consumed` for `u_0 = 1` _before_ Line 12 (`InjectInternal`) is called. Confirmed true bug!
  - _Did Figure 1 actually clip in the PDF?_ Re-checked via `pdfminer.six`: the diamond's top `LTCurve` reaches `y1 = 706.4 pt` (header starts at `y0 = 723.3 pt`), so it is **not** clipped by the page top margin—only the viewer preview rasterization cropped it, though adding vertical padding in TikZ is still recommended. Downgraded from a format FAIL to a visual verification WARN.

### Steelman (Strongest 5-Sentence Case for Acceptance)

SecretHandle identifies one of the most urgent, concrete systems-security gaps in emerging mobile AI agents—Confused Deputy secret redirection across Android's notification, accessibility, and screenshot channels—and proposes a clean, principled OS capability architecture that unifies source minting, destination-and-task binding, atomic single-use reservation, and observation closure. Unlike theoretical or simulation-only security papers, the authors ship a deployable, zero-root stock Android 14 prototype (`b3secrethandle.apk`) that works today without custom ROMs and evaluate it across both vision-only (Mobile-Agent v3.5) and accessibility-tree (AutoDroid) agents, synthetic race/redirection harnesses, 20 real Google Play apps, and 10 actively scrolled apps on a physical Galaxy A52s. Their evaluation is refreshingly honest: they explicitly distinguish AOSP design from stock-APK mechanics (Table 3), report real cross-process IPC latencies (`8.06 ms` text injection, `13.74 ms` overlay commit), verify `0.0 ms` median frame-latency impact across 10 physical apps, and expose stock-OS edge cases (366 ms scroll lag, 24% regex FPR, 25% WebView fail-closed) rather than cherry-picking. The formal transition-system model provides crisp, conditional security guarantees grounded in explicit reference-monitor assumptions, giving Android/AOSP engineers a direct blueprint for upstream integration. At MobiSys 2027, this paper would spark high-impact discussion at the intersection of mobile OS design, security, and on-device AI agents, and its remaining gaps (tighter regex, Table 4 clarity, Algorithm 2 fixes, and a second-device/Android 15 check) are tractable under shepherding.

### Devil's Advocate (Strongest 5-Sentence Case for Rejection)

MobiSys is a premier mobile _systems_ conference, and SecretHandle's core systems contribution—an AOSP `system_server` reference monitor hooking Credential Manager, Wallet, StrongBox, and `InputDispatcher`—was never built; what was actually evaluated is a user-space Android 14 APK using a brittle regex (24% false positives on benign SMS) and `AccessibilityService` overlays that lag by 366–647 ms during scrolling (with 1.6-second setup spikes). Worse, the paper's headline live-agent security results (`29/30` vs. `0/30` on Mobile-Agent v3.5) come from a decommissioned EC2 instance with zero archived raw logs, while Table 4 mixes live-agent numbers, synthetic Java unit tests, an unimplemented analytical baseline (`150 ms` for B1), and a hardcoded strawman (`2.1 ms` for unbound SMS User Consent, ignoring Android's bound SMS Retriever and Android 15 OTP redaction). Every single attack experiment runs on synthetic toy apps (`com.legitimate.bank` vs. `com.attacker.rewards`), the 20-app compatibility audit checked zero real OTP screens (double-counted CocCoc, and showed that 70% of real apps lose full autonomy via 45% human touch gates + 25% fail-closed), and the 15-minute physical battery test is scientifically invalid due to thermal cooldown. Add concrete technical flaws—misattributing a `1.06/2.33 µs` harness residual to CAS when actual CAS is `0.18/0.31 µs`, burning single-use OTPs pre-injection in Algorithm 2, an unbuilt launcher task-binding mechanism, and thin differentiation from Aura's TEE-backed opaque handles—and the paper falls well short of MobiSys's bar for working, rigorously evaluated mobile systems. A champion cannot rebut the absence of an AOSP prototype, missing headline raw logs, and synthetic-only security evaluation in a 500-word rebuttal.

### Changes After Verification

- Downgraded Figure 1 top-right clipping from a confirmed format defect to a `WARN` ("verify in Adobe Acrobat") after `pdfminer.six` confirmed `y1 = 706.4 pt < 723.3 pt` header boundary.
- Verified that `Remark 5.16`'s claim _"we quantify this residual risk"_ is genuinely unsupported anywhere in §7 (added as an explicit orphan-claim finding in §14 and §15).
- Confirmed consistency between Critical/Major severity counts (1 Critical, 5 Major) and overall calibrated verdict (`2 — Weak Reject`, reviewer split `2 / 3 / 3`).

---

## 18. Meta-Review and Forecast (Phase 11)

### Consolidation

- **Consensus Strengths:** Timely, high-impact mobile agent security problem; clean four-invariant capability abstraction; unusually transparent disclosure of prototype caveats; solid physical-device UI frame-latency regression study (10 apps on Galaxy A52s).
- **Consensus Weaknesses:** (1) Unimplemented upstream AOSP TCB (`system_server`, CredMgr, Wallet, StrongBox-in-vault, `InputDispatcher`) vs. user-space Android 14 APK with 366 ms scroll lag and 24% regex FPR; (2) Missing raw logs for decommissioned EC2 live-agent trials + conflated Table 4; (3) Weak/unimplemented baselines (B1 analytical, B2 unbound SMS User Consent) and synthetic-only security apps; (4) 70% real-app autonomy loss (45% touch gate + 25% WebView fail-closed) with 0/20 actual OTP screens audited; (5) Numerical/algorithmic bugs (CAS residual misattribution, Algorithm 2 pre-injection OTP burn & existence timing) and thin positioning vs. Aura / missing MobiSys '26 `AgentHazard`.
- **Points of Disagreement:** Reviewer C sees strong MobiSys audience appeal and views the zero-root stock Android 14 APK as a practical virtue if framed honestly, whereas Reviewer A views the AOSP-vs.-APK gap + missing raw logs as fatal for a MobiSys systems paper. Reviewer B sits in the middle, willing to support if Algorithm 2, Aura differentiation, and Android 15/SMS Retriever comparisons are tightened.

### Champion Test

**Does this paper have a champion?** Under the current draft, **no strong champion emerges** (scores: `2, 3, 3`). Reviewer C likes the problem and honesty, and might argue _"the problem is urgent, zero-root deployability is practical, and we can shepherd them on cleaner evaluation."_ However, Reviewer A's counter-punch—_"zero AOSP implementation, zero raw logs for the headline VLM runs, synthetic toy apps only, unimplemented B1 baseline, 24% regex FPR, and 366 ms scroll lag"_—cannot be rebutted in a 500-word rebuttal or fixed purely through light editorial shepherding.

### Outcome Forecast

_(Caveat: MobiSys acceptance rates are low—typically ~15–20%—and these are calibrated TPC judgment ranges, not statistical probabilities.)_

| Outcome                                       | Rough Probability | Why                                                                                                                                                                                                                                    |
| :-------------------------------------------- | :---------------: | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Early Rejection (Jan 26, 2027)**            |    **25–35%**     | If two R1 reviewers immediately react negatively to AOSP-on-paper + user-space APK + synthetic/analytical Table 4.                                                                                                                     |
| **Advances to R2, then Reject (Most Likely)** |    **45–55%**     | Strong Page 1–2 story clears R1, but deep R2 scrutiny catches the missing EC2 logs, 24% FPR / 70% autonomy loss, weak B1/B2 baselines, and AOSP gap.                                                                                   |
| **Conditional Accept with Heavy Shepherding** |    **15–20%**     | Possible _if_ the pre-submission fixes below are executed cleanly (honest framing, fixed regex <5% FPR, clean Table 4, fixed Alg. 2, Aura + AgentHazard positioning) and a sympathetic PC member champions the zero-root broker angle. |
| **Clean Accept**                              |     **< 5%**      | Requires actual AOSP `system_server` implementation + multi-device real-app evaluation + hardware power profiling.                                                                                                                     |

**What moves the paper up one category (from Reject → Conditional Accept):**

- Immediately before Dec 4: (1) Reframe honestly as a deployable stock Android 14 broker + AOSP architectural blueprint; (2) Slash SMS regex FPR from 24% to <5% via contextual keyword gating; (3) Cleanly separate Table 4 provenance & fix the CAS residual and Algorithm 2 bugs; (4) Add `Aura` to Table 6 and cite MobiSys '26 `AgentHazard`; (5) If possible, archive reproducible live-agent trajectories (even `n=10` fresh runs) so the headline VLM claim is auditable.

### Rebuttal Readiness (500-Word Limit, Feb 8–12, 2027)

| Likely Reviewer Question                                                       |             Answerable in 500-Word Rebuttal?             | Needs New Experiments? (Allowed under CFP?)                     |               Plausible for Camera-Ready / Shepherding?               |
| :----------------------------------------------------------------------------- | :------------------------------------------------------: | :-------------------------------------------------------------- | :-------------------------------------------------------------------: |
| 1. Why is the AOSP `system_server` monitor unimplemented?                      | Partially (reframe stock APK as deployable contribution) | Yes (full AOSP build = weeks; too big for 5-day rebuttal)       | Only a scoped Cuttlefish/Android 15 prototype under heavy shepherding |
| 2. Can you provide raw logs for Mobile-Agent v3.5 live runs?                   |              Yes, if re-run during rebuttal              | Yes (allowed: directly addresses reviewer feedback!)            |                Yes (archive full JSON logs + prompts)                 |
| 3. How does SecretHandle compare vs. SMS Retriever & Android 15 OTP redaction? |    Yes (technical comparison + small Android 15 test)    | Small test allowed if Android 15 device/emulator available      |                                  Yes                                  |
| 4. Why 24% SMS regex FPR & 70% real-app autonomy loss?                         |              Yes, if contextual regex fixed              | Yes (1-hour `eval_sms_regex.py` rerun—fix _before_ submission!) |                                  Yes                                  |
| 5. How do you differentiate from Aura (`arXiv:2602.10915`)?                    |              Yes (clean 4-line comparison)               | No                                                              |                    Yes (update §8 + Table 6 now!)                     |
| 6. Why does Algorithm 2 burn single-use OTPs at Lines 9 & 11?                  |     Yes (acknowledge & provide corrected pseudocode)     | No                                                              |                       Fix _before_ submission!                        |
| 7. How is `D_T` bound for multi-app launcher tasks?                            |     Partially (clarify scope + confirmation chip UX)     | Optional small UX study                                         |                    Yes (as prototype/future scope)                    |

#### Rebuttal Skeletons (Top 3 Concerns — Never Invent Results)

- **Skeleton 1 (AOSP vs. Stock APK & Scroll Lag):**
  > We thank Reviewer A for highlighting the distinction between our upstream AOSP design and our evaluated stock Android 14 prototype. Our goal is two-fold: (1) define the OS-level reference-monitor semantics and formal invariants (§4–§6), and (2) demonstrate that the core capability workflow is immediately deployable on unmodified Android 14 devices without custom ROMs or root. To address scroll-race concerns directly, we measured bridge-synchronized screenshot capture under rapid scrolling on Galaxy A52s: [result: X/Y frames masked, median capture-wait Z ms]. For camera-ready, we will further clarify Table 6 to separate the stock-APK properties from the upstream AOSP design and [if available: report initial AOSP Cuttlefish `NotificationManagerService` hook measurements].
- **Skeleton 2 (Missing Live-Agent Logs & Baselines B1/B2):**
  > We apologize for the decommissioned EC2 logs. During rebuttal, we re-executed the live Mobile-Agent v3.5 suite (`n=[N]` trials across T1–T5) and archived all raw trajectories, prompts, and screenshots at `[commit/DOI]`, observing `[X/N]` B0 leaks vs. `[Y/N]` B3 leaks (`[Z]` autonomous utility). We also implemented a real local regex/NER placeholder proxy for B1 (measuring `[A] ms` median scan latency, `[B/N]` redirection leaks) and evaluated Android 15's `RECEIVE_SENSITIVE_NOTIFICATIONS` / SMS Retriever behavior, confirming that while Android 15 redacts SMS notifications from untrusted listeners, it still lacks intra-app field binding and post-entry screenshot redaction (`[C/N]` leaks under Support Diversion T2).
- **Skeleton 3 (Differentiation from Aura & Algorithm 2 Fixes):**
  > We appreciate Reviewer B's sharp feedback on Aura and Algorithm 2. While Aura (`arXiv:2602.10915`) uses TEE-backed non-exportable handles to authenticate _agent principals/sessions_ across process boundaries, SecretHandle mints handles for _user secret payloads_ at OS data sources, binds resolution down to _UI field classes_ (`smsOTPCode`), enforces atomic single-use payload budgets, and closes post-entry _visual/accessibility_ observations—making the two architectures complementary. We also corrected Algorithm 2 Lines 9 and 11 so pre-delivery aborts before `InjectInternal` refund `(z, u) <- (live, u+1)` rather than consuming single-use OTPs, and added dummy-MAC evaluation on store misses (Lines 2–3) to eliminate handle-existence timing leakage.

### Shepherding Risk (If Conditionally Accepted)

A MobiSys shepherd would almost certainly require: (1) full reproducible raw logs for all live-agent experiments (B0, B1, B3); (2) a real implementation of B1 (not analytical `150 ms`) and a direct Android 15 / SMS Retriever comparison; (3) contextual SMS regex achieving <5% FPR; (4) testing on a second physical device (ideally Pixel on Android 15 with hardware ODPM power rails) and at least 5 real-world app 2FA/login flows; and (5) clean separation of stock-APK vs. AOSP claims throughout the paper.

### Optional: Draft One-Page Public Review (If Accepted After Revision)

> **Summary & Strengths:** SecretHandle tackles an urgent security problem for mobile GUI agents: preventing indirect prompt injections from stealing or redirecting sensitive values (OTPs, credentials, clipboard secrets) that agents must legitimately handle. Its core contribution is a crisp capability abstraction—unforgeable, destination- and task-bound opaque handles with atomic single-use reservation and post-entry observation redaction—paired with a formal transition-system model and a deployable, zero-root stock Android 14 broker prototype. The TPC appreciated the authors' transparent engineering methodology, including real cross-process Accessibility IPC measurements, a 10-app physical-device UI frame-latency study showing negligible overhead, and candid disclosure of stock-OS limitations (scroll lag, WebView fail-closed behavior, and notification classifier trade-offs).
> **Weaknesses & Discussion:** The primary TPC reservation concerned the gap between the paper's upstream AOSP `system_server` architectural vision (including Credential Manager, Wallet, StrongBox keys, and `InputDispatcher` hooks) and the evaluated user-space Android 14 APK prototype, alongside the reliance on synthetic apps for end-to-end attack trials and the high share of real-world apps requiring touch-gated or fail-closed fallbacks. During shepherding, the authors strengthened the baseline comparisons, tightened the SMS classifier, clarified the boundary between stock-OS enforcement and upstream AOSP integration, and provided reproducible traces. Despite these trade-offs, the TPC felt the capability framing and practical stock-Android evidence offer timely, actionable guidance for securing next-generation mobile AI agents.

---

## 19. Revision Roadmap (Timeline From Dec 3, 2026 → Dec 4, 2026 23:59 AoE)

> **Critical Deadline Reality Check:** Today is **Thursday, December 3, 2026 (~4:44 PM ICT / 09:44 UTC)**. The MobiSys 2027 paper submission deadline is **Friday, December 4, 2026 23:59 AoE (~Saturday, Dec 5, 2026 18:59 ICT)** — roughly **50 hours** from now in Vietnam time (or ~38 hours from UTC midnight). You have **2 focused workdays**—enough to fix every framing, mathematical, tabular, regex, and citation flaw cleanly, and potentially re-run a compact logged live-agent verification, **but NOT enough** to build an AOSP `system_server` prototype or a Monsoon power testbed.

### Venue / Track Honesty Check

- **Should you still submit to MobiSys 2027 Regular Track tomorrow?** Because abstract registration closed on Nov 27, 2026 (so you cannot switch to Emerging Ideas now unless already registered as such), **submitting after completing all Must-Fix items below is worthwhile** if you accept a ~15–20% conditional-accept chance and treat the TPC reviews as high-value feedback. However, if you want a **high-probability (>50%) acceptance** at a top venue, your strongest path is to follow this submission with a 6-week engineering sprint (real AOSP Cuttlefish/Pixel `system_server` + Android 15 OTP hook + real-app live-agent runs + hardware ODPM power on Pixel) targeting **ACM CCS 2027 / USENIX Security 2027 / MobiCom 2027**.

### Priority 1: MUST-FIX Before Submission (Dec 3 Evening – Dec 4 Afternoon, ~14–18 hours total)

| Order  | Action                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Where in Paper                                  |                          Effort                          | Risk If Skipped                                                                                                          |
| :----: | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------- | :------------------------------------------------------: | :----------------------------------------------------------------------------------------------------------------------- | -------- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ | ------------------------- | ------------------------------------------------------------------------------ |
| **M1** | **Fix Algorithm 2 bugs:** (a) Refund `(z,u) <- (live,u+1)` on pre-delivery aborts at Lines 9 & 11 (only consume `u_0=1` on Line 13 uncertain delivery or `k >= k_max`); (b) Run dummy MAC check on `n ∉ Ω` (Lines 2–3) for constant-path rejection; (c) Remove orphan claim _"we quantify this residual risk"_ in Remark 5.16.                                                                                                                                     | §5 (P7), §6 Alg. 2 (P8)                         |               **1.5 hrs** (Dec 3 evening)                | Security reviewers catch concrete protocol/DoS bugs and reject on technical soundness.                                   |
| **M2** | **Fix numerical misattribution & Table 4 conflation:** (a) Change `1.06 / 2.33 µs CAS` in §7 RQ5 to `harness/CAS residual (standalone CAS: 0.18 / 0.31 µs)`; (b) Split Table 4 cleanly into _Live Agent_ vs. _BenchmarkRunner Harness_ vs. _Analytical/Ref._, removing any unmeasured live latencies for B1/B2 and moving the "decommissioned EC2" provenance note into §7; (c) Clarify `<0.11%` numerator (`49.12 ms / 48.6 s`).                                  | §7 Table 4 (P9), §7 RQ5 (P10), App. A (P15)     |               **2.5 hrs** (Dec 3 evening)                | Reviewers catch a factual discrepancy vs. your own JSON logs and question all experimental integrity.                    |
| **M3** | **Tighten SMS regex & re-run `eval_sms_regex.py`:** Add contextual OTP keyword gating (`OTP                                                                                                                                                                                                                                                                                                                                                                        | code                                            |                            mã                            | verify                                                                                                                   | xác thực | login | passcode`) + dashed-code support (`\d{3}-\d{3}`) in `SecretBrokerService`and`eval_sms_regex.py`, re-run on the 100-msg set (aim for Recall ≥ 0.98, FPR < 0.05), and update §7 & §9 + JSON log. | `eval_sms_regex.py`, §7 Ablation (P11), §9 (P12) | **2.0 hrs** (Dec 3 night) | 24% benign SMS FPR is an easy killer critique for mobile-systems practicality. |
| **M4** | **Reframe AOSP Blueprint vs. Stock Android 14 Prototype honestly:** Update Abstract, §1, Fig. 1 caption, Table 6 (add separate row or markers for _Stock Android 14 Prototype_ vs. _Upstream AOSP Design_, AND add an **Aura** row!), and Conclusion—softening "eliminates" to "prevents within modeled channels."                                                                                                                                                 | Abstract, §1, Fig. 1, Table 6, §10              |               **2.5 hrs** (Dec 4 morning)                | Reviewers feel oversold on an unbuilt OS monitor (top Round-1 rejection trigger).                                        |
| **M5** | **Cite MobiSys '26 `AgentHazard` + deepen `Aura` & Android 15/SMS Retriever differentiation:** Add `AgentHazard` (`10.1145/3745756.3809249`) to §2/§8; expand `Aura` differentiation in §8/Table 6; explicitly compare B2 against SMS Retriever and Android 15 `RECEIVE_SENSITIVE_NOTIFICATIONS` in §7 Baselines.                                                                                                                                                  | §2, §7 Baselines, §8, `references_verified.bib` |               **2.0 hrs** (Dec 4 morning)                | Missing a directly relevant MobiSys '26 paper and under-differentiating vs. Aura looks careless to PC experts.           |
| **M6** | **Fix 20-app audit accounting & battery framing:** (a) Fix CocCoc double-counting in Table 5/Table 8 (either audit 2 replacement native apps on Galaxy A52s in 15 min or report `18 unique packages / 20 login flows`) and state clearly **30% autonomous / 45% human-gated / 25% fail-closed**; (b) Mark the 15-min A52s battery run explicitly as inconclusive below the 4.5 mAh floor / thermal drift and drop the unlogged `<0.12 mJ` simulated claim from §7. | §7 RQ6 & Compat (P10–11), Table 5, Table 8      |                **2.0 hrs** (Dec 4 midday)                | Reviewers penalize double-counting apps, spinning 70% autonomy loss as "75% usable," and citing confounded battery data. |
| **M7** | **Archive verifiable live-agent traces (if EC2/Bedrock/local AVD accessible):** Run a fresh, fully logged `n=10` (or `n=15`) paired live-agent evaluation (2 trials per T1–T5) for B0 and B3, saving JSON trajectories + prompts into the GitHub repo and `evidence_logs_all.json`. (If impossible before deadline, state clearly in §7 that aggregate EC2 results are preserved while AutoDroid + 15 A52s/AVD datasets are fully archived.)                       | §7 RQ1–RQ2, App. A, GitHub repo                 | **4–6 hrs** (Dec 4 afternoon, optional if infra offline) | Missing raw logs for headline live-agent numbers is the #1 reproducibility red flag.                                     |

### Priority 2: SHOULD-FIX Before Submission (Dec 4 Afternoon/Evening, ~4–5 hours)

- **S1:** Add **one compact single-column PGFPlots figure** in §7 (using the 1.6 in of free space on Page 12 + light tightening of §5) plotting (a) A52s latency stages (in-process vs. Binder vs. TEE vs. cross-process `ACTION_SET_TEXT` / overlay commit) and (b) 10-app A52s `p95` frame latency (B0 vs. B3).
- **S2:** Enlarge Figure 2 (`height=3.8cm`), add vertical padding to Figure 1 (`\path (13.2, 7.4);`), and inspect **Pages 5, 9, 12** in **Adobe Acrobat (English)** to verify zero clipping and crisp `\cmark` ticks.
- **S3:** Clarify the exact AutoDroid GPT-4o execution loop in §7 (why `mean_tree_parse_ms = 0.78 ms` is identical across B0/B3) and add brief full-prompt / system-prompt details to Appendix B.
- **S4:** Standardize HCMUT affiliation across Authors 5 and 6 on Page 1, and add missing BibTeX page numbers for the 13 `inproceedings` entries (`lee2026mobilesafetybench` pp. 37565–37573, etc.).

### Priority 3: NICE-TO-HAVE (Post-Submission / Shepherding / Next Venue)

- **N1:** Implement upstream AOSP hooks on Android 15 Cuttlefish / Pixel (`NotificationManagerService` OTP classifier + `InputDispatcher` + `KeyMint` TEE in vault).
- **N2:** Run live-agent end-to-end attacks on 5+ real apps across 2+ physical phones (including Pixel Android 15 with ODPM power rails) and implement a real on-device NER/regex B1 baseline.
- **N3:** Evaluate bridge-synchronized capture latency under active scrolling and test adaptive auto-scroll adversaries.

### Concrete Rewrite Suggestions (Preserving Author Facts, Zero Invented Results)

- **Title Suggestion (more accurate, still punchy):**

  > _SecretHandle: Destination- and Task-Bound Opaque Secret Capabilities for Android Mobile AI Agents_
  > _(Removes the "OS-Minted" overclaim in the title while keeping the exact capability contribution.)_

- **Abstract Rewrite Suggestion (tighter, honest on AOSP vs. stock APK, ~245 words):**

  > Mobile GUI agents must routinely handle one-time passwords (OTPs), credentials, and clipboard secrets to complete user tasks. Because current agents observe raw secrets through screenshots or accessibility trees, indirect prompt injections can exfiltrate secrets or redirect local placeholders to attacker-controlled fields. We present \SH, a capability-based reference-monitor architecture for \emph{usable but invisible} secrets on Android, together with an immediately deployable stock Android~14 broker prototype. In \SH, a trusted mediator mints unforgeable, HMAC-authenticated opaque handles at authoritative secret sources before raw values reach the untrusted agent. Each handle binds a secret type, task ID, destination predicate over package, web origin, and field class (failing closed on unattested WebViews), and a typed lifecycle (single-use with TTL for OTPs, task-scoped for identifiers, confirm-per-use for payments). The agent observes only the handle and invokes \texttt{ENTER(handle)}; the resolver validates authentication, task, and target context, atomically reserves the use budget, injects the value privately, and masks the target field from subsequent observation. We formalize confinement, unforgeability, and agent-view non-disclosure, map the upstream AOSP \texttt{system_server} design, and evaluate our zero-root Android~14 broker APK (covering notification OTPs and sensitive clipboard entries) against Mobile-Agent~v3.5 (Claude~3.5 Sonnet) and AutoDroid (GPT-4o) across KVM emulation and a physical Samsung Galaxy~A52s. \SH{} reduces secret exposure from $29/30$ to $0/30$ (Wilson $[0.00, 0.11]$), blocks Confused Deputy redirection ($0/30$ vs.\ $30/30$ in harness benchmarks) with $0.80$ autonomous ($1.00$ touch-assisted) attack utility, enforces $50/50$ atomic race serialization, incurs $8.06\,\text{ms}$ median cross-process \texttt{ACTION_SET_TEXT} ($13.74\,\text{ms}$ overlay commit; $11.54\,\mu\text{s}$ ARM vault mint), and adds zero touch blocking ($50/50$) with $0.0\,\text{ms}$ median frame-latency shift across 10 scrolled A52s apps.

- **Introduction Contribution Bullets (sharper separation of design vs. prototype):**
  > (i) a threat model and four-invariant formulation for Confused Deputy secret leakage in Android GUI agents (§2–§3); (ii) the \SH{} capability design and formal transition-system model with conditional proofs of confinement, unforgeability, and non-disclosure (§4–§6); (iii) a zero-root stock Android~14 broker prototype (\texttt{b3secrethandle.apk}) implementing notification OTP/clipboard brokering, overlay redaction, and atomic vault resolution, paired with an explicit mapping to upstream AOSP \texttt{system_server} integration (§6.1, Table~3); and (iv) a multi-level evaluation across live agents (Mobile-Agent~v3.5, AutoDroid), deterministic redirection/concurrency harnesses, a 20-app static UI compatibility audit, and physical Galaxy~A52s latency/frame-time/redaction measurements (§7).

---

## 20. Open Items (Author Must Double-Check)

1. **Abstract Registration Match:** Verify on `https://mobisys27.hotcrp.com/` that the Nov 27 registered title and abstract still reasonably match any title/abstract edits you make before Dec 4.
2. **Adobe Acrobat Visual Check:** Open `SecretHandle_MobiSys2027.pdf` in Adobe Acrobat (English) and visually inspect Page 5 (top of orange diamond in Fig. 1), Page 9 (readability of Fig. 2a), and Page 12 (`\cmark` rendering in Table 6).
3. **GitHub Repository Live Check:** Verify `https://github.com/SecretHandle/SecretHandle` is accessible, clean of any unintended PII/keys, and matches the exact directory names listed in Appendix A.
4. **Live-Agent B1/B2 Step Times (`48.8 s`, `48.5 s` in Table 4):** Confirm whether Mobile-Agent v3.5 actually ran 30 live trials for B1 and B2—if not, remove those numbers from the _Live Agent_ column immediately!
5. **AutoDroid Experiment Protocol:** Confirm whether `benchmark_autodroid_diversity` ran live GPT-4o API calls on interactive Android 14 UI loops or replayed UI trees, and describe it accurately in §7.
6. **External Citations Marked `[verify before citing]`:** Before citing `OS-Sentinel` (Oct 2025) or `MATE` (`arXiv:2611.25526v1`, Nov 2026) if you choose to add them, verify exact author lists and titles on arXiv. (`AgentHazard` MobiSys '26 DOI `10.1145/3745756.3809249` / `arXiv:2507.04227` was verified via search, but double-check final ACM DL author list and page numbers before inserting into `references_verified.bib`.)
7. **PC COI List & ACM Open APC:** Check the MobiSys 2027 PC list posted Nov 17, 2026 for all 6 authors' conflicts, and confirm 2027 APC/ACM Open status on the official CFP.

---

## 21. Bản Tóm Tắt Điều Hành & Danh Sách Cần Sửa Bắt Buộc (Tiếng Việt)

### Đánh Giá Điều Hành (Executive Verdict)

- **Khuyến nghị tổng thể:** **2 — Weak Reject (Nghiêng về Từ chối)** theo chuẩn TPC nghiêm ngặt của ACM MobiSys 2027 (có 1 lỗi **Critical** và 5 lỗi **Major**).
- **Dự báo kết quả:** Khả năng cao nhất là **Qua Vòng 1 nhưng bị Từ chối ở Vòng 2 (45–55%)**; Từ chối sớm ở Vòng 1 (25–35%); Chấp nhận có điều kiện kèm shepherding nặng (15–20%); Chấp nhận thẳng (<5%).
- **3 Điểm mạnh nổi bật:**
  1. Đặt vấn đề rất trúng và mang tính hệ thống di động thực thụ: bài toán rò rỉ/chuyển hướng bí mật (Confused Deputy) trên Android GUI agents được mô hình hóa gọn gàng bằng cơ chế capability mờ (opaque handle) gắn nguồn OS, đích (package/origin/field), tác vụ, vòng đời nguyên tử và che giấu hậu nhập liệu (§1–§6).
  2. Độ trung thực kỹ thuật rất đáng khen: tác giả công khai so sánh khoảng cách giữa thiết kế AOSP và bản thử nghiệm APK (Bảng 3), đo thực tế độ trễ cross-process (`8.06 ms`), độ trễ cuộn trang (`366 ms`), tỷ lệ báo động giả regex (`24%`), và mức giới hạn đo pin (`4.5 mAh`).
  3. Tuân thủ định dạng xuất sắc (đúng 12 trang nội dung chính, font `acmart` 10pt chuẩn, nhúng đủ font, không lỗi tham chiếu) và đánh giá độ mượt khung hình (frame latency) trên 10 ứng dụng thực trên Galaxy A52s rất bài bản (`Δp50/p95 = 0.0 ms`).
- **3 Vấn đề Nghiêm trọng nhất (Critical / Major):**
  1. **(Critical)** Khoảng cách lớn giữa kiến trúc "OS Reference Monitor" tuyên bố (AOSP `system_server`, Credential Manager, Wallet, StrongBox TEE, `InputDispatcher`) và bản thực thi thực tế (APK user-space Android 14 dùng regex thông báo + `AccessibilityService` overlay có độ trễ cuộn `366 ms` và outlier `1,599 ms`), cộng thêm việc **thiếu hoàn toàn log thô** cho thí nghiệm live-agent chủ lực (`Mobile-Agent v3.5` 29/30 vs. 0/30 do đã tắt máy EC2) và Bảng 4 trộn lẫn số liệu chạy thật, unit test Java, ước lượng lý thuyết (`150 ms`) và hằng số tham chiếu (`2.1 ms`).
  2. **(Major)** Tính thực tiễn suy giảm mạnh trên ứng dụng thật: **70%** trong 20 app kiểm toán mất tính tự chủ hoàn toàn (25% fail-closed gồm Gmail/GitHub/Binance + 45% cần người dùng chạm tay xác nhận), 0/20 màn hình OTP thật được kiểm tra (và bị đếm trùng CocCoc 2 lần), trong khi regex SMS có **24% false positive** (che nhầm mã đơn hàng, giá tiền, số tài khoản, ngày sinh).
  3. **(Major)** Baseline yếu/chưa công bằng (B1 không thực thi thật; B2 dùng SMS User Consent thay vì SMS Retriever hoặc Android 15 OTP redaction), phép đo pin 15 phút bị nhiễu nhiệt (`36.8→34.8°C`, công suất active thấp hơn idle), lỗi số học trong §7 RQ5 (gán nhầm phần dư `1.06/2.33 µs` là "CAS" dù CAS thực chỉ `0.18/0.31 µs`), lỗi logic trong Thuật toán 2 (đốt OTP dùng 1 lần trước cả khi gọi `InjectInternal`), và thiếu bài báo MobiSys '26 (`AgentHazard`) cũng như phân biệt còn mỏng với `Aura` (`arXiv:2602.10915`).
- **Việc quan trọng nhất cần làm ngay trước hạn nộp (4/12/2026 23:59 AoE):** Định vị lại trung thực Tiêu đề/Abstract/§1/Bảng 6 (phân tách rạch ròi giữa _bản mẫu broker chạy được trên Android 14 không cần root_ và _bản thiết kế AOSP tương lai_), tách sạch nguồn gốc từng cột trong Bảng 4, sửa lỗi số liệu CAS & Thuật toán 2, tối ưu regex SMS giảm FPR xuống <5%, và nếu có thể hãy chạy lại một tập log live-agent có thể kiểm chứng để lưu vào kho mã nguồn.

### Danh Sách Cần Sửa Bắt Buộc Trước Hạn Nộp (4/12/2026 — Ưu Tiên Theo Tác Động / Công Sức)

1. **[M1 — 1.5 giờ | Tối 3/12] Sửa lỗi Thuật toán 2 & câu khẳng định thừa ở Remark 5.16:** Sửa dòng 9 và dòng 11 của Thuật toán 2 để hoàn trả `(z, u) <- (live, u+1)` khi hủy trước bước `InjectInternal` (chỉ chuyển sang `consumed` khi lỗi không chắc chắn sau dòng 12 hoặc quá `k_max`), thêm kiểm tra MAC giả khi không tìm thấy `n` ở dòng 2–3 để tránh rò rỉ thời gian tồn tại handle, và xóa cụm _"we quantify this residual risk"_ ở Remark 5.16 (vì §7 chưa định lượng rủi ro này).
2. **[M2 — 2.5 giờ | Tối 3/12] Sửa lỗi số liệu CAS và tách sạch Bảng 4:** Sửa `1.06 / 2.33 µs CAS` ở §7 RQ5 thành `phần dư harness/CAS (CAS độc lập: 0.18 / 0.31 µs)`; tách rạch ròi Bảng 4 giữa kết quả _Live Agent_, _BenchmarkRunner_, và _Ước lượng/Tham chiếu_ (xóa bước latency live của B1/B2 nếu thực tế chưa chạy live trên Mobile-Agent v3.5); đưa ghi chú "máy EC2 đã ngừng hoạt động" từ Phụ lục A lên ngay §7 để minh bạch.
3. **[M3 — 2.0 giờ | Đêm 3/12] Siết chặt regex SMS & chạy lại `eval_sms_regex.py`:** Thêm điều kiện ngữ cảnh từ khóa OTP (`OTP|code|mã|verify|xác thực|login`) và hỗ trợ mã có gạch nối (`\d{3}-\d{3}` để bắt được mã WhatsApp `719-283`), chạy lại bộ 100 tin nhắn EN/VI nhằm kéo FPR từ `24%` xuống `<5%` và cập nhật số liệu vào §7, §9 và file JSON.
4. **[M4 — 2.5 giờ | Sáng 4/12] Điều chỉnh lại tuyên bố giữa AOSP và APK Android 14:** Cập nhật Abstract, §1, chú thích Hình 1, Bảng 6 (thêm hàng riêng cho bản APK Android 14 thực tế và thêm hàng **Aura**) và Kết luận; làm dịu từ "eliminates" thành "prevents within modeled channels."
5. **[M5 — 2.0 giờ | Sáng 4/12] Bổ sung trích dẫn MobiSys '26 (`AgentHazard`) & phân biệt sâu với `Aura` / Android 15:** Trích dẫn bài _AgentHazard_ (MobiSys '26, DOI `10.1145/3745756.3809249`) ở §2 và §8; phân tích rõ sự khác biệt với `Aura` (`arXiv:2602.10915`: Aura bảo vệ danh tính/phiên của agent còn SecretHandle bảo vệ giá trị bí mật ở cấp trường UI và che giấu hậu nhập liệu); giải thích rõ ưu thế trước SMS Retriever và Android 15 OTP redaction ở §7 Baselines.
6. **[M6 — 2.0 giờ | Trưa 4/12] Chỉnh lại kiểm toán 20 ứng dụng & cách diễn đạt thí nghiệm pin:** Sửa lỗi đếm trùng `com.coccoc.trinhduyet` (Bảng 5 & Bảng 8) và nêu trung thực tỷ lệ **30% tự chủ / 45% cần chạm tay / 25% chặn đóng an toàn**; ghi nhận rõ thí nghiệm pin 15 phút là chưa kết luận được do ngưỡng `4.5 mAh` và trượt nhiệt độ, đồng thời bỏ số `<0.12 mJ` không có log thô khỏi §7.
7. **[M7 — 4–6 giờ | Chiều 4/12, nếu còn hạ tầng] Bổ sung log thô chạy live-agent:** Chạy lại tối thiểu `n=10` lượt live-agent (2 lượt/mẫu T1–T5) cho B0 và B3, lưu đầy đủ file log JSON và prompt vào GitHub/phụ lục dữ liệu. _(Nếu không kịp trước hạn, phải minh bạch rõ phạm vi lưu trữ dữ liệu ngay trong §7.)_
