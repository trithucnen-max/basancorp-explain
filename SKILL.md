---
name: basancorp-explain
description: >-
  Kỹ năng giải thích trực quan và tóm tắt thay đổi mã nguồn của Mr Dương - Basancorp (v1.1.0),
  chuyển hoá từ show-me và visual-pr (humanlayer/skills) kết hợp giọng văn viet-tu-nhien.
  Giúp người đọc hiểu nhanh logic, luồng chạy, cấu trúc tệp, diff, sơ đồ Mermaid hoặc HTML
  trực quan bằng hình khối súc tích, không lan man và không mùi AI.
when_to_use: >-
  Khi cần giải thích nhanh một đoạn code, luồng xử lý, kiến trúc hệ thống, lỗi đang gặp,
  so sánh trước-sau (diff), hoặc viết mô tả Pull Request trực quan dễ duyệt.
version: "1.1.0"
author: "Mr Dương - Basancorp"
license: MIT
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
tags:
  - explain
  - show-me
  - visual-pr
  - mermaid
  - architecture
  - viet-tu-nhien
  - basancorp
metadata:
  version: "1.1.0"
  author: "Mr Dương - Basancorp"
  organization: "Basancorp"
  repository: "https://github.com/trithucnen-max/basancorp-explain"
---

# Giải Thích Trực Quan (`basancorp-explain`)

> **Tác giả:** Mr Dương - Basancorp · **Phiên bản:** `1.1.0` · **Giấy phép:** MIT License

Chuyển hoá tinh hoa từ `show-me` và `visual-pr` của `humanlayer/skills` sang tiếng Việt chuẩn mực (`viet-tu-nhien`), giúp giải thích mọi vấn đề kỹ thuật hoặc nghiệp vụ bằng **góc nhìn nhỏ nhất làm rõ điểm cốt lõi**: bỏ rào đón, giảm chữ thừa, dùng đúng sơ đồ và khối mã để người đọc nắm ý trong vài giây.

---

## Bước 0 (Bắt buộc khi đề bài còn mở): Hỏi Làm rõ Đối tượng & Bối cảnh

Trước khi bắt tay vẽ sơ đồ hoặc xuất tệp HTML, nếu người dùng chỉ đưa ra chủ đề chung chung mà chưa rõ ngữ cảnh sử dụng, hãy **hỏi ngắn gọn trong 01 lượt duy nhất (3 - 4 câu)** để chốt 4 điểm sau:

1. **Đối tượng nghe là ai?** (Người mới chưa rành kỹ thuật, Lãnh đạo/Khách hàng cần nhìn bức tranh tổng thể, hay Lập trình viên cần đi thẳng vào code/kiến trúc?)
2. **Bối cảnh trình bày ở đâu?** (Đọc nhanh trong khung chat, đính kèm slide/tài liệu, mô tả Pull Request, hay xuất trang **HTML Infographic** mở trình duyệt?)
3. **Mục tiêu sau khi xem xong?** (Nắm khái niệm cốt lõi, lần theo luồng xử lý để sửa lỗi, hay so sánh phương án để ra quyết định?)
4. **Dữ liệu hoặc ví dụ thực tế muốn lồng vào?** (Tên sản phẩm, nghiệp vụ hoặc tình huống thật của anh/chị để ví dụ sát thực tế nhất, tránh ví dụ sách vở).

*(Nếu người dùng đã nêu rõ đủ bối cảnh, chỉ định sẵn tệp/PR cụ thể, hoặc yêu cầu giải thích gấp ngay lập tức thì bỏ qua bước hỏi và thực thi luôn).*

---

## Nguyên Tắc Cốt Tử: "Ít Chữ Hơn, Sáng Ý Hơn"

1. **Vào thẳng vấn đề (Bỏ rào đón):** Không mở đầu bằng *"Dưới đây là giải thích chi tiết..."* hay *"Trong kiến trúc phần mềm hiện đại..."*. Đặt câu trả lời ngắn gọn ngay cạnh hình ảnh/sơ đồ minh hoạ.
2. **Chọn đúng góc nhìn nhỏ nhất:** Chỉ giữ lại đúng hàm, tệp, props, trạng thái và ranh giới cần thiết để trả lời câu hỏi hiện tại. Tuyệt đối không nhồi nhét mọi loại sơ đồ vào một câu trả lời.
3. **Không bịa đặt chi tiết kỹ thuật (Anti-Hallucination):** Mọi tên tệp, tên hàm, đường dẫn, luồng gọi hoặc hành vi được vẽ ra phải đối chiếu trực tiếp từ mã nguồn/tài liệu đã đọc. Phần nào chưa kiểm chứng phải gắn cờ `[CẦN BỔ SUNG: ...]` hoặc `[SUY LUẬN]`, tuyệt đối không đoán mò.
4. **Giữ chuẩn tiếng Việt `viet-tu-nhien`:** Unicode NFC, dấu thanh kiểu mới (`hoà`, `hoá`, `khoá`), một hệ xưng hô xuyên suốt (`mình` – `bạn` hoặc `em` – `anh/chị`), không dấu gạch ngang dài `—` trong văn xuôi, giữ nguyên thuật ngữ kỹ thuật phổ thông (`diff`, `PR`, `hook`, `state`, `props`, `deploy`, `commit`).

---

## Bảng Chọn Nhanh Hình Thái Trực Quan (`references/`)

Nạp tài liệu tham chiếu tương ứng khi cần chi tiết mẫu biểu:

