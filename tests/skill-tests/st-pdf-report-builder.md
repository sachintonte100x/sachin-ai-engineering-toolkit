# Scenarios: st-pdf-report-builder

## Should trigger
1. "Create a designed PDF report of our SEO audit with charts."
2. "Merge these three PDFs and add page numbers."
3. "Is this PDF scanned? Extract the tables."

## Should not trigger
1. "Edit my Word file."
2. "Explain PDF/A."

## Expected behaviour
- [ ] Builds with build_pdf_report.py: cover, clickable contents, bookmarks, charts with sources.
- [ ] Uses pdf_tools.py for merge/split/number/watermark/protect without modifying inputs.
- [ ] Warns that Hindi PDFs should be built via Word + LibreOffice.
- [ ] Reports page count and file size; checks pages as images.

## Offline check
Unit tests cover build_pdf_report.py and every pdf_tools.py command.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
