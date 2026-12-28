"""count_refusals.py BASE_OUT CONVERTED_OUT TABLE (haiku, 28 December 2026): counts the Reader's refusals of the pair test by their
message, in two outputs of the pair test, and compares each with the kinds table of tests/pair-refused.lm2.

Each refused source of tests/pair-corpus.txt is printed as `--- the Reader refuses a source: passed over:N: MESSAGE`, N being the
source's number. TABLE is the file of the kinds table: a text with rows `("message" "code" "count" "sentence")`.
Nothing is written; the output is the comparison.
"""
import re
import sys
from collections import Counter

LINE = re.compile(r"^--- the Reader refuses a source: passed over:(\d+): (.*)$")
ROW = re.compile(r'^\s*\("((?:[^"\\]|\\.)*)" "(\d+)" "(\d+)" ')


def counts(path):
    """Refusals of the corpus only (the kinds table counts pair-corpus.txt; pair-sources.txt has its own table)."""
    by_message = Counter()
    by_number = {}
    current = None
    expect_path = False
    with open(path, encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            line = raw.rstrip("\r\n")
            if line == "=== file":
                expect_path = True
                continue
            if expect_path:
                current = line
                expect_path = False
                continue
            if not (current or "").endswith("pair-corpus.txt"):
                continue
            m = LINE.match(line)
            if m:
                number, message = m.group(1), m.group(2)
                by_message[message] += 1
                by_number.setdefault(message, []).append(int(number))
    return by_message, by_number


def table(path):
    rows = {}
    with open(path, encoding="utf-8", errors="replace") as handle:
        for raw in handle:
            m = ROW.match(raw)
            if m:
                rows[m.group(1)] = (m.group(2), int(m.group(3)))
    return rows


def main():
    base, base_numbers = counts(sys.argv[1])
    conv, conv_numbers = counts(sys.argv[2])
    kinds = table(sys.argv[3])
    print(f"table rows: {len(kinds)}; base refusals: {sum(base.values())}; converted refusals: {sum(conv.values())}")
    print("-- base against the table (the table was written for this corpus):")
    bad = 0
    for message, (code, count) in kinds.items():
        if base.get(message, 0) != count:
            bad += 1
            print(f"   DIFF base {base.get(message, 0)} table {count}: {message!r} (code {code})")
    print(f"   rows that differ from the base: {bad}")
    print("   base messages no row holds:", [m for m in base if m not in kinds])
    print("-- converted against the table:")
    for message, (code, count) in kinds.items():
        now = conv.get(message, 0)
        if now != count:
            print(f"   {now - count:+d} ({count} -> {now}) code {code}: {message!r}")
    print("   converted messages no row holds:")
    for m in conv:
        if m not in kinds:
            print(f"     {conv[m]} x {m!r}, sources {sorted(set(conv_numbers[m]))[:12]}")
    print("-- sources that were refused in base and are not in converted (by message):")
    gone = []
    for m in base:
        lost = set(base_numbers[m]) - set(conv_numbers.get(m, []))
        if lost:
            gone.append((m, sorted(lost)))
    for m, lost in gone:
        print(f"   {m!r}: {len(lost)} source numbers: {lost[:20]}")


if __name__ == "__main__":
    main()
