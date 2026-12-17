# 02. Khung Giải thích Thay đổi & Mô tả Pull Request Trực quan (`visual-pr`)

* **Thuộc bộ kỹ năng:** `basancorp-explain` (Tác giả: **Mr Dương - Basancorp** · Phiên bản: `1.0.0`)
* **Chuyển hoá từ:** `humanlayer/skills` (`visual-pr`)

Mục tiêu: Giúp người duyệt code (reviewer) hiểu **vì sao có thay đổi này** và **hình dáng kiến trúc mới** trong dưới 60 giây, thay vì phải đọc từng dòng nhật ký thay đổi khô khan.

---

## Quy trình 5 Bước Tóm tắt Thay đổi

1. **Thu thập đúng ngữ cảnh cần thiết:** Đọc `git diff`, danh sách tệp thay đổi (`git status` / `gh pr view`), và đủ code xung quanh để nắm quyền sở hữu dữ liệu.
2. **Viết phần "Vì sao có thay đổi này" bằng ĐÚNG 1 CÂU:** Nêu thẳng vấn đề cũ và khả năng mới mở ra sau khi gộp nhánh.
3. **Liệt kê 1 - 3 "Điểm cần lưu ý đặc biệt":** Ưu tiên cảnh báo migration cơ sở dữ liệu, thay đổi tương thích ngược, phần cố tình chưa làm hoặc quyết định dễ gây bất ngờ. Nếu không có gì đặc biệt, ghi `- Không có lưu ý đặc biệt.`
4. **Dựng "Bức tranh Thay đổi (Change Outline)" bằng các góc nhìn `show-me`:**
   * Chỉ đưa vào những góc nhìn thực sự có thay đổi (bỏ qua mục không liên quan):
     * Thay đổi bảng SQL, hợp đồng API request/response hoặc giả mã nghiệp vụ.
     * Thay đổi cấu trúc dữ liệu / kiểu dữ liệu chính.
     * Cây thư mục nông chỉ rõ trách nhiệm mới.
     * Cây thành phần UI (hooks, state, ranh giới module).
     * Cây lời gọi / luồng điều khiển / luồng dữ liệu.
   * Ưu tiên `diff` khi sửa trên khung cũ; dùng khối đầy đủ khi đa số là mới.
5. **Kiểm tra cổng `Tier 2` trước khi cập nhật PR thật:** Luôn trình bản nháp mô tả PR cho người dùng duyệt trước khi chạy lệnh `gh pr edit` hoặc `gh pr create`.

---

## Mẫu Chuẩn Mô tả Pull Request (Tiếng Việt Tự nhiên)

```markdown
[Liên kết Issue/Task liên quan (nếu có)]

## Vì sao có thay đổi này

{Đúng 1 câu giải thích vấn đề bản vá này giải quyết và kết quả đạt được sau khi gộp code.}

## Điểm cần lưu ý đặc biệt

- {1 - 3 cảnh báo quan trọng cho người duyệt: migration, biến môi trường, giới hạn tương thích... hoặc ghi "Không có lưu ý đặc biệt."}

## Bức tranh thay đổi

{Câu dẫn ngắn 1 dòng cho sơ đồ đầu tiên}

```diff
# Chỉ giữ các góc nhìn thực sự thay đổi (file tree / schema / pseudocode / component tree / call tree)
```
```