| Nhu cầu giải thích | Hình thái ưu tiên | Tài liệu tham chiếu |
|---|---|---|
| Logic rẽ nhánh, thuật toán, luồng gọi hàm, cây UI, cây thư mục, Mermaid, `diff` 4 dạng hoặc file HTML | 7 Công cụ Trực quan (`show-me`) | [01-ma-tran-7-giai-phap-truc-quan.md](./references/01-ma-tran-7-giai-phap-truc-quan.md) |
| Giải thích một bản vá, refactor hoặc viết mô tả Pull Request cho người duyệt code | Khung `visual-pr` (Why + Notes + Change Outline) | [02-visual-pr-va-giai-thich-thay-doi.md](./references/02-visual-pr-va-giai-thich-thay-doi.md) |
| Kiểm soát rủi ro (Tier 1/Tier 2), tự chấm điểm `/100` và ghi nhận bài học | Quy trình Bảo vệ & Chấm điểm `/100` | [03-kiem-dinh-chat-luong-va-cham-diem.md](./references/03-kiem-dinh-chat-luong-va-cham-diem.md) |

### Tóm tắt 7 Vũ khí Trực quan
1. **Giả mã (`text`):** Diễn tả logic điều kiện, bộ nhớ đệm, thuật toán.
2. **Cây lời gọi (`text`):** Lần theo thứ tự chạy hàm lúc thực thi (Call tree).
3. **Cây thành phần (`tsx`):** Chỉ rõ ranh giới module, hook và state quan trọng.
4. **Cây thư mục nông (`text`):** Nêu trách nhiệm từng thư mục hoặc phạm vi tái cấu trúc.
5. **Sơ đồ Mermaid (`sequenceDiagram` / `flowchart`):** Khi cần thấy tương tác giữa nhiều thành phần hoặc luồng dữ liệu.
6. **Khối `diff` có chủ đích (hoặc toàn bộ khối mới):** Dùng `diff` khi khung cũ đã có sẵn (đổi component, đổi bố cục tệp, đổi call tree, đổi luồng trạng thái).
7. **Tệp HTML tập trung theo 5 Đối tượng Xem (`assets/`):** Khi cần trình bày trực quan hoặc so sánh nhiều chiều, chọn đúng mẫu HTML tương tác khớp với đối tượng đã chốt ở Bước 0 (chạy offline 100%, 0 thư viện ngoài):
   * **Chủ doanh nghiệp / Lãnh đạo:** *Infographic Card* ([mau-html-truc-quan.html](./assets/mau-html-truc-quan.html)), nền xanh đậm sang trọng, số liệu và kết luận ngay đầu.
   * **Kỹ thuật / IT / CTO:** *Architecture Blueprint* ([mau-ky-thuat.html](./assets/mau-ky-thuat.html)), nền tối IDE, tab chuyển Call Tree / Module / Diff.
   * **Khách hàng mới / B2C:** *Friendly Stepper* ([mau-nguoi-moi.html](./assets/mau-nguoi-moi.html)), nền sáng dịu mắt, ẩn thuật ngữ, bấm từng bước có ví dụ đời thường.
   * **Sales / Đào tạo nội bộ:** *Interactive Deck* ([mau-sales-slide.html](./assets/mau-sales-slide.html)), slide lật trang (`←/→`) kèm thẻ hỏi-đáp xử lý từ chối.
   * **Giáo dục / Trẻ em:** *Playful Quiz & Storyboard* ([mau-giao-duc-tre-em.html](./assets/mau-giao-duc-tre-em.html)), màu tươi sáng, chữ to, thẻ lật ghi nhớ và câu hỏi trắc nghiệm tính sao.

---

## Phân Tầng An Toàn & Bảo Mật (`Tier 1` vs `Tier 2`)

1. `Tier 1` (Tự thực thi): Đọc mã nguồn, vẽ sơ đồ Mermaid/ASCII/diff trong khung chat, tạo file HTML minh hoạ cục bộ, chạy `audit_explain_output.py` tự chấm điểm `/100`.
2. `Tier 2` (Khoá cổng chờ duyệt — Rào chắn an toàn): Mọi thao tác đẩy mô tả lên Pull Request thật (`gh pr edit`, `gh pr create`), `git push`, ghi đè tài liệu dự án, hoặc xuất nội dung có chứa thông tin bảo mật/dữ liệu nhạy cảm đều **bắt buộc dừng, trình bản nháp và chờ xác nhận tường minh** (không tự ý thực thi).

---

## Kiểm Định & Kiểm Thử Tự Động (`scripts/` & `evals/`)

```bash
# Kiểm định & chấm điểm (/100) tài liệu giải thích hoặc mô tả PR:
python3 ~/.gemini/config/skills/basancorp-explain/scripts/audit_explain_output.py giai-thich.md --strict

# Chạy bộ kiểm thử hồi quy tự động:
python3 ~/.gemini/config/skills/basancorp-explain/scripts/run_evals.py
```

Bộ kiểm thử chuẩn được định nghĩa tại [evals/evals.json](./evals/evals.json).

---

## Thông Tin Bản Quyền & Tác Giả

* Tên Skill: `basancorp-explain`
* Tác giả: Mr Dương - Basancorp
* Phiên bản: `1.1.0`
* Nguồn tham chiếu: `humanlayer/skills` (`show-me`, `visual-pr`) + `viet-tu-nhien`
* Giấy phép: MIT License
