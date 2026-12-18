# Agency Utilization, Retainer Margin, and Project Profitability Tracking (Theo dõi hiệu suất sử dụng nhân sự, biên lợi nhuận Retainer và dự án Agency)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-agency-consulting-profitability` | **License:** MIT

- **EN:** Tracks delivery utilization, effective hourly rates, retainer gross margins, and scope creep across client accounts so service businesses scale profit rather than busyness.
- **VI:** **Theo dõi hiệu suất sử dụng nhân sự, biên lợi nhuận Retainer và dự án Agency** - Giám sát tỷ lệ giờ tính phí, đơn giá giờ thực tế, biên lợi nhuận gộp gói retainer và tình trạng phình phạm vi để doanh nghiệp dịch vụ tăng trưởng lợi nhuận thực thay vì chỉ tăng việc.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Agency Utilization, Retainer Margin, and Project Profitability Tracking** (**Theo dõi hiệu suất sử dụng nhân sự, biên lợi nhuận Retainer và dự án Agency**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Diagnosing why an agency or consultancy has full capacity but thin or negative operating profit.
- Pricing new fixed-fee projects, monthly retainers, or hiring additional delivery staff.
- Running monthly client profitability reviews to prune or repricing underperforming accounts.

**Sample Prompts (EN / VI):**
- *"Use `str-agency-consulting-profitability` to execute Agency Utilization, Retainer Margin, and Project Profitability Tracking for my current project."*
- *"Áp dụng skill `str-agency-consulting-profitability` (Theo dõi hiệu suất sử dụng nhân sự, biên lợi nhuận Retainer và dự án Agency) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Agency Utilization, Retainer Margin, and Project Profitability Tracking."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Track actual hours (billable and non-billable) against every fixed-fee project and retainer to expose hidden margin erosion.
- Target 50-60%+ delivery gross margin after direct labor and contractor costs to comfortably cover overhead and profit.
- Measure Effective Hourly Rate (EHR) across all retainers to spot scope creep early.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Staff Cost & Capacity** | Loaded hourly/monthly cost of delivery staff (salary + benefits) and available work hours. |
| **Time Logs by Client** | Weekly hours logged per client/project, separated into billable delivery vs internal admin. |
| **Client Revenue & Pass-Throughs** | Monthly retainer or project fees excluding pass-through ad spend or third-party media. |
| **Contractor & Tool Costs** | Direct freelance labor and client-specific software licenses. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Staff Cost & Capacity": "<Loaded hourly/monthly cost of delivery staff (sa>",
  "Time Logs by Client": "<Weekly hours logged per client/project, separate>",
  "Client Revenue & Pass-Throughs": "<Monthly retainer or project fees excluding pass->",
  "Contractor & Tool Costs": "<Direct freelance labor and client-specific softw>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Compute Loaded Hourly Cost per Role
  - Calculate each employee's annual loaded cost (salary + payroll taxes + benefits) and divide by net annual working hours (typically ~1,840-1,920).
  - Assign a standard internal cost rate to every delivery team member.

### Step 2: Measure Billable Utilization Rate
  - Calculate Utilization % = Billable Client Hours / Total Available Hours per role (target 75-85% for delivery, 40-50% for leads).
  - Flag bench capacity or chronic over-utilization (> 95%) that leads to burnout and quality drops.

### Step 3: Calculate Client Gross Margin and EHR
  - Compute Client Delivery Cost = Sum(Staff Hours * Loaded Cost Rate) + Direct Contractors.
  - Compute Client Gross Margin % = (Client Fee Revenue - Delivery Cost) / Client Fee Revenue, and EHR = Client Fee / Total Hours Worked.

### Step 4: Identify Scope Creep and Margin Drains
  - Rank all clients by Gross Margin % and EHR to isolate accounts below the 50% margin floor.
  - Trace low-EHR accounts to root causes: excessive revisions, unbilled meetings, or junior staffing inefficiency.

### Step 5: Execute Repricing or Scope Reset
  - Prepare renewal rate increases, strict change-order rules, or offboarding plans for bottom-quartile accounts.
  - Set capacity hiring triggers when weighted pipeline + active utilization exceeds 80% for 6+ weeks.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Utilization Rate = Client Delivery Hours / Total Available Working Hours.
- Effective Hourly Rate (EHR) = Net Fee Revenue / Total Hours Spent on Account.
- Delivery Gross Margin % = (Net Fee Revenue - Direct Labor & Contractor Cost) / Net Fee Revenue (target >= 55%).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Counting pass-through media spend or software reselling as agency revenue, artificially inflating revenue per employee.
- [!] Failing to log hours on fixed-fee retainers, making it impossible to know which clients are subsidizing others.
- [!] Hiring full-time staff before confirming recurring utilization above 80%.

### Verification Checklist
- [ ] Role-level loaded hourly cost and utilization dashboard
- [ ] Client-by-client Gross Margin % and Effective Hourly Rate (EHR) ranking
- [ ] Scope-creep root cause and repricing action plan
- [ ] Capacity-based hiring trigger model

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-agency-consulting-profitability.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-agency-consulting-profitability` (Windows) or `~/.gemini/config/plugins/str-agency-consulting-profitability` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-agency-consulting-profitability/` into `.agents/skills/str-agency-consulting-profitability` or `.claude/skills/str-agency-consulting-profitability`.

### Repository Layout / Cấu trúc tệp
```text
str-agency-consulting-profitability/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-agency-consulting-profitability/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
