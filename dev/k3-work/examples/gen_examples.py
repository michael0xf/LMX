#!/usr/bin/env python3
# dev/k3-work/examples/gen_examples.py (examples, 23 December 2026): one program a row for the author's examples.
# The example's lines are taken from the two books as they stand, never retyped: {e} is block N as it is, {e|k} the same
# block moved k levels of four spaces to the right (where the book's lines are CODE or DATA of the check).
# Blocks are numbered as tests/doc_examples.lm2 reads them: the ```lmx blocks of LMX_grammar.en.md, then of LMX_semantics.en.md.
# usage (from the repository root): python3 -I dev/k3-work/examples/gen_examples.py
import pathlib
import re

root = pathlib.Path(__file__).resolve().parents[3]
here = pathlib.Path(__file__).resolve().parent
blocks = []
for page in ("html/LMX_grammar.en.md", "html/LMX_semantics.en.md"):
    lines = (root / page).read_text(encoding="utf-8").split("\n")
    at = 0
    while at < len(lines):
        if lines[at].rstrip("\r") == "```lmx":
            end = at + 1
            while not lines[end].startswith("```"):
                end += 1
            blocks.append((page.split("/")[1], at + 2, [line.rstrip("\r") for line in lines[at + 1:end]]))
            at = end
        at += 1
assert len(blocks) == 126, len(blocks)


def block(number, depth=0):
    body = blocks[number - 1][2]
    while body and not body[-1].strip():
        body = body[:-1]
    return "\n".join(("    " * depth + line) if line.strip() else "" for line in body)


def program(name, numbers, text):
    """text: the program; {e94} is block 93, {e94|2} the same two levels deeper; CHECK(got, want, label) one cell"""
    def put(found):
        return block(int(found.group(1)), int(found.group(2) or 0))

    def cell(found):
        pad, got, want, label = found.group(1), found.group(2), found.group(3), found.group(4)
        return (f"{pad}if: {got} != {want}\n"
                f"{pad}    Platform\\text_code\\line(\"{label}\" (cast: (int) ({got})))\n"
                f"{pad}    differs := 1")

    out = re.sub(r"^( *)CHECK\[(.*?)\]\[(.*?)\]\[(.*?)\]$", cell, text, flags=re.M)
    # the place of a block is written at column 0: its own indent is given by the depth
    out = re.sub(r"\{e(\d+)(?:\|(\d+))?\}", put, out)
    head = [f"# {name}: " + "; ".join(f"example {n} ({blocks[n - 1][0]}:{blocks[n - 1][1]})" for n in numbers)]
    path = here / "programs" / f"{name}.lm2"
    path.parent.mkdir(exist_ok=True)
    path.write_text('include: "<stddef.h>"\n\n' + "\n".join(head) + "\n" + out, encoding="utf-8")


def check(name, body, data=""):
    """the class that calls the example and compares; body is the CODE of run, at two levels"""
    return (f"{name.upper()}:\n    import: @layout\n{data}    return: int\n    run:\n        differs :int 0\n"
            f"{body}        return: differs\n")


# ---- the first portion: examples for which the book names a value or an outcome

program("e065", [65], "{e65}\n" + check("e065", "        got :int Holder\\anon()\nCHECK_"
        ).replace("CHECK_", "        CHECK[got][4][e065 anon, book 4]\n"))

program("e067", [67], "{e67}\n" + check("e067",
        "        CHECK[Object\\int\\count][1][e067 Object-int-count, book 1]\n"
        "        CHECK[Object\\int\\limit][12][e067 Object-int-limit, book 12]\n"
        "        got :int Object\\remaining()\n"
        "        CHECK[got][11][e067 remaining, limit minus count]\n"))

program("e076", [76], check("e076",
        "{e76|2}\n"
        "        CHECK[normal][14][e076 normal, book 14]\n"
        "        CHECK[sequential][20][e076 linear, book 20]\n"))

program("e079", [79], "{e79}\n" + check("e079",
        "        first :int Model\\read(5,8)\n"
        "        CHECK[first][8][e079 read by position, book 8]\n"
        "        second :int Model\\read((0)x := 5, (1)x := 8)\n"
        "        CHECK[second][8][e079 read by named positions, book 8]\n"))

program("e079_path", [79], "{e79}\n" + check("e079_path",
        "        CHECK[Model\\(1)int\\x][8][e079 path of the table, book 8]\n"))

