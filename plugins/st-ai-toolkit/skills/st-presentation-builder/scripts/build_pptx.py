#!/usr/bin/env python3
"""st-presentation-builder: build a designed, editable PowerPoint deck from a JSON outline.

Slide types: title, agenda, section, bullets, two_column, stats, chart, table,
image, quote, timeline, comparison, closing. Charts are native PowerPoint
charts (editable data). Every slide can carry speaker notes.

Requires: python-pptx  (pip install python-pptx)

Usage:
  python build_pptx.py deck.json -o deck.pptx

Minimal deck.json:
{
  "title": "Digital Growth Plan 2027",
  "theme": {"primary": "1F4E79", "accent": "F39C12", "background": "FFFFFF", "text": "222222",
            "font_heading": "Segoe UI Semibold", "font_body": "Segoe UI"},
  "footer": "Sachin Tonte | sachintonte.in",
  "slides": [
    {"type": "title", "title": "Digital Growth Plan", "subtitle": "For small businesses", "notes": "Welcome everyone"},
    {"type": "bullets", "title": "Why now", "bullets": ["Point one", ["sub point"], "Point two"]},
    {"type": "stats", "title": "Key numbers", "stats": [{"value": "63%", "label": "search on mobile"}]},
    {"type": "chart", "title": "Leads by month", "chart": {"kind": "column", "categories": ["Jan","Feb"],
        "series": [{"name": "Leads", "values": [12, 19]}], "number_format": "0"}},
    {"type": "closing", "title": "Thank you", "subtitle": "Questions?"}
  ]
}
"""
from __future__ import annotations

import argparse
import json
import os
import sys

try:
    from pptx import Presentation
    from pptx.chart.data import CategoryChartData
    from pptx.dml.color import RGBColor
    from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.util import Emu, Inches, Pt
except ImportError:  # pragma: no cover
    sys.exit("python-pptx is required: pip install python-pptx")

W, H = Inches(13.333), Inches(7.5)
CHARTS = {
    "column": XL_CHART_TYPE.COLUMN_CLUSTERED, "stacked_column": XL_CHART_TYPE.COLUMN_STACKED,
    "bar": XL_CHART_TYPE.BAR_CLUSTERED, "line": XL_CHART_TYPE.LINE_MARKERS, "pie": XL_CHART_TYPE.PIE,
    "doughnut": XL_CHART_TYPE.DOUGHNUT, "area": XL_CHART_TYPE.AREA,
}
DEFAULT_THEME = {"primary": "1F4E79", "accent": "F39C12", "background": "FFFFFF", "text": "222222",
                 "muted": "6B7280", "light": "EEF3F8", "font_heading": "Segoe UI Semibold", "font_body": "Segoe UI",
                 "palette": ["1F4E79", "F39C12", "2E8B57", "C0392B", "8E44AD", "16A085"]}


def rgb(hex_str: str) -> RGBColor:
    return RGBColor.from_string(hex_str.lstrip("#").upper())


