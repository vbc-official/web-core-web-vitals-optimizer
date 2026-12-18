#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
