"""The places cells again, with the templates of the book (haiku, 23 December 2026, after the remarks of Opus):
Field and Path write a field of a Structure that is written in DATA and is the place itself (no `h :Holder` local:
its head alone declares no variable of TYPE Model, LMX_semantics :461, :408); a field gets an initial value, since a
place without one is not made writable by a path (17.3.2). Ptr goes through `p :@Holder @Holder`. InFrame takes the
input of a method from the active frame of its own group (the template of tests/left_out_from_frame.lm2). The kinds
Int, Dbl, Ptr and Arr; Str waits for the form of the Structure value (the tree of the Coder).
Writes programs/Q<Kind><Place>.lm2 and cells.tsv. Run with python -B places2_gen.py."""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PD = os.path.join(HERE, "programs")

KIND = {
    # type of the value, its literal, the initial value of a field, the expected value of the read back
    "Int": {"type": "int", "value": "300", "init": "1", "expect": "300", "expect_type": "int", "read": ""},
    "Dbl": {"type": "double", "value": "2.75", "init": "1.0", "expect": "2.75", "expect_type": "double", "read": ""},
    "Ptr": {"type": "@int", "value": None, "init": "0", "expect": "5", "expect_type": "int", "read": "@"},
    "Arr": {"type": "[2]int", "value": "[1 2]", "init": "[0 0]", "expect": "2", "expect_type": "int", "read": "[1]"},
}
PLACES = ["Field", "Path", "Ptr", "InFrame"]


def lines_for(kind, place, n):
    k = KIND[kind]
    head = ['include: "<stddef.h>"']
    body = []
    if place == "Field":
        head += ["Holder:", "    f :%s %s" % (k["type"], k["init"])]
        target = "Holder\\f"
    elif place == "Path":
        head += ["Outer:", "    Inner:", "        f :%s %s" % (k["type"], k["init"])]
        target = "Outer\\Inner\\f"
    elif place == "Ptr":
        head += ["Holder:", "    f :%s %s" % (k["type"], k["init"])]
        target = None
    else:
        if kind == "Ptr":
            head += ["Take:", "    a :@int", "    return: @int", "    calc:", "        return: a",
                     "    deliver:", "        w :int 5", "        a := @w", "        return: calc()"]
        else:
            head += ["Take:", "    a :%s" % k["type"], "    return: %s" % k["type"], "    calc:", "        return: a",
                     "    deliver:", "        a := %s" % k["value"], "        return: calc()"]
        target = None
    cell = 'Platform\\text_code\\line("cell", %d)' % n
    run = ["        " + cell]
    if kind == "Ptr":
        run += ["        v :int 5", "        x :@int @v"]
    elif kind != "Ptr" and place != "InFrame":
        run += ["        x :%s %s" % (k["type"], k["value"])]
    if place == "Ptr":
        run += ["        p :@Holder @Holder", "        p\\f := x"]
        readback = "p\\f"
    elif place == "InFrame":
        if kind == "Ptr":
            run += ["        r :@int Take\\deliver()"]
            readback = "r@"
        else:
            run += ["        r :%s Take\\deliver()" % k["type"]]
            readback = "r[1]" if kind == "Arr" else "r"
    else:
        run += ["        %s := x" % target]
        readback = target + ("[1]" if kind == "Arr" else "")
    if kind == "Ptr" and place != "InFrame":
        # a pointer place is read back as the pointer it holds
        run += ["        if: %s != x" % readback, "            " + 'Platform\\text_code\\line("differs", %d)' % n, "        return: 0"]
    else:
        run += ["        e :%s %s" % (k["expect_type"], k["expect"])]
        run += ["        if: %s != e" % readback, "            " + 'Platform\\text_code\\line("differs", %d)' % n, "        return: 0"]
    name = "Q%s%s" % (kind, place)
    lines = head + [name + ":", "    import: @layout", "    return: int", "    run:"] + run + ["end: " + name, ""]
    return name, "\n".join(lines)


def main():
    os.makedirs(PD, exist_ok=True)
    rows = []
    n = 0
    for kind in KIND:
        for place in PLACES:
            n += 1
            name, text = lines_for(kind, place, n)
            io.open(os.path.join(PD, name + ".lm2"), "w", encoding="utf-8", newline="\n").write(text)
            rows.append((name, kind, place))
    with io.open(os.path.join(HERE, "cells.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("program\tkind\tplace\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print("programs written:", len(rows))


if __name__ == "__main__":
    main()
