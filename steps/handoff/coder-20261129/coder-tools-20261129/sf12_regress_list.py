"""The regression list of the two small fixes (plan 29.3, д1 and д2): the 138 rows of the K-list and the rows of the
families the fixes can touch that the K-list does not hold -- every fixture of `declarg_*`, `checks_*`, `declsel_*`
with the pin of the latest recorded witness that holds it.

    python sf12_regress_list.py OUT.tsv

A row is taken from the witness list only when its pin is not `1 1 N` of a row red for a reason unknown here: the
witness lists record verdicts, so a row is taken with its pin as the witness ran it, and the comparison with the
baseline tells whether the fixes changed its answer.
"""
import io
import sys

T = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
KLIST = T + "/w21-7-k3-structure-coder-2/regression.tsv"
WITNESS = "C:/Nyasha_Planet/LMX/steps/witnesses/declaration-form-name-not-looked-up-20261123/witness-rows.tsv"
FAMILIES = ("declarg_", "checks_", "declsel_")


def main():
    lines = [line for line in io.open(KLIST, encoding="utf-8").read().splitlines() if line.strip()]
    have = set(line.split("\t")[0] for line in lines[1:])
    rows = [l.split("\t") for l in io.open(WITNESS, encoding="utf-8").read().splitlines() if l.strip()]
    added, no_pin = [], []
    for r in rows[1:]:
        name = r[0]
        if not name.startswith(FAMILIES) or name in have:
            continue
        pin = r[2].split()
        if len(pin) < 3:
            no_pin.append(name)
            continue
        entry = pin[3] if len(pin) > 3 else ""
        lines.append("\t".join([name, "sf12 family (" + r[1] + ")", "sf12", " ".join(pin[:3]), entry]))
        added.append((name, r[2], r[3].split("=")[1] if "=" in r[3] else "?"))
    with io.open(sys.argv[1], "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")
    print("%d rows of the K-list + %d rows of the families = %d; without a pin: %s" % (len(have), len(added), len(lines) - 1, no_pin))
    for name, pin, verdict in added:
        print("%-52s %-10s witness before: %s" % (name, pin, verdict))


if __name__ == "__main__":
    main()
