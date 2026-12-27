"""walk_normal.py (haiku, 27 Dec 2026): the walk_check outputs of the 227 repeat (rep227/TOOL/i/run.out, three runs of p227 and of z227), with the
unreadable bytes of the form names replaced by a placeholder, so that the outputs can be compared on what they count. Prints, for each run, the
lines that differ from the first run (after the replacement), and whether all six agree on the counts.
Usage (WSL): python3 -I -B walk_normal.py"""
import os

BASE = "/tmp/k3-haiku-hunt/rep227"
RUNS = [(t, i) for t in ("p227", "z227") for i in (1, 2, 3)]


def normal(path):
    out = []
    with open(path, "rb") as f:
        for raw in f.read().split(b"\n"):
            text = raw.decode("utf-8", "replace")
            if any(ord(c) < 32 and c not in "\t" or ord(c) > 126 for c in text):
                text = "<UNREADABLE> " + ("expressions" if "expressions" in text else "name line")
            out.append(text)
    return out


data = {}
for t, i in RUNS:
    p = os.path.join(BASE, t, str(i), "run.out")
    if os.path.exists(p):
        data[(t, i)] = normal(p)

ref = data[("p227", 1)]
print("lines per run:", {k: len(v) for k, v in data.items()})
for k, lines in data.items():
    diffs = [(n + 1, ref[n], lines[n]) for n in range(min(len(ref), len(lines))) if ref[n] != lines[n]]
    print("%s vs p227 run1: %d differing lines after the placeholder" % (k, len(diffs)))
    for n, a, b in diffs[:6]:
        print("   line %d: %r | %r" % (n, a[:90], b[:90]))
all_same = all(v == ref for v in data.values())
print("ALL SIX AGREE after the placeholder:", all_same)
