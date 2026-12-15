"""Synchronize the additive assignment_forms cohort; do not execute LMX."""

import argparse
import hashlib
import json
from pathlib import Path

from register_expression_slices_examples import normalized, table


SPEC = Path(__file__).resolve().parents[1]
DOCS = SPEC.parent
EXAMPLES = SPEC / "examples/assignment_forms"
CATALOG = EXAMPLES / "doc_examples"


def expected_files():
    metadata = json.loads((EXAMPLES / "cases.json").read_text(encoding="utf-8"))
    cases = metadata["cases"]
    positives = sum(not case["negative"] for case in cases)
    negatives = len(cases) - positives
    readme = f"""# Присваивание и запись в срез

Операция `=` сравнивает значения. Запись `x :int 1` задаёт начальное значение нового `x`.
Последующее `x := 2` меняет эту же переменную. При присваивании группе мест `:=` вычисляет всю правую часть
и проверяет места назначения. Поэтому при обмене значениями ни одно из них не теряется.
Если слева одно поле ссылочного типа `@`, оно получает одну ссылку.

У записи в срез `.:` есть дополнительное правило. Если длина одной оси справа равна 1,
её единственное значение можно повторить вдоль этой оси. Остальные длины должны совпадать.
Оси сопоставляются начиная с последней.

[Глубина обхода](../../OPERATOR_DEPTH.ru.md) определяет, какие элементы попадут в операцию.
В `dest := fuse(expr)` сначала [создаётся результат](../../FUSION.ru.md), затем действует обычное
[присваивание](../../TENSOR_EXPRESSIONS.md). При отказе внутри `fuse` запись не начинается.

## Содержание

| Источник | Что показывает | Результат |
| --- | --- | --- |
"""
    for case in cases:
        state = "Отказ" if case["negative"] else "Значение"
        title = case["title"].replace("|", "\\|")
        readme += f"| [{case['source']}]({case['source']}) | {title} | {state} |\n"
    readme += f"""
## Как читать результаты

В {positives} примерах получается значение. Ещё {negatives} показывают, при каких условиях запись невозможна.
Если несовместимость размеров известна заранее, о ней сообщает транслятор.
Иначе её обнаруживает интерпретатор, когда дойдёт до выражения.
Возможные отказы методов, обрабатывающих отдельные числа, перечислены в `throws`.

## Полные положительные примеры
"""
    outputs, places, reports = {}, [], []
    index = [["#graph", "-", "-", "label=NOT_RUN", "-", "-", "-", "-",
              "No production Graph/parser/compiler/runtime executed for this cohort"]]
    negative_heading_written = False
    readme_path = EXAMPLES / "README.md"
    for block, case in enumerate(cases, 1):
        if case["negative"] and not negative_heading_written:
            readme += "\n## Примеры с отказом\n"
            negative_heading_written = True
        source = EXAMPLES / case["source"]
        code = normalized(source.read_text(encoding="utf-8"))
        ident = case["id"]
        readme += f"\n### {case['title']}\n\n"
        readme += f"[Полный исходник]({case['source']}) · `{case['entrypoint']}`.\n\n"
        if case["inputs"]:
            readme += "На входе `" + json.dumps(case["inputs"], ensure_ascii=False) + "`.\n\n"
        readme += "Ожидается `" + json.dumps(case["expected"], ensure_ascii=False) + "`.\n\n"
        readme += case["note"] + "\n\n```lmx\n"
        first_line = len(readme.splitlines()) + 1
        readme += code + "```\n"
        outputs[CATALOG / "src" / f"{ident}.lm3"] = code
        places += [
            [ident, "docs/" + source.relative_to(DOCS).as_posix(), "file", "-", 1],
            [ident, "docs/" + readme_path.relative_to(DOCS).as_posix(), "block", block, first_line],
        ]
        index.append([ident, "fragment", 2, "-", "-", "-", "не проверен",
                      metadata["revision"],
                      "Expected rejection; production NOT_RUN" if case["negative"]
                      else "Normative example; production NOT_RUN"])
        reports.append({
            **case, "source": source.relative_to(DOCS).as_posix(),
            "sha256": hashlib.sha256(code.encode()).hexdigest(),
            "markdown": readme_path.relative_to(DOCS).as_posix(),
            "block": block, "line": first_line, "source_markdown_sync": "PASS",
            "production_p0": "NOT_RUN", "production_translator": "NOT_RUN",
            "lmx_runtime": "NOT_RUN",
        })
    outputs[readme_path] = readme
    outputs[CATALOG / "index.tsv"] = table(
        ["id", "kind", "places", "p0", "build", "run", "class", "step_or_fix", "note"], index)
    outputs[CATALOG / "places.tsv"] = table(["id", "doc", "kind", "block", "line"], places)
    outputs[CATALOG / "README.md"] = """# Присваивание

В [разборе примеров](../README.md) рядом с каждым исходником приведён ожидаемый результат.
В `src` находятся копии исходников. Для поиска примера по его коду используйте [указатель](places.tsv).
В нём для каждого примера указаны файл и первая строка его текста в разборе.

Обновить копии из каталога `docs` можно командой `python spec/tools/register_assignment_examples.py`.
Параметр `--check` позволяет сравнить файлы без записи.
"""
    outputs[EXAMPLES / "negative/README.md"] = """# Отдельные ожидаемые отказы и диагностика

Эти исходники преднамеренно не завершаются успешным результатом при указанных
входах. Все тексты, вызовы, входы и ожидаемое состояние назначения приведены
в [общем README](../README.md#примеры-с-отказом).
Несовместимые формы массивов и выражения, которые нельзя объединить в `fuse`,
вызывают диагностику транслятора или интерпретатора.

""" + "".join(
        f"- [{Path(case['source']).name}]({Path(case['source']).name}): {case['title']}.\n"
        for case in cases if case["negative"]
    )
    outputs[SPEC / ("validation/assignment_forms_examples_" + metadata["revision"].replace("-", "") + ".json")] = json.dumps({
        "revision": metadata["revision"], "status": "SOURCE_MD_SYNC_PASS",
        "historical_reports": ["validation/assignment_forms_examples_20261202_v5.json", "validation/assignment_forms_examples_20261127.json"],
        "scope": "Additive assignment_forms cohort; no production execution",
        "examples": len(cases), "positive_examples": positives, "negative_fixtures": negatives,
        "places": len(places), "normalization": "LF and one final LF; all other bytes retained",
        "cases": reports,
    }, ensure_ascii=False, indent=2) + "\n"
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs, changed = expected_files(), []
    for path, content in outputs.items():
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            changed.append(path.relative_to(DOCS).as_posix())
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    print(json.dumps({"status": "FAIL" if args.check and changed else "PASS",
                      "production_execution": "NOT_RUN", "changed": changed}, ensure_ascii=False))
    return int(args.check and bool(changed))


if __name__ == "__main__":
    raise SystemExit(main())
