#!/usr/bin/env python3
# dev/k3-work/mac-haiku/group_literals.py (mac-haiku, 23 December 2026, for examples): the list of every type group in lmx-dev/kernel-3/
# (kernel/ and tests/) whose members ALL have literal values, written to dev/k3-work/examples/GROUP-LITERALS.md: file:line, the line, and
# whether it stands in the DATA of a unit or in the body of a method.
# A type group is a line `TYPE: name := value, name := value` (TYPE a word of lower case or a name beginning with @). A literal is an
# integer (with U or L suffixes, hexadecimal too), a floating number, a character in '...', or a string in "...". A group with one member
# without a value, or with a non-literal value, is not listed (its line is counted in the summary).
# The place: the nearest header above the line whose indentation is smaller. A header is `Name:` alone on its line. A header whose name
# starts with a capital letter is a unit; any other header is a method or a control form (if:, while:, else:). A line whose nearest header
# is a unit stands in its DATA; any other line stands in a method body (the method is the nearest one of the lower-case headers).
#   python3 -B dev/k3-work/mac-haiku/group_literals.py    (from the root of the checkout)
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCES = [ROOT / "lmx-dev" / "kernel-3" / "kernel", ROOT / "lmx-dev" / "kernel-3" / "tests"]
OUT = ROOT / "dev" / "k3-work" / "examples" / "GROUP-LITERALS.md"
HEADER = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*$")
GROUP = re.compile(r"^(\s*)([a-z_@][A-Za-z0-9_]*):\s+(\S.*)$")
MEMBER = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:=\s*(\S.*?)\s*$")
LITERAL = [
    re.compile(r"^[+-]?(0[xX][0-9a-fA-F]+|\d+)[uUlL]*$"),
    re.compile(r"^[+-]?(\d+\.\d*|\.\d+|\d+)([eE][+-]?\d+)?[fFlL]?$"),
    re.compile(r"^'(\\.|[^'\\])+'$"),
    re.compile(r'^"(\\.|[^"\\])*"$'),
]


def split_members(text):
    """The members of a group line, split at the commas that are outside quotes and brackets."""
    parts, depth, quote, current = [], 0, None, ""
    i = 0
    while i < len(text):
        ch = text[i]
        if quote:
            current += ch
            if ch == "\\" and i + 1 < len(text):
                current += text[i + 1]
                i += 1
            elif ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            current += ch
        elif ch in "([{":
            depth += 1
            current += ch
        elif ch in ")]}":
            depth -= 1
            current += ch
        elif ch == "," and depth == 0:
            parts.append(current.strip())
            current = ""
        else:
            current += ch
        i += 1
    if current.strip():
        parts.append(current.strip())
    return parts


def is_literal(value):
    return any(pattern.match(value) for pattern in LITERAL)


def scan(path):
    """(line number, place, line text) for each listed group of one file, and the count of group lines that were not listed."""
    found, skipped = [], 0
    stack = []  # (indent, name)
    lines = path.read_text(encoding="utf-8").split("\n")
    for number, raw in enumerate(lines, 1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        header = HEADER.match(raw)
        group = None if header else GROUP.match(raw)
        if group:
            members = split_members(group.group(3))
            pairs = [MEMBER.match(m) for m in members]
            if members and all(pairs) and all(is_literal(p.group(2)) for p in pairs):
                place = describe(stack, indent)
                found.append((number, place, stripped))
            elif any(MEMBER.match(m) for m in members):
                skipped += 1
            continue
        if header:
            while stack and stack[-1][0] >= indent:
                stack.pop()
            stack.append((indent, header.group(2)))
    return found, skipped


def describe(stack, indent):
    """Where a line of the given indentation stands: DATA of a unit, or a method body."""
    above = [(i, name) for i, name in stack if i < indent]
    if not above:
        return "at the top of the file"
    name = above[-1][1]
    if name[0].isupper():
        return f"DATA of {name}"
    method = next((n for _, n in reversed(above) if not n[0].isupper()), name)
    unit = next((n for _, n in reversed(above) if n[0].isupper()), "?")
    return f"method body: {unit}\\{method}"


def main():
    rows, skipped_total, files = [], 0, 0
    for folder in SOURCES:
        for path in sorted(folder.glob("*.lm2")):
            files += 1
            found, skipped = scan(path)
            skipped_total += skipped
            for number, place, text in found:
                rows.append((str(path.relative_to(ROOT)), number, place, text))
    data = sum(1 for r in rows if r[2].startswith("DATA"))
    kernel_rows = sum(1 for r in rows if r[0].startswith("lmx-dev/kernel-3/kernel/"))
    body = len(rows) - data
    lines = [
        "# Групповые описания с литеральными значениями в `kernel-3/`",
        "",
        "Список сделан скриптом `dev/k3-work/mac-haiku/group_literals.py` (23 декабря 2026, для examples). Охвачены "
        f"`lmx-dev/kernel-3/kernel/` и `lmx-dev/kernel-3/tests/`: {files} файлов.",
        "",
        "Тип-группа — строка `ТИП: имя := значение, имя := значение`, у каждого члена есть литеральное значение "
        "(целое с суффиксом U или L, число с точкой, символ в апострофах, строка в кавычках). Групповые строки, где есть член "
        f"без значения или нелитеральное значение, в список не входят; таких строк {skipped_total}.",
        "",
        f"Всего: {len(rows)} строк ({kernel_rows} в `kernel/`, {len(rows) - kernel_rows} в `tests/`); в DATA единиц — {data}; "
        f"в телах методов — {body}.",
        "",
        "| файл:строка | где | строка |",
        "|---|---|---|",
    ]
    for rel, number, place, text in rows:
        lines.append(f"| `{rel}:{number}` | {place} | `{text.replace('`', chr(39))}` |")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(rows)} lines ({data} in DATA, {body} in method bodies); "
          f"{skipped_total} group lines not listed")


if __name__ == "__main__":
    main()