program("e080", [80], check("e080",
        "{e80_calls}"
        "        CHECK[Counter\\steps][12][e080 steps, book 12]\n",
        data="{e80_data}\n").replace("{e80_data}", "\n".join(
            "    " + line if line.strip() else "" for line in block(80).split("\n")[:7])).replace("{e80_calls}", "".join(
                "        " + line + "\n" for line in block(80).split("\n")[7:] if line.strip())))

program("e085", [82, 85], "SumSignature :: (int: a b; return: int)\n\n{e85}\n\n" + check("e085",
        "        got :int sumPtr(a := 2, b := 3)\n"
        "        CHECK[got][5][e085 sumPtr, book 5]\n"))

program("e087", [87], "{e87}\n\n" + check("e087",
        "        byLabel :int chosen(text := \"x\", count := 3)\n"
        "        CHECK[byLabel][3][e087 chosen by public labels, book 3]\n"
        "        direct :int First\\select(s := \"x\", n := 3)\n"
        "        CHECK[direct][3][e087 direct by its own names, book 3]\n"))

program("e091", [92], "{e92}\n\n" + check("e091",
        "        a :int stream\\next()\n        b :int stream\\next()\n"
        "        c :int stream\\next()\n        d :int stream\\next()\n"
        "        CHECK[a][5][e091 first call, book 5]\n"
        "        CHECK[b][10][e091 second call, book 10]\n"
        "        CHECK[c][15][e091 third call, book 15]\n"
        "        CHECK[d][-1][e091 fourth call, book -1]\n"
        "        CHECK[stream\\reads][4][e091 reads, book 4]\n"))

program("e093", [94, 95], "{e94}\n\n" + check("e093",
        "        got :int {e95}\n"
        "        CHECK[got][4797][e093 CoordinateProbe, book 4797]\n"
        "        CHECK[Scrambled\\x][9][e093 Scrambled x after, book 9]\n"))

program("e096", [98], "{e98}\n\n" + check("e096",
        "        got :int LazyConditional\\run()\n"
        "        catch:\n"
        "            NotChosen:\n"
        "                differs := 1\n"
        "        CHECK[got][42][e096 lazy conditional, book 42]\n"))

program("e099", [101], "{e101}\n\n" + check("e099",
        "        a :int 0\n        b :int 0\n        c :int 0\n"
        "        (a b c) := ArrayCopyProbe\\run()\n"
        "        CHECK[a][8][e099 destination0, book 8]\n"
        "        CHECK[b][99][e099 source0, book 99]\n"
        "        CHECK[c][99][e099 reference0, book 99]\n"))

program("e100", [102], "{e102}\n\n" + check("e100",
        "        eight :int 8\n"
        "        half :@int Half\\half(right := @eight)\n"
        "        CHECK[half@][4][e100 half of 8, book 4]\n"))

program("e109", [111], check("e109",
        "{e111|2}\n"
        "        CHECK[selected][20][e109 occurrence 1, book 20]\n"
        "        zero :int S\\(0)field\n"
        "        CHECK[zero][10][e109 occurrence 0, book 10]\n"))

program("e110", [112], check("e110",
        "{e112|2}\n"
        "        CHECK[c][1][e110 c, book 1]\n"
        "        CHECK[b][2][e110 b, book 2]\n"
        "        CHECK[a][3][e110 a, book 3]\n"))

program("e111", [113], check("e111",
        "        A := B\n"
        "        CHECK[A\\x][7][e111 A x, book 7]\n"
        "        CHECK[A\\y][8][e111 A y, book 8]\n"
        "        CHECK[B\\x][7][e111 B x unchanged]\n"
        "        CHECK[B\\y][8][e111 B y unchanged]\n",
        data="\n".join("    " + line if line.strip() else "" for line in block(113).split("\n")[:6]) + "\n"))
assert block(113).split("\n")[6] == "A := B"

program("e113", [115], "{e115}\n\n" + check("e113",
        "        got :int SharingProbe\\run()\n"
        "        CHECK[got][2121][e113 SharingProbe, book 2121]\n"))

program("e117", [119], "{e119}\n\n" + check("e117",
        "        outer :int Example\\outer()\n"
        "        CHECK[outer][5][e117 outer, book 5]\n"
        "        seven :int Example\\change(7)\n"
        "        CHECK[seven][10][e117 change of 7, book 10]\n"
        "        zero :int Example\\change(0)\n"
        "        CHECK[zero][10][e117 change of 0, book 10]\n"
        "        CHECK[Example\\x][1][e117 graph x, book 1]\n"))

