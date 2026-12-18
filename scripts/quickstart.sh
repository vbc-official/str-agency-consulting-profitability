#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="388"
SKILL_SLUG="str-agency-consulting-profitability"
REPO_URL="https://github.com/vbc-official/str-agency-consulting-profitability.git"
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
  printf '  - %s: %s\n' "Staff Cost & Capacity" "Loaded hourly/monthly cost of delivery staff (salary + benefits) and available work hours."
  printf '  - %s: %s\n' "Time Logs by Client" "Weekly hours logged per client/project, separated into billable delivery vs internal admin."
  printf '  - %s: %s\n' "Client Revenue & Pass-Throughs" "Monthly retainer or project fees excluding pass-through ad spend or third-party media."
  printf '  - %s: %s\n' "Contractor & Tool Costs" "Direct freelance labor and client-specific software licenses."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Role-level loaded hourly cost and utilization dashboard"
  printf '%s\n' "2. [ ] Client-by-client Gross Margin % and Effective Hourly Rate (EHR) ranking"
  printf '%s\n' "3. [ ] Scope-creep root cause and repricing action plan"
  printf '%s\n' "4. [ ] Capacity-based hiring trigger model"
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
