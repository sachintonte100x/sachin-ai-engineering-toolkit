# Excel model patterns

## Useful formulas
| Need | Formula |
|---|---|
| Lookup (Excel 365/2021) | `=XLOOKUP(A2, Rates[Code], Rates[Rate], "Not found")` |
| Lookup (older Excel / Sheets) | `=INDEX(Rates!B:B, MATCH(A2, Rates!A:A, 0))` |
| Conditional sum | `=SUMIFS(Sales[Revenue], Sales[Region], "MP", Sales[Month], ">="&DATE(2027,4,1))` |
| Scenario selector | `=CHOOSE(Scenario, Base_Growth, Best_Growth, Worst_Growth)` with data validation list 1,2,3 |
| GST split | Net `=Gross/(1+GST)`, tax `=Gross-Net` |
| EMI | `=PMT(Rate/12, Years*12, -Principal)` |
| Break-even units | `=Fixed_Costs/(Price-Variable_Cost)` |
| Growth compounding | `=Prev*(1+Growth)` (copy across) |
| CAGR | `=(End/Start)^(1/Years)-1` |
| Month end series | `=EOMONTH(Start, COLUMN()-COLUMN($B$1))` |
| Error count check | `=SUMPRODUCT(--ISERROR(Calc!B2:Z200))` (should be 0) |
| Tie-out check | `=ROUND(SUM(Detail[Amount])-Summary!B5, 2)=0` |

## Indian financial year
- FY runs April–March. Label as "FY 2027-28".
- Fiscal quarter (Apr–Jun = Q1 … Jan–Mar = Q4): `=INT(MOD(MONTH(d)-4,12)/3)+1`
- Fiscal year label: `="FY "&(YEAR(d)-(MONTH(d)<4))&"-"&RIGHT(YEAR(d)-(MONTH(d)<4)+1,2)`

## Dashboard sheet layout
- Row 1: title + "as of" date. Rows 3–6: 3–5 KPI tiles (big number + label + change vs previous).
- Below: 2–4 charts aligned to a grid; slicers only if the user has Excel 365.
- No raw data on the dashboard; everything references `Calc`/`Outputs`.

## Colour conventions (banking standard)
- Blue `0000FF` = hard-coded input · Black = formula · Green `008000` = link to another sheet · Red = external link (avoid).
- Inputs on light yellow fill so users find them instantly.

## Common mistakes the auditor catches
- `=B5*1.18` (GST typed in) → `=B5*(1+GST)`
- Copy-down broken in one row → inconsistent_formula
- `#DIV/0!` when a month has zero sales → `=IF(Units=0, 0, Revenue/Units)`
- `OFFSET/INDIRECT` making the workbook slow → use INDEX
