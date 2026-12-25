"""Route full method references to shared, illustrated reading leaves.

The reviewed taxonomy is an input to the normal help renderer.  The collector
also reads the published Markdown: exact incoming anchors and all previously
displayed source links survive the first conversion and subsequent renders.
Nothing in this module writes generated documents or accesses the network.
"""
from __future__ import annotations

from collections import OrderedDict
import gzip
import hashlib
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import parse_qs, unquote, urlsplit, urlunsplit

from reading_routes import reader_url


TOPICS_PATH = Path("reading/topics.json")
CONTEXT_PATH = Path("reading/reference_context.json.gz")
CONTEXT_FORMAT = "lmx.reading-context.v1"
_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
_METHOD_ANCHOR = re.compile(r'^<a id="(method-[^"\s]+)"></a>\s*$')
_COMPACT_ANCHOR = re.compile(r'^<a id="(reading-method-[^"\s]+)"></a>\s*$')
_FULL_REFERENCE = re.compile(r'^\[(?:Полная справка|Full method reference)\]\(([^)]+)\)\.$')
_LINK = re.compile(r"\[((?:\\.|[^\]\\])*)\]\(((?:\\.|[^()\s])*)\)")
_OLD_PREFIXES = ("**По теме:** ", "**Further reading:** ")
_NEW_PREFIXES = ("[По теме: ", "[Explore: ")


def validate_reading_topics(config):
    """Validate destinations before any method is allowed to lose its sources."""
    if config.get("schema_version") != 1:
        raise ValueError("Unsupported reading-topic schema")
    leaves = {}
    for leaf in config.get("leaves", ()):
        ident = leaf.get("id", "")
        if not _ID.fullmatch(ident) or ident in leaves:
            raise ValueError("Invalid or duplicate reading leaf: " + repr(ident))
        for language in ("ru", "en"):
            title = leaf.get("title_" + language)
            if not isinstance(title, str) or not title.strip() or "\n" in title:
                raise ValueError("Reading leaf lacks a single-line title: " + ident)
        leaves[ident] = leaf
    if not leaves:
        raise ValueError("Reading taxonomy has no leaves")
    for mapping in ("source_topic_to_leaf", "component_to_leaf"):
        if not isinstance(config.get(mapping), dict):
            raise ValueError("Reading taxonomy lacks " + mapping)
        for source, target in config[mapping].items():
            if not isinstance(source, str) or not source or target not in leaves:
                raise ValueError("Unknown reading destination in " + mapping + ": " + repr(source))
    return {**config, "_leaves": leaves}


def load_reading_topics(catalog_root):
    """Return None for a small, independent fixture without this feature."""
    path = Path(catalog_root) / TOPICS_PATH
    return (validate_reading_topics(json.loads(path.read_text(encoding="utf-8")))
            if path.is_file() else None)


def select_leaf(record, taxonomy):
    """Choose the first Wikipedia concept, then a configured library fallback.

    An unknown first concept is an error, even if a later reference or the
    library has a known destination.  Silent fallback would hide lost topics.
    """
    if taxonomy is None:
        return None
    if "_leaves" not in taxonomy:
        taxonomy = validate_reading_topics(taxonomy)
    first = next((reference for reference in record.get("external_references", ())
                  if reference.get("provider") == "wikipedia"), None)
    if first is not None:
        key = first.get("topic")
        target = taxonomy["source_topic_to_leaf"].get(key)
        if target is None:
            raise ValueError("Unknown first Wikipedia reading topic " + repr(key) +
                             " for " + str(record.get("id", record.get("symbol", "method"))))
    else:
        key = record.get("component")
        target = taxonomy["component_to_leaf"].get(key)
        if target is None:
            raise ValueError("Unknown reading component: " + repr(key))
    return taxonomy["_leaves"][target]


def attach_reading_topics(records, taxonomy):
    """Return record copies; opt in explicitly so no-config fixtures stay valid."""
    keyed = isinstance(records, dict)
    items = records.items() if keyed else enumerate(records)
    result = {}
    for key, record in items:
        projected = dict(record)
        if taxonomy is not None:
            leaf = select_leaf(record, taxonomy)
            projected["reading_topic"] = {name: leaf[name] for name in ("id", "title_ru", "title_en")}
        result[key] = projected
    return result if keyed else list(result.values())


