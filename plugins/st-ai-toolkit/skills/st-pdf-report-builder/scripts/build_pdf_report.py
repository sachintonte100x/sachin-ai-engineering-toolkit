#!/usr/bin/env python3
"""st-pdf-report-builder: turn structured Markdown into a designed, print-ready PDF report.

Features: branded cover page, clickable table of contents, PDF bookmarks,
numbered section headings, running header and page-numbered footer,
styled tables with repeating headers, callouts, code blocks, images,
and charts drawn from ```chart JSON blocks (matplotlib).

Requires: reportlab (pip install reportlab); matplotlib for charts.

Usage:
  python build_pdf_report.py report.md -o report.pdf
  python build_pdf_report.py report.md -o report.pdf --accent 0B5394 --no-toc --font-file C:/Windows/Fonts/segoeui.ttf

Front matter (optional):   ---\ntitle: ...\nsubtitle: ...\nauthor: ...\ndate: ...\nheader: ...\n---
Chart block example:
  ```chart
  {"kind": "bar", "title": "Leads by month", "categories": ["Jan","Feb"], "series": [{"name": "Leads", "values": [12, 19]}],
   "ylabel": "Leads", "source": "CRM export"}
  ```
Note: ReportLab does not shape complex scripts. For Hindi/Devanagari reports, build a .docx
(st-word-document-builder) and convert it with LibreOffice:  soffice --headless --convert-to pdf report.docx
"""
from __future__ import annotations

import argparse
import datetime as dt
import io
import json
import os
import re
import sys

try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
    from reportlab.lib.pagesizes import A4, LETTER, landscape
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import cm, inch
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether, ListFlowable, ListItem, NextPageTemplate,
                                    PageBreak, PageTemplate, Paragraph, Preformatted, Spacer, Table, TableStyle)
    from reportlab.platypus.tableofcontents import TableOfContents
except ImportError:  # pragma: no cover
    sys.exit("reportlab is required: pip install reportlab")

DEVANAGARI = re.compile(r"[\u0900-\u097F]")


# ------------------------------------------------------------------ markdown
def parse_front_matter(text):
    meta = {}
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            for line in text[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip().lower()] = v.strip().strip('"')
            text = text[end + 4:].lstrip("\n")
    return meta, text


