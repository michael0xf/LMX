"""Static, complete parent links for the shared leaves of two reading trees.

Every topic lists its reading parents at both ends and all immediate
documentation parents at the end. These links do not infer an arrival from history, storage, or URL
context; the reader's existing navigation panel already provides that feature.
"""
from __future__ import annotations

from collections import OrderedDict
from pathlib import Path, PurePosixPath
import posixpath
import re
from urllib.parse import quote, urlencode


TOP_ANCHOR = '<a id="reading-navigation-top"></a>'
CONTENT_ANCHOR = '<a id="reading-content"></a>'
SOURCES_ANCHOR = '<a id="reading-sources"></a>'
BOTTOM_ANCHOR = '<a id="reading-navigation-bottom"></a>'
_CONTROL = re.compile(r"[\x00-\x1f\x7f]")


def repository_document(value):
    """Accept a canonical repository path, never a URL or traversal spelling."""
    if not isinstance(value, str) or not value or _CONTROL.search(value):
        raise ValueError("Expected a repository document path")
    if (value.startswith("/") or "\\" in value or any(c in value for c in "?#%:")
            or any(part in {"", ".", ".."} for part in value.split("/"))):
        raise ValueError("Document must be a canonical repository path: " + repr(value))
    if not value.endswith(".md"):
        raise ValueError("Reading navigation expects a Markdown document: " + value)
    return value


def _language(value):
    if value not in {"ru", "en"}:
        raise ValueError("Reading navigation language must be ru or en")
    return value


def _anchor(value):
    if not isinstance(value, str) or _CONTROL.search(value):
        raise ValueError("Invalid document anchor")
    value = value.removeprefix("#")
    if "#" in value or any(character.isspace() for character in value):
        raise ValueError("Expected one document anchor")
    return value


def reader_url(target_document, language, anchor="", *, from_document=None):
    """Build a relocatable link with an unambiguous root-relative ``doc``.

    ``from_document`` is the Markdown file containing the link, not a browser
    history entry.  Its directory determines only how to reach html/read.html.
    English method-help files stay unsuffixed; no edition is guessed here.
    """
    document = repository_document(target_document)
    language = _language(language)
    fragment = _anchor(anchor)
    route = "html/read.html"
    if from_document is not None:
        source = repository_document(from_document)
        route = posixpath.relpath(route, posixpath.dirname(source) or ".")
    query = urlencode({"doc": document, "lang": language}, quote_via=quote, safe="/")
    return route + "?" + query + ("#" + quote(fragment, safe="-._~") if fragment else "")


def _markdown_text(value):
    # Labels are text, not arbitrary inline Markdown or raw HTML.
    return re.sub(r"([\\`*_\[\]<>!])", r"\\\1", value)


def normalize_origins(origins):
    """Keep each distinct document+anchor once, preserving its incoming order."""
    unique = OrderedDict()
    for origin in origins:
        if not isinstance(origin, dict):
            raise ValueError("A reading origin must be a document/anchor/label mapping")
        document = repository_document(origin.get("document"))
        anchor = _anchor(origin.get("anchor", ""))
        label = origin.get("label")
        if not isinstance(label, str) or not label.strip() or _CONTROL.search(label):
            raise ValueError("A reading origin needs a non-empty, single-line label")
        row = {"document": document, "anchor": anchor, "label": label.strip()}
        if origin.get("document_label"):
            name = origin["document_label"]
            if not isinstance(name, str) or _CONTROL.search(name):
                raise ValueError("Invalid documentation group label")
            row["document_label"] = name.strip()
        unique.setdefault((document, anchor), row)
    return tuple(unique.values())


def _link(origin, from_document, language):
    return ("[" + _markdown_text(origin["label"]) + "](" + reader_url(
        origin["document"], language, origin["anchor"], from_document=from_document) + ")")


def _parent_group(origins, caption, from_document, language, collapse_after):
    if len(origins) <= collapse_after:
        return "**" + caption + ":** " + " · ".join(
            _link(origin, from_document, language) for origin in origins)
    groups = OrderedDict()
    for origin in origins:
        groups.setdefault(origin["document"], []).append(origin)
    # The existing markdown-details.mjs supports only plain details/summary
    # tags.  All links remain in the static Markdown and the rendered DOM.
    lines = ["<details>", "<summary>" + caption + " (" + str(len(origins)) + ")</summary>", ""]
    for document, rows in groups.items():
        title = rows[0].get("document_label") or PurePosixPath(document).name
        lines += ["**" + _markdown_text(title) + "**", ""]
        lines += ["- " + _link(origin, from_document, language) for origin in rows]
        lines.append("")
    lines.append("</details>")
    return "\n".join(lines)


