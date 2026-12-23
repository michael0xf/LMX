#!/usr/bin/env python3
# dev/k3-work/examples/count_table.py (examples, 23 December 2026): the count tables and the refusal-words table of TABLE.md are
# computed here from its program rows, and every row is checked against outcomes-gen61-2.tsv (one line per program of the tool gen61/2,
# made by dev/k3-work/mac-haiku/examples-batch/merge_outcomes.py). A row's label is in its last column, «итог»; the label must fit the
# outcomes of the row's programs (RULES). Each program of the 114 appears exactly once, in a program cell, in backquotes. The marked
# parts of TABLE.md are written by this script only:
#   <!-- counts:N --> ... <!-- /counts:N -->   the count table of portion N (1 to 4)
#   <!-- words --> ... <!-- /words -->         the refusal-words table (its notes: words_notes.tsv, keyed by the words)
#   python3 -B dev/k3-work/examples/count_table.py            check; with no errors, write the marked parts
#   python3 -B dev/k3-work/examples/count_table.py --check    check only
# Exit 0: no errors. Exit 1: errors, listed; TABLE.md is not written.
import csv
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLE = HERE / "TABLE.md"
OUTCOMES = HERE / "outcomes-gen61-2.tsv"
NOTES = HERE / "words_notes.tsv"
PROGRAM = re.compile(r"^(?:p_)?[egrk]\d{3}[a-z0-9_]*$")

LABELS = {
    1: ["дают названное книгой значение",
        "часть примера даёт значение, другая форма отказана",
        "отказ переводчика, значения нет",
        "переводчик прошёл, C не собирается",
        "другое значение"],
    2: ["названное книгой значение или отказ совпали",
        "книга значения не называет; переводится",
        "объявления переводятся, обращение к ним отказано",
        "часть примера даёт значение, другая форма отказана",
        "сам пример переводится, чтение по пути даёт неверный C",
        "отказ переводчика"],
    3: ["названное книгой значение совпало",
        "книга значения не называет; переводится",
        "объявления переводятся, обращение к ним отказано",
        "часть примера даёт значение, другая форма отказана",
        "отказ переводчика",
        "принято то, что книга отвергает",
        "программы нет"],
    4: ["значение книги (или правил C, на которые она ссылается) совпало",
        "книга значения не называет; переводится",
        "часть примера даёт значение, другая форма отказана",
        "отказ переводчика",
        "программы нет"],
}

# what a label needs from the outcomes of the programs in its row
RULES = {
    "дают названное книгой значение": "all VALUE",
    "названное книгой значение совпало": "all VALUE",
    "книга значения не называет; переводится": "all VALUE",
    "принято то, что книга отвергает": "all VALUE",
    "значение книги (или правил C, на которые она ссылается) совпало": "all VALUE",
    "часть примера даёт значение, другая форма отказана": "mixed",
    "объявления переводятся, обращение к ним отказано": "mixed",
    "отказ переводчика, значения нет": "all REFUSED",
    "отказ переводчика": "all REFUSED",
    "программы нет": "no programs",
    "переводчик прошёл, C не собирается": "any",
    "другое значение": "any",
    "сам пример переводится, чтение по пути даёт неверный C": "any",
    "названное книгой значение или отказ совпали": "any",
}

PORTION_TITLE = {1: "Таблица", 2: "Порция 2", 3: "Порция 3", 4: "Порция 4"}


def load_outcomes():
    with OUTCOMES.open(encoding="utf-8") as handle:
        return {row["name"]: row for row in csv.DictReader(handle, delimiter="\t")}


def cells_of(line):
    """The cells of a table line; an escaped pipe (\\|) stays inside its cell."""
    parts = re.split(r"(?<!\\)\|", line.strip())
    return [part.strip() for part in parts[1:-1]]


def tokens(text):
    return [t for t in re.findall(r"`([^`]+)`", text) if PROGRAM.match(t)]


def parse_claim(text):
    t = text.replace("*", "").strip()
    if t.startswith("значени"):
        return ("VALUE", None)
    m = re.match(r"(\d+)\b", t)
    if m:
        return ("REFUSED", m.group(1))
    return None