program("e118", [120], "{e120}\n\n" + check("e118",
        "        outer :int Example\\outer()\n"
        "        CHECK[outer][10][e118 outer, book 10]\n"
        "        CHECK[Example\\x][1][e118 graph x, book 1]\n"))

# 119 and 120: the value the book names is a local of the caller's run, so the check lines stand after the example's
# own last line of that run; no line of the example is changed.
lines = block(121).split("\n")
assert lines[3].strip() == "Callee\\work()"
program("e119", [121], "\n".join(lines[:4]) + "\n"
        "        if: x != 5\n            Platform\\text_code\\line(\"e119 caller x, book 5\" x)\n"
        "            Seen\\differs := 1\n" + "\n".join(lines[4:]) + "\n\nSeen:\n    differs :int 0\n\n"
        + check("e119", "        Caller\\run()\n        differs := Seen\\differs\n"))

lines = block(122).split("\n")
assert lines[-1].strip() == "Context\\Worker\\work()"
program("e120", [122], "\n".join(lines) + "\n"
        "        if: x != 9\n            Platform\\text_code\\line(\"e120 caller x, book 9\" x)\n"
        "            Seen\\differs := 1\n\nSeen:\n    differs :int 0\n\n"
        + check("e120", "        Caller\\run()\n        differs := Seen\\differs\n"))

program("e121", [123], "{e123}\n\n" + check("e121",
        "        got :int Run\\run()\n"
        "        CHECK[got][31][e121 Run, book 31]\n"))

program("e123", [125], "E123:\n    import: @layout\n{e125|1}\n    return: int\n    run:\n        differs :int 0\n"
        "        Main()\n"
        "        CHECK[E123\\seen][9][e123 seen after Main, book 9]\n"
        "        CHECK[E123\\x][5][e123 graph x, book 5]\n"
        "        C(x := 12)\n"
        "        CHECK[E123\\seen][12][e123 seen after C with 12, book 12]\n"
        "        return: differs\n")

program("e124", [126], "{e126}\n\n" + check("e124",
        "        a :int F\\f(7)\n        CHECK[a][7][e124 f of 7, book 7]\n"
        "        b :int F\\f(a := 7)\n        CHECK[b][7][e124 f of a 7, book 7]\n"
        "        c :int F\\f(0)\n        CHECK[c][0][e124 f of 0, book 0]\n"
        "        d :int G\\g(7)\n        CHECK[d][7][e124 g of 7, book 7]\n"))

# parts of examples that are refused whole: the part that translates is run, so that a refusal of one form does not hide
# the values of the rest. A name beginning with p_ is such a part; what it leaves out is in its first comment.
def part(name, source, label, drop=(), swap=()):
    text = (here / "programs" / f"{source}.lm2").read_text(encoding="utf-8")
    for old in drop:
        assert old in text, (name, old)
        text = text.replace(old, "", 1)
    for old, new in swap:
        assert old in text, (name, old)
        text = text.replace(old, new)
    text = text.replace(source.upper(), name.upper()).replace(f"# {source}:", f"# {name} (part: {label}):")
    (here / "programs" / f"{name}.lm2").write_text(text, encoding="utf-8")


def drop_cells(name, *labels):
    path = here / "programs" / f"{name}.lm2"
    text = path.read_text(encoding="utf-8")
    for label in labels:
        text, done = re.subn(r'        if: [^\n]*\n            Platform\\text_code\\line\("' + re.escape(label)
                             + r'"[^\n]*\n            differs := 1\n', "", text)
        assert done == 1, (name, label)
    path.write_text(text, encoding="utf-8")


part("p_e067_remaining", "e067", "the two cells by the path Object\\int are not compared")
drop_cells("p_e067_remaining", "e067 Object-int-count, book 1", "e067 Object-int-limit, book 12")
part("p_e076_normal", "e076", "the example's line without `, sequential := linear(...)`",
     swap=((", sequential := linear(2 + 3 * 4)", ""),))
drop_cells("p_e076_normal", "e076 linear, book 20")
# 080 with Counter and Step at the root of the file, as the example writes them, and without its `call(...)` line
text = (here / "programs" / "e080.lm2").read_text(encoding="utf-8")
head, rest = text.split("    Counter:\n", 1)
data, tail = ("    Counter:\n" + rest).split("    return: int\n    run:\n", 1)
data = "\n".join(line[4:] if line.strip() else line for line in data.split("\n"))
(here / "programs" / "p_e080_nocall.lm2").write_text(
    (head.replace("E080:\n    import: @layout\n", "") + data + "P_E080_NOCALL:\n    import: @layout\n    return: int\n    run:\n"
     + tail).replace("        call(@(Step\\add))\n", "").replace("!= 12", "!= 7").replace("e080 steps, book 12", "e080 two calls, 5 and 2")
    .replace("# e080:", "# p_e080_nocall (part: without the `call(...)` line; steps is then 7):"), encoding="utf-8")
