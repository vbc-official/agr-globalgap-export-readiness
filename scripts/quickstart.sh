#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="378"
SKILL_SLUG="agr-globalgap-export-readiness"
REPO_URL="https://github.com/vbc-official/agr-globalgap-export-readiness.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin trang trại & GGN" "Diện tích, bản đồ GPS từng lô, số lượng lao động, mô hình đăng ký (Option 1 - đơn lẻ hoặc Option 2 - nhóm hộ) và thị trường xuất khẩu mục tiêu."
  printf '  - %s: %s\n' "Hồ sơ MRL & bảo vệ thực vật" "Danh mục hoạt chất thuốc BVTV đang dùng, lịch phun và kế hoạch lấy mẫu test đa dư lượng (Multi-residue analysis)."
  printf '  - %s: %s\n' "Tài liệu đánh giá rủi ro" "Các bản đánh giá rủi ro hiện có về đất, nước, phân hữu cơ ủ hoai, sức khỏe an toàn lao động và vệ sinh sau thu hoạch."
  printf '  - %s: %s\n' "Hồ sơ nhân sự & đào tạo" "Hợp đồng lao động, bảng chấm công, hồ sơ tập huấn sử dụng thuốc, sơ cấp cứu và trang bị bảo hộ lao động (PPE)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ hồ sơ Đánh giá rủi ro (Risk Assessments) chuẩn GlobalG.A.P IFA v6"
  printf '%s\n' "2. [ ] Bảng kiểm tự đánh giá (Self-Assessment Checklist) phân loại Major Must và Minor Must"
  printf '%s\n' "3. [ ] Kế hoạch kiểm soát dư lượng (MRL) và biểu mẫu cân bằng khối lượng (Mass Balance)"
  printf '%s\n' "4. [ ] Danh mục chuẩn bị hiện trường nhà đóng gói, kho hóa chất và hồ sơ lao động GRASP"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