def topic_document(leaf_id, language):
    if not _ID.fullmatch(leaf_id) or language not in {"ru", "en"}:
        raise ValueError("Invalid reading leaf or language")
    return "html/reading/" + leaf_id + "." + language + ".md"


def _label(value):
    return re.sub(r"([\\`*_\[\]<>!])", r"\\\1", value)


def render_reading_link(record, language="en", *, compact=False):
    """Render one descriptive internal link, without inline source notices."""
    from method_help import reader_document

    language = "ru" if language.lower().startswith("ru") else "en"
    leaf = record.get("reading_topic")
    if not leaf:
        raise ValueError("Method has no assigned reading leaf: " + str(record.get("id")))
    return _topic_link(leaf, language, reader_document(record, language, compact))


def _topic_link(leaf, language, from_document):
    caption = ("По теме: " if language == "ru" else "Explore: ") + leaf["title_" + language]
    return "[" + _label(caption) + "](" + reader_url(
        topic_document(leaf["id"], language), language,
        from_document=from_document) + ")"


def retained_reading_records(project_root, taxonomy=None):
    """Rebuild concept/source selection from retained, reviewed source metadata."""
    import external_references
    import method_help

    project = Path(project_root).resolve()
    catalog = project / "docs/core_catalog"
    taxonomy = load_reading_topics(catalog) if taxonomy is None else taxonomy
    if taxonomy is None:
        raise ValueError("Full-reference reading collection needs reading/topics.json")
    retained = json.loads(gzip.decompress((catalog / "bindings/help/index.json.gz").read_bytes()))
    records = retained["entries"]
    binding_path = catalog / "bindings/index.json.gz"
    if binding_path.is_file():
        binding = json.loads(gzip.decompress(binding_path.read_bytes()))
        records = method_help.enrich_binding_contracts(records, binding)
    config = external_references.load_external_references(catalog)
    if config is not None:
        source_path = project / "third_party/lmx_c99_compact/SOURCES.json"
        components = json.loads(source_path.read_bytes())["components"]
        records = external_references.enrich_external_references(records, components, config)
    records = attach_reading_topics(records, taxonomy)
    # The help index keeps native facts; authored typed adapters supply the
    # current displayed method names and source locations without rescanning C.
    from typed_adapters import load_adapters, project_help
    return project_help(records, load_adapters(catalog, verify_sources=False))


def _expected_records(records):
    from method_help import reader_document

    expected = {}
    for record in records.values():
        for language in ("en", "ru"):
            document = reader_document(record, language, False)
            identity = (document, record["help_anchor"])
            if identity in expected:
                raise ValueError("Duplicate incoming method anchor: " + repr(identity))
            expected[identity] = (record, language)
    return expected


