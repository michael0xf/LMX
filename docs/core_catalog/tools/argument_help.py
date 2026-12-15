#!/usr/bin/env python3
"""Apply reviewed bilingual argument meanings to the exact retained contracts.

The compressed supplement is an input, not an output of rendering help pages.
Its refresh tools inspect pinned upstream documentation separately. Ordinary
help and adapter builds remain offline and never infer meaning from a name.
"""
from __future__ import annotations

from copy import deepcopy
import gzip
import json
from pathlib import Path


FORMAT = "lmx.native-argument-help.v1"
SUPPLEMENT = Path("bindings/argument_help_sources.json.gz")


def load_argument_help(catalog_root):
    path = Path(catalog_root) / SUPPLEMENT
    if not path.is_file():
        return {"format": FORMAT, "sources": {}, "entries": {}}
    document = json.loads(gzip.decompress(path.read_bytes()))
    if document.get("format") != FORMAT:
        raise ValueError("Unsupported argument help format: " + str(path))
    return document


def enrich_argument_meanings(records, document):
    """Return an enriched copy, rejecting stale method/parameter contracts."""
    if document.get("format") != FORMAT:
        raise ValueError("Unsupported argument help format")
    result = deepcopy(records)
    rows = result.values() if isinstance(result, dict) else result
    by_id = {row["id"]: row for row in rows}
    sources = document.get("sources", {})
    for entry_id, supplement in document.get("entries", {}).items():
        if entry_id not in by_id:
            raise ValueError("Argument help method no longer exists: " + entry_id)
        record = by_id[entry_id]
        for key in ("component", "symbol", "signature"):
            if supplement.get(key) != record.get(key):
                raise ValueError(f"Argument help {key} changed: {entry_id}")
        arguments = {arg["c_name"]: arg for arg in record.get("arguments", [])}
        for c_name, meaning in supplement.get("arguments", {}).items():
            argument = arguments.get(c_name)
            if argument is None or meaning.get("c_type") != argument.get("c_type"):
                raise ValueError(f"Argument help parameter changed: {entry_id}:{c_name}")
            if not meaning.get("description") or not meaning.get("description_ru"):
                raise ValueError(f"Argument help requires both languages: {entry_id}:{c_name}")
            references = meaning.get("sources", [])
            if not references:
                raise ValueError(f"Argument help requires evidence: {entry_id}:{c_name}")
            evidence = []
            for source_id in references:
                if source_id not in sources:
                    raise ValueError("Unknown argument help source: " + source_id)
                source = sources[source_id]
                if not all(source.get(key) for key in ("path", "sha256", "url", "line", "role")):
                    raise ValueError("Incomplete argument help source: " + source_id)
                evidence.append(deepcopy(source))
            # Retained upstream prose wins if it has since gained an independent
            # description. An already-applied supplement is safe to reapply.
            if argument.get("description") and argument["description"] != meaning["description"]:
                continue
            for key in ("description", "description_ru", "direction", "meaning_kind"):
                if meaning.get(key):
                    argument[key] = meaning[key]
            argument["meaning_sources"] = evidence
            known = {(s.get("url"), s.get("role")) for s in record.setdefault("sources", [])}
            for source in evidence:
                if (source["url"], source["role"]) not in known:
                    record["sources"].append(source)
                    known.add((source["url"], source["role"]))
    return result
