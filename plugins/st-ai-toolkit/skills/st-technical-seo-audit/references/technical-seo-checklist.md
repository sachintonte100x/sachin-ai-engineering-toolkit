# Technical SEO checklist

Verify against current Google Search Central docs before quoting rules: https://developers.google.com/search/docs

## Crawling
- [ ] `robots.txt` returns 200 (or 404); never 5xx for long periods.
- [ ] No `Disallow` on CSS/JS needed for rendering, or on important sections.
- [ ] `Sitemap:` line present; sitemap returns 200, valid XML, ≤ 50,000 URLs / 50 MB uncompressed per file.
- [ ] Sitemap lists only canonical, indexable, 200-status URLs; `lastmod` reflects real changes.
- [ ] No infinite URL spaces (calendar pages, faceted filters) left crawlable without control.

## Indexing
- [ ] Important pages return 200; removed pages return 404/410 or 301 to a relevant page.
- [ ] No unintended `noindex` (meta robots or `X-Robots-Tag`).
- [ ] One self-referencing canonical per indexable page; canonical target is 200 and indexable.
- [ ] Redirects: single hop, 301/308 for permanent moves, no loops.
- [ ] HTTP → HTTPS and www/non-www consolidated to one host.
- [ ] Pagination pages are crawlable and self-canonical (Google no longer uses rel=prev/next as a signal).

## On-page
- [ ] Unique, descriptive `<title>` on every page; brand at the end if used.
- [ ] Meta description summarises the page and invites the click (it is not a ranking factor).
- [ ] One clear main heading; headings form a logical outline.
- [ ] Descriptive link anchor text (not "click here").
- [ ] Images: descriptive `alt`, modern formats (WebP/AVIF), width/height set, lazy-load below the fold.
- [ ] Content written for people and matching search intent (see Google's helpful content guidance).

## Architecture
- [ ] Key pages within ~3 clicks of home; no orphan pages.
- [ ] Breadcrumbs (with BreadcrumbList structured data).
- [ ] Consistent, readable URLs (lowercase, hyphens, no session IDs).

## Mobile, security, performance
- [ ] `meta viewport` set; same main content on mobile and desktop (mobile-first indexing).
- [ ] HTTPS everywhere, no mixed content, valid certificate.
- [ ] Core Web Vitals at the 75th percentile: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 (see st-core-web-vitals).

## International
- [ ] `hreflang` annotations reciprocal, using valid language(-region) codes, plus `x-default`.
- [ ] `<html lang>` matches page language (e.g. `hi` for Hindi, `en-IN` for Indian English).

## Local business (India-focused agencies)
- [ ] Google Business Profile complete; NAP (name, address, phone) consistent across site and listings.
- [ ] LocalBusiness/Organization structured data matches visible details.
