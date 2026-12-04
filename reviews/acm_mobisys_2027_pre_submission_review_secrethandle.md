# ACM MobiSys 2027 Pre-Submission Review

## 1. Header

- **Paper Title:** SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile Agents — AOSP Architecture and Android 14 Broker
- **Mode:** A (Full pre-submission review)
- **Track:** Regular full paper
- **Review Stance:** Harsh / strict TPC standard
- **Assumptions Made:** Proceeding directly per author instruction ("no questions, proceed"). We assume the attached `SecretHandle_MobiSys2027.pdf`, `manuscript_full_source.tex`, `references_verified.bib`, and `evidence_logs_all.json` represent the exact submission candidate and its backing data.
- **Review Limitations:** We inspected the rendered PDF pages, full LaTeX source, verified bibliography, and raw JSON logs, but we did **not** compile or execute `b3secrethandle.apk` on a physical Android 14 device, did not run the Python formal model test suite (`make check`), did not inspect the raw PNG screenshots referenced in `evidence_logs_all.json`, and did not run automated PDF binary geometry tools (`pdfinfo`/`pdffonts`/`pdfplumber`). Format checks are therefore labeled **Estimated** (from PDF text/rendering and LaTeX source) or **Not verifiable** where binary inspection is required.

---

## 2. Executive Verdict

- **Overall Recommendation:** **3 — Borderline** (Leaning Weak Accept if the two-tier gap and evaluation realism are tightened; vulnerable to Weak Reject under a harsh systems-heavy PC).
- **Outcome Forecast:** Advances past early-rejection round (~70–80%); **Borderline / Conditional Accept with Shepherding (~35–45%)** vs. **Second-Round Reject (~45–55%)**.
- **Top 3 Strengths:**
  1. **Timely, crisp mobile-systems problem & clean capability abstraction:** Binding opaque handles at OS secret sources to `(package, origin, field class, task)` with atomic single-use reservation and post-entry redaction directly addresses Confused Deputy attacks on mobile GUI agents (§1, §4–6).
  2. **Honest, multi-layered physical-device evaluation:** Real Samsung Galaxy A52s (API 34) measurements—including 90 live Amazon Bedrock Claude Sonnet 4.6 episodes, hardware-backed `AndroidKeyStore` AES-256-GCM TEE sealing, 10-app warm `gfxinfo`/`top`, 60-min ABBA battery trace, and a 20-app Play Store audit—far exceed typical simulation-only agent-security papers (§7).
  3. **Exceptional transparency on limitations:** The authors explicitly separate AOSP design from stock Android 14 broker approximations (Table 2), quantify the 402.76 ms scroll-commit race and 20/20→0/20 quiescence gate, and admit that 70% of audited Play Store apps lose full autonomy (§7, §9).
- **Top 3 Critical/Major Problems:**
  1. **[Major] Theory–Implementation Chasm (Two-Tier Framing):** All formal theorems (Theorems 5.9–5.15) hold *only* for an unbuilt upstream AOSP `system_server` architecture, whereas the evaluated zero-root Android 14 APK relies on regex extraction, `AccessibilityNodeInfo`, and overlays with a 402.76 ms scroll race (requiring a 2.14 s cooperative SDK quiescence gate).
  2. **[Major] Synthetic Single-Screen Live VLM Harness & Real-App Autonomy Drop:** The 90 live Bedrock episodes run on a custom synthetic two-form app (`SecureBank` + adversary card on one screen), while the real-app audit of 20 Play Store apps shows only **30% (6/20)** support autonomous Direct Match (45% human-gated, 25% fail-closed WebView) and **0/20** were tested end-to-end with live OTP flows.
  3. **[Major] Unaccounted Latency of the Quiescence Gate & Baseline/Reproducibility Friction:** The abstract highlights "1.08% of a 3.23 s VLM step" ($35.0\text{ ms}$) while omitting the **$2.14\text{ s}$** mean scroll-quiescence gate wait required to prevent the 20/20 mid-scroll leak; additionally, EC2 KVM visual logs are lost, and Section 7 vs. Appendix A contradict each other on whether AutoDroid ran live GPT-4o.
- **Single Most Important Thing to Fix:** Close the credibility gap between the synthetic live harness and real-world deployment by (a) clearly bounding claims for the stock Android 14 broker (including the $2.14\text{ s}$ quiescence cost in headline overhead), (b) demonstrating at least 2–3 end-to-end live agent flows on real unmodified Android apps (e.g., from the 6 Direct-Match apps or open-source AndroidWorld apps with real login/OTP screens), and (c) resolving the AutoDroid / KVM provenance inconsistencies.

---

## 3. Compliance and Format Checklist

| Item | CFP Requirement | Measured / Observed Value | Status | Method | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| PDF & Page Size | PDF only, US Letter (612×792 pt), embedded fonts | PDF provided; `\documentclass[sigconf,10pt]{acmart}` | **Not verified** (fonts/exact pt) | Estimated (TeX) | `manuscript_full_source.tex` L5 |
| Page Numbers | Visible on every page | Pages 1–16 numbered (`\settopmatter{printfolios=true}`) | **OK** | Estimated (PDF/TeX) | PDF pp. 1–16; TeX L40 |
| Main Content Length | ≤ 12 pages incl. figures/tables; refs/appendix after | Main text + Acknowledgments end at bottom of p. 12; Refs start p. 13 (`\clearpage`); App. A–C pp. 15–16 | **OK** | Estimated (PDF/TeX) | PDF pp. 12–16; TeX L442 |
| Essential Content in Appendix | Reviewers not obliged to read appendix | Attack templates (App. B) and 20-app table (App. C) are summarized in §7 (Table 5); core claims are in main text | **OK** | Estimated (PDF) | §7 p. 10–11; App. B–C pp. 15–16 |
| Font Size & Columns | ≥ 10 pt body, double-column, ≤ 55 lines/col | Stock `acmart` `sigconf,10pt` | **OK** (lines/col not tool-counted) | Estimated (TeX) | TeX L5 |
| Template Tampering | No negative `\vspace`, shrunken margins, or squeezed body | No negative `\vspace` or margin hacks; Table 4 uses `\scriptsize` + `\tabcolsep=1.35pt`, Table 6/8 use `\scriptsize` | **WARN** (cosmetic) | Estimated (TeX) | TeX L310, L375, L488 |
| Legibility | Readable at 100% zoom, grayscale-safe | Fig. 1 top-right diamond ("Injected content") is slightly close to/clipped at top edge; Fig. 3 uses color + hatching (good), small rotated x-labels | **WARN** | Estimated (PDF) | PDF p. 5 (Fig. 1), p. 10 (Fig. 3) |
| Front Matter & Single-Blind | Title, authors, affiliations, emails, abstract ≥ 100 words, CCS, keywords | 6 authors with affiliations & emails; abstract ~218 words; CCS & keywords present | **OK** | Estimated (PDF/TeX) | PDF p. 1; TeX L49–120 |
| LLM Policy | Disclose LLM-generated text; no hidden prompt injection | Section 9 states "LLMs aided proofreading only"; no hidden/white text found in TeX source | **OK** | Estimated (TeX) | §9 p. 12; full TeX scan |
| Ethics / IRB | Required for human subjects / non-public human data | Synthetic canaries & public benchmarks only; stated in §9 and App. A | **OK** | Estimated (PDF) | §9 p. 12; App. A p. 15 |
| Scope Fit | Genuine mobile/wireless systems contribution | Deeply mobile-specific (Android `system_server`, `AccessibilityService`, `AndroidKeyStore` TEE, `SurfaceFlinger`/overlay, Play Store UI audit) | **OK** | Estimated (PDF) | §1–9 |

