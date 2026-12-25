#!/usr/bin/env python3
# dev/k3-work/examples/programs_by_kernel.py (mac-haiku, for examples, 23 December 2026): the table PROGRAMS-BY-KERNEL.md, written from the
# run outputs and not typed: one row a program, one column a kernel, its commit at the head. A cell is VALUE, or the code and the words of a
# refusal (`15 <words>`, `11 <words>`), or the outcome word and its rest for any other line; blank where the program is not in that run.
# The last column, judgement, is read for a program that has an 11 in some column or has a line there, from judgements.tsv beside this file
# (program TAB judgement); a program with an 11 and no line there says `no judgement yet`. A refusal (15 or 11) of a program whose judgement
# starts with BOOK is counted apart, as `book`, in the counts: the reachable aim is the programs minus those.
# A run output that is not there is no reason to lose its column: the column is kept from the table that stands (the record), and the
# runs are disposable. A column with neither a run nor a record is empty and marked so.
#   python3 -B dev/k3-work/examples/programs_by_kernel.py [--run RUN_OUT ...] [--out PATH] [--judgements PATH]
# From the root of the checkout. The default runs are the columns of the table, in the order of DEFAULT_RUNS below, each with the label
# its column has in the table's head.
import argparse
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
RECORD = HERE / "PROGRAMS-BY-KERNEL.md"  # the table that stands: the record of every column
# the columns of the table, in its order: (run output, label of the column in the table's head); a run may be gone, its column is kept
DEFAULT_RUNS = [
    ("build/mac-haiku/examples-d91c2a732/run.out", "d91c2a732"),
    ("build/mac-haiku/examples-c51e2fbb9/run.out", "c51e2fbb9"),
    ("build/mac-haiku/examples-f472c8b6b/run.out", "f472c8b6b"),
    ("build/mac-haiku/examples-2716ce893/run.out", "2716ce893"),
    ("build/mac-haiku/examples-0d859c8d2/run.out", "0d859c8d2"),
    ("build/mac-haiku/examples-8355c3dd6/run.out", "8355c3dd6"),
    ("build/mac-haiku/examples-420db3690/run.out", "a7bdfaeef"),
    ("build/mac-haiku/examples-515365346/run.out", "e1d4a6e47"),
    ("build/mac-haiku/examples-c81693b3d/run.out", "c81693b3d"),
    ("build/mac-haiku/examples-5fed73496/run.out", "5fed73496"),
    ("build/examples/examples-0e2ced3a1/run.out", "0e2ced3a1"),
]
# the judgement of a refusal that the book itself states (judgements.tsv): counted apart from 15 and 11
BOOK = "refused, as the book says"
HEADER = re.compile(r"^examples on commit (\S+)")
VALUE = re.compile(r"^([A-Za-z0-9_]+) VALUE\b")
REFUSED = re.compile(r"^([A-Za-z0-9_]+) REFUSED (\d+): (.*)$")
OTHER = re.compile(r"^([A-Za-z0-9_]+) ([A-Z][A-Z_-]*)\b(.*)$")
CELL_SPLIT = re.compile(r"(?<!\\)\|")  # a table's cell boundary: a bar not escaped as \|