part("p_e124_f", "e124", "the block without G", drop=(block(126)[block(126).index("G:"):] + "\n\n", "        d :int G\\g(7)\n"))
drop_cells("p_e124_f", "e124 g of 7, book 7")

# 099 read inside the example's own run, so that the group result is not taken by a form of the check's own
lines = block(101).split("\n")
assert lines[-1].strip().startswith("return: (")
program("p_e099_inside", [101], "\n".join(lines[:-1]) + "\n"
        "        if: destination[0] != 8 || source[0] != 99 || reference[0] != 99\n"
        "            Platform\\text\\line(\"e099 elements, book 8 99 99\")\n"
        "            Seen\\differs := 1\n" + lines[-1] + "\n\nSeen:\n    differs :int 0\n\n"
        + check("p_e099_inside", "        ArrayCopyProbe\\run()\n        differs := Seen\\differs\n"))
part("p_e099_nothrows", "p_e099_inside", "without the example's `throws:` line", drop=(
    "        throws: copy(@`:=`\\throws) ReceiverIndex\n",))
part("p_e099_elements", "p_e099_nothrows", "without the example's `throws:`, `return: @` and `return: (...)` lines", drop=(
    "    return: @\n", "        return: (destination[0] source[0] reference[0])\n"))
# 109 alone: the example's lines in run and nothing of the check beside them
program("p_e109_alone", [111], "P_E109_ALONE:\n    return: int\n    run:\n{e111|2}\n        return: 0\n")
part("p_e079_position", "e079", "without the call by named positions", drop=("        second :int Model\\read((0)x := 5, (1)x := 8)\n",))
drop_cells("p_e079_position", "e079 read by named positions, book 8")

# the refusals the book names: each of these is expected to be refused at translation
program("r079_body", [79], "{e79}\n".replace("{e79}", "{e79}").replace("x\n", "x\n") + check("r079_body",
        "        got :int Model\\read(x := 5)\n        differs := got - got\n"))
program("r124_f", [126], "{e126}\n\n" + check("r124_f", "        got :int F\\f()\n        differs := got - got\n"))
program("r124_g", [126], "{e126}\n\n" + check("r124_g", "        got :int G\\g()\n        differs := got - got\n"))
program("r124_again", [126], "{e126}\n\n" + check("r124_again",
        "        a :int F\\f(7)\n        b :int F\\f()\n        differs := a - 7 + b - b\n"))
# 7.2.1: by S:272 ("there is no intermediate int field") the path of the second x is Model\(1)x, not Model\(1)int\x
program("p_e079_path", [79], "{e79}\n" + check("p_e079_path",
        "        CHECK[Model\\(1)x][8][e079 second x, 8 by S:272]\n"))


def data(number):
    """a block as DATA of the check's class: one level deeper"""
    return block(number, 1) + "\n"


# ---- the second portion: LMX_semantics.en.md, blocks 64-90
program("e064", [64], check("e064", "{e64|2}\n"
        "        CHECK[x][1.5][e064 x, book 1.5]\n"
        "        CHECK[margin[0]][1.5][e064 margin 0]\n"
        "        CHECK[margin[2]][3.5][e064 margin 2]\n"))
program("e066", [66], "Object:\n{e66|1}\n\n" + check("e066",
        "        CHECK[Object\\count][1][e066 count, book 1]\n"
        "        CHECK[Object\\limit][12][e066 limit, book 12]\n"))
program("e068", [68], check("e068", "{e68|2}\n" "        CHECK[c][1][e068 c, book 1]\n"))
program("e069", [69], "{e69}\n\n" + check("e069",
        "        got :int Identity\\identity(5)\n        CHECK[got][5][e069 identity of 5]\n"))
program("e070", [70], "{e70}\n\n" + check("e070",
        "        got :int Arithmetic\\calculate(2, 3, 4)\n        CHECK[got][10][e070 2 times 3 plus 4]\n"))
program("e071", [71], "{e71}\n\n" + check("e071",
        "        got :double LikeSample\\identity(0.0, 2.5)\n        CHECK[got][2.5][e071 identity of 2.5]\n"))
