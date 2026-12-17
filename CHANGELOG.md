# Changelog

## [1.1.0] - 17/12/2026

### Bổ sung 5 Phong cách Minh hoạ HTML Tương tác theo Đối tượng
* **Tách bộ 5 mẫu HTML tương tác (0 thư viện ngoài) trong `assets/`:**
  1. `assets/mau-html-truc-quan.html`: *Infographic Card* cho **Chủ doanh nghiệp / Lãnh đạo**.
  2. `assets/mau-ky-thuat.html`: *Architecture Blueprint* cho **Kỹ thuật / IT / CTO** (tab chuyển Call Tree / Module / Diff).
  3. `assets/mau-nguoi-moi.html`: *Friendly Stepper* cho **Khách hàng mới / B2C** (nền sáng dịu mắt, bấm từng bước + FAQ).
  4. `assets/mau-sales-slide.html`: *Interactive Deck* cho **Sales / Đào tạo nội bộ** (slide lật trang `←/→` + thẻ xử lý từ chối).
  5. `assets/mau-giao-duc-tre-em.html`: *Playful Quiz & Storyboard* cho **Giáo dục / Trẻ em** (thẻ lật ghi nhớ + trắc nghiệm tính sao).
* Cập nhật bảng định tuyến chọn mẫu trong `SKILL.md` và `references/01-ma-tran-7-giai-phap-truc-quan.md`.

## [1.0.0] - 17/12/2026

### Tác giả
* **Mr Dương - Basancorp**

### Nội dung phát hành phiên bản 1.0.0
* Tiếp thu và chuẩn hoá hai kỹ năng `show-me` và `visual-pr` từ `humanlayer/skills` sang tiếng Việt tự nhiên (`viet-tu-nhien`, chuẩn `vi-VN` Unicode NFC, dấu thanh kiểu mới).
* Bổ sung **Bước 0** hỏi ngắn gọn trong 01 lượt (khi đề bài còn mở) để làm rõ: **Đối tượng nghe**, **Bối cảnh trình bày**, **Mục tiêu sau khi xem** và **Ví dụ/Dữ liệu thực tế**.
* Xây dựng bộ 7 công cụ giải thích trực quan (`references/01-ma-tran-7-giai-phap-truc-quan.md`): Pseudocode, Call Tree, Component Tree, Shallow File Tree, Mermaid, Diff 4 hình thái và HTML Artifact tập trung.
* Bổ sung khung tóm tắt thay đổi mã nguồn / Pull Request trực quan (`references/02-visual-pr-va-giai-thich-thay-doi.md`) và cơ chế kiểm soát chất lượng `/100`, phân tầng duyệt `Tier 1 / Tier 2`, chống bịa đặt ký hiệu (`references/03-kiem-dinh-chat-luong-va-cham-diem.md`).
* Thiết kế mẫu **HTML Infographic Card** responsive (`assets/mau-html-truc-quan.html`), công cụ kiểm định tự động `scripts/audit_explain_output.py` và bộ kiểm thử `evals/evals.json` + `scripts/run_evals.py`.
