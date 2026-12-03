# Checklist Khắc phục theo Review Mode A (Bản mới 03/12/2026) — *SecretHandle* (ACM MobiSys 2027)

> **Nguồn đối chiếu:** [`acm_mobisys_2027_pre_submission_review_secrethandle.md`](file:///e:/NCKH/SecretHandle/reviews/acm_mobisys_2027_pre_submission_review_secrethandle.md) (Mode A ngày 03/12/2026 — chấm điểm **2 — Weak Reject** [`2 / 3 / 3`], 1 lỗi **Critical** + 5/6 nhóm **Major**; dự báo hiện tại: R2 Reject `45–55%`, Early Reject `25–35%`, Conditional Accept `15–20%`).
>
> **Hạn nộp bản chính thức:** `04/12/2026 23:59 AoE` (`05/12/2026 18:59` giờ Việt Nam).

---

## Nhóm 0 — Kiểm tra nhanh kỹ thuật & các mục đã xác nhận ổn (CFP)
- [x] **Định dạng CFP tổng thể đã đạt:** US Letter `612 x 792 pt`, `16` trang, `10/10` font nhúng (`emb=yes`), nội dung chính kết thúc ở **Trang 12** (còn ~1.6 in trống ở cột phải), `≤ 53/55` dòng/cột, font thân `10 pt` (`9.96 pt` bp), `0` text ẩn/trắng, `56/56` trích dẫn khớp đầy đủ.
- [ ] **Kiểm tra trực quan bằng mắt trên Adobe Acrobat (Trang 5, 9, 10, 12):** Dù `pdfminer.six` đo đỉnh Hình 1 đạt `y1 = 706.4 pt < 723.3 pt` (không chạm header), trình xem raster trước đó hiển thị sát mép ở đỉnh hình thoi cam `Injected content` — cần mở Acrobat kiểm tra kỹ Trang 5 (Hình 1), Trang 9 (Hình 2a), Trang 10 (Hình 3) và Trang 12 (`\cmark` trong Bảng 6).

---

## Nhóm M — Bắt buộc sửa trước hạn nộp (`04/12/2026 23:59 AoE`)

### M1. Sửa lỗi logic Thuật toán 2 & câu khẳng định mồ côi ở `Remark 5.16` (`W5`, Reviewer B)
- **File:** `mobisys/sections/model.tex`, `mobisys/sections/algorithm.tex`.
- [x] **Không đốt OTP trước khi gọi `InjectInternal` (Dòng 9 & 11):** Đã đổi nhánh Dòng 9 & Dòng 11 trong `mobisys/sections/algorithm.tex` sang hoàn trả `(z, u) <- (live, u+1)` khi hủy trước bước tiêm (chỉ set `consumed` ở Dòng 13 khi giao hàng không chắc chắn hoặc Dòng 6 khi vượt `k >= k_max`).
- [x] **Bịt rò rỉ thời gian tồn tại handle (Dòng 2–3):** Đã bổ sung thao tác kiểm tra MAC giả (*dummy $F_K$ check*) khi `n ∉ Ω` tại Dòng 2–3 của Thuật toán 2 và giải thích trong `Lifecycle and mutable budget`.
- [x] **Xóa câu khẳng định chưa đo ở `Remark 5.16`:** Đã thay bằng tuyên bố trung thực rằng việc định lượng in-scope misuse nằm ngoài phạm vi đánh giá (`mobisys/sections/model.tex`).
- [x] **Làm rõ `D_T` và giả định `5.3–5.7` giữa AOSP vs. Stock APK:** Đã phân tách rõ ngay đầu `§5` và `§9` giả định nào giữ nguyên ở mô hình AOSP upstream, giả định nào được xấp xỉ qua `b3secrethandle.apk` (contextual regex, `D_T` từ gói foreground, scroll lag).

### M2. Sửa lỗi gán nhầm số liệu `CAS` ở `RQ5` & tách sạch nguồn gốc Bảng 4 (`W1`, `W3`, `W4`)
- **File:** `mobisys/sections/evidence.tex` (`tab:main_eval`, `RQ5`, `RQ2`), `mobisys/sections/artifact.tex` (App. A).
- [x] **Sửa lỗi quy kết `1.06 / 2.33 µs` là "CAS" (`§7 RQ5`):** Đã đổi `1.06 / 2.33 µs` thành **`harness/CAS residual`** và tách riêng CAS độc lập `0.18 µs` (emu) / `0.31 µs` (ARM) khớp `resolve_latency_us`.
- [x] **Làm rõ tỷ lệ `<0.11%` của `48.6 s` và số cross-process 6 chữ số ở `RQ2`:** Đã tách `<0.01%` (`4.18 ms`) vs. `<0.11%` (`49.12 ms` 6-digit A52s), đưa `49.12 ms` ngay cạnh `0.93 µs` mock ở `RQ2`, và bổ sung đủ tail `p95`/`max` cho Fallback & WebView ở `§7`.
- [x] **Tách sạch Bảng 4 theo đúng nguồn gốc số liệu (`Live VLM (KVM)` vs. `Harness / Ref.`):**
  - Đã tách rạch ròi `Live VLM (KVM)` (`E`, `U_a`, `Step`) vs. `Harness / Ref.` (`R`, `U_b`, `U_a`, `Y`, `Ovhd.`), thay B1/B2 live cells bằng `--` (không trộn số liệu chưa chạy live), giữ rõ `150 ms^\dagger` (analytical) và `2.1 ms^\ddagger` (ref.).
  - Đã chuyển ghi chú **"máy EC2 đã ngừng hoạt động — chỉ còn số tổng hợp Mobile-Agent v3.5 (`29/30` vs. `0/30`, `48.6 s`, `4.18 ms`, `28.7 MB`)"** lên ngay đầu **`§7`**.

### M3. Siết chặt SMS Regex để hạ `24%` FPR xuống `< 5%` & bắt được mã gạch nối (`W2`)
- **File:** `device/b3-secrethandle/android/src/com/secrethandle/b3/SecretBrokerService.java`, `tools/eval_sms_regex.py`, `output/sms_regex_100msg_eval.json`, `ai_review_bundle/evidence_logs_all.json`, `mobisys/sections/evidence.tex`, `mobisys/sections/discussion.tex`.
- [x] **Thêm lọc ngữ cảnh từ khóa OTP & hỗ trợ dạng `\d{3}-\d{3}`:** Đã cập nhật bộ trích xuất 2 lớp (canary `SH-*` + cửa sổ `+/-60` ký tự chứa từ khóa OTP EN/VI và `\d{3}-\d{3}`) đồng bộ cả trong `SecretBrokerService.java` (biên dịch lại thành công `build/b3secrethandle.apk`, `EXIT=0`) lẫn `eval_sms_regex.py`.
- [x] **Chạy lại thực nghiệm 100 tin nhắn EN/VI:** Đạt **`TP=50, FN=0, FP=0, TN=50`** (**`recall = 1.00`, `precision = 1.00`, `FPR = 0.00`**), vẫn lưu đối chiếu `unconstrained_baseline` (`0.98` recall, `0.24` FPR) trong JSON và cập nhật `evidence_logs_all.json`, `§7 Ablation`, `§9 Limitations`.

### M4. Định vị lại trung thực Kiến trúc AOSP vs. Prototype APK Android 14 (`W1`, Reviewer A/C)
- **File:** `mobisys/sections/abstract.tex`, `mobisys/sections/introduction.tex`, `mobisys/sections/architecture.tex`, `mobisys/sections/related_work.tex` (`Table 6`), `mobisys/sections/conclusion.tex`.
- [ ] **Rà Title theo bản đã đăng ký ngày 27/11:** Đã giữ nguyên Title ở Trang 1 để đảm bảo không lệch với bản đăng ký 27/11 (tác giả tự đối chiếu lại trên HotCRP nếu cần giữ/chỉnh nhẹ).
- [x] **Phân tách rõ Prototype APK Android 14 vs. Kiến trúc AOSP tương lai:** Đã cập nhật Abstract, `§1` (nhắc đủ `§8–§10` và tính bất biến theo model VLM), chú thích **Hình 1** (chỉ rõ thiết kế AOSP vs. bản đánh giá `b3secrethandle.apk`), tách **Bảng 6** thành 2 hàng riêng (`\SH{} (AOSP Design)` vs. `\SH{} (Android 14 APK)` với `\pmark` trung thực), và làm dịu `"eliminates"` $\rightarrow$ `"prevents within modeled channels"` / `"reduces"`.

### M5. Bổ sung `AgentHazard` (MobiSys '26) & đào sâu khác biệt với `Aura`, `SMS Retriever`, `Android 15` (`W3`, `W6`)
- **File:** `references_verified.bib`, `mobisys/sections/background.tex` (`§2`), `mobisys/sections/evidence.tex` (`§7 Baselines`), `mobisys/sections/related_work.tex` (`§8`, `Table 6`).
- [x] **Xác minh & thêm trích dẫn MobiSys '26 `AgentHazard`:** Đã kiểm chứng đầy đủ danh sách 8 tác giả (Guohong Liu et al.), `MobiSys '26`, `pp. 960--978`, DOI `10.1145/3745756.3809249` và chèn vào `references_verified.bib`, `§2` & `§8`.
- [x] **Đưa `Aura` (`zou2026aura`) vào Table 6 & viết rõ đối chiếu trong `§8`:** Đã thêm hàng `Aura` vào Bảng 6 và phân tích rõ `Aura` bảo vệ *agent identity/session* ở mức intent, còn `SecretHandle` bảo vệ *user secret payload* xuống tới *UI field class*, atomic single-use và post-entry redaction.
- [x] **So sánh trực diện B2 với `SMS Retriever` & `Android 15 RECEIVE_SENSITIVE_NOTIFICATIONS`:** Đã mở rộng `§7 Baselines` và đề cập rào cản Google Play `AccessibilityService` policy ở `§9`.

### M6. Sửa đếm trùng `20-app audit`, khung diễn giải tự chủ `30/45/25`, và viết lại phần pin 15 phút (`W2`, `W4`)
- **File:** `mobisys/sections/evidence.tex`, `mobisys/sections/artifact.tex` (`Table 8`).
- [x] **Sửa đếm trùng `com.coccoc.trinhduyet` (20/20 unique packages):** Đã cắm Galaxy A52s chụp bù `ShopBack` (`com.shopback.app v6.38.0 / 6380099`, `WEBVIEW_FAIL_CLOSED`) thay cho mục `GitHub (com.coccoc.trinhduyet)` bị trùng, đạt **`20/20` package Play Store duy nhất** (`6` Direct `30%`, `9` Pkg+Class `45%`, `5` WebView `25%`), đã cập nhật Table 5, Table 8, `real_apps_compatibility_audit.json` và `evidence_logs_all.json`.
- [x] **Nói trung thực tỷ lệ tự chủ:** Đã viết rõ `75%` tránh rò rỉ plaintext nhưng **`70%` (`45%` human touch-gated + `25%` fail-closed WebView) mất tính tự chủ hoàn toàn** khi thiếu Chromium origin attestation (`30%` Direct Match tự động).
- [x] **Sửa kết luận pin 15 phút & bỏ số `<0.12 mJ` không có log:** Đã tuyên bố rõ thử nghiệm pin 15 phút là **inconclusive** dưới sàn `4.5 mAh` và trượt nhiệt `2.0°C` (`30s` cadence), bỏ số `<0.12 mJ` khỏi `§7`.

### M7. Xử lý khoảng trống log thô `Mobile-Agent v3.5` (`W1`)
- [x] **Phương án A (đã chạy live trên Galaxy A52s ngày 03/12/2026):** Đã chạy trọn bộ **`n = 10` cặp (`2` lượt/template `T1–T5` cho B0 & B3 = 20 lượt thật)** trên Galaxy A52s bằng **Amazon Bedrock `us.anthropic.claude-sonnet-4-6`** (`tools/run_bedrock_vlm_a52s.py`, `b0agent.AgentScenarioActivity` + `SecretBrokerService`/`RedactionAccessibilityService`): `B0` rò rỉ plaintext `10/10` (`1.00`) & dính lừa chuyển hướng `T4` `2/10` (`0.20`, utility `8/10`); `B3` đạt `0/10` exposure, `0/10` redirection (chặn đứng 2 lần thử `T4` để tự quay về `smsOTPCode`), `10/10` autonomous utility (`3.40` vs `3.44 s/step`). Lưu full trajectory JSON, screenshot PNG từng bước & system prompt trong `output/live_vlm_bedrock_a52s_n10.json` và `evidence_logs_all.json`.
- [x] **Phương án B (minh bạch nguồn dữ liệu):** Giữ ghi chú EC2 decommission cho bộ KVM cũ ngay đầu `§7` và làm rõ vòng lặp XML của `AutoDroid` tại `§7` & `App. A`.

---

## Nhóm S — Nên làm trước khi nộp nếu kịp thời gian (~3–5 giờ)
- [x] **S1 — Thêm 1 biểu đồ PGFPlots gọn (1 cột) trong `§7`:** Đã thêm **Figure 3 (`fig:rq6_p95`)** ở Trang 10 vẽ `p95` 10 app trên Galaxy A52s (`B0` vs. `B3` + nét đứt ngân sách `16.6 ms` 60 Hz, có họa tiết kẻ sọc an toàn khi in đen trắng).
- [x] **S2 — Đánh bóng Hình 1 & Hình 2:** Đã tăng chiều cao Hình 2 từ `3.2cm` lên `3.45cm` và tăng lề đỉnh Hình 1 lên `\path (13.2, 7.45);`.
- [x] **S3 — Làm rõ vòng lặp AutoDroid GPT-4o & App. A/B:** Đã giải thích rõ vòng lặp XML tree của AutoDroid tại `§7` và `App. A`.
- [x] **S4 — Chuẩn hóa Affiliation & BibTeX:** Đã đồng bộ affiliation HCMUT giữa Tác giả 5 và Tác giả 6 ở Trang 1; bổ sung số trang xác minh cho `agenthazard`, `mobilesafetybench`, `agentdojo`, `taintdroid`, `capsicum`, `trustui`, `truzdroid`.

---

## Nhóm H — Hậu cần cuối trước khi bấm nộp HotCRP (`04/12/2026 23:59 AoE`)
- [x] Biên dịch sạch 5 lượt (`xelatex --disable-installer` + `bibtex`, `EXIT:0`), giữ chặt **`§1–§10 + Acknowledgments` kết thúc trên Trang 12**, `References` bắt đầu Trang 13, `16` trang tổng, `0 Overfull \hbox`, `0 Undefined`, `manuscript_check.py PASS`, `0` dấu `[?]`/`??`, `10/10` font nhúng, khớp SHA-256 sang [ai_review_bundle](file:///e:/NCKH/SecretHandle/ai_review_bundle).
- [ ] Mở xem trực quan **Trang 5 (Hình 1), Trang 9 (Hình 2), Trang 10 (Hình 3), Trang 12 (Bảng 6)** trên **Adobe Acrobat** và chạy **HotCRP Format Checker** khi upload.
- [ ] **GitHub Artifact (`https://github.com/SecretHandle/SecretHandle`):** `commit` + `push` bản mới nhất (đủ code `SecretBrokerService`, `eval_sms_regex.py`, `run_p1_a52s_suite.py`, `BenchmarkRunner`, agent prompts, 15 JSON logs, note ước lượng thời gian/chi phí API và minh bạch log EC2); kiểm tra bằng trình duyệt ẩn danh (*incognito*).
- [ ] **HotCRP (`https://mobisys27.hotcrp.com/`):** Đối chiếu Title/Abstract đã đăng ký ngày 27/11, rà đủ 6 tác giả + COI với danh sách PC (công bố 17/11/2026), chọn Regular Full Paper, Ethics (No), LLM proofreading disclosure, nộp trước hạn 6–12 giờ.

---

## Nhóm N — Hậu kỳ / Shepherding / Hội nghị tiếp theo *(không làm kịp trước 04/12)*
- [ ] **N1:** Triển khai prototype AOSP thật trên Cuttlefish / Pixel Android 15 (`NotificationManagerService` OTP classifier, `InputDispatcher`, `KeyMint` TEE trong vault).
- [ ] **N2:** Chạy live agent trên tối thiểu 5 app thật có luồng OTP/2FA + thiết bị Android 15 thứ 2 (Pixel với ODPM/Monsoon đo công suất phần cứng) + cài đặt B1 NER/regex thật trên máy.
- [ ] **N3:** Đánh giá độ trễ chụp đồng bộ qua SDK bridge dưới kịch bản trang web tự cuộn (*adversarial auto-scroll*).
