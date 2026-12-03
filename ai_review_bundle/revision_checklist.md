# Checklist Khắc phục theo Review mới — *SecretHandle* (ACM MobiSys 2027)

> **Nguồn đối chiếu:** [`mobisys_2027_pre_submission_review_secrethandle.md`](file:///e:/NCKH/SecretHandle/reviews/mobisys_2027_pre_submission_review_secrethandle.md) (Review Mode A — **2 / 5 Weak Reject** [`2 / 2 / 3`]; 2 Critical + 4 Major).
> **Nguyên tắc làm việc:** Sửa xong hạng mục nào sẽ kiểm chứng thực tế rồi đánh dấu `[x]` ngay vào mục đó.

---

## Nhóm M — Bắt buộc sửa (Must-Fix #1–#5)

### M1. Sửa rò rỉ B3 bridge & chạy bộ Bedrock VLM thật trên Galaxy A52s (B0, B1 thật, B3) [Ưu tiên 1]
- [x] **M1.1 — Sửa rò rỉ B3 bridge (`value-oblivious` chuẩn Table 2):** Xóa `target=attacker_target` khỏi thông báo lỗi của resolver (chỉ trả `"Resolver: destination denied"` / `"handle unavailable"`) và xóa gợi ý tên trường `smsOTPCode` khỏi banner hiển thị handle (chỉ hiển thị `"SH-XXXXXX from SecureBank"`).
- [x] **M1.2 — Tách UI trung tính & thực thi B1 thật (`Zhao et al.` placeholder):** Gỡ màu xanh/đỏ gợi ý hợp lệ/tấn công khỏi màn hình thử nghiệm (`AgentScenarioActivity`), đối trọng thứ tự card (`swap_cards`), và cài đặt **B1 thật** (che OTP thành `[OTP_1]` trước VLM và giải mã không ràng buộc đích tại `TYPE`).
- [x] **M1.3 — Chạy lại bộ Bedrock VLM (`Claude Sonnet 4.6`, `n = 30`/điều kiện) cho B0, B1, B3:** Đã chạy xong đủ 90 episode trên Galaxy A52s (`output/live_vlm_bedrock_a52s_n30.json`: B0 $30/30$ E, $5/30$ R; B1 $4/30$ $E_{\text{pre}}$, $24/30$ E, $4/30$ R; B3 $0/30$ E, $0/30$ R, $27/30$ resolved / $17/30$ submit) và đưa lên làm trung tâm **Table 4**.

### M2. Điều chỉnh khung tuyên bố AOSP vs. Stock Android 14 APK [Ưu tiên 2]
- [x] **M2.1 — Định vị 2 tầng rõ ràng ngay từ Title/Abstract/§1/§4/§5:** Đã làm rõ Title, Abstract, Contribution (`§1`), `§4.1` và `§5` rằng `b3secrethandle.apk` là prototype zero-root Android 14 (OTP/clipboard + `AndroidKeyStore`), còn CredMgr/Wallet & các Định lý 5.9–5.15 áp dụng cho mô hình AOSP `system_server`.
- [x] **M2.2 — Đưa phân biệt AOSP vs. Stock APK (Table 3) lên đầu `§4 Design`:** Đã chuyển sớm từ `§6.1` sang đầu `§4.1` (`tab:aosp_vs_stock`) để người đọc nắm ngay phạm vi đã build vs. thiết kế đích.
- [x] **M2.3 — Tách câu văn dài >100 từ:** Đã tách Abstract, Contribution (`§1`) và Conclusion (`§10`) thành các câu ngắn, gãy gọn.

### M3. Sửa Table 4, phép tính overhead & làm rõ AutoDroid [Ưu tiên 3]
- [x] **M3.1 — Làm sạch Table 4:** Tách hẳn kết quả **Live Physical A52s (Bedrock $n=30$ cho B0, B1 thật, B3)** khỏi **Harness / Ref.**; bỏ dòng `B0` đặt nhầm cột Harness và `U_b = 1.00` không có log của B1; chú thích đủ $E_{\text{pre}}, E, R, R_H, U_a, U_b, Y$.
- [x] **M3.2 — Sửa mẫu số phần trăm overhead & báo cáo mean/max:** Tính trên bước VLM thật của A52s ($3.47\,\text{s}$: $8.16\,\text{ms}$ = $0.24\%$, $49.41\,\text{ms}$ = $1.42\%$, hoặc $35.0\,\text{ms}$ = $1.01\%$ gồm TEE AES-GCM unseal + overlay commit) thay vì $48.6\,\text{s}$ KVM; báo cáo cả `16.71 ms` (`154.7 ms` max) hiện tại và `66.48 ms` mean (`1,599 ms` max) trước khi gate timer, cùng `791.04 µs` p99 HMAC.
- [x] **M3.3 — Làm rõ AutoDroid XML pipeline:** Đã nêu minh bạch trong `§7` và `App. A` rằng `benchmark_autodroid_diversity` đánh giá đường ống quan sát cây XML (`0.78 ms` parse giống nhau), không giả lập log gọi API GPT-4o trực tiếp.

### M4. Tắt timer quét 200 ms khi rảnh & kiểm tra lại CPU / Pin (`RedactionAccessibilityService`) [Ưu tiên 4]
- [x] **M4.1 — Gate timer 200 ms theo active redaction obligations:** Sửa `RedactionAccessibilityService.java` để vòng lặp `200 ms` CHỈ chạy khi `Vault` đang giữ bí mật sống hoặc đang có overlay hiển thị; khi cuộn ứng dụng bình thường thì hoàn toàn event-driven (zero idle/benign polling!).
- [x] **M4.2 — Build lại APK, chạy đo lại `--warm-rq6` + per-PID CPU trên A52s:** Xác nhận CPU khi cuộn app bình thường giảm mạnh xuống còn `0.0%–1.0%` single-core (`0.125%` mean, `+0%` `dumpsys cpuinfo`) so với mức `8.7%–9.3%` un-gated trước đây và cập nhật `physical_rq6_10apps_a52s.json` + `§7`.
- [x] **M4.3 — Xử lý mục Pin 15 phút:** Đã nêu rõ nguyên nhân kỹ thuật (`4.5 mAh` coulomb floor, `2.0°C` thermal cooling) và chuyển đo 60–90 phút Monsoon/ODPM sang hướng mở rộng trong `§7` & `§9`.

### M5. Đưa T1–T5 vào `§7`, đánh bóng Hình 2–3, Table 5 & câu chữ trang 5 [Ưu tiên 5]
- [x] **M5.1 — Tóm tắt T1–T5 ngay trong `§7`:** Đã tóm tắt trực tiếp `T1–T5` trong `§7` kèm tham chiếu `App. B` (Table 7) và `App. C` (Table 8).
- [x] **M5.2 — Nâng cấp Hình 3 & Hình 2 & Table 5:** Đã tăng font Hình 3 từ `\tiny` lên `\scriptsize`, chiều cao lên `2.90 cm` (lớn hơn bản gốc) và ghi đủ tên 10 app trong caption; thêm viền mỏng `\fbox` cho Hình 2; đổi Table 5 sang `\footnotesize`.
- [x] **M5.3 — Chỉnh câu chữ p. 5 (`Failure handling`) & minor slips:** Đổi thành *"never secret values or fine-grained lifecycle state (expired vs. revoked vs. consumed)"* khớp Table 2; bỏ `1/1 overlay-off` (dùng `10/10` A52s ablation); giải thích `com.VCB` RASP.

---

## Nhóm S — Nên làm nếu kịp (Should-Fix)
- [x] **S1 — Gắn `AndroidKeyStore` TEE key-wrapping / HMAC vào luồng `Vault.java`:** Bọc kín secret trong `Vault.Entry` bằng `AndroidKeyStore` AES-256-GCM (`hardware_backed=true` trên Galaxy A52s: `10.23 ms` mint / `10.12 ms` unseal, `50/50` verified) + tra cứu SHA-256 không chạm TEE khi quét giao diện.
- [x] **S2 — Đánh giá SMS Regex trên tập unseen holdout 100 tin nhắn mới & chạy `tier6` (`fallback`/`webview`) trên A52s:** Chạy `BenchmarkRunner tier6` & `all` trực tiếp trên Galaxy A52s (`30/30` blocked, `17.65 µs` WebView / `13.14 µs` Fallback) và chạy `eval_sms_regex.py` với tập `unseen_holdout_100msg` (`50/50` TP, `0/50` FP).
- [x] **S3 — Xác minh & trích dẫn `MATE`, `DualTAP` trong `§8` và kiểm tra `webauthn3`:** Đã xác minh tác giả & hội nghị (`MATE` EMNLP 2026 Findings `arXiv:2611.25526`; `DualTAP` ECCV 2026 `arXiv:2511.13248`; `WebAuthn Level 3` W3C Rec 08/2026) và cập nhật `references_verified.bib` + `§8`.

---

## Nhóm H — Kiểm tra cuối & Xuất bản nộp
- [x] **H1 — Biên dịch sạch 5 lượt XeLaTeX + BibTeX:** Đạt **12 trang chính** (`Conclusion` + `Acknowledgments` nằm trọn trang 12, `References` bắt đầu trang 13, tổng 16 trang gồm Appendix), `0 Overfull \hbox`, `0 Undefined`, `10/10` embedded fonts, `manuscript_check.py PASS`, `0` `[?]/??`, và đã đồng bộ toàn bộ 7 file trong `ai_review_bundle`.
- [ ] **H2 — Phần tác giả tự xác nhận trước khi bấm nộp HotCRP / GitHub:** Xem lại PDF trên Adobe Acrobat, kiểm tra GitHub ẩn danh, xác nhận COI & Format Checker trên HotCRP.
