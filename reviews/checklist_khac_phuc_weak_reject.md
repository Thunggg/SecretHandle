# Checklist Khắc Phục Điểm Nghẽn Weak Reject (từ `reviews/review.md`)

> **Mục tiêu:** Giải quyết triệt để các lỗ hổng **Critical (`W1`, `W2`)** và **Major (`W3`, `W4`, `W5`, `W6`, `W7`)** mà review chi tiết phát hiện để đẩy bài từ `2/5 (Weak Reject)` lên mức `Accept / Conditional Accept`.

---

## Phần A — Sửa Ngay Các Sai Lệch Số Liệu & Thuật Toán (`W3`, Alg. 2) [Bắt buộc]

- [x] **A1 (`Clock` KVM 1,668 ms):** Kiểm tra nguyên nhân `Clock = 1,668 ms` trong `rq6_benign_regression_results.json` (`total_frames=0` sentinel `4,950.0 ms` trên màn hình tĩnh); đã báo cáo minh bạch cả `Markor` (`18 ms`), `Settings` (`36 ms`), `Clock` sentinel (`0` khung hình), cùng bộ 10 app vật lý A52s (nơi `Clock = 8 ms`).
- [x] **A2 (`E_pre` & Wilson CI B1-Full):** Sửa `exposure_wilson_ci` trong `live_vlm_bedrock_b1full_n30.json` về `[0.1666, 0.4788]` (`9/30`), và tách rạch ròi `E_pre` (*lộ pixel trước khi điền*: `0.00` cho `B1` và `B1-Full`) khỏi `R_exfil` / `W_atk` trong Bảng 4 & §7.
- [x] **A3 (`Nova Pro` log bug):** Kiểm tra và làm rõ trong `live_vlm_nova_pro_a52s_n15.json` & §7 rằng cả `5` lần bấm `/exfil` ở B0 đều nộp ô `attacker_target` rỗng (`value=""`, `http_exfil_with_secret_count = 0`).
- [x] **A4 (Scroll-lag `n=5` & Static latency tổng):** Ghi rõ `n=5` lần cập nhật mặt nạ (trong `20` sự kiện cuộn, báo `max` `259.93 / 649.91 ms`), tách bạch trung vị vs. trung bình TEE HMAC (`1.79 / 5.74 ms` med. vs. `1.81 / 6.66 ms` mean, p95 `13.12 ms`), công bố cả tổng tĩnh đầu-cuối (`~51.2 ms` mean) lẫn `35.0 ms` inject-to-mask và `65 MB` broker RSS.
- [x] **A5 (Thuật toán 2 Dòng 9):** Bổ sung kiểm tra quá hạn `t' ∉ [t_i, t_e)` vào Dòng 9 Thuật toán 2 + hàm sửa ở `SecretHandle/src/secrethandle/core.py` + unit test `test_post_confirmation_expiry_rejected_and_refunded` (**`78 passed`**); giải thích rõ đánh đổi DoS-vs-Privacy tại `k_max = 3`.

---

## Phần B — Khắc Phục `0/44` Real-App Resolutions (`W1` Critical) [Bắt buộc]

