# compare.py — haiku, 24 December 2026: the interpreted count of two kernels, case by case.
# Usage: python -I -B compare.py <old RESULT tsv> <new RESULT tsv> <out.md> [old label] [new label]
# Reads the tsv of aggregate.py (columns: case, entry, outcome, words or value, part). Prints the totals of both, the transitions between the
# outcomes of the cases in both (old -> new), the cases that were `same` and are not any more (lost, named with their new outcome and words),
# and the cases only in one of the two counts. Nothing is judged beyond the outcomes.
import csv
import sys
from collections import Counter

old_path, new_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
old_label = sys.argv[4] if len(sys.argv) > 4 else "old"
new_label = sys.argv[5] if len(sys.argv) > 5 else "new"


def read(path):
    rows = {}
    with open(path, encoding="utf-8") as handle:
        reader = csv.reader(handle, delimiter="\t")
        header = next(reader)
        for row in reader:
            if not row:
                continue
            record = dict(zip(header, row))
            rows[record["case"]] = record
    return rows


old, new = read(old_path), read(new_path)
both = sorted(set(old) & set(new))
only_old = sorted(set(old) - set(new))
only_new = sorted(set(new) - set(old))

lines = []
lines.append(f"# Interpreted count: {old_label} against {new_label}")
lines.append("")
lines.append(f"cases in {old_label}: {len(old)}; in {new_label}: {len(new)}; in both: {len(both)}; only in {old_label}: {len(only_old)}; only in {new_label}: {len(only_new)}")
lines.append("")
lines.append(f"## Totals ({old_label})")
for k, v in Counter(r["outcome"] for r in old.values()).most_common():
    lines.append(f"- {k}: {v}")
lines.append("")
lines.append(f"## Totals ({new_label})")
for k, v in Counter(r["outcome"] for r in new.values()).most_common():
    lines.append(f"- {k}: {v}")
lines.append("")
lines.append("## Transitions of the cases in both (old outcome -> new outcome)")
transitions = Counter((old[c]["outcome"], new[c]["outcome"]) for c in both)
for (a, b), v in sorted(transitions.items(), key=lambda kv: (-kv[1], kv[0])):
    lines.append(f"- {a} -> {b}: {v}")
lines.append("")
lost = [c for c in both if old[c]["outcome"] == "same" and new[c]["outcome"] != "same"]
lines.append(f"## `same` lost ({len(lost)})")
for c in lost:
    lines.append(f"- {c} ({old[c]['entry']}): now {new[c]['outcome']}: {new[c]['words or value'][:160]}")
lines.append("")
gained = [c for c in both if old[c]["outcome"] != "same" and new[c]["outcome"] == "same"]
lines.append(f"## `same` gained ({len(gained)})")
for c in gained:
    lines.append(f"- {c} ({new[c]['entry']}): was {old[c]['outcome']}")
lines.append("")
lines.append(f"## Only in {new_label} ({len(only_new)})")
for c in only_new:
    lines.append(f"- {c} ({new[c]['entry']}): {new[c]['outcome']}")
lines.append("")
lines.append(f"## Only in {old_label} ({len(only_old)})")
for c in only_old:
    lines.append(f"- {c} ({old[c]['entry']}): {old[c]['outcome']}")
lines.append("")

with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
    handle.write("\n".join(lines) + "\n")
print("\n".join(lines[:12]))
print(f"lost: {len(lost)}; gained: {len(gained)}; only new: {len(only_new)}; only old: {len(only_old)}")
