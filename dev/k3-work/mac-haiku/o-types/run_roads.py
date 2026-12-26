#!/usr/bin/env python3
"""Run book programs by both roads with the functions of books/check.py (its run_one): the direct road (the translator's root call)
and the interpreter road (the LETTER root: the compiled program's on-demand interpreter runs Probe\\run). Read-only on the books.
Run from the repository root with TOOL (the kernel tool, absolute or relative) and CC (clang on the Mac):
    TOOL=build/mac-haiku/tool218/lmx CC=clang python3 -B dev/k3-work/mac-haiku/o-types/run_roads.py <program.lm2> [...]
"""
import importlib.util
import sys
from pathlib import Path

CHECK = Path("dev/k3-work/astra-web/books/check.py")
spec = importlib.util.spec_from_file_location("bookcheck", CHECK)
book = importlib.util.module_from_spec(spec)
spec.loader.exec_module(book)
for name in sys.argv[1:]:
    source = Path(name).read_text(encoding="utf-8")
    direct = book.run_one(source, book.DIRECT, False)
    letter = book.run_one(source, book.LETTER, False)
    print(f"{name}\tdirect: {direct}\tletter: {letter}", flush=True)
