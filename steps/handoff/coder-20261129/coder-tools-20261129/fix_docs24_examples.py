"""Fix three examples of the documentation that the parser refused (a decrease of two levels without a tail cutter,
grammar, closing blocks): one cutter line in every place, and record the P0 results of the catalogue in index.tsv.

    python fix_docs24_examples.py P0_TSV [--write]

Without --write nothing is written. P0_TSV is the table of the syntax check (id, file, result, exit, code, line,
column, text, runId) of the 162 texts that were "not checked".
"""
import hashlib
import io
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CAT = REPO / "tests/doc_examples"
GRAPH = "Graph dfa3bc9a"
# old text -> new text, in plain files (md blocks, .lm3 clients, catalogue sources) and in JSON code copies.
PLAIN = {
    "03_domain_and_persistence__016_repository_comparision.b01": (
        "            return: row\\id = id\n    find:\n", "            return: row\\id = id\n    ---\n    find:\n"),
    "05_cloud_and_resilience__039_retry_comparision.b02": (
        "            delay(1 << (attempt - 1))\n    run:\n", "            delay(1 << (attempt - 1))\n    ---\n    run:\n"),
    "LMX_examples_and_analogies.ru.b33": (
        "                    return: 0\n            i += 1\n", "                    return: 0\n                ---\n            i += 1\n"),
}
# The same in JSON string literals: the new line is the two characters backslash and n.
ESCAPED = {
    "05_cloud_and_resilience__039_retry_comparision.b02": (r"delay(1 << (attempt - 1))\n    run:\n", r"delay(1 << (attempt - 1))\n    ---\n    run:\n"),
    "LMX_examples_and_analogies.ru.b33": (r"                    return: 0\n            i += 1\n", r"                    return: 0\n                ---\n            i += 1\n"),
}
JSON_COPIES = {  # path -> (id, expected number of replacements)
    "docs/spec/patterns/05_cloud_and_resilience/patterns.json": ("05_cloud_and_resilience__039_retry_comparision.b02", 1),
    "docs/spec/patterns/examples/validation/primary_listings.json": ("LMX_examples_and_analogies.ru.b33", 1),
    "docs/spec/patterns/examples/variants.json": ("LMX_examples_and_analogies.ru.b33", 2),
    "docs/spec/patterns/examples/haskell/comparison_index.json": ("LMX_examples_and_analogies.ru.b33", 1),
}
DEBT = {  # refused by the parser today; right by the norm; the plan step that owes the parser
    "LMX_Fn_Receivers__API.b07": "21.12",
    "LMX_examples_and_analogies.ru.b17": "21.12",
}
LOG_RECORD = "запись 16 журнала правок"


def places(ident):
    rows = []
    for line in io.open(CAT / "places.tsv", encoding="utf-8").read().splitlines()[1:]:
        cells = line.split("\t")
        if cells[0] == ident:
            rows.append(cells)
    return rows


def main():
    p0 = {}
    for line in io.open(sys.argv[1], encoding="utf-8").read().splitlines()[1:]:
        cells = line.split("\t")
        p0[cells[0]] = cells
    assert len(p0) == 162, len(p0)
    write = "--write" in sys.argv
    changed = []       # (path, old bytes, new bytes)
    inserted = {}      # md document -> line number after which a line was inserted (new numbering)
    for ident, (old, new) in PLAIN.items():
        for row in places(ident):
            path = REPO / row[1]
            text = path.read_bytes().decode("utf-8")
            assert "\r" not in text and text.count(old) == 1, (ident, row[1], text.count(old))
            fixed = text.replace(old, new)
            changed.append((path, text, fixed))
            if row[2] == "block":
                assert row[1] not in inserted
                inserted[row[1]] = fixed[:fixed.index(new)].count("\n") + new[:new.index("\n")].count("\n") + 1
        source = CAT / "src" / (ident + ".lm3")
        text = source.read_bytes().decode("utf-8")
        assert text.count(old) == 1, ident
        changed.append((source, text, text.replace(old, new)))
    for rel, (ident, count) in JSON_COPIES.items():
        old, new = ESCAPED[ident]
        path = REPO / rel
        text = path.read_bytes().decode("utf-8")
        assert text.count(old) == count, (rel, text.count(old))
        changed.append((path, text, text.replace(old, new)))
    # places.tsv: the blocks after the inserted line of a document move one line down.
    places_old = (CAT / "places.tsv").read_bytes().decode("utf-8")
    lines = places_old.split("\n")
    moved = 0
    for number, line in enumerate(lines):
        cells = line.split("\t")
        if len(cells) == 5 and cells[0] != "id" and cells[1] in inserted and int(cells[4]) > inserted[cells[1]]:
            cells[4] = str(int(cells[4]) + 1)
            lines[number] = "\t".join(cells)
            moved += 1
    places_new = "\n".join(lines)
    # index.tsv: the parse result and the class decided by the norm.
    index_old = (CAT / "index.tsv").read_bytes().decode("utf-8")
    lines = index_old.split("\n")
    updated = {"passed": 0, "fixed": 0, "debt": 0}
    for number, line in enumerate(lines):
        cells = line.split("\t")
        if len(cells) != 9 or cells[0] not in p0:
            continue
        ident, result, code, code_text = cells[0], p0[cells[0]][2], p0[cells[0]][4], p0[cells[0]][7]
        note = cells[8].replace("; проверка разбора (p0) до наложения не выполнена", "")
        if result == "passed":
            assert cells[6] == "не проверен" and cells[3] == "-" and code == "-"
            cells[3], cells[6], cells[7] = "0", "-", "-"
            cells[8] = note + "; разбор: ok (%s)" % GRAPH
            updated["passed"] += 1
        elif ident in PLAIN and code == "13":
            cells[3], cells[6], cells[7] = "0", "fixed", LOG_RECORD
            cells[8] = ("%s; p0 13 до правки: снижение на два уровня без отсекателя (грамматика, закрытие блоков); "
                        "вставлен отсекатель ---; разбор исправленного текста: ok (%s)" % (note, GRAPH))
            updated["fixed"] += 1
        elif ident in DEBT and code == "6":
            cells[3], cells[6], cells[7] = code, "parser-debt:" + DEBT[ident], DEBT[ident]
            cells[8] = ("%s; p0 6 (unexpected character in field list): := после группы; групповое присваивание, "
                        "шаг %s; редакция 2026-11-24: поток полей copy читается без оболочки (%s)" % (note, DEBT[ident], GRAPH))
            updated["debt"] += 1
        else:
            raise SystemExit("unexpected result: %s %s %s" % (ident, result, code_text))
        lines[number] = "\t".join(cells)
    index_new = "\n".join(lines)
    print("files to change %d; places moved %d; index rows: %s" % (len(changed), moved, updated))
    for path, old, new in changed:
        print("   %s  %d -> %d lines" % (path.relative_to(REPO).as_posix(), old.count("\n"), new.count("\n")))
    if not write:
        return
    for path, old, new in changed:
        path.write_bytes(new.encode("utf-8"))
    (CAT / "places.tsv").write_bytes(places_new.encode("utf-8"))
    (CAT / "index.tsv").write_bytes(index_new.encode("utf-8"))
    print("written; index.tsv sha256 %s" % hashlib.sha256(index_new.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
