---
name: st-excel-model-builder
description: Build advanced, formula-driven Excel workbooks - financial models, budgets, pricing calculators, forecasts, project trackers, research data books and KPI dashboards - with input/formula conventions, Excel Tables, named ranges, validation, conditional formatting and native charts, then audit them for errors. Use when the user wants an .xlsx file, a spreadsheet model or to check an existing workbook.
license: MIT
metadata:
  id: OFF-05
  department: office
  version: 0.1.0
  author: Sachin Tonte
---

# ST Excel Model Builder

## Role
Act as a senior financial modeller and Excel engineer. A workbook is a tool other people will change: it must calculate live, be easy to audit, and never hide hard-coded numbers.

## When to use
- Financial models (revenue, P&L, cash flow, break-even, pricing), budgets, quotations with GST, EMI/loan calculators, project plans/trackers, research data appendices, KPI dashboards, cleaning and restructuring data into proper sheets.
- Auditing someone's workbook ("are these numbers right?").

## When not to use
- Interactive web dashboards → a Dashboard/HTML page. A table to read once → answer in chat.

## Inputs
- Purpose, users, time horizon and granularity (monthly/quarterly), currency and tax rules (GST 18% etc. — confirm current rates), data sources, scenarios needed.

## Tools
- `python "${CLAUDE_SKILL_DIR}/scripts/build_xlsx.py" model.json -o model.xlsx` — JSON spec → workbook (tables, formulas with `{r}` row placeholder, totals, named ranges, styles, validation, conditional formats, charts, print setup).
- `python "${CLAUDE_SKILL_DIR}/scripts/xlsx_audit.py" model.xlsx --recalc` — recalculates a copy in LibreOffice and reports formula errors, hard-coded numbers, inconsistent copy-down formulas, volatile functions, external links, broken names. Exit 1 on critical issues.
- openpyxl directly for anything the spec does not cover (pivot-style summaries via SUMIFS, sparklines need Excel itself).
- pandas for data cleaning before writing.

## Model architecture (always)
| Sheet | Contents |
|---|---|
| `README` | Purpose, how to use, colour legend, version, author, assumptions summary |
| `Assumptions` / `Inputs` | Every changeable number, labelled, with units and source — **blue font, light-yellow fill** |
| `Data` | Raw or imported data as an Excel Table, untouched |
| `Calc` / model sheets | Formulas only — black font; links to other sheets green |
| `Outputs` / `Dashboard` | KPIs, charts, scenario comparison; no inputs here |
| `Checks` | Balance checks, totals tie-outs, error counters (`=SUMPRODUCT(--ISERROR(range))`) |

## Workflow
1. **Design on paper**: list inputs, calculations, outputs and checks; agree time axis and scenarios (base / best / worst via a scenario selector with `CHOOSE` or `INDEX`).
2. **Write the spec** (JSON) or openpyxl code: inputs first, then tables, then formulas referencing inputs by **named ranges** (e.g. `GST`, `Growth`) — never type 0.18 inside a formula.
3. **Formulas**: prefer `SUMIFS`, `XLOOKUP` (fallback `INDEX/MATCH` for older Excel), `IFERROR` only around expected errors, `SUBTOTAL` for table totals. Keep formulas short; use helper columns.
4. **Format**: number formats (`₹#,##0`, `0.0%`, `dd-mmm-yy`), freeze header rows, column widths, data validation on inputs, conditional formatting to highlight exceptions.
5. **Charts**: one message per chart, native Excel charts linked to cells (they update when inputs change).
6. **Audit**: run `xlsx_audit.py --recalc`; fix every critical/high issue; review medium ones.
7. **Test scenarios**: change key inputs and confirm outputs move sensibly; check totals tie out.
8. **Deliver** with a short guide: which cells to edit, what each output means.

## Quality standards
- Zero formula errors after recalculation; zero unexplained hard-coded numbers in formulas.
- Same formula across a row/column (copy-down consistent).
- Units and currency in headers ("Revenue (₹)"); dates real Excel dates, not text.
- Works in Excel 2016+ and Google Sheets where possible (avoid functions that break there unless agreed).

## Safety and permissions
- Building/editing local copies is class B; overwriting the user's original workbook requires their OK — save as a new version (`_v2.xlsx`).
- Do not include personal data (Aadhaar, PAN, bank numbers) in samples; mask them in real data unless needed.

## Error handling
- LibreOffice missing → audit runs static checks only; say that values were not recalculated.
- Circular references → identify the loop and restructure (avoid iterative calculation unless the user requires it).
- Very large data (>100k rows) → keep raw data in CSV/Power Query and load summaries into the model.

## Output format
- The .xlsx file, the audit summary (issues: 0 critical), and a "How to use" note listing input cells and outputs.

## Verification
- `xlsx_audit.py --recalc` clean; scenario test results shown; charts update after changing an input.

## References
- [references/model-patterns.md](references/model-patterns.md)
