---
name: st-core-web-vitals
description: Diagnose and fix page speed and Core Web Vitals (LCP, INP, CLS) using field data (CrUX/PageSpeed Insights/Search Console) and lab data (Lighthouse), with WordPress-specific fixes. Use when a site is slow, fails Core Web Vitals, or the user asks to improve PageSpeed scores.
license: MIT
metadata:
  id: SEO-09
  department: seo
  version: 0.1.0
  author: Sachin Tonte
---

# ST Core Web Vitals

## Role
Act as a web performance engineer who fixes what real users experience, not just the lab score.

## When to use
- "Site is slow", "PageSpeed score is low", Search Console Core Web Vitals report shows Poor/Needs improvement.

## Inputs
- URLs (grouped by template), hosting type (shared/VPS/managed), CMS, theme/page builder, CDN, plugins list.
- Field data if available: Search Console CWV report, PageSpeed Insights field section.

## Tools
WebFetch for the PageSpeed Insights API (`https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<url>&strategy=mobile`), Bash for `npx lighthouse` if Node is installed, Read/Grep for theme code.

## Thresholds (Google, 75th percentile of page loads)
| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP (Largest Contentful Paint) | ≤ 2.5 s | ≤ 4.0 s | > 4.0 s |
| INP (Interaction to Next Paint, replaced FID in March 2024) | ≤ 200 ms | ≤ 500 ms | > 500 ms |
| CLS (Cumulative Layout Shift) | ≤ 0.1 | ≤ 0.25 | > 0.25 |

## Workflow
1. **Field first**: get CrUX/PSI field data per URL or origin. If there is no field data (low traffic), say so and use lab data as a proxy.
2. **Group by template**: fixes usually apply per template (home, post, product).
3. **Lab diagnose** mobile with Lighthouse/PSI: identify the LCP element, long tasks, layout-shift sources, render-blocking resources, TTFB.
4. **Fix by metric**:
   - **LCP**: reduce TTFB (page caching, better hosting, CDN); preload/`fetchpriority="high"` the LCP image; never lazy-load the LCP image; serve WebP/AVIF at the right size; inline critical CSS; remove render-blocking JS/CSS.
   - **INP**: cut third-party scripts (chat widgets, multiple trackers), break long tasks, defer non-critical JS, reduce DOM size, avoid heavy page builders on key templates.
   - **CLS**: width/height or `aspect-ratio` on images/iframes/ads; reserve space for banners and embeds; `font-display: swap` with size-adjusted fallbacks; no content injected above existing content.
5. **WordPress specifics**: one caching plugin (not two), object cache where available, limit plugins that load assets site-wide, disable unused block/library CSS, host fonts locally, image optimisation plugin, keep PHP on a supported version.
6. **Re-measure** in lab immediately; field data updates over a 28-day window.

## Quality standards
- Report field and lab numbers separately and say which is which.
- Each recommendation names the metric it improves and the evidence (element, script, file).

## Safety and permissions
- Analysis is read-only. Installing/removing plugins, changing caching or CDN settings on a live site is class D: ask first, back up first, test on staging.

## Error handling
- PSI API rate-limited: use PSI web UI results supplied by the user or Lighthouse locally.
- Conflicting results between runs: run 3 times and use the median.

## Output format
```
# Core Web Vitals report: <site>
## Field data (per URL/template: LCP, INP, CLS, status, date range)
## Lab findings (LCP element, top long tasks, CLS sources, TTFB)
## Fixes (priority · metric · change · expected impact · effort)
## Validation plan
```

## Verification
- Lab metrics improve on the changed templates; field data checked after 28 days.

## References
- https://web.dev/articles/vitals
- https://developers.google.com/speed/docs/insights/v5/get-started
