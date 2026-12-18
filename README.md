# Hoàn thiện tiêu chuẩn GlobalG.A.P phục vụ xuất khẩu nông sản

> **Nhóm chuyên môn:** Nông nghiệp, OCOP, HTX & ESG Xanh | **Kho độc lập:** `vbc-official/agr-globalgap-export-readiness` | **Giấy phép:** MIT

Hướng dẫn rà soát, nâng cấp hệ thống quản lý trang trại theo tiêu chuẩn GlobalG.A.P IFA v6 (Smart/GFS) nhằm đáp ứng yêu cầu khắt khe của các nhà nhập khẩu châu Âu, Mỹ, Nhật Bản và chuỗi bán lẻ quốc tế.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Hoàn thiện tiêu chuẩn GlobalG.A.P phục vụ xuất khẩu nông sản** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp hoặc vùng nguyên liệu xuất khẩu trái cây, rau củ (xoài, thanh long, bưởi, sầu riêng, chanh leo...) chuẩn bị đánh giá cấp chứng nhận GlobalG.A.P lần đầu.
- Trang trại đã có VietGAP cần chuyển đổi và nâng cấp lên GlobalG.A.P (IFA v6) để mở rộng thị trường xuất khẩu chính ngạch.
- Cần chuẩn hóa phần đánh giá rủi ro toàn diện (Risk Assessment), an toàn người lao động (GRASP) và quản lý hệ thống QMS cho nhóm hộ (Option 2).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `agr-globalgap-export-readiness` để thực hiện: Hoàn thiện tiêu chuẩn GlobalG.A.P phục vụ xuất khẩu nông sản."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Hoàn thiện tiêu chuẩn GlobalG.A.P phục vụ xuất khẩu nông sản."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Hoàn thiện tiêu chuẩn GlobalG.A.P phục vụ xuất khẩu nông sản."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Tiêu chuẩn GlobalG.A.P Integrated Farm Assurance (IFA) v6 cho Trồng trọt (Fruit and Vegetables) - phiên bản Smart và GFS.
- Quy định về mức dư lượng tối đa thuốc BVTV (MRL) của thị trường đích (EU MRL database, USDA/EPA, Nhật Bản Positive List).
- Phụ lục đánh giá thực hành xã hội GRASP (GlobalG.A.P Risk Assessment on Social Practice) và các quy định về lao động, an toàn vệ sinh lao động tại Việt Nam.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin trang trại & GGN** | Diện tích, bản đồ GPS từng lô, số lượng lao động, mô hình đăng ký (Option 1 - đơn lẻ hoặc Option 2 - nhóm hộ) và thị trường xuất khẩu mục tiêu. |
| **Hồ sơ MRL & bảo vệ thực vật** | Danh mục hoạt chất thuốc BVTV đang dùng, lịch phun và kế hoạch lấy mẫu test đa dư lượng (Multi-residue analysis). |
| **Tài liệu đánh giá rủi ro** | Các bản đánh giá rủi ro hiện có về đất, nước, phân hữu cơ ủ hoai, sức khỏe an toàn lao động và vệ sinh sau thu hoạch. |
| **Hồ sơ nhân sự & đào tạo** | Hợp đồng lao động, bảng chấm công, hồ sơ tập huấn sử dụng thuốc, sơ cấp cứu và trang bị bảo hộ lao động (PPE). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin trang trại & GGN": "<Diện tích, bản đồ GPS từng lô, số lượng lao động>",
  "Hồ sơ MRL & bảo vệ thực vật": "<Danh mục hoạt chất thuốc BVTV đang dùng, lịch ph>",
  "Tài liệu đánh giá rủi ro": "<Các bản đánh giá rủi ro hiện có về đất, nước, ph>",
  "Hồ sơ nhân sự & đào tạo": "<Hợp đồng lao động, bảng chấm công, hồ sơ tập huấ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định cấu trúc đăng ký (Option 1 vs Option 2) và phiên bản IFA v6
  - Lựa chọn hình thức chứng nhận phù hợp: Option 1 (một pháp nhân sở hữu trang trại) hoặc Option 2 (nhóm nông dân có Hệ thống quản lý chất lượng QMS chung).
  - Xác định áp dụng phiên bản IFA v6 Smart hay IFA v6 GFS (được GFSI công nhận nếu chuỗi siêu thị EU/Mỹ yêu cầu bắt buộc).

