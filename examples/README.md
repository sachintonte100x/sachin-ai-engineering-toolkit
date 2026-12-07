# Examples

| File | Shows |
|---|---|
| [prompts.md](prompts.md) | Ready-to-paste prompts for every skill |
| [sample-seo-precheck.md](sample-seo-precheck.md) | Real output of `seo_audit.py` on the test fixture page |
| [sample-schema-precheck.md](sample-schema-precheck.md) | Real output of `extract_schema.py` on the same page |

The sample outputs are generated from `tests/fixtures/sample-page.html` (a fictional business), so you can reproduce them offline:
```bash
python plugins/st-ai-toolkit/skills/st-technical-seo-audit/scripts/seo_audit.py --html tests/fixtures/sample-page.html --url https://example.com/services/ --format md
python plugins/st-ai-toolkit/skills/st-schema-engineering/scripts/extract_schema.py --html tests/fixtures/sample-page.html --format md
```
