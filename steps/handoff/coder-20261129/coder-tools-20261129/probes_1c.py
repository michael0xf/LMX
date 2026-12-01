# The controls of slice 1c (Request ID CODER-SOL-DESIGN-G1C-20261128-01): the repeated count of the line breaks of
# a bounded body is removed -- the sign of a single-line text answers at once, otherwise the bytes inside the found
# pair are counted once, and the one answer goes to the choice (a context of the loop or a nested document) and to
# the observer. The five controls Sol named and six neighbours, with what is expected of the counters BY READING THE
# CODE, written before the run. The answers and the ledgers must equal those of the base (slice 1b).
#   python -I probes_1c.py OUT_DIR
import io
import os
import sys

# name, source, expectation of the counters of the base (slice 1b) and of the candidate by reading the code
PROBES = [
    ("c01_head_bad_content", "y: (a ] b)@@: x\n",
     "base: find_paren 1, count 0, single_line 1 | candidate: the same (a head is never counted)"),
    ("c02_assign_group", "(a b) := f()\n",
     "measured: the answer of the base stays; the counters are compared, not predicted (the form depends on the root)"),
    ("c03_nested", "y: ((a) b)\n",
     "base: find_paren 2, count 4 (two per group: the observer and the choice), single_line 1 | candidate: find_paren 2, count 0, single_line 1"),
    ("c04_break_in_string", 'y: (a "x\\\ny" b)\n',
     "base: find_paren 1, count 2, single_line 1 | candidate: find_paren 1, count 1, single_line 1 (the answer stays)"),
    ("c05_inside_and_after", "y: (a (b) c) d\n",
     "base: find_paren 2, count 4, single_line 1 | candidate: find_paren 2, count 0, single_line 1"),
    ("c06_group_multiline", "y: (a,\n    b)\n",
     "base: find_paren 1, count 2, single_line 1 | candidate: find_paren 1, count 1, single_line 1"),
    ("c07_square_group", "y: [a b]\n",
     "base: find_bracket 1, count 2, single_line 0 | candidate: find_bracket 1, count 0, single_line 1"),
    ("c08_square_multiline", "y: [a,\n    b]\n",
     "base: find_bracket 1, count 2, single_line 0 | candidate: find_bracket 1, count 1, single_line 1"),
    ("c09_call_multiline", "y: f(a,\n    b)\n",
     "base: find_paren 1, count 2, single_line 1 | candidate: find_paren 1, count 1, single_line 1"),
    ("c10_index_group", "y: x[(a)]\n",
     "base: find_bracket 1 (the head), find_paren 0, count 0, single_line 1 | candidate: the same (the group returns)"),
    ("c11_group_in_group_multiline", "y: ((a,\n     b) c)\n",
     "base: find_paren 2, count 4, single_line 1 | candidate: find_paren 2, count 2, single_line 1"),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    with io.open(os.path.join(out, "EXPECTATIONS.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# Controls of slice 1b's successor 1c: the counters expected by reading the code, written before the run\n\n")
        handle.write("count = calls of lm_p0_count_line_breaks; single_line = calls of lm_p0_single_line_from; "
                     "find_paren / find_bracket = calls of lm_p0_find_matching_paren / lm_p0_find_matching_bracket. "
                     "Counted under gdb, once with the observer off (`p0 FILE`) and once on (`p0 FILE boundaries`).\n\n")
        for name, text, expectation in PROBES:
            handle.write("| %s | `%s` | %s |\n" % (name, text.strip().replace("\n", " / "), expectation))
    for name, text, expectation in PROBES:
        io.open(os.path.join(out, name + ".lmx"), "w", encoding="utf-8", newline="\n").write(text)
    print("written %d probes into %s" % (len(PROBES), out))


if __name__ == "__main__":
    main()
