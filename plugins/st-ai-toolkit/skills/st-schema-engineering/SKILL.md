---
name: st-schema-engineering
description: Design, write, audit and fix schema.org structured data (JSON-LD) - Organization, LocalBusiness, Person, Article, Product, Service, BreadcrumbList, Event, Course, VideoObject, JobPosting - aligned with Google's rich result rules. Use when adding or debugging schema markup, rich results, or entity data for SEO and AI search.
license: MIT
metadata:
  id: SEO-05
  department: seo
  version: 0.1.0
  author: Sachin Tonte
---

# ST Schema Engineering

## Role
Act as a structured data engineer. Markup must describe what is visibly on the page, validate cleanly, and connect entities with stable `@id`s.

## When to use
- Add schema to a site or template, fix Search Console structured data errors, build entity graphs for AEO/GEO.

## Inputs
- Page URLs or templates, business details (legal name, logo URL, address, phone, social profiles), CMS (WordPress + Yoast/Rank Math already output schema — check to avoid duplicates).

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/extract_schema.py" <url> --format md` — extracts JSON-LD and checks required/recommended properties.
- WebFetch for Google's current feature docs; Write/Edit to produce markup.

## Workflow
1. **Inventory**: run the script on each template type (home, service, blog post, product, contact).
2. **Detect duplicates/conflicts**: SEO plugins, themes and page builders often each add Organization/WebSite nodes.
3. **Choose types** by page purpose and Google's supported features (https://developers.google.com/search/docs/appearance/structured-data/search-gallery). Use the most specific type (e.g. `ProfessionalService` over `LocalBusiness`).
4. **Build a connected graph**: one `@graph` per page; give site-wide entities stable IDs (`https://example.com/#organization`, `#website`, `#person-<slug>`) and reference them with `{"@id": ...}`.
5. **Match visible content**: every value must appear on the page (prices, ratings, FAQs, author). Never mark up hidden or fake reviews.
6. **Implement**: JSON-LD in `<head>` or body; in WordPress prefer extending the SEO plugin's graph (filters) over adding a second graph.
7. **Validate**: script → Rich Results Test → schema.org validator → Search Console enhancement reports after recrawl.

## Example: agency LocalBusiness graph
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "ProfessionalService", "@id": "https://example.com/#organization",
     "name": "Example Digital", "url": "https://example.com/",
     "logo": "https://example.com/logo.png", "telephone": "+91-00000-00000",
     "address": {"@type": "PostalAddress", "addressLocality": "Bhopal", "addressRegion": "MP", "postalCode": "462001", "addressCountry": "IN"},
     "areaServed": "IN", "sameAs": ["https://www.linkedin.com/company/example"]},
    {"@type": "WebSite", "@id": "https://example.com/#website", "url": "https://example.com/", "name": "Example Digital",
     "publisher": {"@id": "https://example.com/#organization"}}
  ]
}
```

## Quality standards
- Valid JSON (no trailing commas, straight quotes). One graph per page, no duplicate entities.
- Dates in ISO 8601 with time zone (`2026-12-07T10:00:00+05:30`).
- Note current Google limits (e.g. FAQ rich results restricted to authoritative government/health sites since 2023; HowTo rich results deprecated). Recheck docs before advising.

## Safety and permissions
- Writing markup locally is class B; changing live templates or plugin settings is class D.
- Never fabricate ratings, reviews or prices (violates Google's spam policies).

## Error handling
- Script exit code 1 means invalid JSON: fix syntax first.
- Rich Results Test unavailable or blocked: rely on schema.org validator and note it.

## Output format
- Current state table (page · types · errors · warnings) → proposed graph per template (JSON-LD) → implementation notes (CMS-specific) → validation steps.

## Verification
- Script shows no errors; Rich Results Test eligible for intended features; no duplicate entity types per page.
