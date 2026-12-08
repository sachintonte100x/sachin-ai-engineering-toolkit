"""Tests for the office, video, 3D, career and technology-scout scripts.

Run: python -m unittest discover -s tests -v
Tests that need optional packages or tools (python-docx, python-pptx, openpyxl, reportlab, pypdf,
ffmpeg, LibreOffice) are skipped automatically when those are missing.
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(ROOT, "plugins", "st-ai-toolkit", "skills")


def has(mod: str) -> bool:
    return importlib.util.find_spec(mod) is not None


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, os.path.join(SK, rel))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


SAMPLE_MD = """---
title: Test Report
subtitle: Unit test
author: Tester
---
# Summary
Some **bold** and *italic* text with a [link](https://example.com).

> [!TIP] A tip.

## Findings
- one
  - nested
- two
1. first
2. second

| A | B |
|---|---|
| x | 1 |
| y | 2 |

```chart
{"kind": "bar", "categories": ["a", "b"], "series": [{"name": "s", "values": [1, 2]}], "source": "test"}
```

[[pagebreak]]
# हिंदी
सरल हिंदी पाठ।
"""


class TmpCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def path(self, name):
        return os.path.join(self.tmp, name)


@unittest.skipUnless(has("docx"), "python-docx not installed")
class WordTests(TmpCase):
    def test_build_docx(self):
        m = load("md_to_docx", "st-word-document-builder/scripts/md_to_docx.py")
        src = self.path("r.md")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write(SAMPLE_MD)
        out = self.path("r.docx")
        self.assertEqual(m.main([src, "-o", out, "--toc"]), 0)
        import docx
        d = docx.Document(out)
        text = "\n".join(p.text for p in d.paragraphs)
        self.assertIn("Test Report", text)
        self.assertIn("हिंदी", text)
        self.assertEqual(len(d.tables), 1)
        self.assertEqual(d.tables[0].cell(0, 0).text, "A")
        self.assertIn("TOC", d.element.xml)

    def test_parser_separates_list_types(self):
        m = load("md_to_docx2", "st-word-document-builder/scripts/md_to_docx.py")
        blocks = m.parse_blocks("- a\n- b\n1. c\n2. d\n")
        self.assertEqual([b["type"] for b in blocks], ["list", "list"])
        self.assertFalse(blocks[0]["items"][0]["ordered"])
        self.assertTrue(blocks[1]["items"][0]["ordered"])


@unittest.skipUnless(has("reportlab") and has("pypdf"), "reportlab/pypdf not installed")
class PdfTests(TmpCase):
    def test_report_and_tools(self):
        b = load("build_pdf_report", "st-pdf-report-builder/scripts/build_pdf_report.py")
        t = load("pdf_tools", "st-pdf-report-builder/scripts/pdf_tools.py")
        src = self.path("r.md")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write(SAMPLE_MD.replace("# हिंदी\nसरल हिंदी पाठ।\n", "# Annex\nText.\n"))
        out = self.path("r.pdf")
        self.assertEqual(b.main([src, "-o", out, "--number-headings"]), 0)
        from pypdf import PdfReader
        r = PdfReader(out)
        self.assertGreaterEqual(len(r.pages), 3)
        self.assertTrue(r.outline)
        self.assertEqual(r.metadata.title, "Test Report")
        merged = self.path("m.pdf")
        self.assertEqual(t.main(["merge", out, out, "-o", merged]), 0)
        self.assertEqual(len(PdfReader(merged).pages), 2 * len(r.pages))
        part = self.path("p.pdf")
        t.main(["split", merged, "1,3-", "-o", part])
        self.assertEqual(len(PdfReader(part).pages), 2 * len(r.pages) - 1)
        for cmd in (["watermark", out, "DRAFT"], ["number", out], ["rotate", out, "90"], ["compress", out],
                    ["meta", out, "--title", "X"]):
            self.assertEqual(t.main(cmd + ["-o", self.path(cmd[0] + ".pdf")]), 0)
        self.assertEqual(PdfReader(self.path("meta.pdf")).metadata.title, "X")
        self.assertEqual(PdfReader(self.path("rotate.pdf")).pages[0].rotation, 90)
        self.assertIn("DRAFT", PdfReader(self.path("watermark.pdf")).pages[0].extract_text())
        self.assertIn("Page 1 of", PdfReader(self.path("number.pdf")).pages[0].extract_text())
        self.assertEqual(t.parse_ranges("1-2,4-", 5), [0, 1, 3, 4])
        with self.assertRaises(SystemExit):
            t.parse_ranges("7", 5)


@unittest.skipUnless(has("openpyxl"), "openpyxl not installed")
class ExcelTests(TmpCase):
    SPEC = {"named_ranges": {"GST": "Inputs!$B$1"},
            "sheets": [{"name": "Inputs", "cells": [{"ref": "A1", "value": "GST"}, {"ref": "B1", "value": 0.18, "style": "input"}]},
                       {"name": "Calc", "table": {"name": "T", "ref": "A1", "headers": ["Item", "Net", "Gross"],
                        "rows": [["a", 100, "=B{r}*(1+GST)"], ["b", 200, "=B{r}*(1+GST)"], ["c", 300, "=B{r}*1.18"],
                                 ["d", 0, "=B{r}*(1+GST)"], ["e", 50, "=B{r}/D{r}"]],
                        "totals": {"Net": "sum"}},
                        "charts": [{"type": "column", "anchor": "F2", "categories": "A2:A6", "data": "B1:B6"}]}]}

    def build(self):
        m = load("build_xlsx", "st-excel-model-builder/scripts/build_xlsx.py")
        spec = self.path("s.json")
        with open(spec, "w") as fh:
            json.dump(self.SPEC, fh)
        out = self.path("m.xlsx")
        self.assertEqual(m.main([spec, "-o", out]), 0)
        return out

    def test_build_structure(self):
        from openpyxl import load_workbook
        wb = load_workbook(self.build())
        self.assertIn("GST", wb.defined_names)
        ws = wb["Calc"]
        self.assertEqual(ws["C2"].value, "=B2*(1+GST)")
        self.assertIn("T", ws.tables)
        self.assertEqual(ws["B7"].value, "=SUBTOTAL(109,B2:B6)")
        self.assertEqual(len(ws._charts), 1)

    def test_audit_static(self):
        a = load("xlsx_audit", "st-excel-model-builder/scripts/xlsx_audit.py")
        r = a.audit(self.build(), recalc=False)
        kinds = {(i["cell"], i["type"]) for i in r["issues"]}
        self.assertIn(("C4", "hardcoded_number"), kinds)

    @unittest.skipUnless(shutil.which("soffice") or shutil.which("libreoffice"), "LibreOffice not installed")
    def test_audit_recalc_finds_div0(self):
        a = load("xlsx_audit2", "st-excel-model-builder/scripts/xlsx_audit.py")
        r = a.audit(self.build(), recalc=True)
        self.assertTrue(any(i["type"] == "formula_error" and "#DIV/0!" in i["detail"] for i in r["issues"]))


@unittest.skipUnless(has("pptx"), "python-pptx not installed")
class PptxTests(TmpCase):
    def test_all_slide_types(self):
        m = load("build_pptx", "st-presentation-builder/scripts/build_pptx.py")
        spec = {"title": "T", "footer": "F", "slides": [
            {"type": "title", "title": "Hello", "subtitle": "Sub", "notes": "n1"},
            {"type": "agenda", "items": ["a", "b"]},
            {"type": "section", "number": 1, "title": "S"},
            {"type": "bullets", "title": "B", "bullets": ["x", ["y"]]},
            {"type": "two_column", "title": "C", "left": {"heading": "L", "bullets": ["1"]}, "right": {"heading": "R", "bullets": ["2"]}},
            {"type": "stats", "title": "S", "stats": [{"value": "1", "label": "l"}]},
            {"type": "chart", "title": "Ch", "takeaway": "t", "chart": {"kind": "line", "categories": ["a", "b"], "series": [{"name": "s", "values": [1, 2]}]}},
            {"type": "chart", "title": "Pie", "chart": {"kind": "pie", "categories": ["a", "b"], "series": [{"name": "s", "values": [1, 2]}]}},
            {"type": "table", "title": "Tb", "rows": [["h1", "h2"], ["v", ""]]},
            {"type": "quote", "quote": "q", "author": "a"},
            {"type": "timeline", "title": "Tl", "steps": [{"when": "1", "title": "x"}, {"when": "2", "title": "y"}]},
            {"type": "image", "title": "missing", "image": "nope.png"},
            {"type": "closing", "title": "Bye"}]}
        p = self.path("d.json")
        with open(p, "w") as fh:
            json.dump(spec, fh)
        out = self.path("d.pptx")
        self.assertEqual(m.main([p, "-o", out]), 0)
        from pptx import Presentation
        prs = Presentation(out)
        self.assertEqual(len(prs.slides), len(spec["slides"]))
        self.assertEqual(prs.slides[0].notes_slide.notes_text_frame.text, "n1")
        charts = [s for sl in prs.slides for s in sl.shapes if s.has_chart]
        self.assertEqual(len(charts), 2)


class VideoTests(TmpCase):
    def storyboard(self, fmt="16:9"):
        return {"format": fmt, "theme": {"font": "DejaVu Sans"}, "brand": {"top": "Brand", "footer": "Info only"},
                "scenes": [{"layout": "title", "heading": "Hello world", "duration": 1.5, "narration": "This is a *test* video"},
                           {"layout": "bullets", "heading": "Points", "bullets": ["one", "two"], "duration": 1.5},
                           {"layout": "stat", "stat": "63%", "label": "label", "narration": "Most people"}]}

    def test_dry_run_plan_and_captions(self):
        m = load("render_video", "st-video-creator/scripts/render_video.py")
        p = self.path("sb.json")
        with open(p, "w") as fh:
            json.dump(self.storyboard("9:16"), fh)
        self.assertEqual(m.main([p, "--dry-run"]), 0)
        with open(self.path("sb.ass"), encoding="utf-8") as fh:
            ass = fh.read()
        self.assertIn("PlayResX: 1080", ass)
        self.assertIn("Dialogue:", ass)
        with open(self.path("sb.srt"), encoding="utf-8") as fh:
            srt = fh.read()
        self.assertIn("This is a test video", srt.replace("\n", " "))
        self.assertEqual(srt.count("-->"), 2)  # 5 words -> one 5-word caption (no orphan) + "Most people"
        with open(self.path("sb.chapters.txt"), encoding="utf-8") as fh:
            self.assertIn("0:00 Hello world", fh.read())

    def test_helpers(self):
        m = load("render_video2", "st-video-creator/scripts/render_video.py")
        self.assertEqual(m.ass_color("FBBF24"), "&H0024BFFB")
        self.assertEqual(m.ass_text("a{b}\nc"), "a(b)\\Nc")
        self.assertEqual(m.srt_ts(61.5), "00:01:01,500")
        self.assertEqual(m.parse_highlights("One *32 skills.* and *videos*, done"),
                         [("One", False), ("32", True), ("skills.", True), ("and", False), ("videos,", True), ("done", False)])

    def test_recordings_matching(self):
        v = load("make_voiceover", "st-video-creator/scripts/make_voiceover.py")
        rec = self.path("rec"); os.makedirs(rec)
        for name in ("Scene01.mp3", "scene_03.wav", "notes.txt"):
            open(os.path.join(rec, name), "wb").close()
        p = self.path("sb.json")
        with open(p, "w") as fh:
            json.dump(self.storyboard(), fh)
        self.assertEqual(v.main([p, "--recordings", "rec"]), 0)
        out = json.load(open(self.path("sb.voiced.json"), encoding="utf-8"))
        self.assertTrue(out["scenes"][0]["voiceover"].endswith("Scene01.mp3"))
        self.assertNotIn("voiceover", out["scenes"][1])
        self.assertNotIn("duration", out["scenes"][0])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg not installed")
    def test_render_preview(self):
        m = load("render_video3", "st-video-creator/scripts/render_video.py")
        p = self.path("sb.json")
        with open(p, "w") as fh:
            json.dump(self.storyboard(), fh)
        out = self.path("v.mp4")
        self.assertEqual(m.main([p, "--preview", "-o", out]), 0)
        info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width", "-of", "json", out],
                              capture_output=True, text=True)
        streams = json.loads(info.stdout)["streams"]
        self.assertEqual({s["codec_type"] for s in streams}, {"video", "audio"})
        self.assertTrue(os.path.exists(self.path("v.thumb.jpg")))


class GlbTests(TmpCase):
    def make_glb(self, tris=2, ext=None):
        gltf = {"asset": {"version": "2.0"}, "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1}]}],
                "accessors": [{"count": 4, "type": "VEC3"}, {"count": tris * 3, "type": "SCALAR"}],
                "materials": [{}], "images": [{"bufferView": 0, "mimeType": "image/png"}], "bufferViews": [{"byteLength": 1000}]}
        if ext:
            gltf["extensionsUsed"] = ext
        js = json.dumps(gltf).encode()
        js += b" " * ((4 - len(js) % 4) % 4)
        data = struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(js)) + struct.pack("<I4s", len(js), b"JSON") + js
        p = self.path("m.glb")
        with open(p, "wb") as fh:
            fh.write(data)
        return p

    def test_counts_and_verdict(self):
        g = load("glb_inspect", "st-3d-website/scripts/glb_inspect.py")
        r = g.analyse(self.make_glb(), 5)
        self.assertEqual(r["triangles"], 2)
        self.assertEqual(r["vertices"], 4)
        self.assertEqual(len(r["textures"]), 1)
        self.assertIn(r["verdict"], ("good", "optimise"))
        r2 = g.analyse(self.make_glb(tris=400_000), 5)
        self.assertEqual(r2["verdict"], "too heavy")

    def test_starter_page_is_html_first(self):
        html = open(os.path.join(SK, "st-3d-website", "assets", "starter", "index.html"), encoding="utf-8").read()
        self.assertIn('aria-hidden="true"', html)
        self.assertIn("prefers-reduced-motion", html)
        self.assertIn("<h1>", html)


class CareerAndScoutTests(TmpCase):
    def test_ats_match(self):
        a = load("ats_match", "st-resume-ats/scripts/ats_match.py")
        cv, jd = self.path("cv.txt"), self.path("jd.txt")
        open(cv, "w", encoding="utf-8").write("Name\nme@example.com | +91 98765 43210\nExperience\n- Improved traffic 40% with SEO and GA4\nEducation\nBBA\nSkills\nSEO, GA4, WordPress\n")
        open(jd, "w", encoding="utf-8").write("We need SEO, GA4, Google Ads and WordPress skills. Google Ads experience required. HubSpot a plus.")
        r = a.analyse(cv, jd)
        self.assertIn("seo", r["matched"]); self.assertIn("ga4", r["matched"])
        self.assertIn("google ads", r["missing"]); self.assertIn("hubspot", r["missing"])
        self.assertNotIn("google", r["missing"])
        self.assertTrue(r["sections"]["experience"]); self.assertTrue(r["contact"]["email"])
        self.assertEqual(r["bullets_with_numbers"], 1)

    def test_repo_health_verdict_offline(self):
        h = load("repo_health", "st-technology-scout/scripts/repo_health.py")
        self.assertEqual(h.verdict({"archived": True})[0], "archived")
        self.assertEqual(h.verdict({"days_since_push": 3, "days_since_release": 20, "commits_90d": 80, "license": "MIT"})[0], "active")
        self.assertEqual(h.verdict({"days_since_push": 500, "days_since_release": 900, "commits_90d": 0, "license": "MIT"})[0], "stale")
        self.assertEqual(h.verdict({"days_since_push": 30, "days_since_release": 30, "commits_90d": 20, "license": None})[0], "slowing")
        now = dt.datetime(2026, 12, 7, tzinfo=dt.timezone.utc)
        self.assertEqual(h.days_since("2026-12-01T00:00:00Z", now), 6)

    def test_tracker_template_columns(self):
        import csv
        with open(os.path.join(SK, "st-job-search", "assets", "job-tracker.csv"), encoding="utf-8") as fh:
            header = next(csv.reader(fh))
        for col in ("company", "role", "link", "fit_score", "status", "follow_up_on"):
            self.assertIn(col, header)


if __name__ == "__main__":
    unittest.main()
