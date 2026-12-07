#!/usr/bin/env python3
"""Render an Office file (pptx, docx, xlsx) or PDF to PNG page images and one contact sheet,
so the layout can be checked visually before delivery.

Requires LibreOffice (soffice) for Office files, and pdftoppm (poppler) or PyMuPDF for PDF->PNG.
Pillow is optional (for the contact sheet).

Usage:
  python preview_office.py deck.pptx            # -> deck_preview/page-1.png ... + contact_sheet.png
  python preview_office.py report.pdf --dpi 60
"""
from __future__ import annotations

import argparse
import glob
import os
import shutil
import subprocess
import sys
import tempfile


def find_soffice() -> str | None:
    for name in ("soffice", "libreoffice"):
        path = shutil.which(name)
        if path:
            return path
    for path in (r"C:\Program Files\LibreOffice\program\soffice.exe", r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
                 "/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        if os.path.exists(path):
            return path
    return None


def to_pdf(path: str, outdir: str) -> str:
    if path.lower().endswith(".pdf"):
        return path
    soffice = find_soffice()
    if not soffice:
        raise SystemExit("LibreOffice not found. Install it from https://www.libreoffice.org to preview Office files.")
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([soffice, f"-env:UserInstallation=file:///{profile.replace(os.sep, '/')}", "--headless",
                        "--convert-to", "pdf", "--outdir", outdir, path], check=True, capture_output=True, timeout=240)
    pdf = os.path.join(outdir, os.path.splitext(os.path.basename(path))[0] + ".pdf")
    if not os.path.exists(pdf):
        raise SystemExit("Conversion to PDF failed.")
    return pdf


def pdf_to_png(pdf: str, outdir: str, dpi: int) -> list[str]:
    if shutil.which("pdftoppm"):
        subprocess.run(["pdftoppm", "-r", str(dpi), "-png", pdf, os.path.join(outdir, "page")], check=True)
    else:
        try:
            import fitz  # PyMuPDF
        except ImportError:
            raise SystemExit("Install poppler (pdftoppm) or PyMuPDF (pip install pymupdf) to render pages.")
        doc = fitz.open(pdf)
        for i, page in enumerate(doc, 1):
            page.get_pixmap(dpi=dpi).save(os.path.join(outdir, f"page-{i}.png"))
    return sorted(glob.glob(os.path.join(outdir, "page-*.png")), key=lambda p: int(p.rsplit("-", 1)[1].split(".")[0]))


def contact_sheet(pages: list[str], out: str, cols: int = 4) -> str | None:
    try:
        from PIL import Image
    except ImportError:
        return None
    ims = [Image.open(p) for p in pages]
    if not ims:
        return None
    w = max(i.width for i in ims); h = max(i.height for i in ims)
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w + (cols + 1) * 10, rows * h + (rows + 1) * 10), (200, 200, 200))
    for k, im in enumerate(ims):
        sheet.paste(im, (10 + (k % cols) * (w + 10), 10 + (k // cols) * (h + 10)))
    sheet.save(out)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--dpi", type=int, default=50)
    ap.add_argument("--outdir")
    args = ap.parse_args(argv)
    outdir = args.outdir or os.path.splitext(args.file)[0] + "_preview"
    os.makedirs(outdir, exist_ok=True)
    pdf = to_pdf(os.path.abspath(args.file), outdir)
    pages = pdf_to_png(pdf, outdir, args.dpi)
    sheet = contact_sheet(pages, os.path.join(outdir, "contact_sheet.png"))
    print(f"{len(pages)} page(s) rendered to {outdir}" + (f"; contact sheet: {sheet}" if sheet else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
