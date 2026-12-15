"""The regression list of K3n part 2 (the tail of `return`): the list of part 1 (125 rows) with one pin corrected,
and the thirteen rows of this slice.

    python k3n2_regress_list.py OUT.tsv

The corrected pin: checks_data_read_not_reference stood with `0 1 0` and the root entry in the lists of the earlier
slices; every recorded witness up to 2026-11-23 has it with `1 1 2`, and it passes so (the check of the module of
checks answers 2 for a read through a pointer that is no reference to data).
"""
import io
import sys

T = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
PART1 = T + "/w21-7-k3-structure-coder/regression.tsv"
# name: (pin, entry)
FIX = {"checks_data_read_not_reference": ("1 1 2", "")}
NEW = [
    ("sc_tail_fields", "0 1 0 Main"),
    ("sc_tail_three", "0 1 0 Main"),
    ("sc_tail_order", "0 1 0 Main"),
    ("sc_tail_local_name", "0 1 0 Main"),
    ("sc_tail_independent", "0 1 0 Main"),
    ("sc_tail_statement", "0 1 0 Main"),
    ("sc_tail_later_wrong", "1 1 4 Main"),
    ("sc_tail_later_unknown", "1 1 3 Main"),
    ("sc_tail_short", "1 1 5 Main"),
    ("sc_tail_extra", "1 1 5 Main"),
    ("sc_tail_wrong_type", "1 1 4 Main"),
    ("sc_tail_no_description", "1 1 5 Main"),
    ("sc_tail_scalar_description", "1 1 5 Main"),
]


def main():
    text = io.open(PART1, encoding="utf-8").read()
    lines = [line for line in text.splitlines() if line.strip()]
    names = set(line.split("\t")[0] for line in lines[1:])
    assert not names & set(name for name, _ in NEW)
    fixed = 0
    for i in range(1, len(lines)):
        fields = lines[i].split("\t")
        if fields[0] in FIX:
            assert fields[3] == "0 1 0", fields
            fields[3], fields[4] = FIX[fields[0]]
            lines[i] = "\t".join(fields)
            fixed += 1
    assert fixed == len(FIX)
    with io.open(sys.argv[1], "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")
        for name, pin in NEW:
            handle.write("%s\tK3n tail (coder, 2026-11-25)\tK3n\t%s\tMain\n" % (name, pin))
    print("%d rows of part 1 (%d pins corrected) + %d new = %d" % (len(lines) - 1, fixed, len(NEW), len(lines) - 1 + len(NEW)))


if __name__ == "__main__":
    main()