def render_parent_links(reading_origins, documentation_origins, *, from_document,
                        language="en", collapse_after=6, include_documentation=True):
    """Render reading parents, optionally followed by the complete reference list."""
    repository_document(from_document)
    _language(language)
    if not isinstance(collapse_after, int) or isinstance(collapse_after, bool) or collapse_after < 1:
        raise ValueError("collapse_after must be a positive integer")
    reading = normalize_origins(reading_origins)
    documentation = normalize_origins(documentation_origins)
    if not reading or not documentation:
        raise ValueError("Each reading leaf needs both reading and documentation parents")
    captions = (("К разделам занимательного чтения", "К разделам полной справки")
                if language == "ru" else
                ("Back to Reading for the Curious", "Back to the full reference"))
    groups=((reading, documentation) if include_documentation else (reading,))
    return "\n\n".join(_parent_group(origins, caption, from_document, language, collapse_after)
                       for origins, caption in zip(groups, captions))


def validate_parent_links(markdown, reading_origins, documentation_origins, *,
                          from_document, language="en", collapse_after=6):
    """Reject a missing, partial, contextual, or differently ordered parent set.

    Root page rendering surrounds reading parents with TOP_ANCHOR/CONTENT_ANCHOR
    and places both parent groups between BOTTOM_ANCHOR and SOURCES_ANCHOR. Source
    and licence notices follow all reading content and navigation.
    """
    if not isinstance(markdown, str):
        raise ValueError("Expected the rendered Markdown document")
    anchors = (TOP_ANCHOR, CONTENT_ANCHOR, BOTTOM_ANCHOR, SOURCES_ANCHOR)
    if any(markdown.count(anchor) != 1 for anchor in anchors):
        raise ValueError("Reading page needs exactly one top/content/sources/bottom anchor")
    positions = [markdown.index(anchor) for anchor in anchors]
    if positions != sorted(positions):
        raise ValueError("Reading navigation and source notices are in the wrong order")
    expected = render_parent_links(reading_origins, documentation_origins,
                                   from_document=from_document, language=language,
                                   collapse_after=collapse_after)
    expected_top = render_parent_links(reading_origins, documentation_origins,
                                       from_document=from_document, language=language,
                                       collapse_after=collapse_after, include_documentation=False)
    top = markdown[positions[0] + len(TOP_ANCHOR):positions[1]].strip()
    bottom = markdown[positions[2] + len(BOTTOM_ANCHOR):positions[3]].strip()
    if top != expected_top or bottom != expected:
        raise ValueError("Reading parents belong at both ends; complete documentation parents belong only below")
    return {"reading_parents": len(normalize_origins(reading_origins)),
            "documentation_parents": len(normalize_origins(documentation_origins)),
            "reading_copies": 2, "documentation_copies": 1}


def validate_origin_targets(project_root, origins):
    """Verify every canonical Markdown target and its actual anchor/line."""
    root = Path(project_root).resolve()
    checked = 0
    anchors_by_path = {}
    for origin in normalize_origins(origins):
        document = origin["document"]
        path = root / document
        if not path.is_file() or not path.resolve().is_relative_to(root):
            raise ValueError("Missing or external reading parent: " + document)
        if document not in anchors_by_path:
            source = path.read_text(encoding="utf-8")
            anchors = set(re.findall(r'<a (?:id|name)=["\']([\w.-]+)["\']></a>', source))
            counts = {}
            for line in source.splitlines():
                match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
                if not match:
                    continue
                caption = re.sub(r"[`*_]", "", match[1])
                slug = re.sub(r"[^\w\s-]", "", caption.lower())
                slug = re.sub(r"\s+", "-", slug.strip())
                count = counts.get(slug, 0)
                counts[slug] = count + 1
                anchors.add(slug + ("-" + str(count) if count else ""))
            anchors |= {"md-" + anchor for anchor in tuple(anchors)}
            anchors_by_path[document] = (anchors, len(source.splitlines()))
        anchors, line_count = anchors_by_path[document]
        anchor = origin["anchor"]
        line = re.fullmatch(r"(?:page-[1-9]\d*-)?line-([1-9]\d*)", anchor)
        if anchor and anchor not in anchors and not (line and int(line[1]) <= line_count):
            raise ValueError("Missing reading parent anchor: " + document + "#" + anchor)
        checked += 1
    return checked
