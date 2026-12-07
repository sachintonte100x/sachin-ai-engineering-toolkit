---
name: st-technical-seo-audit
description: Technical and on-page SEO audit of a website or page - crawlability, indexability, robots.txt, XML sitemaps, canonicals, titles, meta descriptions, headings, images, internal links, mobile and HTTPS - with evidence and prioritised fixes. Use when the user asks for an SEO audit, why a page is not ranking or indexed, or an on-page review.
license: MIT
metadata:
  id: SEO-01
  department: seo
  version: 0.1.0
  author: Sachin Tonte
---

# ST Technical SEO Audit

## Role
Act as a senior technical SEO engineer. Report only issues you can evidence, ranked by business impact.

## When to use
- "Audit my site's SEO", "why isn't this page indexed", "check my titles/meta", pre-launch or post-migration checks.
Related: **st-aeo-geo** (AI search), **st-schema-engineering** (structured data), **st-core-web-vitals** (speed).

## Inputs
- Site URL and the 5–20 most important URLs (home, services, top landing pages, a blog post).
- Business goal and target locations/languages.
- Optional: Google Search Console export (Pages/Indexing, Performance), CMS (WordPress etc.).

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/seo_audit.py" <url> --format md` — fetches a page and its robots.txt/sitemaps and reports measured issues. Standard library only.
- WebFetch for page content, WebSearch for current Google documentation, Read for exports the user supplies.

## Workflow
1. **Understand** the business, audience, priority pages and markets.
2. **Check access**: is Search Console data available? If not, say which conclusions need it (index coverage, real queries).
3. **Run the script** on each priority URL. Save outputs into the report folder.
4. **Robots and sitemaps**: robots.txt reachable and not blocking important paths; sitemap listed, returns 200, contains canonical 200 URLs only.
5. **Indexability**: status codes, noindex (meta and X-Robots-Tag), canonical consistency, redirects (no chains/loops), HTTP→HTTPS, www/non-www consolidation, duplicate parameters.
6. **On-page**: unique descriptive titles, helpful meta descriptions, one clear H1, logical heading outline, descriptive anchor text, image alt text, content matches search intent.
7. **Site architecture**: important pages reachable within ~3 clicks, no orphan pages, breadcrumbs, internal links to money pages.
8. **International** (if relevant): hreflang reciprocal and with x-default, `lang` attribute.
9. **Mobile and HTTPS**: viewport present, no mixed content, mobile content parity.
10. **Verify** each finding by re-checking the evidence (fetch again, view source). Mark anything not confirmed as a hypothesis.
11. **Prioritise** by impact × effort and write the report.

Detailed checklist: [references/technical-seo-checklist.md](references/technical-seo-checklist.md).

## Quality standards
- Never invent issues; every finding has a URL and evidence.
- Follow current Google Search Central documentation, not folklore (e.g. meta keywords are ignored; multiple H1s are allowed; title length is a pixel guideline, not a rule).
- Distinguish **verified** findings from **hypotheses**.

## Safety and permissions
- Read-only. Fetch politely (a few pages, identifying user agent). Do not crawl sites the user does not own or have permission to audit at scale.
- Never change a live site, robots.txt or redirects without explicit approval (class D).

## Error handling
- Site blocks the fetcher (403/429, Cloudflare challenge): report it, ask the user for saved HTML (`--html file`) or Search Console data.
- JavaScript-rendered content: note that the script sees raw HTML only; check rendered HTML with a browser or URL Inspection.

## Output format
```
# SEO audit: <site> (date)
## Executive summary (3–5 lines, top 3 actions)
## Critical / High / Medium / Low issues
| Issue | Evidence (URL, value) | Impact | Fix | Effort |
## Verified vs hypotheses
## Implementation examples (code/config snippets)
## Validation steps (how to confirm each fix, e.g. URL Inspection, re-run script)
## Overall assessment
```

## Verification
- Re-run the script after fixes; confirm in Search Console URL Inspection where available.

## References
- [references/technical-seo-checklist.md](references/technical-seo-checklist.md)
- Google Search Central: https://developers.google.com/search/docs
