# Probe sources for the observations of docs/spec/BRACKET_SUBPARSER.ru.md section 8, as P0 documents.
# Working tool of coder (2026-11-27). usage: g1_probes_make.py OUT_DIR
import os
import sys

PROBES = [
    ("p01_op_absent", "e: A [*] B\n"),
    ("p02_op_empty_rules", "e: A [* ()] B\n"),
    ("p03_op_permutation", "e: A [* -> 1 0] B\n"),
    ("p04_three_calls", "e: a[lo():hi():step()]\n"),
    ("p05_cond_start", "e: a[flag ? lo() : mid():hi()]\n"),
    ("p06_slice_absent_start", "e: a[::2]\nf: a[::-1]\n"),
    ("p07_signature_start", "e: a[(f :: int -> int):end]\n"),
    ("p08_named_index", "e: a[index := 2]\n"),
    ("p09_exact_name_bracket", "e: a[`x]y`]\n"),
    ("p10_mix_in_index", "e: a[{x} :end]\n"),
    ("p11_roles_type", "[n + size()][m]int: items\n"),
    ("p12_roles_value", "e: a[n + size()]\n"),
    ("p13_roles_literal", "e: [n + size()]\n"),
    ("p14_eof_unclosed", "e: a[1"),
    ("p15_spaced_op", "e: A [ * ] B\n"),
    ("p16_spaced_op_rules", "e: A [ * 1:0 ] B\n"),
    ("p17_index_rule", "e: A [* 1:0] B\nf: A [+ 1:0; reduce := min] B\n"),
    ("p18_unary", "e: [+ 1:] A\nf: [* 1:] A\n"),
    ("p19_division", "e: A [/] B\nf: A [/ 0=0] B\n"),
    ("p20_literal_rows", "e: [1 2 3]\nf: [[1 2] [3 4]]\ng: [1 2; 3 4]\n"),
    ("p21_string_bracket", "e: a[\"x]y\"]\nf: a[`a::b`:\"c:d\"]\n"),
    ("p22_axis_expr", "e: A [* (axis * 2):(other + 1)] B\n"),
    ("p23_comment_in_index", "e: a[1 # note\n 2]\n"),
    ("p24_tab_spaces", "e:\ta[\t1\t]\n"),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for name, text in PROBES:
        with open(os.path.join(out, name + ".lmx"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print("written", len(PROBES))


if __name__ == "__main__":
    main()
