#!/usr/bin/env python3
"""Python runner and input validator for web-core-web-vitals-optimizer."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "006",
  "slug": "web-core-web-vitals-optimizer",
  "title": "Core Web Vitals Optimization for LCP, INP, and CLS",
  "description": "Diagnoses and optimizes Largest Contentful Paint (LCP), Interaction to Next Paint (INP), and Cumulative Layout Shift (CLS) using field/lab telemetry, critical rendering path tuning, and main-thread scheduling.",
  "category": "Frontend & Web Engineering",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target URLs & Device Profile",
      "detail": "Key page templates (home, PDP, dashboard) and mobile vs. desktop field metrics."
    },
    {
      "field": "Current Vitals Baseline",
      "detail": "Existing LCP, INP, CLS, and TTFB values from CrUX, PageSpeed Insights, or RUM."
    },
    {
      "field": "Framework & Asset Pipeline",
      "detail": "Image component/CDN capabilities (AVIF/WebP, `srcset`), font setup, and third-party scripts."
    },
    {
      "field": "Interactive Hotspots",
      "detail": "Specific user interactions (filters, menus, inputs) exhibiting noticeable input delay or frame drops."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Measure and Decompose Sub-Parts",
      "actions": [
        "Break LCP into its four sub-parts: TTFB, resource load delay, resource load duration, and element render delay.",
        "Record a Chrome DevTools Performance trace with CPU 4x slowdown to identify Long Tasks (> 50ms) and Layout Shift entries."
      ]
    },
    {
      "stepTitle": "Accelerate LCP Element Discovery and Delivery",
      "actions": [
        "Add `fetchpriority='high'` and remove `loading='lazy'` on the LCP `<img>` element; preload hero assets if discovered late via CSS.",
        "Serve responsive `srcset` in AVIF/WebP formats sized to the rendered viewport and eliminate render-blocking CSS/JS."
      ]
    },
    {
      "stepTitle": "Eliminate Cumulative Layout Shift (CLS)",
      "actions": [
        "Set explicit `width` and `height` attributes or CSS `aspect-ratio` containers on all images, videos, embeds, and skeletons.",
        "Use `font-display: swap` paired with `size-adjust` / fallback font metrics, and animate only `transform` and `opacity`."
      ]
    },
    {
      "stepTitle": "Reduce INP Main-Thread Blocking",
      "actions": [
        "Split heavy synchronous handlers by yielding to the main thread (`scheduler.yield()` with `setTimeout` fallback) after updating critical visual feedback.",
        "Defer third-party analytics/chat widgets, virtualize large DOM lists, and debounce expensive non-visual computations."
      ]
    },
    {
      "stepTitle": "Verify Lab and RUM Regressions",
      "actions": [
        "Re-run Lighthouse and Chrome Performance traces across mobile and desktop throttling profiles.",
        "Deploy `web-vitals` attribution logging to confirm p75 LCP, INP, and CLS improvements in production."
      ]
    }
  ],
  "rules": [
    "Target p75 Thresholds: LCP <= 2.5s, INP <= 200ms, CLS <= 0.10, TTFB <= 0.8s.",
    "Long Task Budget: keep synchronous event-handler execution under 50ms so total INP (input delay + processing + presentation) stays under 200ms.",
    "Never Lazy-Load Above the Fold: any image visible in the initial 100vh viewport must load eagerly."
  ],
  "pitfalls": [
    "Adding `loading='lazy'` globally to all `<Image>` components, severely degrading LCP on hero banners.",
    "Preloading too many fonts or scripts, which starves the LCP image of early network bandwidth.",
    "Fixing CLS by hiding content with `opacity: 0` or rendering empty divs that later expand without reserved height."
  ],
  "checklist": [
    "Before/after breakdown of LCP sub-parts, INP long tasks, and CLS shift sources.",
    "Optimized LCP image markup (`fetchpriority='high'`, responsive `srcset`, eager loading).",
    "Dimension-locked media/skeleton containers and font metric overrides.",
    "Yielded/deferred heavy event handlers and verified Lighthouse/DevTools trace improvements."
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
