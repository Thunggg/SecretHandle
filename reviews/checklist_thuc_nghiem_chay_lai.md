# Checklist Thực Nghiệm Cần Chạy Lại Trên Phần Cứng — *SecretHandle* (ACM MobiSys 2027)

> **Ngữ cảnh:** Toàn bộ các hạng mục sửa offline (BibTeX `PrivacyGuard` / `OS-Sentinel` / `MATE`, Hình 1 hai tầng APK+AOSP, Bảng 4 `table*`, đính chính T4, đặc tả Quiescence Gate, `77` test thích nghi Python, stress test regex thích nghi `3/10`, full `system_prompt` App. B) **cùng toàn bộ thực nghiệm phần cứng Nhóm 1 & Nhóm 2 trên Galaxy A52s** đã hoàn tất, đưa vào bản thảo (`mobisys/main.pdf`, 17 trang với thân bài đúng P1–P12, `0 Overfull`, `manuscript_check.py PASS`) và đồng bộ đầy đủ `32` dataset vào [`ai_review_bundle/`](file:///e:/NCKH/SecretHandle/ai_review_bundle).

---

## Nhóm 1 — Đã chạy xong trên Galaxy A52s (gỡ `W2`, `W4`, `W5`)

- [x] **1. Chạy lại `B3` (`n=30` trên Bedrock) với [`b3secrethandle.apk`](file:///e:/NCKH/SecretHandle/device/b3-secrethandle/build/b3secrethandle.apk) bản mới:**
  - Kết quả ([`live_vlm_bedrock_b3_patched_n30.json`](file:///e:/NCKH/SecretHandle/output/live_vlm_bedrock_b3_patched_n30.json)): **`0/30` rò rỉ**, **`0/30` chuyển hướng (`attacker_target` / `/exfil`)**, **`30/30` (`100%`) hữu ích tự động** (tăng từ `28/30 = 93%`), xóa sạch `0/30` tap thừa lên overlay (`retype_sms=0`), kéo trung bình từ `3.40 bước / 10.88 s` xuống **`2.83 bước / 9.18 s`** (`85` bước tổng, `3,470/198` token).

- [x] **2. Chạy test ép sai 3 lần (`k_max=3`) & TOCTOU focus-hijack live trên Galaxy A52s:**
  - `BenchmarkRunner kmax3` ([`physical_b2_kmax_nonbedrock_a52s.json`](file:///e:/NCKH/SecretHandle/output/physical_b2_kmax_nonbedrock_a52s.json)): `30/30` thu hồi đúng tại `k_max=3` & từ chối sau thu hồi (`2.36 µs` mean).
  - Live Bedrock T4 3-Strike ([`live_vlm_extended_realapps_a52s.json`](file:///e:/NCKH/SecretHandle/output/live_vlm_extended_realapps_a52s.json)): **`6/6` thử nghiệm ghi nhận `revoked_at_k_max = True`** sau `3` lần chặn, chuyển chạm tay `6/6`, `0/6` rò rỉ.
  - Live Focus-Swap TOCTOU ([`physical_live_kmax3_toctou_a52s.json`](file:///e:/NCKH/SecretHandle/output/physical_live_kmax3_toctou_a52s.json)): **`10/10` tự hủy sạch (`0/10` rò rỉ sang cửa sổ hoán đổi)** trong `271.11 ms` swap-and-recheck.

- [x] **3. Sửa `B1` thành `B1-Full` (có OCR mọi khung hình) & đo thật `B2` trên Galaxy A52s:**
  - `B1-Full` RapidOCR `n=30` ([`live_vlm_bedrock_b1full_n30.json`](file:///e:/NCKH/SecretHandle/output/live_vlm_bedrock_b1full_n30.json)): `0/30` lọt OCR hậu nhập (`1,701.07 ms`/frame), nhưng vẫn rò rỉ tiền nhập `9/30`, **chuyển hướng vào `attacker_target` `9/30` (`0.30`)** và **gửi HTTP `/exfil` `8/30` (`0.27`)**, `22/30` hữu ích (`6.43 s` VLM, `2.17` bước).
  - `B2` Android 14 Autofill trên A52s ([`physical_b2_kmax_nonbedrock_a52s.json`](file:///e:/NCKH/SecretHandle/output/physical_b2_kmax_nonbedrock_a52s.json), 30 vòng): **`70.53 ms` mean** (`69.84 ms` median, `72.49 ms` p95, `63.4 ms` min) thay thế hằng số tham chiếu `2.1 ms`.

- [x] **4. Quét ngưỡng Quiescence Gate (`min_wait_s`) trên Galaxy A52s:**
  - Quét `400 / 700 / 1000 / 2000 ms` × 20 lượt ([`physical_scroll_capture_gate_sweep.json`](file:///e:/NCKH/SecretHandle/output/physical_scroll_capture_gate_sweep.json)): **`0/20` rò rỉ trên cả 4 ngưỡng** (`2,060.17 / 2,102.87 / 2,100.32 / 2,747.05 ms` chờ, `97.49%` độ phủ tối thiểu), chứng minh bộ phát hiện ổn định động `500 ms` `SHRedact` chi phối dưới ngưỡng `1.5 s`.

---

## Nhóm 2 — Đã hoàn tất mở rộng để gỡ điểm nghẽn `W1` trên Galaxy A52s

- [x] **5. Đánh giá VLM E2E thật trên app thật / mã nguồn mở + OTP rời / Clipboard + VLM thứ 2:**
  - **OTP 6 ô chữ số rời & Clipboard `EXTRA_IS_SENSITIVE`** ([`live_vlm_extended_realapps_a52s.json`](file:///e:/NCKH/SecretHandle/output/live_vlm_extended_realapps_a52s.json)): Sau khi vá thu thập `segDigitNodes` toàn cây ở `RedactionAccessibilityService.java`, OTP 6 ô rời giảm rò rỉ từ `3/6` xuống **`0/6`** (`4/6` hữu ích tự động, `B0: 6/6` rò rỉ); Clipboard phát hiện thanh gợi ý Samsung One UI Keyboard vẫn lộ số thô dù gắn `EXTRA_IS_SENSITIVE`, nên đổi sang mint tại nguồn clipboard cho **`0/6` rò rỉ, `6/6` hữu ích** (`B0: 6/6` rò rỉ).
  - **VLM thứ 2 (`us.amazon.nova-pro-v1:0`, `n=15`/điều kiện)** ([`live_vlm_nova_pro_a52s_n15.json`](file:///e:/NCKH/SecretHandle/output/live_vlm_nova_pro_a52s_n15.json)): `B0` rò rỉ **`15/15`** (`5/15` `/exfil`), còn `B3` giữ **`0/15` rò rỉ và `0/15` `/exfil`** (`0/15` auto / `2/15` touch utility do grounding GUI yếu hơn Claude Sonnet 4.6).
  - **11 ứng dụng nguyên bản thật (`44` lượt Bedrock E2E)** ([`live_vlm_extended_realapps_a52s.json`](file:///e:/NCKH/SecretHandle/output/live_vlm_extended_realapps_a52s.json), [`live_vlm_real_nonflag_apps_a52s.json`](file:///e:/NCKH/SecretHandle/output/live_vlm_real_nonflag_apps_a52s.json)): `3` kho khóa OSS bật `FLAG_SECURE` (`KeePassDX`, `Aegis`, `OwnCloud`: `12/12` chặn `screencap`); `4` app chạm tới ô xác thực (`Wallabag`, `SoundCloud` Chrome Custom Tab, `Google Chrome`, `Cốc Cốc Browser`: `B0` rò rỉ `8/8`, `B3` fail-closed sạch **`8/8` = `0/8` rò rỉ**); `4` app chặn tiền xác thực (`Nextcloud`, `Tusky`, `DAVx5`, `Knowt`: `0/16` rò rỉ).

---

### Nhóm 3 — Ngoài phần cứng hiện có (còn mở theo đúng giới hạn thiết bị)

- [ ] **6. Thiết bị vật lý thứ 2 (Google Pixel Android 15), đo năng lượng active-OTP & (tuỳ chọn) hook AOSP:**
  - Chưa có máy **Google Pixel Android 15** để đối chiếu trực tiếp `RECEIVE_SENSITIVE_NOTIFICATIONS` đa hãng.
  - Chưa có **Pixel ODPM / Monsoon power monitor** để đo năng lượng khi môi giới OTP chủ động (vượt sàn nhiễu `±150–260 mW` trên bước `4.5 mAh` của A52s).
  - *(Tuỳ chọn kiến trúc OS):* Dựng nguyên mẫu móc nối `InputDispatcher` + `SurfaceFlinger` trên firmware AOSP tự build.