def claim_word(text):
    """The refusal words of a claim: the backquoted word or the quoted phrase right after its code."""
    m = re.match(r"\s*\d+\s*(?:`([^`]+)`|«([^»]+)»)", text.replace("*", ""))
    if m:
        return m.group(1) or m.group(2)
    return None


def claims(cell):
    """(program, claim, claim text) for each program token of a program cell, in order."""
    out = []
    for segment in cell.split(";"):
        progs = tokens(segment)
        if not progs:
            continue
        text = segment.split("→", 1)[1] if "→" in segment else ""
        claim = parse_claim(text) if "→" in segment else None
        for prog in progs:
            out.append((prog, claim, text))
    return out


def word_key(code, words):
    """The key of a refusal in the words table: the first word of the reason, or the first words of a phrase."""
    reason = words.split(" in ")[0].strip()
    if code == "15":
        prefix = "a form is not written yet: "
        if reason.startswith(prefix):
            reason = reason[len(prefix):]
        parts = reason.split()
        first = parts[0] if parts else ""
        if re.fullmatch(r"[a-z_][a-z0-9_]*", first) and first not in ("a", "an", "the"):
            return first + " …"
        return " ".join(parts[:4])
    return "11 " + " ".join(reason.split()[:5])


def program_tables(lines):
    """Every table whose header has «программа → исход»: (portion, line number, header cells, row cells)."""
    tables = []
    section = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            section = line[3:].strip()
        if (line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|\s*-", lines[i + 1])
                and "программа → исход" in cells_of(line)):
            header = cells_of(line)
            portion = next((p for p, title in PORTION_TITLE.items() if section.startswith(title)), None)
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                rows.append((j + 1, cells_of(lines[j])))
                j += 1
            tables.append((portion, section, i + 1, header, rows))
            i = j
            continue
        i += 1
    return tables


def fit(label, outs, progs_count):
    rule = RULES.get(label)
    if rule is None:
        return "no rule for this label"
    if rule == "any":
        return None
    if rule == "no programs":
        return None if progs_count == 0 else "a program is named in this row"
    if not outs:
        return "no program of this row has an outcome"
    if rule == "all VALUE":
        return None if all(o == "VALUE" for o in outs) else "not every program gives a value"
    if rule == "all REFUSED":
        return None if all(o == "REFUSED" for o in outs) else "not every program is refused"
    if rule == "mixed":
        return None if {"VALUE", "REFUSED"} <= set(outs) else "a mixed label needs a value and a refusal"
    return "unknown rule"


