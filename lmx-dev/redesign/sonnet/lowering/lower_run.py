r"""The probes of tests/lower_run.lm2 (a development probe of the lowering, P5): programs of L2 that run, and what the norm gives each.

usage: python -I -B lower_run.py OUT_FILE
OUT_FILE is tests/lower-run-reference.txt: for each probe a line `== name expected source-bytes`, then the source.

The values are worked out by hand from the book (the retained data frame, 7.3 and 7.6.2) and the note of the lowering, not taken from a run:
a call that finds the frame of its owner in the context uses it, at any depth and in recursion; a call that finds none makes one; the actuals are
all evaluated, in the written order, before any place takes its value; the frame is not given back as it was and not copied back.
"""
import pathlib
import sys

PAIR = """pair:
    int: a
    int: b
    return: int
    sum:
        return: a + b
"""
DOUBLED = """doubled:
    int: a
    int: b
    return: int
    sum:
        return: pair\\sum(a b) * 2
"""
FILL = """a:
    int: a
    return: int
    read:
        return: a
    fill:
        a := 1
        int: first read()
        read(7)
        return: first * 10 + read()
"""
COUNT = """n:
    int: n
    return: int
    kept:
        int: mine n
        if: mine <= 1
            return: 1
        int: product kept(mine - 1)
        return: mine * product
    shared:
        if: n <= 1
            return: 1
        int: product shared(n - 1)
        return: product * n
    check:
        int: product kept(5)
        return: product * 10 + n
"""

# the library of the references (Lowered), as stubs: the record of a method is a block of memory, the table of the arena is a table of rows in the C that run_probes.py
# puts before the unit (lm_stub_put, lm_stub_get); what the lowering generates (the bridge of a method, the row functions, the loader, the call through a reference) is
# the unit under test
REF_STUBS = """Lowered:
    arena_to_ref_lmx:
        @: arena
        return: @
        record:
            return: (cast: (@) c.calloc(1 8))
    arena_key_pointer_to_int:
        @: arena
        @: key
        @: pointer
        return: int
        row:
            c.lm_stub_put(key pointer)
            return: 0
    reference_to_ref:
        @: reference
        return: @
        bridge:
            return: (cast: (@) c.lm_stub_get(reference))
"""
REF_PAIR = """Shape:
    int: a
    int: b
    return: int
S :: @Shape
Pair:
    int: a
    int: b
    return: int
    sum:
        return: a + b
    difference:
        return: a - b
"""

LEX = """outer:
    int: x 5
    return: int
    inner:
        return: int
        get:
            return: x
    change:
        x := 7
        return: inner\\get()
"""



# a group whose method run asks its own method ask, which counts how many times it ran in a place of the group (the frame is the one of run, shared), and returns
# what it was asked: the right side of a || or a && runs only where the left side lets it
def tick(test):
    return ("tick:\n    int: value\n    int: calls\n    return: int\n    ask:\n        calls := calls + 1\n        return: value\n    run:\n"
            "        int: r 0\n        if: " + test + "\n            r := 1\n        return: r * 10 + calls\n")


def probe(body, run_return="int"):
    return body + f"probe:\n    return: {run_return}\n    run:\n"


