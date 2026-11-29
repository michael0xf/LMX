"""The regression list of the K3n slice 1: the K4 list (114 rows: K1a, K3, typed297, compat, K4 and the rows around
them) and the twelve rows of this slice.

    python k3n_regress_list.py OUT.tsv
"""
import io
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
K4 = CF + "/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k4-graph-caller-coder/regression.tsv"
NEW = [
    ("sc_nested_identity", "0 1 0 Main"),
    ("sc_nested_emitted_body", "0 1 0 Main"),
    ("sc_nested_extra_field", "0 1 0 Main"),
    ("sc_nested_explicit_call", "0 1 0 Main"),
    ("sc_nested_one_field", "0 1 0 Main"),
    ("sc_nested_statement", "0 1 0 Main"),
    ("sc_nested_missing_field", "1 1 4 Main"),
    ("sc_nested_number", "1 1 4 Main"),
    ("sc_nested_statement_mismatch", "1 1 4 Main"),
    ("sc_nested_one_field_number", "1 1 4 Main"),
    ("sc_nested_bare_return", "1 1 5 Main"),
    ("sc_nested_end_of_body", "1 1 5 Main"),
]


def main():
    text = io.open(K4, encoding="utf-8").read()
    lines = [line for line in text.splitlines() if line.strip()]
    names = set(line.split("\t")[0] for line in lines[1:])
    assert not names & set(name for name, _ in NEW)
    with io.open(sys.argv[1], "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")
        for name, pin in NEW:
            handle.write("%s\tK3n (coder, 2026-11-24)\tK3n\t%s\tMain\n" % (name, pin))
    print("%d rows of K4 + %d new = %d" % (len(lines) - 1, len(NEW), len(lines) - 1 + len(NEW)))


if __name__ == "__main__":
    main()
