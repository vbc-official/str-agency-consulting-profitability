#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
