"""Model of the Windows root split that the port uses (measured against pathlib on Python 3.14)."""
import random
import sys
from pathlib import Path


def model(raw):
    p = raw.replace("/", "\\")
    n = len(p)
    drive = ""
    root = ""
    i = 0
    if n >= 2 and p[0] == "\\" and p[1] == "\\":
        s1 = p.find("\\", 2)
        if s1 == -1:
            drive = p
            i = n
        else:
            s2 = p.find("\\", s1 + 1)
            if s2 == -1:
                drive = p
                i = n
                device = s1 == 3 and p[2] in "?."
                root = "\\" if (s1 > 2 and not device and s1 < n - 1) else ""
            else:
                drive = p[:s2]
                root = "\\"
                i = s2 + 1
    elif n >= 2 and p[1] == ":":
        drive = p[:2]
        i = 2
        if i < n and p[i] == "\\":
            root = "\\"
            i += 1
    elif n >= 1 and p[0] == "\\":
        root = "\\"
        i = 1
    parts = [x for x in p[i:].split("\\") if x not in ("", ".")]
    out = drive + root + "\\".join(parts)
    return out if out else "."


ALPHA = ["\\", "/", "a", "b", ".", "?", " ", "C", ":", "lm2"]
rng = random.Random(7)
bad = []
total = 0
for _ in range(20000):
    k = rng.randint(0, 10)
    s = "".join(rng.choice(ALPHA) for _ in range(k))
    if rng.random() < 0.3:
        s = "\\\\" + s
    total += 1
    want = str(Path(s))
    got = model(s)
    if want != got:
        bad.append((s, want, got))
print("cases", total, "mismatches", len(bad))
for s, w, g in bad[:12]:
    print(repr(s), "pathlib", repr(w), "model", repr(g))
