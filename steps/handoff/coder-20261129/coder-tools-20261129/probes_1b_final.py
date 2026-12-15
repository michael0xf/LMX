# The controls of slice 1b as Sol and Astra fixed its boundary (Request ID CODER-SOL-DESIGN-G1B-20261128-01): the
# cursor return of a ROUND group only where its role is known before the body is read -- inside an index
# (LM_P0_FIELD_PARSE_INDEX_SUFFIX) or with a conditional question open at the same level. The sources and the
# expectations are written here, before the run, from the reading of the code; `ledger_pairs.py` then prints the
# answer and the ledger of two Graph producers.
#   python -I probes_1b_final.py OUT_DIR
import io
import os
import sys

# name, source, expectation written before the run (tree = the tree of the base stays; ledger = what must change)
PROBES = [
    ("r01_group_in_index", "y: x[(a)]\n", "tree as the base; ledger: the round row RETURNED, the square row PRE_SCAN"),
    ("r02_group_in_index_two", "y: x[(a, b)]\n", "tree as the base; the round row RETURNED"),
    ("r03_group_in_index_slice", "y: x[(a):b]\n", "tree as the base: the colon stays the slice separator; the round row RETURNED"),
    ("r04_group_in_index_empty", "y: x[()]\n", "answer as the base (measured); the round row RETURNED if the base has one"),
    ("r05_group_in_index_nested", "y: x[((a))]\n", "tree as the base; both round rows RETURNED"),
    ("r06_group_in_index_call", "y: x[f(a)]\n", "tree as the base; the round rows RETURNED"),
    ("r07_group_in_index_unclosed", "y: x[(a]\n", "refused: the first defect met (measured on the base before the run)"),
    ("r08_group_in_index_bad_bracket", "y: x[(a ])]\n", "refused as the base (measured)"),
    ("r11_question_group", "y: a ? (b) : c\n", "tree as the base: the colon after the group stays with the conditional form; the round row RETURNED"),
    ("r12_question_group_two", "y: a ? (b c) : d\n", "tree as the base; the round row RETURNED"),
    ("r13_question_group_nested", "y: a ? ((b)) : c\n", "tree as the base; the round rows RETURNED"),
    ("r14_question_head_group_stays", "y: (Model)@@: x\n", "tree as the base; the round row PRE_SCAN (an ordinary start: not of this slice)"),
    ("r15_plain_group_stays", "y: (a b)\n", "tree as the base; the round row PRE_SCAN (not of this slice)"),
    ("r16_assign_group_stays", "y: (a b) := f()\n", "answer as the base (measured); the round row PRE_SCAN"),
    ("r17_call_head_group_stays", "y: f((a b))\n", "tree as the base; the group row PRE_SCAN"),
    ("r18_index_multiline", "y: x[(a,\n      b)]\n", "answer as the base (measured); the rows as the base"),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    with io.open(os.path.join(out, "EXPECTATIONS.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# Controls of slice 1b (round group by return inside an index or under an open question): expectations written before the run\n\n")
        for name, text, expectation in PROBES:
            handle.write("| %s | `%s` | %s |\n" % (name, text.strip().replace("\n", " / "), expectation))
    for name, text, expectation in PROBES:
        io.open(os.path.join(out, name + ".lmx"), "w", encoding="utf-8", newline="\n").write(text)
    print("written %d probes into %s" % (len(PROBES), out))


if __name__ == "__main__":
    main()
