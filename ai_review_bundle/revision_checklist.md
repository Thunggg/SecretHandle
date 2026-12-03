# Checklist Khắc phục theo Review Mode A (Sau cập nhật P0+P1) — *SecretHandle* (ACM MobiSys 2027)

> **Nguồn đối chiếu:** [`acm_mobisys_2027_pre_submission_review_secrethandle.md`](file:///e:/NCKH/SecretHandle/reviews/acm_mobisys_2027_pre_submission_review_secrethandle.md) (Mode A ngày 03/12/2026 — chấm điểm **3 / 5 Borderline**, Reviewer B cho **4 / 5 Weak Accept**, khả năng qua vòng 1 tăng từ `55–65%` lên **`65–75%`**).
>
> **Hạn nộp bản chính thức:** `04/12/2026 23:59 AoE` (`05/12/2026 18:59` giờ Việt Nam).

---

## 0. Kết quả tự kiểm tra lại PDF thực tế (2 điểm AI nhìn nhầm)
Trước khi sửa, đã xuất ảnh PNG trực tiếp từ [`main.pdf`](file:///e:/NCKH/SecretHandle/mobisys/main.pdf) trang 5 và trang 12 để kiểm tra bằng mắt:
- [x] **Figure 1 trang 5 (`Injected content`):** **KHÔNG bị cắt** — toàn bộ hình thoi cam có khoảng lề trắng an toàn ở phía trên *(do công cụ cắt ảnh tự động phía Gemini Web cắt sát mép, tuy nhiên có thể thêm `0.2 cm` padding đỉnh TikZ nếu muốn an toàn tuyệt đối)*.
- [x] **Table 6 trang 12 (`\cmark`, `\pmark`, `\xmark`):** Toàn bộ ký hiệu $\checkmark$, $\circ$, $\times$ đều hiển thị **rõ nét đầy đủ** *(AI chỉ bị thiếu ký tự khi đọc qua text-extraction, bản PDF hiển thị bình thường)*.

---

## Nhóm M — Sửa bắt buộc trong văn bản trước khi nộp (~1–1.5 giờ, giữ chặt $\le 12$ trang)

### M1. Đưa số đo A52s thật lên đầu Abstract/Conclusion & siết chặt phạm vi AOSP vs. Stock OS (`W1`, `W7`)
- **File:** `mobisys/sections/abstract.tex`, `mobisys/sections/introduction.tex`, `mobisys/sections/design.tex`, `mobisys/sections/conclusion.tex`.
- [x] **Đảo thứ tự độ trễ ở Abstract & Conclusion:** Đưa số đo thực tế trên Galaxy A52s lên trước (`8.06 ms` median cross-process `ACTION_SET_TEXT`, `13.74 ms` overlay commit; `221.09 us` Binder IPC; `11.54 us` ARM vault mint / `0.31 us` resolve) thay vì mở đầu bằng `5.42 us` in-process KVM.
- [x] **Siết chặt signposting AOSP vs. Stock Android 14:** Ngay ở Abstract, `§1` và `§4`, dùng cách nói nhất quán: bài báo *"proposes an upstream AOSP reference-monitor architecture and instantiates it as a deployable stock Android 14 broker prototype"*; đảm bảo không còn câu nào gây hiểu nhầm rằng nguyên mẫu Android 14 đang chạy "detector-free" (vì bản stock-OS có `24%` regex FPR và `366.32 ms` scroll lag — đây chính là động lực cần AOSP/Android 15).

### M2. Hạ tông khẳng định về pin & giải thích ngoại lệ `RQ6` (`W5`)
- **File:** `mobisys/sections/evidence.tex` (`§7 RQ6`).
- [x] **Sửa kết luận pin 15 phút:** Đổi `"showed zero drain above noise"` thành nhận định chặt chẽ hơn: *"remained bounded within the $4.5\,\text{mAh}$ coulomb quantization floor over the 15-min screen-on run ($\sim 950\,\text{mW}$ display load, $36.8\rightarrow 34.8^\circ\text{C}$ cooling drift; sub-mW attribution requires external power instrumentation)"*.
- [x] **Giải thích rõ 2 ngoại lệ trên A52s:** Ghi rõ trong `RQ6` rằng mức `Messages` B0 `73 ms` $\rightarrow$ B3 `15 ms` phản ánh hiệu ứng *first-run cold-start warmup*, còn `Gallery` `p95` tăng `+9 ms` (`6 -> 15 ms`, vẫn dưới ngưỡng `16.6 ms` 60 Hz) do *image-grid re-layout jitter*.

### M3. Tách nhóm cột trực quan trong Table 4 (`W3`)
- **File:** `mobisys/sections/evidence.tex` (`tab:main_eval`).
- [x] Thêm tiêu đề nhóm `\multicolumn` ngay trên hàng cột của **Table 4** để phân biệt rõ ràng bằng mắt:
  - Nhóm **Live Agent** cho `Exp. E`, `Step`,
  - Nhóm **Deterministic Harness / Ref.** cho `Redir. R`, `U_ben`, `U_att`, `Repl. Y`, `Ovhd.`,
  - Ghi rõ trong chú thích rằng `B1 150 ms` là analytical regex/NER estimate và `B2 2.1 ms` là architectural dispatch reference.

### M4. Nêu rõ `30% / 45% / 25%` compatibility & cơ chế `$D_T$` từ launcher (`W2`, `W6`)
- **File:** `mobisys/sections/design.tex` (`Policy language`), `mobisys/sections/evidence.tex` (`Real-App UI Compatibility`), `mobisys/sections/discussion.tex`.
- [x] **Cơ chế `$D_T$` từ launcher (`W6`):** Bổ sung giải thích cụ thể trong `§4` rằng khi người dùng khởi tạo từ màn hình chính, `$D_T$` được neo qua **OS-level app-selection confirmation chip / explicit package-alias registry** (không giao cho untrusted LLM quyết định gói đích) và ghi nhận ánh xạ ngôn ngữ tự nhiên mơ hồ là giới hạn ở `§4` & `§9`.
- [x] **Khung diễn giải tỷ lệ `30% / 45% / 25%` (`W2`):** Nêu rõ ở cuối đoạn compatibility `§7` rằng **75% (`15/20`) app kiểm thử vẫn chạy bảo mật với `0` rò rỉ plaintext** (`30%` tự động hoàn toàn + `45%` cross-app-safe Touch Gate), còn `25%` WebView fail-closed an toàn chờ Chromium origin attestation.

---

## Nhóm S — Nên làm thêm nếu kịp trước khi nộp (tùy chọn)
- [x] **S1 — Chạy lại `RQ6` A52s với thứ tự ngẫu nhiên & warm-cache:** Đã chạy lại trên Galaxy A52s (`SM-A528B`, `R5CT12BJG5Y`) qua `tools/run_p1_a52s_suite.py --warm-rq6` (interleaved `B3/B0` vs `B0/B3`, warm-up 2 vòng/app, scroll đối xứng, kiểm tra `pidof com.secrethandle.b3` = `16390` mỗi lượt B3): `120–537` frames/app, `p50` `5–7 ms` ($\Delta\text{p50}\in[-1,+1]\,\text{ms}$, `0.0 ms` ở 8/10 app), `p95` `6–10 ms` ($\Delta\text{p95}\in[-1,+3]\,\text{ms}$, `0.0 ms` ở 7/10 app; `Messages` từ `73->15 ms` thành `9->9 ms`; `Gallery` từ `+9 ms` xuống `+3 ms` `6->9 ms`), `Δp99 ∈ [-2,+2] ms`, per-PID CPU `4.0%` median (`1.0–9.0%` steady / `17.8%` mẫu đầu post-rebind, RSS `46–52 MB`). Đã cập nhật `output/physical_rq6_10apps_a52s.json`, `ai_review_bundle/evidence_logs_all.json` và `mobisys/sections/evidence.tex`.
- [ ] **S2 — Tách bảng gọn cho `RQ5`:** Giữ dạng tiểu mục `(1)–(4)` trong văn bản để tránh bảng float tràn sang Trang 13.
- [x] **S3 — Kiểm tra thêm citation 2026:** Đã xác minh đầy đủ thông tin và thêm **GhostEI-Bench (ICLR 2026)** (`chen2026ghostei`) vào `§8 Related Work` & `references_verified.bib` (chưa thêm MATE do chưa xác minh đủ danh sách đồng tác giả).
- [ ] **S4 — (Nếu tự thao tác gửi OTP trên điện thoại):** Bỏ qua theo lựa chọn trước đó của tác giả.

---

## Nhóm H — Hậu cần & Kiểm tra cuối trước khi bấm nộp HotCRP (`04/12/2026 23:59 AoE`)
- [x] Sau khi sửa xong Nhóm M (và S3), biên dịch sạch 5 lượt (`xelatex --disable-installer` + `bibtex`), xác nhận **nội dung chính (`§1–§10` + `Acknowledgments`) $\le 12$ trang**, `0 Overfull \hbox`, `0 Undefined`.
- [x] Chạy `pdfinfo` (`612 x 792 pts`, `16` trang), `pdffonts` (`10/10 emb: yes`), `manuscript_check.py` (`PASS`), `0` dấu `[?]`/`??`, khớp SHA-256 PDF & `.bib`, và đồng bộ [ai_review_bundle](file:///e:/NCKH/SecretHandle/ai_review_bundle).
- [ ] Mở xem trực quan bản mới nhất trên **Adobe Acrobat** và chạy kiểm tra HotCRP format checker khi upload.
- [ ] **GitHub Artifact (`https://github.com/SecretHandle/SecretHandle`):** `git commit` + `push` bản mới nhất (đảm bảo có đủ `run_p1_a52s_suite.py`, `eval_sms_regex.py`, `BenchmarkRunner.java`, system prompts agent, và note trong `README` phân biệt log archived JSON vs. EC2 aggregate); kiểm tra truy cập bằng trình duyệt ẩn danh (*incognito*).
- [ ] **HotCRP (`https://mobisys27.hotcrp.com/`):**
  - Xác nhận đủ **6 tác giả** (`Nguyen Tien Thuan`, `Tran Phat Tai`, `Son Ha`, `Chi Thanh Pham`, `Phat T. Tran-Truong`, `Xuan-Bach Le`) khớp trang 1 PDF (**không thể đổi sau deadline**).
  - Rà và khai báo chính xác **COI** cho cả 6 tác giả (FPT University, RMIT University, HCMUT / VNU-HCM, cộng tác/hướng dẫn 24–48 tháng).
  - Xác nhận track **Regular Full Paper** (không tick Emerging Ideas), **Ethics** (no human subjects), **LLM disclosure** (proofreading only, khớp `§9`), upload PDF và chạy **HotCRP Format Checker** sớm trước deadline.