def _reading_rows(project_root, records, *, previous_links=None):
    """Read exact anchors and reject missing, duplicated or stray topic blocks."""
    project = Path(project_root)
    expected = _expected_records(records)
    aliases = {}
    for identity, (record, _language) in expected.items():
        for anchor in record.get("legacy_help_anchors", ()):
            alias = (identity[0], anchor)
            if alias in expected and alias != identity:
                raise ValueError("Legacy method anchor collides with a current method: " + repr(alias))
            if alias in aliases and aliases[alias] != identity:
                raise ValueError("Ambiguous legacy method anchor: " + repr(alias))
            aliases[alias] = identity
    seen = set()
    compact_seen = set()
    compact_methods = set()
    pages = {}
    rows = []
    compact_paths = sorted((project / "html/operators").glob("*.md"))
    paths = sorted((project / "docs/core_catalog/bindings/help").glob("*.md")) + compact_paths
    for path in paths:
        document = path.relative_to(project).as_posix()
        compact = document.startswith("html/operators/")
        text = path.read_text(encoding="utf-8")
        pages[document] = text
        title = next((line[2:].strip() for line in text.splitlines() if line.startswith("# ")),
                     path.stem)
        anchor = None
        full_identity = None
        compact_anchor = None
        fence = None
        for number, line in enumerate(text.splitlines(keepends=True)):
            stripped = line.rstrip("\r\n")
            content = stripped.lstrip()
            indentation = stripped[:len(stripped) - len(content)]
            marker = re.match(r"^\s*(`{3,}|~{3,})", stripped)
            if marker:
                token = marker[1]
                if fence is None:
                    fence = token
                elif token[0] == fence[0] and len(token) >= len(fence):
                    fence = None
                continue
            if fence is not None:
                continue
            if match := _METHOD_ANCHOR.fullmatch(content):
                anchor = match[1]
                continue
            if compact and (match := _FULL_REFERENCE.fullmatch(content)):
                url = urlsplit(match[1])
                query = parse_qs(url.query)
                target = (query["doc"][0] if "doc" in query else
                          posixpath.normpath(posixpath.join(posixpath.dirname(document), unquote(url.path))))
                full_identity = (target, unquote(url.fragment))
                compact_anchor = None
                continue
            if compact and (match := _COMPACT_ANCHOR.fullmatch(content)):
                compact_anchor = match[1]
                continue
            if not content.startswith(_OLD_PREFIXES + _NEW_PREFIXES):
                continue
            identity = full_identity if compact else (document, anchor)
            identity = aliases.get(identity, identity)
            if identity not in expected:
                raise ValueError("Unresolved reading block at " + document + ":" + str(number + 1))
            record, language = expected[identity]
            if compact:
                page_language = "ru" if path.name.endswith(".ru.md") else "en"
                if language != page_language:
                    raise ValueError("Compact reference points to the wrong language edition: " + document)
                anchor = "reading-" + record["help_anchor"]
                occurrence = (document, anchor)
                if occurrence in compact_seen:
                    raise ValueError("Duplicate reading block at " + document + "#" + anchor)
                compact_seen.add(occurrence)
                compact_methods.add(identity)
                if compact_anchor is not None and compact_anchor != anchor:
                    raise ValueError("Compact reading anchor identifies a different method: " + document)
                if content.startswith(_NEW_PREFIXES) and compact_anchor != anchor:
                    raise ValueError("Compact reading link lacks its stable method anchor: " + document)
            else:
                anchor = identity[1]
                if identity in seen:
                    raise ValueError("Duplicate reading block at " + document + "#" + str(anchor))
                seen.add(identity)
            if content.startswith(_NEW_PREFIXES) and content != render_reading_link(record, language, compact=compact):
                prior = (previous_links or {}).get((language, document, anchor))
                if content != prior:
                    raise ValueError("Reading link differs from the taxonomy at " + document + "#" + anchor)
            rows.append({"document": document, "document_label": title, "anchor": anchor,
                         "line": number, "text": content, "record": record, "language": language,
                         "compact": compact, "indentation": indentation,
                         "needs_anchor": compact and compact_anchor is None})
    if missing := expected.keys() - seen:
        first = sorted(missing)[:5]
        raise ValueError("Missing reading blocks (" + str(len(missing)) + "): " + repr(first))
    if compact_paths and (missing := expected.keys() - compact_methods):
        raise ValueError("Missing compact reading blocks (" + str(len(missing)) + "): " + repr(sorted(missing)[:5]))
    return pages, rows


def _source_links(text):
    """Parse the renderer's deliberately small one-line source-list grammar."""
    for prefix in _OLD_PREFIXES:
        if text.startswith(prefix):
            text = text[len(prefix):]
            break
    links = []
    position = 0
    for match in _LINK.finditer(text):
        separator = text[position:match.start()].strip()
        if separator not in {"", "·"}:
            raise ValueError("Unparsed source-list text: " + repr(separator))
        label = re.sub(r"\\([\\`*_\[\]<>!])", r"\1", match[1])
        links.append((label, match[2]))
        position = match.end()
    if text[position:].strip() or not links:
        raise ValueError("Unparsed or empty reading source list: " + repr(text[position:]))
    return links


def _relocate_url(url, source_document, leaf_document):
    """Move local evidence links with their source list; preserve external URLs."""
    parsed = urlsplit(url)
    if parsed.scheme or parsed.netloc:
        return url
    target = posixpath.normpath(posixpath.join(posixpath.dirname(source_document), parsed.path))
    if target.startswith("../") or target.startswith("/"):
        raise ValueError("Source link escapes the repository: " + url)
    route = posixpath.relpath(target, posixpath.dirname(leaf_document))
    return urlunsplit(("", "", route, parsed.query, parsed.fragment))


def _load_previous_context(catalog):
    compressed = catalog / CONTEXT_PATH
    plain = compressed.with_suffix("")
    if compressed.is_file():
        content = gzip.decompress(compressed.read_bytes())
    elif plain.is_file():
        content = plain.read_bytes()
    else:
        return None
    document = json.loads(content)
    if document.get("format") != CONTEXT_FORMAT:
        raise ValueError("Unsupported retained reading context")
    return document


