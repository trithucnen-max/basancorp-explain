# Changelog

## [1.0.0] - 17/12/2026

### Tác giả
* **Mr Dương - Basancorp**

### Nội dung phát hành phiên bản 1.0.0
* Tiếp thu và chuẩn hoá hai kỹ năng `show-me` và `visual-pr` từ `humanlayer/skills` sang tiếng Việt tự nhiên (`viet-tu-nhien`, chuẩn `vi-VN` Unicode NFC, dấu thanh kiểu mới).
* Bổ sung **Bước 0** hỏi ngắn gọn trong 01 lượt (khi đề bài còn mở) để làm rõ: **Đối tượng nghe**, **Bối cảnh trình bày**, **Mục tiêu sau khi xem** và **Ví dụ/Dữ liệu thực tế**.
* Xây dựng bộ 7 công cụ giải thích trực quan (`references/01-ma-tran-7-giai-phap-truc-quan.md`): Pseudocode, Call Tree, Component Tree, Shallow File Tree, Mermaid, Diff 4 hình thái và HTML Artifact tập trung.
* Bổ sung khung tóm tắt thay đổi mã nguồn / Pull Request trực quan (`references/02-visual-pr-va-giai-thich-thay-doi.md`) và cơ chế kiểm soát chất lượng `/100`, phân tầng duyệt `Tier 1 / Tier 2`, chống bịa đặt ký hiệu (`references/03-kiem-dinh-chat-luong-va-cham-diem.md`).
* Thiết kế mẫu **HTML Infographic Card** responsive (`assets/mau-html-truc-quan.html`), công cụ kiểm định tự động `scripts/audit_explain_output.py` và bộ kiểm thử `evals/evals.json` + `scripts/run_evals.py`.