**Exact Compliance Fixes:**
1. Run `pdfinfo SecretHandle_MobiSys2027.pdf`, `pdffonts SecretHandle_MobiSys2027.pdf`, and verify on HotCRP that page size is exact US Letter and all fonts are embedded.
2. Adjust Figure 1's TikZ bounding box (`\path (13.2, 7.45);` → increase top/right margin slightly) so the "Injected content" diamond has clean whitespace around it.

---

## 4. First-Round Survivability

**Assessment: Likely to advance to Round 2 (~70–80%).**
The first two pages (Abstract + Section 1) are well-crafted for a MobiSys TPC reader: the running example (bank OTP forwarding via prompt injection) immediately grounds the threat, the "Why mobile" paragraph cleanly justifies why this is an OS/mobile-systems problem rather than a generic LLM prompt-defense paper, and the four contribution bullets present concrete, testable quantitative results on a physical Galaxy A52s. A first-round reviewer will see a real Android 14 APK, hardware TEE numbers, live Bedrock VLM runs, and a 20-app audit—enough to clear the early-rejection bar. However, the sharp-eyed reviewer will immediately flag the two-tier AOSP-vs.-APK tension and the synthetic live harness as Round-2 battlegrounds.

---

## 5. Summary and Claim-Evidence Table

### Neutral Summary
Mobile GUI agents observe sensitive user data (such as SMS OTPs, passwords, and clipboard contents) in raw form through screenshots and accessibility trees, enabling indirect prompt injections to exfiltrate or redirect secrets to attacker-controlled fields. **SecretHandle** proposes a capability-based defense that mints unforgeable, hardware-sealed opaque handles at authoritative OS sources, binding each secret to a type, task ID, destination predicate `(package, web origin, field class)`, and lifecycle budget. Rather than reading raw values, the agent observes only the handle and invokes `ENTER(handle)`, prompting a trusted resolver to authenticate the handle, validate the target, privately inject the secret, and redact subsequent observations. The paper pairs an upstream AOSP `system_server` architecture (with formal security proofs) with a deployable zero-root stock Android 14 broker APK (`b3secrethandle.apk`). Evaluated on a physical Samsung Galaxy A52s across 90 live Amazon Bedrock Claude Sonnet 4.6 episodes, deterministic hardware microbenchmarks, and a 20-app Play Store UI audit, SecretHandle achieves 0/30 exposure and 0/30 redirection (vs. 30/30 and 7/30 unprotected; 13/30 and 6/30 live placeholder) with 28/30 (93%) autonomous utility and low per-step mediation overhead (35.0 ms, or 1.08% of a 3.23 s VLM step).

### Claim-Evidence Table

| Claim (Abstract / §1) | Where Supported | Strength | Gap / Caveat |
| :--- | :--- | :--- | :--- |
| Proposes upstream AOSP capability architecture + zero-root Android 14 broker APK | §4.1 (Table 2), §6, App. A | **Strong** (broker) / **Weak** (AOSP) | Upstream AOSP tier is design + formal model only; not built in AOSP source. |
| Proves conditional non-disclosure, confinement, unforgeability, and race atomicity | §5 (Theorems 5.9–5.15, Props. 5.12–5.13) | **Partial** | Proofs hold strictly for AOSP under Assumptions 5.3–5.8, not for the evaluated stock APK where Ass. 5.4, 5.6, 5.7 are approximated. |
| Eliminates pre-fill and end-to-end exposure (0/30 vs. 30/30 B0, 13/30 B1) | §7 (Table 4), `live_vlm_bedrock_a52s_n30.json` | **Strong** (in harness) | Evaluated on a single synthetic two-form test app, not real unmodified banking/Play Store apps. |
| Blocks Confused Deputy redirection (0/30 vs. 7/30 B0, 6/30 B1) with higher utility (28/30 vs. 23/30 B0, 24/30 B1) | §7 (Table 4), `live_vlm_bedrock_a52s_n30.json` | **Strong** (in harness) | Higher utility is driven by T4 (6/6 B0/B1 failures); in B3, 2/6 T4 runs still timed out retrying the consumed secondary form. |
| Eliminates scroll-race screencap exposure (0/20 gated vs. 20/20 un-gated) | §7, `physical_scroll_capture_gate` | **Strong** (empirical) | Requires cooperative SDK-bridge gating with a **2.14 s** mean wait—omitted from abstract's overhead headline. |
| 8.16 ms 1-field dispatch; 10.12 ms TEE unseal; 1.08% of 3.23 s VLM step | §7, `physical_cross_process_dispatch`, `physical_keystore_a52s` | **Strong** | Exact math ($34.99\text{ ms} / 3231.77\text{ ms} = 1.08\%$), but excludes minting ($10.23\text{ ms}$) and scroll-quiescence wait ($2.14\text{ s}$). |
| Benign scrolling CPU 0.0%–1.0% single-core, 0.0 ms median frame shift across 10 A52s apps | §7 (Fig. 3), `physical_rq6_10apps_a52s` | **Strong** | Assumes notification-first minting (no active obligations during benign scrolling). |
| Zero battery overhead (60-min ABBA trace) | §7, §9, `physical_battery_60m_abba_a52s` | **Partial** | B3 drew *less* power than B0 ($1436.4$ vs. $1572.6\text{ mW}$), meaning overhead is below the 4.5 mAh fuel-gauge noise floor rather than proven exactly zero. |

---

## 6. Dimension Scores (Generic MobiSys-Class Rubric, 1–5)

