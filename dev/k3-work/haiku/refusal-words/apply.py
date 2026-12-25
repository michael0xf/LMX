# apply.py KERNEL_DIR LIST [--write] (haiku, 25 December 2026; Opus's order: the plain sentences of the refusals of walk.lm2).
# Each row of kind `site` in the finder's list (dev/k3-work/finder/REFUSAL-NAMES-20261225.tsv) names one refusal of walk.lm2 by its
# decisive condition (the `if:` line) and its proposed sentence. The script finds that condition by its text (never by the line number,
# which belongs to an older base), then replaces the string literal of the refusal that follows it (`state\rule := "..."` or
# `note(state "...")`) within the next 12 lines. Nothing else in the file changes. Without --write it only reports.
# A site whose condition is found 0 or 2+ times, or whose literal is not in reach, is reported and not changed.
import csv
import os
import re
import sys

KIND = "site"
LITERAL = re.compile(r'(state\\rule := "|note\(state ")((?:[^"\\]|\\.)*)"')


def sentence_literal(text):
    return text.replace("\\", "\\\\").replace('"', '\\"')


def main():
    kernel_dir, list_path = sys.argv[1], sys.argv[2]
    write = "--write" in sys.argv
    walk_path = os.path.join(kernel_dir, "walk.lm2")
    with open(list_path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    sites = [r for r in rows if r["kind"] == KIND]
    with open(walk_path, encoding="utf-8", newline="") as handle:
        lines = handle.read().split("\n")
    headers = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*$")
    known = set()
    for line in lines:
        m = headers.match(line)
        if m:
            known.add(m.group(2))

    def enclosing(i):
        # the names of the headers above line i that enclose it (nearest first, by decreasing indentation)
        names = set()
        threshold = len(lines[i]) - len(lines[i].lstrip())
        for k in range(i - 1, -1, -1):
            m = headers.match(lines[k])
            if m and len(m.group(1)) < threshold:
                names.add(m.group(2))
                threshold = len(m.group(1))
                if threshold == 0:
                    break
        return names

    done, missing, ambiguous, unreached = [], [], [], []
    used_lines = set()
    # sites that share a condition and a method: the k-th of them (by the list's line order) takes the k-th hit (by file order)
    groups = {}
    for row in sites:
        key = (row["condition_decisive"].strip(), row["method_of_note"])
        groups.setdefault(key, []).append(row)
    rank_of = {}
    for key, members in groups.items():
        members.sort(key=lambda r: int(r["line"]))
        cond, method = key
        path = [p.strip() for p in method.split(">") if p.strip()]
        path = [p for p in path if p in known]
        hits = [i for i, line in enumerate(lines) if cond and cond in line]
        if len(hits) > 1:
            hits = [i for i in hits if set(path) <= enclosing(i)]
        if len(hits) == len(members):
            for rank, row in enumerate(members):
                rank_of[id(row)] = hits[rank]
    for row in sites:
        cond = row["condition_decisive"].strip()
        path = [p.strip() for p in row["method_of_note"].split(">") if p.strip()]
        path = [p for p in path if p in known]
        if id(row) in rank_of:
            hits = [rank_of[id(row)]]
        else:
            hits = [i for i, line in enumerate(lines) if cond and cond in line]
            if len(hits) > 1:
                hits = [i for i in hits if set(path) <= enclosing(i)]
        if len(hits) == 0:
            missing.append(row["word"] + " " + cond[:80])
            continue
        if len(hits) > 1:
            ambiguous.append(row["word"] + " " + cond[:80] + " x" + str(len(hits)))
            continue
        i = hits[0]
        target = None
        for j in range(i + 1, min(i + 13, len(lines))):
            found = LITERAL.search(lines[j])
            if found:
                target = (j, found)
                break
        if target is None:
            unreached.append(row["word"] + " " + cond[:80])
            continue
        j, found = target
        if j in used_lines:
            unreached.append("SHARED-LITERAL " + row["word"] + " line " + str(j + 1) + " " + cond[:60])
            continue
        used_lines.add(j)
        new_literal = sentence_literal(row["proposed_sentence"].strip())
        lines[j] = lines[j][:found.start(2)] + new_literal + lines[j][found.end(2):]
        done.append((row["word"], j + 1, found.group(2)[:70], row["proposed_sentence"][:70]))
    print("sites", len(sites), "found and replaced", len(done), "missing", len(missing), "ambiguous", len(ambiguous), "unreached", len(unreached))
    for label, items in (("MISSING", missing), ("AMBIGUOUS", ambiguous), ("UNREACHED", unreached)):
        for item in items[:12]:
            print(label, item[:150])
    if write:
        with open(walk_path, "w", encoding="utf-8", newline="") as handle:
            handle.write("\n".join(lines))
        print("written", walk_path)
    else:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
