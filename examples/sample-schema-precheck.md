# Sample output: extract_schema.py

Generated with `python plugins/st-ai-toolkit/skills/st-schema-engineering/scripts/extract_schema.py --html tests/fixtures/sample-page.html --format md`.

---

# Structured data pre-check: tests/fixtures/sample-page.html

JSON-LD blocks: 2

- **Invalid JSON** in block 2: Illegal trailing comma before end of object: line 1 column 17 (char 16)

## ProfessionalService (block 1)
- warning: Recommended property 'telephone' is missing.
- warning: Recommended property 'openingHoursSpecification' is missing.
- warning: Recommended property 'geo' is missing.
- warning: Recommended property 'image' is missing.
- warning: Recommended property 'priceRange' is missing.

## Product (block 1)
- error: Needs at least one of: offers, review, aggregateRating.
- warning: Recommended property 'image' is missing.
- warning: Recommended property 'description' is missing.
- warning: Recommended property 'brand' is missing.
- warning: Recommended property 'sku' is missing.

Confirm with https://search.google.com/test/rich-results and https://validator.schema.org
