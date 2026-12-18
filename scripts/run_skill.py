#!/usr/bin/env python3
"""Python runner and input validator for str-agency-consulting-profitability."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "388",
  "slug": "str-agency-consulting-profitability",
  "title": "Agency Utilization, Retainer Margin, and Project Profitability Tracking",
  "description": "Tracks delivery utilization, effective hourly rates, retainer gross margins, and scope creep across client accounts so service businesses scale profit rather than busyness.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Staff Cost & Capacity",
      "detail": "Loaded hourly/monthly cost of delivery staff (salary + benefits) and available work hours."
    },
    {
      "field": "Time Logs by Client",
      "detail": "Weekly hours logged per client/project, separated into billable delivery vs internal admin."
    },
    {
      "field": "Client Revenue & Pass-Throughs",
      "detail": "Monthly retainer or project fees excluding pass-through ad spend or third-party media."
    },
    {
      "field": "Contractor & Tool Costs",
      "detail": "Direct freelance labor and client-specific software licenses."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Compute Loaded Hourly Cost per Role",
      "actions": [
        "Calculate each employee's annual loaded cost (salary + payroll taxes + benefits) and divide by net annual working hours (typically ~1,840-1,920).",
        "Assign a standard internal cost rate to every delivery team member."
      ]
    },
    {
      "stepTitle": "Measure Billable Utilization Rate",
      "actions": [
        "Calculate Utilization % = Billable Client Hours / Total Available Hours per role (target 75-85% for delivery, 40-50% for leads).",
        "Flag bench capacity or chronic over-utilization (> 95%) that leads to burnout and quality drops."
      ]
    },
    {
      "stepTitle": "Calculate Client Gross Margin and EHR",
      "actions": [
        "Compute Client Delivery Cost = Sum(Staff Hours * Loaded Cost Rate) + Direct Contractors.",
        "Compute Client Gross Margin % = (Client Fee Revenue - Delivery Cost) / Client Fee Revenue, and EHR = Client Fee / Total Hours Worked."
      ]
    },
    {
      "stepTitle": "Identify Scope Creep and Margin Drains",
      "actions": [
        "Rank all clients by Gross Margin % and EHR to isolate accounts below the 50% margin floor.",
        "Trace low-EHR accounts to root causes: excessive revisions, unbilled meetings, or junior staffing inefficiency."
      ]
    },
    {
      "stepTitle": "Execute Repricing or Scope Reset",
      "actions": [
        "Prepare renewal rate increases, strict change-order rules, or offboarding plans for bottom-quartile accounts.",
        "Set capacity hiring triggers when weighted pipeline + active utilization exceeds 80% for 6+ weeks."
      ]
    }
  ],
  "rules": [
    "Utilization Rate = Client Delivery Hours / Total Available Working Hours.",
    "Effective Hourly Rate (EHR) = Net Fee Revenue / Total Hours Spent on Account.",
    "Delivery Gross Margin % = (Net Fee Revenue - Direct Labor & Contractor Cost) / Net Fee Revenue (target >= 55%)."
  ],
  "pitfalls": [
    "Counting pass-through media spend or software reselling as agency revenue, artificially inflating revenue per employee.",
    "Failing to log hours on fixed-fee retainers, making it impossible to know which clients are subsidizing others.",
    "Hiring full-time staff before confirming recurring utilization above 80%."
  ],
  "checklist": [
    "Role-level loaded hourly cost and utilization dashboard",
    "Client-by-client Gross Margin % and Effective Hourly Rate (EHR) ranking",
    "Scope-creep root cause and repricing action plan",
    "Capacity-based hiring trigger model"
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
