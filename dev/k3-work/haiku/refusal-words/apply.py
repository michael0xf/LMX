# apply.py KERNEL_DIR LIST [--write]   (haiku, 25 December 2026)
#
# Places finder's plain sentences (dev/k3-work/finder/REFUSAL-NAMES-20261225.tsv, rows of kind `site`) into walk.lm2, but only where
# the refusal keeps its text as the message: the SENTENCE literal `state\rule := "..."` (state_rule_to_int: the refusal goes to `errors`).
#
# A KEY literal `note(state "word")` (state_form_to_int) is NOT changed. Its word is the form name stored as state\form and printed as
# `unwritten`; kernel tests and the acceptance table name 27 of the 106 distinct words, so changing a key changes what they check.
# Those sites are HELD and listed for a decision (REPORT-walk-20261225.tsv, status `held-key`).
#
# A site is placed only when (a) its decisive condition text is found exactly once in walk.lm2 (after narrowing by its method path),
# (b) the first literal within the next 12 lines is a sentence literal, (c) that literal is not already taken by another site, and
# (d) the proposed sentence has no backslash and no double quote (so the L2 string needs no escape). Nothing else is changed.
# Without --write it only reports. Line numbers in the list are not used: they belong to an older base.
import csv
import os
import re
import sys

KIND = "site"
SENTENCE = re.compile(r'state\\rule := "((?:[^"\\]|\\.)*)"')
KEY = re.compile(r'note\(state "((?:[^"\\]|\\.)*)"\)')
HEADER = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*$")
HERE = os.path.dirname(os.path.abspath(__file__))


def first_literal(lines, i):
    for k in range(i + 1, min(i + 13, len(lines))):
        s = SENTENCE.search(lines[k])
        if s:
            return k, "sentence", s
        n = KEY.search(lines[k])
        if n:
            return k, "key", n
    return None


def unescaped_quotes(s):
    return len(re.findall(r'(?<!\\)"', s))


def main():
    kernel_dir, list_path = sys.argv[1], sys.argv[2]
    write = "--write" in sys.argv
    walk_path = os.path.join(kernel_dir, "walk.lm2")
    with open(list_path, encoding="utf-8", newline="") as handle:
        sites = [r for r in csv.DictReader(handle, delimiter="\t") if r["kind"] == KIND]
    with open(walk_path, encoding="utf-8", newline="") as handle:
        original = handle.read().split("\n")
    lines = list(original)
    known = set()
    for line in lines:
        m = HEADER.match(line)
        if m:
            known.add(m.group(2))

    def enclosing(i):
        # the header names above line i that enclose it (nearest first, by decreasing indentation)
        names = set()
        indent = len(lines[i]) - len(lines[i].lstrip())
        for k in range(i - 1, -1, -1):
            m = HEADER.match(lines[k])
            if m and len(m.group(1)) < indent:
                names.add(m.group(2))
                indent = len(m.group(1))
                if indent == 0:
                    break
        return names

    report = []  # one row per site: word, list line, status, detail
    used = set()
    counts = {}
    for row in sites:
        cond = row["condition_decisive"].strip()
        proposed = row["proposed_sentence"].strip()
        path = {p.strip() for p in row["method_of_note"].split(">") if p.strip()} & known
        hits = [i for i, line in enumerate(lines) if cond and cond in line]
        if len(hits) > 1:
            narrowed = [i for i in hits if path <= enclosing(i)]
            if narrowed:
                hits = narrowed
        label = row["word"] + " / list line " + row["line"] + " / " + cond[:70]

        def record(status, detail=""):
            counts[status] = counts.get(status, 0) + 1
            report.append((row["word"], row["line"], status, detail))

        if not hits:
            record("missing", label)
            continue
        if len(hits) > 1:
            record("ambiguous", label + " x" + str(len(hits)))
            continue
        found = first_literal(lines, hits[0])
        if found is None:
            record("unreached", label)
            continue
        k, kind, match = found
        if kind == "key":
            record("held-key", "key " + match.group(1) + " at line " + str(k + 1) + " / " + proposed[:120])
            continue
        if k in used:
            record("shared-literal", "line " + str(k + 1) + " / " + label)
            continue
        if "\\" in proposed or '"' in proposed:
            record("held-escape", proposed[:120])
            continue
        used.add(k)
        old = match.group(1)
        lines[k] = lines[k][:match.start(1)] + proposed + lines[k][match.end(1):]
        record("placed", "line " + str(k + 1) + " / old " + old[:60] + " / new " + proposed[:80])

    # the checks before anything is written: only the placed lines may differ, each keeps its quote count
    changed = [k for k in range(len(lines)) if lines[k] != original[k]]
    placed_n = counts.get("placed", 0)
    bad = [k + 1 for k in changed if unescaped_quotes(lines[k]) != unescaped_quotes(original[k])]
    print("sites", len(sites), " ".join(sorted(f"{s}={n}" for s, n in counts.items())))
    print("changed lines", len(changed), "placed", placed_n, "quote mismatches", len(bad), bad[:5])
    ok = len(changed) == placed_n and not bad
    print("checks", "OK" if ok else "FAILED")
    out = os.path.join(HERE, "REPORT-walk-20261225.tsv")
    with open(out, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("word\tlist_line\tstatus\tdetail\n")
        for word, lst, status, detail in report:
            handle.write("%s\t%s\t%s\t%s\n" % (word, lst, status, detail.replace("\t", " ").replace("\n", " ")))
    print("report", out)
    if write:
        if not ok:
            print("NOT WRITTEN: checks failed")
            return
        with open(walk_path, "w", encoding="utf-8", newline="") as handle:
            handle.write("\n".join(lines))
        print("written", walk_path)
    else:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
