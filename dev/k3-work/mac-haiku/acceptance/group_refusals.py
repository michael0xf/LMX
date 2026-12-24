#!/usr/bin/env python3
# dev/k3-work/mac-haiku/acceptance/group_refusals.py (mac-haiku, for examples, 24 December 2026): one run output of a column (lines `name WORD ...`)
# read as it stands: the count of each outcome word, the refusals grouped by their text (the code and the words after its colon), with the names
# of the programs in each group, and every other line that is not VALUE (DIFFERS, TCC, ENDED, and any other word) printed as it is.
#   python3 -B dev/k3-work/mac-haiku/acceptance/group_refusals.py <run.out>
import collections
import re
import sys


def main(path):
    tags = collections.Counter()
    groups = collections.defaultdict(list)
    other = []
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if not line.strip():
                continue
            parts = line.split(" ", 2)
            if len(parts) < 2:
                other.append(line)
                continue
            name, tag = parts[0], parts[1]
            tags[tag] += 1
            if tag == "REFUSED":
                rest = parts[2] if len(parts) > 2 else ""
                m = re.match(r"(\d+):\s*(.*)$", rest)
                key = (m.group(1), m.group(2).strip()) if m else ("", rest.strip())
                groups[key].append(name)
            elif tag != "VALUE":
                other.append(line)
    total = sum(tags.values())
    print(f"{path}: {total} lines")
    for tag, n in sorted(tags.items(), key=lambda kv: -kv[1]):
        print(f"  {tag}: {n}")
    print(f"refusals: {sum(len(v) for v in groups.values())} in {len(groups)} distinct texts")
    for (code, words), names in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        label = f"{code}: " if code else ""
        print(f"  [{len(names)}] {label}{words}")
        print(f"      {' '.join(names)}")
    if other:
        print("other lines:")
        for line in other:
            print(f"  {line}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: group_refusals.py <run.out>")
    main(sys.argv[1])
