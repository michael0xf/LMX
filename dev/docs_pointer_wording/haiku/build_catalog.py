"""Catalogue of documentation places with an untyped pointer shown as `@: name Type` (FABLE-HAIKU-POINTER-WORDING-20261129-01).

Scope (tracked files of the working tree, git ls-files):
  docs/spec/      *.md, *.lm2, *.lm3, *.lmx (recursive); the folders named history and files with archive in the name are out
  provenance/     *.md (recursive)
  tests/doc_examples/   all files (recursive); folders named history are out; files that are not UTF-8 text are out
  READ.ME         the root file
Not in scope: LMX_blog/, docs/tasks/.

Pass 1 (P1): the regex of the task, `@: [A-Za-z_][A-Za-z0-9_]* [A-Z][A-Za-z0-9_]*`, one row per line.
Pass 2 (P2): verbal wording: сохраняет ссылку на, хранит ссылку на, универсальн, keeps a reference to,
  stores a reference to, universal reference, void (word).

Classes (automatic, by the paragraph of the line: lines between blank lines; code fences are not separate):
  А  pointer shown (P1 in the paragraph) and no universal/void statement in the paragraph
  Б  pointer shown and the paragraph says it is universal / void / arbitrary Structure
  В  verbal wording (P2) without a pointer record in the paragraph, in a pointer context
  Г  other: C `void` (function or type), or wording without a pointer context
The column "typed" tells whether the same paragraph has a typed form `@Type: name value` (A and Б only).
Usage: python -I -B build_catalog.py     (writes CATALOG.md next to this file)
"""
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = HERE / "CATALOG.md"

P1 = re.compile(r"@: [A-Za-z_][A-Za-z0-9_]* [A-Z][A-Za-z0-9_]*")
# Lowercase second word, alone at the end of the line (or before a comment): `@: ptr knownModel`, `@: ptr myModel`.
# Expressions such as `@: result a + b` are not matched.
P1B = re.compile(r"@: [A-Za-z_][A-Za-z0-9_]* [a-z_][A-Za-z0-9_]*\s*(?:#.*)?$")


# Inline record in prose: the form in backticks inside a sentence, `@: ptr myModel` declares ...
P1I = re.compile(r"`@: [A-Za-z_][A-Za-z0-9_]* [A-Za-z_][A-Za-z0-9_]*")


def is_p1(s):
    return bool(P1.search(s) or P1B.search(s) or P1I.search(s))
P2 = re.compile(r"сохраняет ссылку на|хранит ссылку на|универсальн|keeps a reference to|stores a reference to"
                r"|universal reference|\bvoid\b", re.I)
UNIV = re.compile(r"универсальн|void-указател|void pointer|void\*|произвольн|любой\s+(структур|Structure)"
                  r"|любую\s+(структур|Structure)|universal|arbitrary|any\s+(structure|Structure)", re.I)
TYPED = re.compile(r"@[A-Za-z_][A-Za-z0-9_.]*:")
PTR_CTX = re.compile(r"ссылк|указател|reference|pointer|ptr|Structure|структур", re.I)
C_VOID = re.compile(r"\bvoid\s+\*?\s*[A-Za-z_]\w*\s*\(|\bvoid\s*\*|\bvoid\s+\w+\s*;", re.I)

PREFIX = [("docs/spec/", "S:"), ("provenance/", "P:"), ("tests/doc_examples/", "E:"), ("READ.ME", "R")]


def git_files():
    out = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, check=True).stdout.decode("utf-8")
    return [f for f in out.split("\n") if f]


def in_scope(path):
    parts = path.split("/")
    if "history" in parts:
        return None, "history folder"
    if path == "READ.ME":
        return "R", ""
    if path.startswith("docs/spec/"):
        if "archive" in path.lower():
            return None, "archive name"
        if path.endswith((".md", ".lm2", ".lm3", ".lmx")):
            return "S:", ""
        return None, "extension"
    if path.startswith("provenance/"):
        return ("P:", "") if path.endswith(".md") else (None, "extension")
    if path.startswith("tests/doc_examples/"):
        return "E:", ""
    return None, "outside scope"