program("e072", [72], "{e72}\n\n" + check("e072",
        "        CHECK[Holder\\model\\a][1][e072 Holder model a]\n"))
program("e073", [73], "{e73}\n\n" + check("e073", "        Context\\Batch()\n"))
program("e074", [74], "{e74}\n\n" + check("e074",
        "        got :int operators\\acceleration(8, 3)\n        CHECK[got][16][e074 left 8 times 2]\n"))
program("e075", [75], "{e75}\n\n" + check("e075", "        differs := 0\n"))
program("r075_use", [75], "{e75}\n\n" + check("r075_use",
        "        got :int 1 + 2 + S1 S2 + 4\n        differs := got - got\n"))
program("e077", [77], "{e77}\n\n" + check("e077", "        FlatDepth\\run()\n"))
program("e078", [78], "{e78}\n\n" + check("e078", "        MatrixPowerValues\\run()\n"))
program("r081", [81], "{e81}\n\n" + check("r081", "        got :int D\\Call()\n        differs := got - got\n"))
program("p_e081_alone", [81], "{e81}\n\n" + check("p_e081_alone", "        differs := 0\n"))
lines = block(81).split("\n")
assert lines[2].strip() == "const:" and lines[3].strip() == "Inner(return: 7)"
program("p_e081_noconst", [81], "\n".join(lines[:2] + [lines[3][4:]] + lines[4:]) + "\n\n" + check("p_e081_noconst",
        "        got :int D\\Call()\n        CHECK[got][7][e081 without const, book 7]\n"))
for number in (82, 83, 84, 88):
    name = f"e{number:03d}"
    program(name, [number], "{e%d}\n\n" % number + check(name, "        differs := 0\n"))
program("e086", [86], "{e86}\n\n" + check("e086", "        differs := 0\n"))
program("e089", [89], "{e89}\n\n" + check("e089",
        "        got :int numbers\\demo()\n"
        "        CHECK[got][12][e089 demo, book 12]\n"
        "        CHECK[numbers\\position][3][e089 final position, book 3]\n"))
lines = block(89).split("\n")
at = next(k for k, line in enumerate(lines) if line.strip().startswith("cycles\\iterate:"))
assert [line.strip() for line in lines[at + 1:at + 3]] == ["item *= 2", "total += item"]
program("e090", [89, 90], "\n".join(lines[:at]) + "\n{e90|2}\n" + "\n".join(lines[at + 3:]) + "\n\n" + check("e090",
        "        got :int numbers\\demo()\n"
        "        CHECK[got][12][e090 demo by named actuals, book 12]\n"
        "        CHECK[numbers\\position][3][e090 final position, book 3]\n"))

# 7.7.1 with the single-expression body of block 91 (added by the book): demo returns 6, the sum of 1, 2 and 3 (the book's own words)
lines7 = block(89).split("\n")
at7 = next(k for k, line in enumerate(lines7) if line.strip().startswith("cycles\\iterate:"))
assert [line.strip() for line in lines7[at7 + 1:at7 + 3]] == ["item *= 2", "total += item"]
program("e091_iterate", [89, 91], "\n".join(lines7[:at7]) + "\n{e91|2}\n" + "\n".join(lines7[at7 + 3:]) + "\n\n" + check("e091_iterate",
        "        got :int numbers\\demo()\n"
        "        CHECK[got][6][e091_iterate demo, book 6]\n"
        "        CHECK[numbers\\position][3][e091_iterate final position, book 3]\n"))

# 072: the example alone; e072 adds a read of Holder\\model\\a from the check, and the C of that read does not compile
program("p_e072_alone", [72], "{e72}\n\n" + check("p_e072_alone", "        differs := 0\n"))

# ---- the third portion: the rest of LMX_semantics.en.md (92-122)
# 092 is the inside of a method: the names it uses (reserve_query, arena, item, result) are given here
program("e092", [93], "Item:\n    length :size_t 5\n\nreserve_query:\n    arena :int\n    item :@Item\n    return: @size_t\n"
        "    find:\n        return: 0\n\nHolder:\n    return: int\n    m:\n        arena :int 0\n        item :@Item @Item\n        cell :size_t 0\n"
        "        result :@size_t @cell\n{e93|2}\n\n" + check("e092",
        "        code :int Holder\\m()\n        CHECK[code][0][e092 return, book 0]\n"))
