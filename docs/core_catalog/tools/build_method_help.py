#!/usr/bin/env python3
"""Render bilingual method references from the retained help index.

This command never scans C headers or regenerates adapter/native sources. It
updates only help Markdown, their hashes in the binding index and its own
translation report. The original native-generation report remains untouched.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import tempfile

import method_help


REPORT = "bindings/verification/help_translations.json"
INDEX = "bindings/index.json.gz"


def digest(content):
    return hashlib.sha256(content).hexdigest()


def json_bytes(value, *, pretty=False):
    options = {"ensure_ascii": False}
    if pretty:
        options.update(indent=2, sort_keys=True)
    else:
        options.update(separators=(",", ":"))
    text = json.dumps(value, **options)
    return (text + ("\n" if pretty else "")).encode("utf-8")


def semantic_digest(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8"))


def prepared_outputs(root):
    """Validate all inputs and English invariance before preparing any writes."""
    root = Path(root).resolve()
    project = root.parents[1]
    paths = {
        "bindings/help/index.json.gz": root / "bindings/help/index.json.gz",
        "bindings/method_help.ru.json": root / "bindings/method_help.ru.json",
        "project:third_party/lmx_c99_compact/SOURCES.json": project / "third_party/lmx_c99_compact/SOURCES.json",
        "tools/method_help.py": Path(method_help.__file__).resolve(),
        "tools/build_method_help.py": Path(__file__).resolve(),
    }
    inputs = {name: path.read_bytes() for name, path in paths.items()}
    binding_bytes = (root / INDEX).read_bytes()
    binding = json.loads(gzip.decompress(binding_bytes))
    help_index = json.loads(gzip.decompress(inputs["bindings/help/index.json.gz"]))
    components = {row["id"]: row for row in json.loads(
        inputs["project:third_party/lmx_c99_compact/SOURCES.json"])["components"]}
    records = help_index["entries"]
    used_components = {record["component"] for record in records.values()}
    if missing := used_components - components.keys():
        raise ValueError("Method-help components missing from SOURCES.json: " + ", ".join(sorted(missing)))
    # Parse the captured bytes, so the output and recorded input hash agree.
    translated = json.loads(inputs["bindings/method_help.ru.json"])
    if (translated.get("format") != method_help.TRANSLATION_FORMAT or
            translated.get("language") != "ru"):
        raise ValueError("Unsupported method-help translation catalogue")
    translations = method_help.HelpTranslations(translated.get("translations"), str(paths["bindings/method_help.ru.json"]))
    required = {text for record in records.values()
                for text in method_help.record_translation_sources(record)}
    required.update(components[name]["license"] for name in used_components if components[name].get("license"))
    for text in required:
        translations(text)
    pages = {name: text.encode("utf-8") for name, text in
             method_help.render_help_pages(records, components, translations=translations).items()}
    hashes = {name: digest(content) for name, content in pages.items()}
    english = {name: value for name, value in hashes.items() if not name.endswith(".ru.md")}
    previous_files = binding["generated_files"]
    changed_english = [name for name, value in english.items() if previous_files.get(name) != value]
    if changed_english:
        raise ValueError("English method help differs from its recorded generation; "
                         "reconcile the retained index before translating:\n  " + "\n  ".join(changed_english[:20]))
    projected = dict(binding, generated_files=dict(previous_files, **hashes))
    index_bytes = gzip.compress(json_bytes(projected), mtime=0)
    outputs = dict(pages, **{INDEX: index_bytes})
    preserved_index = {key: value for key, value in binding.items() if key != "generated_files"}
    preserved_files = {name: value for name, value in previous_files.items() if name not in hashes}
    native_report = root / "bindings/verification/generation.json"
    native_bytes = native_report.read_bytes() if native_report.is_file() else None
    report = {
        "format": "lmx.method-help-translations-report.v1",
        "status": "HELP_OUTPUTS_MATCH_RETAINED_INDEX",
        "languages": ["en", "ru"],
        "inputs": {name: digest(content) for name, content in inputs.items()},
        "coverage": {
            "components": len(used_components), "methods": len(records),
            "pages": {"en": len(english), "ru": len(pages) - len(english)},
            "required_source_texts": len(required),
            "translated_source_texts": len(required),
            "unused_catalogue_entries": len(translations.translations.keys() - required),
        },
        "english_invariance": {
            "status": "MATCHES_PREVIOUS_GENERATED_HASHES",
            "baseline": "bindings/index.json.gz:generated_files",
            "pages": len(english),
        },
        "preserved": {
            "bindings_index_except_generated_files_sha256": semantic_digest(preserved_index),
            "generated_hashes_except_help_markdown_sha256": semantic_digest(preserved_files),
            "native_generation_report_sha256": digest(native_bytes) if native_bytes is not None else None,
        },
        "scope": {
            "header_extraction": "NOT_RUN", "adapter_sources": "UNCHANGED",
            "native_generation_report": "UNCHANGED", "native_compilation": "NOT_RUN",
            "runtime": "NOT_RUN",
        },
        "outputs": {name: digest(content) for name, content in outputs.items()},
    }
    outputs[REPORT] = json_bytes(report, pretty=True)
    snapshots = {path: inputs[name] for name, path in paths.items()}
    snapshots[root / INDEX] = binding_bytes
    if native_bytes is not None:
        snapshots[native_report] = native_bytes
    return outputs, snapshots, report


def write_changed(path, content):
    if path.is_file() and path.read_bytes() == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.name + ".", suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return True


def run(root, generate=False):
    root = Path(root).resolve()
    outputs, snapshots, report = prepared_outputs(root)
    changed_inputs = [str(path) for path, content in snapshots.items() if path.read_bytes() != content]
    if changed_inputs:
        raise ValueError("Method-help inputs changed during rendering:\n  " + "\n  ".join(changed_inputs))
    if not generate:
        stale = [name for name, content in outputs.items()
                 if not (root / name).is_file() or (root / name).read_bytes() != content]
        if stale:
            raise ValueError("Method-help outputs need regeneration:\n  " + "\n  ".join(stale[:20]))
        return report, 0
    # Publish the index/report after the complete rendered page set.
    order = [name for name in outputs if name not in (INDEX, REPORT)] + [INDEX, REPORT]
    changed = sum(write_changed(root / name, outputs[name]) for name in order)
    return report, changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="check generated help, index hashes and report without writing")
    mode.add_argument("--generate", action="store_true", help="regenerate method help only from the retained index")
    args = parser.parse_args()
    try:
        report, changed = run(args.catalog_root, generate=args.generate)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, str(error) + "\n")
    coverage = report["coverage"]
    print(f"PASS: {coverage['methods']} methods, {coverage['components']} components, "
          f"{sum(coverage['pages'].values())} English/Russian pages; English hashes unchanged")
    if args.generate:
        print(f"Updated {changed} help/index/report files; no header scan, adapter regeneration or native execution")


if __name__ == "__main__":
    main()
