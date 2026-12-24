# aggregate.py — haiku, 24 December 2026: the outcomes of the interpreted count from the part tables of a run.
# Reads the "## Rows" table of every part table (table-<tag>-<from>.md) in a folder and writes the counts, the note words by count, the
# cases that are not same or note, and a tsv of all rows (case, entry, outcome, words or value, part).
# Usage: python -I -B aggregate.py <folder with the part tables> <out prefix> [kernel label]
# The label is printed in the title (given on the command line; the title no longer has a fixed label).
import glob, os, re, sys
from collections import Counter

folder, out = sys.argv[1], sys.argv[2]
rows, parts = [], []
for path in sorted(glob.glob(os.path.join(folder, "table-*.md"))):
    text = open(path, encoding="utf-8").read()
    if "## Rows" not in text:
        parts.append((os.path.basename(path), "no rows section"))
        continue
    section = text.split("## Rows", 1)[1]
    n = 0
    for line in section.splitlines():
        if not line.startswith("|") or line.startswith("| case") or set(line.replace("|", "").strip()) <= set("- "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        case, entry, outcome, words = cells[0], cells[1].strip("`"), cells[2], cells[3].strip("`")
        rows.append((case, entry, outcome, words, os.path.basename(path)))
        n += 1
    parts.append((os.path.basename(path), f"{n} rows"))

by = Counter(r[2] for r in rows)
notes = Counter(r[3] for r in rows if r[2] == "note")
with open(out + ".tsv", "w", encoding="utf-8", newline="\n") as f:
    f.write("case\tentry\toutcome\twords or value\tpart\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
with open(out + ".md", "w", encoding="utf-8", newline="\n") as f:
    label = sys.argv[3] if len(sys.argv) > 3 else "label not given"
    f.write(f"# Counts of the interpreted count ({label}): {len(rows)} rows\n\n")
    for k in ("same", "note", "different", "crash", "hang", "not-run"):
        f.write(f"- {k}: {by.get(k, 0)}\n")
    other = {k: v for k, v in by.items() if k not in ("same", "note", "different", "crash", "hang", "not-run")}
    if other:
        f.write(f"- other: {other}\n")
    f.write("\n## Note words, most frequent first\n\n")
    for w, c in notes.most_common():
        f.write(f"- {c} x `{w}`\n")
    f.write("\n## Cases that are not same or note\n\n")
    for r in rows:
        if r[2] not in ("same", "note"):
            f.write(f"- {r[0]} ({r[1]}): {r[2]}: {r[3]}\n")
    f.write("\n## Parts\n\n")
    for name, what in parts:
        f.write(f"- {name}: {what}\n")
print(f"rows {len(rows)}: " + ", ".join(f"{k} {by.get(k, 0)}" for k in ("same", "note", "different", "crash", "hang", "not-run")))
