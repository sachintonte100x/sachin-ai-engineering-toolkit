#!/usr/bin/env python3
"""st-technical-seo-audit: single-page technical and on-page SEO pre-check.

Standard library only. Fetches a URL (or reads a saved HTML file), checks
robots.txt and XML sitemaps, parses on-page signals and prints findings as
JSON or Markdown. Findings are measurements; a human should confirm intent
(for example whether a noindex is deliberate).

Usage:
  python seo_audit.py https://example.com/page
  python seo_audit.py https://example.com --format md
  python seo_audit.py --html saved.html --url https://example.com/page
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

USER_AGENT = "st-seo-audit/0.1 (+https://github.com/sachintonte100x/sachin-ai-engineering-toolkit)"
TIMEOUT = 20


class PageParser(HTMLParser):
    """Collects SEO-relevant elements from an HTML document."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.lang = ""
        self.meta: dict[str, str] = {}
        self.canonical: list[str] = []
        self.hreflang: list[dict[str, str]] = []
        self.headings: dict[str, list[str]] = {f"h{i}": [] for i in range(1, 7)}
        self._heading: str | None = None
        self._heading_text: list[str] = []
        self.images: list[dict[str, str | None]] = []
        self.links: list[dict[str, str]] = []
        self.jsonld: list[str] = []
        self._in_jsonld = False
        self._jsonld_buf: list[str] = []
        self._skip_depth = 0
        self.text_parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or a.get("http-equiv") or "").lower()
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonical.append(a.get("href", ""))
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang.append({"hreflang": a["hreflang"], "href": a.get("href", "")})
        elif tag in self.headings:
            self._heading = tag
            self._heading_text = []
        elif tag == "img":
            self.images.append({"src": a.get("src", ""), "alt": a.get("alt") if "alt" in a else None})
        elif tag == "a" and a.get("href"):
            self.links.append({"href": a["href"], "rel": a.get("rel", "").lower()})
        elif tag == "script":
            if a.get("type", "").lower() == "application/ld+json":
                self._in_jsonld = True
                self._jsonld_buf = []
            else:
                self._skip_depth += 1
        elif tag in ("style", "noscript", "template"):
            self._skip_depth += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == self._heading:
            self.headings[tag].append(" ".join("".join(self._heading_text).split()))
            self._heading = None
        elif tag == "script":
            if self._in_jsonld:
                self.jsonld.append("".join(self._jsonld_buf))
                self._in_jsonld = False
            elif self._skip_depth:
                self._skip_depth -= 1
        elif tag in ("style", "noscript", "template") and self._skip_depth:
            self._skip_depth -= 1

    def handle_data(self, data):
        if self._in_jsonld:
            self._jsonld_buf.append(data)
            return
        if self._in_title:
            self.title += data
        if self._heading:
            self._heading_text.append(data)
        if not self._skip_depth:
            self.text_parts.append(data)


