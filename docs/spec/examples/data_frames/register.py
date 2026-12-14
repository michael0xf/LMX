#!/usr/bin/env python3
"""Synchronize explicit DATA-frame examples and mirrors; never parse or run LMX."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BEGIN = "<!-- generated-data-frame-sources:start -->"
END = "<!-- generated-data-frame-sources:end -->"


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def table(header, rows):
    return "\n".join("\t".join(map(str, row)) for row in [header, *rows]) + "\n"


def expected_files(docs_only=False):
    catalogue = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    pending = ROOT / "tests/parser/current/data_frames/pending.json"
    previous_sources = {}
    if not docs_only and pending.is_file():
        previous_sources = {row['id']: row for row in
                            json.loads(pending.read_text(encoding='utf-8'))['sources']}
    outputs, places, rows, sources = {}, [], [], []
    readme = (HERE / "README.md").read_text(encoding="utf-8").split(BEGIN)[0].rstrip()
    readme += "\n\n" + BEGIN + "\n\n## Полные канонические исходники\n"
    observations = sum(len(case["observations"]) for case in catalogue["cases"])
    for block, case in enumerate(catalogue["cases"], 1):
        source = HERE / case["source"]
        data = source.read_bytes()
        code = data.decode("utf-8")
        if "\r" in code or not code.endswith("\n") or code.endswith("\n\n"):
            raise ValueError(f"Canonical source must have LF and exactly one final LF: {source}")
        ident = "data_frames__" + case["id"]
        readme += f"\n### {case['id']}: {case['title_ru']}\n\n{case['note_ru']}\n\n"
        for observation in case["observations"]:
            where = observation["ordinary_call"] or "R0"
            result = ("обычный отказ" if observation["kind"] == "ordinary_refusal"
                      else json.dumps(observation["expected"], ensure_ascii=False))
            readme += f"Наблюдение `{where}`: ожидается {result}. {observation['note_ru']}\n\n"
        readme += "```lmx\n"
        line = len(readme.splitlines()) + 1
        readme += code + "```\n"
        local = HERE / "doc_examples/src" / (ident + ".lm3")
        parser = ROOT / "tests/parser/current/data_frames" / (case["id"] + ".lmx")
        runtime = ROOT / "tests/l2/current/data_frames/src" / case["source"]
        for mirror in (local, parser, runtime):
            outputs[mirror] = code
        locations = [
            [ident, source.relative_to(ROOT).as_posix(), "file", "-", 1],
            [ident, (HERE / "README.md").relative_to(ROOT).as_posix(), "block", block, line],
        ]
        places.extend(locations)
        rows.append([ident, "fragment", 2, "-", "-", "-", "не проверен", catalogue["revision"], "Production NOT_RUN; " + case["source_role"]])
        sources.append({
            "id": case["id"], "source_role": case["source_role"],
            "canonical_source": source.relative_to(ROOT).as_posix(),
            "source_sha256": hashlib.sha256(data).hexdigest(), "source_bytes": len(data),
            "parser_source": parser.relative_to(ROOT).as_posix(),
            "runtime_source": runtime.relative_to(ROOT).as_posix(),
            "local_mirror": local.relative_to(ROOT).as_posix(),
            "markdown": (HERE / "README.md").relative_to(ROOT).as_posix(),
            "block": block, "line": line,
            "observations": case["observations"], "structural_checks": case["structural_checks"],
            "parser_execution": "NOT_RUN", "build_execution": "NOT_RUN", "runtime_execution": "NOT_RUN",
        })
        previous = previous_sources.get(case['id'])
        if previous:
            sources[-1]['previous_source_sha256'] = previous.get(
                'previous_source_sha256', previous['source_sha256'])
    readme += "\n" + END + "\n"
    outputs[HERE / "README.md"] = readme
    outputs[HERE / "doc_examples/places.tsv"] = table(["id", "doc", "kind", "block", "line"], places)
    outputs[HERE / "doc_examples/index.tsv"] = table(
        ["id", "kind", "places", "p0", "build", "run", "class", "step_or_fix", "note"],
        [["#graph", "-", "-", "label=NOT_RUN", "-", "-", "-", "-", "No production execution"], *rows])
    outputs[HERE / "doc_examples/README.md"] = """# Данные вызова

