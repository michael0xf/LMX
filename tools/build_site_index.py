#!/usr/bin/env python3
"""Regenerate sitemap.xml, or stage the public Pages files with --publish-to DIR."""
import argparse
import json
from pathlib import Path
import re
import shutil
from urllib.parse import parse_qs, unquote, urlencode, urljoin, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITEMAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML = "http://www.w3.org/1999/xhtml"
DOCUMENT_SUFFIXES = {".md", ".txt", ".lmx", ".lm3", ".lm2"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif"}


def markdown_targets(text):
    """Read local link destinations without treating code blocks as documentation."""
    lines = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                fence = None
        elif marker:
            fence = marker[1]
        else:
            lines.append(line)
    prose = "\n".join(lines)
    # Inline links/images and reference definitions use the same destination syntax.
    target = r"(?:<([^>\n]+)>|((?:\\.|[^\s)])+))"
    for pattern in (r"\]\(\s*" + target, r"(?m)^ {0,3}\[[^\]\n]+\]:\s*" + target):
        for match in re.finditer(pattern, prose):
            yield re.sub(r"\\([\\ ()])", r"\1", match[1] or match[2])


def linked_documents(seeds, base):
    """Include reachable documents and images; LMX source contents remain literal."""
    published = {Path(name) for name in seeds}
    pending = list(published)
    site = urlsplit(base)
    while pending:
        name = pending.pop()
        source = ROOT / name
        if source.suffix.lower() != ".md":
            continue
        source_url = urljoin(base, name.as_posix())
        for href in markdown_targets(source.read_text(encoding="utf-8")):
            if href.startswith("#"):
                continue
            url = urlsplit(urljoin(source_url, href))
            if (url.scheme, url.netloc) != (site.scheme, site.netloc):
                continue
            if url.path == urljoin(site.path, "html/read.html"):
                doc = parse_qs(url.query).get("doc", [""])[0]
                if doc:
                    url = urlsplit(urljoin(base + "html/", doc))
            if not url.path.startswith(site.path):
                continue
            relative = Path(unquote(url.path[len(site.path):]))
            resolved = (ROOT / relative).resolve()
            if not resolved.is_relative_to(ROOT):
                continue
            if relative.suffix.lower() not in DOCUMENT_SUFFIXES | IMAGE_SUFFIXES:
                continue
            if relative in published or not resolved.is_file():
                continue
            published.add(relative)
            pending.append(relative)
    return sorted(published)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish-to", type=Path)
    output = parser.parse_args().publish_to
    target = output or ROOT
    target.mkdir(parents=True, exist_ok=True)
    sitemap_url, = [line.split(None, 1)[1] for line in (ROOT / "robots.txt").read_text().splitlines()
                    if line.startswith("Sitemap: ")]
    base = urljoin(sitemap_url, "./")
    manifest = json.loads((ROOT / "html/patterns-documents.json").read_text())
    ET.register_namespace("", SITEMAP)
    ET.register_namespace("xhtml", XHTML)
    tree = ET.Element(f"{{{SITEMAP}}}urlset")

    def add_pair(paths):
        urls = {lang: urljoin(base, path) for lang, path in paths.items()}
        for url in urls.values():
            entry = ET.SubElement(tree, f"{{{SITEMAP}}}url")
            ET.SubElement(entry, f"{{{SITEMAP}}}loc").text = url
            for lang, alternate in urls.items():
                ET.SubElement(entry, f"{{{XHTML}}}link", rel="alternate", hreflang=lang, href=alternate)

    languages = ("en", "ru")
    add_pair({"en": "./", "ru": "?lang=ru"})
    for name in ("catalog", "patterns", "operators"):
        add_pair({lang: f"html/{name}.html?lang={lang}" for lang in languages})

    docs = []
    for reader_id, book in (("semantics", "semantics"), ("grammar", "grammar"), ("guide", "semantics_guide")):
        add_pair({lang: f"html/read.html?doc={reader_id}&lang={lang}" for lang in languages})
        docs.extend(f"docs/spec/LMX_{book}.{lang}.md" for lang in languages)
    operator_pages = sorted({source.relative_to(ROOT / "html").as_posix().rsplit(".", 2)[0]
                             for source in (ROOT / "html/operators").rglob("*.md")
                             if source.name.endswith((".en.md", ".ru.md"))})
    for page in operator_pages:
        paths = {}
        for lang in languages:
            name = f"{page}.{lang}.md"
            docs.append("html/" + name)
            paths[lang] = "html/read.html?" + urlencode({"doc": name, "lang": lang})
        add_pair(paths)
    for pattern in manifest:
        paths = {}
        for lang in languages:
            name = pattern.removesuffix(".md") + ".en.md" if lang == "en" else pattern
            source = "docs/spec/patterns/" + name
            docs.append(source)
            paths[lang] = "html/read.html?" + urlencode({"doc": "../" + source, "lang": lang})
        add_pair(paths)

    for name in docs:
        source = ROOT / name
        if not source.is_file():
            raise FileNotFoundError(source)
    if output:
        seeds = [*docs, *(p.relative_to(ROOT) for p in (ROOT / "html").rglob("*.md"))]
        for name in linked_documents(seeds, base):
            dest = target / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, dest)
        for name in ("index.html", "404.html", "robots.txt"):
            shutil.copy2(ROOT / name, target / name)
        shutil.copytree(ROOT / "html", target / "html", dirs_exist_ok=True, ignore=shutil.ignore_patterns(".DS_Store"))
    ET.indent(tree, space="  ")
    with (target / "sitemap.xml").open("wb") as stream:
        ET.ElementTree(tree).write(stream, encoding="utf-8", xml_declaration=True)
        stream.write(b"\n")


if __name__ == "__main__":
    main()
