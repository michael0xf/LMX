"""The red rows of a run of the full list against the latest recorded receipt -- the W3 component of 2026-11-24
(steps/witnesses/integer-index-native-context-20261124/full-failures.tsv: Chunk, CaseName, ModeName, Detail; 52 failures
in 18 programs) -- and against the names of the stage border of 2026-11-18. The classes are kept apart, as Sol and Astra
decided (plan 29.6): a prior refusal with the same receipt, a prior refusal whose detail changed, a row red now with no
comparable receipt, a receipt that is green now. An old name is a pointer to its receipt, never an allowance.

    python g12_redrows_full.py RECEIPT.tsv SUITE.log OUT.md
"""
import csv
import io
import re
import sys

BORDER = "C:/Nyasha_Planet/LMX/steps/witnesses/m10-code-places-step1-20261117/full-suite-red-names.txt"
LINE = re.compile(r"^FAIL (\S+) (native|forced)(?: (root\d))?: (.*)$")


def receipt(path):
    with io.open(path, encoding="utf-8", errors="replace", newline="") as handle:
        rows = []
        for r in csv.reader(handle, delimiter="\t"):
            if len(r) >= 4 and r[0] != "Chunk":
                # the root is recovered from the receipt's own FAIL line, as for the new run
                match = LINE.match(r[3])
                rows.append((r[1], r[2] + (" " + match.group(3) if match and match.group(3) else ""), r[3]))
        return rows


def now(path):
    rows = []
    for line in io.open(path, encoding="utf-8", errors="replace").read().splitlines():
        match = LINE.match(line)
        if match:
            # a row's key is name + mode + root when it has one (a build failure of a mode has none)
            rows.append((match.group(1), match.group(2) + (" " + match.group(3) if match.group(3) else ""), line))
    return rows


def main():
    old_rows, mine = receipt(sys.argv[1]), now(sys.argv[2])
    border = set(word for word in io.open(BORDER, encoding="utf-8").read().split() if word)
    old_detail = {}
    for n, m, d in old_rows:
        old_detail.setdefault(d, (n, m))
    old_pair = {}
    for n, m, d in old_rows:
        old_pair.setdefault((n, m), []).append(d)
    same, changed, new = [], [], []
    for n, m, d in mine:
        if d in old_detail:
            same.append((n, m, d))
        elif (n, m) in old_pair:
            changed.append((n, m, old_pair[(n, m)], d))
        else:
            new.append((n, m, d, n in border))
    pairs_now = set((n, m) for n, m, d in mine)
    gone = [(n, m, d) for n, m, d in old_rows if (n, m) not in pairs_now and d not in set(x for _, _, x in mine)]
    names = sorted(set(n for n, m, d in mine))
    with io.open(sys.argv[3], "w", encoding="utf-8", newline="\n") as h:
        h.write("# Красные строки полного списка против расписки 2026-11-24\n\n")
        h.write("Сейчас отказов %d в %d программах; в расписке W3 — %d в %d программах. Сравнение по строке FAIL целиком "
                "(имя, режим, корень, ожидание, класс) и по паре имя–режим.\n\n" % (
                    len(mine), len(names), len(old_rows), len(set(n for n, m, d in old_rows))))
        for title, rows in (("Прежние отказы с той же распиской", same),):
            h.write("## %s: %d\n\n" % (title, len(rows)))
            for n in sorted(set(a for a, m, d in rows)):
                h.write("- `%s`: %s\n" % (n, ", ".join(sorted(m for a, m, d in rows if a == n))))
        h.write("\n## Прежние отказы с изменившейся строкой: %d\n\n" % len(changed))
        for n, m, before, after in changed:
            h.write("- `%s` %s\n    - расписка: `%s`\n    - сейчас: `%s`\n" % (n, m, " / ".join(before), after))
        h.write("\n## Красные сейчас без сопоставимой расписки: %d\n\n" % len(new))
        for n, m, d, at_border in new:
            h.write("- `%s`\n" % d + ("  (имя красное на границе 2026-11-18)\n" if at_border else "\n"))
        h.write("\n## Расписки, зелёные сейчас: %d\n\n" % len(gone))
        for n, m, d in gone:
            h.write("- `%s`\n" % d)
        h.write("\n## Программы, красные сейчас (%d)\n\n%s\n" % (len(names), ", ".join("`%s`" % n for n in names)))
    print("same %d, changed %d, new %d, green now %d; programs now %d" % (len(same), len(changed), len(new), len(gone), len(names)))
    for n, m, before, after in changed:
        print("CHANGED %s %s\n   receipt: %s\n   now:     %s" % (n, m, " / ".join(before), after))
    for n, m, d, at_border in new:
        print("NEW %s%s" % (d, " [border name]" if at_border else ""))
    for n, m, d in gone:
        print("GREEN-NOW %s" % d)


if __name__ == "__main__":
    main()