def parse_blocks(text):
    lines = text.splitlines()
    blocks, para, i = [], [], 0

    def flush():
        if para:
            blocks.append({"type": "p", "text": " ".join(s.strip() for s in para)}); para.clear()

    while i < len(lines):
        line, st = lines[i], lines[i].strip()
        if not st:
            flush(); i += 1; continue
        if st in ("[[pagebreak]]", "\\pagebreak"):
            flush(); blocks.append({"type": "pagebreak"}); i += 1; continue
        if st.startswith("```"):
            flush(); lang = st[3:].strip(); buf = []; i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            blocks.append({"type": "chart" if lang == "chart" else "code", "text": "\n".join(buf)}); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", st)
        if m:
            flush(); blocks.append({"type": "h", "level": len(m.group(1)), "text": m.group(2)}); i += 1; continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", st)
        if m:
            flush(); blocks.append({"type": "img", "alt": m.group(1), "path": m.group(2)}); i += 1; continue
        if st.startswith(">"):
            flush(); q = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q.append(lines[i].strip()[1:].strip()); i += 1
            kind = "NOTE"
            km = re.match(r"^\[!(\w+)\]\s*(.*)$", q[0]) if q else None
            if km:
                kind, q[0] = km.group(1).upper(), km.group(2)
            blocks.append({"type": "callout", "kind": kind, "text": " ".join(x for x in q if x)}); continue
        if st.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                r = lines[i].strip().strip("|")
                if not re.match(r"^\s*:?-{2,}", r):
                    rows.append([c.strip() for c in r.split("|")])
                i += 1
            blocks.append({"type": "table", "rows": rows}); continue
        m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", line)
        if m:
            flush(); items = []
            while i < len(lines):
                mm = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", lines[i])
                if not mm:
                    break
                if items and not mm.group(1) and mm.group(2)[0].isdigit() != items[0]["ordered"]:
                    break  # a top-level switch between bullets and numbers starts a new list
                items.append({"level": min(len(mm.group(1)) // 2, 2), "ordered": mm.group(2)[0].isdigit(), "text": mm.group(3)})
                i += 1
            blocks.append({"type": "list", "items": items}); continue
        if re.match(r"^(-{3,}|\*{3,})$", st):
            flush(); blocks.append({"type": "rule"}); i += 1; continue
        para.append(line); i += 1
    flush()
    return blocks


def inline(text: str, accent: str) -> str:
    """Markdown inline -> ReportLab mini-HTML."""
    t = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\*)", r"<i>\1</i>", t)
    t = re.sub(r"`([^`]+)`", r'<font face="Courier">\1</font>', t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", rf'<link href="\2" color="#{accent}"><u>\1</u></link>', t)
    return t


# ------------------------------------------------------------------ document
class ReportDoc(BaseDocTemplate):
    def __init__(self, path, meta, accent, **kw):
        super().__init__(path, **kw)
        self.meta, self.accent = meta, accent
        self._heading_count = 0

    def beforeDocument(self):
        self._heading_count = 0  # keys must be identical on every multiBuild pass

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and getattr(flowable, "_toc_level", None) is not None:
            level, text = flowable._toc_level, flowable.getPlainText()
            key = f"h{self._heading_count}"; self._heading_count += 1
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, level=level, closed=level > 0)
            self.notify("TOCEntry", (level, text, self.page, key))


def make_styles(font, bold_font, accent, size):
    ss = getSampleStyleSheet()
    acc = colors.HexColor("#" + accent)
    st = {
        "body": ParagraphStyle("body", parent=ss["BodyText"], fontName=font, fontSize=size, leading=size * 1.45,
                               spaceAfter=6, alignment=TA_JUSTIFY),
        "h1": ParagraphStyle("h1", fontName=bold_font, fontSize=19, leading=24, textColor=acc, spaceBefore=14, spaceAfter=8),
        "h2": ParagraphStyle("h2", fontName=bold_font, fontSize=14.5, leading=19, textColor=acc, spaceBefore=12, spaceAfter=6),
        "h3": ParagraphStyle("h3", fontName=bold_font, fontSize=12, leading=16, textColor=colors.HexColor("#333333"),
                             spaceBefore=10, spaceAfter=4),
        "h4": ParagraphStyle("h4", fontName=bold_font, fontSize=11, leading=15, spaceBefore=8, spaceAfter=3),
        "cell": ParagraphStyle("cell", fontName=font, fontSize=size - 1.5, leading=(size - 1.5) * 1.3),
        "cellh": ParagraphStyle("cellh", fontName=bold_font, fontSize=size - 1.5, leading=(size - 1.5) * 1.3, textColor=colors.white),
        "caption": ParagraphStyle("caption", fontName=font, fontSize=8.5, leading=11, alignment=TA_CENTER,
                                  textColor=colors.HexColor("#555555"), spaceAfter=10),
        "code": ParagraphStyle("code", fontName="Courier", fontSize=8.5, leading=11, backColor=colors.HexColor("#F4F4F4"),
                               borderPadding=6, spaceAfter=8),
        "toc_title": ParagraphStyle("toc_title", fontName=bold_font, fontSize=18, textColor=acc, spaceAfter=12),
    }
    return st


def chart_image(spec: dict, width_in: float, accent: str):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    palette = ["#" + accent, "#F39C12", "#2E8B57", "#C0392B", "#8E44AD", "#16A085"]
    fig, ax = plt.subplots(figsize=(width_in, width_in * 0.5), dpi=200)
    cats, series, kind = spec.get("categories", []), spec.get("series", []), spec.get("kind", "bar")
    if kind == "pie":
        vals = series[0]["values"] if series else []
        ax.pie(vals, labels=cats, autopct="%1.0f%%", colors=palette[:len(vals)], startangle=90,
               wedgeprops={"width": 0.45} if spec.get("donut") else None)
        ax.axis("equal")
    else:
        n = max(len(series), 1)
        width = 0.8 / n
        for k, s in enumerate(series):
            xs = [x + (k - (n - 1) / 2) * width for x in range(len(cats))]
            if kind == "line":
                ax.plot(range(len(cats)), s["values"], marker="o", linewidth=2.5, color=palette[k % 6], label=s.get("name"))
            elif kind == "barh":
                ax.barh(xs, s["values"], height=width, color=palette[k % 6], label=s.get("name"))
            else:
                bars = ax.bar(xs, s["values"], width=width, color=palette[k % 6], label=s.get("name"))
                if spec.get("labels", True):
                    ax.bar_label(bars, fontsize=7, padding=2)
        if kind == "barh":
            ax.set_yticks(range(len(cats)), cats)
        else:
            ax.set_xticks(range(len(cats)), cats)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="x" if kind == "barh" else "y", color="#E5E7EB"); ax.set_axisbelow(True)
        if spec.get("ylabel"):
            ax.set_ylabel(spec["ylabel"])
        if n > 1:
            ax.legend(frameon=False, fontsize=8)
    ax.tick_params(labelsize=8)
    if spec.get("title"):
        ax.set_title(spec["title"], fontsize=10, loc="left", fontweight="bold")
    fig.tight_layout()
    buf = io.BytesIO(); fig.savefig(buf, format="png"); plt.close(fig); buf.seek(0)
    return buf


def build(md_path, out, args):
    with open(md_path, encoding="utf-8") as fh:
        meta, body = parse_front_matter(fh.read())
    if DEVANAGARI.search(body):
        print("Warning: Devanagari text found. ReportLab cannot shape Hindi correctly; "
              "use st-word-document-builder + LibreOffice PDF export for Hindi reports.", file=sys.stderr)
    accent = args.accent.lstrip("#").upper()
    font, bold = "Helvetica", "Helvetica-Bold"
    if args.font_file:
        pdfmetrics.registerFont(TTFont("Body", args.font_file)); font = "Body"
        if args.bold_font_file:
            pdfmetrics.registerFont(TTFont("BodyBold", args.bold_font_file)); bold = "BodyBold"
        else:
            bold = "Body"
    st = make_styles(font, bold, accent, args.size)
    page = A4 if args.paper == "a4" else LETTER
    if args.landscape:
        page = landscape(page)
    pw, ph = page
    margin = 2.2 * cm
    title = meta.get("title") or args.title or os.path.splitext(os.path.basename(md_path))[0]
    doc = ReportDoc(out, meta, accent, pagesize=page, leftMargin=margin, rightMargin=margin, topMargin=margin,
                    bottomMargin=margin, title=title, author=meta.get("author") or args.author or "",
                    subject=meta.get("subtitle", ""))
    acc = colors.HexColor("#" + accent)
    header_txt = meta.get("header") or args.header or title

    def on_cover(c, d):
        c.saveState()
        c.setFillColor(acc); c.rect(0, ph * 0.38, pw, ph * 0.62, stroke=0, fill=1)
        c.setFillColor(colors.HexColor("#F39C12")); c.rect(margin, ph * 0.38 - 6, 3 * cm, 6, stroke=0, fill=1)
        c.restoreState()

    def on_page(c, d):
        c.saveState()
        c.setStrokeColor(colors.HexColor("#DDDDDD")); c.setLineWidth(0.5)
        c.line(margin, ph - margin + 14, pw - margin, ph - margin + 14)
        c.setFont(font, 8); c.setFillColor(colors.HexColor("#777777"))
        c.drawString(margin, ph - margin + 18, header_txt[:110])
        c.line(margin, margin - 14, pw - margin, margin - 14)
        footer = meta.get("footer") or args.footer or meta.get("author", "")
        if footer:
            c.drawString(margin, margin - 26, footer[:100])
        c.drawRightString(pw - margin, margin - 26, f"Page {d.page}")
        c.restoreState()

    frame = Frame(margin, margin, pw - 2 * margin, ph - 2 * margin, id="body")
    cover_frame = Frame(margin, margin, pw - 2 * margin, ph - 2 * margin, id="cover")
    doc.addPageTemplates([PageTemplate("cover", [cover_frame], onPage=on_cover),
                          PageTemplate("body", [frame], onPage=on_page)])

    story = []
    white = ParagraphStyle("cw", fontName=bold, fontSize=30, leading=36, textColor=colors.white)
    story += [Spacer(1, ph * 0.22), Paragraph(inline(title, accent), white)]
    if meta.get("subtitle") or args.subtitle:
        story += [Spacer(1, 10), Paragraph(inline(meta.get("subtitle") or args.subtitle, accent),
                                           ParagraphStyle("cs", fontName=font, fontSize=15, leading=20, textColor=colors.HexColor("#DDE6F0")))]
    story.append(Spacer(1, ph * 0.33))
    date = meta.get("date") or args.date or dt.date.today().strftime("%d %B %Y")
    for line in filter(None, [meta.get("author") or args.author, meta.get("organisation") or meta.get("organization"), date]):
        story.append(Paragraph(inline(line, accent), ParagraphStyle("cm", fontName=font, fontSize=11, leading=16)))
    story += [NextPageTemplate("body"), PageBreak()]

    if not args.no_toc:
        toc = TableOfContents()
        toc.levelStyles = [ParagraphStyle("t1", fontName=bold, fontSize=11, leading=16, leftIndent=0),
                           ParagraphStyle("t2", fontName=font, fontSize=10, leading=14, leftIndent=14),
                           ParagraphStyle("t3", fontName=font, fontSize=9, leading=12, leftIndent=28)]
        story += [Paragraph("Contents", st["toc_title"]), toc, PageBreak()]

    counters = [0, 0, 0]
    base = os.path.dirname(os.path.abspath(md_path))
    width = pw - 2 * margin
    for b in parse_blocks(body):
        t = b["type"]
        if t == "h":
            lvl = b["level"]
            text = b["text"]
            if args.number_headings and lvl <= 3:
                counters[lvl - 1] += 1
                for k in range(lvl, 3):
                    counters[k] = 0
                text = ".".join(str(x) for x in counters[:lvl]) + "  " + text
            p = Paragraph(inline(text, accent), st[f"h{min(lvl, 4)}"])
            if lvl <= 3:
                p._toc_level = lvl - 1
            story.append(p)
        elif t == "p":
            story.append(Paragraph(inline(b["text"], accent), st["body"]))
        elif t == "pagebreak":
            story.append(PageBreak())
        elif t == "rule":
            story.append(Table([[""]], colWidths=[width], style=[("LINEBELOW", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC"))]))
        elif t == "list":
            items = [ListItem(Paragraph(inline(it["text"], accent), st["body"]), leftIndent=12 + 14 * it["level"])
                     for it in b["items"]]
            ordered = b["items"][0]["ordered"] if b["items"] else False
            story.append(ListFlowable(items, bulletType="1" if ordered else "bullet", start="1" if ordered else None,
                                      bulletFontSize=8, leftIndent=14, bulletColor=acc))
        elif t == "table":
            rows = b["rows"]; nc = max(len(r) for r in rows)
            data = [[Paragraph(inline(r[c] if c < len(r) else "", accent), st["cellh" if ri == 0 else "cell"])
                     for c in range(nc)] for ri, r in enumerate(rows)]
            tbl = Table(data, colWidths=[width / nc] * nc, repeatRows=1)
            style = [("BACKGROUND", (0, 0), (-1, 0), acc), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                     ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D0D7DE")),
                     ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]
            for ri in range(2, len(rows), 2):
                style.append(("BACKGROUND", (0, ri), (-1, ri), colors.HexColor("#F2F5F9")))
            tbl.setStyle(TableStyle(style))
            story += [tbl, Spacer(1, 10)]
        elif t == "img":
            path = b["path"] if os.path.isabs(b["path"]) else os.path.join(base, b["path"])
            if os.path.exists(path):
                img = Image(path)
                ratio = img.imageHeight / float(img.imageWidth)
                w = min(width, args.image_width * inch)
                img.drawWidth, img.drawHeight = w, w * ratio
                parts = [img] + ([Paragraph(inline(b["alt"], accent), st["caption"])] if b["alt"] else [])
                story.append(KeepTogether(parts))
            else:
                story.append(Paragraph(f'<font color="#C00000">[Image not found: {b["path"]}]</font>', st["body"]))
        elif t == "chart":
            try:
                spec = json.loads(b["text"])
                img = Image(chart_image(spec, 6.5, accent), width=min(width, 6.5 * inch),
                            height=min(width, 6.5 * inch) * 0.5)
                parts = [img]
                if spec.get("source"):
                    parts.append(Paragraph("Source: " + inline(spec["source"], accent), st["caption"]))
                story.append(KeepTogether(parts))
            except (json.JSONDecodeError, KeyError, ImportError) as e:
                story.append(Paragraph(f'<font color="#C00000">[Chart error: {e}]</font>', st["body"]))
        elif t == "callout":
            pal = {"NOTE": ("#EAF2FB", "#2F6FB3"), "TIP": ("#EAF7EE", "#2E8B57"), "WARNING": ("#FFF4E5", "#D98200"),
                   "IMPORTANT": ("#FDECEC", "#C0392B"), "CAUTION": ("#FDECEC", "#C0392B")}
            fill, border = pal.get(b["kind"], pal["NOTE"])
            p = Paragraph(f'<font color="{border}"><b>{b["kind"].title()}:</b></font> ' + inline(b["text"], accent), st["body"])
            box = Table([[p]], colWidths=[width])
            box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(fill)),
                                     ("LINEBEFORE", (0, 0), (0, -1), 3, colors.HexColor(border)),
                                     ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 6),
                                     ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
            story += [box, Spacer(1, 8)]
        elif t == "code":
            story.append(Preformatted(b["text"], st["code"]))
    doc.multiBuild(story)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input"); ap.add_argument("-o", "--output")
    ap.add_argument("--title"); ap.add_argument("--subtitle"); ap.add_argument("--author"); ap.add_argument("--date")
    ap.add_argument("--header"); ap.add_argument("--footer")
    ap.add_argument("--accent", default="1F4E79")
    ap.add_argument("--paper", choices=["a4", "letter"], default="a4"); ap.add_argument("--landscape", action="store_true")
    ap.add_argument("--size", type=float, default=10.5)
    ap.add_argument("--no-toc", action="store_true"); ap.add_argument("--number-headings", action="store_true")
    ap.add_argument("--image-width", type=float, default=6.3, help="Max image width in inches")
    ap.add_argument("--font-file", help="TTF for body text (e.g. a brand font)"); ap.add_argument("--bold-font-file")
    args = ap.parse_args(argv)
    out = args.output or os.path.splitext(args.input)[0] + ".pdf"
    build(args.input, out, args)
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
