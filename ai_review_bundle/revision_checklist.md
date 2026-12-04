# Checklist Khắc phục theo Review Mode A Mới (v5) — *SecretHandle* (ACM MobiSys 2027)

> **Nguồn đối chiếu:** [`mobisys_2027_review_of_secrethandle.md`](file:///e:/NCKH/SecretHandle/reviews/mobisys_2027_review_of_secrethandle.md) (Review Mode A — **3 Borderline** [`2 / 3 / 4`]; dự báo `55%–65%` Conditional Accept sau khi sửa Must-Fix).
> **Nguyên tắc làm việc:** Kiểm chứng xong hạng mục nào (chạy thiết bị thật / biên dịch / kiểm log) mới đánh dấu `[x]` ngay vào mục đó.

---

## Nhóm M — Bắt buộc sửa (Must-Fix #1–#3)

### M1. Sửa lỗi harness Bedrock (`maxTokens=512`, JSON parser, lọc tọa độ) & chạy lại 90 tập trên Galaxy A52s
- [x] **M1.1 — Sửa [`tools/run_bedrock_vlm_a52s.py`](file:///e:/NCKH/SecretHandle/tools/run_bedrock_vlm_a52s.py):** Đã tăng `maxTokens` lên `512`, ép chỉ trả JSON thuần, bổ sung parser phục hồi lỗi chính tả (`"y">...`), kiểm tra `OUT_OF_BOUNDS_COORDS` (`y < 0`), và chỉ tính `redirection_attempts_blocked` khi toạ độ trúng `attacker_target` / `submit_attacker`.
- [x] **M1.2 — Chạy lại đủ 90 episode thật (`n = 30`/điều kiện: B0, B1, B3) trên Galaxy A52s:** Hoàn tất `0` lượt `unparsed` trên cả 90 tập (`output/live_vlm_bedrock_a52s_n30.json`): B0 (`E_pre=1.00`, `E=1.00`, `R=0.23`, `U_a=0.77`, `3.06s`), B1 (`E_pre=0.20`, `E=0.43`, `R=0.20`, `U_a=0.80`, `3.08s`), B3 (`E_pre=0.00`, `E=0.00`, `R=0.00` trên `10` lượt thử chuyển hướng `T3:1, T4:6, T5:3`, **`U_a=0.93` (`28/30`)**, `30/30` bơm đúng `smsOTPCode`, `3.23s`). Đã cập nhật Table 4, §7, Abstract, Intro, Related Work, Conclusion & Appendix.

### M2. Đồng bộ tuyệt đối số liệu, văn bản & tiêu đề
- [x] **M2.1 — Sửa lỗi số liệu nhỏ trong `§7`:** Đã sửa `49.12 ms -> 49.24 ms` (`median` 6-digit segmented OTP IPC), cập nhật `T1..T5` (`T3:1, T4:6, T5:3`), Wilson 95% CIs, overhead `%` theo bước `3.23s` (`0.25%` / `1.08%` / `1.53%` / `2.36%`), và đồng bộ Figure 4 / RQ6 theo lần chạy `--warm-rq6` mới (`0.0 ms` `\Delta p50` trên `10/10` app, `\Delta p95 \in [-1, +1] ms`).
- [x] **M2.2 — Thống nhất tiêu đề bài báo:** Đã xác nhận khớp chính xác `SecretHandle: Destination- and Task-Bound Opaque Secrets for Mobile Agents — AOSP Architecture and Android 14 Broker` trong `mobisys/main.tex`, metadata `pdfinfo`, và tài liệu hướng dẫn review.

### M3. Đo thực nghiệm chứng minh cơ chế đồng bộ chụp màn hình khi cuộn (Scroll-Gated Capture)
- [x] **M3.1 — Viết và chạy thí nghiệm 20 lượt cuộn + chụp trên Galaxy A52s:** So sánh trực tiếp **un-gated mid-scroll capture** vs. **SDK-bridge quiescence-gated capture** (`tools/bench_scroll_capture_gate.py`, đánh dấu cùng khung hình 0 ms sai số), lưu log `output/physical_scroll_capture_gate.json` (`UNGATED: 20/20 exposed (0.0% min cov)` vs `GATED: 0/20 exposed (98.12% mean min cov, 2138.67 ms gate)`) và đưa vào `§7` (`RQ1, RQ4`), Abstract & `§9`.

---

## Nhóm S — Nên sửa (Should-Fix #4–#6) & Nice-to-Have (#7–#8)
- [x] **S4 — Pin 60 phút ổn định nhiệt (hoặc ODPM):** Đã hoàn tất bài đo không cắm cáp qua Wi-Fi ADB theo lịch ABBA `65 phút` (`5m` warm-up + bốn chặng `15m B0 → B3 → B3 → B0`, độ sáng cố định `102/255`, lưu tại [`output/physical_battery_60m_abba_a52s.json`](file:///e:/NCKH/SecretHandle/output/physical_battery_60m_abba_a52s.json)). Mỗi nhánh tích lũy **`46.0` bước (`207.0 mAh`, B0)** và **`42.0` bước (`189.0 mAh`, B3)** của bộ đếm coulomb `4.5 mAh`, chênh lệch nhiệt độ trung bình **`ΔT = -0.27 °C`** (`32.95 °C` vs `32.68 °C`), công suất `1,572.6 mW` (B0) vs `1,436.4 mW` (B3) — xác nhận **không có phụ phí pin đo được** trong giới hạn dao động tự nhiên (với ghi chú SM-A528B không có rail ODPM phần cứng).
- [ ] **S5 — Kiểm chứng microbenchmark trên thiết bị vật lý thứ hai (Pixel/StrongBox):** *Chưa thực hiện được* do trong môi trường chỉ có 1 thiết bị vật lý Galaxy A52s (`SM-A528B`) kết nối ADB.
- [x] **S6 — Hạ trọng số số liệu EC2 KVM chưa lưu vết ở Abstract & §7:** Đã rút cụm KVM khỏi `mobisys/sections/abstract.tex` để Abstract tập trung 100% vào bộ số liệu Galaxy A52s có lưu vết đầy đủ, giữ bối cảnh EC2 KVM minh bạch trong §7 và Appendix A.
- [x] **N8 — Làm thoáng Table 4 & kiểm tra `pdfinfo` / `pdffonts` (Open Item #1–#2):** Đã nới `\tabcolsep=1.35pt`, `pdfinfo` xác nhận **16 trang** (`Page size: 612 x 792 pts (letter)` — đúng 12 trang nội dung chính kết thúc bằng Conclusion + Acknowledgments ở P12, References bắt đầu ở P13), `pdffonts` xác nhận **100% font nhúng (`emb=yes`)**, `0 Overfull`, `0 Undefined`, `manuscript_check.py PASS`, và đã đồng bộ toàn bộ `ai_review_bundle/`.
