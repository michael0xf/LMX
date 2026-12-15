#!/usr/bin/env python3
"""Render pattern pages without replacing reviewed prose with old agent notes.

Code and catalogue descriptions live in each group's patterns.json. Reviewed
page prose lives in provenance/pattern-pages/<group>/*.md.in; its links are
relative to the published page. {{listing:LANGUAGE}} and {{metrics}} insert
complete current listings and their sizes. Statistics/PDF/XLSX summaries
retain their separate generators.
"""
from pathlib import Path
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT.parents[2] / "provenance/pattern-pages"
LANG = {
    "LMX": ("lmx", "lm3", "lmx"), "Java": ("java", "java", "java"),
    "Go": ("go", "go", "go"), "Python": ("python", "py", "python"),
    "C#": ("csharp", "cs", "csharp"), "Erlang": ("erlang", "erl", "erlang"),
    "Rust": ("rust", "rs", "rust"), "TypeScript": ("typescript", "ts", "typescript"),
}


def order(pattern):
    return (pattern.get("paired_with", pattern["id"]),
            pattern.get("kind") == "implementation", pattern["id"])


def metric(code):
    return sum(not c.isspace() for c in code), sum(bool(line.strip()) for line in code.splitlines())


def link(pattern, language="ru", directory=None):
    stem = f"{pattern['id']:03d}_{pattern['slug']}_comparision"
    if language == "en" and directory and (ROOT / directory / (stem + ".en.md")).is_file():
        return stem + ".en.md"
    return stem + ".md"


def related(pattern, by_id, language, directory):
    implementation = pattern.get("kind") == "implementation"
    ids = pattern.get("usage_ids", []) if implementation else pattern.get("implementation_ids", [])
    if not ids:
        return ""
    if language == "ru":
        title = "Примеры использования" if implementation else "Отдельное сравнение реализации"
    else:
        title = "Usage examples" if implementation else "Separate implementation comparison"
    return "**" + title + ":** " + ", ".join(
        f"[{i:03d}. {by_id[i]['name']}]({link(by_id[i], language, directory)})" for i in ids)


def render_page(pattern, template):
    result = template
    sizes = ["| Язык | Непробельные символы | Непустые строки |",
             "| --- | ---: | ---: |"]
    for listing in pattern["listings"]:
        language = listing["language"]
        code = listing["code"].strip() + "\n"
        marker = "{{listing:" + language + "}}"
        if result.count(marker) != 1:
            raise ValueError(f"Expected one {marker} in {link(pattern)}")
        result = result.replace(marker, "```" + LANG[language][2] + "\n" + code + "```")
        chars, lines = metric(code)
        sizes.append(f"| {language} | {chars} | {lines} |")
    if result.count("{{metrics}}") != 1:
        raise ValueError("Expected one metrics table in " + link(pattern))
    result = result.replace("{{metrics}}", "\n".join(sizes))
    if re.search(r"\{\{(?:listing:[^}]+|metrics)\}\}", result):
        raise ValueError("Unexpanded page field in " + link(pattern))
    return result.rstrip() + "\n"


def render_catalogue(group, directory, language):
    ru = language == "ru"
    by_id = {p["id"]: p for p in group["patterns"]}
    parts = ["# LMX: " + group["group_title_" + language], group["rationale_" + language],
             group["overview_" + language], "## " + ("Файлы" if ru else "Files")]
    parts.append("\n".join(f"- [{label}](LMX_Comparison_{directory}.{suffix})" for label, suffix in
                           (("Markdown", "md"), ("Excel", "xlsx"), ("PDF", "pdf"), ("CSV", "csv"))))
    parts.append("## " + ("Каталог" if ru else "Catalog"))
    for pattern in sorted(group["patterns"], key=order):
        parts.append(f"### {pattern['id']:03d}. [{pattern['name']}]({link(pattern, language, directory)})")
        authored = pattern.get("catalog_text_" + language)
        if authored:
            parts.append(authored)
            continue
        parts.extend((pattern["summary_" + language], related(pattern, by_id, language, directory),
                      ("**Сценарий:** " if ru else "**Scenario:** ") + pattern["scenario_" + language],
                      ("**Наблюдение:** " if ru else "**Observation:** ") + pattern["expected_" + language],
                      pattern["comparison_" + language]))
    return "\n\n".join(part for part in parts if part) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify generated files without writing")
    args = parser.parse_args()
    mismatches = []
    records = 0

    def publish(path, content):
        if path.is_file() and path.read_text() == content:
            return
        if args.check:
            mismatches.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)

    groups = sorted(ROOT.glob("0[1-8]_*/patterns.json"))
    for source in groups:
        group = json.loads(source.read_text())
        directory = source.parent
        for pattern in group["patterns"]:
            template = TEMPLATES / directory.name / (link(pattern) + ".in")
            if not template.is_file():
                raise ValueError("Add reviewed page prose before publishing: " + str(template))
            publish(directory / link(pattern), render_page(pattern, template.read_text()))
            for listing in pattern["listings"]:
                folder, extension, _ = LANG[listing["language"]]
                name = f"{pattern['id']:03d}_{pattern['slug']}.{extension}"
                publish(directory / "examples" / folder / name, listing["code"].strip() + "\n")
            records += 1
        for language in ("ru", "en"):
            publish(directory / f"LMX_Design_Patterns.{language}.md",
                    render_catalogue(group, directory.name, language))
    if mismatches:
        raise SystemExit("Out-of-date pattern pages: " + ", ".join(mismatches))
    print(json.dumps({"groups": len(groups), "comparison_records": records,
                      "source_mirrors": records * 3, "mode": "check" if args.check else "write"}))


if __name__ == "__main__":
    main()
