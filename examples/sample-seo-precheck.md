# Sample output: seo_audit.py

Generated with `python plugins/st-ai-toolkit/skills/st-technical-seo-audit/scripts/seo_audit.py --html tests/fixtures/sample-page.html --url https://example.com/services/ --format md` (offline mode, so no HTTP status, robots.txt or sitemap checks).

---

# SEO pre-check: https://example.com/services/

- HTTP status: n/a (offline HTML)  
- Final URL: https://example.com/services/  
- Title (47 chars): Website Development in Bhopal | Example Digital  
- Meta description (126 chars)  
- H1: Website development for growing businesses  
- JSON-LD types: PostalAddress, Product, ProfessionalService  
- Words: 28, internal links: 1, external: 1

## Findings

| Severity | Check | Finding |
|---|---|---|
| high | structured_data | 1 JSON-LD block(s) are not valid JSON. |
| medium | images_alt | 1 of 2 images have no alt attribute. |
| info | content | About 28 words of visible text. Check the page answers the searcher's intent. |
