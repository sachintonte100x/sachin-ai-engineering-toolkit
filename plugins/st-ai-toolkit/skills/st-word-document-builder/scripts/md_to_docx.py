#!/usr/bin/env python3
"""st-word-document-builder: convert structured Markdown into a professional Word (.docx) file.

Features: cover page, automatic table of contents field, styled headings,
bullet/numbered lists (3 levels), tables with shaded repeating header rows,
images, callouts, code blocks, hyperlinks, page breaks, header text,
"Page X of Y" footer, A4/Letter, and correct fonts for Hindi (Devanagari).

Requires: python-docx  (pip install python-docx)

Usage:
  python md_to_docx.py report.md -o report.docx --toc
  python md_to_docx.py report.md -o report.docx --accent 0B5394 --font Calibri --hindi-font "Nirmala UI"

Markdown front matter (optional, at the very top):
  ---
  title: Market Study
  subtitle: Digital services in Madhya Pradesh
  author: Sachin Tonte
  date: 2026-12-07
  header: Confidential draft
  ---

Special lines:  [[pagebreak]]   > [!NOTE] text   ![alt](image.png)
After opening in Word, press Ctrl+A then F9 to refresh the table of contents.
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys

try:
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Inches, Pt, RGBColor
except ImportError:  # pragma: no cover
    sys.exit("python-docx is required: pip install python-docx")

DEVANAGARI = re.compile(r"[ऀ-ॿ]")
INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\))")


# ---------------------------------------------------------------- parsing
def parse_front_matter(text: str) -> tuple[dict, str]:
    meta: dict = {}
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            for line in text[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip().lower()] = v.strip().strip('"')
            text = text[end + 4:].lstrip("\n")
    return meta, text


def parse_blocks(text: str) -> list[dict]:
    """Turn Markdown into a list of block dicts."""
    lines = text.splitlines()
    blocks: list[dict] = []
    i = 0
    para: list[str] = []

    def flush():
        if para:
            blocks.append({"type": "p", "text": " ".join(s.strip() for s in para)})
            para.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            flush(); i += 1; continue
        if stripped in ("[[pagebreak]]", "\\pagebreak", "<!-- pagebreak -->"):
            flush(); blocks.append({"type": "pagebreak"}); i += 1; continue
        if stripped.startswith("```"):
            flush()
            lang = stripped[3:].strip()
            code = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i]); i += 1
            blocks.append({"type": "code", "lang": lang, "text": "\n".join(code)})
            i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            flush(); blocks.append({"type": "h", "level": len(m.group(1)), "text": m.group(2).strip()}); i += 1; continue
        if re.match(r"^(-{3,}|\*{3,})$", stripped):
            flush(); blocks.append({"type": "rule"}); i += 1; continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", stripped)
        if m:
            flush(); blocks.append({"type": "img", "alt": m.group(1), "path": m.group(2)}); i += 1; continue
        if stripped.startswith(">"):
            flush()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip()); i += 1
            kind = "NOTE"
            km = re.match(r"^\[!(\w+)\]\s*(.*)$", quote[0]) if quote else None
            if km:
                kind = km.group(1).upper(); quote[0] = km.group(2)
            blocks.append({"type": "callout", "kind": kind, "text": " ".join(q for q in quote if q)})
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = lines[i].strip().strip("|")
                if not re.match(r"^\s*:?-{2,}", row):
                    rows.append([c.strip() for c in row.split("|")])
                i += 1
            blocks.append({"type": "table", "rows": rows})
            continue
        m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", line)
        if m:
            flush()
            items = []
            while i < len(lines):
                mm = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", lines[i])
                if not mm:
                    break
                if items and not mm.group(1) and mm.group(2)[0].isdigit() != items[0]["ordered"]:
                    break  # a top-level switch between bullets and numbers starts a new list
                level = min(len(mm.group(1).replace("\t", "  ")) // 2, 2)
                items.append({"level": level, "ordered": mm.group(2)[0].isdigit(), "text": mm.group(3)})
                i += 1
            blocks.append({"type": "list", "items": items})
            continue
        para.append(line)
        i += 1
    flush()
    return blocks


# ---------------------------------------------------------------- docx helpers
def set_cell_shading(cell, hex_color: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def set_paragraph_shading(paragraph, hex_color: str, border_color: str | None = None) -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_color)
    p_pr.append(shd)
    if border_color:
        borders = OxmlElement("w:pBdr")
        left = OxmlElement("w:left")
        for k, v in (("val", "single"), ("sz", "24"), ("space", "8"), ("color", border_color)):
            left.set(qn(f"w:{k}"), v)
        borders.append(left)
        p_pr.append(borders)


def add_field(run, instr: str, placeholder: str = "1") -> None:
    for tag, attr in (("w:fldChar", "begin"), ("w:instrText", instr), ("w:fldChar", "separate"), ("w:t", placeholder), ("w:fldChar", "end")):
        el = OxmlElement(tag)
        if tag == "w:fldChar":
            el.set(qn("w:fldCharType"), attr)
        else:
            if tag == "w:instrText":
                el.set(qn("xml:space"), "preserve")
            el.text = attr
        run._r.append(el)


def set_run_fonts(run, font: str, hindi_font: str) -> None:
    r_pr = run._r.get_or_add_rPr()
    fonts = r_pr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts"); r_pr.insert(0, fonts)
    fonts.set(qn("w:ascii"), font); fonts.set(qn("w:hAnsi"), font); fonts.set(qn("w:cs"), hindi_font)
    if DEVANAGARI.search(run.text or ""):
        lang = OxmlElement("w:lang"); lang.set(qn("w:bidi"), "hi-IN"); r_pr.append(lang)


def add_hyperlink(paragraph, url: str, text: str, color: str) -> None:
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    link = OxmlElement("w:hyperlink"); link.set(qn("r:id"), r_id)
    run = OxmlElement("w:r"); r_pr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), color); r_pr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); r_pr.append(u)
    run.append(r_pr)
    t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); run.append(t)
    link.append(run)
    paragraph._p.append(link)


class Builder:
    def __init__(self, args, meta: dict):
        self.args = args
        self.meta = meta
        self.accent = args.accent.lstrip("#").upper()
        self.doc = Document(args.template) if args.template else Document()
        self._setup()

    # ---- setup
    def _setup(self):
        a, d = self.args, self.doc
        sec = d.sections[0]
        if a.paper == "letter":
            sec.page_width, sec.page_height = Inches(8.5), Inches(11)
        else:
            sec.page_width, sec.page_height = Cm(21), Cm(29.7)
        if a.landscape:
            sec.orientation = WD_ORIENT.LANDSCAPE
            sec.page_width, sec.page_height = sec.page_height, sec.page_width
        for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
            setattr(sec, side, Cm(2.3))
        normal = d.styles["Normal"]
        normal.font.name = a.font
        normal.font.size = Pt(a.size)
        r_pr = normal.element.get_or_add_rPr()
        fonts = r_pr.find(qn("w:rFonts"))
        if fonts is None:
            fonts = OxmlElement("w:rFonts"); r_pr.insert(0, fonts)
        fonts.set(qn("w:cs"), a.hindi_font)
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.line_spacing = 1.15
        color = RGBColor.from_string(self.accent)
        for lvl, size in ((1, 18), (2, 14), (3, 12), (4, 11)):
            st = d.styles[f"Heading {lvl}"]
            st.font.name = a.heading_font or a.font
            st.font.size = Pt(size)
            st.font.bold = True
            st.font.color.rgb = color
            st.paragraph_format.space_before = Pt(18 if lvl == 1 else 12)
            st.paragraph_format.space_after = Pt(6)
            st.paragraph_format.keep_with_next = True
        # header / footer
        header_text = self.meta.get("header") or a.header
        if header_text:
            hp = sec.header.paragraphs[0]
            hp.text = header_text
            hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            for r in hp.runs:
                r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
        fp = sec.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        left = self.meta.get("footer") or a.footer
        if left:
            fp.add_run(left + "    ").font.size = Pt(8)
        for txt, field in (("Page ", None), (None, "PAGE"), (" of ", None), (None, "NUMPAGES")):
            run = fp.add_run(txt or "")
            run.font.size = Pt(8)
            if field:
                add_field(run, field)

    # ---- text
    def add_inline(self, paragraph, text: str, base_bold=False, base_italic=False, size=None, color=None):
        for part in INLINE.split(text):
            if not part:
                continue
            bold, italic, code = base_bold, base_italic, False
            if part.startswith("**") and part.endswith("**"):
                part, bold = part[2:-2], True
            elif part.startswith("`") and part.endswith("`"):
                part, code = part[1:-1], True
            elif part.startswith("*") and part.endswith("*") and len(part) > 2:
                part, italic = part[1:-1], True
            elif part.startswith("["):
                m = re.match(r"^\[([^\]]+)\]\(([^)]+)\)$", part)
                if m:
                    add_hyperlink(paragraph, m.group(2), m.group(1), self.accent)
                    continue
            run = paragraph.add_run(part)
            run.bold, run.italic = bold, italic
            if size:
                run.font.size = Pt(size)
            if color:
                run.font.color.rgb = RGBColor.from_string(color)
            if code:
                run.font.name = "Consolas"; run.font.size = Pt(self.args.size - 1)
            else:
                set_run_fonts(run, self.args.font, self.args.hindi_font)

    def cover(self):
        title = self.meta.get("title") or self.args.title
        if not title:
            return
        d = self.doc
        for _ in range(6):
            d.add_paragraph()
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        self.add_inline(p, title, base_bold=True, size=30, color=self.accent)
        sub = self.meta.get("subtitle") or self.args.subtitle
        if sub:
            p = d.add_paragraph(); self.add_inline(p, sub, size=15, color="555555")
        bar = d.add_paragraph(); set_paragraph_shading(bar, self.accent); bar.paragraph_format.space_after = Pt(18)
        bar.add_run(" ").font.size = Pt(4)
        author = self.meta.get("author") or self.args.author
        date = self.meta.get("date") or self.args.date or dt.date.today().strftime("%d %B %Y")
        for line in filter(None, [author, date, self.meta.get("organisation") or self.meta.get("organization")]):
            p = d.add_paragraph(); self.add_inline(p, line, size=11, color="333333")
        d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def toc(self):
        d = self.doc
        p = d.add_paragraph(); self.add_inline(p, self.args.toc_title, base_bold=True, size=16, color=self.accent)
        run = d.add_paragraph().add_run()
        add_field(run, 'TOC \\o "1-3" \\h \\z \\u', "Right-click here and choose Update Field (or press Ctrl+A, F9) to build the contents.")
        d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def block(self, b: dict, base_dir: str):
        d, t = self.doc, b["type"]
        if t == "h":
            p = d.add_heading(level=min(b["level"], 4))
            self.add_inline(p, b["text"])
        elif t == "p":
            p = d.add_paragraph(); self.add_inline(p, b["text"])
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if self.args.justify else None
        elif t == "pagebreak":
            d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif t == "rule":
            p = d.add_paragraph(); p_pr = p._p.get_or_add_pPr(); borders = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            for k, v in (("val", "single"), ("sz", "6"), ("space", "1"), ("color", "BBBBBB")):
                bottom.set(qn(f"w:{k}"), v)
            borders.append(bottom); p_pr.append(borders)
        elif t == "list":
            for it in b["items"]:
                style = "List Number" if it["ordered"] else "List Bullet"
                if it["level"]:
                    style += f" {it['level'] + 1}"
                try:
                    p = d.add_paragraph(style=style)
                except KeyError:
                    p = d.add_paragraph(style="List Number" if it["ordered"] else "List Bullet")
                self.add_inline(p, it["text"])
        elif t == "table":
            rows = b["rows"]
            cols = max(len(r) for r in rows)
            table = d.add_table(rows=len(rows), cols=cols)
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            for ri, row in enumerate(rows):
                for ci in range(cols):
                    cell = table.cell(ri, ci)
                    cell.text = ""
                    p = cell.paragraphs[0]
                    val = row[ci] if ci < len(row) else ""
                    if ri == 0:
                        self.add_inline(p, val, base_bold=True, color="FFFFFF", size=self.args.size - 1)
                        set_cell_shading(cell, self.accent)
                    else:
                        self.add_inline(p, val, size=self.args.size - 1)
                        if ri % 2 == 0:
                            set_cell_shading(cell, "F2F5F9")
                        if re.match(r"^[-+₹$€£]?\s?[\d,.]+%?$", val):
                            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            tr_pr = table.rows[0]._tr.get_or_add_trPr()
            hdr = OxmlElement("w:tblHeader"); hdr.set(qn("w:val"), "true"); tr_pr.append(hdr)
            d.add_paragraph()
        elif t == "img":
            path = b["path"] if os.path.isabs(b["path"]) else os.path.join(base_dir, b["path"])
            if os.path.exists(path):
                d.add_picture(path, width=Inches(self.args.image_width))
                d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
                if b["alt"]:
                    cap = d.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    self.add_inline(cap, b["alt"], base_italic=True, size=9, color="555555")
            else:
                p = d.add_paragraph(); self.add_inline(p, f"[Image not found: {b['path']}]", base_italic=True, color="C00000")
        elif t == "callout":
            colors = {"NOTE": ("EAF2FB", "2F6FB3"), "TIP": ("EAF7EE", "2E8B57"), "WARNING": ("FFF4E5", "D98200"),
                      "IMPORTANT": ("FDECEC", "C0392B"), "CAUTION": ("FDECEC", "C0392B")}
            fill, border = colors.get(b["kind"], colors["NOTE"])
            p = d.add_paragraph(); set_paragraph_shading(p, fill, border)
            self.add_inline(p, b["kind"].title() + ": ", base_bold=True, color=border)
            self.add_inline(p, b["text"])
        elif t == "code":
            for ln in (b["text"].splitlines() or [""]):
                p = d.add_paragraph(); set_paragraph_shading(p, "F4F4F4")
                p.paragraph_format.space_after = Pt(0)
                r = p.add_run(ln or " "); r.font.name = "Consolas"; r.font.size = Pt(9)
            d.add_paragraph()

    def build(self, blocks: list[dict], base_dir: str, out: str):
        self.cover()
        if self.args.toc:
            self.toc()
        for b in blocks:
            self.block(b, base_dir)
        core = self.doc.core_properties
        core.title = self.meta.get("title") or self.args.title or ""
        core.author = self.meta.get("author") or self.args.author or ""
        core.subject = self.meta.get("subtitle") or ""
        self.doc.save(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="Markdown file")
    ap.add_argument("-o", "--output", help="Output .docx (default: same name)")
    ap.add_argument("--title"); ap.add_argument("--subtitle"); ap.add_argument("--author"); ap.add_argument("--date")
    ap.add_argument("--header", help="Small text at the top right of every page")
    ap.add_argument("--footer", help="Text before the page number in the footer")
    ap.add_argument("--toc", action="store_true", help="Insert a table of contents after the cover")
    ap.add_argument("--toc-title", default="Contents")
    ap.add_argument("--font", default="Calibri"); ap.add_argument("--heading-font")
    ap.add_argument("--hindi-font", default="Nirmala UI", help="Font for Devanagari text (Windows: Nirmala UI; Linux: Noto Sans Devanagari)")
    ap.add_argument("--size", type=float, default=11)
    ap.add_argument("--accent", default="1F4E79", help="Hex colour for headings, table headers, links")
    ap.add_argument("--paper", choices=["a4", "letter"], default="a4")
    ap.add_argument("--landscape", action="store_true")
    ap.add_argument("--justify", action="store_true")
    ap.add_argument("--image-width", type=float, default=6.0, help="Image width in inches")
    ap.add_argument("--template", help="Existing .docx whose styles to reuse (company template)")
    args = ap.parse_args(argv)
    with open(args.input, encoding="utf-8") as fh:
        meta, body = parse_front_matter(fh.read())
    out = args.output or os.path.splitext(args.input)[0] + ".docx"
    Builder(args, meta).build(parse_blocks(body), os.path.dirname(os.path.abspath(args.input)), out)
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
