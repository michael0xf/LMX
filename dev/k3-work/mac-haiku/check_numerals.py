#!/usr/bin/env python3
# dev/k3-work/mac-haiku/check_numerals.py (mac-haiku, 23 December 2026, for mac, at opus's word): the standing check of the kernel's
# floating numerals. A numeral is HARMFUL when its value is not exact in double AND it has more than 17 significant digits: its C text
# would then depend on the platform (ldouble). A numeral that is exact in double passes whatever its digits (2^64 passes); no exception
# is named. It reads lmx-dev/kernel-3/kernel/*.lm2: code and data only, not comments and not the text of string literals. A floating
# numeral has a point or an exponent; its significant digits run from the first nonzero digit to the last digit written.
# Exit 0 where none is harmful; exit 1, naming file:line for each one.
#   python3 -B dev/k3-work/mac-haiku/check_numerals.py     (from the root of the checkout)
import glob
import os
import re
import sys
from fractions import Fraction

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
    return len(mantissa.replace(".", "").lstrip("0"))


def exact_in_double(numeral):
    """True when the decimal value of the numeral is exactly one double (the suffix f, F, l or L is not part of the value)."""
    text = numeral.rstrip("fFlL")
    try:
        value = Fraction(text)
        as_double = float(text)
    except (ValueError, OverflowError):
        return False
    if as_double in (float("inf"), float("-inf")):
        return False
    return Fraction(as_double) == value


def main():
    files = sorted(glob.glob(os.path.join(KERNEL, "*.lm2")))
    checked = exact = inexact_short = 0
    harmful = []
    for path in files:
        with open(path, encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                for match in NUMERAL.finditer(code_part(line)):
                    text = match.group(1)
                    checked += 1
                    if exact_in_double(text):
                        exact += 1
                        continue
                    digits = significant_digits(text)
                    if digits > LIMIT:
                        harmful.append((os.path.relpath(path, ROOT), number, text, digits))
                    else:
                        inexact_short += 1
    for rel, number, text, digits in harmful:
        print(f"{rel}:{number}: {text} is not exact in double and has {digits} significant digits (more than {LIMIT})")
    print(f"numerals: {checked} in {len(files)} files; exact in double: {exact}; not exact, {LIMIT} digits or fewer: {inexact_short}; "
          f"harmful: {len(harmful)}")
    if harmful:
        print("FAILS")
        return 1
    print("passes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
