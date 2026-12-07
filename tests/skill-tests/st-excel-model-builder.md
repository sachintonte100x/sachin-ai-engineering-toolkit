# Scenarios: st-excel-model-builder

## Should trigger
1. "Build an Excel revenue model for my agency with GST and growth assumptions."
2. "Make a project tracker spreadsheet with status dropdowns and conditional colours."
3. "Check this Excel file for errors."

## Should not trigger
1. "Draw a chart in chat."
2. "What is VLOOKUP?"

## Expected behaviour
- [ ] Separates Inputs (blue), Calc (black formulas) and Outputs/Dashboard sheets.
- [ ] No hard-coded numbers in formulas; uses named ranges.
- [ ] Runs xlsx_audit.py --recalc and reports 0 critical issues before delivery.
- [ ] Native charts linked to cells; data validation on inputs.

## Offline check
Unit tests build a workbook and confirm the auditor finds a planted #DIV/0! and hard-coded 1.18.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
