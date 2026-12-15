#!/usr/bin/env python3
"""Build the reviewed argument-help supplement from explicit evidence imports.

Refresh collectors write proposals separately. This command never guesses a
meaning, calls a translation service, or changes an adapter contract. Both
languages must be available before a proposed meaning enters the supplement.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path
import re

from argument_help import FORMAT, SUPPLEMENT, enrich_argument_meanings


def read_json(path):
    path = Path(path)
    raw = path.read_bytes()
    return json.loads(gzip.decompress(raw) if path.suffix == ".gz" else raw)


def concise_reference(text):
    # Numbered notes belong to the upstream page, not to the independently
    # numbered notes in generated help. The source remains a clickable link.
    return re.sub(r"\s*\((?:see )?[Nn]otes?\s+\d+(?:[,–—\- ]+\d+)*\)", "", text).strip()


def build_supplement(records, proposals, translations, source_revision):
    rows = records.values() if isinstance(records, dict) else records
    by_id = {row["id"]: row for row in rows}
    document = {"format": FORMAT, "source_revision": source_revision,
                "sources": {}, "entries": {}}
    report = {"format": "lmx.native-argument-help-refresh.v1", "accepted": 0,
              "already_documented": 0, "untranslated": [], "overlaps": []}
    merged = {}
    for proposal in proposals:
        for entry_id, arguments in proposal.items():
            if entry_id not in by_id:
                raise ValueError("Unknown argument help method: " + entry_id)
            target = merged.setdefault(entry_id, {})
            for name, meaning in arguments.items():
                if name in target and target[name]["description"] != meaning["description"]:
                    report["overlaps"].append({"id": entry_id, "parameter": name})
                target[name] = meaning
    for entry_id, meanings in sorted(merged.items()):
        record = by_id[entry_id]
        formals = {argument["c_name"]: argument for argument in record["arguments"]}
        entry = {key: record[key] for key in ("component", "symbol", "signature")}
        entry["arguments"] = {}
        for name, meaning in sorted(meanings.items()):
            if name not in formals:
                raise ValueError("Unknown argument help parameter: " + entry_id + ":" + name)
            formal = formals[name]
            original = meaning["description"]
            if formal.get("description") and formal["description"] != original:
                report["already_documented"] += 1
                continue
            russian = meaning.get("description_ru") or translations.get(original)
            if not russian:
                report["untranslated"].append({"id": entry_id, "parameter": name,
                                                "description": original})
                continue
            english, russian = concise_reference(original), concise_reference(russian)
            direction = meaning.get("direction")
            if direction and not re.match(r"^\[(?:in|out)[^]]*\]", english):
                english = "[" + direction + "] " + english
                russian = "[" + direction + "] " + russian
            target = {"c_type": formal["c_type"], "description": english, "description_ru": russian,
                      "meaning_kind": meaning.get("meaning_kind", "pinned_source_documentation"),
                      "sources": []}
            if direction:
                target["direction"] = direction
            for evidence in [meaning["source"], *meaning.get("related_sources", [])]:
                source = deepcopy(evidence)
                source.setdefault("revision", source_revision)
                source.setdefault("line", 1)
                source.setdefault("role", "argument_documentation")
                source.setdefault("url", "https://github.com/michael0xf/LMX/blob/" +
                                  source["revision"] + "/" + source["path"] + "#L" + str(source["line"]))
                key = hashlib.sha256(json.dumps(source, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:20]
                if key in document["sources"] and document["sources"][key] != source:
                    raise ValueError("Argument help source hash collision")
                document["sources"][key] = source
                if key not in target["sources"]:
                    target["sources"].append(key)
            entry["arguments"][name] = target
            report["accepted"] += 1
        if entry["arguments"]:
            document["entries"][entry_id] = entry
    # Exercise the same contract/evidence gate used by ordinary producers.
    enrich_argument_meanings(records, document)
    report["methods"] = len(document["entries"])
    report["distinct_missing_translations"] = len({row["description"] for row in report["untranslated"]})
    return document, report


def merge_supplements(previous, additions):
    """Keep reviewed evidence when adding meanings or improving a translation."""
    if previous.get("format") != FORMAT or additions.get("format") != FORMAT:
        raise ValueError("Unsupported argument help merge format")
    merged = deepcopy(previous)
    merged["source_revision"] = additions.get("source_revision", previous.get("source_revision"))
    counts = {"added": 0, "updated": 0, "unchanged": 0,
              "preserved": sum(len(row["arguments"]) for row in previous["entries"].values())}
    for key, source in additions["sources"].items():
        if key in merged["sources"] and merged["sources"][key] != source:
            raise ValueError("Argument evidence identity collision: " + key)
        merged["sources"][key] = deepcopy(source)
    for entry_id, entry in additions["entries"].items():
        if entry_id not in merged["entries"]:
            merged["entries"][entry_id] = {**deepcopy(entry), "arguments": {}}
        target = merged["entries"][entry_id]
        if any(target.get(key) != entry.get(key) for key in ("component", "symbol", "signature")):
            raise ValueError("Argument help contract changed during merge: " + entry_id)
        for name, meaning in entry["arguments"].items():
            old = target["arguments"].get(name)
            if old is not None and old["c_type"] != meaning["c_type"]:
                raise ValueError("Argument help C type changed during merge: " + entry_id + ":" + name)
            counts["added" if old is None else "unchanged" if old == meaning else "updated"] += 1
            if old is not None:
                counts["preserved"] -= 1
            target["arguments"][name] = deepcopy(meaning)
    # Keep older evidence even when a better explanation supersedes a row;
    # its immutable source identity still documents the earlier import.
    return merged, counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--proposal", type=Path, action="append", required=True)
    parser.add_argument("--translations", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--merge-existing", action="store_true",
                        help="Preserve reviewed meanings and merge additions into the output supplement")
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    root = args.catalog_root.resolve()
    records = read_json(root / "bindings/help/index.json.gz")["entries"]
    translations = read_json(root / "bindings/method_help.ru.json")["translations"]
    for path in args.translations:
        translations.update(read_json(path))
    revision = read_json(root / "bindings/method_help_sources.json")["source_revision"]
    document, report = build_supplement(records, [read_json(p) for p in args.proposal], translations, revision)
    output = args.output or root / SUPPLEMENT
    if args.merge_existing and output.is_file():
        document, report["merge"] = merge_supplements(read_json(output), document)
        enrich_argument_meanings(records, document)
    payload = json.dumps(document, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(gzip.compress(payload, mtime=0) if output.suffix == ".gz" else payload)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(f"Argument help: {report['accepted']} meanings in {report['methods']} methods; "
          f"{len(report['untranslated'])} await {report['distinct_missing_translations']} translations")


if __name__ == "__main__":
    main()
