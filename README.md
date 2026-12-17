# basancorp-explain — Kỹ Năng Giải Thích Trực Quan & Tóm Tắt Thay Đổi Mã Nguồn

> **Tác giả:** Mr Dương - Basancorp · **Phiên bản:** `1.1.0` · **Giấy phép:** MIT License

**`basancorp-explain`** chuyển hoá hai kỹ năng cốt lõi **`show-me`** và **`visual-pr`** từ thư viện mở `humanlayer/skills` sang tiếng Việt chuẩn mực (`viet-tu-nhien`), giúp AI Agent giải thích hệ thống, luồng code và bản vá thay đổi một cách gọn gàng, trực quan và không có mùi văn mẫu chatbot.

---

## Cấu trúc thư mục

```text
basancorp-explain/
├── SKILL.md                                           # Bộ điều phối trung tâm & quy tắc 7 hình thái
├── README.md                                          # Tài liệu tổng quan và hướng dẫn sử dụng
├── CHANGELOG.md                                       # Lịch sử phiên bản
├── LICENSE                                            # Giấy phép MIT (Mr Dương - Basancorp)
├── assets/
│   ├── mau-html-truc-quan.html                        # 1. Infographic Card (Chủ doanh nghiệp / Lãnh đạo)
│   ├── mau-ky-thuat.html                              # 2. Architecture Blueprint (Kỹ thuật / IT / CTO)
│   ├── mau-nguoi-moi.html                             # 3. Friendly Stepper (Khách hàng mới / B2C)
│   ├── mau-sales-slide.html                           # 4. Interactive Deck (Sales / Đào tạo nội bộ)
│   └── mau-giao-duc-tre-em.html                       # 5. Playful Quiz & Storyboard (Giáo dục / Trẻ em)
├── evals/
│   └── evals.json                                     # Bộ kiểm thử hồi quy tự động
├── references/
│   ├── 01-ma-tran-7-giai-phap-truc-quan.md            # Hướng dẫn chi tiết 7 vũ khí show-me
│   ├── 02-visual-pr-va-giai-thich-thay-doi.md         # Khung mô tả Pull Request & Refactor (visual-pr)
│   └── 03-kiem-dinh-chat-luong-va-cham-diem.md        # Tier 1/2 Gate, Rubric /100 & Sổ tay bài học
└── scripts/
    ├── audit_explain_output.py                        # Linter & chấm điểm /100 cho bài giải thích / mô tả PR
    └── run_evals.py                                   # Bộ chạy kiểm thử hồi quy tự động
```

---

## Hướng dẫn cài đặt

```bash
# Google Antigravity (Toàn cục)
git clone https://github.com/trithucnen-max/basancorp-explain.git ~/.gemini/config/skills/basancorp-explain

# Hoặc cài cục bộ trong dự án
git clone https://github.com/trithucnen-max/basancorp-explain.git .agents/skills/basancorp-explain
```
*(Các script Python đi kèm chỉ dùng thư viện chuẩn Python 3.9+, không cần cài đặt thêm thư viện ngoài).*

---

## Cách dùng nhanh
* `/basancorp-explain giải thích luồng xử lý đăng nhập và lưu token hiện tại`
* `/basancorp-explain tóm tắt thay đổi của nhánh này theo chuẩn visual-pr`
* `/basancorp-explain tạo một trang HTML minh hoạ kiến trúc hàng đợi sự kiện`