PROBES = {
    # Named actuals execute in written order, while their resulting values fill the named places.
    # The fixture's active Counter frame verifies both Target's 21 and the two counter effects.
    "named_actual_effect_order": (0, (pathlib.Path(__file__).resolve().parents[3] /
                                     "kernel-draft/tests/lower-call-order.txt").read_text(encoding="utf-8")),
    # the actuals are evaluated into variables, then the places take them: 1 + 2
    "sum_literals": (3, PAIR + "probe:\n    return: int\n    run:\n        return: pair\\sum(1 2)\n"),
    # the second actual is a call of the same method: it finds the frame of the outer call, binds its places there and gives nothing back; the outer call then
    # binds a := 1 and b := 30 (the value of the inner), 31 (the book: every actual is evaluated before any place takes its value)
    "sum_nested_actual": (31, PAIR + "probe:\n    return: int\n    run:\n        return: pair\\sum(1 pair\\sum(10 20))\n"),
    # the second actual calls a method that calls pair\sum: (1 + 2) * 2 = 6, and 5 + 6 = 11
    "sum_through_doubled": (11, PAIR + DOUBLED + "probe:\n    return: int\n    run:\n        return: pair\\sum(5 doubled\\sum(1 2))\n"),
    # a method of a group calls its sibling: the frame of the group is the one the outer call made; a := 1, first = 1, read(7) sets a := 7, the last read gives 7
    "fill_shares_the_frame": (17, FILL + "probe:\n    return: int\n    run:\n        return: a\\fill()\n"),
    # kept copies the place into a local before it calls itself with a smaller value, which the place takes: 5! = 120, and the place ends as 1 (the frame is not given
    # back as it was): 120 * 10 + 1
    "recursion_with_a_copy": (1201, COUNT + "probe:\n    return: int\n    run:\n        return: n\\check()\n"),
    # shared reads the place after the call, which has set it to 1 at the bottom: every level multiplies by 1
    "recursion_on_the_shared_place": (1, COUNT + "probe:\n    return: int\n    run:\n        return: n\\shared(5)\n"),
    # the literals of a program are the C ones: the length of a string literal without its zero byte, the code of a character (an escape is the code it names), a hexadecimal
    # and an octal number, a floating number cast to int cuts it: 5, 65 + 10, 31 + 8, the product 10.0 cast to int
    "string_literal": (5, "include: \"<string.h>\"\nprobe:\n    return: int\n    run:\n        return: (cast: (int) c.strlen(\"hello\"))\n"),
    "char_literals": (75, "probe:\n    return: int\n    run:\n        return: (cast: (int) 'A') + (cast: (int) '\\n')\n"),
    "hex_and_octal": (39, "probe:\n    return: int\n    run:\n        return: 0x1F + 010\n"),
    "float_literal": (10, "probe:\n    return: int\n    run:\n        return: (cast: (int) (2.5 * 4.0))\n"),
    # the right side of a || does not run where the left side is not 0: ask ran once, r is 1: 1 * 10 + 1
    "or_stops_at_a_true_left": (11, tick("ask(1) != 0 || ask(1) != 0")),
    # where the left side is 0 the right side runs: ask ran twice, r is 1: 1 * 10 + 2
    "or_goes_on_at_a_false_left": (12, tick("ask(0) != 0 || ask(1) != 0")),
    # the right side of a && does not run where the left side is 0: ask ran once, r stays 0: 0 * 10 + 1
    "and_stops_at_a_false_left": (1, tick("ask(0) != 0 && ask(1) != 0")),
    # where the left side is not 0 the right side runs: ask ran twice, r is 1: 1 * 10 + 2
    "and_goes_on_at_a_true_left": (12, tick("ask(1) != 0 && ask(1) != 0")),
    # a place of a group above the method: where the group has no frame in the context the method has one of its own, with the defaults: x is 5
    "lexical_place_without_a_frame": (5, LEX + "probe:\n    return: int\n    run:\n        return: outer\\inner\\get()\n"),
    # where the call of a method of the group made its frame, the method of the group below finds it: change sets x to 7, get gives 7
    "lexical_place_with_the_frame": (7, LEX + "probe:\n    return: int\n    run:\n        return: outer\\change()\n"),
    # a method called through a reference (section 7.1): the loader puts the rows of the two methods whose address the program takes, the call through each reference
    # finds the bridge of its method and calls it with the values of its places: sum(5 3) = 8, difference(5 3) = 2, 8 * 10 + 2
    "ref_call_through_a_reference": (82, REF_STUBS + REF_PAIR + "probe:\n    return: int\n    run:\n        @lmx: arena 0\n        sys\\bindNatives(arena)\n"
                                     "        @S: add @Pair\\sum\n        @S: take @Pair\\difference\n        int: x add(5 3)\n        int: y take(5 3)\n        return: x * 10 + y\n"),
    # a DATA place whose default is the address of a method (the tables of Manager, Post, Deliver and Thread): the function that gives the frame its defaults takes the
    # context and writes the record of the method; the frame of Table is made by the call after the loader has run
    # the entry of the unit is a group whose frame has such a default: the entry function gives the context to the function of defaults (the loader has not run, so the
    # place holds 0 and is not called)
    "ref_default_in_the_entry": (7, REF_STUBS + REF_PAIR + "Table:\n    @: add @Pair\\sum\n    return: int\n    run:\n        return: 7\n"),
    "ref_default_address": (82, REF_STUBS + "probe:\n    return: int\n    run:\n        @lmx: arena 0\n        sys\\bindNatives(arena)\n        return: Table\\run()\n" + REF_PAIR
                            + "Table:\n    @S: add @Pair\\sum\n    @S: take @Pair\\difference\n    return: int\n    run:\n        int: x add(5 3)\n        int: y take(5 3)\n        return: x * 10 + y\n"),
    "ref_assignment_and_actual": (82, REF_STUBS + REF_PAIR.replace("Shape:\n    int: a\n    int: b", "Shape:\n    int: left\n    int: right") + r"""probe:
    return: int
    run:
        @lmx: arena 0
        sys\bindNatives(arena)
        @S: chosen @Pair\sum
        chosen := @Pair\difference
        return: Use\run(@Pair\sum) * 10 + chosen(5 3)
Use:
    @S: target
    return: int
    run:
        return: target(5 3)
"""),
    "ref_bare_method": (2, REF_STUBS + REF_PAIR + r"""    invoke:
        @S: chosen @difference
        return: chosen(a b)
probe:
    return: int
    run:
        @lmx: arena 0
        sys\bindNatives(arena)
        return: Pair\invoke(5 3)
"""),
}


def main(argv):
    out = pathlib.Path(argv[0])
    parts = []
    for name, (expected, source) in PROBES.items():
        parts.append(f"== {name} {expected} {len(source.encode('utf-8'))}\n".encode("utf-8"))
        parts.append(source.encode("utf-8"))
    out.write_bytes(b"".join(parts))
    print(len(PROBES), "probes")


if __name__ == "__main__":
    main(sys.argv[1:])
