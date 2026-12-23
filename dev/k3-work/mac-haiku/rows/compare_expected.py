#!/usr/bin/env python3
# dev/k3-work/mac-haiku/rows/compare_expected.py (mac-haiku, 23 December 2026): sets the outcome lines of run_rows.sh (one line a case) against the
# expected column of the rows table, and prints the cases where they differ, plus the cases with no line. The expected column is read as: 0 is a
# return of 0; 15 or refused:N is a refusal with that code; run:N is an end with exit N (an abort, e.g. 134). Nothing is changed.
#   python3 -B dev/k3-work/mac-haiku/rows/compare_expected.py <rows.tsv> <the output of run_rows.sh>
import re
import sys


def expected_of(text):
    if text == "0":
        return ("RETURN", "0")
    match = re.fullmatch(r"(?:refused:)?(\d+)", text)
    if match and match.group(1) != "0":
        return ("REFUSED", match.group(1))
    match = re.fullmatch(r"run:(\d+)", text)
    if match:
        return ("ENDED", match.group(1))
    return ("?", text)


def observed_of(line):
    match = re.match(r"(\S+) (RETURN|REFUSED|ENDED|TCC:|PREP:)\s*(.*)$", line)
    if not match:
        return None
    case, kind, rest = match.group(1), match.group(2), match.group(3)
    if kind == "RETURN":
        return case, ("RETURN", rest.split()[0] if rest.split() else "")
    if kind == "REFUSED":
        code = re.match(r"(\d+)", rest)
        return case, ("REFUSED", code.group(1) if code else "")
    if kind == "ENDED":
        code = re.match(r"(\d+)", rest)
        return case, ("ENDED", code.group(1) if code else "")
    return case, (kind.rstrip(":"), rest[:160])


def main(rows_path, output_path):
    rows = [line.split("\t") for line in open(rows_path, encoding="utf-8").read().splitlines() if line.strip()]
    seen = {}
    for line in open(output_path, encoding="utf-8", errors="replace").read().splitlines():
        parsed = observed_of(line)
        if parsed:
            seen[parsed[0]] = (parsed[1], line)
    same, differ, missing = 0, [], []
    for row in rows:
        case, want = row[0], expected_of(row[3])
        if case not in seen:
            missing.append(case)
            continue
        got, line = seen[case]
        if got == want:
            same += 1
        else:
            differ.append((case, row[3], line[:220]))
    print(f"cases {len(rows)}: same {same}, differ {len(differ)}, no line yet {len(missing)}")
    for case, expected, line in differ:
        print(f"DIFFER {case}: expected {expected}; the run gave: {line}")
    if missing:
        print("no line yet: " + ", ".join(missing))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
