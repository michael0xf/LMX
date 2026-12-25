# classify_expected.py — haiku, 24 December 2026: the outcomes of the interpreted count of ALL rows of an acceptance table, by the kinds Opus
# asked for (value same, ended, note, different, hang, not run), with the value compared with the EXPECTED exit of each row.
#
# Inputs:
#   --table   the acceptance table of the commit counted (tools/lmx_dev/acceptance_cases.tsv): case, file, entry, expected exit, note
#   --rows    the per-row tables of the run (table-<I>.md of run_cases.py, one row each, in a folder), OR --tsv a RESULT tsv of an old run
#             (columns case, entry, outcome, words or value, part)
# Output:     OUT.tsv (case, entry, expected, outcome of run_cases, value, kind, words) and OUT.md (the counts, the note words, the rest)
#
# The kinds (value and expected):
#   value same      a known value equal to the expected exit (the expected exit is a number, and it is the value)
#   different       a known value not equal to the expected exit, a number (haiku, 24 December, pass 2: nothing else is `different`)
#   refused by the build   the table expects a refusal of the build or of the translator (refused:NN, cc:refused): the interpreter is not asked
#   not a value row        the table expects something that is no number (path:0: the case is run by a path, the count cannot ask it)
#   ended           the run ended by its own will: flow 8 (Interpreter\flows\ended), printed by the wrapper as `RESULT <case> flow 8`
#   note            refused by the interpreter (its words), a flow other than 8, or a value with no known state
#   hang            no end within the time limit
#   not run         the wrapper could not take the case (NOT-RUN) or the preparer refused it
#   crash           a process that ended with the case open, or an outcome line not understood (reported apart)
import argparse
import csv
import glob
import os
import re
import sys
from collections import Counter

KINDS = ("value same", "ended", "note", "different", "refused by the build", "not a value row", "hang", "not run", "crash")
# the expected exits that are not a number: the build or the translator must refuse the row (the interpreter is not asked), or the row is run by a
# path (haiku, 24 December, opus's point 3): `different` is then a wrong value and nothing else
REFUSED_BY_BUILD = ("refused:", "cc:refused")


def read_table(path):
    rows = {}
    for line in open(path, encoding="utf-8").read().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        fields = line.split("\t")
        if len(fields) < 4:
            continue
        rows[fields[0]] = {"entry": fields[2], "expected": fields[3]}
    return rows


def read_rows_md(folder):
    found = []
    for path in sorted(glob.glob(os.path.join(folder, "table-*.md"))):
        text = open(path, encoding="utf-8").read()
        if "## Rows" not in text:
            continue
        for line in text.split("## Rows", 1)[1].splitlines():
            if not line.startswith("|") or line.startswith("| case") or set(line.replace("|", "").strip()) <= set("- "):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4:
                continue
            found.append((cells[0], cells[1].strip("`"), cells[2], cells[3].strip("`"), os.path.basename(path)))
    return found


def read_tsv(path):
    found = []
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter="\t")
        next(reader)
        for row in reader:
            if len(row) >= 4:
                found.append((row[0], row[1], row[2], row[3], row[4] if len(row) > 4 else ""))
    return found


def classify(outcome, words, expected):
    """the kind of one outcome of run_cases.py, given the expected exit of the row"""
    if outcome == "same" or outcome == "different":
        value = int(words)
        exp = expected or ""
        if re.fullmatch(r"-?\d+", exp):
            if value == int(exp):
                return "value same", value, ""
            return "different", value, f"value {value}, expected {exp}"
        if exp.startswith(REFUSED_BY_BUILD):
            return "refused by the build", value, f"value {value}, expected {exp}"
        return "not a value row", value, f"value {value}, expected {exp}"
    if outcome == "note":
        if re.match(r"flow 8\b", words):
            return "ended", None, words
        return "note", None, words
    if outcome == "hang":
        return "hang", None, words
    if outcome == "not-run":
        return "not run", None, words
    if outcome == "crash":
        return "crash", None, words
    return "crash", None, f"outcome {outcome!r}: {words}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--table", required=True)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--rows")
    src.add_argument("--tsv")
    ap.add_argument("--out", required=True)
    ap.add_argument("--label", default="")
    args = ap.parse_args()
    table = read_table(args.table)
    found = read_rows_md(args.rows) if args.rows else read_tsv(args.tsv)
    seen = {}
    out_rows = []
    for case, entry, outcome, words, part in found:
        if case in seen:
            sys.exit(f"the case {case} is in two parts: {seen[case]} and {part}")
        seen[case] = part
        expected = table.get(case, {}).get("expected", "?")
        kind, value, detail = classify(outcome, words, expected)
        out_rows.append((case, entry, expected, outcome, "" if value is None else str(value), kind, detail or words))
    missing = [c for c in table if c not in seen]
    counts = Counter(r[5] for r in out_rows)
    with open(args.out + ".tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("case\tentry\texpected\trun outcome\tvalue\tkind\twords\n")
        for r in out_rows:
            f.write("\t".join(r) + "\n")
    notes = Counter(r[6] for r in out_rows if r[5] == "note")
    with open(args.out + ".md", "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# Counts of the interpreted count {args.label}: {len(out_rows)} rows of {len(table)}\n\n")
        for k in KINDS:
            f.write(f"- {k}: {counts.get(k, 0)}\n")
        if missing:
            f.write(f"- not in the run: {len(missing)} ({', '.join(missing[:10])}{' ...' if len(missing) > 10 else ''})\n")
        f.write("\n## Note words, most frequent first\n\n")
        for w, c in notes.most_common():
            f.write(f"- {c} x `{w}`\n")
        f.write("\n## Rows that are not value same or note\n\n")
        for r in out_rows:
            if r[5] not in ("value same", "note"):
                f.write(f"- {r[0]} ({r[1]}) expected {r[2]}: {r[5]}: {r[6]}\n")
    print(f"rows {len(out_rows)} of {len(table)}: " + ", ".join(f"{k} {counts.get(k, 0)}" for k in KINDS) + (f"; not in the run {len(missing)}" if missing else ""))


if __name__ == "__main__":
    main()