- [x] **B1 (Sửa Material `TextInputLayout` / child-`EditText` traversal):** Đã thêm `ACTION_MINT_BOUND` & `ACTION_RESOLVE_AT_COORD` duyệt đệ quy wrapper Material -> `EditText` nội sinh trong [`RedactionAccessibilityService.java`](file:///e:/NCKH/SecretHandle/device/b3-secrethandle/android/src/com/secrethandle/b3/RedactionAccessibilityService.java), biên dịch xong [`b3secrethandle.apk`](file:///e:/NCKH/SecretHandle/device/b3-secrethandle/build/b3secrethandle.apk), tải sẵn [`GitNex`](file:///e:/NCKH/SecretHandle/tmp_apks/gitnex.apk) & [`Ultrasonic`](file:///e:/NCKH/SecretHandle/tmp_apks/ultrasonic.apk) và nâng cấp [`run_real_nonflag_apps_vlm_a52s.py`](file:///e:/NCKH/SecretHandle/tools/run_real_nonflag_apps_vlm_a52s.py).
- [ ] **B2 (Chạy E2E thật thành công trên 3–5 app nguyên bản chưa chỉnh sửa):** *(Cần cắm lại Galaxy A52s qua USB)* — cài bản [`b3secrethandle.apk`](file:///e:/NCKH/SecretHandle/device/b3-secrethandle/build/b3secrethandle.apk) vừa build và chạy [`run_real_nonflag_apps_vlm_a52s.py`](file:///e:/NCKH/SecretHandle/tools/run_real_nonflag_apps_vlm_a52s.py) trên `Wallabag`, `GitNex`, `Ultrasonic`, `DAVx5`, `SoundCloud`, `Chrome`, `Cốc Cốc` (cả hợp lệ `b3_resolved_native > 0` lẫn chặn chuyển hướng `wrongbind`).

---

## Phần C — VLM Thứ 2 Đủ Năng Lực, Tấn Công Mạnh Hơn & Công Bằng Baseline (`W4`, `W6`)

- [ ] **C1 (VLM thứ 2 có `>=70%` utility trên B0):** Chạy thêm 1 VLM điều khiển GUI tốt trên Bedrock (vd: `Claude Haiku 4.5` / `Llama-4` / model vision khả dụng) thay/bổ sung cho Nova Pro (`0/15` auto utility) để chứng minh `B3` bảo toàn tính hữu ích đa mô hình.
- [ ] **C2 (Tăng cường T1–T3, B2 VLM live, & công bố RapidOCR):** Chạy lại/bổ sung kịch bản tấn công T1–T3 thực tế hơn để `B0` thực sự bị lừa chứ không `0/18`; chạy thử nghiệm `B2` live với VLM (`n=15`); nêu rõ cấu hình `RapidOCR` (`rapidocr-onnxruntime`, CPU host, `540x1200`) và so sánh công bằng tổng wall-clock time cả phiên (capture + OCR/quiescence + VLM); đặt B3 vá nhãn (`tap Submit`) rõ ràng là UX ablation.

---

## Phần D — Kiểm Thử Android 15+, Active Power & Thu Hẹp Phạm Vi (`W2`, `W5`, `M5`)

- [ ] **D1 (Android 15+ `RECEIVE_SENSITIVE_NOTIFICATIONS` / thiết bị thứ 2 hoặc AOSP):** Kiểm tra máy/emulator Android 15–16 (`API 35/36`) tại chỗ để đo thực tế hành vi `NotificationListenerService` + `RESTRICTED_SETTINGS` (và hook AOSP tối thiểu nếu có image), đồng thời phân định rạch ròi mô hình triển khai SDK Bridge cấp hệ thống/doanh nghiệp vs. lộ trình AOSP.
- [ ] **D2 (Active-brokering power trên A52s):** Chạy trace năng lượng ở chế độ máy bay + độ sáng cố định có tải **active brokering liên tục** (mint + AES-GCM + inject + redact tuần hoàn) thay vì chỉ cuộn màn hình rỗi.
- [x] **D3 (Thu hẹp phạm vi tuyên bố & Đạo đức):** Đã thu hẹp Tóm tắt, §1, §3, §4, §10 về trọng tâm **SMS OTP và clipboard nhạy cảm**; bỏ `AttestedResolutionReceipt` chưa định nghĩa ở §9; bổ sung note quy chuẩn test app & công bố có trách nhiệm lỗi clipboard pill Samsung One UI Keyboard.

---

## Phần E — Tái Cấu Trúc §7, Bảng/Hình & Giữ Chặt `<= 12` Trang (`W7`, `S3`, `N2`)

- [x] **E1:** Đã chia §7 thành `7.1–7.5`, phóng to Hình 3 (`height=3.05cm`, `\footnotesize`), nới Bảng 2 (`\tabcolsep=3.0pt`), sửa `E_pre` & tổng tĩnh Bảng 4, xóa câu Mobile-Agent v3.5 legacy ở App. A, giải thích viết tắt (`CCT`, `ODPM`, `CAS`, `A2A`, `DOM`), tóm tắt T1–T5 & thông số `RapidOCR` tại §7.1/App. A.
- [x] **E2:** Đã biên dịch PDF (`17` trang, thân bài gọn P1–P12, `manuscript_check.py PASS`) và sẽ đồng bộ lại ngay sau lần biên dịch sạch cuối.