В [разборе](../README.md) приведены исходники и результаты вызовов.
Каталог `src` содержит копии исходников. [Указатель](places.tsv) связывает каждую копию с файлом и строкой в разборе.

Для обновления из корня проекта выполните `python3 -B docs/spec/examples/data_frames/register.py --docs-only`.
Параметр `--check` позволяет сравнить файлы без записи.
"""
    common = {
        "schema": "lmx-data-frame-pending-v1", "revision": catalogue["revision"],
        "source_profile": "repair-2026-12-14",
        "source_count": len(sources), "observation_count": observations,
        "parser_execution": "NOT_RUN", "build_execution": "NOT_RUN", "runtime_execution": "NOT_RUN",
        "execution_rule": catalogue["execution_rule"], "rules": catalogue["rules"],
        "canonical_catalogue": (HERE / "cases.json").relative_to(ROOT).as_posix(),
        "sources": sources,
    }
    parser_sources = [dict(row) for row in sources]
    for row in parser_sources:
        previous = previous_sources.get(row['id'], {})
        review = previous.get('historical_h27', previous.get('h27'))
        if review:
            # Source identity does not make a previous grammar edition current.
            row['historical_h27'] = review
    outputs[pending] = encoded({
        **common, "kind": "pending_production_parser_inputs", "registered_in_current_expectations": False,
        "sources": parser_sources,
        "required_checks": [
            "Parse the exact sources with production P0 and record actual trees or ordinary diagnostics.",
            "Preserve own call formals and free lexical access to the active DATA or CODE owner; a CODE address alone does not retain a completed frame.",
            "Negative runtime observations are not invented P0 errors.",
            "Observe named primitive records and true-only modifier address membership; do not invent shadow name or occurrence tables.",
        ],
    })
    outputs[ROOT / "tests/l2/current/data_frames/expectations.pending.json"] = encoded({
        **common, "kind": "pending_data_frame_runtime_and_graph_observations",
        "runtime_paths": ["interpreted", "native", "mixed"],
        "negative_rule": "An ordinary reached refusal is required. Crash, timeout and unrelated parser/build failure are not success; exact diagnostic codes must be observed from production.",
    })
    outputs[ROOT / "tests/l2/current/data_frames/README.md"] = (
        "# Текущие DATA-frame примеры для проверки\n\n"
        "Это точные копии канонических docs/spec/examples/data_frames. "
        "Они не являются переписанными goldens или свидетельством запуска. "
        "Все роли, обычные вызовы, нормативные значения и отрицательные "
        "наблюдения перечислены в expectations.pending.json.\n\n"
        "DATA fragments вызываются после обычного R0/setup; 010 — настоящий "
        "R0 CODE с DATA=0, 009 — чистый граф без искусственного entrypoint. "
        "Проверка копий: python docs/spec/examples/data_frames/register.py --check.\n")
    outputs[ROOT / ("tests/validation/data_frame_source_sync_" + catalogue["revision"].replace("-", "") + ".json")] = encoded({
        "schema": "lmx-data-frame-source-sync-v1", "revision": catalogue["revision"],
        "status": "SOURCE_MIRROR_SYNC", "source_count": len(sources), "markdown_places": len(places),
        "observation_count": observations, "sources": sources,
        "parser_execution": "NOT_RUN", "build_execution": "NOT_RUN", "runtime_execution": "NOT_RUN",
        "check": "python docs/spec/examples/data_frames/register.py --check",
    })
    if docs_only:
        outputs = {path: content for path, content in outputs.items()
                   if path.relative_to(ROOT).parts[0] == "docs"}
    return outputs, len(sources), observations


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--docs-only", action="store_true",
                        help="Synchronize documentation and local mirrors without creating tests outputs.")
    args = parser.parse_args()
    outputs, count, observations = expected_files(docs_only=args.docs_only)
    mismatches = []
    for path, value in outputs.items():
        data = value.encode("utf-8")
        if not path.is_file() or path.read_bytes() != data:
            mismatches.append(path.relative_to(ROOT).as_posix())
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    print(encoded({"status": "FAIL" if args.check and mismatches else "SOURCE_SYNC_PASS",
                   "sources": count, "observations": observations, "changed": mismatches,
                   "production_execution": "NOT_RUN"}).rstrip())
    return int(args.check and bool(mismatches))


if __name__ == "__main__":
    raise SystemExit(main())