def previous_reading_links(project_root, previous):
    """Whitelist exact former links at their recorded origins for one rebuild.

    Normal validation remains strict. A taxonomy edit can only migrate a
    formerly generated link at the same document, language and method anchor.
    New contexts retain the topic titles. For an older context, recover those
    titles from its existing leaf pages, never from the edited taxonomy.
    """
    if previous is None:
        return {}
    if previous.get('format') != CONTEXT_FORMAT:
        raise ValueError('Unsupported retained reading context')
    project = Path(project_root)
    result = {}
    receipt = project / 'docs/core_catalog/reading/generation.json'
    prior_outputs = json.loads(receipt.read_bytes()).get('outputs', {}) if receipt.is_file() else None
    for ident, leaf in previous.get('leaves', {}).items():
        if not _ID.fullmatch(ident):
            raise ValueError('Invalid retained reading leaf: ' + repr(ident))
        snapshot = leaf.get('reading_topic')
        if snapshot is None:
            if not any(leaf['origins'][language] for language in ('en', 'ru')):
                continue
            if prior_outputs is None:
                # A pre-migration capture may contain only external lists and
                # no generated topic pages. It cannot authorize an old internal
                # link, but those external lists need no such authorization.
                continue
            snapshot = {'id': ident}
            for language in ('en', 'ru'):
                document = topic_document(ident, language)
                path = project / document
                if not path.is_file():
                    raise ValueError('Missing prior reading page: ' + path.as_posix())
                if hashlib.sha256(path.read_bytes()).hexdigest() != prior_outputs.get(document):
                    raise ValueError('Prior reading page differs from its generation receipt: ' + document)
                headings = []
                fence = None
                for line in path.read_text(encoding='utf-8').splitlines():
                    marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
                    if marker:
                        token = marker[1]
                        if fence is None:
                            fence = token
                        elif token[0] == fence[0] and len(token) >= len(fence):
                            fence = None
                        continue
                    if fence is None and line.startswith('# '):
                        headings.append(line[2:].strip())
                if len(headings) != 1:
                    raise ValueError('Prior reading page needs one unambiguous H1: ' + path.as_posix())
                snapshot['title_' + language] = headings[0]
        if (snapshot.get('id') != ident or not _ID.fullmatch(ident)
                or any(not isinstance(snapshot.get('title_' + language), str)
                       or not snapshot['title_' + language].strip()
                       or '\n' in snapshot['title_' + language]
                       or '\r' in snapshot['title_' + language]
                       for language in ('en', 'ru'))):
            raise ValueError('Invalid retained reading-topic snapshot: ' + ident)
        for language in ('en', 'ru'):
            for origin in leaf['origins'][language]:
                key = (language, origin['document'], origin['anchor'])
                if key in result:
                    raise ValueError('Duplicate retained reading origin: ' + repr(key))
                result[key] = _topic_link(snapshot, language, origin['document'])
    return result


