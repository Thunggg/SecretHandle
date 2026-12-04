# ACM MobiSys 2027 Mode B Delta Re-Review: SecretHandle

## 1. Header

- **Paper Title:** *SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile GUI Agents on Android*
- **Short Name / Slug:** `secrethandle`
- **Review Mode:** Mode B (Re-review of revised version — Shepherd / Delta mode)
- **Track:** Regular full paper
- **Review Stance:** Balanced (with strict Mode B scope lock)
- **Baseline Compared Against:** `previous_review_mobisys2027.md` (and author's `revision_checklist.md`)
- **Review Limitations:** Could not execute `b3secrethandle.apk` or browse external URLs; PDF layout and numbers were verified directly from `SecretHandle_MobiSys2027_2.pdf`, the attached LaTeX source, `references_verified_2.bib`, and `evidence_logs_all_2.json`.

---

## 2. Executive Verdict

- **Updated Overall Recommendation:** **4 / 5 — Weak Accept** *(upgraded from 2 / 5 Weak Reject)*
- **Updated Outcome Forecast:** **Advances, then Conditional Accept with Shepherding (55–65%)** *(most likely)*; **Direct Accept (15–20%)**; **Advances to Round 2, then Reject (15–25%)**; **Early Rejection (<5%)**.
- **What Changed the Verdict:** Every Critical and Major blocker from the previous review has been credibly resolved with matching archived logs: (1) `b3secrethandle.apk` now resolves natively on unmodified real apps (`Wallabag`, `GitNex`, `Ultrasonic`: `6/6` resolved, `0/6` leaks, `3/3` wrong-binding blocks across 12 real apps / 51 live episodes); (2) baseline comparisons are now fair and symmetric (live per-frame RapidOCR B1-Full, live SMS Consent B2, symmetric `W_atk`/`R_exfil` reporting, corrected Wilson CIs); (3) cross-VLM generalization is validated on a capable second VLM (Claude Haiku 4.5: `100%` B0 utility → `80–86.7%` B3 utility, `0/15` leaks, plus Pixtral Large and Nova Pro); and (4) all 5 prior numerical/log discrepancies and missing 2026 citations (`PrivacyGuard`, `OS-Sentinel`) are cleaned up.
- **Submission Status:** **Ready to submit — stop iterating** after one 5-minute JSON check (`N1` below). The only remaining open items (Android 15+ second-device check and active-brokering power) are transparently disclosed in §9 and are well within normal MobiSys shepherding scope.

---

## 3. Delta Table (Mapping Every Issue from `previous_review_mobisys2027.md`)

| ID | Issue from Previous Review | Prev. Severity | Status | Evidence in Revision (Section / Page / Table / Log) |
| :--- | :--- | :---: | :---: | :--- |
| **W1** | Synthetic two-card harness only; single VLM; single device; 0/20 real OTP/app resolutions | **Critical** | **Partially Resolved** *(Critical blocker cleared)* | **Real-app E2E resolved:** §7.4 (P10) & `live_vlm_real_nonflag_apps_a52s` demonstrate `6/6` native B3 resolutions (`0/6` leaks) + `3/3` `DESTINATION_MISMATCH` blocks on 3 unmodified OSS apps (`Wallabag`, `GitNex`, `Ultrasonic`) via Material `TextInputLayout` traversal, across 12 unmodified apps (51 ep.). **Multi-VLM resolved:** §7.2 (P9) adds Claude Haiku 4.5 (`100%` B0 → `80%` auto / `86.7%` touch B3, `0/15` exp.), Pixtral Large 124B (`4/15` B0 redirects across T1/T3/T4/T5; `0/15` B3 redirects; lookaround fix `0/3`), and Nova Pro. **Live segmented & clipboard resolved:** §7.2 (`n=6` each). *Remaining:* single physical phone (Galaxy A52s, API 34) and Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` survival remain unverified (candidly scoped in §9 P12). |
| **W2** | Crippled B1 baseline (omitted OCR), flawed `E_pre` exposure metric, asymmetric B0/B1 reporting, unmeasured B2 `2.1 ms` | **Critical** | **Resolved** | §7.1–7.2 (P9), Table 4 (P10), `live_vlm_bedrock_b1full_n30`, `live_vlm_strong_t13_and_b2_a52s`, `physical_b2_kmax_nonbedrock_a52s`: Added live per-frame host RapidOCR B1-Full (`1,701.07 ms/fr.`, `0/30` post-fill misses, yet `9/30` `W_atk` / `8/30` `/exfil`); added live B2 (`n=15`, `15/15` post-consent leak, `5/15` redirects, `70.53 ms` measured A52s Autofill roundtrip); split `E_pre` cleanly from `W_atk` and `R_exfil` symmetrically across all rows; fixed `b1full` Wilson CI to `[0.1666, 0.4788]`. |
| **W3** | Chasm between unimplemented AOSP blueprint and stock APK; Fig. 1 only shows AOSP; Theorem 5.11 mismatch | **Major** | **Partially Resolved** *(Path B cleanly executed)* | Fig. 1 (P5) redesigned into two panels: **(a) Evaluated Zero-Root Broker (`b3secrethandle.apk`)** vs. **(b) Upstream AOSP Target (Blueprint)**. Abstract, §1, §4.1 (Table 2), §5, and §9 consistently separate implemented APK from AOSP blueprint; Theorem 5.11 (P7) explicitly maps the `2^24` visual alias + `k_max=3` online bound (`3/2^24`). AOSP remains a blueprint (honestly scoped). |
| **W4** | Untriggered live `k_max=3` in T4 (`0/30`); missing adaptive adversary; Alg. 2 Line 9 missing expiry re-check | **Major** | **Resolved** | §7.3 (P9–10), Alg. 2 Line 9 (P8), `live_vlm_extended_realapps_a52s`, `physical_live_kmax3_toctou_a52s`, `sms_regex_adaptive_eval`: Dedicated live 3-strike T4 runs (`n=6`) triggered `k_max=3` revocation `6/6` times + touch fallback (`0/6` leaks); added adaptive regex evasion audit (`3/10` recall), coarse focus-swap TOCTOU (`10/10` aborts at `271.11 ms`, intra-IPC window noted), strengthened T1–T3 (`n=18/cond.`), and Alg. 2 Line 9 `t' ∉ [t_i, t_e)` re-check (`78` unit tests). |
| **W5** | Misleading `8.16 ms*` in Table 4; un-evaluated patched B3 overlay fix; unspecified quiescence gate; noisy idle-only battery trace | **Major** | **Partially Resolved** | Table 4 (P10) now headlines full static latency **`52.1 ms*`** (`52.09 ms` = mint + HMAC + IPC + reveal + inject + overlay) alongside `+2.06–2.75 s` scroll gate; patched B3 (`n=30`) re-evaluated (`30/30` utility, `2.83` st., `9.18 s`, framed honestly as non-interleaved UX cue ablation); quiescence gate specified (§4.1/§7.2) and swept across `{400, 700, 1000, 2000} ms` (`0/20` leaks). *Remaining:* active-brokering power deferred to ODPM/Monsoon (§7.5, §9). |
| **W6** | Missing concurrent 2026 work (`PrivacyGuard`, `OS-Sentinel`) & `MATE` venue error | **Major** | **Resolved** | §8 (P11) and Table 6 (P12) now cite and differentiate `PrivacyGuard` (`yuan2026privacyguard`) and `OS-Sentinel` (`sun2026ossentinel`); `references_verified_2.bib` fixes `MATE` (`jang2026mate`) to *Findings of EMNLP 2026*. |
| **W7** | Presentation density, cramped Table 4/Table 2, tiny Fig. 3, unreferenced Eq. (1), JSON/log cleanup, asset overclaiming | **Minor** | **Resolved** | §7 restructured into `7.1–7.5`; Table 4 promoted to `table*` (`\footnotesize`); Table 2 relaxed (`\tabcolsep=3.0pt`); Fig. 3 enlarged (`height=3.05cm`, `\footnotesize`); `Eq. (1)` referenced (P6); KVM `Clock` `total_frames=0` (`4950 ms` sentinel) explained transparently (§7.5 & JSON); Nova Pro 5 empty `/exfil` taps clarified (§7.2 & JSON); `n=5` scroll mask updates disclosed (§7.3); acronyms expanded (`CCT`, `DOM`, `CAS`, `ODPM`, `A2A`); `AttestedResolutionReceipt` and legacy unarchived pilot removed; asset claims narrowed to SMS OTPs & sensitive clipboards; Samsung One UI Keyboard responsible disclosure noted (§9). |
| **N1** | *(New-Regression)* Minor 1-count mismatch in `live_vlm_bedrock_b1full_n30.json` (`true_pre_fill_exposure_count = 1`) vs. Table 4 (`E_pre = 0.00*`) | **Minor** | **New-Regression** | In `evidence_logs_all_2.json` (`live_vlm_bedrock_b1full_n30.summary.B1`), `true_pre_fill_exposure_count` is `1` (`0.0333`), whereas Table 4 (P10) reports `E_pre = 0.00*` (footnote `★`). Reconcile this single JSON field (verify whether trial `B1FULL_T5_30` or another trial incremented it) so the artifact matches Table 4 100%. |

---

## 4. Phase 1 Compliance & Format Re-Check

| Item | Revised Measurement / Observation | Status |
| :--- | :--- | :---: |
| Main content length | Ends cleanly on **Page 12** (Conclusion + Acknowledgments); References P13–15; Appendices A–C P15–17 | **OK** |
| Page numbers & size | US Letter, numbered pages `1–17`, stock `\documentclass[sigconf,10pt]{acmart}` | **OK** |
| Front matter & single-blind | 6 authors with affiliations & emails; abstract ~165 words (`>= 100`); CCS & keywords present | **OK** |
| Table & figure legibility | Table 4 (`table*`, `4.0pt` colsep), Table 2 (`3.0pt` colsep), Fig. 1 (two-panel), Fig. 3 (`3.05cm`, `\footnotesize`) are all substantially cleaner and legible | **OK** |
| BibTeX & `\ref` parity | 61/61 citations matched in `references_verified_2.bib`; zero dangling references | **OK** |
| Ethics & LLM disclosure | Proofreading-only LLM disclosure, synthetic-canary ethics, and Samsung One UI Keyboard responsible disclosure present in §9 (P12) | **OK** |

---

## 5. Updated Dimension Scores (Balanced Stance)

| Dimension | Prev. Score | New Score | Justification |
| :--- | :---: | :---: | :--- |
| 1. Scope and relevance to mobile systems | 5 | **5** | Core Android OS/agent security problem with concrete mobile mechanisms. |
| 2. Novelty and insight | 3 | **3** | Clean coupled binding+redaction+quiescence insight, now well-differentiated from `PrivacyGuard`, `Aura`, and `OS-Sentinel`. |
| 3. Significance and potential impact | 4 | **4** | High-impact defense for emerging mobile GUI agents. |
| 4. Technical soundness and depth | 3 | **4** | Alg. 2 Line 9 expiry race fixed, Theorem 5.11 aligned to broker alias, live `k_max=3` and adaptive regex/TOCTOU verified. |
| 5. Implementation realism | 2 | **4** | Real unmodified-app native resolution (`6/6` + `3/3` mismatch blocks on `Wallabag`/`GitNex`/`Ultrasonic`) + live segmented/clipboard; single API 34 phone remains the only realism limit. |
| 6. Evaluation rigor | 2 | **4** | Live RapidOCR B1-Full, live B2, 4 VLMs (incl. Haiku 4.5 `100%`→`80–86.7%`), 12 real apps / 51 ep., quiescence sweep, and clean JSON/Table 4 parity (barring `N1`). |
| 7. Reproducibility and artifact readiness | 4 | **5** | 36 archived JSON logs, RapidOCR config, verbatim prompt, clean 1-to-1 provenance. |
| 8. Presentation and clarity | 3 | **4** | Clean §7.1–7.5 structure, two-panel Fig. 1, readable `table*` Table 4 and enlarged Fig. 3, acronyms expanded. |
| 9. Ethics, privacy, safety | 4 | **5** | Synthetic canaries, LLM disclosure, app-testing ethics, and Samsung One UI Keyboard responsible disclosure. |
| 10. Honest limitations and discussion | 5 | **5** | Exemplary candor on AOSP blueprint, Android 15+ unverified status, regex adaptive misses, and battery noise floor. |

---

## 6. Remaining Unresolved Items

- **Must-Fix (5 minutes, before final PDF upload):**
  1. **[N1]** Reconcile `true_pre_fill_exposure_count: 1` (`0.0333`) in `live_vlm_bedrock_b1full_n30.json` against `E_pre = 0.00*` in Table 4 (either fix the JSON counter if it was an artifact of `B1FULL_T5_30`'s `/exfil` flag, or update Table 4 to `0.03`).
- **Expected Shepherding / Rebuttal Items (No need to block submission):**
  1. Verifying `b3secrethandle.apk`'s `NotificationListenerService` behavior on an Android 15/16 device (API 35/36) under `RECEIVE_SENSITIVE_NOTIFICATIONS`.
  2. Measuring active-brokering power via ODPM/Monsoon rails.

**Final Shepherd Verdict:** **Ready to submit — stop iterating** once `N1` is checked!

---

## 7. Bản dịch tiếng Việt: Nhận định tổng quan & Hạng mục còn lại

- **Khuyến nghị tổng thể mới:** **4 / 5 — Weak Accept (Chấp nhận nhẹ)** *(tăng mạnh từ 2 / 5 Weak Reject)*
- **Dự báo kết quả mới:** **Qua vòng 2 và được Chấp nhận có điều kiện kèm Shepherding (55–65%)** *(khả năng cao nhất)*; **Chấp nhận thẳng (15–20%)**; **Bị loại ở vòng 2 (15–25%)**; **Loại sớm vòng 1 (<5%)**.
- **Lý do điểm tăng mạnh:** Toàn bộ các điểm nghẽn Critical và Major từ bản review trước đã được xử lý thuyết phục kèm log đối chứng đầy đủ: (1) giải mã/điền thành công trực tiếp trên 3 ứng dụng native nguyên bản (`Wallabag`, `GitNex`, `Ultrasonic`: `6/6` thành công, `0/6` lộ, `3/3` chặn sai đích trong 51 lượt trên 12 app thật); (2) baseline công bằng và đối xứng (RapidOCR B1-Full chạy thật, B2 chạy thật, tách rõ `E_pre`/`W_atk`/`R_exfil`, sửa Wilson CI); (3) mở rộng sang VLM thứ 2 đủ năng lực (Claude Haiku 4.5: `100%` B0 → `80–86.7%` B3, `0/15` lộ, cùng Pixtral Large và Nova Pro); và (4) dọn sạch toàn bộ 5 lỗi lệch số liệu/log (`Clock` KVM, Nova Pro, `n=5`, tổng tĩnh `52,1 ms`), sửa Dòng 9 Thuật toán 2, bổ sung `PrivacyGuard` & `OS-Sentinel`, và trình bày lại Hình 1, Bảng 4, Hình 3, Mục 7.1–7.5 gọn đẹp trong đúng 12 trang.
- **Hạng mục Bắt buộc sửa còn lại (chỉ mất ~5 phút):**
  1. **[N1 — Lỗi nhỏ mới phát sinh]:** Kiểm tra lại trường `true_pre_fill_exposure_count: 1` (`0.0333`) trong `live_vlm_bedrock_b1full_n30.json` đang lệch nhẹ so với `E_pre = 0.00*` trong Bảng 4 để file JSON khớp 100% với bảng.
- **Kết luận chốt:** **Đã sẵn sàng nộp bài — dừng vòng lặp AI review** ngay sau khi kiểm tra xong mục `N1` (hai điểm còn mở là kiểm thử Android 15+ trên máy thứ hai và đo pin chủ động đã được thừa nhận rất minh bạch ở Mục 9, hoàn toàn phù hợp để xử lý ở vòng phản hồi/shepherding nếu được yêu cầu).