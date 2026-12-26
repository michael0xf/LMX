#!/usr/bin/env python3
# Each program of ./programs by both roads, with the functions of the checker of dev/k3-work/astra-web/books: "name<TAB>told<TAB>compiled<TAB>interpreted".
# Usage (from the repository root): TOOL=<translator> CC=<cc> python3 -I dev/k3-work/examples/book/run.py [name ...]
import pathlib, re, sys

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent.parent / 'astra-web' / 'books'))
import check  # noqa: E402

exec_source = (here / 'make.py').read_text()
told = {}
for m in re.finditer(r"^    '(\w+)': \(\[.*?\], (\d+),", exec_source, re.M):
    told[m.group(1)] = m.group(2)
# two programs of astra that no block of make.py gives
told.update({'g0596_01b': '3', 'g0690_01a': '2'})
wanted = sys.argv[1:] or sorted(told)
for name in wanted:
    source = (here / 'programs' / (name + '.lm2')).read_text()
    native = check.run_one(source, check.DIRECT, False)
    letter = check.run_one(source, check.LETTER, False)
    print(name, told[name], native, letter, sep='\t', flush=True)