### Bước 2: Thiết lập bộ Đánh giá rủi ro (Risk Assessments) theo yêu cầu GlobalG.A.P
  - Soạn thảo đầy đủ các bản đánh giá rủi ro bắt buộc: rủi ro đất đai, nguồn nước tưới, phân bón hữu cơ tự ủ, ô nhiễm chéo tại nhà đóng gói, và sức khỏe an toàn vệ sinh cho công nhân.
  - Thiết lập kế hoạch kiểm soát đa dư lượng (Residue Monitoring System) đối chiếu trực tiếp với ngưỡng MRL của thị trường xuất khẩu chứ không chỉ theo ngưỡng Việt Nam.

### Bước 3: Chuẩn hóa hạ tầng trang trại, nhà đóng gói và bảo vệ môi trường
  - Kiểm tra thiết bị hiệu chuẩn cân, máy đo pH/EC, bình phun thuốc (có tem hiệu chuẩn định kỳ hàng năm).
  - Hoàn thiện khu vực rửa tay, nhà vệ sinh di động/cố định đủ tiêu chuẩn trong bán kính quy định, tủ thuốc y tế, bảng cảnh báo bằng hình ảnh (pictogram) cho công nhân.

### Bước 4: Triển khai QMS, đánh giá nội bộ và truy xuất nguồn gốc Mass Balance
  - Thực hiện kiểm tra chéo Mass Balance (cân bằng khối lượng): tổng sản lượng bán ra mang nhãn GlobalG.A.P không được vượt quá sản lượng thực tế thu hoạch từ diện tích được chứng nhận.
  - Tổ chức đánh giá nội bộ toàn diện (Internal Self-Assessment) bằng checklist chính thức của GlobalG.A.P và xử lý triệt để các điểm Major Must.

### Bước 5: Đánh giá bởi Tổ chức chứng nhận (CB) và quản lý mã số GGN
  - Làm việc với Tổ chức chứng nhận được GlobalG.A.P phê duyệt, thực hiện đánh giá công bố (Announced) và chuẩn bị cho đợt đánh giá đột xuất (Unannounced) sau đó.
  - Nhận mã số GGN (13 chữ số), cập nhật dữ liệu lên cổng GlobalG.A.P IT system và duy trì gia hạn chứng chỉ hàng năm.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc tuân thủ GlobalG.A.P: 100% các nguyên tắc Major Must (Bắt buộc chính) phải đạt; tối thiểu 95% các nguyên tắc Minor Must (Bắt buộc phụ) phải đạt; Recommendations (Khuyến nghị) không tính trượt.
- Kiểm soát MRL xuất khẩu: Hoạt chất được phép tại Việt Nam nhưng bị cấm hoặc có ngưỡng MRL cực thấp (0.01 ppm) tại EU/Nhật thì tuyệt đối không được sử dụng cho lô hàng xuất khẩu.
- Cân bằng khối lượng (Mass Balance): Sản lượng xuất bán GlobalG.A.P <= Sản lượng thu hoạch thực tế từ các lô đạt chuẩn (có tính tỷ lệ hao hụt sơ chế).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chỉ kiểm tra tiêu chuẩn dư lượng theo quy định Việt Nam mà quên tra cứu ngưỡng MRL của EU/Mỹ/Nhật dẫn đến container bị trả về hoặc tiêu hủy tại cảng.
- [!] Thiếu hồ sơ hiệu chuẩn thiết bị đo, cân và bình phun thuốc BVTV hoặc thiếu bằng chứng đào tạo an toàn lao động có chữ ký công nhân.
- [!] Trộn lẫn nông sản từ vườn đạt GlobalG.A.P với vườn ngoài chứng nhận trong cùng một lô đóng gói mà không có hệ thống phân tách vật lý và mã lô rõ ràng.

### Checklist đầu ra bắt buộc
- [ ] Bộ hồ sơ Đánh giá rủi ro (Risk Assessments) chuẩn GlobalG.A.P IFA v6
- [ ] Bảng kiểm tự đánh giá (Self-Assessment Checklist) phân loại Major Must và Minor Must
- [ ] Kế hoạch kiểm soát dư lượng (MRL) và biểu mẫu cân bằng khối lượng (Mass Balance)
- [ ] Danh mục chuẩn bị hiện trường nhà đóng gói, kho hóa chất và hồ sơ lao động GRASP

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/agr-globalgap-export-readiness.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\agr-globalgap-export-readiness` (Windows) hoặc `~/.gemini/config/plugins/agr-globalgap-export-readiness` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/agr-globalgap-export-readiness/` vào `.agents/skills/agr-globalgap-export-readiness` hoặc `.claude/skills/agr-globalgap-export-readiness`.

### Cấu trúc tệp trong Repository
```text
agr-globalgap-export-readiness/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/agr-globalgap-export-readiness/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