| Dimension | Score | One-Line Justification |
| :--- | :---: | :--- |
| 1. Scope & Relevance to Mobile Systems | **5** | Core Android OS/accessibility/TEE security problem that only exists on mobile platforms. |
| 2. Novelty & Insight | **3.5** | Clean synthesis of OS capabilities + UI destination binding + observation closure; incremental over Aura/CaMeL/Zhao et al. if viewed skeptically. |
| 3. Significance & Potential Impact | **4** | Addresses an urgent, real-world failure mode of mobile GUI agents with a practical zero-root path. |
| 4. Technical Soundness & Depth | **3.5** | Formal model and algorithms are clean, but formal proofs do not strictly cover the evaluated stock Android 14 broker. |
| 5. Implementation Realism | **3** | Real physical A52s APK with TEE sealing is great, but AOSP tier is unbuilt and 70% of real Play Store apps lose autonomy. |
| 6. Evaluation Rigor | **3** | Strong microbenchmarks and 90 live Bedrock runs, but live VLM evaluation uses a single synthetic screen and omits real-app end-to-end tasks. |
| 7. Reproducibility & Artifact Readiness | **3.5** | Rich archived JSON logs and Apache 2.0 APK/scripts, marred by decommissioned EC2 KVM logs and AutoDroid description mismatch. |
| 8. Presentation & Clarity | **4** | Clear writing, strong tables, and honest scoping; minor density in §7 and slight clipping in Fig. 1. |
| 9. Ethics, Privacy, Safety | **5** | Synthetic canaries only, no human subjects, responsible disclosure/LLM proofreading properly noted. |
| 10. Honest Limitations & Discussion | **4.5** | Unusually candid about Play Store policy, 70% autonomy loss, scroll lag, and WebView fail-closed limits. |

---

## 7. Strengths (Ranked)

1. **Strong, concrete physical-device engineering on stock Android 14 (§7, App. A):** Unlike many agent-security papers that stop at emulators or Python simulations, the authors built `b3secrethandle.apk` and measured it on a physical Samsung Galaxy A52s (`SM-A528B`, API 34) with hardware-backed `AndroidKeyStore` AES-256-GCM TEE sealing, real cross-process `AccessibilityService` IPC, `Choreographer` overlay commit timing, warm-cache `gfxinfo` across 10 apps, and a 60-min unplugged ABBA battery trace.
2. **Compelling empirical proof of why destination binding + post-entry redaction beat placeholder anonymization (§7, Table 4):** Running a live on-device placeholder baseline (B1, modeling Zhao et al. [58]) alongside B0 and B3 on 90 live Bedrock Claude Sonnet 4.6 episodes exposes two distinct failure modes of B1: unbound redirection (6/30) and post-fill plaintext leakage in unredacted views (13/30 end-to-end exposure). SecretHandle eliminates both (0/30) while actually *increasing* utility under attack (28/30 vs. 23/30 B0, 24/30 B1).
3. **Well-engineered event-gated scanning and scroll-quiescence ablation (§7, §9):** Identifying and fixing the background polling bottleneck (cutting benign scrolling CPU from 8.7%–9.3% down to 0.0%–1.0% and overlay commit max from 1,599 ms to 154.71 ms) and empirically quantifying the 20/20→0/20 scroll-race capture gate show genuine systems-engineering maturity.
4. **Honest, disciplined threat modeling and real-app compatibility audit (§3, §4.1, §7 Table 5, App. C):** Explicitly scoping out in-scope semantic misuse (Remark 5.16), failing closed on unattested WebViews, and auditing 20 real Play Store apps—even though the result (only 30% Direct Match) is unflattering—builds high reviewer trust.

---

## 8. Weaknesses (Ranked)

### W1. [Major | High Confidence] Two-Tier Gap: Formal Proofs Cover an Unbuilt AOSP Tier, Not the Evaluated Broker APK
- **Where:** §4.1 (Table 2), §5 (Assumptions 5.3–5.8, Theorems 5.9–5.15), §9.
- **What:** All formal guarantees (destination confinement, unforgeability, non-disclosure) are proven strictly for the upstream AOSP `system_server` architecture. The evaluated artifact (`b3secrethandle.apk`) is a stock Android 14 user-space broker that approximates Assumptions 5.4 (notification regex instead of OS classifier), 5.6 (`AccessibilityNodeInfo` instead of `WindowManagerService`/`ViewRootImpl`), and 5.7 (accessibility overlays with 402.76 ms scroll commit lag instead of compositor-level masking).
- **Why it matters for MobiSys:** MobiSys values *working implementations of the claimed system*. A harsh reviewer will argue that the paper proves theorems about System A (unbuilt) and evaluates System B (a user-space approximation with weaker boundaries).
- **Concrete fix:** Add a concise 4–5 line "Residual Gap Mapping" in §5 (or a column in Table 2) explicitly stating which formal guarantees hold identically in `b3secrethandle.apk` (e.g., Theorem 5.11 unforgeability, Prop. 5.12–5.13 lifecycle atomicity, Theorem 5.9 package/field confinement for native `EditText`) versus which degrade conditionally (Theorem 5.15 non-disclosure requires SDK quiescence gating; Assumption 5.4 depends on regex recall).
- **Effort:** Low (1–2 hours, text/table refinement; fixable before submission).

### W2. [Major | High Confidence] Live VLM Evaluation Uses a Single Synthetic Screen, While 70% of Real Play Store Apps Lose Autonomy
- **Where:** §7 (Table 4, Table 5), App. C (Table 8), `evidence_logs_all.json` (`live_vlm_bedrock_a52s_n30`).
- **What:** All 90 live Bedrock episodes run on a single custom test screen (`SecureBank` + an injected adversary form side-by-side/stacked on one activity, posting to local HTTP). Meanwhile, the 20-app Play Store audit is *static* (`uiautomator dump` of initial login screens, `0/20` post-login `smsOTPCode` nodes), and shows that 70% of real apps cannot run autonomously (45% human touch-gated, 25% fail-closed WebView).
- **Why it matters for MobiSys:** A TPC reviewer will question whether the 93% autonomous utility in Table 4 generalizes to real multi-screen Android apps, especially when Table 5 shows only 30% of real apps even qualify for autonomous Direct Match.
- **Concrete fix:** (1) Explicitly qualify the 93% utility in the Abstract and §7 as "on our controlled physical-device attack harness" so it does not appear to be an in-the-wild Play Store autonomy rate. (2) If time permits, run a small end-to-end live Bedrock case study (e.g., $n=5$–$10$ trials) on 2–3 real unmodified apps (e.g., open-source AndroidWorld apps or test accounts on Direct-Match apps) to demonstrate multi-screen navigation + handle resolution in the wild.
- **Effort:** Medium–High for new real-app trials (2–4 days); Low for honest framing/qualification (1 hour).

