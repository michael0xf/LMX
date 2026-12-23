#!/usr/bin/env python3
# dev/k3-work/mac-haiku/make_type_words.py (mac-haiku, 23 December 2026, for mac-numbers): writes the cases of the TYPE words used where a
# name stands into dev/k3-work/mac-haiku/type-words/: one file per word, int, long, double, char, size_t, lmx, and decimal (decimal needs
# the TYPE of mac-numbers, so its file uses the TYPE beside the word). Each file has one module NumbersWords<Cap>; its run returns the
# number of the first failing check (1 to 6) and 0 where all hold. The six checks: a local named as the word; a method input; a field
# read by path; a method named as the word; a path member with an argument; the word as a local beside a real use of the TYPE.
# Nothing is translated or run here.
#   python3 -B dev/k3-work/mac-haiku/make_type_words.py
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "type-words")

WORDS = [
    ("int", "Int"),
    ("long", "Long"),
    ("double", "Double"),
    ("char", "Char"),
    ("size_t", "SizeT"),
    ("lmx", "Lmx"),
    ("decimal", "Decimal"),
]

HEAD = """include: "<stddef.h>"

# tests/type_words_{w}.lm2 (mac-haiku, 23 December 2026, for mac-numbers): the word `{w}`, a TYPE of the language, used where a name
# stands. Six checks, each with its value fixed beforehand: 1, a local named `{w}`; 2, a method input named `{w}`; 3, a field `{w}` of a
# Structure, read by path; 4, a method named `{w}`; 5, a path member with an argument, {C}Area\\{w}(3); 6, a local named `{w}` beside a
# real use of the TYPE. run returns the number of the first check that does not hold, 0 where all hold.
"""

BESIDE_PLAIN = """        {w} :int 7
        n :int 2
        if: n != 2
            return: 1
        if: {w} != 7
            return: 1
        return: 0
"""

BESIDE_DECIMAL = """        decimal :int 7
        d :decimal
        n :int 2
        if: sizeof(decimal) != 16U
            return: 1
        if: decimal != 7
            return: 1
        if: n != 2
            return: 1
        return: 0
"""

UNITS = """{C}Local:
    return: int
    check:
        {w} :int 7
        if: {w} != 7
            return: 1
        return: 0
{C}Input:
    {w} :int
    return: int
    get:
        return: {w}
{C}Field:
    {w} :int 6
{C}Named:
    return: int
    {w}:
        return: 5
{C}Area:
    k :int
    return: int
    {w}:
        return: k * 2
{C}Beside:
    return: int
    check:
{beside}NumbersWords{C}:
    import: @layout
    return: int
    run:
        if: {C}Local\\check() != 0
            return: 1
        if: {C}Input\\get(3) != 3
            return: 2
        if: {C}Field\\{w} != 6
            return: 3
        if: {C}Named\\{w}() != 5
            return: 4
        if: {C}Area\\{w}(3) != 6
            return: 5
        if: {C}Beside\\check() != 0
            return: 6
        return: 0
"""


def render(word, cap):
    beside = BESIDE_DECIMAL if word == "decimal" else BESIDE_PLAIN.format(w=word)
    return HEAD.format(w=word, C=cap) + UNITS.format(w=word, C=cap, beside=beside)


def main():
    os.makedirs(OUT, exist_ok=True)
    for word, cap in WORDS:
        name = "type_words_" + word + ".lm2"
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as handle:
            handle.write(render(word, cap))
    print(f"wrote {len(WORDS)} files into {os.path.relpath(OUT, HERE)}")


if __name__ == "__main__":
    main()
