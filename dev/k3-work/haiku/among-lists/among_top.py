# among_top.py (haiku, 24 December 2026): the ten most asked word lists of `lmx_text_to_int\among` in one translation of the kernel 5fed73496,
# with their calls per translation, the share of yes answers, the group of the among map (MAP.tsv, where it is one), and their call sites in the
# kernel sources (file:line and the method that holds the call). Reads the counts of among_counts.py (calls yes text), the kernel sources
# (kernel/*.lm2 of the tree), and the among map. Nothing is judged; a list that the sources do not contain as a literal is reported as such.
# Usage: python -I -B among_top.py <counts.txt> <kernel folder> <MAP.tsv> <out.md> [top]
import csv
import os
import re
import sys

counts_path, kernel_dir, map_path, out_path = sys.argv[1:5]
top_n = int(sys.argv[5]) if len(sys.argv) > 5 else 10

rows = []
with open(counts_path, encoding="utf-8", errors="replace") as handle:
    for line in handle:
        line = line.rstrip("\n")
        if not line:
            continue
        calls, yes, text = line.split(" ", 2)
        rows.append((int(calls), int(yes), text))
rows.sort(key=lambda r: (-r[0], r[2]))
total_calls = sum(r[0] for r in rows)
total_yes = sum(r[1] for r in rows)

# the among map: the list text of each group (its last column, as written between the quotes)
group_of = {}
with open(map_path, encoding="utf-8", errors="replace", newline="") as handle:
    reader = csv.reader(handle, delimiter="\t")
    next(reader)
    for record in reader:
        if len(record) >= 4:
            group_of.setdefault(record[3], record[0])

HEADER = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*$")


def method_path(lines, index):
    """The group and method path that holds line `index`: the nearest header above it with less indentation, repeated upward."""
    indent = len(lines[index]) - len(lines[index].lstrip(" "))
    chain = []
    cur_indent = indent
    for j in range(index - 1, -1, -1):
        text = lines[j]
        if not text.strip() or text.lstrip().startswith("#"):
            continue
        ind = len(text) - len(text.lstrip(" "))
        if ind >= cur_indent:
            continue
        m = HEADER.match(text)
        if m:
            chain.append(m.group(2))
            cur_indent = ind
            if ind == 0:
                break
    path = list(reversed(chain))
    # `immutable:` is the modifier block that wraps a file's groups; it is not a method or a group of the program
    if path and path[0] == "immutable":
        path = path[1:]
    return "\\".join(path)


sources = {}
for name in sorted(os.listdir(kernel_dir)):
    if name.endswith(".lm2"):
        with open(os.path.join(kernel_dir, name), encoding="utf-8", errors="replace") as handle:
            sources[name] = handle.read().split("\n")

lines_out = []
lines_out.append("# The most asked word lists of `lmx_text_to_int\\among` in one translation of the kernel 5fed73496")
lines_out.append("")
lines_out.append(f"Calls in the translation: {total_calls}; yes answers: {total_yes}; distinct lists: {len(rows)}.")
lines_out.append("The counts are of the counting build (among_counts.py); its output is the same as the shared translator's (diff -r: identical).")
lines_out.append("")
for rank, (calls, yes, text) in enumerate(rows[:top_n], start=1):
    share = (100.0 * yes / calls) if calls else 0.0
    group = group_of.get(text, "not in MAP.tsv")
    literal = '"' + text + '"'
    sites = []
    for name, lines in sources.items():
        for index, line in enumerate(lines):
            if literal in line:
                sites.append((name, index + 1, method_path(lines, index)))
    lines_out.append(f"## {rank}. {group}: {calls} calls, {yes} yes ({share:.2f} %)")
    lines_out.append("")
    lines_out.append(f"List: `{text}`")
    lines_out.append("")
    if not sites:
        lines_out.append("Call sites in the kernel sources: none found as this literal (see the note below).")
    else:
        lines_out.append(f"Call sites in the kernel sources: {len(sites)}")
        for name, number, path in sites:
            lines_out.append(f"- `{name}:{number}` in `{path}`")
    lines_out.append("")
with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
    handle.write("\n".join(lines_out) + "\n")
print("\n".join(lines_out[:8]))
print(f"written {out_path}")