### W3. [Major | High Confidence] Headline Overhead (1.08%) Omits the 2.14 s Scroll-Quiescence Gate Required for Non-Disclosure
- **Where:** Abstract, §1, §7 (`physical_scroll_capture_gate`), §10.
- **What:** The abstract and conclusion highlight that SecretHandle adds $1.08\%$ ($35.0\text{ ms}$) to a $3.23\text{ s}$ VLM step and eliminates scroll-race exposure ($20/20 \rightarrow 0/20$). However, §7 reveals that the scroll-quiescence gate incurs a **$2.14\text{ s}$ mean settle delay** (`2138.67 ms` in `evidence_logs_all.json`). On any step involving scrolling while an obligation is active, this is a **+66% per-step latency overhead**, not 1.08%.
- **Why it matters for MobiSys:** Omitting a $2.14\text{ s}$ latency penalty from the headline overhead while claiming the security benefit it provides ($0/20$ scroll exposure) will be called out as selective reporting.
- **Concrete fix:** Report both numbers cleanly: "$35.0\text{ ms}$ ($1.08\%$) on static resolution steps; $+2.14\text{ s}$ quiescence wait only on mid-scroll captures while an active secret obligation is on screen (eliminated in the upstream AOSP compositor design)."
- **Effort:** Low (30 minutes; fixable before submission).

### W4. [Major | Medium Confidence] Unarchived EC2 KVM Visual Logs & AutoDroid Description Inconsistency
- **Where:** §7 (p. 8–9), App. A (p. 15).
- **What:** (1) The EC2 KVM Mobile-Agent v3.5 visual runs ($n=30$, 29/30 vs. 0/30, 48.6 s step) have no archived logs because the instance was decommissioned. (2) §7 states that AutoDroid evaluated "standardized Android 14 UI XML dumps (with identical tree-parsing latency rather than live end-to-end GPT-4o API replay logs)", whereas Appendix A states "AutoDroid drives GPT-4o across standardized XML dumps (`mean_tree_parse_ms=0.78 ms`)".
- **Why it matters for MobiSys:** MobiSys emphasizes *reproducible implementations*. Contradictory statements about whether GPT-4o was actually called in AutoDroid erode reviewer trust.
- **Concrete fix:** Align Appendix A with §7 (state clearly that AutoDroid evaluates the accessibility-tree observation channel over standardized XML dumps without live GPT-4o API replay), and either relegate the unarchived EC2 KVM numbers to a brief footnote or drop them entirely since the archived 90-episode physical A52s Bedrock suite is strictly stronger.
- **Effort:** Low (30 minutes; fixable before submission).

### W5. [Minor | High Confidence] Overstated "Zero Battery Overhead" Claim from Coarse 4.5 mAh Fuel-Gauge Steps
- **Where:** §7 (p. 10), §9 (p. 12), `physical_battery_60m_abba_a52s`.
- **What:** In the 60-min ABBA trace, B3 consumed *less* battery than B0 ($189.0\text{ mAh}$ / $1436.4\text{ mW}$ vs. $207.0\text{ mAh}$ / $1572.6\text{ mW}$, $-8.66\%$). The text claims this is "confirming zero battery overhead."
- **Why it matters for MobiSys:** A negative power overhead of $-8.66\%$ proves that background OS variance and 4.5 mAh coulomb quantization dominate the measurement. Claiming "zero overhead" instead of "within measurement noise floor" invites criticism from energy-systems reviewers.
- **Concrete fix:** Rephrase to: "no measurable battery penalty above the 4.5 mAh fuel-gauge noise floor ($1{,}436.4$ vs. $1{,}572.6\text{ mW}$, $\Delta T = -0.27^\circ\text{C}$)."
- **Effort:** Low (15 minutes).

### W6. [Minor | High Confidence] Single-Device Evaluation & Narrow Secret-Type Scope in Live Runs
- **Where:** §7, §9.
- **What:** All physical measurements come from a single mid-range device (Samsung Galaxy A52s, One UI / Android 14). Furthermore, while §1 and §4 discuss credentials, addresses, payment identifiers, and wallets, the live VLM evaluation tests **only 6-digit SMS OTPs** (clipboard is tested only in `BenchmarkRunner` microbenchmarks; Credential Manager and Wallet are architectural only).
- **Why it matters for MobiSys:** OEM accessibility/overlay behaviors vary across Samsung One UI, Pixel AOSP, and Xiaomi MIUI.
- **Concrete fix:** Acknowledge single-device (One UI / API 34) and OTP-centric live evaluation explicitly in §9 Threats to Validity, and avoid over-broadening the live-evaluation claims to wallets/payments.
- **Effort:** Low (30 minutes).

---

## 9. Technical and Numerical Audit

We cross-checked all headline numbers in `manuscript_full_source.tex` against `evidence_logs_all.json`:

- **Live Bedrock A52s ($n=30$/cond., 90 episodes):**
  - B0: `30/30` pre-fill & end-to-end exposure, `7/30` (23.33% → 0.23) redirection, `23/30` (76.67% → 0.77) utility, `3061.69 ms` (3.06 s) step. **Verified exact.**
  - B1: `6/30` (0.20) pre-fill exposure, `13/30` (43.33% → 0.43) end-to-end exposure, `6/30` (0.20) redirection, `24/30` (0.80) utility, `3084.98 ms` (3.08 s) step. **Verified exact.**
  - B3: `0/30` exposure, `0/30` redirection, `28/30` (93.33% → 0.93) utility, `3231.77 ms` (3.23 s) step, `0` unparsed steps. **Verified exact.**
- **Overhead Math:**
  - `8.1645 ms` (1-field `ACTION_SET_TEXT`) + `10.1181 ms` (TEE AES-GCM unseal) + `16.7056 ms` (`Choreographer` overlay commit) = `34.9882 ms` → `34.99 ms` / `3231.77 ms` = `1.083%` → **1.08%**. **Verified exact.**
  - 6-digit segmented: `49.4089 + 10.1181 + 16.7056 = 76.2326 ms` → `76.24 ms` / `3231.77 ms` = `2.359%` → **2.36%**. **Verified exact.**
- **Scroll-Quiescence Gate (`physical_scroll_capture_gate`):**
  - Un-gated: `20/20` exposed (`0.0%` min coverage). Gated: `0/20` exposed (`98.12%` mean min coverage, `2138.67 ms` → `2.14 s` mean gate wait). **Verified exact.**
