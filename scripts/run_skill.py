#!/usr/bin/env python3
"""Python runner and input validator for agr-globalgap-export-readiness."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "378",
  "slug": "agr-globalgap-export-readiness",
  "title": "Hoàn thiện tiêu chuẩn GlobalG.A.P phục vụ xuất khẩu nông sản",
  "description": "Hướng dẫn rà soát, nâng cấp hệ thống quản lý trang trại theo tiêu chuẩn GlobalG.A.P IFA v6 (Smart/GFS) nhằm đáp ứng yêu cầu khắt khe của các nhà nhập khẩu châu Âu, Mỹ, Nhật Bản và chuỗi bán lẻ quốc tế.",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin trang trại & GGN",
      "detail": "Diện tích, bản đồ GPS từng lô, số lượng lao động, mô hình đăng ký (Option 1 - đơn lẻ hoặc Option 2 - nhóm hộ) và thị trường xuất khẩu mục tiêu."
    },
    {
      "field": "Hồ sơ MRL & bảo vệ thực vật",
      "detail": "Danh mục hoạt chất thuốc BVTV đang dùng, lịch phun và kế hoạch lấy mẫu test đa dư lượng (Multi-residue analysis)."
    },
    {
      "field": "Tài liệu đánh giá rủi ro",
      "detail": "Các bản đánh giá rủi ro hiện có về đất, nước, phân hữu cơ ủ hoai, sức khỏe an toàn lao động và vệ sinh sau thu hoạch."
    },
    {
      "field": "Hồ sơ nhân sự & đào tạo",
      "detail": "Hợp đồng lao động, bảng chấm công, hồ sơ tập huấn sử dụng thuốc, sơ cấp cứu và trang bị bảo hộ lao động (PPE)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định cấu trúc đăng ký (Option 1 vs Option 2) và phiên bản IFA v6",
      "actions": [
        "Lựa chọn hình thức chứng nhận phù hợp: Option 1 (một pháp nhân sở hữu trang trại) hoặc Option 2 (nhóm nông dân có Hệ thống quản lý chất lượng QMS chung).",
        "Xác định áp dụng phiên bản IFA v6 Smart hay IFA v6 GFS (được GFSI công nhận nếu chuỗi siêu thị EU/Mỹ yêu cầu bắt buộc)."
      ]
    },
    {
      "stepTitle": "Thiết lập bộ Đánh giá rủi ro (Risk Assessments) theo yêu cầu GlobalG.A.P",
      "actions": [
        "Soạn thảo đầy đủ các bản đánh giá rủi ro bắt buộc: rủi ro đất đai, nguồn nước tưới, phân bón hữu cơ tự ủ, ô nhiễm chéo tại nhà đóng gói, và sức khỏe an toàn vệ sinh cho công nhân.",
        "Thiết lập kế hoạch kiểm soát đa dư lượng (Residue Monitoring System) đối chiếu trực tiếp với ngưỡng MRL của thị trường xuất khẩu chứ không chỉ theo ngưỡng Việt Nam."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa hạ tầng trang trại, nhà đóng gói và bảo vệ môi trường",
      "actions": [
        "Kiểm tra thiết bị hiệu chuẩn cân, máy đo pH/EC, bình phun thuốc (có tem hiệu chuẩn định kỳ hàng năm).",
        "Hoàn thiện khu vực rửa tay, nhà vệ sinh di động/cố định đủ tiêu chuẩn trong bán kính quy định, tủ thuốc y tế, bảng cảnh báo bằng hình ảnh (pictogram) cho công nhân."
      ]
    },
    {
      "stepTitle": "Triển khai QMS, đánh giá nội bộ và truy xuất nguồn gốc Mass Balance",
      "actions": [
        "Thực hiện kiểm tra chéo Mass Balance (cân bằng khối lượng): tổng sản lượng bán ra mang nhãn GlobalG.A.P không được vượt quá sản lượng thực tế thu hoạch từ diện tích được chứng nhận.",
        "Tổ chức đánh giá nội bộ toàn diện (Internal Self-Assessment) bằng checklist chính thức của GlobalG.A.P và xử lý triệt để các điểm Major Must."
      ]
    },
    {
      "stepTitle": "Đánh giá bởi Tổ chức chứng nhận (CB) và quản lý mã số GGN",
      "actions": [
        "Làm việc với Tổ chức chứng nhận được GlobalG.A.P phê duyệt, thực hiện đánh giá công bố (Announced) và chuẩn bị cho đợt đánh giá đột xuất (Unannounced) sau đó.",
        "Nhận mã số GGN (13 chữ số), cập nhật dữ liệu lên cổng GlobalG.A.P IT system và duy trì gia hạn chứng chỉ hàng năm."
      ]
    }
  ],
  "rules": [
    "Quy tắc tuân thủ GlobalG.A.P: 100% các nguyên tắc Major Must (Bắt buộc chính) phải đạt; tối thiểu 95% các nguyên tắc Minor Must (Bắt buộc phụ) phải đạt; Recommendations (Khuyến nghị) không tính trượt.",
    "Kiểm soát MRL xuất khẩu: Hoạt chất được phép tại Việt Nam nhưng bị cấm hoặc có ngưỡng MRL cực thấp (0.01 ppm) tại EU/Nhật thì tuyệt đối không được sử dụng cho lô hàng xuất khẩu.",
    "Cân bằng khối lượng (Mass Balance): Sản lượng xuất bán GlobalG.A.P <= Sản lượng thu hoạch thực tế từ các lô đạt chuẩn (có tính tỷ lệ hao hụt sơ chế)."
  ],
  "pitfalls": [
    "Chỉ kiểm tra tiêu chuẩn dư lượng theo quy định Việt Nam mà quên tra cứu ngưỡng MRL của EU/Mỹ/Nhật dẫn đến container bị trả về hoặc tiêu hủy tại cảng.",
    "Thiếu hồ sơ hiệu chuẩn thiết bị đo, cân và bình phun thuốc BVTV hoặc thiếu bằng chứng đào tạo an toàn lao động có chữ ký công nhân.",
    "Trộn lẫn nông sản từ vườn đạt GlobalG.A.P với vườn ngoài chứng nhận trong cùng một lô đóng gói mà không có hệ thống phân tách vật lý và mã lô rõ ràng."
  ],
  "checklist": [
    "Bộ hồ sơ Đánh giá rủi ro (Risk Assessments) chuẩn GlobalG.A.P IFA v6",
    "Bảng kiểm tự đánh giá (Self-Assessment Checklist) phân loại Major Must và Minor Must",
    "Kế hoạch kiểm soát dư lượng (MRL) và biểu mẫu cân bằng khối lượng (Mass Balance)",
    "Danh mục chuẩn bị hiện trường nhà đóng gói, kho hóa chất và hồ sơ lao động GRASP"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