def collect_reading_contexts(project_root, *, records=None, taxonomy=None, previous=None,
                             previous_links=None):
    """Collect every direct documentation parent and every original source.

    ``sources[language]`` is a list of ``{url, labels}`` entries.  A URL is
    deduplicated within its leaf/edition, while every distinct displayed label
    is retained. Local source-viewer URLs already resolve from the leaf.
    ``origins`` are rebuilt from current Markdown, never from browser history
    or an old manifest. The optional previous context retains source lists
    after their in-place replacement, without freezing future record routing.
    """
    import method_help

    project = Path(project_root).resolve()
    catalog = project / "docs/core_catalog"
    taxonomy = load_reading_topics(catalog) if taxonomy is None else taxonomy
    if taxonomy is None:
        raise ValueError("Full-reference reading collection needs reading/topics.json")
    if "_leaves" not in taxonomy:
        taxonomy = validate_reading_topics(taxonomy)
    records = (retained_reading_records(project, taxonomy) if records is None else
               attach_reading_topics(records, taxonomy))
    pages, rows = _reading_rows(project, records, previous_links=previous_links)
    leaves = {ident: {"reading_topic": {name: leaf[name] for name in ('id', 'title_en', 'title_ru')},
                      "origins": {"en": [], "ru": []}, "sources": {"en": [], "ru": []}}
              for ident, leaf in taxonomy["_leaves"].items()}
    sources = {(ident, language): OrderedDict() for ident in leaves for language in ("en", "ru")}

    def add_source(ident, language, url, labels):
        entry = sources[(ident, language)].setdefault(url, set())
        entry.update(labels)

    from reading_examples import is_adapter_source_url
    previous = _load_previous_context(catalog) if previous is None else previous
    if previous is not None:
        if previous.get("format") != CONTEXT_FORMAT:
            raise ValueError("Unsupported retained reading context")
        for ident, leaf in previous.get("leaves", {}).items():
            if ident not in leaves:
                raise ValueError("Retained source leaf was removed without migration: " + ident)
            for language in ("en", "ru"):
                for source in leaf["sources"][language]:
                    # A file can move or lose a wrapper. Rebuild its line
                    # links from the live records below, keeping external
                    # articles and historical source references intact.
                    if not is_adapter_source_url(source["url"]):
                        add_source(ident, language, source["url"], source["labels"])
    for row in rows:
        record, language = row["record"], row["language"]
        ident = record["reading_topic"]["id"]
        leaf_document = topic_document(ident, language)
        leaves[ident]["origins"][language].append({
            "document": row["document"], "anchor": row["anchor"], "label": record["symbol"],
            "document_label": row["document_label"]})
        lists = []
        if row["text"].startswith(_OLD_PREFIXES):
            lists.append(row["text"])
        references = record.get("external_references", ())
        if references:
            # Keep the external originals even when their displayed equivalent
            # is a verified local C source. Recompute selection on every run.
            lists.append(method_help.render_reference_sources(references, language))
            lists.append(method_help.render_reference_sources(references, language, record=record,
                                                               compact=row["compact"]))
        if not lists and not sources[(ident, language)]:
            raise ValueError("No recoverable reading sources for " + record["id"])
        for text in lists:
            for label, url in _source_links(text):
                add_source(ident, language, _relocate_url(url, row["document"], leaf_document), [label])
    for ident, leaf in leaves.items():
        for language in ("en", "ru"):
            leaf["sources"][language] = [{"url": url, "labels": sorted(labels)}
                                        for url, labels in sorted(sources[(ident, language)].items())]
    return {"format": CONTEXT_FORMAT, "leaves": leaves, "counts": {
        "methods": len(records), "pages": len(pages), "blocks": len(rows), "unresolved": 0,
        "full_help_blocks": sum(not row["compact"] for row in rows),
        "compact_blocks": sum(row["compact"] for row in rows),
        "pages_with_blocks": len({row["document"] for row in rows}),
        "leaves_with_origins": sum(bool(leaf["origins"]["en"] or leaf["origins"]["ru"])
                                   for leaf in leaves.values()),
        "documentation_origins": {language: sum(len(leaf["origins"][language]) for leaf in leaves.values())
                                  for language in ("en", "ru")},
        "source_urls": {language: sum(len(leaf["sources"][language]) for leaf in leaves.values())
                        for language in ("en", "ru")}}}


def prepare_reading_replacements(project_root, *, records=None, taxonomy=None, previous_links=None):
    """Project shared reading links and the common English adapter caption."""
    project = Path(project_root).resolve()
    taxonomy = load_reading_topics(project / "docs/core_catalog") if taxonomy is None else taxonomy
    records = (retained_reading_records(project, taxonomy) if records is None else
               attach_reading_topics(records, taxonomy))
    pages, rows = _reading_rows(project, records, previous_links=previous_links)
    lines = {name: text.splitlines(keepends=True) for name, text in pages.items()}
    for row in rows:
        old = lines[row["document"]][row["line"]]
        ending = "\r\n" if old.endswith("\r\n") else "\n" if old.endswith("\n") else ""
        indentation = row["indentation"]
        anchor = (indentation + '<a id="' + row["anchor"] + '"></a>' + ending + ending
                  if row["needs_anchor"] else "")
        lines[row["document"]][row["line"]] = anchor + indentation + render_reading_link(
            row["record"], row["language"], compact=row["compact"]) + ending
    outputs={}
    for name, content in lines.items():
        text="".join(content)
        if name.endswith('.ru.md'):
            text=re.sub(r'(?m)^[ \t]*Источник: [^\n]*',
                        lambda match: match[0].replace('[Адаптер LMX:', '[LMX adapter:'), text)
        outputs[name]=text
    return outputs