class Deck:
    def __init__(self, spec: dict, base_dir: str):
        self.spec = spec
        self.base = base_dir
        self.t = {**DEFAULT_THEME, **spec.get("theme", {})}
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = W, H
        self.blank = self.prs.slide_layouts[6]
        self.count = 0

    # ---------- primitives
    def new_slide(self, dark: bool = False):
        s = self.prs.slides.add_slide(self.blank)
        bg = s.background.fill
        bg.solid()
        bg.fore_color.rgb = rgb(self.t["primary"] if dark else self.t["background"])
        self.count += 1
        return s

    def text(self, slide, x, y, w, h, text, size=18, bold=False, color=None, font=None, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, italic=False):
        box = slide.shapes.add_textbox(x, y, w, h)
        tf = box.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = Inches(0.05)
        lines = text if isinstance(text, list) else [text]
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            r = p.add_run()
            r.text = str(line)
            r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
            r.font.name = font or self.t["font_body"]
            r.font.color.rgb = rgb(color or self.t["text"])
        return box

    def rect(self, slide, x, y, w, h, color, shape=MSO_SHAPE.RECTANGLE):
        sh = slide.shapes.add_shape(shape, x, y, w, h)
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(color)
        sh.line.fill.background()
        sh.shadow.inherit = False
        return sh

    def header(self, slide, title, kicker=None):
        self.rect(slide, 0, 0, Inches(0.18), H, self.t["primary"])
        if kicker:
            self.text(slide, Inches(0.7), Inches(0.35), Inches(11), Inches(0.4), kicker.upper(), 12, True, self.t["accent"])
        self.text(slide, Inches(0.7), Inches(0.6 if kicker else 0.45), Inches(11.9), Inches(0.9), title, 30, True,
                  self.t["primary"], self.t["font_heading"])

    def footer(self, slide, dark=False):
        col = "FFFFFF" if dark else self.t["muted"]
        if self.spec.get("footer"):
            self.text(slide, Inches(0.7), Inches(7.0), Inches(9), Inches(0.35), self.spec["footer"], 10, color=col)
        if self.spec.get("slide_numbers", True):
            self.text(slide, Inches(11.8), Inches(7.0), Inches(0.9), Inches(0.35), str(self.count), 10, color=col,
                      align=PP_ALIGN.RIGHT)

    def notes(self, slide, s):
        if s.get("notes"):
            slide.notes_slide.notes_text_frame.text = s["notes"]

    def image_path(self, p):
        if not p:
            return None
        full = p if os.path.isabs(p) else os.path.join(self.base, p)
        return full if os.path.exists(full) else None

    # ---------- slide types
    def s_title(self, s):
        sl = self.new_slide(dark=True)
        img = self.image_path(s.get("image"))
        if img:
            sl.shapes.add_picture(img, Inches(7.4), 0, height=H)
            self.rect(sl, 0, 0, Inches(7.6), H, self.t["primary"])
        self.rect(sl, Inches(0.8), Inches(2.3), Inches(1.2), Inches(0.1), self.t["accent"])
        self.text(sl, Inches(0.8), Inches(2.6), Inches(6.4 if img else 11.5), Inches(2), s.get("title", ""), 44, True,
                  "FFFFFF", self.t["font_heading"])
        if s.get("subtitle"):
            self.text(sl, Inches(0.8), Inches(4.5), Inches(6.4 if img else 11.5), Inches(1), s["subtitle"], 20, color="DDE6F0")
        meta = " · ".join(filter(None, [s.get("presenter"), s.get("date")]))
        if meta:
            self.text(sl, Inches(0.8), Inches(6.3), Inches(8), Inches(0.5), meta, 14, color="DDE6F0")
        return sl, True

    def s_section(self, s):
        sl = self.new_slide(dark=True)
        if s.get("number"):
            self.text(sl, Inches(0.8), Inches(2.0), Inches(3), Inches(1.4), str(s["number"]).zfill(2), 72, True, self.t["accent"])
        self.text(sl, Inches(0.8), Inches(3.4), Inches(11.5), Inches(1.4), s.get("title", ""), 40, True, "FFFFFF",
                  self.t["font_heading"])
        if s.get("subtitle"):
            self.text(sl, Inches(0.8), Inches(4.7), Inches(11.5), Inches(1), s["subtitle"], 18, color="DDE6F0")
        return sl, True

    def _bullet_box(self, sl, x, y, w, h, bullets, size=20):
        box = sl.shapes.add_textbox(x, y, w, h)
        tf = box.text_frame; tf.word_wrap = True
        first = True

        def add(item, level):
            nonlocal first
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.level = level
            p.space_after = Pt(10 if level == 0 else 4)
            r = p.add_run()
            r.text = ("•  " if level == 0 else "–  ") + str(item)
            r.font.size = Pt(size if level == 0 else size - 4)
            r.font.name = self.t["font_body"]
            r.font.color.rgb = rgb(self.t["text"] if level == 0 else self.t["muted"])

        for item in bullets:
            if isinstance(item, list):
                for sub in item:
                    add(sub, 1)
            else:
                add(item, 0)
        return box

    def s_bullets(self, s):
        sl = self.new_slide(); self.header(sl, s.get("title", ""), s.get("kicker"))
        img = self.image_path(s.get("image"))
        width = Inches(6.6) if img else Inches(11.8)
        self._bullet_box(sl, Inches(0.8), Inches(1.7), width, Inches(5.0), s.get("bullets", []))
        if img:
            sl.shapes.add_picture(img, Inches(7.8), Inches(1.7), width=Inches(4.9))
        return sl, False

    def s_agenda(self, s):
        sl = self.new_slide(); self.header(sl, s.get("title", "Agenda"))
        items = s.get("items", [])
        for i, it in enumerate(items[:8]):
            y = Inches(1.75 + i * 0.65)
            circ = self.rect(sl, Inches(0.9), y, Inches(0.48), Inches(0.48), self.t["primary"], MSO_SHAPE.OVAL)
            circ.text_frame.text = str(i + 1)
            p = circ.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
            p.runs[0].font.size = Pt(14); p.runs[0].font.bold = True; p.runs[0].font.color.rgb = rgb("FFFFFF")
            self.text(sl, Inches(1.6), y, Inches(10.5), Inches(0.5), it, 20, anchor=MSO_ANCHOR.MIDDLE)
        return sl, False

    def s_two_column(self, s):
        sl = self.new_slide(); self.header(sl, s.get("title", ""), s.get("kicker"))
        for i, col in enumerate([s.get("left", {}), s.get("right", {})]):
            x = Inches(0.8 + i * 6.1)
            self.rect(sl, x, Inches(1.7), Inches(5.7), Inches(0.08), self.t["accent"] if i else self.t["primary"])
            self.text(sl, x, Inches(1.85), Inches(5.7), Inches(0.6), col.get("heading", ""), 22, True, self.t["primary"],
                      self.t["font_heading"])
            self._bullet_box(sl, x, Inches(2.55), Inches(5.7), Inches(4.2), col.get("bullets", []), 18)
        return sl, False

    def s_comparison(self, s):
        return self.s_two_column(s)

    def s_stats(self, s):
        sl = self.new_slide(); self.header(sl, s.get("title", ""), s.get("kicker"))
        stats = s.get("stats", [])[:4]
        n = max(len(stats), 1)
        cw = (12.0 - 0.3 * (n - 1)) / n
        for i, st in enumerate(stats):
            x = Inches(0.7 + i * (cw + 0.3))
            self.rect(sl, x, Inches(2.0), Inches(cw), Inches(3.6), self.t["light"], MSO_SHAPE.ROUNDED_RECTANGLE)
            self.text(sl, x, Inches(2.4), Inches(cw), Inches(1.4), st.get("value", ""), 54, True, self.t["primary"],
                      self.t["font_heading"], PP_ALIGN.CENTER)
            self.text(sl, x + Inches(0.2), Inches(3.9), Inches(cw - 0.4), Inches(1.2), st.get("label", ""), 16,
                      color=self.t["text"], align=PP_ALIGN.CENTER)
            if st.get("source"):
                self.text(sl, x + Inches(0.2), Inches(5.0), Inches(cw - 0.4), Inches(0.5), st["source"], 10,
                          color=self.t["muted"], align=PP_ALIGN.CENTER, italic=True)
        if s.get("caption"):
            self.text(sl, Inches(0.8), Inches(6.0), Inches(11.8), Inches(0.6), s["caption"], 14, color=self.t["muted"])
        return sl, False

    def s_chart(self, s):
        sl = self.new_slide(); self.header(sl, s.get("title", ""), s.get("kicker"))
        c = s.get("chart", {})
        data = CategoryChartData()
        data.categories = c.get("categories", [])
        for ser in c.get("series", []):
            data.add_series(ser.get("name", ""), ser.get("values", []))
        kind = CHARTS.get(c.get("kind", "column"), XL_CHART_TYPE.COLUMN_CLUSTERED)
        has_side = bool(s.get("takeaway"))
        cw = Inches(8.3) if has_side else Inches(11.8)
        gf = sl.shapes.add_chart(kind, Inches(0.8), Inches(1.6), cw, Inches(5.2), data)
        ch = gf.chart
        ch.has_title = False
        ch.font.size = Pt(12); ch.font.name = self.t["font_body"]
        multi = len(c.get("series", [])) > 1 or kind in (XL_CHART_TYPE.PIE, XL_CHART_TYPE.DOUGHNUT)
        ch.has_legend = multi
        if multi:
            ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
        plot = ch.plots[0]
        plot.has_data_labels = c.get("data_labels", True)
        if plot.has_data_labels:
            plot.data_labels.font.size = Pt(11)
            plot.data_labels.number_format = c.get("number_format", "General")
            plot.data_labels.number_format_is_linked = False
        pal = self.t["palette"]
        if kind in (XL_CHART_TYPE.PIE, XL_CHART_TYPE.DOUGHNUT):
            for i, pt in enumerate(plot.series[0].points):
                pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(pal[i % len(pal)])
        else:
            for i, ser in enumerate(plot.series):
                fmt = ser.format
                if kind == XL_CHART_TYPE.LINE_MARKERS:
                    fmt.line.color.rgb = rgb(pal[i % len(pal)]); fmt.line.width = Pt(3)
                else:
                    fmt.fill.solid(); fmt.fill.fore_color.rgb = rgb(pal[i % len(pal)])
            try:
                ch.value_axis.has_major_gridlines = True
                ch.value_axis.major_gridlines.format.line.color.rgb = rgb("E5E7EB")
                ch.value_axis.tick_labels.font.size = Pt(11)
                ch.category_axis.tick_labels.font.size = Pt(11)
            except (AttributeError, ValueError):
                pass
        if has_side:
            self.rect(sl, Inches(9.4), Inches(1.6), Inches(3.3), Inches(5.2), self.t["light"], MSO_SHAPE.ROUNDED_RECTANGLE)
            self.text(sl, Inches(9.65), Inches(1.85), Inches(2.8), Inches(0.5), "KEY TAKEAWAY", 12, True, self.t["accent"])
            self.text(sl, Inches(9.65), Inches(2.35), Inches(2.8), Inches(4.2), s["takeaway"], 18, color=self.t["text"])
        if c.get("source"):
            self.text(sl, Inches(0.8), Inches(6.75), Inches(8), Inches(0.3), "Source: " + c["source"], 9,
                      color=self.t["muted"], italic=True)
        return sl, False

    def s_table(self, s):
        sl = self.new_slide(); self.header(sl, s.get("title", ""), s.get("kicker"))
        rows = s.get("rows", [])
        if not rows:
            return sl, False
        nr, nc = len(rows), max(len(r) for r in rows)
        gt = sl.shapes.add_table(nr, nc, Inches(0.8), Inches(1.7), Inches(11.8), Inches(0.5 * nr)).table
        for ri, row in enumerate(rows):
            for ci in range(nc):
                cell = gt.cell(ri, ci)
                cell.text = str(row[ci]) if ci < len(row) else ""
                p = cell.text_frame.paragraphs[0]
                if p.runs:
                    p.runs[0].font.size = Pt(14 if ri else 15)
                    p.runs[0].font.bold = ri == 0
                    p.runs[0].font.name = self.t["font_body"]
                    p.runs[0].font.color.rgb = rgb("FFFFFF" if ri == 0 else self.t["text"])
                cell.fill.solid()
                cell.fill.fore_color.rgb = rgb(self.t["primary"] if ri == 0 else ("FFFFFF" if ri % 2 else self.t["light"]))
        return sl, False

    def s_image(self, s):
        sl = self.new_slide()
        img = self.image_path(s.get("image"))
        if img:
            sl.shapes.add_picture(img, 0, 0, width=W, height=H)
            self.rect(sl, 0, Inches(5.6), W, Inches(1.9), "000000")
            self.text(sl, Inches(0.8), Inches(5.8), Inches(11.5), Inches(0.9), s.get("title", ""), 30, True, "FFFFFF",
                      self.t["font_heading"])
            if s.get("caption"):
                self.text(sl, Inches(0.8), Inches(6.6), Inches(11.5), Inches(0.6), s["caption"], 16, color="DDDDDD")
            return sl, True
        self.header(sl, s.get("title", ""))
        self.text(sl, Inches(0.8), Inches(3), Inches(11), Inches(1), f"[Image not found: {s.get('image')}]", 18,
                  color="C0392B")
        return sl, False

    def s_quote(self, s):
        sl = self.new_slide(); self.rect(sl, 0, 0, Inches(0.18), H, self.t["accent"])
        self.text(sl, Inches(1.2), Inches(1.1), Inches(2), Inches(1.5), "“", 120, True, self.t["accent"])
        self.text(sl, Inches(1.6), Inches(2.4), Inches(10.5), Inches(3), s.get("quote", ""), 32, False, self.t["primary"],
                  self.t["font_heading"], italic=True)
        if s.get("author"):
            self.text(sl, Inches(1.6), Inches(5.6), Inches(10), Inches(0.6), "— " + s["author"], 18, color=self.t["muted"])
        return sl, False

    def s_timeline(self, s):
        sl = self.new_slide(); self.header(sl, s.get("title", ""), s.get("kicker"))
        steps = s.get("steps", [])[:6]
        n = max(len(steps), 1)
        self.rect(sl, Inches(0.9), Inches(3.55), Inches(11.6), Inches(0.06), self.t["muted"])
        seg = 11.6 / n
        for i, st in enumerate(steps):
            cx = Inches(0.9 + seg * i + seg / 2)
            self.rect(sl, cx - Inches(0.2), Inches(3.38), Inches(0.4), Inches(0.4),
                      self.t["accent"] if i == len(steps) - 1 else self.t["primary"], MSO_SHAPE.OVAL)
            self.text(sl, cx - Inches(seg / 2) + Inches(0.1), Inches(2.3), Inches(seg - 0.2), Inches(0.9),
                      st.get("when", ""), 16, True, self.t["primary"], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.BOTTOM)
            self.text(sl, cx - Inches(seg / 2) + Inches(0.1), Inches(4.0), Inches(seg - 0.2), Inches(2.6),
                      [st.get("title", "")] + ([st["detail"]] if st.get("detail") else []), 14, align=PP_ALIGN.CENTER)
        return sl, False

    def s_closing(self, s):
        sl = self.new_slide(dark=True)
        self.text(sl, Inches(0.8), Inches(2.4), Inches(11.7), Inches(1.5), s.get("title", "Thank you"), 48, True, "FFFFFF",
                  self.t["font_heading"], PP_ALIGN.CENTER)
        if s.get("subtitle"):
            self.text(sl, Inches(0.8), Inches(3.9), Inches(11.7), Inches(0.8), s["subtitle"], 20, color="DDE6F0",
                      align=PP_ALIGN.CENTER)
        if s.get("contact"):
            self.text(sl, Inches(0.8), Inches(5.0), Inches(11.7), Inches(1.2), s["contact"], 16, color=self.t["accent"],
                      align=PP_ALIGN.CENTER)
        return sl, True

    def build(self, out: str) -> int:
        for s in self.spec.get("slides", []):
            fn = getattr(self, "s_" + s.get("type", "bullets"), None)
            if fn is None:
                raise SystemExit(f"Unknown slide type: {s.get('type')}")
            slide, dark = fn(s)
            if s.get("type") not in ("title",):
                self.footer(slide, dark)
            self.notes(slide, s)
        self.prs.core_properties.title = self.spec.get("title", "")
        self.prs.core_properties.author = self.spec.get("author", "")
        self.prs.save(out)
        return self.count


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", help="Deck outline JSON")
    ap.add_argument("-o", "--output")
    args = ap.parse_args(argv)
    with open(args.spec, encoding="utf-8") as fh:
        spec = json.load(fh)
    out = args.output or os.path.splitext(args.spec)[0] + ".pptx"
    n = Deck(spec, os.path.dirname(os.path.abspath(args.spec))).build(out)
    print(f"Wrote {out} ({n} slides)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
