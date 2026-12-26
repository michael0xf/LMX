#!/usr/bin/env python3
# `08`, `0x`: a numeral that C99 does not read was refused as «a whole number past the widest machine TYPE». It is said to be no number (LMX_grammar :210).
#   python3 -B apply.py TREE   (a checkout; stops if the block is not there); 2 tests and rows
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
old = """                    if: Walk\\text_count_whole_to_int\\numeral(text count) != 0
                        # said here: a silent note"""
assert t.count(old) == 1, t.count(old)
new = """                    at_digits :size_t 0U
                    if: count != 0U && text[0] = '-'
                        at_digits := 1U
                    bad_numeral :int 0
                    if: count = at_digits + 2U && text[at_digits] = '0' && (text[at_digits + 1U] = 'x' || text[at_digits + 1U] = 'X')
                        bad_numeral := 1
                    if: count > at_digits + 1U && text[at_digits] = '0' && text[at_digits + 1U] >= '0' && text[at_digits + 1U] <= '9' && Walk\\text_count_whole_to_int\\numeral(text count) != 0
                        each :size_t at_digits
                        while: each < count
                            if: text[each] = '8' || text[each] = '9'
                                bad_numeral := 1
                            each := each + 1U
                    if: bad_numeral != 0
                        return: Walk\\state_rule_to_int\\refuse(state "no number: C99 reads an octal numeral of the digits 0 to 7 and `0x` with hex digits (LMX_grammar :197, :210)")
""" + old
p.write_bytes(t.replace(old, new).encode("utf-8"))
shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
rows = table.read_bytes()
for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
    if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
        rows += row
table.write_bytes(rows)
print("applied: a malformed numeral is said to be no number, 2 tests and rows")
