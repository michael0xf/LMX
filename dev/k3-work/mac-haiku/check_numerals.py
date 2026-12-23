#!/usr/bin/env python3
# dev/k3-work/mac-haiku/check_numerals.py (mac-haiku, 23 December 2026, for mac, at opus's word): the standing check that the kernel's own
# sources hold no floating numeral of more than 17 significant digits, because the C text of such a numeral would depend on the platform
# (ldouble). It reads lmx-dev/kernel-3/kernel/*.lm2: code and data only, not comments and not the text of string literals. A numeral is
# floating when it has a point or an exponent; its significant digits are those from the first nonzero digit to the last digit written,
# with the point and the sign not counted. Exit 0 where none is over 17; exit 1, naming file:line for each one.
#   python3 -B dev/k3-work/mac-haiku/check_numerals.py     (from the root of the checkout)
import glob
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
KERNEL = os.path.join(ROOT, "lmx-dev", "kernel-3", "kernel")
LIMIT = 17
NUMERAL = re.compile(r"(?<![\w.])((?:\d+\.\d*|\.\d+)(?:[eE][+-]?\d+)?|\d+[eE][+-]?\d+)[fFlL]?(?![\w.])")


def code_part(line):
    """The line without its comment (from a # outside a string) and with the text of string literals blanked."""
    out = []
    in_string = False
    i = 0
    while i < len(line):
        ch = line[i]
        if in_string:
            if ch == "\\":
                i += 2
                continue
            if ch == '"':
                in_string = False
            out.append(" ")
        elif ch == '"':
            in_string = True
            out.append(" ")
        elif ch == "#":
            break
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def significant_digits(numeral):
    mantissa = re.split(r"[eE]", numeral)[0].rstrip("fFlL")
    digits = mantissa.replace(".", "").lstrip("0")
    return len(digits)


def main():
    files = sorted(glob.glob(os.path.join(KERNEL, "*.lm2")))
    checked = 0
    found = []
    for path in files:
        with open(path, encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                for match in NUMERAL.finditer(code_part(line)):
                    checked += 1
                    count = significant_digits(match.group(1))
                    if count > LIMIT:
                        found.append((os.path.relpath(path, ROOT), number, match.group(1), count))
    for rel, number, text, count in found:
        print(f"{rel}:{number}: {text} has {count} significant digits (more than {LIMIT})")
    if found:
        print(f"FAILS: {len(found)} numeral(s) over {LIMIT} significant digits in {len(files)} file(s)")
        return 1
    print(f"passes: {checked} floating numeral(s) in {len(files)} file(s) of lmx-dev/kernel-3/kernel, none over {LIMIT} significant digits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
