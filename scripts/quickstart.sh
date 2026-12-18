#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="496"
SKILL_SLUG="ceo-strategic-partnership-alliance"
REPO_URL="https://github.com/vbc-official/ceo-strategic-partnership-alliance.git"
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
  printf '  - %s: %s\n' "Mục tiêu hợp tác & Giá trị đóng góp mỗi bên" "Mỗi bên mang lại tài sản gì (khách hàng, công nghệ, thương hiệu, vốn, giấy phép, kênh bán)."
  printf '  - %s: %s\n' "Thông tin & Vị thế đối tác" "Quy mô đối tác, văn hóa ra quyết định và người bảo trợ nội bộ (Executive Sponsor) bên phía đối tác."
  printf '  - %s: %s\n' "Mô hình kinh tế dự kiến" "Cơ chế chia sẻ doanh thu (Revenue Share), hoa hồng giới thiệu (Referral Fee) hay góp vốn liên doanh."
  printf '  - %s: %s\n' "Rủi ro lộ bí mật & Tranh chấp khách hàng" "Khả năng đối tác sao chép sản phẩm hoặc giành quyền sở hữu khách hàng sau khi hợp tác."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng phân tích Giá trị trao đổi (Value Exchange Canvas) và Thẩm định đối tác."
  printf '%s\n' "2. [ ] Khung điều khoản hợp tác (Partnership Term Sheet) gồm KPI, Chia sẻ doanh thu, SHTT và Exit."
  printf '%s\n' "3. [ ] Kế hoạch triển khai Pilot 90 ngày kèm đầu mối điều phối hai bên."
  printf '%s\n' "4. [ ] Checklist các điều khoản bảo vệ trước khi chuyển luật sư soạn Hợp đồng chính thức."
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