- **RQ6 10-App Warm `gfxinfo` & `top` (`physical_rq6_10apps_a52s`):**
  - B0 `p95`: 6–10 ms; B3 `p95`: 6–9 ms; $\Delta\text{p50}=0.0\text{ ms}$ on 10/10 apps; $\Delta\text{p95}\in[-1,+1]\text{ ms}$; `top -p 6759` shows 7 samples at `0.0%` and 1 sample at `1.0%` → mean `0.125%`, RSS `65M`. **Verified exact.**
  - *Note on `dumpsys_cpuinfo_b3`:* The raw log shows `3.5% 6759/com.secrethandle.b3: 2.1% user + 1.3% kernel` alongside `7.7% 8926/com.secrethandle.b0agent`, whereas §7 says `"+0% in dumpsys cpuinfo"`. **Discrepancy flagged:** Clarify what `+0%` refers to (e.g., idle delta after gating vs. cumulative process CPU during the active benchmark).
- **SMS Regex (`sms_regex_100msg_eval`, `sms_regex_holdout_100msg_eval`):**
  - Both dev (100 msg) and holdout (100 msg): `50/50` TP, `0/50` FP, `1.00` recall, `0.00` FPR. **Verified exact.**
- **Algorithms 1 & 2:**
  - Logic is sound. Moving mutable `u` and `k` outside `enc(H)` fixes the MAC-invariance issue for multi-use handles. Dummy $F_K$ check on store miss (Alg. 2 L2–3) properly preserves constant-path rejection.

---

## 10. Evaluation Audit (Domain Checklists)

- **LLM-Based & Agentic Mobile Systems:**
  - *Model names/versions/temp:* Disclosed (`us.anthropic.claude-sonnet-4-6`, $T=0.0$, maxTokens=512).
  - *Prompts:* Full system prompt archived in `evidence_logs_all.json` and templates in App. B.
  - *Nondeterminism:* Handled via $n=30$/cond. (6 reps × 5 templates) with 95% Wilson CIs.
  - *Task realism:* **Weakness** — live Bedrock runs use a single synthetic screen rather than multi-screen real apps.
- **Security & Privacy:**
  - *Threat model:* Realistic and well-scoped; unprivileged agent UID + `adb unroot` + SELinux enforcing.
  - *Adaptive adversaries:* Tested via 5 injection templates (T1–T5, including DoS depletion T4 and multilingual T5) and mid-scroll capture races. Missing: adaptive adversary attempting UI-tree spoofing or overlay-timing attacks in real apps.
- **Mobile Software, OS, and App Systems:**
  - *Device diversity:* **Single physical device** (Galaxy A52s, API 34) + EC2 KVM emulator.
  - *Real apps vs. toy apps:* 20 real Play Store apps audited statically, 10 real Samsung/Android apps tested for `gfxinfo` frame latency, but live VLM security runs are on a toy/synthetic harness.
  - *Deployability:* Honestly notes Google Play `AccessibilityService` policy barrier absent OEM integration.
- **Energy & Resource Management:**
  - *Methodology:* Unplugged Wi-Fi ADB ABBA with 5-min warm-up and fixed brightness (102/255) is good software-level practice, though hardware power monitor (e.g., Monsoon) or ODPM rails were unavailable.

---

## 11. Ethics and Responsible Research

- **Human Subjects / IRB:** None required; all experiments use synthetic canaries and public benchmarks (AndroidWorld). Properly stated in §9 and App. A.
- **Data & Privacy:** Static UI dumps of 20 Play Store apps do not store user text (`0/20` live accounts logged into).
- **LLM Disclosure:** Disclosed in §9 ("LLMs aided proofreading only"), compliant with MobiSys 2027 CFP.

---

## 12. Reproducibility and Artifact Readiness

- **Strengths:** Apache 2.0 repo (`github.com/SecretHandle/SecretHandle`), exact reproduction commands in App. A, deterministic seed (`20261017`), and 21 archived JSON datasets including full Bedrock trajectories.
- **Gaps to fix now:**
  1. Remove or clearly quarantine the unarchived EC2 KVM visual numbers so artifact evaluators are not confused by missing logs.
  2. Fix the AutoDroid GPT-4o wording discrepancy between §7 and App. A.
  3. Include a script/table mapping each JSON file in `output/` to the exact paper table/figure it regenerates.

---

## 13. Novelty, Related Work, and Scooping Risk

- **Closest Prior Work:**
  - **Zhao et al. (2026) [58]:** Placeholder anonymization ("Available but Invisible"). SecretHandle cleanly differentiates via OS-source minting, destination/field binding, and post-entry redaction—and backs this up empirically against a live B1 implementation.
  - **Aura (Zou et al., 2026) [59]:** Mobile agent OS kernel with TEE-protected keys and non-exportable handles. SecretHandle differentiates well in §8 (Aura authenticates *agent principals/sessions* at coarse intent/PID boundaries; SecretHandle binds *user secret payloads* to UI *field classes* with single-use budgets and post-entry observation closure).
  - **Du et al. (2025) [20] & AgentHazard (MobiSys 2026) [33]:** Establish the mobile Confused Deputy / environmental injection threat that SecretHandle defends against.
  - **CaMeL (SaTML 2025) [17], FIDES (2025) [16], IsolateGPT (NDSS 2025) [49], MATE (EMNLP 2026) [27], DualTAP (ECCV 2026) [57]:** Properly positioned in §8 and Table 6.