def short(path):
    for p, tag in PREFIX:
        if path.startswith(p):
            return tag + path[len(p):] if tag != "R" else "READ.ME"
    return path


def paragraph(lines, i):
    s = i
    while s > 0 and lines[s - 1].strip():
        s -= 1
    e = i
    while e + 1 < len(lines) and lines[e + 1].strip():
        e += 1
    return "\n".join(lines[s:e + 1])


def classify(lines, i):
    line = lines[i]
    para = paragraph(lines, i)
    shows = is_p1(para)
    typed = "да" if TYPED.search(para) else "нет"
    if is_p1(line):
        if P1.search(line):
            note = "pointer record"
        elif P1B.search(line):
            note = "pointer record, второе слово строчное"
        else:
            note = "pointer record в предложении (обратные кавычки)"
        return ("Б" if UNIV.search(para) else "А"), typed, note
    m = P2.search(line)
    if not m:
        return None, None, None
    word = m.group(0).lower()
    if word == "void" and C_VOID.search(line):
        return "Г", "", "void в значении C (функция или тип)"
    if shows:
        return ("Б" if UNIV.search(para) else "А"), typed, "словесная форма рядом с записью"
    if PTR_CTX.search(para) and word != "void":
        return "В", "", "словесное описание без записи"
    if word == "void" and re.search(r"void-указател|void pointer", para, re.I):
        return "В", "", "словесное описание без записи"
    return "Г", "", "без указательного контекста: " + word