def main():
    check_only = "--check" in sys.argv
    outcomes = load_outcomes()
    lines = TABLE.read_text(encoding="utf-8").split("\n")
    errors = []
    warnings = []
    seen = Counter()
    counts = {portion: {label: [] for label in LABELS[portion]} for portion in LABELS}
    words = {}
    p4_blocks = set()

    for portion, section, start, header, rows in program_tables(lines):
        if portion is None:
            errors.append(f"line {start}: a program table outside the portions ({section!r})")
            continue
        if "итог" not in header:
            errors.append(f"line {start}: the table has no «итог» column")
            continue
        prog_col = header.index("программа → исход")
        label_col = header.index("итог")
        for number, cells in rows:
            if len(cells) != len(header):
                errors.append(f"line {number}: {len(cells)} cells, the header has {len(header)}")
                continue
            block = re.match(r"(\d+(?:\+\d+)*)", cells[0])
            if not block:
                errors.append(f"line {number}: no block number in {cells[0]!r}")
                continue
            block = block.group(1)
            if portion == 4:
                p4_blocks.update(int(x) for x in re.findall(r"\d+", block))
            label = cells[label_col]
            if label not in LABELS[portion]:
                errors.append(f"line {number}: label {label!r} is not a label of portion {portion}")
                continue
            progs = []
            for prog, claim, text in claims(cells[prog_col]):
                seen[prog] += 1
                if prog not in outcomes:
                    errors.append(f"line {number}: `{prog}` is not one of the 114 programs")
                    continue
                if prog not in progs:
                    progs.append(prog)
                if claim is None:
                    continue
                kind, code = claim
                row = outcomes[prog]
                if kind == "VALUE" and row["outcome"] != "VALUE":
                    errors.append(f"line {number}: `{prog}` is claimed to give a value; the outcome is {row['outcome']} {row['code']}")
                if kind == "REFUSED":
                    if row["outcome"] != "REFUSED" or row["code"] != code:
                        errors.append(f"line {number}: `{prog}` is claimed refused with {code}; the outcome is "
                                      f"{row['outcome']} {row['code']}")
                    word = claim_word(text)
                    if word and word.lower() not in row["words"].lower():
                        errors.append(f"line {number}: `{prog}` claims the words {word!r}, not in: {row['words']!r}")
            outs = [outcomes[p]["outcome"] for p in progs]
            problem = fit(label, outs, len(progs))
            if problem:
                errors.append(f"line {number}: label {label!r} for block {block}: {problem} ({', '.join(progs) or 'no programs'})")
            counts[portion][label].append(block)
            first = next((p for p in progs if outcomes[p]["outcome"] == "REFUSED"), None)
            if first:
                key = word_key(outcomes[first]["code"], outcomes[first]["words"])
                entry = words.setdefault(key, [])
                if block not in entry:
                    entry.append(block)

    for name in outcomes:
        if seen[name] != 1:
            errors.append(f"`{name}` appears {seen[name]} times in the program cells; it must appear once")

    grammar_blocks = set(range(1, 64))
    start = next((k for k, l in enumerate(lines) if "Блоки, где книга говорит только о форме дерева" in l), None)
    if start is None:
        errors.append("the paragraph that lists the blocks with no program is not there")
    else:
        paragraph = []
        for line in lines[start:]:
            if not line.strip():
                break
            paragraph.append(line)
        listed = {int(x) for x in re.findall(r"(?<![\w.])\d+(?!\w)", " ".join(paragraph).split(":", 1)[1])}
        if len(listed) != 37 or listed & p4_blocks or listed | p4_blocks != grammar_blocks:
            errors.append(f"the blocks with no program ({len(listed)}) and the portion 4 rows do not cover blocks 1–63")

    notes = {}
    if NOTES.exists():
        for line in NOTES.read_text(encoding="utf-8").splitlines():
            if line.strip():
                key, _, note = line.partition("\t")
                notes[key] = note
    for key in words:
        if key not in notes:
            warnings.append(f"no note for the words {key!r}")

    if errors:
        for error in errors:
            print("ERROR", error)
        for warning in warnings:
            print("warning", warning)
        print(f"{len(errors)} error(s); TABLE.md is not written")
        sys.exit(1)

    def count_lines(portion):
        head = "| исход | блоков | блоки |" if portion == 4 else "| исход | строк | блоки |"
        out = [head, "|---|---|---|"]
        for label in LABELS[portion]:
            blocks = counts[portion][label]
            out.append(f"| {label} | {len(blocks)} | {', '.join(blocks)} |")
        return out

    def words_lines():
        out = ["| слова отказа | блоков | какие | наименьший отклоняемый кусок |", "|---|---|---|---|"]
        for key, blocks in sorted(words.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            out.append(f"| `{key}` | {len(blocks)} | {', '.join(blocks)} | {notes.get(key, '—')} |")
        return out

    bodies = {f"counts:{portion}": count_lines(portion) for portion in LABELS}
    bodies["words"] = words_lines()
    if not check_only:
        for name, body in bodies.items():
            start_marker = f"<!-- {name} -->"
            end_marker = f"<!-- /{name} -->"
            if start_marker not in lines or end_marker not in lines:
                errors.append(f"the markers {start_marker} and {end_marker} are not in TABLE.md")
                continue
            s = lines.index(start_marker)
            e = lines.index(end_marker)
            lines = lines[:s + 1] + body + lines[e:]
        if errors:
            for error in errors:
                print("ERROR", error)
            sys.exit(1)
        TABLE.write_text("\n".join(lines), encoding="utf-8")
    for warning in warnings:
        print("warning", warning)
    for name, body in bodies.items():
        print(f"{name}: {len(body) - 2} row(s)")
    print("the rows agree with outcomes-gen61-2.tsv; each of the 114 programs appears once"
          + ("" if check_only else "; the marked parts of TABLE.md are written"))


if __name__ == "__main__":
    main()