def fetch(url: str) -> tuple[int, str, dict[str, str], str]:
    """Return (status, final_url, headers, body). Never raises for HTTP errors."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/xml;q=0.9,*/*;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read(5_000_000)
            charset = resp.headers.get_content_charset() or "utf-8"
            return resp.status, resp.geturl(), {k.lower(): v for k, v in resp.headers.items()}, body.decode(charset, "replace")
    except urllib.error.HTTPError as e:
        return e.code, url, {k.lower(): v for k, v in (e.headers or {}).items()}, ""
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return 0, url, {}, f"ERROR: {e}"


def jsonld_types(blocks: list[str]) -> tuple[list[str], int]:
    types: list[str] = []
    errors = 0

    def walk(node):
        if isinstance(node, dict):
            t = node.get("@type")
            if isinstance(t, str):
                types.append(t)
            elif isinstance(t, list):
                types.extend(str(x) for x in t)
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    for raw in blocks:
        try:
            walk(json.loads(raw))
        except json.JSONDecodeError:
            errors += 1
    return sorted(set(types)), errors


def analyse_html(html: str, page_url: str) -> tuple[dict, list[dict]]:
    p = PageParser()
    p.feed(html)
    host = urllib.parse.urlparse(page_url).netloc
    internal = external = nofollow = 0
    for link in p.links:
        href = link["href"]
        if href.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue
        target = urllib.parse.urlparse(urllib.parse.urljoin(page_url, href)).netloc
        if target == host:
            internal += 1
        else:
            external += 1
        if "nofollow" in link["rel"]:
            nofollow += 1
    words = len(re.findall(r"\w+", " ".join(p.text_parts)))
    types, ld_errors = jsonld_types(p.jsonld)
    title = " ".join(p.title.split())
    desc = p.meta.get("description", "").strip()
    missing_alt = [img["src"] for img in p.images if img["alt"] is None]
    data = {
        "title": title,
        "title_length": len(title),
        "meta_description": desc,
        "meta_description_length": len(desc),
        "meta_robots": p.meta.get("robots", ""),
        "canonical": p.canonical,
        "lang": p.lang,
        "viewport": p.meta.get("viewport", ""),
        "h1": p.headings["h1"],
        "h2_count": len(p.headings["h2"]),
        "hreflang": p.hreflang,
        "open_graph": {k: v for k, v in p.meta.items() if k.startswith("og:")},
        "twitter_card": p.meta.get("twitter:card", ""),
        "images_total": len(p.images),
        "images_missing_alt": len(missing_alt),
        "images_missing_alt_examples": missing_alt[:10],
        "links_internal": internal,
        "links_external": external,
        "links_nofollow": nofollow,
        "jsonld_blocks": len(p.jsonld),
        "jsonld_types": types,
        "jsonld_parse_errors": ld_errors,
        "word_count": words,
    }
    f: list[dict] = []

    def add(severity: str, check: str, message: str):
        f.append({"severity": severity, "check": check, "message": message})

    if not title:
        add("high", "title", "Missing <title>.")
    elif data["title_length"] < 30 or data["title_length"] > 60:
        add("low", "title", f"Title is {data['title_length']} characters; 30-60 is a common guideline (Google truncates by pixel width).")
    if not desc:
        add("medium", "meta_description", "Missing meta description (Google may generate a snippet instead).")
    elif data["meta_description_length"] > 160 or data["meta_description_length"] < 70:
        add("low", "meta_description", f"Meta description is {data['meta_description_length']} characters; ~70-160 is a common guideline.")
    if "noindex" in data["meta_robots"].lower():
        add("critical", "meta_robots", "Page has meta robots noindex. Confirm this is intended.")
    if not p.canonical:
        add("medium", "canonical", "No rel=canonical link.")
    elif len(p.canonical) > 1:
        add("high", "canonical", f"{len(p.canonical)} canonical tags found; Google may ignore conflicting canonicals.")
    else:
        canon = urllib.parse.urljoin(page_url, p.canonical[0])
        if canon.rstrip("/") != page_url.rstrip("/"):
            add("info", "canonical", f"Canonical points elsewhere: {canon}. Fine if intentional (duplicate/variant page).")
    if not p.headings["h1"]:
        add("medium", "h1", "No <h1> heading.")
    elif len(p.headings["h1"]) > 1:
        add("info", "h1", f"{len(p.headings['h1'])} <h1> headings. Allowed, but one clear main heading is easier to read.")
    if not data["viewport"]:
        add("high", "viewport", "No meta viewport; page may not be mobile-friendly.")
    if not p.lang:
        add("low", "lang", "<html> has no lang attribute.")
    if missing_alt:
        add("medium", "images_alt", f"{len(missing_alt)} of {len(p.images)} images have no alt attribute.")
    if not p.jsonld:
        add("low", "structured_data", "No JSON-LD structured data found.")
    if ld_errors:
        add("high", "structured_data", f"{ld_errors} JSON-LD block(s) are not valid JSON.")
    if not data["open_graph"]:
        add("low", "open_graph", "No Open Graph tags (affects link previews on social/WhatsApp).")
    if words < 300:
        add("info", "content", f"About {words} words of visible text. Check the page answers the searcher's intent.")
    return data, f


def check_robots(page_url: str) -> tuple[dict, list[dict]]:
    parts = urllib.parse.urlparse(page_url)
    robots_url = f"{parts.scheme}://{parts.netloc}/robots.txt"
    status, _, _, body = fetch(robots_url)
    info = {"robots_url": robots_url, "status": status, "sitemaps": [], "googlebot_allowed": None}
    findings: list[dict] = []
    if status == 200:
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(body.splitlines())
        info["googlebot_allowed"] = rp.can_fetch("Googlebot", page_url)
        info["sitemaps"] = [ln.split(":", 1)[1].strip() for ln in body.splitlines() if ln.lower().startswith("sitemap:")]
        if info["googlebot_allowed"] is False:
            findings.append({"severity": "critical", "check": "robots", "message": "robots.txt disallows Googlebot from this URL."})
        if not info["sitemaps"]:
            findings.append({"severity": "low", "check": "robots", "message": "robots.txt does not list a Sitemap: line."})
    elif status in (404, 410):
        findings.append({"severity": "low", "check": "robots", "message": "No robots.txt (everything is crawlable by default)."})
    else:
        findings.append({"severity": "high", "check": "robots", "message": f"robots.txt returned status {status}; 5xx can stop Google crawling the site."})
    return info, findings


def check_sitemap(url: str) -> dict:
    status, _, _, body = fetch(url)
    result = {"url": url, "status": status, "type": None, "entries": 0}
    if status != 200 or not body:
        return result
    try:
        root = ET.fromstring(body.encode("utf-8"))
    except ET.ParseError:
        result["type"] = "unparseable"
        return result
    tag = root.tag.split("}")[-1]
    result["type"] = tag
    result["entries"] = sum(1 for el in root.iter() if el.tag.split("}")[-1] == "loc")
    return result


def to_markdown(report: dict) -> str:
    lines = [f"# SEO pre-check: {report['url']}", ""]
    lines.append(f"- HTTP status: {report.get('status') if report.get('status') is not None else 'n/a (offline HTML)'}  ")
    lines.append(f"- Final URL: {report.get('final_url')}  ")
    page = report.get("page", {})
    lines.append(f"- Title ({page.get('title_length', 0)} chars): {page.get('title', '')}  ")
    lines.append(f"- Meta description ({page.get('meta_description_length', 0)} chars)  ")
    lines.append(f"- H1: {', '.join(page.get('h1', [])) or '(none)'}  ")
    lines.append(f"- JSON-LD types: {', '.join(page.get('jsonld_types', [])) or '(none)'}  ")
    lines.append(f"- Words: {page.get('word_count', 0)}, internal links: {page.get('links_internal', 0)}, external: {page.get('links_external', 0)}")
    lines += ["", "## Findings", "", "| Severity | Check | Finding |", "|---|---|---|"]
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
    for item in sorted(report["findings"], key=lambda x: order.get(x["severity"], 9)):
        lines.append(f"| {item['severity']} | {item['check']} | {item['message']} |")
    if report.get("sitemaps"):
        lines += ["", "## Sitemaps", ""]
        for sm in report["sitemaps"]:
            lines.append(f"- {sm['url']} — status {sm['status']}, {sm['type']}, {sm['entries']} <loc> entries")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url", nargs="?", help="Page URL to audit")
    ap.add_argument("--html", help="Analyse a saved HTML file instead of fetching")
    ap.add_argument("--url", dest="url_opt", help="Page URL to use with --html (for link and canonical checks)")
    ap.add_argument("--format", choices=["json", "md"], default="json")
    ap.add_argument("--no-robots", action="store_true", help="Skip robots.txt and sitemap checks")
    args = ap.parse_args(argv)

    page_url = args.url or args.url_opt or "https://example.invalid/"
    report: dict = {"url": page_url, "findings": []}
    if args.html:
        with open(args.html, encoding="utf-8", errors="replace") as fh:
            html = fh.read()
        report.update(status=None, final_url=page_url, headers={})
    else:
        if not args.url:
            ap.error("give a URL or --html FILE")
        status, final_url, headers, html = fetch(page_url)
        report.update(status=status, final_url=final_url, x_robots_tag=headers.get("x-robots-tag", ""))
        if status != 200:
            report["findings"].append({"severity": "critical", "check": "status", "message": f"Page returned HTTP {status or 'no response'} ({html[:120] if status == 0 else ''})."})
        if final_url.rstrip("/") != page_url.rstrip("/"):
            report["findings"].append({"severity": "info", "check": "redirect", "message": f"Redirected to {final_url}."})
        if urllib.parse.urlparse(final_url).scheme != "https":
            report["findings"].append({"severity": "high", "check": "https", "message": "Final URL is not HTTPS."})
        if "noindex" in headers.get("x-robots-tag", "").lower():
            report["findings"].append({"severity": "critical", "check": "x_robots_tag", "message": "X-Robots-Tag header contains noindex."})
        page_url = final_url
    if html and not html.startswith("ERROR:"):
        page, findings = analyse_html(html, page_url)
        report["page"] = page
        report["findings"] += findings
    if not args.html and not args.no_robots and report.get("status"):
        robots, rf = check_robots(page_url)
        report["robots"] = robots
        report["findings"] += rf
        report["sitemaps"] = [check_sitemap(u) for u in robots.get("sitemaps", [])[:5]]
    print(to_markdown(report) if args.format == "md" else json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
