# apply.py KERNEL_DIR LIST [--table ACCEPTANCE_TSV] [--write]   (haiku, 25 December 2026; Opus's ruling of the same day)
#
# The one argument of `note(state "W")` IS what the walk prints («a form is not written yet: <form> <name>»), so the proposed sentence
# of finder's list becomes that argument. Three groups:
#   G1  a word the code compares: unit.lm2 (or walk.lm2) has `\form "W"` in a compare. Its sites keep the word; nothing changes.
#   G2  a printed text that an acceptance row quotes: the sentence changes in the walk AND in the row's expected text in the same run
#       (the exit number is untouched). A quoted key ends at a space, a tab or the end of the field. Listed in the README, old and new.
#   G3  all others: the sentence changes in the walk only.
# A site is located by its decisive condition text: narrowed by its method path; the line that IS the condition wins over a compound
# that contains it; a literal reached by two conditions goes to the nearest one (the owner); a row takes the key that equals its word
# at that condition, else a sentence literal. One key at several places with one sentence in the list: the sentence goes to all of
# them (the same sentence at a place already holding it is skipped). Identical groups pair in file order.
# Anything still unclear is reported with the key that the condition's place carries, and is NOT changed.
# A sentence with a double quote or a backslash is held (it would need an escape). Without --write nothing is written.
import csv
import collections
import os
import re
import sys

KIND = "site"
NOTE = re.compile(r'note\(state "((?:[^"\\]|\\.)*)"\)')
SENT = re.compile(r'state\\rule := "((?:[^"\\]|\\.)*)"')
HEADER = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*$")
PRINT = "a form is not written yet: "
HERE = os.path.dirname(os.path.abspath(__file__))


def literal_after(lines, i):
    for k in range(i + 1, min(i + 13, len(lines))):
        n = NOTE.search(lines[k])
        if n:
            return k, "key", n
        s = SENT.search(lines[k])
        if s:
            return k, "sentence", s
    return None


def unescaped_quotes(s):
    return len(re.findall(r'(?<!\\)"', s))


