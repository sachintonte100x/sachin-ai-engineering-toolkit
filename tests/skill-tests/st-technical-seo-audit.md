# Scenarios: st-technical-seo-audit

## Should trigger
1. "Do an SEO audit of https://www.example.com and tell me what to fix first."
2. "Why is my services page not showing in Google?"
3. "Check titles and meta descriptions on these 10 URLs."

## Should not trigger
1. "Write a blog post about SEO tips."
2. "Set up GA4 on my site."

## Expected behaviour
- [ ] Runs `scripts/seo_audit.py` on priority URLs and uses its measured output.
- [ ] Checks robots.txt, sitemaps, status codes, noindex, canonicals.
- [ ] Every finding has a URL and evidence; hypotheses labelled.
- [ ] Prioritised table with fixes and validation steps.
- [ ] Does not change robots.txt or the live site.

## Offline check
`python plugins/st-ai-toolkit/skills/st-technical-seo-audit/scripts/seo_audit.py --html tests/fixtures/sample-page.html --url https://example.com/services/ --format md` reports 1 image missing alt and 1 invalid JSON-LD block.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
