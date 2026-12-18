---
name: str-agency-consulting-profitability
description: >-
  Use when: Diagnosing why an agency or consultancy has full capacity but thin or negative operating profit. Tracks delivery utilization, effective hourly rates, retainer gross margins, and scope creep across client accounts so service businesses scale profit rather than busyness. Produces: Role-level loaded hourly cost and utilization dashboard. | Kích hoạt khi cần: Theo dõi hiệu suất sử dụng nhân sự, biên lợi nhuận Retainer và dự án Agency - Giám sát tỷ lệ giờ tính phí, đơn giá giờ thực tế, biên lợi nhuận gộp gói retainer và tình trạng phình phạm vi để doanh nghiệp dịch vụ tăng trưởng lợi nhuận thực thay vì chỉ tăng việc..
---

# Agency Utilization, Retainer Margin, and Project Profitability Tracking (Theo dõi hiệu suất sử dụng nhân sự, biên lợi nhuận Retainer và dự án Agency)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-agency-consulting-profitability`
> **VI Summary:** Giám sát tỷ lệ giờ tính phí, đơn giá giờ thực tế, biên lợi nhuận gộp gói retainer và tình trạng phình phạm vi để doanh nghiệp dịch vụ tăng trưởng lợi nhuận thực thay vì chỉ tăng việc.

## 1. When to Use / Khi nào kích hoạt
- Diagnosing why an agency or consultancy has full capacity but thin or negative operating profit.
- Pricing new fixed-fee projects, monthly retainers, or hiring additional delivery staff.
- Running monthly client profitability reviews to prune or repricing underperforming accounts.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Track actual hours (billable and non-billable) against every fixed-fee project and retainer to expose hidden margin erosion.
- Target 50-60%+ delivery gross margin after direct labor and contractor costs to comfortably cover overhead and profit.
- Measure Effective Hourly Rate (EHR) across all retainers to spot scope creep early.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Staff Cost & Capacity** | Loaded hourly/monthly cost of delivery staff (salary + benefits) and available work hours. |
| **Time Logs by Client** | Weekly hours logged per client/project, separated into billable delivery vs internal admin. |
| **Client Revenue & Pass-Throughs** | Monthly retainer or project fees excluding pass-through ad spend or third-party media. |
| **Contractor & Tool Costs** | Direct freelance labor and client-specific software licenses. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Utilization Rate = Client Delivery Hours / Total Available Working Hours.
- Effective Hourly Rate (EHR) = Net Fee Revenue / Total Hours Spent on Account.
- Delivery Gross Margin % = (Net Fee Revenue - Direct Labor & Contractor Cost) / Net Fee Revenue (target >= 55%).

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Counting pass-through media spend or software reselling as agency revenue, artificially inflating revenue per employee.
- [!] Failing to log hours on fixed-fee retainers, making it impossible to know which clients are subsidizing others.
- [!] Hiring full-time staff before confirming recurring utilization above 80%.

### Verification Checklist
- [ ] Role-level loaded hourly cost and utilization dashboard
- [ ] Client-by-client Gross Margin % and Effective Hourly Rate (EHR) ranking
- [ ] Scope-creep root cause and repricing action plan
- [ ] Capacity-based hiring trigger model