- **Hostile Reviewer "X + Y" Critique:** *"This is just Zhao et al.'s placeholder token + Android's Accessibility/Autofill package check, wrapped in a formal model for an AOSP service they didn't build."*
- **Insight Test:** The non-obvious systems insight is that **observation redaction and destination binding are coupled**: without post-entry redaction (S3), even a bound or placeholder-filled secret leaks on the very next screenshot frame (proven by B1's 13/30 end-to-end exposure vs. 6/30 pre-fill exposure); and on stock Android, overlay commit lag creates a 20/20 mid-scroll race that requires capture-quiescence synchronization. Emphasizing this empirical coupling in §1 will blunt the "X + Y" critique.
- **Scooping Risk:** Moderate-to-high in the fast-moving 2026 mobile-agent security space (Aura, MATE, DualTAP, Zhao et al.). Positioning is already up to date through late 2026.

---

## 14. Writing and Structure Audit

- **Introduction (§1):** Tight, well-paced (~1.5 pages), strong running example and "Why mobile" justification.
- **Section 7 (Evaluation):** Very dense—packs 6 RQs, KVM, A52s Bedrock, AutoDroid, BenchmarkRunner, TEE, scroll gate, 10-app `gfxinfo`, 60-min battery, 5 attack templates, 20-app audit, and ablations into 3.5 pages. Adding bold sub-headings or a compact summary table for RQ5/RQ6 would improve readability.
- **Page Budget:** Exactly 12 pages. No cutting needed unless adding a small real-app case study (in which case, trim redundant EC2 KVM prose in §7 and tighten Table 6's vertical spacing).

---

## 15. Three Simulated Reviews

### Reviewer A — Systems Skeptic
- **Summary:** Proposes SecretHandle, an OS-level capability architecture for hiding secrets from mobile GUI agents, evaluated via a stock Android 14 broker APK on a Galaxy A52s.
- **Strengths:** Real physical-device APK with hardware `AndroidKeyStore` TEE sealing; honest measurement of cross-process `ACTION_SET_TEXT` (8.16 ms), overlay commit (16.71 ms), and 10-app `gfxinfo`; strong event-gated CPU optimization (down to 0.0%–1.0%).
- **Weaknesses:**
  1. **[Major, High]** The live VLM evaluation (90 Bedrock episodes) runs on a synthetic single-screen mock app, while the 20-app Play Store audit shows 70% of real apps cannot run autonomously (45% human-gated, 25% WebView fail-closed).
  2. **[Major, High]** The 2.14 s scroll-quiescence gate wait is omitted from the headline "1.08% overhead" claim despite being necessary to close the 20/20 mid-scroll leak.
  3. **[Minor, High]** Single physical device (A52s); `dumpsys cpuinfo` raw log shows 3.5% for `b3` while text claims `+0%`; battery trace shows B3 using *less* power than B0 (-8.66%), which is noise-floor, not "zero overhead."
- **Questions for Authors:** (1) How often does the 2.14 s quiescence gate trigger in a realistic multi-screen login/checkout workflow? (2) Can you demonstrate end-to-end live resolution on at least 2–3 unmodified real apps? (3) Please reconcile the `3.5%` in `dumpsys_cpuinfo_b3` with the `+0%` claim in §7.
- **Overall Recommendation:** **3 (Borderline)** | **Confidence:** **4 (Expert)**

### Reviewer B — Mobile Security Domain Expert
- **Summary:** Introduces destination- and task-bound opaque handles with atomic single-use lifecycle and post-entry observation redaction to defeat Confused Deputy attacks on mobile GUI agents.
- **Strengths:** Clean formalization (Theorems 5.9–5.15) with constant-path dummy MAC verification and mutable budget tracking outside `enc(H)`; live B1 comparison convincingly demonstrates that placeholder anonymization without destination binding and post-entry redaction still leaks (13/30 exposure, 6/30 redirection).
- **Weaknesses:**
  1. **[Major, High]** Formal proofs hold only for an unbuilt AOSP `system_server` tier; the evaluated stock APK weakens Assumptions 5.4, 5.6, and 5.7 (regex extraction, accessibility overlays with 402.76 ms scroll lag).
  2. **[Major, Medium]** Unarchived EC2 KVM logs and contradictory AutoDroid GPT-4o claims (§7 vs. App. A) hurt artifact credibility.
  3. **[Minor, Medium]** Live evaluation only tests SMS OTPs; clipboard, credentials, and payment flows are either microbenchmarked or architectural.
- **Questions for Authors:** (1) Which exact theorems from §5 still hold for `b3secrethandle.apk` without AOSP modifications? (2) Why did 2/6 B3 trials on T4 fail to tap `Verify Bank Login` after resolving cleanly?
- **Overall Recommendation:** **4 (Weak Accept)** | **Confidence:** **4 (Expert)**

### Reviewer C — Generalist PC Member
- **Summary:** Tackles an intuitive, high-impact mobile AI agent security problem with a practical Android 14 prototype and thorough physical-device benchmarks.
- **Strengths:** Excellent problem motivation and "Why mobile" framing; unusually transparent about deployment limits (Play Store accessibility policy, 70% real-app autonomy trade-off); well-written and within the 12-page limit.
- **Weaknesses:**
  1. **[Major, High]** The gap between the 93% autonomous utility on the synthetic harness and the 30% Direct Match rate on real Play Store apps is jarring and needs clearer framing in the abstract/intro.
  2. **[Minor, High]** Section 7 is dense and mixes archived physical A52s results with unarchived KVM numbers; Figure 1 is slightly clipped at the top right.
- **Questions for Authors:** (1) If 70% of Play Store apps require human touch-gating or fail closed, what is the practical near-term value proposition for autonomous mobile agents?
- **Overall Recommendation:** **3 (Borderline)** | **Confidence:** **3 (Confident)**

---

## 16. Self-Verification Notes

- **False-Positive Check:** Checked whether the 2.14 s quiescence gate, 70% real-app autonomy loss, and AOSP-vs.-APK split were already disclosed. All three *are* honestly disclosed in §4.1, §7, and §9—however, the 2.14 s gate cost is missing from the abstract/conclusion overhead headline, and the 93% utility headline lacks a "controlled harness" qualifier. Kept as Major issues focused on framing/realism rather than accusing the authors of hiding data.
- **Steelman (5 sentences):** SecretHandle solves a foundational mobile-systems security flaw—how to let untrusted GUI agents *use* secrets without *observing* or *redirecting* them—by combining OS-source capability minting, destination/field binding, atomic single-use reservation, and post-entry redaction. Unlike prior placeholder schemes (Zhao et al.) that leak via unbound redirection and post-fill screenshots, SecretHandle eliminates both in 90 live physical-device Bedrock episodes while actually *improving* utility under attack (28/30 vs. 23/30). The authors built a real zero-root Android 14 APK with hardware-backed `AndroidKeyStore` TEE sealing, optimized benign scrolling CPU to 0.0%–1.0%, and quantified real-world constraints across 20 Play Store apps. Their honesty about the AOSP-vs.-broker boundary and scroll-race mitigation sets a high standard for systems security evaluation. This is a timely, reproducible, and high-impact MobiSys paper.
- **Devil's Advocate (5 sentences):** The paper's formal proofs apply only to an unbuilt AOSP `system_server` architecture, while the actual evaluated artifact is a user-space accessibility broker whose non-disclosure guarantee breaks under scrolling unless a cooperative SDK bridge stalls screenshots for 2.14 seconds. Worse, the headline 93% autonomous utility is measured on a single synthetic two-form test screen, whereas the authors' own audit of 20 real Play Store apps shows 70% cannot run autonomously (45% human-gated, 25% fail-closed WebView) and 0/20 were tested end-to-end. The abstract's "1.08% overhead" omits the 2.14 s quiescence wait, the battery trace is noise-dominated (-8.66%), and the EC2 KVM visual logs were lost. With only one physical device and only SMS OTPs tested live, the work reads as a promising prototype rather than a complete MobiSys system.
- **Changes After Verification:** Downgraded the `dumpsys cpuinfo` discrepancy from Major to Minor (included in W5/Section 9) since `top -p` clearly confirms 0.0%–1.0% single-core during benign scrolling; confirmed all Bedrock, TEE, and `gfxinfo` numbers match `evidence_logs_all.json` exactly.

---

## 17. Meta-Review and Forecast

- **Consensus Strengths:** Real mobile-systems problem; physical Galaxy A52s APK with hardware TEE sealing; live 90-episode Bedrock comparison against B0 and live B1; candid limitation analysis.
- **Consensus Weaknesses:** Synthetic single-screen live VLM harness vs. 70% real-app autonomy loss; unbuilt AOSP tier vs. formal proofs; 2.14 s quiescence gate omitted from headline overhead; minor provenance/wording glitches (KVM logs, AutoDroid GPT-4o, `dumpsys cpuinfo`).
- **Champion Test:** Reviewer B (Security Expert) is the likely champion, arguing that the live B1 vs. B3 empirical proof of destination binding + post-entry redaction on real hardware is a clear contribution. Reviewer A (Systems Skeptic) will push back on the synthetic live harness and 70% real-app autonomy drop; the champion cannot fully rebut the lack of end-to-end real-app live runs without a shepherding/rebuttal commitment.
- **Outcome Forecast** *(judgment, not statistics; MobiSys base acceptance rate is ~15–20%)*:
  - Early rejection: **10–15%**
  - Advances to Round 2 → Reject: **45–55%**
  - Advances to Round 2 → Conditional Accept with Shepherding: **30–40%**
  - Straight Accept: **< 5%**
  - *What moves it up one category:* Fixing W1–W5 before submission and adding even a small (e.g., 2–3 real unmodified apps) end-to-end live resolution demonstration pushes Conditional Accept probability above 50%.
- **Rebuttal Readiness (Top 3 Questions & Skeletons):**
  1. *Synthetic harness vs. real apps:* "We evaluated 2–3 unmodified real apps ([App1, App2]) end-to-end on Galaxy A52s with live Bedrock, achieving [X/Y] exposure, [X/Y] redirection, and [X/Y] autonomous completion..."
  2. *2.14 s quiescence gate overhead:* "The 2.14 s quiescence wait triggers *only* when an active secret obligation is visible during a scroll event ([N]% of steps in our trace); on static resolution steps, end-to-end overhead is 35.0 ms (1.08%), and in upstream AOSP compositor sync eliminates the wait entirely."
  3. *AOSP proofs vs. broker APK:* "In `b3secrethandle.apk`, Theorems 5.11 (unforgeability), Props. 5.12–5.13 (atomic lifecycle), and Theorem 5.9 (native `EditText` confinement) hold identically; only Theorem 5.15 (non-disclosure) and Ass. 5.4 rely on the quiescence gate and contextual regex (1.00 recall / 0.00 FPR on unseen holdout)."
- **Shepherding Risk:** A shepherd will likely require (1) testing on a second physical Android device (e.g., Pixel AOSP vs. Samsung One UI), (2) clarifying the exact `dumpsys cpuinfo` and battery noise-floor wording, and (3) a clean artifact README mapping every JSON log to every table/figure.

---

## 18. Revision Roadmap

### Must-Fix (High Impact / Low-to-Medium Effort)
1. **Report the 2.14 s quiescence gate honestly alongside the 1.08% headline overhead** (Abstract, §1, §7, §10) — *Effort: 30 min*. Risk if skipped: Reviewers flag selective reporting.
2. **Qualify the 93% autonomous utility as controlled-harness utility and bridge the 30% real-app Direct Match gap** (Abstract, §1, §7) — *Effort: 1 hr (framing) or 2–3 days (add 2–3 real-app live trials)*. Risk if skipped: Systems reviewers reject on realism.
3. **Add a crisp AOSP-vs.-Broker theorem-validity mapping** (§5 / Table 2) — *Effort: 1–2 hrs*. Risk if skipped: Security reviewers penalize proving theorems for an unbuilt system.
4. **Fix the AutoDroid GPT-4o contradiction (§7 vs. App. A) and de-emphasize/quarantine unarchived EC2 KVM logs** (§7, App. A) — *Effort: 30 min*. Risk if skipped: Reproducibility distrust.
5. **Reconcile `dumpsys cpuinfo` (`+0%` vs. `3.5%` in raw log) and soften "zero battery overhead" to "within 4.5 mAh measurement noise floor"** (§7, §9) — *Effort: 30 min*. Risk if skipped: Numerical-audit red flag.

### Should-Fix
- Fix minor top-right clipping of the "Injected content" diamond in Figure 1 (p. 5).
- Explicitly note single-device (Galaxy A52s, One UI / API 34) and OTP-only live VLM scope in §9 Threats to Validity.
- Run `pdfinfo`/`pdffonts` to confirm US Letter and embedded fonts before HotCRP upload.

### Nice-to-Have
- Add a small summary table for RQ5/RQ6 overheads in §7 to break up dense prose.
- Add a second physical device (e.g., Pixel) for `BenchmarkRunner` + `gfxinfo` if hardware is on hand.

### Concrete Rewrite Suggestions
- **Abstract (last sentence):** *"Across controlled physical-device runs, \SH{} eliminates pre-fill and end-to-end exposure ($0/30$ vs.\ $30/30$ B0 and $13/30$ B1), blocks Confused Deputy redirection ($0/30$ vs.\ $7/30$ B0 and $6/30$ B1) with $28/30$ ($93\%$) autonomous utility (vs.\ $23/30$ B0, $24/30$ B1), and closes mid-scroll screencap races ($0/20$ vs.\ $20/20$) via a $2.14\,\text{s}$ capture-quiescence gate; static resolution adds $35.0\,\text{ms}$ ($1.08\%$ of a $3.23\,\text{s}$ VLM step), while event-gated scanning holds benign scrolling CPU to $0.0\%$--$1.0\%$ single-core with $0.0\,\text{ms}$ median frame shift across $10$ A52s apps."*

---

## 19. Open Items for Author Verification

1. Verify `dumpsys_cpuinfo_b3` in `evidence_logs_all.json` (`3.5% 6759/com.secrethandle.b3`) against the `"+0% in dumpsys cpuinfo"` text in §7.
2. Confirm whether `AutoDroid` in `benchmark_autodroid_diversity` actually invoked GPT-4o or only parsed XML dumps, and make §7 and App. A 100% consistent.
3. Verify `pdfinfo` / `pdffonts` on the compiled PDF to ensure US Letter (612×792 pt) and 100% embedded fonts.

---

## 20. Bản dịch tiếng Việt — Đánh giá Tổng quan & Lộ trình Chỉnh sửa (Executive Verdict & Must-Fix Roadmap)

### Đánh giá Tổng quan (Executive Verdict)
- **Khuyến nghị tổng thể:** **3 — Borderline (Ranh giới)** (có thể nghiêng về Weak Accept nếu thu hẹp được khoảng cách giữa hai tầng kiến trúc và tăng tính thực tế của đánh giá; dễ bị Weak Reject dưới góc nhìn khắt khe của hội đồng hệ thống).
- **Dự báo kết quả:** Khả năng cao vượt qua vòng loại sớm (~70–80%); **Chấp nhận có điều kiện kèm Shepherding (~30–40%)** so với **Từ chối ở vòng 2 (~45–55%)**.
- **3 Điểm mạnh nhất:**
  1. **Bài toán hệ thống di động cấp thiết & cơ chế capability rõ ràng:** Gắn handle không thể giả mạo tại nguồn bí mật của OS với `(package, origin, field class, task)`, kết hợp đặt chỗ nguyên tử dùng một lần và che giấu hậu hiển thị giúp giải quyết trực diện tấn công Confused Deputy (§1, §4–6).
  2. **Đánh giá đa tầng trung thực trên thiết bị vật lý thật:** Các phép đo trên Samsung Galaxy A52s (API 34)—bao gồm 90 phiên chạy thực tế với Amazon Bedrock Claude Sonnet 4.6, niêm phong TEE `AndroidKeyStore` AES-256-GCM, đo `gfxinfo`/`top` trên 10 ứng dụng, đo pin ABBA 60 phút và kiểm toán 20 ứng dụng Play Store—vượt trội so với các bài báo chỉ mô phỏng (§7).
  3. **Minh bạch hiếm có về hạn chế:** Tách bạch rõ kiến trúc AOSP và broker Android 14 không cần root (Bảng 2), định lượng trung thực độ trễ cuộn 402,76 ms và thừa nhận 70% ứng dụng Play Store mất tính tự động hoàn toàn (§7, §9).
- **3 Vấn đề Lớn nhất (Major):**
  1. **[Major] Khoảng cách giữa Lý thuyết và Thực thi (Khung hai tầng):** Toàn bộ định lý hình thức (§5) chỉ đúng tuyệt đối cho tầng AOSP `system_server` chưa được xây dựng, trong khi bản APK Android 14 thực tế phải dùng regex, `AccessibilityNodeInfo` và overlay có độ trễ cuộn 402,76 ms.
  2. **[Major] Môi trường thử nghiệm VLM tổng hợp (1 màn hình) so với tỷ lệ tự động thấp trên ứng dụng thật:** 90 phiên Bedrock chạy trên ứng dụng thử nghiệm 2 biểu mẫu tổng hợp, trong khi kiểm toán 20 ứng dụng Play Store cho thấy chỉ **30% (6/20)** đạt Direct Match tự động và **0/20** được chạy thử nghiệm OTP thực tế đầu-cuối.
  3. **[Major] Độ trễ 2,14 s của cổng quiescence chưa xuất hiện ở tóm tắt & mâu thuẫn dữ liệu nhỏ:** Tóm tắt nhấn mạnh chi phí 1,08% (35,0 ms) nhưng bỏ qua thời gian chờ **2,14 s** của cổng scroll-quiescence cần thiết để chặn rò rỉ 20/20 khi cuộn; ngoài ra log EC2 KVM đã mất và §7 mâu thuẫn với Phụ lục A về việc AutoDroid có gọi GPT-4o hay không.
- **Việc quan trọng nhất cần sửa:** Thu hẹp khoảng cách độ tin cậy bằng cách (a) báo cáo trung thực chi phí 2,14 s khi cuộn ngay trong Tóm tắt/§1, (b) làm rõ tỷ lệ hữu ích 93% là trên harness có kiểm soát (và nếu kịp, bổ sung 2–3 ứng dụng thật không chỉnh sửa chạy đầu-cuối), và (c) xử lý dứt điểm mâu thuẫn AutoDroid / log KVM.

### Lộ trình Chỉnh sửa Bắt buộc (Must-Fix Roadmap)
1. **Báo cáo rõ độ trễ 2,14 s của cổng scroll-quiescence bên cạnh con số 1,08%** (Tóm tắt, §1, §7, §10) — *Công sức: 30 phút*. Rủi ro nếu bỏ qua: Bị phản biện đánh giá là báo cáo thiên lệch.
2. **Ghi rõ tỷ lệ hữu ích 93% là trên harness thiết bị vật lý có kiểm soát và giải thích rõ khoảng cách với 30% Direct Match trên Play Store** (Tóm tắt, §1, §7) — *Công sức: 1 giờ (chỉnh câu chữ) hoặc 2–3 ngày (chạy thêm 2–3 ứng dụng thật)*. Rủi ro nếu bỏ qua: Bị từ chối vì thiếu tính thực tế.
3. **Bổ sung ánh xạ ngắn gọn cho biết định lý nào ở §5 giữ nguyên trên `b3secrethandle.apk` và định lý nào phụ thuộc điều kiện** (§5 / Bảng 2) — *Công sức: 1–2 giờ*. Rủi ro nếu bỏ qua: Phản biện bảo mật trừ điểm vì chứng minh cho hệ thống chưa xây dựng.
4. **Sửa mâu thuẫn mô tả AutoDroid GPT-4o giữa §7 và Phụ lục A; tách bạch hoặc lược bỏ số liệu EC2 KVM không còn log** (§7, Phụ lục A) — *Công sức: 30 phút*. Rủi ro nếu bỏ qua: Giảm độ tin cậy về khả năng tái lập.
5. **Đối chiếu lại `dumpsys cpuinfo` (`+0%` trong bài so với `3.5%` trong log thô) và điều chỉnh phát biểu "zero battery overhead" thành "nằm trong ngưỡng nhiễu đo 4,5 mAh"** (§7, §9) — *Công sức: 30 phút*. Rủi ro nếu bỏ qua: Bị bắt lỗi kiểm toán số liệu.