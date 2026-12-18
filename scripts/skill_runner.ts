import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
