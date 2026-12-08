#!/usr/bin/env python3
"""st-excel-model-builder: build a professional, formula-driven Excel workbook from a JSON spec.

Supports: multiple sheets, Excel Tables (filter/sort/banding), live formulas with a {r} row
placeholder, totals rows, named ranges, number formats (₹, %, dates), input/formula colour
conventions, conditional formatting (data bars, colour scales, rules), data validation
(lists, numbers, dates), native charts (column, bar, line, pie, doughnut, area, scatter),
freeze panes, column widths, print setup, and document properties.

Requires: openpyxl  (pip install openpyxl)

Usage:
  python build_xlsx.py model.json -o model.xlsx
Then always run:  python xlsx_audit.py model.xlsx --recalc   (finds #REF!, #DIV/0!, hard-coded numbers ...)

Spec outline (see SKILL.md for a full example):
{
  "properties": {"title": "...", "creator": "..."},
  "named_ranges": {"GST": "Assumptions!$B$3"},
  "sheets": [
    {"name": "Assumptions", "columns": {"A": 32, "B": 14},
     "cells": [{"ref": "A1", "value": "Assumptions", "style": "title"},
               {"ref": "A3", "value": "GST rate"}, {"ref": "B3", "value": 0.18, "format": "0%", "style": "input"}]},
    {"name": "Sales", "freeze": "A2",
     "table": {"name": "Sales", "ref": "A1", "headers": ["Month", "Units", "Price", "Revenue", "Revenue incl GST"],
               "rows": [["Jan", 120, 499, "=B{r}*C{r}", "=D{r}*(1+GST)"]],
               "formats": {"Price": "₹#,##0", "Revenue": "₹#,##0", "Revenue incl GST": "₹#,##0"},
               "input_columns": ["Units", "Price"], "totals": {"Units": "sum", "Revenue": "sum"}},
     "conditional": [{"range": "D2:D13", "type": "data_bar"}],
     "validation": [{"range": "B2:B13", "type": "whole", "operator": "greaterThanOrEqual", "formula1": "0"}],
     "charts": [{"type": "column", "title": "Revenue by month", "anchor": "H2", "categories": "A2:A13", "data": "D1:D13"}]}
  ]
}
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

try:
    from openpyxl import Workbook
    from openpyxl.chart import AreaChart, BarChart, DoughnutChart, LineChart, PieChart, Reference, ScatterChart, Series
    from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, DataBarRule, FormulaRule
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import column_index_from_string, get_column_letter
    from openpyxl.utils.cell import coordinate_from_string, range_boundaries
    from openpyxl.workbook.defined_name import DefinedName
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.worksheet.table import Table, TableStyleInfo
except ImportError:  # pragma: no cover
    sys.exit("openpyxl is required: pip install openpyxl")

THIN = Side(style="thin", color="D0D7DE")
STYLES = {
    "title": {"font": Font(size=16, bold=True, color="1F4E79")},
    "subtitle": {"font": Font(size=11, italic=True, color="6B7280")},
    "header": {"font": Font(bold=True, color="FFFFFF"), "fill": PatternFill("solid", fgColor="1F4E79"),
               "alignment": Alignment(horizontal="center", vertical="center", wrap_text=True)},
    # Financial-model convention: blue = typed input, black = formula, green = link to another sheet
    "input": {"font": Font(color="0000FF"), "fill": PatternFill("solid", fgColor="FFF9E6"),
              "border": Border(left=THIN, right=THIN, top=THIN, bottom=THIN)},
    "formula": {"font": Font(color="000000")},
    "link": {"font": Font(color="008000")},
    "total": {"font": Font(bold=True), "border": Border(top=Side(style="thin"), bottom=Side(style="double"))},
    "note": {"font": Font(size=9, italic=True, color="6B7280")},
    "kpi": {"font": Font(size=20, bold=True, color="1F4E79"), "alignment": Alignment(horizontal="center")},
    "kpi_label": {"font": Font(size=10, color="6B7280"), "alignment": Alignment(horizontal="center", wrap_text=True)},
}
CHARTS = {"column": BarChart, "bar": BarChart, "line": LineChart, "pie": PieChart, "doughnut": DoughnutChart,
          "area": AreaChart, "scatter": ScatterChart}
AGG = {"sum": "SUBTOTAL(109,{rng})", "average": "SUBTOTAL(101,{rng})", "count": "SUBTOTAL(103,{rng})",
       "min": "SUBTOTAL(105,{rng})", "max": "SUBTOTAL(104,{rng})"}


def apply_style(cell, name: str | None):
    if not name:
        return
    for attr, val in STYLES.get(name, {}).items():
        setattr(cell, attr, val)


def write_cell(ws, ref: str, spec: dict):
    cell = ws[ref]
    cell.value = spec.get("value")
    if spec.get("format"):
        cell.number_format = spec["format"]
    style = spec.get("style")
    if not style and isinstance(cell.value, str) and cell.value.startswith("="):
        style = "link" if "!" in cell.value else "formula"
    apply_style(cell, style)
    if spec.get("bold"):
        cell.font = Font(bold=True, color=cell.font.color)
    if spec.get("wrap"):
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    if spec.get("comment"):
        from openpyxl.comments import Comment
        cell.comment = Comment(spec["comment"], "st-excel-model-builder")
    if spec.get("merge"):
        ws.merge_cells(f"{ref}:{spec['merge']}")


def write_table(ws, t: dict):
    col0, row0 = coordinate_from_string(t.get("ref", "A1"))
    c0 = column_index_from_string(col0)
    headers, rows = t["headers"], t.get("rows", [])
    for j, h in enumerate(headers):
        cell = ws.cell(row=row0, column=c0 + j, value=h)
        apply_style(cell, "header")
    formats = t.get("formats", {})
    inputs = set(t.get("input_columns", []))
    for i, row in enumerate(rows, start=1):
        r = row0 + i
        for j, val in enumerate(row):
            if isinstance(val, str) and val.startswith("="):
                val = val.replace("{r}", str(r))
            cell = ws.cell(row=r, column=c0 + j, value=val)
            h = headers[j] if j < len(headers) else None
            if h in formats:
                cell.number_format = formats[h]
            if h in inputs:
                apply_style(cell, "input")
            elif isinstance(val, str) and val.startswith("="):
                apply_style(cell, "link" if "!" in val else "formula")
    last_row = row0 + max(len(rows), 1)
    ref = f"{get_column_letter(c0)}{row0}:{get_column_letter(c0 + len(headers) - 1)}{last_row}"
    name = re.sub(r"[^A-Za-z0-9_]", "_", t.get("name", ws.title))
    tab = Table(displayName=name, ref=ref)
    tab.tableStyleInfo = TableStyleInfo(name=t.get("style", "TableStyleMedium2"), showRowStripes=True)
    ws.add_table(tab)
    # header cells keep an explicit dark fill + white text so they read correctly in Excel,
    # LibreOffice and Google Sheets alike (not every app renders Excel table styles)
    totals = t.get("totals", {})
    if totals:
        tr = last_row + 1
        label_col = c0
        ws.cell(row=tr, column=label_col, value=t.get("totals_label", "Total"))
        apply_style(ws.cell(row=tr, column=label_col), "total")
        for j, h in enumerate(headers):
            if h in totals:
                col = get_column_letter(c0 + j)
                rng = f"{col}{row0 + 1}:{col}{last_row}"
                cell = ws.cell(row=tr, column=c0 + j, value="=" + AGG[totals[h]].format(rng=rng))
                cell.number_format = formats.get(h, "General")
                apply_style(cell, "total")
    if t.get("autofit", True):
        for j, h in enumerate(headers):
            letter = get_column_letter(c0 + j)
            longest = max([len(str(h))] + [len(str(r[j])) for r in rows if j < len(r) and not str(r[j]).startswith("=")])
            ws.column_dimensions[letter].width = max(ws.column_dimensions[letter].width or 0, min(max(longest + 3, 10), 50))


def add_conditional(ws, c: dict):
    kind = c.get("type")
    if kind == "data_bar":
        rule = DataBarRule(start_type="min", end_type="max", color=c.get("color", "5B9BD5"), showValue=True)
    elif kind == "color_scale":
        rule = ColorScaleRule(start_type="min", start_color=c.get("low", "F8696B"), mid_type="percentile", mid_value=50,
                              mid_color=c.get("mid", "FFEB84"), end_type="max", end_color=c.get("high", "63BE7B"))
    elif kind == "cell":
        rule = CellIsRule(operator=c["operator"], formula=c["formula"],
                          fill=PatternFill("solid", fgColor=c.get("fill", "FDECEC")), font=Font(color=c.get("font", "9C0006")))
    elif kind == "formula":
        rule = FormulaRule(formula=c["formula"], fill=PatternFill("solid", fgColor=c.get("fill", "FFF4E5")))
    else:
        raise SystemExit(f"Unknown conditional type: {kind}")
    ws.conditional_formatting.add(c["range"], rule)


def add_validation(ws, v: dict):
    dv = DataValidation(type=v["type"], operator=v.get("operator"), formula1=v.get("formula1"), formula2=v.get("formula2"),
                        allow_blank=v.get("allow_blank", True), showErrorMessage=True,
                        errorTitle=v.get("error_title", "Invalid value"), error=v.get("error", "Please enter a valid value."),
                        promptTitle=v.get("prompt_title"), prompt=v.get("prompt"), showInputMessage=bool(v.get("prompt")))
    ws.add_data_validation(dv)
    dv.add(v["range"])


def add_chart(ws, c: dict):
    cls = CHARTS[c.get("type", "column")]
    ch = cls()
    if c.get("type") == "bar":
        ch.type = "bar"
    elif c.get("type") == "column":
        ch.type = "col"
    ch.title = c.get("title")
    ch.style = c.get("style", 10)
    ch.height, ch.width = c.get("height", 8), c.get("width", 16)
    sheet = ws.parent[c["sheet"]] if c.get("sheet") else ws
    mc, mr, xc, xr = range_boundaries(c["data"])
    data = Reference(sheet, min_col=mc, min_row=mr, max_col=xc, max_row=xr)
    cmc, cmr, cxc, cxr = range_boundaries(c["categories"])
    cats = Reference(sheet, min_col=cmc, min_row=cmr, max_col=cxc, max_row=cxr)
    if cls is ScatterChart:
        for col in range(mc, xc + 1):
            ys = Reference(sheet, min_col=col, min_row=mr, max_row=xr)
            s = Series(ys, cats, title_from_data=True)
            s.marker.symbol = "circle"
            ch.series.append(s)
    else:
        ch.add_data(data, titles_from_data=c.get("titles_from_data", True))
        ch.set_categories(cats)
    if hasattr(ch, "y_axis") and c.get("y_title"):
        ch.y_axis.title = c["y_title"]
    if hasattr(ch, "x_axis") and c.get("x_title"):
        ch.x_axis.title = c["x_title"]
    if c.get("stacked") and cls is BarChart:
        ch.grouping, ch.overlap = "stacked", 100
    if cls in (BarChart, LineChart, AreaChart):
        try:
            ch.y_axis.delete = False; ch.x_axis.delete = False
        except AttributeError:
            pass
    if len(ch.series) == 1 and cls not in (PieChart, DoughnutChart):
        ch.legend = None
    ws.add_chart(ch, c.get("anchor", "H2"))


def build(spec: dict, out: str):
    wb = Workbook()
    wb.remove(wb.active)
    for s in spec["sheets"]:
        ws = wb.create_sheet(s["name"][:31])
        if s.get("tab_color"):
            ws.sheet_properties.tabColor = s["tab_color"]
        for col, width in s.get("columns", {}).items():
            ws.column_dimensions[col].width = width
        if s.get("table"):
            write_table(ws, s["table"])
        for c in s.get("cells", []):
            write_cell(ws, c["ref"], c)
        for c in s.get("conditional", []):
            add_conditional(ws, c)
        for v in s.get("validation", []):
            add_validation(ws, v)
        if s.get("freeze"):
            ws.freeze_panes = s["freeze"]
        if s.get("gridlines") is False:
            ws.sheet_view.showGridLines = False
        ws.page_setup.orientation = s.get("orientation", "landscape")
        ws.page_setup.fitToWidth = 1
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_options.horizontalCentered = True
    for name, ref in spec.get("named_ranges", {}).items():
        wb.defined_names[name] = DefinedName(name, attr_text=ref)
    # charts last so they can reference any sheet
    for s in spec["sheets"]:
        for c in s.get("charts", []):
            add_chart(wb[s["name"][:31]], c)
    props = spec.get("properties", {})
    wb.properties.title = props.get("title")
    wb.properties.creator = props.get("creator")
    wb.properties.subject = props.get("subject")
    if spec.get("active_sheet"):
        wb.active = wb.sheetnames.index(spec["active_sheet"])
    wb.save(out)
    return len(wb.sheetnames)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec"); ap.add_argument("-o", "--output")
    a = ap.parse_args(argv)
    with open(a.spec, encoding="utf-8") as fh:
        spec = json.load(fh)
    out = a.output or os.path.splitext(a.spec)[0] + ".xlsx"
    n = build(spec, out)
    print(f"Wrote {out} ({n} sheets). Next: python xlsx_audit.py {out} --recalc")
    return 0


if __name__ == "__main__":
    sys.exit(main())
