# The probe sources of the design of slice 1b (round and square groups on one line read by return): written here,
# with what is expected of them by the reading of the pre-scan path; the answers are measured by probe_pairs.py.
#   python -I probes_1b.py OUT_DIR
import io
import os
import sys

PROBES = [
    ("g01_round_group", "y: (a b)\n", "tree"),
    ("g02_round_group_then_field", "y: (a b) c\n", "tree"),
    ("g03_colon_head_group", "y: (Model)@@: x\n", "tree: the head is kept as written"),
    ("g04_colon_head_bad_content", "y: (a ] b)@@: x\n", "measured: the content of the head is not parsed today"),
    ("g05_colon_head_empty", "y: ()@@: x\n", "tree"),
    ("g06_colon_head_plain", "y: (Model): x\n", "tree"),
    ("g07_round_empty", "y: ()\n", "tree or a refusal: measured"),
    ("g08_round_spaces", "y: ( )\n", "tree or a refusal: measured"),
    ("g09_square_group", "y: [a b]\n", "tree"),
    ("g10_square_in_index", "y: x[(a)]\n", "tree"),
    ("g11_group_in_call", "y: f((a b))\n", "tree"),
    ("g12_group_then_group", "y: ((a) b)\n", "tree"),
    ("g13_round_bad_bracket", "y: (a ] b)\n", "33 at the bracket: measured"),
    ("g14_square_bad_paren", "y: [a ) b]\n", "measured"),
    ("g15_round_unclosed", "y: (a\n", "5 at the bracket: measured"),
    ("g16_square_unclosed", "y: [a\n", "5 at the bracket: measured"),
    ("g17_square_bad_bracket_in_call", "y: f([a ) b])\n", "measured"),
    ("g18_round_colon_suffix", "y: (a)[]: x\n", "tree"),
    ("g19_group_empty_then_colon", "y: ( )@@: x\n", "measured"),
    ("g20_square_empty", "y: []\n", "tree or a refusal: measured"),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    with io.open(os.path.join(out, "EXPECTATIONS.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# Probes of the design of slice 1b (groups on one line by return): the expectations by the reading of the pre-scan path, written before the run\n\n")
        for name, text, expectation in PROBES:
            handle.write("| %s | `%s` | %s |\n" % (name, text.strip(), expectation))
    for name, text, expectation in PROBES:
        io.open(os.path.join(out, name + ".lmx"), "w", encoding="utf-8", newline="\n").write(text)
    print("written %d probes into %s" % (len(PROBES), out))


if __name__ == "__main__":
    main()
