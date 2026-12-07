#!/usr/bin/env python3
"""st-schema-engineering: extract and pre-check JSON-LD structured data.

Standard library only. Reads a URL or HTML file, extracts every
<script type="application/ld+json"> block (including @graph), and checks
common types for properties Google's documentation marks as required or
strongly recommended. This is a pre-check: always confirm with Google's
Rich Results Test (https://search.google.com/test/rich-results) and
https://validator.schema.org.

Usage:
  python extract_schema.py https://example.com
  python extract_schema.py --html page.html --format md
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from html.parser import HTMLParser

USER_AGENT = "st-schema-check/0.1 (+https://github.com/sachintonte100x/sachin-ai-engineering-toolkit)"

# Simplified from Google Search Central structured data docs. "any" = at least one of.
RULES: dict[str, dict[str, list]] = {
    "Organization": {"required": [], "recommended": ["name", "url", "logo", "sameAs", "contactPoint"]},
    "LocalBusiness": {"required": ["name", "address"], "recommended": ["telephone", "url", "openingHoursSpecification", "geo", "image", "priceRange"]},
    "Article": {"required": [], "recommended": ["headline", "image", "datePublished", "dateModified", "author"]},
    "BlogPosting": {"required": [], "recommended": ["headline", "image", "datePublished", "dateModified", "author"]},
    "NewsArticle": {"required": [], "recommended": ["headline", "image", "datePublished", "dateModified", "author"]},
    "Product": {"required": ["name"], "any": ["offers", "review", "aggregateRating"], "recommended": ["image", "description", "brand", "sku"]},
    "BreadcrumbList": {"required": ["itemListElement"], "recommended": []},
    "FAQPage": {"required": ["mainEntity"], "recommended": []},
    "WebSite": {"required": [], "recommended": ["name", "url"]},
    "Person": {"required": ["name"], "recommended": ["url", "jobTitle", "sameAs", "image"]},
    "Event": {"required": ["name", "startDate", "location"], "recommended": ["endDate", "eventStatus", "image", "description", "offers", "organizer"]},
    "Course": {"required": ["name", "description"], "recommended": ["provider"]},
    "VideoObject": {"required": ["name", "thumbnailUrl", "uploadDate"], "recommended": ["description", "duration", "contentUrl", "embedUrl"]},
    "JobPosting": {"required": ["title", "description", "datePosted", "hiringOrganization", "jobLocation"], "recommended": ["validThrough", "employmentType", "baseSalary"]},
}
LOCAL_BUSINESS_SUBTYPES = {"ProfessionalService", "Store", "Restaurant", "MedicalBusiness", "LegalService", "HomeAndConstructionBusiness", "AutomotiveBusiness", "EducationalOrganization"}
NOTES = {
    "FAQPage": "Since 2023 Google shows FAQ rich results only for well-known government and health sites; markup is still valid but rarely shown.",
    "HowTo": "Google deprecated HowTo rich results in 2023.",
}


class LDParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[str] = []
        self._buf: list[str] | None = None

    def handle_starttag(self, tag, attrs):
        if tag == "script" and dict(attrs).get("type", "").lower() == "application/ld+json":
            self._buf = []

    def handle_endtag(self, tag):
        if tag == "script" and self._buf is not None:
            self.blocks.append("".join(self._buf))
            self._buf = None

    def handle_data(self, data):
        if self._buf is not None:
            self._buf.append(data)


def collect_nodes(data) -> list[dict]:
    """Flatten top-level objects, lists and @graph into typed nodes."""
    nodes: list[dict] = []
    stack = [data]
    while stack:
        item = stack.pop()
        if isinstance(item, list):
            stack.extend(item)
        elif isinstance(item, dict):
            if "@graph" in item:
                stack.append(item["@graph"])
            if "@type" in item:
                nodes.append(item)
    return list(reversed(nodes))


def check_node(node: dict) -> list[dict]:
    types = node["@type"] if isinstance(node["@type"], list) else [node["@type"]]
    issues = []
    for t in types:
        rule_key = "LocalBusiness" if t in LOCAL_BUSINESS_SUBTYPES else t
        rule = RULES.get(rule_key)
        if t in NOTES:
            issues.append({"type": t, "level": "note", "message": NOTES[t]})
        if not rule:
            continue
        for prop in rule.get("required", []):
            if prop not in node or node[prop] in ("", [], {}):
                issues.append({"type": t, "level": "error", "message": f"Missing required property '{prop}'."})
        anyof = rule.get("any")
        if anyof and not any(p in node for p in anyof):
            issues.append({"type": t, "level": "error", "message": f"Needs at least one of: {', '.join(anyof)}."})
        for prop in rule.get("recommended", []):
            if prop not in node:
                issues.append({"type": t, "level": "warning", "message": f"Recommended property '{prop}' is missing."})
    if "@context" in node and "schema.org" not in str(node.get("@context")):
        issues.append({"type": ",".join(map(str, types)), "level": "warning", "message": "@context does not reference schema.org."})
    return issues


def analyse(html: str) -> dict:
    p = LDParser()
    p.feed(html)
    report = {"blocks": len(p.blocks), "parse_errors": [], "items": []}
    for i, raw in enumerate(p.blocks, 1):
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            report["parse_errors"].append({"block": i, "error": str(e)})
            continue
        for node in collect_nodes(data):
            report["items"].append({"block": i, "type": node["@type"], "issues": check_node(node)})
    return report


def to_markdown(report: dict, source: str) -> str:
    out = [f"# Structured data pre-check: {source}", "", f"JSON-LD blocks: {report['blocks']}", ""]
    for err in report["parse_errors"]:
        out.append(f"- **Invalid JSON** in block {err['block']}: {err['error']}")
    if report["parse_errors"]:
        out.append("")
    if not report["items"]:
        out.append("No typed schema.org items found.")
    for item in report["items"]:
        out.append(f"## {item['type']} (block {item['block']})")
        if not item["issues"]:
            out.append("- No issues found by this pre-check.")
        for iss in item["issues"]:
            out.append(f"- {iss['level']}: {iss['message']}")
        out.append("")
    out.append("Confirm with https://search.google.com/test/rich-results and https://validator.schema.org")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url", nargs="?")
    ap.add_argument("--html", help="Read a saved HTML file instead of fetching")
    ap.add_argument("--format", choices=["json", "md"], default="json")
    args = ap.parse_args(argv)
    if args.html:
        with open(args.html, encoding="utf-8", errors="replace") as fh:
            html, source = fh.read(), args.html
    elif args.url:
        req = urllib.request.Request(args.url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=20) as resp:
            html = resp.read(5_000_000).decode(resp.headers.get_content_charset() or "utf-8", "replace")
        source = args.url
    else:
        ap.error("give a URL or --html FILE")
    report = analyse(html)
    print(to_markdown(report, source) if args.format == "md" else json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if report["parse_errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
