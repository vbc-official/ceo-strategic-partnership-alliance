#!/usr/bin/env python3
"""Python runner and input validator for ceo-strategic-partnership-alliance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "496",
  "slug": "ceo-strategic-partnership-alliance",
  "title": "Thiết kế cấu trúc hợp tác chiến lược và liên minh cùng có lợi",
  "description": "Xây dựng mô hình hợp tác chiến lược (Strategic Partnership / Joint Venture / Co-marketing / Distribution Alliance) với đối tác lớn hoặc bổ trợ: từ định giá giá trị trao đổi, thiết kế cơ chế chia sẻ lợi ích công bằng đến điều khoản bảo vệ dữ liệu và thoát hiểm (Exit).",
  "category": "Chiến lược CEO, Quản trị & Khởi nghiệp",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Mục tiêu hợp tác & Giá trị đóng góp mỗi bên",
      "detail": "Mỗi bên mang lại tài sản gì (khách hàng, công nghệ, thương hiệu, vốn, giấy phép, kênh bán)."
    },
    {
      "field": "Thông tin & Vị thế đối tác",
      "detail": "Quy mô đối tác, văn hóa ra quyết định và người bảo trợ nội bộ (Executive Sponsor) bên phía đối tác."
    },
    {
      "field": "Mô hình kinh tế dự kiến",
      "detail": "Cơ chế chia sẻ doanh thu (Revenue Share), hoa hồng giới thiệu (Referral Fee) hay góp vốn liên doanh."
    },
    {
      "field": "Rủi ro lộ bí mật & Tranh chấp khách hàng",
      "detail": "Khả năng đối tác sao chép sản phẩm hoặc giành quyền sở hữu khách hàng sau khi hợp tác."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thẩm định độ tương thích chiến lược và Giá trị trao đổi (Value Exchange)",
      "actions": [
        "Xác định rõ: Tại sao đối tác cần mình? Tại sao mình cần đối tác? Cán cân lợi ích có thực sự cân bằng lâu dài không.",
        "Kiểm tra lịch sử hợp tác của đối tác với các đơn vị khác để tránh rơi vào bẫy 'cá lớn nuốt cá bé' hoặc bị dùng làm quân xanh."
      ]
    },
    {
      "stepTitle": "Lựa chọn cấu trúc hợp tác phù hợp mức độ gắn kết",
      "actions": [
        "Chọn 1 trong 4 cấp độ: (1) Liên kết giới thiệu/Co-marketing (rủi ro thấp), (2) Đại lý/Phân phối độc quyền có điều kiện KPI, (3) Hợp đồng hợp tác kinh doanh (BCC - không lập pháp nhân mới), (4) Liên doanh lập pháp nhân mới (JV).",
        "Luôn ưu tiên chạy thử nghiệm (Pilot) 60-90 ngày ở cấp độ nhẹ trước khi ký cam kết độc quyền hoặc góp vốn JV."
      ]
    },
    {
      "stepTitle": "Thiết kế Cơ chế chia sẻ lợi ích và Quyền sở hữu khách hàng",
      "actions": [
        "Chốt công thức chia sẻ doanh thu/lợi nhuận minh bạch dựa trên dữ liệu đối soát tự động, tránh tranh cãi chi phí đầu vào.",
        "Quy định rạch ròi quyền sở hữu dữ liệu khách hàng, quyền tiếp xúc khách hàng và chính sách không lôi kéo nhân sự/khách hàng của nhau."
      ]
    },
    {
      "stepTitle": "Cài đặt Điều khoản Bảo vệ, KPI tối thiểu và Lối thoát (Exit Clause)",
      "actions": [
        "Nếu có yếu tố độc quyền (Exclusivity), bắt buộc gắn kèm điều kiện doanh số tối thiểu (Minimum Guarantee) theo quý; không đạt sẽ tự động hủy quyền độc quyền.",
        "Quy định rõ cơ chế chấm dứt hợp đồng sớm, xử lý khách hàng đang dở dang và phân chia tài sản trí tuệ phát sinh chung."
      ]
    },
    {
      "stepTitle": "Thiết lập Ban điều phối chung và Nhịp kiểm tra thực thi",
      "actions": [
        "Chỉ định 01 Partnership Manager của mỗi bên làm đầu mối vận hành hàng tuần, tránh tình trạng hai CEO ký xong rồi bỏ mặc cấp dưới tự bơi.",
        "Đặt mục tiêu doanh thu/lead cụ thể cho 30-60-90 ngày đầu sau ký kết."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc Độc quyền có điều kiện: Không bao giờ trao quyền độc quyền miễn phí; Độc quyền = Cam kết sản lượng/doanh số tối thiểu + Thời hạn xem xét lại.",
    "Quy tắc Pilot trước - Cam kết sau: Mọi liên minh lớn đều nên bắt đầu bằng 01 dự án Pilot có giới hạn phạm vi trong <= 90 ngày.",
    "Tỷ lệ phân chia giá trị phải phản ánh đúng chi phí bán hàng (CAC) và rủi ro vận hành mà mỗi bên gánh chịu."
  ],
  "pitfalls": [
    "Ký MOU hình thức chụp ảnh truyền thông nhưng không có điều khoản ràng buộc thương mại và không có đầu mối triển khai.",
    "Trao quyền phân phối độc quyền toàn quốc trong 2-3 năm mà không có KPI tối thiểu, dẫn đến bị đối tác 'đóng băng' thị trường.",
    "Không quy định rõ quyền sở hữu SHTT và dữ liệu khách hàng khi kết thúc hợp tác."
  ],
  "checklist": [
    "Bảng phân tích Giá trị trao đổi (Value Exchange Canvas) và Thẩm định đối tác.",
    "Khung điều khoản hợp tác (Partnership Term Sheet) gồm KPI, Chia sẻ doanh thu, SHTT và Exit.",
    "Kế hoạch triển khai Pilot 90 ngày kèm đầu mối điều phối hai bên.",
    "Checklist các điều khoản bảo vệ trước khi chuyển luật sư soạn Hợp đồng chính thức."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