def read_run(path):
    """The commit at the head of a run output, and the cell of each program in it; (None, {}) where the file is not there yet."""
    if not path.is_file():
        return None, {}
    commit, cells = None, {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        head = HEADER.match(line)
        if head:
            commit = head.group(1)
            continue
        m = VALUE.match(line)
        if m:
            cells[m.group(1)] = "VALUE"
            continue
        m = REFUSED.match(line)
        if m:
            cells[m.group(1)] = f"{m.group(2)} {m.group(3).strip()}"
            continue
        m = OTHER.match(line)
        if m:
            cells[m.group(1)] = (m.group(2) + " " + m.group(3)).strip()
    return commit, cells


def read_table_column(path, label):
    """The cells of one column of the table that stands, found by its label in the head; {} where the table has no such column."""
    if not path.is_file():
        return {}
    labels, index, cells = None, None, {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("| program |"):
            labels = [c.strip() for c in CELL_SPLIT.split(line)[2:-2]]
            if label not in labels:
                return {}
            index = labels.index(label)
            continue
        if labels is None or not line.startswith("| ") or line.startswith("|---"):
            continue
        fields = CELL_SPLIT.split(line)
        cell = fields[2 + index].strip().replace("\\|", "|")
        if cell:
            cells[fields[1].strip()] = cell
    return cells


def read_judgements(path):
    found = {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            program, _, judgement = line.partition("\t")
            found[program.strip()] = judgement.strip()
    return found


def cell_text(text):
    return text.replace("|", "\\|")


def kind(cell):
    if cell == "":
        return "blank"
    if cell == "VALUE":
        return "VALUE"
    if cell.startswith("15 "):
        return "15"
    if cell.startswith("11 "):
        return "11"
    return "other"


def main():
    ap = argparse.ArgumentParser(description="the table of programs by kernel, from the run outputs")
    ap.add_argument("--run", action="append", help="a run output (build/mac-haiku/examples-<tag>/run.out); repeat for each column")
    ap.add_argument("--out", default=str(RECORD))
    ap.add_argument("--judgements", default=str(HERE / "judgements.tsv"))
    args = ap.parse_args()
    if args.run:
        wanted = [(pathlib.Path(p), pathlib.Path(p).parent.name.replace("examples-", "", 1)) for p in args.run]
    else:
        wanted = [(pathlib.Path(p), label) for p, label in DEFAULT_RUNS]
    columns = []  # (label in the head, cells, note for the counts)
    for path, fallback in wanted:
        commit, cells = read_run(path)
        if path.is_file():
            columns.append((commit or fallback, cells, ""))
            continue
        kept = read_table_column(RECORD, fallback)
        if kept:
            columns.append((fallback, kept, "kept from the table: its run output is gone"))
        else:
            columns.append(("not run yet", {}, "run output not there yet"))
    programs = sorted(set().union(*(cells.keys() for _, cells, _ in columns)))
    judgements = read_judgements(pathlib.Path(args.judgements))
    heads = [label for label, _, _ in columns]
    out = [
        "# Programs by kernel",
        "",
        "Written by `dev/k3-work/examples/programs_by_kernel.py` from the run outputs of examples' programs "
        "(`build/mac-haiku/examples-<tag>/run.out`), not typed. A column whose run output is gone is kept from this table, the record.",
        "One row a program, one column a kernel, its commit at the head. A cell is `VALUE`, or the code and the words of a refusal "
        "(`15 <words>`, `11 <words>`), or blank where the program is not in that run. The judgement is read from `judgements.tsv` "
        "for a program that has an 11 or is listed there. A refusal whose judgement is `refused, as the book says` is counted apart, "
        "as `book`, in the counts.",
        "",
        "| program | " + " | ".join(heads) + " | judgement |",
        "|---|" + "---|" * len(heads) + "---|",
    ]
    for program in programs:
        cells = [cells_of.get(program, "") for _, cells_of, _ in columns]
        judgement = ""
        if any(kind(cell) == "11" for cell in cells) or program in judgements:
            judgement = judgements.get(program, "no judgement yet")
        out.append("| " + " | ".join([program] + [cell_text(cell) for cell in cells] + [cell_text(judgement)]) + " |")
    out += ["", "## Counts", ""]
    book = {program for program in programs if judgements.get(program, "").startswith(BOOK)}
    for label, cells_of, note in columns:
        tally = {}
        for program in programs:
            k = kind(cells_of.get(program, ""))
            if k in ("15", "11") and program in book:
                k = "book"
            tally[k] = tally.get(k, 0) + 1
        out.append(f"- {label}: " + ", ".join(f"{k} {tally[k]}" for k in ("VALUE", "15", "11", "book", "other", "blank") if k in tally)
                   + (f" ({note})" if note else ""))
    out.append(f"- reachable aim: {len(programs) - len(book)} of {len(programs)} programs; the {len(book)} refused as the book says "
               "are counted apart, as book")
    out.append("")
    pathlib.Path(args.out).write_text("\n".join(out), encoding="utf-8")
    print(f"programs: {len(programs)}; columns: " + ", ".join(heads) + f"; wrote {args.out}")


if __name__ == "__main__":
    main()
