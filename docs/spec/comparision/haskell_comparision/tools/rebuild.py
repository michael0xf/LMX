#!/usr/bin/env python3
"""Refresh LMX mirrors and measurements from the authored Haskell suite files."""
from pathlib import Path
import json
import re
import sys

sys.dont_write_bytecode = True
GROUP = Path(__file__).resolve().parents[1]
EXAMPLES = GROUP.parent
sys.path.insert(0, str(EXAMPLES.parent / "patterns/tools"))
from lmx_style_variants import STYLES, measure, read_variant, validate_variants


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def update_page(entry):
    page = EXAMPLES / entry["lmx_style_comparison"]
    text = page.read_text(encoding="utf-8")
    variants = entry["lmx_variants"]
    shared = entry["style_relation"] == "same_minimal_form"
    bodies = [variants[s] for s in (("functional",) if shared else STYLES)]
    matches = list(re.finditer(r"```lmx\n.*?\n```", text, re.S))
    if len(matches) != len(bodies):
        raise ValueError(f"{entry['id']}: wrong number of LMX listings")
    for match, variant in reversed(list(zip(matches, bodies))):
        text = text[:match.start()] + "```lmx\n" + variant["code"] + "```" + text[match.end():]
        source = Path(variant["source_file"]).relative_to(GROUP.name).as_posix()
        pattern = (r"(\]\(" + re.escape(source) + r"\)\. [^\n\d]*)"
                   r"\d+ непробельных символов; \d+ непустых строк\.")
        numbers = variant["metrics"]
        summary = (f"{numbers['characters']} непробельных символов; "
                   f"{numbers['nonblank_lines']} непустых строк.")
        text, count = re.subn(pattern, lambda m: m[1] + summary, text)
        if count != 1:
            raise ValueError(f"{source}: expected one caption")
    for style, label in zip(STYLES, ("процедурный", "функциональный")):
        numbers = variants[style]["metrics"]
        prefix = f"| LMX — {label} |"
        row = f"{prefix} {numbers['characters']} | {numbers['nonblank_lines']} |"
        text, count = re.subn("^" + re.escape(prefix) + ".*$", row, text, flags=re.M)
        if count != 1:
            raise ValueError(f"{entry['id']}: expected one summary row for {style}")
    page.write_text(text, encoding="utf-8")


def update_review(entries):
    lines = [
        "# Две формы LMX для 24 сценариев с примерами на Haskell",
        "",
        "Таблица показывает число непробельных символов полного исходника. "
        "Для Haskell в объём входят модули приложения и их собственные зависимости. "
        "Для LMX обе формы включают объявления и Throws. "
        "Размер аналогии виден в таблице, но не входит в сумму полных пар.",
        "",
        "| Сценарий | Процедурный LMX | Функциональный LMX | Haskell | Статус | Соотношение форм |",
        "| --- | ---: | ---: | ---: | --- | --- |",
    ]
    totals = [0, 0, 0]
    pairs = 0
    for item in entries:
        values = [item["lmx_variants"][style]["metrics"]["characters"] for style in STYLES]
        values.append(item["foreign_full_metrics"]["characters"])
        if item["pair_ratio_eligible"]:
            totals = [a + b for a, b in zip(totals, values)]
            pairs += 1
        label = f"[{item['id']}]({item['lmx_style_comparison']})"
        row = [label, *map(str, values), item["status"], item["style_relation"]]
        lines.append("| " + " | ".join(row) + " |")
    lines += [f"| **Всего полных пар ({pairs})** | {totals[0]} | {totals[1]} | {totals[2]} | | |", "",
              "Совпадающие формы используют один исходник. В таблице у каждого стиля своя колонка. "
              "Статус исполнения LMX остаётся `NOT_RUN`.", "",
              "Таблицу обновляет [генератор Haskell](haskell_comparision/tools/rebuild.py)."]
    (EXAMPLES / "OPTIMIZATION_REVIEW.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    index_path, mirrors_path = GROUP / "comparison_index.json", EXAMPLES / "variants.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    mirrors = json.loads(mirrors_path.read_text(encoding="utf-8"))
    by_id = {item["id"]: item for item in mirrors["records"]}
    for entry in index["entries"]:
        mirror = by_id[entry["id"]]
        for style in STYLES:
            variant = entry["lmx_variants"][style]
            code = read_variant(variant, EXAMPLES)
            numbers = measure(code)
            variant.update(code=code, metrics=numbers, source_sha256=numbers["sha256"])
        errors = validate_variants(entry, EXAMPLES)
        if errors:
            raise ValueError((entry["id"], errors))
        main_body = entry["lmx_variants"]["functional"]
        if main_body["source_file"] != entry["lmx_source"]:
            raise ValueError(entry["id"] + ": inconsistent compatibility source")
        entry["lmx_source_sha256"] = main_body["source_sha256"]
        mirror["lmx_variants"] = entry["lmx_variants"]
        for copy in mirror["variants"]:
            source = entry["lmx_variants"][copy["id"]]
            copy.update(code=source["code"], metrics=source["metrics"])
        if entry["id"] == "H03":
            body = entry["lmx_variants"]["procedural"]["code"]
            helper, separator, _ = body.partition("\nAddition:\n")
            if not separator:
                raise ValueError("H03: missing boundary between capture and example")
            (EXAMPLES / "libraries/lmx/ProceduralCapture.lm3").write_text(
                helper.rstrip() + "\n", encoding="utf-8")
        update_page(entry)
    update_review(index["entries"])
    save(index_path, index)
    save(mirrors_path, mirrors)


if __name__ == "__main__":
    main()
