#!/usr/bin/env python3
# dev/k3-work/mac-haiku/examples-batch/outcomes88.py (mac-haiku, 23 December 2026, for examples): the outcome file of the 114 examples
# on the tool of kernel 88cadc805, made from build/mac-haiku/examples88/run.out (the run of run_examples.sh, one program alone each).
# Lines: "<name> VALUE" | "<name> REFUSED <code>: <words>" | "<name> DIFFERS: …" | "<name> ENDED <n>: …" | "<name> PREP: …" | "<name>
# TCC: …". Other lines (the window's) are not outcomes. Every one of the 114 programs must have exactly one outcome line, or it stops.
# Writes dev/k3-work/examples/outcomes-88cadc805.tsv: name, outcome, code, words, source.
#   python3 -B dev/k3-work/mac-haiku/examples-batch/outcomes88.py   (from the root of the checkout)
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
RUN = ROOT / "build/mac-haiku/examples88/run.out"
PROGRAMS = ROOT / "dev/k3-work/examples/programs"
OUT = ROOT / "dev/k3-work/examples/outcomes-88cadc805.tsv"
LINE = re.compile(r"^(\S+) (VALUE|REFUSED|DIFFERS|ENDED|PREP|TCC)(?:[ :](.*))?$")


def main():
    names = sorted(p.stem for p in PROGRAMS.glob("*.lm2"))
    found = {}
    for line in RUN.read_text(encoding="utf-8", errors="replace").split("\n"):
        match = LINE.match(line.strip())
        if not match or match.group(1) not in names:
            continue
        name, kind, rest = match.group(1), match.group(2), (match.group(3) or "")
        if name in found:
            raise SystemExit(f"two outcome lines for {name}")
        if kind == "VALUE":
            found[name] = ("VALUE", "0", "")
        elif kind == "REFUSED":
            code, _, words = rest.partition(":")
            found[name] = ("REFUSED", code.strip(), words.strip())
        elif kind == "DIFFERS":
            found[name] = ("DIFFERS", "1", rest.strip())
        elif kind == "ENDED":
            code, _, words = rest.partition(":")
            found[name] = ("ENDED", code.strip(), words.strip())
        else:
            found[name] = (kind, "", rest.strip())
    missing = [n for n in names if n not in found]
    if missing:
        raise SystemExit(f"{len(missing)} programs have no outcome line, for example {missing[:5]}")
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        handle.write("name\toutcome\tcode\twords\tsource\n")
        for name in names:
            outcome, code, words = found[name]
            handle.write(f"{name}\t{outcome}\t{code}\t{words}\trun alone on tool 88cadc805\n")
    counts = {}
    for outcome, _, _ in found.values():
        counts[outcome] = counts.get(outcome, 0) + 1
    print(f"wrote {OUT.relative_to(ROOT)}: {len(names)} programs; " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))


if __name__ == "__main__":
    sys.exit(main())