# the value the book names for 092 is read before the example's own last line
text = (here / "programs" / "e092.lm2").read_text(encoding="utf-8")
assert block(93).split("\n")[-1] == "return: 0" and "place@\n        return: 0\n" in text
text = text.replace("place@\n        return: 0\n", "place@\n        if: cell != 5\n            return: 1\n        return: 0\n", 1)
(here / "programs" / "p_e092_checked.lm2").write_text(text.replace("E092", "P_E092_CHECKED").replace("# e092:",
    "# p_e092_checked (the cell result points to is read before `return: 0`):"), encoding="utf-8")
program("e095", [96], "checkIncrement:\n    return: int\n    run:\n        return: 1\n\nHolder:\n    op :int 1\n{e96|1}\n\n"
        + check("e095", "        differs := 0\n"))
program("e097", [99], "{e99}\n\n" + check("e097", "        differs := 0\n"))
lines = block(100).split("\n")
assert lines[-1].strip() == "observed :int badValue"
text = block(100)
assert "Hello:\n    run:\n" in text
text = text.replace("Hello:\n    run:\n", "Hello:\n    return: int\n    run:\n", 1) + "\n        return: first * 10 + second"
program("e098", [100], text + "\n\n" + check("e098",
        "        got :int Hello\\run()\n        CHECK[got][12][e098 each handler once, first 1 second 2]\n"))
lines = block(103).split("\n")
assert len(lines) == 5
program("e101", [103], "A:\n    return: int\n    m:\n        " + lines[0] + "\n        return: values[1][0]\n"
        "B:\n    return: int\n    m:\n        " + lines[1] + "\n        return: values[3]\n"
        "C:\n    return: int\n    m:\n        " + lines[2] + "\n        return: values[3]\n"
        "D:\n    return: int\n    m:\n        " + lines[3] + "\n        " + lines[4] + "\n        return: values[1][0]\n\n"
        + check("e101", "".join(f"        {v} :int {n}\\m()\n        CHECK[{v}][4][e101 {n} fourth element, 4]\n"
                                for v, n in (("a", "A"), ("b", "B"), ("c", "C"), ("d", "D")))))
program("e102", [104], "myStruct:\n    a :int 1\ntemplates:\n    b :int 2\n\nHolder:\n    return: int\n    m:\n{e104|2}\n"
        "        return: 0\n\n" + check("e102", "        Holder\\m()\n"))
program("e103", [105], check("e103", "{e105|2}\n        CHECK[shortType != longerType][0][e103 one description, book]\n"))
program("e104", [106], check("e104", "{e106|2}\n"))
program("e105", [58, 107], "{e58}\n\n" + check("e105",
        "        got :int light\\(choose(type(pixel)))\\white()\n        CHECK[got][255][e105 int branch, 255]\n"))
program("e106", [108], 'include: "<math.h>"\n\n{e108}\n\n' + check("e106",
        "        got :double math\\case\\double\\sqrt(4.0)\n        CHECK[got][2.0][e106 sqrt of 4]\n"))
program("r106_short", [108], 'include: "<math.h>"\n\n{e108}\n\n' + check("r106_short",
        "        got :double math\\double\\sqrt(4.0)\n        differs := (cast: (int) (got - got))\n"))
lines = block(109).split("\n")
assert len(lines) == 3 and lines[1].startswith("math") and lines[2].startswith("math")
program("e107", [108, 109], 'include: "<math.h>"\n\n{e108}\n\n' + check("e107",
        "        x :double 4.0\n        " + lines[0] + "\n        a :double " + lines[1] + "\n        b :double " + lines[2] + "\n"
        "        CHECK[a][2.0][e107 through T]\n        CHECK[b][2.0][e107 through type of x]\n"))
program("e112", [114], "{e114}\n\n" + check("e112",
        "        CHECK[Copied\\x][5][e112 copied x, 5]\n        CHECK[Copied\\y][8][e112 copied y, 8]\n"))
program("e114", [114, 116], "{e114}\n{e116}\n\n" + check("e114",
        "        CHECK[Combined\\x][5][e114 x of the model, 5]\n        CHECK[Combined\\y][9][e114 y replaced, 9]\n"))
program("e115", [117], "{e117}\n    return: int\n    get:\n        return: limit + Settings\\width + Tool\\value\n\n"
        + check("e115", "        got :int Use\\get()\n        CHECK[got][15][e115 limit width value, 10 2 3]\n"))
program("p_e101_alone", [103], "A:\n    return: int\n    m:\n        " + block(103).split("\n")[0] + "\n        return: 0\n\n"
        + check("p_e101_alone", "        A\\m()\n"))
