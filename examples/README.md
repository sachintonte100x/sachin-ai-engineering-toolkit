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

## Try the builders (examples/inputs/)
```bash
pip install -r requirements.txt
S=plugins/st-ai-toolkit/skills
python $S/st-presentation-builder/scripts/build_pptx.py examples/inputs/sample-deck.json -o deck.pptx
python $S/st-excel-model-builder/scripts/build_xlsx.py examples/inputs/sample-excel-model.json -o model.xlsx
python $S/st-excel-model-builder/scripts/xlsx_audit.py model.xlsx --recalc
python $S/st-word-document-builder/scripts/md_to_docx.py examples/inputs/sample-report.md -o report.docx --toc
python $S/st-pdf-report-builder/scripts/build_pdf_report.py examples/inputs/sample-report.md -o report.pdf
python $S/st-video-creator/scripts/render_video.py examples/inputs/sample-storyboard.json -o video.mp4   # needs ffmpeg
```
(On Windows PowerShell use `$S="plugins/st-ai-toolkit/skills"` and the same commands.)
