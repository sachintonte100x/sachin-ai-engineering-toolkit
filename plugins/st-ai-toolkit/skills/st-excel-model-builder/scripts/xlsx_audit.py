#!/usr/bin/env python3
"""st-excel-model-builder: audit a workbook before anyone trusts its numbers.

Checks
  * formula errors after recalculation (#REF!, #DIV/0!, #VALUE!, #NAME?, #N/A, #NUM!, #NULL!)   [--recalc]
  * formulas with no calculated value (never recalculated)                                     [--recalc]
  * hard-coded numbers inside formulas (e.g. =B2*1.18 -> put 18% in an input cell)
  * links to other workbooks, volatile functions (OFFSET, INDIRECT, NOW, TODAY, RAND...)
  * whole-column references (A:A) and very long formulas
  * formulas inconsistent with their neighbours in the same column (copy-down breaks)
  * named ranges that point to #REF!
  * sheet summary: cells, formulas, inputs, charts, tables, hidden sheets

--recalc uses LibreOffice (soffice) headless to recalculate a copy; the original file is untouched.

Requires: openpyxl.   Usage:  python xlsx_audit.py model.xlsx --recalc [--json]
Exit code 1 if errors are found (useful in scripts).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import warnings

warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

try:
    from openpyxl import load_workbook
except ImportError:  # pragma: no cover
    sys.exit("openpyxl is required: pip install openpyxl")

ERRORS = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!", "#SPILL!", "#CALC!")
VOLATILE = re.compile(r"\b(OFFSET|INDIRECT|NOW|TODAY|RAND|RANDBETWEEN|CELL|INFO)\s*\(", re.I)
WHOLE_COL = re.compile(r"(?<![A-Z$])\$?[A-Z]{1,3}:\$?[A-Z]{1,3}(?![0-9])")
EXTERNAL = re.compile(r"\[\d+\]|\.xls[xmb]?\]", re.I)
# numbers in formulas that are not cell refs, not inside quotes, ignoring 0, 1, 100 and small integers used in functions
HARDCODE = re.compile(r'(?<![A-Z$0-9.:"\[])(?<!\w\()(\d+\.\d+|\d{3,})(?![0-9]*[:!])')
SKIP_FUNCS = re.compile(r"\b(SUBTOTAL|AGGREGATE|ROUND|ROUNDUP|ROUNDDOWN|LARGE|SMALL|INDEX|CHOOSE|TEXT|DATE|EOMONTH|EDATE|WEEKDAY|LEFT|RIGHT|MID)\s*\(", re.I)


def find_soffice():
    for n in ("soffice", "libreoffice"):
        if shutil.which(n):
            return shutil.which(n)
    for p in (r"C:\Program Files\LibreOffice\program\soffice.exe", "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if os.path.exists(p):
            return p
    return None


def recalc_copy(path: str) -> str | None:
    soffice = find_soffice()
    if not soffice:
        print("LibreOffice not found: skipping recalculation (install LibreOffice for full checks).", file=sys.stderr)
        return None
    outdir = tempfile.mkdtemp(prefix="xlsx_audit_")
    profile = tempfile.mkdtemp(prefix="lo_profile_")
    src = os.path.join(outdir, "src_" + os.path.basename(path))
    shutil.copy(path, src)
    subprocess.run([soffice, f"-env:UserInstallation=file:///{profile.replace(os.sep, '/')}", "--headless",
                    "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", os.path.join(outdir, "out"), src],
                   capture_output=True, timeout=300)
    result = os.path.join(outdir, "out", os.path.basename(src))
    return result if os.path.exists(result) else None


def r1c1_shape(formula: str, row: int) -> str:
    """Rough relative form of a formula so copied-down formulas compare equal."""
    def repl(m):
        col, dollar_r, r = m.group(1), m.group(2), int(m.group(3))
        return f"{col}{dollar_r}{r}" if dollar_r else f"{col}R[{r - row}]"
    return re.sub(r"(\$?[A-Z]{1,3})(\$?)(\d+)", repl, formula)


def audit(path: str, recalc: bool) -> dict:
    wb = load_workbook(path)  # formulas
    report = {"file": path, "sheets": [], "issues": [], "named_ranges": {}}

    def issue(sev, sheet, cell, kind, detail):
        report["issues"].append({"severity": sev, "sheet": sheet, "cell": cell, "type": kind, "detail": detail})

    for name, dn in wb.defined_names.items():
        report["named_ranges"][name] = dn.attr_text
        if "#REF!" in (dn.attr_text or ""):
            issue("high", "-", name, "broken_name", f"Named range points to {dn.attr_text}")

    for ws in wb.worksheets:
        formulas = inputs = 0
        col_shapes: dict[int, dict[str, list[str]]] = {}
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if v is None:
                    continue
                if isinstance(v, str) and v.startswith("="):
                    formulas += 1
                    f = v.upper()
                    if EXTERNAL.search(f):
                        issue("high", ws.title, c.coordinate, "external_link", v[:120])
                    if VOLATILE.search(f):
                        issue("low", ws.title, c.coordinate, "volatile", "Volatile function slows recalculation: " + v[:80])
                    if WHOLE_COL.search(f):
                        issue("low", ws.title, c.coordinate, "whole_column", v[:80])
                    if len(v) > 250:
                        issue("medium", ws.title, c.coordinate, "long_formula", f"{len(v)} characters; split into helper cells")
                    body = re.sub(r'"[^"]*"', "", f)
                    if not SKIP_FUNCS.search(body):
                        nums = [n for n in HARDCODE.findall(body) if n not in ("100", "1000")]
                        if nums:
                            issue("medium", ws.title, c.coordinate, "hardcoded_number",
                                  f"{', '.join(nums)} inside formula {v[:80]} -> move to a labelled input cell")
                    if not re.match(r"^=\s*(SUBTOTAL|AGGREGATE|SUM)\(", f):  # totals rows are expected to differ
                        col_shapes.setdefault(c.column, {}).setdefault(r1c1_shape(f, c.row), []).append(c.coordinate)
                elif isinstance(v, (int, float)):
                    inputs += 1
        for col, shapes in col_shapes.items():
            total = sum(len(v) for v in shapes.values())
            if total >= 4 and len(shapes) > 1:
                main_shape = max(shapes, key=lambda k: len(shapes[k]))
                for shape, cells in shapes.items():
                    if shape != main_shape and len(cells) <= max(1, total // 10):
                        for cc in cells:
                            issue("medium", ws.title, cc, "inconsistent_formula",
                                  f"Differs from the {len(shapes[main_shape])} other formulas in this column")
        report["sheets"].append({"name": ws.title, "hidden": ws.sheet_state != "visible", "dimensions": ws.dimensions,
                                 "formulas": formulas, "numeric_constants": inputs, "charts": len(ws._charts),
                                 "tables": len(ws.tables)})
        if ws.sheet_state != "visible":
            issue("low", ws.title, "-", "hidden_sheet", "Hidden sheet: check it is intentional")

    if recalc:
        copy = recalc_copy(path)
        report["recalculated"] = bool(copy)
        if copy:
            wbv = load_workbook(copy, data_only=True)
            wbf = load_workbook(copy)
            for ws in wbv.worksheets:
                wsf = wbf[ws.title]
                for row in ws.iter_rows():
                    for c in row:
                        fv = wsf[c.coordinate].value
                        is_formula = isinstance(fv, str) and fv.startswith("=")
                        if isinstance(c.value, str) and c.value.strip() in ERRORS:
                            issue("critical", ws.title, c.coordinate, "formula_error", f"{c.value} from {str(fv)[:100]}")
                        elif is_formula and c.value is None:
                            issue("low", ws.title, c.coordinate, "no_value", f"No calculated value for {fv[:80]}")
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    report["issues"].sort(key=lambda i: (order[i["severity"]], i["sheet"], i["cell"]))
    report["summary"] = {k: sum(1 for i in report["issues"] if i["severity"] == k) for k in order}
    return report


def print_report(r: dict):
    print(f"Workbook: {r['file']}")
    for s in r["sheets"]:
        print(f"  - {s['name']}: {s['formulas']} formulas, {s['numeric_constants']} numbers, {s['tables']} tables, "
              f"{s['charts']} charts{' (hidden)' if s['hidden'] else ''}")
    if "recalculated" in r:
        print(f"Recalculated with LibreOffice: {'yes' if r['recalculated'] else 'no'}")
    print(f"Issues: {r['summary']}")
    for i in r["issues"][:200]:
        print(f"  [{i['severity'].upper():8}] {i['sheet']}!{i['cell']}  {i['type']}: {i['detail']}")
    if len(r["issues"]) > 200:
        print(f"  ... {len(r['issues']) - 200} more (use --json)")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file"); ap.add_argument("--recalc", action="store_true"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    r = audit(a.file, a.recalc)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        print_report(r)
    return 1 if r["summary"]["critical"] or r["summary"]["high"] else 0


if __name__ == "__main__":
    sys.exit(main())