program("p_e106_alone", [108], "{e108}\n\n" + check("p_e106_alone", "        differs := 0\n"))
program("p_e112_alone", [114], "{e114}\n\n" + check("p_e112_alone", "        differs := 0\n"))
program("p_e115_alone", [117], "{e117}\n\n" + check("p_e115_alone", "        differs := 0\n"))
program("e116", [118], "{e118}\n\n" + check("e116", "        differs := 0\n"))
program("r122", [124], "{e124}\n\n" + check("r122", "        Worker\\work()\n"))
# :3644 "`missing :int 9` permits the use and leaves outer x at 5": written in Worker's DATA
lines = block(124).split("\n")
program("p_e122_given", [124], "\n".join(lines[:1]) + "\n    missing :int 9\n" + "\n".join(lines[1:]) + "\n\n"
        + check("p_e122_given", "        Worker\\work()\n"))

# ---- the grammar book, blocks 1-63: programs only where the book gives a value or an outcome
def text_cell(var, want, size, label):
    """one string value against the bytes the book names (the terminating zero compared too)"""
    return (f"        if: Memory\\left_right_count\\compare({var} \"{want}\" {size}U) != 0\n"
            f"            Platform\\text\\line(\"{label}\")\n"
            f"            differs := 1\n")


def texts(name, numbers, literals):
    """literals: (literal source copied from the block, expected C spelling, expected bytes without the zero, label).
    A literal of several lines keeps its own lines; only its first line stands after the declaration."""
    body = ""
    for k, (literal, want, size, label) in enumerate(literals):
        body += f"        s{k} :@char {literal}\n" + text_cell(f"s{k}", want, size + 1, label)
    program(name, numbers, check(name, body))


program("g001", [1], "Item:\n    length :size_t 5\n\nreserve_query:\n    arena :int\n    item :@Item\n    return: @size_t\n"
        "    find:\n        return: 0\n\nHolder:\n    result :@size_t 0\n    return: int\n    m:\n"
        "        arena :int 0\n        item :@Item @Item\n{e1|2}\n\n" + check("g001",
        "        code :int Holder\\m()\n        CHECK[code][0][g001 return, book 0]\n"))
numbers = block(7).split()
assert len(numbers) == 17, numbers
kinds = ["int", "int", "int", "int", "size_t", "size_t", "long", "size_t",
         "double", "double", "double", "double", "double", "float", "ldouble", "double", "double"]
values = ["0", "123", "83", "123", "123", "123", "123", "255", "1.0", "0.5", "1.0", "1000000000.0", "0.00125", "1.0", "1.0",
          "6.0", "0.0625"]
body = ""
for k, (spelling, kind, value) in enumerate(zip(numbers, kinds, values)):
    body += f"        v{k} :{kind} {spelling}\n        CHECK[v{k}][{value}][g007 {spelling}, C gives {value}]\n"
program("g007", [7], check("g007", body))
lines = block(8).split("\n")
texts("g008", [8], [
    (lines[0], "hello", 5, "g008 hello"),
    (lines[1], "line one\\nline two", 17, "g008 line break escape"),
    (lines[2], "quote: \\\" and backslash: \\\\", 25, "g008 quote and backslash"),
    (lines[3], "octal A: A; hex A: A; lambda: \\316\\273", 32, "g008 octal hex u03BB"),
    (lines[4], "grinning face: \\360\\237\\230\\200", 19, "g008 U0001F600")])
program("p_g008_char", [8], check("p_g008_char", "        c :char " + lines[6] + "\n        CHECK[c][97][g008 character a, C 97]\n"))
texts("g009", [9], [(block(9), "physicalline break", 18, "g009 spliced")])
texts("g011", [11], [(block(11)[len("text: "):], "hello", 5, "g011 book: hello")])
lines = block(12).split("\n")
texts("g012", [12], [(lines[0][len("text: "):], "a\\\"\\\"\\\"\\\"b", 6, "g012 four double quotes"),
                     (lines[1][len("text: "):], "a''''b", 6, "g012 four single quotes")])
lines = block(13).split("\n")
texts("g013", [13], [(lines[0], "''''text", 8, "g013 starts with single quotes"),
                     (lines[1], "text\\\"\\\"", 6, "g013 ends with double quotes")])
texts("g014", [14], [(block(14)[len("text: "):], "line one\\nline two # not a comment\\nline three: not a Frame", 57,
                      "g014 three lines")])
