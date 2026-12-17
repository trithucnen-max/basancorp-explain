# 01. Ma trận 7 Công cụ Giải thích Trực quan (`show-me`)

* **Thuộc bộ kỹ năng:** `basancorp-explain` (Tác giả: **Mr Dương - Basancorp** · Phiên bản: `1.0.0`)
* **Chuyển hoá từ:** `humanlayer/skills` (`show-me`)

Nguyên tắc vàng: **Đặt từng hình minh hoạ ngay cạnh câu văn ngắn mà nó hỗ trợ.** Không giải thích dài dòng lại những gì hình đã nói rõ.

---

## 1. Giả mã (`text`) — Dùng cho Logic & Thuật toán
Khi cần làm rõ nhánh điều kiện, bộ nhớ đệm hoặc thứ tự kiểm tra mà không muốn đọc hàng trăm dòng code:

```text
khi nhận yêu cầu lưu(dữ_liệu)
  nếu nội_dung không đổi
    trả về kết_quả_đã_lưu
  ghi nội_dung_mới
  xoá cache cũ
  trả về kết_quả_mới
```

## 2. Cây lời gọi (`text`) — Dùng cho Luồng Chạy (Runtime Call Tree)
Khi cần thấy hàm nào gọi hàm nào theo thứ tự thời gian thực thi:

```text
guiBieuMau()
  taoPhienLamViec()
    luuLichSuPrompt()
    khoiChayAgent()
  chuyenTrangPhien()
```

## 3. Cây thành phần (`tsx` / `jsx`) — Dùng cho Giao diện & Ranh giới State
Khi cần chỉ ra component nào giữ state, dùng hook gì và thuộc gói nào:

```tsx
<TrangPhienLamViec> (apps/web/src/routes/session.tsx)
  useSuKienPhien()
  <ThanhCongCu>
    <NutChayKyNang /> (packages/ui)
```

## 4. Cây thư mục nông (`text`) — Dùng cho Trách nhiệm Module / Refactor
Chỉ liệt kê tối đa 2-3 tầng kèm chú thích vai trò ngắn gọn:

```text
src/
├── commands/       # phân tích lệnh người dùng nhập
├── sessions/       # giữ trạng thái phiên làm việc
└── transport/      # gửi và nhận luồng API
```

## 5. Sơ đồ Mermaid — Dùng cho Tương tác Đa thành phần hoặc Luồng Dữ liệu
Dùng `sequenceDiagram`, `flowchart TD/LR` hoặc `stateDiagram-v2`. Đặt nhãn có ngoặc đơn vào dấu ngoặc kép để tránh lỗi cú pháp:

```mermaid
sequenceDiagram
    participant NguoiDung as Người dùng
    participant UI
    participant DichVu as Dịch vụ nền
    NguoiDung->>UI: Chọn lệnh chạy
    UI->>DichVu: Gửi prompt đã mở rộng
    DichVu-->>UI: Trả kết quả theo luồng (stream)
```

## 6. Khối `diff` 4 Hình thái (hoặc Toàn bộ Khối mới)
Dùng `diff` khi khung nền đã có sẵn và điểm cần nhấn mạnh là **chỗ thay đổi**:

1. **Đổi thành phần giao diện:**
```diff
 <TrangPhienLamViec>
   useSuKienPhien()
   <ThanhCongCu>
+    <NutChayKyNang />
   <DongThoiGian>
+    <TheKetQuaKyNang />
```
2. **Đổi bố cục tệp:**
```diff
 src/
 ├── commands/
+│   └── show-me.ts       # xử lý lệnh giải thích trực quan
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```
3. **Đổi luồng lời gọi:**
```diff
 guiBieuMau
   taoPhienLamViec
     luuLichSuPrompt
+    moRongKyNang
     khoiChayAgent
```
4. **Đổi logic / trạng thái:**
```diff
 khi nhận yêu cầu lưu
-  ghi nội_dung_mới
+  nếu nội_dung không đổi
+    trả về kết_quả_đã_lưu
+  ghi nội_dung_mới
+  xoá cache cũ
```

*(Ngược lại, nếu phần lớn đoạn mã là viết mới hoàn toàn hoặc `diff` làm rối thứ tự sở hữu, hãy hiện trọn khối mã mới sạch sẽ).*

## 7. Tệp HTML Tập trung theo 5 Đối tượng Xem (`assets/`)
Khi phải giải thích một bố cục UI phức tạp, quy trình đa chiều hoặc trình bày cho đối tượng cụ thể, hãy chọn đúng 1 trong 5 mẫu tương tác (chạy offline 100%, không phụ thuộc thư viện ngoài):
* **Chủ doanh nghiệp / Lãnh đạo:** [mau-html-truc-quan.html](../assets/mau-html-truc-quan.html) (*Infographic Card* — nền xanh đậm, thẻ pastel bấm chuyển bước, kết luận ngay đầu).
* **Kỹ thuật / IT / CTO:** [mau-ky-thuat.html](../assets/mau-ky-thuat.html) (*Architecture Blueprint* — nền tối IDE, tab chuyển Call Tree / Module / Diff).
* **Khách hàng mới / B2C:** [mau-nguoi-moi.html](../assets/mau-nguoi-moi.html) (*Friendly Stepper* — nền sáng dịu mắt, bấm từng bước + ví dụ đời thường + FAQ).
* **Sales / Đào tạo nội bộ:** [mau-sales-slide.html](../assets/mau-sales-slide.html) (*Interactive Deck* — slide trình chiếu phím `←/→`, thẻ lật xử lý từ chối).
* **Giáo dục / Trẻ em:** [mau-giao-duc-tre-em.html](../assets/mau-giao-duc-tre-em.html) (*Playful Quiz & Storyboard* — thẻ lật ghi nhớ, câu hỏi trắc nghiệm vui và điểm sao).
* Sau khi điền dữ liệu thật của dự án, mở trực tiếp tệp HTML cho người dùng xem.
