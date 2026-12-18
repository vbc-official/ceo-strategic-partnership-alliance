# Thiết kế cấu trúc hợp tác chiến lược và liên minh cùng có lợi

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-strategic-partnership-alliance` | **Giấy phép:** MIT

Xây dựng mô hình hợp tác chiến lược (Strategic Partnership / Joint Venture / Co-marketing / Distribution Alliance) với đối tác lớn hoặc bổ trợ: từ định giá giá trị trao đổi, thiết kế cơ chế chia sẻ lợi ích công bằng đến điều khoản bảo vệ dữ liệu và thoát hiểm (Exit).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết kế cấu trúc hợp tác chiến lược và liên minh cùng có lợi** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp muốn tiếp cận nhanh tệp khách hàng của đối tác lớn hoặc tận dụng kênh phân phối sẵn có thay vì tự xây từ đầu.
- Hai doanh nghiệp có sản phẩm/năng lực bổ trợ nhau muốn liên kết tạo gói giải pháp tổng thể hoặc thành lập liên doanh (JV).
- Từng ký nhiều Biên bản ghi nhớ (MOU) hợp tác nhưng sau lễ ký kết không có doanh thu thực tế nào phát sinh.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-strategic-partnership-alliance` để thực hiện: Thiết kế cấu trúc hợp tác chiến lược và liên minh cùng có lợi."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết kế cấu trúc hợp tác chiến lược và liên minh cùng có lợi."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết kế cấu trúc hợp tác chiến lược và liên minh cùng có lợi."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Dân sự 2015 (Hợp đồng hợp tác kinh doanh - BCC) và Luật Đầu tư 2020 (điều kiện liên doanh, hợp tác kinh doanh).
- Luật Cạnh tranh 2018 (tránh các thỏa thuận hạn chế cạnh tranh hoặc ấn định giá trái phép).
- Nguyên tắc thiết kế liên minh chiến lược (Win-Win Value Exchange, Governance & Exit Clauses).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mục tiêu hợp tác & Giá trị đóng góp mỗi bên** | Mỗi bên mang lại tài sản gì (khách hàng, công nghệ, thương hiệu, vốn, giấy phép, kênh bán). |
| **Thông tin & Vị thế đối tác** | Quy mô đối tác, văn hóa ra quyết định và người bảo trợ nội bộ (Executive Sponsor) bên phía đối tác. |
| **Mô hình kinh tế dự kiến** | Cơ chế chia sẻ doanh thu (Revenue Share), hoa hồng giới thiệu (Referral Fee) hay góp vốn liên doanh. |
| **Rủi ro lộ bí mật & Tranh chấp khách hàng** | Khả năng đối tác sao chép sản phẩm hoặc giành quyền sở hữu khách hàng sau khi hợp tác. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mục tiêu hợp tác & Giá trị đóng góp mỗi bên": "<Mỗi bên mang lại tài sản gì (khách hàng, công ng>",
  "Thông tin & Vị thế đối tác": "<Quy mô đối tác, văn hóa ra quyết định và người b>",
  "Mô hình kinh tế dự kiến": "<Cơ chế chia sẻ doanh thu (Revenue Share), hoa hồ>",
  "Rủi ro lộ bí mật & Tranh chấp khách hàng": "<Khả năng đối tác sao chép sản phẩm hoặc giành qu>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thẩm định độ tương thích chiến lược và Giá trị trao đổi (Value Exchange)
  - Xác định rõ: Tại sao đối tác cần mình? Tại sao mình cần đối tác? Cán cân lợi ích có thực sự cân bằng lâu dài không.
  - Kiểm tra lịch sử hợp tác của đối tác với các đơn vị khác để tránh rơi vào bẫy 'cá lớn nuốt cá bé' hoặc bị dùng làm quân xanh.

### Bước 2: Lựa chọn cấu trúc hợp tác phù hợp mức độ gắn kết
  - Chọn 1 trong 4 cấp độ: (1) Liên kết giới thiệu/Co-marketing (rủi ro thấp), (2) Đại lý/Phân phối độc quyền có điều kiện KPI, (3) Hợp đồng hợp tác kinh doanh (BCC - không lập pháp nhân mới), (4) Liên doanh lập pháp nhân mới (JV).
  - Luôn ưu tiên chạy thử nghiệm (Pilot) 60-90 ngày ở cấp độ nhẹ trước khi ký cam kết độc quyền hoặc góp vốn JV.

### Bước 3: Thiết kế Cơ chế chia sẻ lợi ích và Quyền sở hữu khách hàng
  - Chốt công thức chia sẻ doanh thu/lợi nhuận minh bạch dựa trên dữ liệu đối soát tự động, tránh tranh cãi chi phí đầu vào.
  - Quy định rạch ròi quyền sở hữu dữ liệu khách hàng, quyền tiếp xúc khách hàng và chính sách không lôi kéo nhân sự/khách hàng của nhau.

### Bước 4: Cài đặt Điều khoản Bảo vệ, KPI tối thiểu và Lối thoát (Exit Clause)
  - Nếu có yếu tố độc quyền (Exclusivity), bắt buộc gắn kèm điều kiện doanh số tối thiểu (Minimum Guarantee) theo quý; không đạt sẽ tự động hủy quyền độc quyền.
  - Quy định rõ cơ chế chấm dứt hợp đồng sớm, xử lý khách hàng đang dở dang và phân chia tài sản trí tuệ phát sinh chung.

### Bước 5: Thiết lập Ban điều phối chung và Nhịp kiểm tra thực thi
  - Chỉ định 01 Partnership Manager của mỗi bên làm đầu mối vận hành hàng tuần, tránh tình trạng hai CEO ký xong rồi bỏ mặc cấp dưới tự bơi.
  - Đặt mục tiêu doanh thu/lead cụ thể cho 30-60-90 ngày đầu sau ký kết.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc Độc quyền có điều kiện: Không bao giờ trao quyền độc quyền miễn phí; Độc quyền = Cam kết sản lượng/doanh số tối thiểu + Thời hạn xem xét lại.
- Quy tắc Pilot trước - Cam kết sau: Mọi liên minh lớn đều nên bắt đầu bằng 01 dự án Pilot có giới hạn phạm vi trong <= 90 ngày.
- Tỷ lệ phân chia giá trị phải phản ánh đúng chi phí bán hàng (CAC) và rủi ro vận hành mà mỗi bên gánh chịu.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ký MOU hình thức chụp ảnh truyền thông nhưng không có điều khoản ràng buộc thương mại và không có đầu mối triển khai.
- [!] Trao quyền phân phối độc quyền toàn quốc trong 2-3 năm mà không có KPI tối thiểu, dẫn đến bị đối tác 'đóng băng' thị trường.
- [!] Không quy định rõ quyền sở hữu SHTT và dữ liệu khách hàng khi kết thúc hợp tác.

### Checklist đầu ra bắt buộc
- [ ] Bảng phân tích Giá trị trao đổi (Value Exchange Canvas) và Thẩm định đối tác.
- [ ] Khung điều khoản hợp tác (Partnership Term Sheet) gồm KPI, Chia sẻ doanh thu, SHTT và Exit.
- [ ] Kế hoạch triển khai Pilot 90 ngày kèm đầu mối điều phối hai bên.
- [ ] Checklist các điều khoản bảo vệ trước khi chuyển luật sư soạn Hợp đồng chính thức.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-strategic-partnership-alliance.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-strategic-partnership-alliance` (Windows) hoặc `~/.gemini/config/plugins/ceo-strategic-partnership-alliance` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-strategic-partnership-alliance/` vào `.agents/skills/ceo-strategic-partnership-alliance` hoặc `.claude/skills/ceo-strategic-partnership-alliance`.

### Cấu trúc tệp trong Repository
```text
ceo-strategic-partnership-alliance/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-strategic-partnership-alliance/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
