"""Compares the root-split model with pathlib on Python 3.14 for random strings with and without colons."""
import random
from pathlib import Path

src = open("model_root.py", encoding="utf-8").read().split("ALPHA =")[0]
ns = {}
exec(src, ns)
model = ns["model"]

ALPHA_NO_COLON = ["\\", "/", "a", "b", ".", "?", " ", "C", "lm2"]
ALPHA_COLON = ALPHA_NO_COLON + [":"]
for label, alpha in [("without colon", ALPHA_NO_COLON), ("with colon", ALPHA_COLON)]:
    rng = random.Random(11)
    total = 0
    bad = []
    for _ in range(20000):
        s = "".join(rng.choice(alpha) for _ in range(rng.randint(0, 10)))
        if rng.random() < 0.3:
            s = "\\\\" + s
        total += 1
        want = str(Path(s))
        got = model(s)
        if want != got:
            bad.append((s, want, got))
    print(label, "cases", total, "mismatches", len(bad))
    for s, w, g in bad[:4]:
        print("   ", repr(s), "pathlib", repr(w), "model", repr(g))
