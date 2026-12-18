# Core Web Vitals Optimization for LCP, INP, and CLS (Tối ưu Core Web Vitals cho chỉ số LCP, INP và CLS)

> **Category / Danh mục:** Frontend & Web Engineering | **Repository:** `vbc-official/web-core-web-vitals-optimizer` | **License:** MIT

- **EN:** Diagnoses and optimizes Largest Contentful Paint (LCP), Interaction to Next Paint (INP), and Cumulative Layout Shift (CLS) using field/lab telemetry, critical rendering path tuning, and main-thread scheduling.
- **VI:** **Tối ưu Core Web Vitals cho chỉ số LCP, INP và CLS** - Chẩn đoán và tối ưu Largest Contentful Paint (LCP), Interaction to Next Paint (INP) và Cumulative Layout Shift (CLS) qua telemetry thực tế, tối ưu critical rendering path và main-thread.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Core Web Vitals Optimization for LCP, INP, and CLS** (**Tối ưu Core Web Vitals cho chỉ số LCP, INP và CLS**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Improving Search Console or CrUX Core Web Vitals scores that fail 'Good' thresholds on mobile or desktop.
- Eliminating layout jumps caused by late-loading images, web fonts, ads, or dynamic banners.
- Reducing sluggish click, tap, or typing latency (high INP) caused by long JavaScript tasks on the main thread.
- Optimizing hero media delivery, font loading, and script execution order on landing and product pages.

**Sample Prompts (EN / VI):**
- *"Use `web-core-web-vitals-optimizer` to execute Core Web Vitals Optimization for LCP, INP, and CLS for my current project."*
- *"Áp dụng skill `web-core-web-vitals-optimizer` (Tối ưu Core Web Vitals cho chỉ số LCP, INP và CLS) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Core Web Vitals Optimization for LCP, INP, and CLS."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Optimize against real-user field data (CrUX / `web-vitals` RUM) first, using Lighthouse and Chrome Performance traces for root-cause diagnosis.
- LCP is dominated by resource discovery and network priority: never lazy-load the LCP image and always expose it in initial HTML.
- CLS is prevented by reserving explicit geometric dimensions (`width`/`height` or `aspect-ratio`) before async content arrives.
- INP requires breaking up main-thread tasks > 50ms and deferring non-urgent work until after the next paint.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target URLs & Device Profile** | Key page templates (home, PDP, dashboard) and mobile vs. desktop field metrics. |
| **Current Vitals Baseline** | Existing LCP, INP, CLS, and TTFB values from CrUX, PageSpeed Insights, or RUM. |
| **Framework & Asset Pipeline** | Image component/CDN capabilities (AVIF/WebP, `srcset`), font setup, and third-party scripts. |
| **Interactive Hotspots** | Specific user interactions (filters, menus, inputs) exhibiting noticeable input delay or frame drops. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target URLs & Device Profile": "<Key page templates (home, PDP, dashboard) and mo>",
  "Current Vitals Baseline": "<Existing LCP, INP, CLS, and TTFB values from CrU>",
  "Framework & Asset Pipeline": "<Image component/CDN capabilities (AVIF/WebP, `sr>",
  "Interactive Hotspots": "<Specific user interactions (filters, menus, inpu>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Measure and Decompose Sub-Parts
  - Break LCP into its four sub-parts: TTFB, resource load delay, resource load duration, and element render delay.
  - Record a Chrome DevTools Performance trace with CPU 4x slowdown to identify Long Tasks (> 50ms) and Layout Shift entries.

### Step 2: Accelerate LCP Element Discovery and Delivery
  - Add `fetchpriority='high'` and remove `loading='lazy'` on the LCP `<img>` element; preload hero assets if discovered late via CSS.
  - Serve responsive `srcset` in AVIF/WebP formats sized to the rendered viewport and eliminate render-blocking CSS/JS.

### Step 3: Eliminate Cumulative Layout Shift (CLS)
  - Set explicit `width` and `height` attributes or CSS `aspect-ratio` containers on all images, videos, embeds, and skeletons.
  - Use `font-display: swap` paired with `size-adjust` / fallback font metrics, and animate only `transform` and `opacity`.

### Step 4: Reduce INP Main-Thread Blocking
  - Split heavy synchronous handlers by yielding to the main thread (`scheduler.yield()` with `setTimeout` fallback) after updating critical visual feedback.
  - Defer third-party analytics/chat widgets, virtualize large DOM lists, and debounce expensive non-visual computations.

### Step 5: Verify Lab and RUM Regressions
  - Re-run Lighthouse and Chrome Performance traces across mobile and desktop throttling profiles.
  - Deploy `web-vitals` attribution logging to confirm p75 LCP, INP, and CLS improvements in production.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Target p75 Thresholds: LCP <= 2.5s, INP <= 200ms, CLS <= 0.10, TTFB <= 0.8s.
- Long Task Budget: keep synchronous event-handler execution under 50ms so total INP (input delay + processing + presentation) stays under 200ms.
- Never Lazy-Load Above the Fold: any image visible in the initial 100vh viewport must load eagerly.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Adding `loading='lazy'` globally to all `<Image>` components, severely degrading LCP on hero banners.
- [!] Preloading too many fonts or scripts, which starves the LCP image of early network bandwidth.
- [!] Fixing CLS by hiding content with `opacity: 0` or rendering empty divs that later expand without reserved height.

### Verification Checklist
- [ ] Before/after breakdown of LCP sub-parts, INP long tasks, and CLS shift sources.
- [ ] Optimized LCP image markup (`fetchpriority='high'`, responsive `srcset`, eager loading).
- [ ] Dimension-locked media/skeleton containers and font metric overrides.
- [ ] Yielded/deferred heavy event handlers and verified Lighthouse/DevTools trace improvements.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/web-core-web-vitals-optimizer.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\web-core-web-vitals-optimizer` (Windows) or `~/.gemini/config/plugins/web-core-web-vitals-optimizer` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/web-core-web-vitals-optimizer/` into `.agents/skills/web-core-web-vitals-optimizer` or `.claude/skills/web-core-web-vitals-optimizer`.

### Repository Layout / Cấu trúc tệp
```text
web-core-web-vitals-optimizer/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/web-core-web-vitals-optimizer/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
