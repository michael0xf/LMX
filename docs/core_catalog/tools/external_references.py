#!/usr/bin/env python3
"""Offline, evidence-backed further reading for the native method catalogue.

The retained C sources still define the native contract.  These links are
additional reading, selected by a reviewed component/symbol rule, an exact
documentation entry, or a clearly labelled related C concept.  Rendering does
not access the network and does not modify the retained method index.
"""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit


CONFIG_PATH = Path("bindings/external_references.json")
INDEX_PATH = Path("bindings/external_reference_indexes.json.gz")
INPUT_PATHS = (CONFIG_PATH, INDEX_PATH)
SCHEMA_VERSION = 1


def metadata_digest(component):
    """Pin only metadata used to identify the library and its upstream sources."""
    projection = {key: component.get(key) for key in ("id", "paths", "version", "commit", "urls")}
    return hashlib.sha256(json.dumps(projection, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def _url(value, context):
    parsed = urlsplit(value or "")
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError(f"Invalid HTTPS reference ({context}): {value!r}")


def validate_external_references(config):
    """Validate the retained catalogue independently of any particular render."""
    if config.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("Unsupported external reference schema")
    indexes = config.get("_indexes", {})
    if indexes.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("Missing or unsupported external reference index")
    topics = config.get("topics", {})
    for key, topic in topics.items():
        _url(topic.get("url"), "Wikipedia " + key)
        if urlsplit(topic["url"]).hostname != "en.wikipedia.org":
            raise ValueError("Wikipedia topic needs a verified English article: " + key)
        if topic.get("url_ru"):
            _url(topic["url_ru"], "Russian Wikipedia " + key)
            if urlsplit(topic["url_ru"]).hostname != "ru.wikipedia.org":
                raise ValueError("Russian Wikipedia URL has the wrong host: " + key)
        elif not (topic.get("ru_unavailable") and topic.get("ru_unavailable_reason")):
            raise ValueError("Unreviewed missing Russian Wikipedia article: " + key)
        elif not topic.get("broader"):
            raise ValueError("English-only topic lacks an additional broader concept: " + key)
        for broad in topic.get("broader", []):
            if broad not in topics or broad == key:
                raise ValueError("Unknown or self-referential broader topic: " + key)
    docsets = indexes.get("devdocs", {})
    for slug, docset in docsets.items():
        if docset.get("slug", slug) != slug:
            raise ValueError("DevDocs slug mismatch: " + slug)
        paths = {entry["path"] for entry in docset.get("entries", [])}
        for symbol, entry in docset.get("symbols", {}).items():
            if entry["path"] not in paths:
                raise ValueError(f"DevDocs route absent from retained index: {slug}/{symbol}")
    for component, entries in indexes.get("official", {}).items():
        for symbol, entry in entries.items():
            _url(entry.get("url"), f"official documentation {component}/{symbol}")
    for component, entries in indexes.get("sources", {}).items():
        for path, entry in entries.items():
            _url(entry.get("url"), f"upstream source {component}/{path}")
    for key, component in config.get("components", {}).items():
        repository = component.get("repository", {})
        _url(repository.get("url"), "upstream " + key)
        if not component.get("topics"):
            raise ValueError("No library concept for " + key)
        for topic in component["topics"]:
            if topic not in topics:
                raise ValueError("Unknown library topic: " + topic)
        for rule in component.get("rules", []):
            re.compile(rule["pattern"])
            for topic in rule.get("topics", []):
                if topic not in topics:
                    raise ValueError("Unknown method topic: " + topic)
        for rule in component.get("related_c_rules", []):
            re.compile(rule["pattern"])
            if rule["reference"] not in config.get("related_c", {}):
                raise ValueError("Unknown related C operation: " + rule["reference"])
        for selection in component.get("devdocs", []):
            slug = selection["slug"]
            if slug not in docsets:
                raise ValueError("Unverified DevDocs docset: " + slug)
            if selection.get("source_pattern"):
                re.compile(selection["source_pattern"])
    c_paths = {entry["path"] for entry in docsets.get("c", {}).get("entries", [])}
    for key, reference in config.get("related_c", {}).items():
        if reference["path"] not in c_paths:
            raise ValueError("Related C route absent from the DevDocs index: " + key)
    return config


def load_external_references(catalog_root):
    """Return None only for small fixture catalogues without the configuration."""
    root = Path(catalog_root)
    path = root / CONFIG_PATH
    if not path.exists():
        return None
    config = json.loads(path.read_text(encoding="utf-8"))
    index_bytes = (root / INDEX_PATH).read_bytes()
    expected = config.get("indexes_sha256")
    if expected and hashlib.sha256(index_bytes).hexdigest() != expected:
        raise ValueError("External reference index digest differs from the reviewed configuration")
    config["_indexes"] = json.loads(gzip.decompress(index_bytes))
    return validate_external_references(config)


def _sources(record):
    sources = list(record.get("sources", []))
    if record.get("source"):
        sources.append(record["source"])
    return sorted(sources, key=lambda source: source.get("role") != "native_declaration")


def _wiki_reference(key, topics):
    source = topics[key]
    reference = {"provider": "wikipedia", "kind": "concept", "topic": key,
                 "title": source["title"], "title_ru": source.get("title_ru", source["title"]),
                 "url": source["url"]}
    if source.get("url_ru"):
        reference["url_ru"] = source["url_ru"]
    else:
        reference["ru_unavailable"] = True
        reference["ru_unavailable_reason"] = source["ru_unavailable_reason"]
        if "(англ.)" not in reference["title_ru"]:
            reference["title_ru"] += " (англ.)"
    return reference


def _devdocs_reference(slug, entry, symbol, kind="method"):
    title = entry.get("title", symbol)
    return {"provider": "devdocs", "kind": kind, "title": title,
            "title_ru": entry.get("title_ru", title),
            "url": "https://devdocs.io/" + slug + "/" + entry["path"],
            "match": entry.get("match", "verified_documentation_entry")}


def _related_c(record, component, config):
    symbol = record.get("symbol", record.get("native_symbol", ""))
    # Explicit symbol suffixes are related C operations, never a claim that a
    # foreign library function has the same ABI, preconditions or side effects.
    aliases = config.get("c_operation_aliases", {})
    candidates = [symbol]
    if symbol.startswith("SDL_"):
        candidates.append(symbol[4:])
    for suffix in ("malloc", "calloc", "realloc", "free", "memcpy", "memmove", "memset",
                   "strcmp", "strncmp", "strlen", "strcpy", "strncpy"):
        if re.search(r"(?:^|_)" + suffix + r"(?:_[a-z0-9]+)?$", symbol, re.I):
            candidates.append(suffix)
    key = next((aliases[name] for name in candidates if name in aliases), None)
    if key is None:
        if component.get("related_c") in ("math", "arithmetic"):
            operation = re.search(r"(?:^|_)q?(sqrt|cbrt|sin|cos|tan|asin|acos|atan|atan2|exp|log|log10|log2|pow|floor|ceil|round|trunc|fabs)(?:f|l)?$", symbol, re.I)
            if operation and operation[1].lower() in aliases:
                key = aliases[operation[1].lower()]
    if key is None:
        operation_name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", symbol).lower()
        for rule in component.get("related_c_rules", []):
            if re.search(rule["pattern"], operation_name):
                key = rule["reference"]
                break
    if key is None:
        key = component.get("related_c", "pointers")
    source = config["related_c"][key]
    return _devdocs_reference("c", source, source["title"], "related_c")


def _upstream_reference(record, component, indexes):
    repository = component["repository"]
    name = component.get("name", record["component"])
    result = {"provider": "upstream", "kind": repository.get("kind", "repository"),
              "title": repository.get("title", name),
              "title_ru": repository.get("title_ru", name),
              "url": repository["url"], "match": "reviewed_library_upstream"}
    proofs = indexes.get("sources", {}).get(record["component"], {})
    for source in _sources(record):
        proof = proofs.get(source.get("path"))
        if not proof or not source.get("sha256") or source["sha256"] != proof.get("sha256"):
            continue
        line = source.get("line")
        if not isinstance(line, int) or line < 1 or line > proof.get("line_count", 0):
            continue
        url = proof["url"]
        if proof.get("line_anchor", "#L{line}"):
            url += proof.get("line_anchor", "#L{line}").format(line=line)
        symbol = record.get("symbol", record.get("native_symbol", ""))
        result.update(kind="source", title=f"{name}: {symbol}", title_ru=f"{name}: {symbol}",
                      url=url, match="byte_identical_upstream_source",
                      source_sha256=proof["sha256"], source_path=source["path"], source_line=line)
        return result
    return result


def enrich_external_references(records, components, config=None):
    """Return shallow record copies with ordered references; never change inputs.

    ``components`` is the existing SOURCES.json component mapping (or list).
    Exact English-only articles survive in both languages.  A broader topic is
    appended separately and its localized counterpart is used when available.
    """
    keyed = isinstance(records, dict)
    keys = list(records) if keyed else None
    records = list(records.values()) if keyed else list(records)
    if config is None:
        return dict(zip(keys, records)) if keyed else records
    by_component = components if isinstance(components, dict) else {c["id"]: c for c in components}
    used = {record["component"] for record in records}
    missing = used - config.get("components", {}).keys()
    if missing:
        raise ValueError("External reference configuration lacks components: " + ", ".join(sorted(missing)))
    for key in used:
        expected = config["components"][key].get("source_metadata_sha256")
        if expected and (key not in by_component or metadata_digest(by_component[key]) != expected):
            raise ValueError("Upstream metadata needs external reference review: " + key)
    indexes = config["_indexes"]
    result = []
    for record in records:
        component = config["components"][record["component"]]
        symbol = record.get("symbol", record.get("native_symbol", ""))
        source_paths = [source.get("path", "") for source in _sources(record)]
        references = []
        for selection in component.get("devdocs", []):
            if selection.get("source_pattern") and not any(
                    re.search(selection["source_pattern"], path) for path in source_paths):
                continue
            entry = indexes["devdocs"][selection["slug"]].get("symbols", {}).get(symbol)
            if entry:
                references.append(_devdocs_reference(selection["slug"], entry, symbol,
                                                     selection.get("kind", "method")))
                break
        if not references:
            references.append(_related_c(record, component, config))

        topic_keys = []
        for rule in component.get("rules", []):
            if re.search(rule["pattern"], symbol, re.I):
                topic_keys.extend(rule.get("topics", []))
                if rule.get("stop", True):
                    break
        topic_keys.extend(component["topics"])
        seen_topics = set()
        while topic_keys:
            key = topic_keys.pop(0)
            if key in seen_topics:
                continue
            seen_topics.add(key)
            references.append(_wiki_reference(key, config["topics"]))
            topic_keys.extend(config["topics"][key].get("broader", []))

        official = indexes.get("official", {}).get(record["component"], {}).get(symbol)
        if official:
            references.append({"provider": "official", "kind": "method",
                               "title": official.get("title", symbol),
                               "title_ru": official.get("title_ru", official.get("title", symbol)),
                               "url": official["url"], "match": "verified_documentation_entry"})
        references.append(_upstream_reference(record, component, indexes))
        # Preserve meaningful language variants while removing duplicate links.
        deduplicated = []
        seen = set()
        for reference in reversed(references):
            identity = (reference["url"], reference.get("url_ru", reference["url"]))
            if identity not in seen:
                deduplicated.append(reference)
                seen.add(identity)
        deduplicated.reverse()
        result.append({**record, "external_references": deduplicated})
    return dict(zip(keys, result)) if keyed else result


def reference_coverage(records):
    if isinstance(records, dict):
        records = records.values()
    providers = Counter()
    kinds = Counter()
    counts = Counter()
    components = set()
    for record in records:
        references = record.get("external_references", [])
        components.add(record["component"])
        counts[len(references)] += 1
        for reference in references:
            providers[reference["provider"]] += 1
            kinds[reference["kind"]] += 1
        if not references or references[-1]["provider"] != "upstream":
            raise ValueError("Missing final upstream reference: " + record.get("id", record["component"]))
    return {"methods": sum(counts.values()), "components": len(components),
            "references_per_method": dict(sorted(counts.items())),
            "providers": dict(sorted(providers.items())), "kinds": dict(sorted(kinds.items()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="validate and report offline coverage")
    args = parser.parse_args()
    config = load_external_references(args.root)
    if config is None:
        parser.error("external reference configuration is missing")
    project = args.root.resolve().parents[1]
    components = json.loads((project / "third_party/lmx_c99_compact/SOURCES.json").read_text())["components"]
    data = json.loads(gzip.decompress((args.root / "bindings/help/index.json.gz").read_bytes()))
    entries = data["entries"]
    records = list(entries.values()) if isinstance(entries, dict) else entries
    print(json.dumps(reference_coverage(enrich_external_references(records, components, config)),
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
