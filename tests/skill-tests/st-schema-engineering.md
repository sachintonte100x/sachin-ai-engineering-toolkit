# Scenarios: st-schema-engineering

## Should trigger
1. "Add LocalBusiness schema to my agency website."
2. "Search Console says 'Missing field offers' on my products. Fix it."
3. "Check what structured data this page has."

## Should not trigger
1. "Design a database schema for orders." (database, not schema.org)
2. "Write an About page."

## Expected behaviour
- [ ] Runs `scripts/extract_schema.py` to inventory existing JSON-LD.
- [ ] Detects duplicates from SEO plugins before adding more.
- [ ] Produces one connected @graph with stable @id values.
- [ ] Only marks up visible content; no fake reviews.
- [ ] Mentions current Google limits (FAQ/HowTo) and validation with Rich Results Test.

## Offline check
`python plugins/st-ai-toolkit/skills/st-schema-engineering/scripts/extract_schema.py --html tests/fixtures/sample-page.html --format md` reports Product needs offers/review/aggregateRating, and one invalid block.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
