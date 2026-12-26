#!/usr/bin/env python3
"""Interpreter twins (mac-haiku, 26 December 2026): each program as it is, then the RuleDriver of the catch-223 twins.
Usage (from the repository root): python3 -B dev/k3-work/mac-haiku/catch-223/proof/make_twin.py SRC OUT
"""
import pathlib
import sys

ref = pathlib.Path("dev/k3-work/mac-haiku/catch-223/twins/s1852_01b_interpreted.lm2").read_text(encoding="utf-8")
driver = ref[ref.index("# the same in the interpreter"):]
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.write_text(src.read_text(encoding="utf-8") + driver, encoding="utf-8")
print("twin:", out)
