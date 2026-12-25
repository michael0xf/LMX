#!/usr/bin/env python3
"""Render bilingual method references from the retained help index.

This command never re-extracts native contracts or regenerates adapter sources. It
updates help Markdown, their coverage and hashes in the binding index, and its
translation report. A separate source-body index supplies implementation links.
The original native-generation report remains untouched.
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
import method_source_links
import typed_adapters
import argument_help
import external_references
import implementation_help
import worked_examples
import reading_links
import reading_routes
import package_notation


REPORT = "bindings/verification/help_translations.json"
INDEX = "bindings/index.json.gz"


def digest(content):
    return hashlib.sha256(content).hexdigest()


def json_bytes(value, *, pretty=False):
    options = {"ensure_ascii": False, "sort_keys": True}
    if pretty:
        options.update(indent=2)
    else:
        options.update(separators=(",", ":"))
    text = json.dumps(value, **options)
    return (text + ("\n" if pretty else "")).encode("utf-8")


def semantic_digest(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8"))


def prepared_outputs(root):
    """Validate retained contracts before rendering either language edition."""
    from build_adapter_drafts import source_locations

    root = Path(root).resolve()
    project = root.parents[1]
    paths = {
        "bindings/help/index.json.gz": root / "bindings/help/index.json.gz",
        "bindings/method_help.ru.json": root / "bindings/method_help.ru.json",
        "project:third_party/lmx_c99_compact/SOURCES.json": project / "third_party/lmx_c99_compact/SOURCES.json",
        "tools/method_help.py": Path(method_help.__file__).resolve(),
        "tools/package_notation.py": Path(package_notation.__file__).resolve(),
        "tools/method_source_links.py": Path(method_source_links.__file__).resolve(),
        "tools/typed_adapters.py": Path(typed_adapters.__file__).resolve(),
        "tools/build_method_help.py": Path(__file__).resolve(),
        "tools/build_adapter_drafts.py": Path(__file__).with_name("build_adapter_drafts.py").resolve(),
        "tools/argument_help.py": Path(argument_help.__file__).resolve(),
        "tools/external_references.py": Path(external_references.__file__).resolve(),
        "tools/reading_links.py": Path(reading_links.__file__).resolve(),
        "tools/reading_routes.py": Path(reading_routes.__file__).resolve(),
        "tools/implementation_help.py": Path(implementation_help.__file__).resolve(),
        "tools/worked_examples.py": Path(worked_examples.__file__).resolve(),
        "tools/source_implementations.py": Path(__file__).with_name("source_implementations.py"),
        "tools/source_implementation_namespaces.py": Path(__file__).with_name("source_implementation_namespaces.py"),
        "tools/extract_inventory.py": Path(__file__).with_name("extract_inventory.py"),
    }
    for name in method_help.READER_INPUTS:
        if (root / name).is_file():
            paths[name] = root / name
    if (root / external_references.CONFIG_PATH).is_file():
        paths.update({name.as_posix(): root / name for name in external_references.INPUT_PATHS})
    if (root / reading_links.TOPICS_PATH).is_file():
        paths[reading_links.TOPICS_PATH.as_posix()] = root / reading_links.TOPICS_PATH
    supplement_name = argument_help.SUPPLEMENT.as_posix()
    if (root / argument_help.SUPPLEMENT).is_file():
        paths[supplement_name] = root / argument_help.SUPPLEMENT
    inputs = {name: path.read_bytes() for name, path in paths.items()}
    binding_bytes = (root / INDEX).read_bytes()
    binding = json.loads(gzip.decompress(binding_bytes))
    help_index = json.loads(gzip.decompress(inputs["bindings/help/index.json.gz"]))
    components = {row["id"]: row for row in json.loads(
        inputs["project:third_party/lmx_c99_compact/SOURCES.json"])["components"]}
    records = method_help.enrich_binding_contracts(help_index["entries"], binding)
    supplement = (json.loads(gzip.decompress(inputs[supplement_name])) if supplement_name in inputs else
                  {"format": argument_help.FORMAT, "sources": {}, "entries": {}})
    records = argument_help.enrich_argument_meanings(records, supplement)
    records = external_references.enrich_external_references(
        records, components, external_references.load_external_references(root))
    reading_config = (reading_links.validate_reading_topics(json.loads(
        inputs[reading_links.TOPICS_PATH.as_posix()]))
        if reading_links.TOPICS_PATH.as_posix() in inputs else None)
    records = reading_links.attach_reading_topics(records, reading_config)
    retained_coverage = help_index.get("coverage", {})
    implementations, source_snapshots = implementation_help.prepare_index(
        project, records, components, retained_coverage.get("source_revision", ""))
    for path, content in source_snapshots.items():
        name = "project:" + path.relative_to(project).as_posix()
        paths[name], inputs[name] = path, content
    records = implementation_help.enrich_records(records, implementations)
    previous_files = binding["generated_files"]
    locations = {}
    for record in records.values():
        if not record["available"]:
            continue
        location = record["adapter_source"]
        name = location["path"]
        if name not in locations:
            paths[name] = root / name
            inputs[name] = paths[name].read_bytes()
            if previous_files.get(name) != digest(inputs[name]):
                raise ValueError("Native adapter differs from its recorded hash: " + name)
            # The help reader also accepts retained indexes with paths
            # relative to the file. A physical line number is never shifted.
            prefix = name if location["body_path"].startswith(Path(name).stem + "\\") else None
            locations[name] = source_locations(inputs[name].decode("utf-8"), prefix)
        if locations[name].get(location["body_path"]) != location["line"]:
            raise ValueError("Binding index does not locate the first adapter body: " + record["id"])
    typed_inputs = {}
    adapters = typed_adapters.load_adapters(root, typed_inputs)
    for path, content in typed_inputs.items():
        key = path.relative_to(root).as_posix() if path.is_relative_to(root) else (
            "project:" + path.relative_to(project).as_posix())
        paths[key], inputs[key] = path, content
    records = typed_adapters.project_help(records, adapters)
    catalogue_inputs = {}
    records = method_source_links.enrich_source_catalogue(records, root, catalogue_inputs)
    for path, content in catalogue_inputs.items():
        name = path.relative_to(root).as_posix()
        paths[name], inputs[name] = path, content
    used_components = {record["component"] for record in records.values()}
    if missing := used_components - components.keys():
        raise ValueError("Method-help components missing from SOURCES.json: " + ", ".join(sorted(missing)))
    # Parse the captured bytes, so the output and recorded input hash agree.
    translated = json.loads(inputs["bindings/method_help.ru.json"])
    if (translated.get("format") != method_help.TRANSLATION_FORMAT or
            translated.get("language") != "ru"):
        raise ValueError("Unsupported method-help translation catalogue")
    translations = method_help.HelpTranslations(translated.get("translations"),
                                               str(paths["bindings/method_help.ru.json"]),
                                               translated.get("argument_revisions"))
    required = {text for record in records.values()
                for text in method_help.record_translation_sources(record)}
    required.update(components[name]["license"] for name in used_components if components[name].get("license"))
    for text in required:
        translations(text)
    material = method_help.reader_material(inputs, records)
    examples, _, group_examples = material
    worked_snapshots = {}
    worked = worked_examples.load_examples(root, records, worked_snapshots)
    for path, content in worked_snapshots.items():
        name = path.relative_to(root).as_posix()
        paths[name], inputs[name] = path, content
    pages = {name: text.encode("utf-8") for name, text in
             method_help.render_help_pages(records, components, translations=translations,
                                           material=material, worked=worked).items()}
    hashes = {name: digest(content) for name, content in pages.items()}
    english = {name: value for name, value in hashes.items() if not name.endswith(".ru.md")}
    coverage = method_help.help_coverage(records, retained_coverage.get("source_revision", ""),
                                         retained_coverage.get("evidence_issues", []))
    coverage["external_references"] = method_help.external_reference_coverage(records)
    coverage["implementations"] = implementations["coverage"]
    coverage_bytes = json_bytes(coverage, pretty=True)
    implementation_bytes = gzip.compress(json_bytes(implementations), mtime=0)
    generated_hashes = dict(hashes, **{
        "bindings/help/index.json.gz": digest(inputs["bindings/help/index.json.gz"]),
        "bindings/help/coverage.json": digest(coverage_bytes),
        implementation_help.INDEX.as_posix(): digest(implementation_bytes),
    })
    projected = dict(binding, generated_files=dict(previous_files, **generated_hashes))
    index_bytes = gzip.compress(json_bytes(projected), mtime=0)
    outputs = dict(pages, **{INDEX: index_bytes, "bindings/help/coverage.json": coverage_bytes,
                            implementation_help.INDEX.as_posix(): implementation_bytes})
    preserved_index = {key: value for key, value in binding.items() if key != "generated_files"}
    preserved_files = {name: value for name, value in previous_files.items() if name not in generated_hashes}
    native_report = root / "bindings/verification/generation.json"
    native_bytes = native_report.read_bytes() if native_report.is_file() else None
    report = {
        "format": "lmx.method-help-translations-report.v2",
        "status": "HELP_OUTPUTS_MATCH_RETAINED_INPUTS",
        "languages": ["en", "ru"],
        "inputs": {**{name: digest(content) for name, content in inputs.items()},
                   "bindings/index.json.gz:contracts": semantic_digest(preserved_index)},
        "coverage": {
            "components": len(used_components), "methods": len(records),
            "pages": {"en": len(english), "ru": len(pages) - len(english)},
            "typed_adapters": len(adapters),
            "library_examples": len(examples),
            "group_examples": len(group_examples),
            "paired_worked_examples": len(worked),
            "paired_worked_components": len({example["component"] for example in worked}),
            "group_preparations": sum(e.get("preparation") is True for e in group_examples.values()),
            "required_source_texts": len(required),
            "translated_source_texts": len(required),
            "unused_catalogue_entries": len(translations.translations.keys() - required),
            "arguments_with_local_russian_meaning": sum(bool(argument.get("description_ru"))
                for record in records.values() for argument in record["arguments"]),
            "arguments_with_meaning": coverage["counts"]["arguments_with_meaning"],
            "arguments_with_inferred_meaning": coverage["counts"]["arguments_with_inferred_meaning"],
            "arguments_without_meaning": coverage["counts"]["arguments_without_meaning"],
            "external_references": coverage["external_references"],
            "implementations": implementations["coverage"]["counts"],
        },
        "bilingual_generation": {
            "status": "RENDERED_FROM_RETAINED_HELP_AND_BINDING_CONTRACTS",
            "pages": len(pages),
            "argument_types": "EXACT_NATIVE_ADAPTER_DATA",
            "adapter_links": "FIRST_BODY_DECLARATION",
            "implementation_links": "SOURCE_BODY_LINE_IN_VIEWER",
        },
        "preserved": {
            "bindings_index_except_generated_files_sha256": semantic_digest(preserved_index),
            "generated_hashes_except_help_markdown_and_index_sha256": semantic_digest(preserved_files),
            "native_generation_report_sha256": digest(native_bytes) if native_bytes is not None else None,
        },
        "scope": {
            "header_extraction": "NOT_RUN", "adapter_sources": "UNCHANGED",
            "implementation_lookup": "RETAINED_SOURCE_BODY_SCAN",
            "retained_help_index": "UNCHANGED_INPUT",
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
          f"{sum(coverage['pages'].values())} English/Russian pages; exact adapter DATA and body links")
    if args.generate:
        print(f"Updated {changed} help/index/report files; no native contract extraction, adapter regeneration or native execution")


if __name__ == "__main__":
    main()
