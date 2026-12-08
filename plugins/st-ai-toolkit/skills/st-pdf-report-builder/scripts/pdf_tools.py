#!/usr/bin/env python3
"""st-pdf-report-builder: everyday PDF operations in one tool.

Commands:
  info       Page count, size, metadata, encryption, text presence (scanned?), bookmarks
  merge      Combine PDFs:            pdf_tools.py merge a.pdf b.pdf -o all.pdf
  split      Extract page ranges:     pdf_tools.py split in.pdf "1-3,5,8-" -o part.pdf
  burst      One file per page:       pdf_tools.py burst in.pdf -o outdir
  rotate     Rotate pages:            pdf_tools.py rotate in.pdf 90 --pages "2,4" -o out.pdf
  watermark  Diagonal text watermark: pdf_tools.py watermark in.pdf "DRAFT" -o out.pdf
  number     Stamp page numbers:      pdf_tools.py number in.pdf -o out.pdf --start 1
  text       Extract text:            pdf_tools.py text in.pdf -o out.txt [--tables]
  protect    Password-protect:        pdf_tools.py protect in.pdf -o out.pdf   (password asked interactively)
  compress   Lossless compression:    pdf_tools.py compress in.pdf -o out.pdf
  meta       Set metadata:            pdf_tools.py meta in.pdf -o out.pdf --title "..." --author "..."

Requires: pypdf. Optional: reportlab (watermark/number), pdfplumber (--tables).
Input files are never modified; every command writes a new file.
"""
from __future__ import annotations

import argparse
import getpass
import io
import json
import os
import sys

try:
    from pypdf import PdfReader, PdfWriter
except ImportError:  # pragma: no cover
    sys.exit("pypdf is required: pip install pypdf")


def parse_ranges(spec: str, n: int) -> list[int]:
    """'1-3,5,8-' -> zero-based page indexes (bounds-checked)."""
    pages: list[int] = []
    for part in spec.replace(" ", "").split(","):
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            start = int(a) if a else 1
            end = int(b) if b else n
        else:
            start = end = int(part)
        if start < 1 or end > n or start > end:
            raise SystemExit(f"Range '{part}' is outside 1-{n}")
        pages.extend(range(start - 1, end))
    return pages


def out_path(args, suffix: str) -> str:
    if args.output:
        return args.output
    base = os.path.splitext(args.input if hasattr(args, "input") else args.inputs[0])[0]
    return f"{base}_{suffix}.pdf"


def overlay_page(width: float, height: float, draw) -> "PdfReader":
    try:
        from reportlab.pdfgen import canvas
    except ImportError:
        raise SystemExit("reportlab is required for this command: pip install reportlab")
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(width, height))
    draw(c, width, height)
    c.save(); buf.seek(0)
    return PdfReader(buf).pages[0]


def cmd_info(a):
    r = PdfReader(a.input)
    if r.is_encrypted:
        print(json.dumps({"file": a.input, "encrypted": True})); return 0
    first = r.pages[0].mediabox
    sample = "".join((p.extract_text() or "") for p in r.pages[:3]).strip()
    info = {
        "file": a.input, "pages": len(r.pages), "encrypted": False,
        "page_size_pt": [round(float(first.width)), round(float(first.height))],
        "metadata": {k.lstrip("/"): str(v) for k, v in (r.metadata or {}).items()},
        "has_text_layer": bool(sample),
        "likely_scanned": not bool(sample),
        "bookmarks": len(r.outline) if r.outline else 0,
        "size_kb": round(os.path.getsize(a.input) / 1024, 1),
    }
    print(json.dumps(info, indent=2, ensure_ascii=False))
    return 0


def cmd_merge(a):
    w = PdfWriter()
    for f in a.inputs:
        for p in PdfReader(f).pages:
            w.add_page(p)
        if a.bookmarks:
            w.add_outline_item(os.path.splitext(os.path.basename(f))[0], len(w.pages) - len(PdfReader(f).pages))
    out = a.output or "merged.pdf"
    w.write(out); print(f"Wrote {out} ({len(w.pages)} pages)"); return 0


def cmd_split(a):
    r = PdfReader(a.input); w = PdfWriter()
    for i in parse_ranges(a.ranges, len(r.pages)):
        w.add_page(r.pages[i])
    out = out_path(a, "pages"); w.write(out); print(f"Wrote {out} ({len(w.pages)} pages)"); return 0


def cmd_burst(a):
    r = PdfReader(a.input); outdir = a.output or os.path.splitext(a.input)[0] + "_pages"
    os.makedirs(outdir, exist_ok=True)
    for i, p in enumerate(r.pages, 1):
        w = PdfWriter(); w.add_page(p); w.write(os.path.join(outdir, f"page-{i:03d}.pdf"))
    print(f"Wrote {len(r.pages)} files to {outdir}"); return 0


def cmd_rotate(a):
    r = PdfReader(a.input); w = PdfWriter(clone_from=r)  # edit pages attached to the writer (pypdf 5-7)
    targets = set(parse_ranges(a.pages, len(r.pages))) if a.pages else set(range(len(r.pages)))
    for i, p in enumerate(w.pages):
        if i in targets:
            p.rotate(a.degrees)
    out = out_path(a, "rotated"); w.write(out); print(f"Wrote {out}"); return 0


