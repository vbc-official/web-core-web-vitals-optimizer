#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="006"
SKILL_SLUG="web-core-web-vitals-optimizer"
REPO_URL="https://github.com/vbc-official/web-core-web-vitals-optimizer.git"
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
  printf '  - %s: %s\n' "Target URLs & Device Profile" "Key page templates (home, PDP, dashboard) and mobile vs. desktop field metrics."
  printf '  - %s: %s\n' "Current Vitals Baseline" "Existing LCP, INP, CLS, and TTFB values from CrUX, PageSpeed Insights, or RUM."
  printf '  - %s: %s\n' "Framework & Asset Pipeline" "Image component/CDN capabilities (AVIF/WebP, `srcset`), font setup, and third-party scripts."
  printf '  - %s: %s\n' "Interactive Hotspots" "Specific user interactions (filters, menus, inputs) exhibiting noticeable input delay or frame drops."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Before/after breakdown of LCP sub-parts, INP long tasks, and CLS shift sources."
  printf '%s\n' "2. [ ] Optimized LCP image markup (`fetchpriority='high'`, responsive `srcset`, eager loading)."
  printf '%s\n' "3. [ ] Dimension-locked media/skeleton containers and font metric overrides."
  printf '%s\n' "4. [ ] Yielded/deferred heavy event handlers and verified Lighthouse/DevTools trace improvements."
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
