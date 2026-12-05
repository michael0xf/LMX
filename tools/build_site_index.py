#!/usr/bin/env python3
"""Regenerate sitemap.xml, or stage the public Pages files with --publish-to DIR."""
import argparse
from fnmatch import fnmatchcase
import json
from pathlib import Path
import re
import shlex
import shutil
from urllib.parse import parse_qs, unquote, urlencode, urljoin, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITEMAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML = "http://www.w3.org/1999/xhtml"
DOCUMENT_SUFFIXES = {".md", ".txt", ".lmx", ".lm3", ".lm2"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif"}
BOOKS = {"grammar": "grammar", "semantics": "semantics", "guide": "semantics_guide"}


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


def reader_document(doc, base, lang="en"):
    """Map read.html?doc= to a repository path; site docs avoid html-relative ../."""
    if doc in BOOKS:
        return f"docs/spec/LMX_{BOOKS[doc]}.{lang}.md"
    if doc.startswith(("docs/", "html/")):
        return doc
    # Legacy html-relative values such as ../docs/... or operators/....md.
    return urlsplit(urljoin(base + "html/", doc)).path[len(urlsplit(base).path):]


def local_document(href, source, base, reader=False):
    """Resolve a local document link; reader links to the six books use html/."""
    if href.startswith("#"):
        return None
    site = urlsplit(base)
    url = urlsplit(urljoin(urljoin(base, source.as_posix()), href))
    if (url.scheme, url.netloc) != (site.scheme, site.netloc):
        return None
    if url.path == urljoin(site.path, "html/read.html"):
        query = parse_qs(url.query)
        doc = query.get("doc", [""])[0]
        if not doc:
            return None
        lang = "ru" if query.get("lang") == ["ru"] else "en"
        relative = reader_document(doc, base, lang)
        url = urlsplit(urljoin(base, relative))
    elif reader:
        for book in BOOKS.values():
            for lang in ("en", "ru"):
                if url.path == urljoin(site.path, f"docs/spec/LMX_{book}.{lang}.md"):
                    url = urlsplit(urljoin(base, f"html/LMX_{book}.{lang}.md"))
    if (url.scheme, url.netloc) != (site.scheme, site.netloc) or not url.path.startswith(site.path):
        return None
    relative = Path(unquote(url.path[len(site.path):]))
    resolved = (ROOT / relative).resolve()
    if not resolved.is_relative_to(ROOT) or relative.suffix.lower() not in DOCUMENT_SUFFIXES | IMAGE_SUFFIXES:
        return None
    return resolved.relative_to(ROOT)


def jekyll_filters():
    """Read this site's plain YAML block lists without adding a YAML dependency."""
    result = {"include": [], "exclude": []}
    current = None
    for line in (ROOT / "_config.yml").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line[0].isspace():
            key, _, value = line.partition(":")
            current = key if key in result else None
            if current and value.strip():
                raise ValueError(f"_config.yml: {current} must be a block list of string patterns")
        elif current:
            item = line.strip()
            values = shlex.split(item[2:], comments=True) if item.startswith("- ") else []
            if len(values) != 1:
                raise ValueError(f"_config.yml: unsupported {current} item: {line}")
            result[current].append(values[0])
    return result


def jekyll_blocked_at(relative, filters):
    """Jekyll 3 EntryFilter checks included basenames before excluded full paths."""
    def matches(patterns, name):
        return any(name.startswith(pattern) or
                   (not name.startswith(".") or pattern.startswith(".")) and fnmatchcase(name, pattern)
                   for pattern in patterns)

    for index, entry in enumerate(relative.parts):
        current = Path(*relative.parts[:index + 1])
        if matches(filters["include"], entry):
            continue
        if entry.startswith((".", "_", "#", "~")) or entry.endswith("~") or matches(filters["exclude"], current.as_posix()):
            return current
    return None


def check_jekyll_links(base):
    """Reject direct reader links that Pages would omit despite a successful copy."""
    filters = jekyll_filters()
    errors = {}
    checked = set()
    for source in (ROOT / "html").rglob("*.md"):
        for href in markdown_targets(source.read_text(encoding="utf-8")):
            relative = local_document(href, source.relative_to(ROOT), base, reader=True)
            if not relative or relative.suffix.lower() not in DOCUMENT_SUFFIXES:
                continue
            if relative in checked:
                continue
            checked.add(relative)
            if not (ROOT / relative).is_file():
                errors[relative] = "source file does not exist"
            elif blocked := jekyll_blocked_at(relative, filters):
                errors[relative] = f"_config.yml excludes {blocked}"
    if errors:
        details = "\n".join(f"  {name}: {reason}" for name, reason in sorted(errors.items()))
        raise ValueError(
            "GitHub Pages (Jekyll _config.yml) cannot publish documents linked by html/:\n"
            + details
        )


def linked_documents(seeds, base):
    """Include reachable documents and images; LMX source contents remain literal."""
    published = {Path(name) for name in seeds}
    pending = list(published)
    while pending:
        name = pending.pop()
        source = ROOT / name
        if source.suffix.lower() != ".md":
            continue
        for href in markdown_targets(source.read_text(encoding="utf-8")):
            relative = local_document(href, name, base)
            if relative is None or relative in published or not (ROOT / relative).is_file():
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
    # Jekyll include/exclude rules apply only to GitHub Pages builds of the project tree
    # (michael0xf.github.io). Bitbucket/GitLab mirrors localize robots.txt away from
    # github.io; their public trees are staged with --publish-to and do not use this
    # _config.yml filter. Sync runs this script on those mirrors without --publish-to
    # to refresh sitemap.xml — skip the GH-only guard there.
    if not output and "github.io" in urlsplit(base).netloc:
        check_jekyll_links(base)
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
            # Site-root doc= avoids ../ which Bitbucket CloudFront blocks in query strings.
            paths[lang] = "html/read.html?" + urlencode({"doc": source, "lang": lang})
        add_pair(paths)

    for name in docs:
        source = ROOT / name
        if not source.is_file():
            raise FileNotFoundError(source)
    if output:
        # Site tree only: html/, docs/spec seeds and their images, and catalog bindings.
        seeds = [*docs, *(p.relative_to(ROOT) for p in (ROOT / "html").rglob("*.md"))]
        site_docs = {Path(name) for name in docs}

        def publishable(relative):
            parts = relative.parts
            if relative in site_docs:
                return True
            if relative.suffix.lower() in IMAGE_SUFFIXES and parts[:2] == ("docs", "spec"):
                return True
            return parts[:2] == ("docs", "spec") or parts[:3] == ("docs", "core_catalog", "bindings")

        published = set()
        for name in linked_documents(seeds, base):
            if not publishable(name):
                continue
            published.add(name)
            dest = target / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, dest)
        bindings = ROOT / "docs/core_catalog/bindings"
        if bindings.is_dir():
            for path in bindings.rglob("*"):
                if not path.is_file() or path.suffix.lower() not in DOCUMENT_SUFFIXES | IMAGE_SUFFIXES:
                    continue
                name = path.relative_to(ROOT)
                if name in published:
                    continue
                dest = target / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, dest)
        for name in ("index.html", "404.html", "robots.txt"):
            shutil.copy2(ROOT / name, target / name)
        shutil.copytree(ROOT / "html", target / "html", dirs_exist_ok=True, ignore=shutil.ignore_patterns(".DS_Store"))
    ET.indent(tree, space="  ")
    with (target / "sitemap.xml").open("wb") as stream:
        ET.ElementTree(tree).write(stream, encoding="utf-8", xml_declaration=True)
        stream.write(b"\n")


if __name__ == "__main__":
    main()
