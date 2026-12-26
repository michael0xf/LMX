#!/usr/bin/env python3
"""make_list.py (helper, 26 December 2026): the list of the measured cases for run_list.py.

usage: python3 make_list.py PREPARED_OUT PRODUCT_ROOT LISTFILE

PREPARED_OUT: the out folder of the acceptance run that prepared the cases (acceptance_by_tool_wsl.sh with LMX_CASE_WAY=short). Each case
   there has sources/recipe.lm2 and sources/program.lm2, and those are the inputs of the start.
PRODUCT_ROOT: where this run's products go: PRODUCT_ROOT/<case>/product, one folder per case (the words go beside it, as run_list.py does).
LISTFILE: the list to write, one case a line: NAME TAB recipe TAB sources TAB program TAB product.

The names are read from cases23.txt beside this script (one a line; a line that begins with # is a comment). A case whose preparation has
no recipe or program is left out, and the names left out are printed.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main(argv):
    if len(argv) != 3:
        print("usage: python3 make_list.py PREPARED_OUT PRODUCT_ROOT LISTFILE", file=sys.stderr)
        return 2
    prepared, product_root, listfile = argv
    with open(os.path.join(HERE, "cases23.txt"), encoding="utf-8") as names_file:
        names = [line.strip() for line in names_file if line.strip() and not line.lstrip().startswith("#")]
    missing = []
    written = 0
    with open(listfile, "w", encoding="utf-8", newline="\n") as out:
        for name in names:
            sources = os.path.join(prepared, name, "sources")
            recipe = os.path.join(sources, "recipe.lm2")
            program = os.path.join(sources, "program.lm2")
            if not os.path.isfile(recipe) or not os.path.isfile(program):
                missing.append(name)
                continue
            product = os.path.join(product_root, name, "product")
            out.write("\t".join([name, recipe, sources, program, product]) + "\n")
            written += 1
    print("%d cases listed in %s; left out: %s" % (written, listfile, ", ".join(missing) or "none"))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
