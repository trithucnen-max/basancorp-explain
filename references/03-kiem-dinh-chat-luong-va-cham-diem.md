# 03. Kiểm định Chất lượng Giải thích, Bảo vệ An toàn & Chấm điểm (`/100`)

* **Thuộc bộ kỹ năng:** `basancorp-explain` (Tác giả: **Mr Dương - Basancorp** · Phiên bản: `1.0.0`)

---

## 1. Hàng rào Chống Bịa đặt & Phân tầng Duyệt (`Tier 1` vs `Tier 2`)

### Nguyên tắc Trung thực Tuyệt đối (Anti-Hallucination)
* Không bao giờ tự bịa tên hàm, đường dẫn tệp, tên bảng SQL hoặc luồng gọi không có thật trong mã nguồn đã đọc.
* Nếu cần minh hoạ một phần chưa đọc tới hoặc là giả định kiến trúc, phải đánh dấu rõ `[SUY LUẬN]` hoặc `[CHƯA KIỂM CHỨNG: ...]`.

### Phân tầng Hành động
| Cấp độ | Hành động | Quyền hạn của AI Agent |
|---|---|---|
| **`Tier 1` (Tự thực thi)** | Đọc mã nguồn, phân tích `git diff`, vẽ sơ đồ Mermaid/ASCII/diff, tạo tệp HTML minh hoạ cục bộ, chạy `audit_explain_output.py` | Tự chạy trọn vẹn không cần hỏi lắt nhắt |
| **`Tier 2` (Khoá cổng chờ duyệt)** | Chỉnh sửa/tạo Pull Request thật (`gh pr edit`, `gh pr create`), `git push`, hoặc ghi đè tài liệu kiến trúc chính thức của dự án | **Bắt buộc xuất bản nháp kèm điểm kiểm định và chờ người dùng xác nhận tường minh** |

---

## 2. Thang Chấm điểm Chất lượng Giải thích (`/100`)

Công cụ `scripts/audit_explain_output.py` kiểm định tự động kết hợp đánh giá theo 5 tiêu chí:

| Trụ cột | Điểm tối đa | Tiêu chí đạt chuẩn |
|---|---:|---|
| **1. Độ trực quan & Chọn đúng góc nhìn** | `30đ` | Có ít nhất 1 khối trực quan phù hợp (giả mã, cây, Mermaid, diff, HTML); không nhồi nhét sơ đồ thừa |
| **2. Độ súc tích (Show, don't essay)** | `20đ` | Bỏ rào đón chatbot, văn xuôi đặt cạnh hình và ngắn gọn, không tường văn bản đặc nghẹt |
| **3. Tiếng Việt Tự nhiên (`viet-tu-nhien`)** | `20đ` | Unicode NFC, thống nhất dấu thanh kiểu mới, 1 hệ xưng hô, không `—` thừa, không dịch thô |
| **4. Tính Chính xác Mã nguồn** | `20đ` | Tên tệp, hàm, props, luồng chạy khớp 100% thực tế đã đọc; không bịa đặt ký hiệu |
| **5. An toàn & Rõ ràng Thay đổi** | `10đ` | Nêu rõ cảnh báo migration/tác động phụ (nếu là mô tả PR/refactor) và giữ cổng `Tier 2` |

* **`85 - 100đ` (Hạng A):** Đạt chuẩn bàn giao ngay.
* **`70 - 84đ` (Hạng B):** Đạt mức nháp, nên gọt bớt chữ thừa hoặc bổ sung sơ đồ.
* **`< 70đ` (Hạng C / FAIL):** Phải tự biên tập lại trước khi gửi người dùng.

---

## 3. Sổ tay Bài học Kinh nghiệm (Learnings Ledger)

* **Bài học 1:** Giải thích code bằng 5 đoạn văn dài làm người đọc mất kiên nhẫn; thay bằng 1 sơ đồ `diff` hoặc cây lời gọi 8 dòng kèm 2 câu chốt giúp hiểu nhanh gấp 3 lần.
* **Bài học 2:** Trong tiếng Việt kỹ thuật, giữ nguyên các từ khoá chuẩn như `diff`, `PR`, `state`, `props`, `hook`, `cache`, `commit` tự nhiên và chính xác hơn hẳn việc dịch gượng ép.
* **Bài học 3:** Hỏi trước 3 - 4 câu về **đối tượng nghe, bối cảnh trình bày, mục tiêu và ví dụ thực tế** (Bước 0) giúp chọn đúng ngay từ đầu giữa Mermaid khô gọn cho dev hay HTML Infographic trực quan cho lãnh đạo/khách hàng, tránh phải vẽ lại nhiều lần.
