#!/usr/bin/env python3
"""Interpreted twins of the five probe programs (26 December 2026, mac-haiku): the program as it is, then the RuleDriver of
dev/k3-work/cloud-fable-3/rows.sh, which posts Probe\\run to the root's own Thread as a letter, so the interpreter runs it.
Usage (from the repository root):  python3 -B make_twins.py OUT_FOLDER
"""
import pathlib
import sys

SRC = pathlib.Path("dev/k3-work/cloud-fable-3/programs")
OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
DRIVER = """# the same in the interpreter: the method is called by a letter alone, and its answer is the value of the program (126: no answer came)
RuleDriver:
    turns :int 0
    result :int 126
    receive:
        value :int
        put:
            RuleDriver\\result := value
    ---
    return: int
    start:
        RuleDriver\\turns += 1
        if: RuleDriver\\turns = 1
            me :@ Thread.ref_lmx\\current()
            post:
                ask:
                    me\\Probe\\run()
                answer:
                    RuleDriver\\receive\\put
        if: RuleDriver\\turns < 20 && RuleDriver\\result = 126
            sys.endturn()
        return: RuleDriver\\result
RuleDriver\\start()
"""
for name in ["s1852_01a", "s1852_01b", "s1852_01c", "s1834_01a", "s1834_02a"]:
    text = (SRC / f"{name}.lm2").read_text(encoding="utf-8")
    (OUT / f"{name}_interpreted.lm2").write_text(text + DRIVER, encoding="utf-8")
print("twins written to", OUT)