def main():
    kernel_dir, list_path = sys.argv[1], sys.argv[2]
    write = "--write" in sys.argv
    table_path = sys.argv[sys.argv.index("--table") + 1] if "--table" in sys.argv else None
    walk_path = os.path.join(kernel_dir, "walk.lm2")
    unit_path = os.path.join(kernel_dir, "unit.lm2")
    with open(list_path, encoding="utf-8", newline="") as handle:
        sites = [r for r in csv.DictReader(handle, delimiter="\t") if r["kind"] == KIND]
    with open(walk_path, encoding="utf-8", newline="") as handle:
        walk_text = handle.read()
    with open(unit_path, encoding="utf-8", newline="") as handle:
        unit_text = handle.read()
    original = walk_text.split("\n")
    lines = list(original)

    compares = set(re.findall(r'\\form "([^"]*)"', walk_text)) | set(re.findall(r'\\form "([^"]*)"', unit_text))

    known = set()
    for line in lines:
        m = HEADER.match(line)
        if m:
            known.add(m.group(2))

    def enclosing(i):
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

    # 1. locate every site: a single place (located) or several places of one key with one sentence (multi)
    groups = collections.defaultdict(list)
    for r in sites:
        groups[(r["word"], r["condition_decisive"].strip(), r["method_of_note"])].append(r)
    status = {}      # id(row) -> (status, detail)
    located = {}     # id(row) -> (h, k, kind, match)
    multi = {}       # id(row) -> [(h, k, kind, match), ...]
    for (word, cond, method), members in groups.items():
        path = {p.strip() for p in method.split(">") if p.strip()} & known
        hits = [i for i, line in enumerate(lines) if cond and cond in line]
        if len(hits) > 1:
            narrowed = [i for i in hits if path <= enclosing(i)]
            if narrowed:
                hits = narrowed
        if len(hits) > 1:
            exact = [i for i in hits if lines[i].strip() == cond]
            if exact:
                hits = exact
        cands = []   # (h, k, kind, match)
        for h in hits:
            lit = literal_after(lines, h)
            if lit is not None:
                cands.append((h, lit[0], lit[1], lit[2]))
        key_match = [c for c in cands if c[2] == "key" and c[3].group(1) == word]
        pool = key_match if key_match else [c for c in cands if c[2] == "sentence"]
        best = {}
        for c in pool:
            if c[1] not in best or c[0] > best[c[1]][0]:
                best[c[1]] = c
        uniq = sorted(best.values(), key=lambda c: c[0])
        one_sentence = len({x["proposed_sentence"].strip() for x in sites if x["word"] == word}) == 1
        members.sort(key=lambda r: int(r["line"]))
        carried = sorted({(c[2] + " " + c[3].group(1)[:50]) for c in cands})
        for r in members:
            label = word + " / list line " + r["line"] + " / " + cond[:70]
            if len(members) == 1 and len(uniq) == 1:
                located[id(r)] = uniq[0]
            elif len(members) == 1 and len(uniq) > 1 and key_match and one_sentence:
                multi[id(r)] = uniq
            elif len(members) > 1 and len(uniq) == len(members) and len({c[2] for c in uniq}) == 1:
                located[id(r)] = uniq[members.index(r)]
            elif not uniq:
                status[id(r)] = ("missing", label + " / the place of this condition carries: " + "; ".join(carried)[:200])
            else:
                status[id(r)] = ("ambiguous", label + " / " + str(len(uniq)) + " places, " + "; ".join(carried)[:200])

    # 2. place: the sentence becomes the argument (key sites) or the sentence literal (sentence sites)
    used_text = {}   # line index -> the sentence placed there
    placed = []      # (row, k, kind, old, proposed)

    def place(r, h, k, kind, m):
        proposed = r["proposed_sentence"].strip()
        if kind == "key" and r["word"] in compares:
            return "kept-compare", "G1 " + r["word"] + " at line " + str(k + 1)
        if '"' in proposed or "\\" in proposed:
            return "held-escape", proposed[:120]
        if k in used_text:
            if used_text[k] == proposed:
                return "same-as-placed", "line " + str(k + 1)
            return "held-shared", "line " + str(k + 1) + " already takes another sentence"
        used_text[k] = proposed
        old = m.group(1)
        lines[k] = lines[k][:m.start(1)] + proposed + lines[k][m.end(1):]
        placed.append((r, k, kind, old, proposed))
        return "placed", "line " + str(k + 1) + " / " + kind + " / old: " + old[:70] + " / new: " + proposed[:80]

    for r in sites:
        if id(r) in status:
            continue
        if id(r) in multi:
            outcomes = [place(r, h, k, kind, m) for (h, k, kind, m) in multi[id(r)]]
            kinds = collections.Counter(o[0] for o in outcomes)
            status[id(r)] = ("placed-multi", "; ".join(f"{s} x{n}" for s, n in sorted(kinds.items())) + " / " + "; ".join(o[1] for o in outcomes)[:300])
            continue
        if id(r) not in located:
            status[id(r)] = ("unreached", r["word"])
            continue
        h, k, kind, m = located[id(r)]
        status[id(r)] = place(r, h, k, kind, m)

    # 3. acceptance rows that quote a placed text (G2): the same run, the exit untouched
    rows_changed, rows_held = [], []
    table_lines = None
    if table_path:
        with open(table_path, encoding="utf-8", newline="") as handle:
            table_lines = handle.read().split("\n")
        new_for_word = collections.defaultdict(set)
        for r, k, kind, old, proposed in placed:
            if kind == "key":
                new_for_word[r["word"]].add(proposed)
        done_pairs = set()
        for r, k, kind, old, proposed in placed:
            if kind == "key":
                if (r["word"], proposed) in done_pairs:
                    continue
                done_pairs.add((r["word"], proposed))
                pat = re.compile(re.escape(PRINT + r["word"]) + r"(?=[ \t]|$)")
                old_text, new_text = PRINT + r["word"], PRINT + proposed
                if len(new_for_word[r["word"]]) > 1:
                    if any(pat.search(t) for t in table_lines):
                        rows_held.append(r["word"] + ": several sentences for one printed form; the row is decided by its run")
                    continue
                for idx, t in enumerate(table_lines):
                    if pat.search(t):
                        table_lines[idx] = pat.sub(lambda m: new_text, t)
                        rows_changed.append((t.split("\t")[0], old_text, new_text))
            else:
                if not old:
                    continue
                for idx, t in enumerate(table_lines):
                    if old in t:
                        table_lines[idx] = t.replace(old, proposed)
                        rows_changed.append((t.split("\t")[0], old, proposed))

    # 4. checks before anything is written
    changed = [k for k in range(len(lines)) if lines[k] != original[k]]
    bad = [k + 1 for k in changed if unescaped_quotes(lines[k]) != unescaped_quotes(original[k])]
    counts = collections.Counter(s for s, _ in status.values())
    counts["placed"] = len(placed)
    print("sites", len(sites), " ".join(f"{s}={n}" for s, n in sorted(counts.items())))
    print("changed walk lines", len(changed), "placed", len(placed), "quote mismatches", len(bad), bad[:5])
    print("acceptance rows changed", len(rows_changed), "held", len(rows_held))
    ok = len(changed) == len(placed) and not bad
    print("checks", "OK" if ok else "FAILED")

    # 5. reports (my folder)
    with open(os.path.join(HERE, "REPORT-walk-20261225.tsv"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("word\tlist_line\tstatus\tdetail\n")
        for r in sites:
            s, d = status.get(id(r), ("placed", ""))
            handle.write("%s\t%s\t%s\t%s\n" % (r["word"], r["line"], s, d.replace("\t", " ")))
    with open(os.path.join(HERE, "README-refusal-words-20261225.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# refusal words: what apply.py did\n\n")
        handle.write("Counts: " + ", ".join(f"{s} {n}" for s, n in sorted(counts.items())) + ".\n\n")
        handle.write("## G1 compare words (kept as keys)\n\n" + ", ".join("`" + w + "`" for w in sorted(compares)) + "\n\n")
        handle.write("## G2 acceptance rows changed (old -> new)\n\n")
        for name, old, new in rows_changed:
            handle.write("- %s: `%s` -> `%s`\n" % (name, old, new))
        for h in rows_held:
            handle.write("- HELD: " + h + "\n")
        handle.write("\n## Held or unresolved sites (not changed)\n\n")
        for r in sites:
            s, d = status.get(id(r), ("placed", ""))
            if s not in ("placed", "placed-multi", "kept-compare", "same-as-placed"):
                handle.write("- %s (list line %s): %s — %s\n" % (r["word"], r["line"], s, d))
    print("reports written to", HERE)

    # 6. write
    if write:
        if not ok:
            print("NOT WRITTEN: checks failed")
            return
        with open(walk_path, "w", encoding="utf-8", newline="") as handle:
            handle.write("\n".join(lines))
        print("written", walk_path)
        if table_path and table_lines is not None:
            with open(table_path, "w", encoding="utf-8", newline="") as handle:
                handle.write("\n".join(table_lines))
            print("written", table_path)
    else:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