def cmd_watermark(a):
    r = PdfReader(a.input); w = PdfWriter(clone_from=r)
    for p in w.pages:
        pw, ph = float(p.mediabox.width), float(p.mediabox.height)

        def draw(c, W, H):
            c.setFillColorRGB(0.6, 0.6, 0.6, alpha=a.opacity)
            c.setFont("Helvetica-Bold", a.size)
            c.translate(W / 2, H / 2); c.rotate(45)
            c.drawCentredString(0, 0, a.text)
        p.merge_page(overlay_page(pw, ph, draw))
    out = out_path(a, "watermarked"); w.write(out); print(f"Wrote {out}"); return 0


def cmd_number(a):
    r = PdfReader(a.input); w = PdfWriter(clone_from=r); total = len(r.pages)
    for i, p in enumerate(w.pages):
        pw, ph = float(p.mediabox.width), float(p.mediabox.height)
        n = i + a.start

        def draw(c, W, H, n=n):
            c.setFont("Helvetica", 9); c.setFillColorRGB(0.3, 0.3, 0.3)
            label = a.format.format(n=n, total=total + a.start - 1)
            c.drawCentredString(W / 2, 18, label)
        if i >= a.skip:
            p.merge_page(overlay_page(pw, ph, draw))
    out = out_path(a, "numbered"); w.write(out); print(f"Wrote {out}"); return 0


def cmd_text(a):
    out = a.output or os.path.splitext(a.input)[0] + ".txt"
    chunks = []
    if a.tables:
        try:
            import pdfplumber
        except ImportError:
            raise SystemExit("pdfplumber is required for --tables: pip install pdfplumber")
        with pdfplumber.open(a.input) as pdf:
            for i, page in enumerate(pdf.pages, 1):
                chunks.append(f"===== Page {i} =====\n{page.extract_text() or ''}")
                for t, table in enumerate(page.extract_tables(), 1):
                    chunks.append(f"--- Table {i}.{t} ---")
                    chunks += [" | ".join(c or "" for c in row) for row in table]
    else:
        for i, p in enumerate(PdfReader(a.input).pages, 1):
            chunks.append(f"===== Page {i} =====\n{p.extract_text() or ''}")
    text = "\n".join(chunks)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    if not text.replace("=", "").replace("Page", "").strip(" \n0123456789"):
        print("No text layer found: the PDF is probably scanned. Run OCR first (e.g. ocrmypdf in.pdf out.pdf).", file=sys.stderr)
    print(f"Wrote {out}"); return 0


def cmd_protect(a):
    pwd = a.password or getpass.getpass("New password: ")
    if not pwd:
        raise SystemExit("Empty password.")
    r = PdfReader(a.input); w = PdfWriter(clone_from=r)
    w.encrypt(user_password=pwd, algorithm="AES-256")
    out = out_path(a, "protected"); w.write(out); print(f"Wrote {out} (AES-256)"); return 0


def cmd_compress(a):
    r = PdfReader(a.input); w = PdfWriter(clone_from=r)
    for p in w.pages:
        p.compress_content_streams()
    try:
        w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    except TypeError:  # older pypdf
        w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    out = out_path(a, "compressed"); w.write(out)
    before, after = os.path.getsize(a.input), os.path.getsize(out)
    print(f"Wrote {out}: {before/1024:.0f} KB -> {after/1024:.0f} KB"); return 0


def cmd_meta(a):
    r = PdfReader(a.input); w = PdfWriter(clone_from=r)
    md = {k: v for k, v in {"/Title": a.title, "/Author": a.author, "/Subject": a.subject, "/Keywords": a.keywords}.items() if v}
    w.add_metadata(md)
    out = out_path(a, "meta"); w.write(out); print(f"Wrote {out}"); return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, fn, *, multi=False):
        p = sub.add_parser(name)
        if multi:
            p.add_argument("inputs", nargs="+")
        else:
            p.add_argument("input")
        p.add_argument("-o", "--output")
        p.set_defaults(fn=fn)
        return p

    add("info", cmd_info)
    add("merge", cmd_merge, multi=True).add_argument("--bookmarks", action="store_true", help="Add a bookmark per source file")
    add("split", cmd_split).add_argument("ranges")
    add("burst", cmd_burst)
    p = add("rotate", cmd_rotate); p.add_argument("degrees", type=int, choices=[90, 180, 270]); p.add_argument("--pages")
    p = add("watermark", cmd_watermark); p.add_argument("text"); p.add_argument("--size", type=int, default=60)
    p.add_argument("--opacity", type=float, default=0.18)
    p = add("number", cmd_number); p.add_argument("--start", type=int, default=1); p.add_argument("--skip", type=int, default=0,
                                                                                               help="Leave the first N pages unnumbered")
    p.add_argument("--format", default="Page {n} of {total}")
    add("text", cmd_text).add_argument("--tables", action="store_true")
    add("protect", cmd_protect).add_argument("--password", help="Avoid on shared machines; prompts if omitted")
    add("compress", cmd_compress)
    p = add("meta", cmd_meta)
    for k in ("title", "author", "subject", "keywords"):
        p.add_argument(f"--{k}")
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
