#!/usr/bin/env python3
"""Check ROADS-ROWS.tsv by both roads with the functions of books/check.py (run_one). The direct road is the translator's root call,
the interpreter road the LETTER root (the on-demand interpreter of the compiled program). Refusals: the code (direct) and the words
(both roads) are checked; a value is checked as the number the program returns.
    TOOL=<kernel tool> CC=clang python3 -B check_roads.py [ROWS.tsv] [--folder DIR]
Run from the repository root. Prints one line a row: name, the result of each road, ok or RED."""
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECK = Path("dev/k3-work/astra-web/books/check.py")
spec = importlib.util.spec_from_file_location("bookcheck", CHECK)
book = importlib.util.module_from_spec(spec)
spec.loader.exec_module(book)


def expected_direct(want, got):
    if want.startswith("refused:"):
        head, _, words = want.partition(" ")
        code = head.split(":", 1)[1]
        return got.startswith(f"Tool {code} ") and (words in got)
    return got == want


def expected_letter(want, got):
    if want.startswith("refused "):
        return got.startswith("нет ответа") and (want[len("refused "):] in got)
    return got == want


def main():
    args = [a for a in sys.argv[1:]]
    folder = HERE
    if "--folder" in args:
        i = args.index("--folder")
        folder = Path(args[i + 1])
        del args[i:i + 2]
    table = Path(args[0]) if args else HERE / "ROADS-ROWS.tsv"
    red = 0
    for line in table.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        name, program, want_direct, want_letter = line.split("\t")[:4]
        source = (folder / program).read_text(encoding="utf-8")
        direct = book.run_one(source, book.DIRECT, False)
        letter = book.run_one(source, book.LETTER, False)
        ok_d = expected_direct(want_direct, direct)
        ok_l = expected_letter(want_letter, letter)
        verdict = "ok" if ok_d and ok_l else "RED"
        red += verdict == "RED"
        print(f"{name}\tdirect: {direct[:150]}\tletter: {letter[:170]}\t{verdict}"
              f"{'' if ok_d else ' (direct differs)'}{'' if ok_l else ' (letter differs)'}", flush=True)
    print(f"done: red {red}", flush=True)


if __name__ == "__main__":
    main()