def main():
    files = git_files()
    kept, excluded = [], Counter()
    for f in files:
        tag, why = in_scope(f)
        if tag is None:
            excluded[why] += 1
            continue
        kept.append((tag, f))
    rows = []
    not_text = []
    per_file = Counter()
    for tag, f in kept:
        raw = (REPO / f).read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            not_text.append(f)
            continue
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if not (is_p1(line) or P2.search(line)):
                continue
            cls, typed, note = classify(lines, i)
            if cls is None:
                continue
            frag = line.strip().replace("|", "/")
            if len(frag) > 60:
                frag = frag[:59] + "…"
            rows.append((f, i + 1, frag, cls, typed, note))
            per_file[f] += 1
    rows.sort(key=lambda r: (r[0], r[1]))
    cls_total = Counter(r[3] for r in rows)
    cls_by_file = defaultdict(Counter)
    for r in rows:
        cls_by_file[r[0]][r[3]] += 1

    out = []
    out.append("# Каталог: нетипизированный указатель `@: name Type` в документации")
    out.append("")
    out.append("Задание: FABLE-HAIKU-POINTER-WORDING-20261129-01 (fable_pc, TASK-HAIKU-1.md). Только поиск и каталог;")
    out.append("документация не менялась, коммитов нет. Исполнитель: haiku. Сборка: `build_catalog.py` (этот каталог).")
    out.append("")
    out.append("Классы: А — запись `@: name Type` без пояснения; Б — то же, рядом сказано, что ссылка универсальная или void;")
    out.append("В — словесное описание без записи; Г — прочее (C `void`, слово вне указательного контекста). Классы назначены")
    out.append("автоматически по абзацу строки (абзац — строки между пустыми); вручную каждое место не проверялось.")
    out.append("Колонка «типизированная форма» — есть ли в том же абзаце `@Тип: имя` (только для А и Б).")
    out.append("Отбор: регулярное выражение задания (второе слово с заглавной) и вариант со строчным вторым словом,")
    out.append("стоящим одно в конце строки (`@: ptr knownModel`); выражения вроде `@: r a + b` не отбираются.")
    out.append("Сокращения путей: `S:` = docs/spec/, `P:` = provenance/, `E:` = tests/doc_examples/, `R` = READ.ME.")
    out.append("")
    out.append("## Итоги")
    out.append("")
    out.append(f"Мест (строк таблицы): {len(rows)}; файлов с местами: {len(per_file)}.")
    out.append("")
    out.append("| класс | мест |")
    out.append("| --- | --- |")
    for c in ["А", "Б", "В", "Г"]:
        out.append(f"| {c} | {cls_total.get(c, 0)} |")
    out.append("")
    out.append("Из классов А и Б с типизированной формой в том же абзаце: "
               f"{sum(1 for r in rows if r[3] in ('А', 'Б') and r[4] == 'да')} из "
               f"{sum(1 for r in rows if r[3] in ('А', 'Б'))}.")
    out.append("")
    out.append("### По областям (места по классам)")
    out.append("")
    out.append("| область | А | Б | В | Г | всего |")
    out.append("| --- | --- | --- | --- | --- | --- |")
    area_cls = defaultdict(Counter)
    for r in rows:
        area_cls[r[0].split("/")[0] if r[0].startswith("docs/") else r[0].split("/")[0]][r[3]] += 1
    for area in sorted(area_cls):
        c = area_cls[area]
        out.append(f"| {area} | {c['А']} | {c['Б']} | {c['В']} | {c['Г']} | {sum(c.values())} |")
    out.append("")
    out.append("### По файлам (места по классам)")
    out.append("")
    out.append("| файл | А | Б | В | Г | всего |")
    out.append("| --- | --- | --- | --- | --- | --- |")
    for f in sorted(cls_by_file):
        c = cls_by_file[f]
        out.append(f"| {short(f)} | {c['А']} | {c['Б']} | {c['В']} | {c['Г']} | {sum(c.values())} |")
    out.append("")
    out.append("## Места")
    out.append("")
    out.append("| файл | строка | фрагмент | класс | типизированная форма рядом | примечание |")
    out.append("| --- | --- | --- | --- | --- | --- |")
    for f, ln, frag, cls, typed, note in rows:
        out.append(f"| {short(f)} | {ln} | `{frag}` | {cls} | {typed} | {note} |")
    out.append("")
    out.append("## Просмотрено")
    out.append("")
    out.append("Каталоги и расширения: docs/spec/ (*.md, *.lm2, *.lm3, *.lmx); provenance/ (*.md); tests/doc_examples/ (все файлы);")
    out.append("READ.ME. Исключено: LMX_blog/, docs/tasks/, папки history (tests/doc_examples/history/*.json, 2 файла), имена с archive")
    out.append("(docs/spec/ARCHIVE_MANIFEST.json не входит по расширению).")
    if excluded:
        out.append("Исключено при отборе файлов: " + ", ".join(f"{k} — {v}" for k, v in sorted(excluded.items())) + ".")
    if not_text:
        out.append(f"Не текст (не UTF-8), пропущено: {len(not_text)}: " + ", ".join(not_text[:10]) + (" ..." if len(not_text) > 10 else "") + ".")
    out.append(f"Файлов в области поиска: {len(kept)}; с местами: {len(per_file)}.")
    out.append("")
    out.append("Команды (git, рабочее дерево, отслеживаемые файлы):")
    out.append("")
    out.append("```")
    out.append("git ls-files            # список файлов")
    out.append("python -I -B dev/docs_pointer_wording/haiku/build_catalog.py   # классы и таблица")
    out.append("git grep -n -E '@: [A-Za-z_][A-Za-z0-9_]* [A-Z][A-Za-z0-9_]*' -- docs/spec provenance tests/doc_examples READ.ME")
    out.append("```")
    out.append("")
    OUT.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print("rows", len(rows), dict(cls_total), "files", len(per_file), "kept", len(kept), "excluded", dict(excluded), "not_text", len(not_text))


if __name__ == "__main__":
    main()