# block text: fences at column zero inside the brackets of the declaration's value
texts("g015", [15], [("\n" + block(15), "line one\\nline two", 17, "g015 two lines")])
texts("g016", [16], [("\n" + block(16), "===\\n====", 8, "g016 book: the lines === and ====")])
program("g023", [23], "{e23}\n\n" + check("g023",
        "        CHECK[Point\\int\\x][4][g023 x]\n        CHECK[Point\\int\\y][5][g023 y]\n"))
program("g024", [24], "{e24}\n\n" + check("g024",
        "        CHECK[Point\\x][4][g024 x]\n        CHECK[Point\\y][5][g024 y]\n"))
program("g030", [30], "{e30}\n\n" + check("g030",
        "        CHECK[D\\y][2][g030 y beside end]\n        CHECK[D\\Point\\Inner\\x][4][g030 Inner x]\n"))
program("g031", [31], "{e31}\n\n" + check("g031",
        "        got :int SquareData\\square(3)\n        CHECK[got][9][g031 square of 3]\n"))
program("g032", [32], "{e32}\n\n" + check("g032",
        "        CHECK[Root\\Child\\Leaf\\value][1][g032 first root]\n        CHECK[Next\\value][2][g032 second root]\n"))
program("g034", [34], "{e34}\n\n" + check("g034", "        differs := 0\n"))
program("g042", [42], "{e42}\n\n" + check("g042",
        "        got :int Example\\run()\n        CHECK[got][420][g042 operator form, book 420]\n"))
program("p_g042_call", [42], "{e42}\n\n" + check("p_g042_call",
        "        got :int Percent\\addPercent(200 5)\n        CHECK[got][210][g042 ordinary call, book 210]\n"))
program("g043", [43], "{e43}\n\n" + check("g043",
        "        got :int Calculation\\run()\n        CHECK[got][85][g043 book 85]\n"))
program("g044", [44], check("g044", "{e44|2}\n        CHECK[value][5][g044 value]\n        CHECK[p@][5][g044 through p]\n"))
program("g047", [47], "Model:\n    a :int 1\n\n" + check("g047",
        "{e47|2}\n        CHECK[values[2]][3][g047 values 2]\n        CHECK[length(values)][3][g047 length]\n"))
program("g049", [49], check("g049",
        "{e49|2}\n        row :int matrix[1][0]\n        CHECK[row][4][g049 row 1]\n"
        "        last :int fixed[1][4]\n        CHECK[last][5][g049 fixed]\n"))
program("p_g044_value", [44], check("p_g044_value", "\n".join("        " + line for line in block(44).split("\n")[:2])
        + "\n        CHECK[value][5][g044 value]\n        CHECK[p@][5][g044 through p]\n"))
program("p_g047_values", [47], check("p_g047_values", "        " + block(47).split("\n")[2] + "\n"
        "        third :int values[2]\n        CHECK[third][3][g047 values 2]\n"
        "        CHECK[length(values)][3][g047 length]\n"))
program("g060", [60], "{e60}\n\n" + check("g060", "        CHECK[Plain\\value][5][g060 Plain value]\n"))
program("g061", [61], 'include: "<math.h>"\n\n' + check("g061",
        "        got :double " + block(61).split("\n")[0] + "\n        CHECK[got][3.0][g061 sqrt of 9 through C]\n"))
lines = block(62).split("\n")
first = "\n".join(lines[0:4])[len("f("):-len(", '''c")]
second = "\n".join(lines[3:7])[lines[3].index("'''"):-len(", tail)")]
assert first.startswith('"""a') and first.endswith('"""') and second.startswith("'''c") and second.endswith("'''"), (first, second)
texts("g062", [62], [(first, "a\\n) # not syntax\\n\\\"\\\"\\\" stays data\\nb", 32, "g062 first literal"),
                     (second, "c\\n( # not syntax\\n''' stays data\\nd", 32, "g062 second literal")])
texts("g063", [63], [("\n" + "\n".join(block(63).split("\n")[1:-1]), "alpha\\n=== literal content\\nbeta", 30,
                      "g063 the fenced field")])

# The committed programs name a member of a package with a dot (ed72e339a: Platform.text_code, Memory.left_right_count).
# The generator builds the backslash form, which drop_cells and part read back while it runs, so this pass comes last.
for path in sorted((here / "programs").glob("*.lm2")):
    text = path.read_text(encoding="utf-8")
    dotted = re.sub(r"(Platform|Memory)\\([A-Za-z_][A-Za-z_0-9]*)", r"\1.\2", text)
    if dotted != text:
        path.write_text(dotted, encoding="utf-8")

print(len(list((here / "programs").glob("*.lm2"))), "programs")
