"""Rule 43 for the typed heads of tests/doc_examples/src (SONNET-HAIKU-TESTMIG-20261129-26).

Rule 43: a line `@: имя Тип` without a candidate is not changed by one rule; it is judged by meaning. A line whose name
is used later in the same file as a path (`имя\\...`) is a ready target and keeps its meaning; a line whose name has no
use in the file goes to review (class B). The check here is only the textual use, not the judgement.
"""
import csv
import re

TYPED_NO_CAND = re.compile(r"^\s*@: ([A-Za-z_]\w*) ([A-Za-z_][\w.]*)\s*(?:#.*)?$")


def rule43_lines(lines):
    """Return (line number, name, type, used later as a path) for each typed head without a candidate."""
    out = []
    for i, line in enumerate(lines):
        m = TYPED_NO_CAND.match(line)
        if not m:
            continue
        name, typ = m.group(1), m.group(2)
        pat = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(name) + r"\\")
        used = any(pat.search(lines[j]) for j in range(i + 1, len(lines)))
        out.append((i + 1, name, typ, "yes" if used else "no"))
    return out


def rule43_note(r43):
    if not r43:
        return ""
    used = sum(1 for _ln, _n, _t, u in r43 if u == "yes")
    return ("; правило 43: %d строк `@: имя Тип` без кандидата: готовая цель (имя\\... позже в файле) %d, "
            "без использования %d; решается по смыслу, тексты класса B не меняются") % (len(r43), used, len(r43) - used)


def write_tsv(rows, path):
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["file", "line", "name", "type", "used_later_as_path", "verdict"])
        for file, ln, name, typ, used in rows:
            verdict = ("готовая цель: строка сохраняется по смыслу (правило 43)" if used == "yes"
                       else "без использования в файле: решает смысл, класс B")
            w.writerow([file, ln, name, typ, used, verdict])
