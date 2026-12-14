r"""The expected results of tests/lower.lm2 (stage 3, phase P5): a method lowered into the L1 text of its unit.

usage: python -I -B lower_samples.py OUT_FILE

A case is a source whose group `probe` holds the DATA places and the method `run`; Binding binds it, Expression groups and types it, and
Lower writes the unit: the declarations text (the include of the frames, the context record and the frame record of the owner of the DATA, a
field for each place) and the methods text (the function that gives the frame its defaults, then the group of the method: the parameters e
and f for its DATA, the result, and the method with the lines of its CODE). A case whose name starts with text_ has its texts compared and is not printed: a form the printers of P2 do not print yet (the request to Haiku named in the case).
A case whose name starts with refuse_ expects the refusal of the lowering: the rule is the text where the declarations
are, and the methods text is empty. The expectations are written by hand from the rules of design/stage-3-translator/P5-LOWERING.md and the
printers of P2 (P2-C-BODIES 7l, 7m, 7n), never taken from a run. OUT_FILE is tests/lower-reference.txt: for each case a line
`== name source-bytes declarations-bytes methods-bytes`, then the source, the declarations and the methods.
"""
import pathlib
import sys


def spelled(places):
    """the names the C writes the places of a DATA with: a name the DATA keeps once keeps its name; a name it keeps more than once
    carries the number of its occurrence after it, from zero (K50: the C of the record and of every access agree)"""
    totals = {}
    for _, label, _ in places:
        totals[label] = totals.get(label, 0) + 1
    seen = {}
    names = []
    for _, label, _ in places:
        if totals[label] > 1:
            names.append(f"{label}_{seen.get(label, 0)}")
        else:
            names.append(label)
        seen[label] = seen.get(label, 0) + 1
    return names


def case(places, result, code, body, name=None):
    """places: (type, name, value) of the DATA in order; result: the TYPE of return: or None; code: the lines of the method run; body: the
    lines of the method run in the L1 text, at the indent of a method in a group"""
    lines = ["probe:"]
    for kind, label, value in places:
        lines.append(f"    {kind}: {label} {value}".rstrip())
    if result:
        lines.append(f"    return: {result}")
    lines.append("    run:")
    lines += ["        " + line for line in code]
    source = "\n".join(lines) + "\n"
    declarations = 'include: "<string.h>"\nstruct: Ctx\n    @@: cells 0\n'
    methods = ""
    if places:
        names = spelled(places)
        declarations += "struct: Frame_1\n" + "".join(f"    {kind}: {name} 0\n" for (kind, _, _), name in zip(places, names))
        # the function that gives the frame its defaults: zero bytes, then the literal each place was written with
        methods += "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        methods += "".join(f"        f\\{name} := {value},\n" for name, (_, _, value) in zip(names, places) if value)
    methods += "probe:\n    @Ctx: e\n"
    if places:
        methods += "    @Frame_1: f\n"
    if result:
        methods += f"    return: {result}\n"
    methods += "    run:\n" + "".join("        " + line + "\n" for line in body)
    return (source, declarations, methods)


def whole(source, declarations, methods):
    """a case written out in full: the source of the groups, and the two texts of the unit expected"""
    return (source, 'include: "<string.h>"\nstruct: Ctx\n    @@: cells 0\n' + declarations, methods)


# the lines that take the frame of the group number n (from 1) for call number k: the cell of the context, or a new frame with its defaults
def frame_lines(n, k, indent):
    pad = " " * indent
    deeper = " " * (indent + 4)
    return (f"{pad}@Frame_{n}: lm_f{k} e\\cells[{n - 1}]\n"
            f"{pad}int: lm_m{k} 0\n"
            f"{pad}if: lm_f{k} = 0\n"
            f"{deeper}init_Frame_{n}\\init(@lm_local_{n})\n"
            f"{deeper}lm_f{k} := @lm_local_{n},\n"
            f"{deeper}e\\cells[{n - 1}] := lm_f{k},\n"
            f"{deeper}lm_m{k} := 1,\n")


# the lines that give the cell back where call number k made the frame
def give_back(n, k, indent):
    return " " * indent + f"if: lm_m{k} != 0\n" + " " * (indent + 4) + f"e\\cells[{n - 1}] := 0,\n"


def refusal(places, result, code, rule):
    """a case whose method the lowering refuses: the first block after the source is the name of the rule, the second is empty; the name of the
    case starts with refuse_, which the check reads"""
    source = case(places, result, code, [])[0]
    return (source, rule, "")


A = ("int", "a", "1")
B = ("int", "b", "2")
C = ("int", "c", "3")
# the Structure D of the bracket contract, section 10: field six times, a and b once
FIELDS = (("int", "field", "10"), ("int", "a", "100"), ("int", "field", "20"), ("int", "field", "30"),
          ("int", "b", "200"), ("int", "field", "40"), ("int", "field", "50"), ("int", "field", "60"))

CASES = {
    # a place of the DATA is written as a step of the frame
    "return_place": case([A], "int", ["return: a"], ["return: f\\a"]),
    # an owner with no place has no frame, and the function takes the context alone
    "no_places": case([], "int", ["return: 7"], ["return: 7"]),
    # a method with no result: no line return in the DATA, and a statement that is an assignment to a place
    "void_method": case([A], None, ["a := 2"], ["f\\a := 2,"]),
    # a local with a literal for its value, and the return of it
    "local_literal": case([], "int", ["int: x 5", "return: x"], ["int: x 5", "return: x"]),
    # a local with an expression for its initializer, an assignment between locals, a place in both
    "local_expression": case([A, B], "int", ["int: x a + b", "x := x * 2", "return: x"], ["int: x f\\a + f\\b", "x := x * 2,", "return: x"]),
    # what the printers of P2 take as statements: a declaration with an expression, an assignment after a declaration, an assignment then a return
    "decl_expression_only": case([A, B], "int", ["int: x a + b", "return: x"], ["int: x f\\a + f\\b", "return: x"]),
    "assign_after_literal_decl": case([], "int", ["int: x 5", "x := 2", "return: x"], ["int: x 5", "x := 2,", "return: x"]),
    "assign_after_expression_decl": case([A], "int", ["int: x a + 1", "x := 2", "return: x"], ["int: x f\\a + 1", "x := 2,", "return: x"]),
    "assign_then_return": case([A], "int", ["a := 1", "return: a"], ["f\\a := 1,", "return: f\\a"]),
    # a call whose actuals are literals: the frame is taken before the actuals, each actual is a variable, the places are bound in the order of their
    # declaration, the method is called with the context and the frame, and the cell is given back where the call made the frame
    "call_pair": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    return: int\n    run:\n        return: pair\\sum(1 2)\n",
        "struct: Frame_1\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "pair:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        Frame_1: lm_local_1\n"
        + frame_lines(1, 1, 8)
        + "        int: lm_t1_0 1\n        int: lm_t1_1 2\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        int: lm_r1 pair\\sum(e, lm_f1)\n"
        + give_back(1, 1, 8)
        + "        return: lm_r1\n"),
    # the frame of the outer call is taken before its second actual, which is a call of the same group: it finds the cell held, binds its places in
    # the frame of the outer call and gives nothing back; the outer call binds its places after both actuals were evaluated
    "call_in_actual": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    return: int\n    run:\n        return: pair\\sum(1 pair\\sum(10 20))\n",
        "struct: Frame_1\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "pair:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        Frame_1: lm_local_1\n"
        + frame_lines(1, 1, 8)
        + frame_lines(1, 2, 8)
        + "        int: lm_t2_0 10\n        int: lm_t2_1 20\n"
        "        lm_f2\\a := lm_t2_0,\n        lm_f2\\b := lm_t2_1,\n"
        "        int: lm_r2 pair\\sum(e, lm_f2)\n"
        + give_back(1, 2, 8)
        + "        int: lm_t1_0 1\n        int: lm_t1_1 lm_r2\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        int: lm_r1 pair\\sum(e, lm_f1)\n"
        + give_back(1, 1, 8)
        + "        return: lm_r1\n"),
    # a place a call left in the frame is not given again: a call with no actual binds nothing, and a method with no place has no frame
    "call_no_actual": whole(
        "pure:\n    return: int\n    five:\n        return: 5\nprobe:\n    return: int\n    run:\n        return: pure\\five()\n",
        "",
        "pure:\n    @Ctx: e\n    return: int\n    five:\n        return: 5\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        int: lm_r1 pure\\five(e)\n"
        "        return: lm_r1\n"),
    # a statement that is a call gives its result away
    "call_statement": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    return: int\n    run:\n        pair\\sum(1 2)\n        return: 0\n",
        "struct: Frame_1\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "pair:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        Frame_1: lm_local_1\n"
        + frame_lines(1, 1, 8)
        + "        int: lm_t1_0 1\n        int: lm_t1_1 2\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        pair\\sum(e, lm_f1)\n"
        + give_back(1, 1, 8)
        + "        return: 0\n"),
    # a place a call reads, to the left of a later call, is kept first: the call may change it
    "call_after_read": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    int: x 7\n    return: int\n    run:\n        return: x + pair\\sum(1 2)\n",
        "struct: Frame_1\n    int: x 0\nstruct: Frame_2\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\x := 7,\n"
        "init_Frame_2:\n    @Frame_2: f\n    init:\n        c.memset(f 0 sizeof(Frame_2))\n"
        "pair:\n    @Ctx: e\n    @Frame_2: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n"
        "        Frame_2: lm_local_2\n"
        "        int: lm_s1 f\\x\n"
        + frame_lines(2, 2, 8)
        + "        int: lm_t2_0 1\n        int: lm_t2_1 2\n"
        "        lm_f2\\a := lm_t2_0,\n        lm_f2\\b := lm_t2_1,\n"
        "        int: lm_r2 pair\\sum(e, lm_f2)\n"
        + give_back(2, 2, 8)
        + "        return: lm_s1 + lm_r2\n"),
    # a place a call reads, to the right of the last call, needs no keeping
    "call_before_read": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    int: x 7\n    return: int\n    run:\n        return: pair\\sum(1 2) + x\n",
        "struct: Frame_1\n    int: x 0\nstruct: Frame_2\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\x := 7,\n"
        "init_Frame_2:\n    @Frame_2: f\n    init:\n        c.memset(f 0 sizeof(Frame_2))\n"
        "pair:\n    @Ctx: e\n    @Frame_2: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n"
        "        Frame_2: lm_local_2\n"
        + frame_lines(2, 1, 8)
        + "        int: lm_t1_0 1\n        int: lm_t1_1 2\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        int: lm_r1 pair\\sum(e, lm_f1)\n"
        + give_back(2, 1, 8)
        + "        return: lm_r1 + f\\x\n"),
    # a call in the head of an assignment is written out before the line, in the order left to right: the head names the place, the value is read after it
    "call_in_head": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    @int: p\n    run:\n        p[pair\\sum(1 2)] := 5\n",
        "struct: Frame_1\n    @int: p 0\nstruct: Frame_2\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "init_Frame_2:\n    @Frame_2: f\n    init:\n        c.memset(f 0 sizeof(Frame_2))\n"
        "pair:\n    @Ctx: e\n    @Frame_2: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    run:\n"
        "        Frame_2: lm_local_2\n"
        + frame_lines(2, 1, 8)
        + "        int: lm_t1_0 1\n        int: lm_t1_1 2\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        int: lm_r1 pair\\sum(e, lm_f1)\n"
        + give_back(2, 1, 8)
        + "        f\\p[lm_r1] := 5,\n"),
    # a call in the head and a call in the value: the place is read after the calls of the value, which may change it; refused
    "refuse_call_in_head_and_value": (
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    @int: p\n    run:\n        p[pair\\sum(1 2)] := pair\\sum(3 4)\n",
        "call_in_head_and_value", ""),
    # the address of a path that starts with a place of the frame: the graph writes the @ in the word, and it stands before the frame in the text; and the records of a
    # layout registry at the root of the program are the struct forms of the declarations, in the order they were written, before the context
    "address_of_path_and_layout": (
        "layout:\n    Node:\n        @Node: next\n        int: count\nend: layout\nsys\\c\\layout:\nprobe:\n    @Node: n\n    return: @int\n    run:\n        return: @n\\count\n",
        'include: "<string.h>"\nstruct: Node\n    @Node: next 0\n    int: count 0\nstruct: Ctx\n    @@: cells 0\nstruct: Frame_1\n    @Node: n 0\n',
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: @int\n    run:\n        return: @f\\n\\count\n"),
    # a place read as an actual is consumed where the call ends: a call that begins after that (the second call of the sum) cannot change what it read, so it is
    # not kept
    "call_actual_not_crossed": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    int: x 7\n    return: int\n    run:\n        return: pair\\sum(x 1) + pair\\sum(2 3)\n",
        "struct: Frame_1\n    int: x 0\nstruct: Frame_2\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\x := 7,\n"
        "init_Frame_2:\n    @Frame_2: f\n    init:\n        c.memset(f 0 sizeof(Frame_2))\n"
        "pair:\n    @Ctx: e\n    @Frame_2: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n"
        "        Frame_2: lm_local_2\n"
        + frame_lines(2, 1, 8)
        + "        int: lm_t1_0 f\\x\n        int: lm_t1_1 1\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        int: lm_r1 pair\\sum(e, lm_f1)\n"
        + give_back(2, 1, 8)
        + frame_lines(2, 2, 8)
        + "        int: lm_t2_0 2\n        int: lm_t2_1 3\n"
        "        lm_f2\\a := lm_t2_0,\n        lm_f2\\b := lm_t2_1,\n"
        "        int: lm_r2 pair\\sum(e, lm_f2)\n"
        + give_back(2, 2, 8)
        + "        return: lm_r1 + lm_r2\n"),
    # a place read as an actual before a call that is written in a later actual of the same call is kept: the call begins before the place is consumed at the end of
    # the outer call, and may change it; the outer frame is fetched first (call 1), the value kept takes the next number (2), the inner call the one after (3)
    "call_actual_crossed": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    int: x 7\n    return: int\n    run:\n        return: pair\\sum(x pair\\sum(1 2))\n",
        "struct: Frame_1\n    int: x 0\nstruct: Frame_2\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\x := 7,\n"
        "init_Frame_2:\n    @Frame_2: f\n    init:\n        c.memset(f 0 sizeof(Frame_2))\n"
        "pair:\n    @Ctx: e\n    @Frame_2: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n"
        "        Frame_2: lm_local_2\n"
        + frame_lines(2, 1, 8)
        + "        int: lm_s2 f\\x\n"
        + frame_lines(2, 3, 8)
        + "        int: lm_t3_0 1\n        int: lm_t3_1 2\n"
        "        lm_f3\\a := lm_t3_0,\n        lm_f3\\b := lm_t3_1,\n"
        "        int: lm_r3 pair\\sum(e, lm_f3)\n"
        + give_back(2, 3, 8)
        + "        int: lm_t1_0 lm_s2\n        int: lm_t1_1 lm_r3\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        int: lm_r1 pair\\sum(e, lm_f1)\n"
        + give_back(2, 1, 8)
        + "        return: lm_r1\n"),
    # a || whose right side calls: the right side is carried out only where the left side is 0; so it stands in the else of the test of the left side, and the value
    # of the || is a variable the block gives (1 where the left side is not 0, else the right side compared with 0)
    "circuit_or": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    return: int\n    run:\n"
        "        if: pair\\sum(1 2) != 0 || pair\\sum(3 4) != 0\n            return: 1\n        return: 0\n",
        "struct: Frame_1\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "pair:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        Frame_1: lm_local_1\n"
        "        int: lm_s1 0\n"
        + frame_lines(1, 2, 8)
        + "        int: lm_t2_0 1\n        int: lm_t2_1 2\n"
        "        lm_f2\\a := lm_t2_0,\n        lm_f2\\b := lm_t2_1,\n"
        "        int: lm_r2 pair\\sum(e, lm_f2)\n"
        + give_back(1, 2, 8)
        + "        if: lm_r2 != 0\n            lm_s1 := 1,\n        else:\n"
        + frame_lines(1, 3, 12)
        + "            int: lm_t3_0 3\n            int: lm_t3_1 4\n"
        "            lm_f3\\a := lm_t3_0,\n            lm_f3\\b := lm_t3_1,\n"
        "            int: lm_r3 pair\\sum(e, lm_f3)\n"
        + give_back(1, 3, 12)
        + "            lm_s1 := lm_r3 != 0,\n"
        "        if: lm_s1\n            return: 1\n        return: 0\n"),
    # a && whose right side calls: the right side stands in the block of the test of the left side, which is the whole of it
    "circuit_and": whole(
        "pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\nprobe:\n    return: int\n    run:\n"
        "        if: pair\\sum(1 2) = 3 && pair\\sum(3 4) = 7\n            return: 1\n        return: 0\n",
        "struct: Frame_1\n    int: a 0\n    int: b 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "pair:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        Frame_1: lm_local_1\n"
        "        int: lm_s1 0\n"
        + frame_lines(1, 2, 8)
        + "        int: lm_t2_0 1\n        int: lm_t2_1 2\n"
        "        lm_f2\\a := lm_t2_0,\n        lm_f2\\b := lm_t2_1,\n"
        "        int: lm_r2 pair\\sum(e, lm_f2)\n"
        + give_back(1, 2, 8)
        + "        if: lm_r2 = 3\n"
        + frame_lines(1, 3, 12)
        + "            int: lm_t3_0 3\n            int: lm_t3_1 4\n"
        "            lm_f3\\a := lm_t3_0,\n            lm_f3\\b := lm_t3_1,\n"
        "            int: lm_r3 pair\\sum(e, lm_f3)\n"
        + give_back(1, 3, 12)
        + "            lm_s1 := lm_r3 = 7,\n"
        "        if: lm_s1\n            return: 1\n        return: 0\n"),
    # a place of a group above the method: the frame of that group is taken from the context when the function starts, and where the cell holds none the function has a
    # frame of its own with the defaults, which is not put in the cell
    "lexical_place_default": whole(
        "outer:\n    int: x 5\n    inner:\n        return: int\n        get:\n            return: x\nprobe:\n    return: int\n    run:\n        return: outer\\inner\\get()\n",
        "struct: Frame_1\n    int: x 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\x := 5,\n"
        "outer:\n    inner:\n        @Ctx: e\n        return: int\n        get:\n"
        "            @Frame_1: lm_x1 e\\cells[0]\n            Frame_1: lm_spare_1\n            if: lm_x1 = 0\n"
        "                init_Frame_1\\init(@lm_spare_1)\n                lm_x1 := @lm_spare_1,\n"
        "            return: lm_x1\\x\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n        int: lm_r1 outer\\inner\\get(e)\n        return: lm_r1\n"),
    # an operation in an assignment is the operation on the head: the head is written twice, and the value in brackets where it binds as loosely as the operation
    "compound_assignment": case([A, B, C], "int", ["a += 2", "b *= a + c", "c -= b - 1", "return: a"],
                                ["f\\a := f\\a + 2,", "f\\b := f\\b * (f\\a + f\\c),", "f\\c := f\\c - (f\\b - 1),", "return: f\\a"]),
    # a word with a square glued to it is the variable and the index in brackets
    "subscript_operand": case([A, ("@int", "p", "")], "int", ["p[a + 1] := 2", "return: p[1]"], ["f\\p[f\\a + 1] := 2,", "return: f\\p[1]"]),
    # a door of C called for what it does is a line of its own, in the call form
    "door_statement": case([("@char", "text", "")], "int", ["c.puts(text)", "return: 0"], ["c.puts(f\\text)", "return: 0"]),
    # const: stands before the declaration it fixes, on its line
    "const_declaration": case([("@char", "text", "")], "int", ["const: @char: s text", "return: 0"], ["const: @char: s f\\text", "return: 0"]),
    # a return with no value is the word
    "bare_return": case([A], None, ["if: a = 1", "    return", "a := 2"], ["if: f\\a = 1", "    return", "f\\a := 2,"]),
    # sys\changeParent(s p) is the assignment of p to the parent of s: the design of the lowering (3.3) and the record lmx of the layout
    "text_change_parent": case([("@lmx", "s", ""), ("@lmx", "p", "")], None, ["sys\\changeParent(s p)"], ["f\\s\\parent := cast((@lmx), f\\p),"]),
    # a member of the path through sys is written as it stands
    "sys_alignof": case([], "int", ["size_t: n sys\\alignof(int)", "return: 0"], ["size_t: n sys\\alignof(int)", "return: 0"]),
    # a program that holds the module sys (sys.lm2) has that Structure: sys\fromLmx is the method of it, called as any is (the frame of its DATA, the actual in a variable
    # of its own, the call by the path of the method), and not a word of the language written as it stands
    "sys_module_method": whole(
        "sys:\n    @lmx: operand\n    return: @lmx\n    fromLmx:\n        return: operand\n"
        "probe:\n    @lmx: text\n    return: @lmx\n    run:\n        return: sys\\fromLmx(text)\n",
        "struct: Frame_1\n    @lmx: text 0\nstruct: Frame_2\n    @lmx: operand 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "init_Frame_2:\n    @Frame_2: f\n    init:\n        c.memset(f 0 sizeof(Frame_2))\n"
        "sys:\n    @Ctx: e\n    @Frame_2: f\n    return: @lmx\n    fromLmx:\n        return: f\\operand\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: @lmx\n    run:\n"
        "        Frame_2: lm_local_2\n"
        + frame_lines(2, 1, 8)
        + "        @lmx: lm_t1_0 f\\text\n        lm_f1\\operand := lm_t1_0,\n"
        "        @lmx: lm_r1 sys\\fromLmx(e, lm_f1)\n"
        + give_back(2, 1, 8)
        + "        return: lm_r1\n"),
    # what the module sys does not hold is a receiver as before: sys\alignof(int) is written as it stands, not refused as a member the module lacks
    "sys_alignof_with_module": whole(
        "sys:\n    @lmx: operand\n    return: @lmx\n    fromLmx:\n        return: operand\n"
        "probe:\n    return: int\n    run:\n        size_t: n sys\\alignof(int)\n        return: 0\n",
        "",
        "probe:\n    @Ctx: e\n    return: int\n    run:\n        size_t: n sys\\alignof(int)\n        return: 0\n"),
    # an else follows the if it belongs to, at its indent, and holds the lines of its block
    "else_after_if": whole(
        "probe:\n    int: a 1\n    return: int\n    run:\n        int: i 0\n        if: a = 1\n            i := 5\n        else:\n            i := 6\n        return: i\n",
        "struct: Frame_1\n    int: a 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\a := 1,\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n"
        "        int: i 0\n        if: f\\a = 1\n            i := 5,\n        else:\n            i := 6,\n        return: i\n"),
    # the length of a Structure is the step of its record (the request H4 to the printers: the record lmx)
    "text_length_step": whole(
        "probe:\n    @lmx: item\n    size_t: count\n    return: size_t\n    run:\n        count := length(item)\n        return: item\\length\n",
        "struct: Frame_1\n    @lmx: item 0\n    size_t: count 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: size_t\n    run:\n"
        "        f\\count := f\\item\\length,\n        return: f\\item\\length\n"),
    # the Frames that are no call of a method: a cast, a sizeof and a door of C are written in the call form with their lists as they stand
    "cast_sizeof_door": whole(
        "probe:\n    int: a 1\n    @char: text\n    size_t: count\n    return: int\n    run:\n        size_t: n (cast: (size_t) a)\n        size_t: m sizeof(int)\n"
        "        size_t: k c.strlen(text)\n        return: 0\n",
        "struct: Frame_1\n    int: a 0\n    @char: text 0\n    size_t: count 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\a := 1,\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n"
        "        size_t: n (cast((size_t), f\\a))\n        size_t: m sizeof(int)\n        size_t: k c.strlen(f\\text)\n        return: 0\n"),
    # a place the printers do not write as the head of an assignment is refused by the rule that names it, and not written through a temporary
    # an assignment through a dereferenced place: the head is written as it stands, \ (f\p) := 3, and the printers write it as an assignment head (the request H5)
    "deref_head": case([("@int", "p", "")], "int", ["\\p := 3", "return: \\p"], ["\\ (f\\p) := 3,", "return: \\ (f\\p)"]),
    # the same with an operation: the head is written twice
    "deref_head_compound": case([("@int", "p", "")], "int", ["\\p += 2", "return: \\p"], ["\\ (f\\p) := \\ (f\\p) + 2,", "return: \\ (f\\p)"]),
    # the priorities are those of C, and the tree of Expression is written in its order with no bracket the priorities do not need
    "priorities": case([A, B, C], "int", ["return: a + b * c"], ["return: f\\a + f\\b * f\\c"]),
    # the brackets of the source stay
    "brackets_kept": case([A, B, C], "int", ["return: (a + b) * c"], ["return: (f\\a + f\\b) * f\\c"]),
    # a left operation of the priority of its parent is no bracket; the equality is written as the language writes it
    "chain_and_logic": case([A, B, C], "int", ["return: a - b - c", "return: a = b && b != c || c < a"],
                            ["return: f\\a - f\\b - f\\c", "return: f\\a = f\\b && f\\b != f\\c || f\\c < f\\a"]),
    # the blocks: a condition on the line of the head, the block a step deeper, break and continue as words
    "if_while": case([A], "int", ["int: i 0", "while: i < a", "    i := i + 1", "    if: i = 5", "        break", "    if: i = 6", "        continue", "return: i"],
                     ["int: i 0", "while: i < f\\a", "    i := i + 1,", "    if: i = 5", "        break", "    if: i = 6", "        continue", "return: i"]),
    # a prefix operation is glued to what it takes but for a space after a sign
    "prefix": case([A, B], "int", ["return: - a + ! b"], ["return: - f\\a + ! f\\b"]),
    # a dereference of a place is written with the brackets the printer needs: the place is a step of the frame
    "deref_read": case([("@int", "p", "")], "int", ["return: \\p"], ["return: \\ (f\\p)"]),
    # a local language Array written with its elements (section 7.2): the library makes the Array of that many elements of the TYPE of the head (a call at no node of the
    # source, with the TYPE as a string and the count as its actuals), the local takes it, a pointer to the storage of the element TYPE takes each element, and the
    # length and the subscript of the Array are those of the record and of that pointer moved on, \((cast: (@@char) names\storage) + (i)), for a read and a write alike.
    # The library is the group Lowered\text_count_to_ref_lmx\array of the program; its frame is the first one
    "array_local": whole(
        "Lowered:\n    text_count_to_ref_lmx:\n        @char: element\n        size_t: count\n        return: @lmx\n        array:\n            return: 0\n"
        "probe:\n    return: int\n    run:\n        []@char: names [\"a\" \"bb\"]\n        int: n length(names)\n        @char: second names[1]\n        names[0] := \"z\"\n        return: n\n",
        "struct: Frame_1\n    @char: element 0\n    size_t: count 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "Lowered:\n    text_count_to_ref_lmx:\n        @Ctx: e\n        @Frame_1: f\n        return: @lmx\n        array:\n            return: 0\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        Frame_1: lm_local_1\n"
        + frame_lines(1, 1, 8)
        + "        @char: lm_t1_0 cast: (@char) \"@char\"\n        size_t: lm_t1_1 2U\n        lm_f1\\element := lm_t1_0,\n        lm_f1\\count := lm_t1_1,\n"
        "        @lmx: lm_r1 Lowered\\text_count_to_ref_lmx\\array(e, lm_f1)\n"
        + give_back(1, 1, 8)
        + "        @lmx: names lm_r1\n        @@char: lm_d1 cast: (@@char) names\\storage\n        lm_d1[0] := \"a\",\n        lm_d1[1] := \"bb\",\n"
        "        int: n names\\length\n        @char: second \\((cast: (@@char) names\\storage) + (1))\n        \\((cast: (@@char) names\\storage) + (0)) := \"z\",\n        return: n\n"),
    # an Array of numbers goes by the same path: the storage holds the values dense, of their own width, and the element TYPE is the one of the pointer
    "array_numbers": whole(
        "Lowered:\n    text_count_to_ref_lmx:\n        @char: element\n        size_t: count\n        return: @lmx\n        array:\n            return: 0\n"
        "probe:\n    return: int\n    run:\n        []int: values [3 4]\n        return: values[1]\n",
        "struct: Frame_1\n    @char: element 0\n    size_t: count 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "Lowered:\n    text_count_to_ref_lmx:\n        @Ctx: e\n        @Frame_1: f\n        return: @lmx\n        array:\n            return: 0\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        Frame_1: lm_local_1\n"
        + frame_lines(1, 1, 8)
        + "        @char: lm_t1_0 cast: (@char) \"int\"\n        size_t: lm_t1_1 2U\n        lm_f1\\element := lm_t1_0,\n        lm_f1\\count := lm_t1_1,\n"
        "        @lmx: lm_r1 Lowered\\text_count_to_ref_lmx\\array(e, lm_f1)\n"
        + give_back(1, 1, 8)
        + "        @lmx: values lm_r1\n        @int: lm_d1 cast: (@int) values\\storage\n        lm_d1[0] := 3,\n        lm_d1[1] := 4,\n"
        "        return: \\((cast: (@int) values\\storage) + (1))\n"),
    # A typed pointer to an Array indexes its target's storage, not the pointer cell.
    "array_pointer_index": whole(
        "probe:\n    @[]int: values\n    return: int\n    run:\n        values[0] := 7\n        return: values[0]\n",
        "struct: Frame_1\n    @@lmx: values 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n"
        "        \\((cast: (@int) (\\ (f\\values))\\storage) + (0)) := 7,\n"
        "        return: \\((cast: (@int) (\\ (f\\values))\\storage) + (0))\n"),
    # Scalar pointers retain ordinary pointer indexing.
    "scalar_pointer_index": case([("@int", "values", "")], "int", ["return: values[0]"], ["return: f\\values[0]"]),
    # a program without the library of lowered code has no Array: the form is refused
    "refuse_array_library": (
        "probe:\n    return: int\n    run:\n        []@char: names [\"a\"]\n        return: 0\n",
        "array_library", ""),
    # an element that is no literal is refused: the elements are written into the storage as they stand
    "refuse_array_element": (
        "Lowered:\n    text_count_to_ref_lmx:\n        @char: element\n        size_t: count\n        return: @lmx\n        array:\n            return: 0\n"
        "probe:\n    @char: a\n    return: int\n    run:\n        []@char: values [a]\n        return: 0\n",
        "array_element", ""),
    # a path that names a constant of the program (a place of a group of places that were written with values and nothing else) is the literal the place was written with:
    # the group has no method and so no frame, and the lowered text holds no group for it
    "constant_path": whole(
        "Static:\n    states:\n        int: none 0\n        int: known 1\nprobe:\n    return: int\n    run:\n        int: v Static\\states\\known\n        return: v\n",
        "",
        "probe:\n    @Ctx: e\n    return: int\n    run:\n        int: v 1\n        return: v\n"),
    # the constant stands in an operation as the literal does
    "constant_in_condition": whole(
        "Static:\n    states:\n        int: none 0\n        int: known 1\nprobe:\n    int: x 1\n    return: int\n    run:\n        if: x = Static\\states\\known\n            return: Static\\states\\none\n        return: 2\n",
        "struct: Frame_1\n    int: x 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\x := 1,\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        if: f\\x = 1\n            return: 0\n        return: 2\n"),
    # a constant is a literal and no place: a write to it, plain or with an operation, and its address are refused by the rule that names them
    "refuse_constant_written": (
        "Static:\n    states:\n        int: none 0\n        int: known 1\nprobe:\n    return: int\n    run:\n        Static\\states\\known := 2\n        return: 0\n",
        "constant_written", ""),
    "refuse_constant_added": (
        "Static:\n    states:\n        int: none 0\n        int: known 1\nprobe:\n    return: int\n    run:\n        Static\\states\\known += 2\n        return: 0\n",
        "constant_written", ""),
    "refuse_constant_address": (
        "Static:\n    states:\n        int: none 0\n        int: known 1\nprobe:\n    return: int\n    run:\n        @int: p @Static\\states\\known\n        return: 0\n",
        "constant_address", ""),
    # a place with a description that receives the address of a method: the method has the places and the result of the description (section 7.1, item 1); the
    # refusal stands at the declaration. Three ways to differ: the number of places, the TYPE of a place, the TYPE of the result; and the same as a DATA default
    "refuse_reference_signature_count": (
        "probe:\n    Shape:\n        int: a\n        int: b\n        return: int\n    S :: @Shape\n    Wide:\n        int: a\n        int: b\n        int: c\n        return: int\n        sum:\n            return: 0\n    return: int\n    run:\n        @S: chosen @probe\\Wide\\sum\n        return: 0\n", "reference_signature", ""),
    "refuse_reference_signature_type": (
        "probe:\n    Shape:\n        int: a\n        int: b\n        return: int\n    S :: @Shape\n    Wide:\n        char: a\n        int: b\n        return: int\n        sum:\n            return: 0\n    return: int\n    run:\n        @S: chosen @probe\\Wide\\sum\n        return: 0\n", "reference_signature", ""),
    "refuse_reference_signature_result": (
        "probe:\n    Shape:\n        int: a\n        int: b\n        return: int\n    S :: @Shape\n    Wide:\n        int: a\n        int: b\n        return: char\n        sum:\n            return: 0\n    return: int\n    run:\n        @S: chosen @probe\\Wide\\sum\n        return: 0\n", "reference_signature", ""),
    "refuse_reference_signature_default": (
        "Shape:\n    int: a\n    int: b\n    return: int\nS :: @Shape\nWide:\n    int: a\n    int: b\n    int: c\n    return: int\n    sum:\n        return: 0\nTable:\n    @S: add @Wide\\sum\n    return: int\n    run:\n        return: 0\n", "reference_signature", ""),
    "refuse_reference_signature_write": (r"""Shape:
    int: a
    return: int
S :: @Shape
Wide:
    char: a
    return: int
    get:
        return: 0
probe:
    return: int
    run:
        @S: chosen
        chosen := (@Wide\get)
        return: 0
""", "reference_signature", ""),
    "refuse_reference_signature_actual": (r"""Shape:
    int: a
    return: int
S :: @Shape
Wide:
    char: a
    return: int
    get:
        return: 0
Receiver:
    @S: chosen
    return: int
    take:
        return: 0
probe:
    return: int
    run:
        return: Receiver\take(chosen := @Wide\get)
""", "reference_signature", ""),
    "refuse_reference_signature_array_extent": (r"""Shape:
    [2]int: a
    return: int
S :: @Shape
Wide:
    [3]int: a
    return: int
    get:
        return: 0
probe:
    return: int
    run:
        @S: chosen @Wide\get
        return: 0
""", "reference_signature", ""),
    "refuse_reference_signature_nested": (r"""Need:
    int: x
    return: int
Offer:
    char: x
    return: int
A :: @Need
B :: @Offer
Shape:
    @A: value
    return: int
S :: @Shape
Wide:
    @B: value
    return: int
    get:
        return: 0
probe:
    return: int
    run:
        @S: chosen @Wide\get
        return: 0
""", "reference_signature", ""),
    # a text as the value of a local: the record of a typed local keeps the address of the characters and no length, so the text is taken as a cast takes it
    "text_local": whole(
        "probe:\n    return: int\n    run:\n        @char: s \"ab\"\n        return: 0\n",
        "",
        "probe:\n    @Ctx: e\n    return: int\n    run:\n        @char: s cast: (@char) \"ab\"\n        return: 0\n"),
    # the same for an actual: the variable it is written into takes the text with a cast, the other actuals are as they were
    "text_actual": whole(
        "Take:\n    @char: text\n    return: int\n    run:\n        return: 0\nprobe:\n    return: int\n    run:\n        return: Take\\run(\"ab\")\n",
        "struct: Frame_1\n    @char: text 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "Take:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        return: 0\n"
        "probe:\n    @Ctx: e\n    return: int\n    run:\n"
        "        Frame_1: lm_local_1\n"
        + frame_lines(1, 1, 8)
        + "        @char: lm_t1_0 cast: (@char) \"ab\"\n        lm_f1\\text := lm_t1_0,\n"
        "        int: lm_r1 Take\\run(e, lm_f1)\n"
        + give_back(1, 1, 8)
        + "        return: lm_r1\n"),
    # a place that holds a reference, a pointer to a named signature, is a pointer to the record Lmx in the frame, whatever method it points to (section 7.1): the TYPE of the
    # place is written @Name, or as a path @probe\\Name
    "ref_place_word": whole(
        "probe:\n    Shape:\n        int: a\n        int: b\n        return: int\n    S :: @Shape\n    @S: held\n    return: int\n    run:\n        return: 0\n",
        "struct: Frame_1\n    @lmx: held 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        return: 0\n"),
    "ref_place_path": whole(
        "probe:\n    Shape:\n        int: a\n        int: b\n        return: int\n    S :: @Shape\n    @probe\\S: held\n    return: int\n    run:\n        return: 0\n",
        "struct: Frame_1\n    @lmx: held 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        return: 0\n"),
    # the head of a local and the TYPE of a cast that name a signature are @lmx as well, a local written with a path for its TYPE too
    "ref_cast": whole(
        "probe:\n    Shape:\n        int: a\n        int: b\n        return: int\n    S :: @Shape\n    @S: held\n    return: int\n    run:\n"
        "        @lmx: raw (cast: (@lmx) held)\n        @S: back (cast: (@S) raw)\n        @probe\\S: other (cast: (@probe\\S) raw)\n        return: 0\n",
        "struct: Frame_1\n    @lmx: held 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n"
        "        @lmx: raw (cast((@lmx), f\\held))\n        @lmx: back (cast((@lmx), raw))\n        @lmx: other (cast((@lmx), raw))\n        return: 0\n"),
    # a method called through a reference (section 7.1): @M is its record in the context, e\\methods[0]; the bridge LmBridge_0 reads the places of the frame of the method from the record
    # it is given and calls it; the row function LmRow_0 makes the record once and puts the row {record -> bridge} into the table of the arena; the call through the variable fills the
    # record of the frame of the description (no cell), asks the library for the bridge of the reference and calls it as the type Bridge_4; the installer calls the row
    "ref_unit": whole(
        "Lowered:\n    arena_to_ref_lmx:\n        @lmx: arena\n        return: @lmx\n        record:\n            return: 0\n"
        "    arena_key_pointer_to_int:\n        @lmx: arena\n        @lmx: key\n        @: pointer\n        return: int\n        row:\n            return: 0\n"
        "    reference_to_ref:\n        @: reference\n        return: @\n        bridge:\n            return: 0\n"
        "probe:\n    Shape:\n        int: a\n        int: b\n        return: int\n    S :: @Shape\n"
        "    Pair:\n        int: a\n        int: b\n        return: int\n        sum:\n            return: a + b\n"
        "    return: int\n    run:\n        @S: chosen @probe\\Pair\\sum\n        int: r chosen(1 2)\n        return: r\n",
        "    @@: methods 0\n"
        "struct: Frame_1\n    int: a 0\n    int: b 0\n"
        "struct: Frame_2\n    @: reference 0\n"
        "struct: Frame_3\n    int: a 0\n    int: b 0\n"
        "struct: Frame_4\n    @lmx: arena 0\n"
        "struct: Frame_5\n    @lmx: arena 0\n    @lmx: key 0\n    @: pointer 0\n"
        "fnptr: Bridge_1 (@Ctx: e; @: args) int\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "init_Frame_2:\n    @Frame_2: f\n    init:\n        c.memset(f 0 sizeof(Frame_2))\n"
        "init_Frame_3:\n    @Frame_3: f\n    init:\n        c.memset(f 0 sizeof(Frame_3))\n"
        "init_Frame_4:\n    @Frame_4: f\n    init:\n        c.memset(f 0 sizeof(Frame_4))\n"
        "init_Frame_5:\n    @Frame_5: f\n    init:\n        c.memset(f 0 sizeof(Frame_5))\n"
        "Lowered:\n"
        "    arena_to_ref_lmx:\n        @Ctx: e\n        @Frame_4: f\n        return: @lmx\n        record:\n            return: 0\n"
        "    arena_key_pointer_to_int:\n        @Ctx: e\n        @Frame_5: f\n        return: int\n        row:\n            return: 0\n"
        "    reference_to_ref:\n        @Ctx: e\n        @Frame_2: f\n        return: @\n        bridge:\n            return: 0\n"
        "probe:\n    @Ctx: e\n    return: int\n"
        "    Pair:\n        @Ctx: e\n        @Frame_3: f\n        return: int\n        sum:\n            return: f\\a + f\\b\n"
        "    run:\n"
        "        Frame_1: lm_local_1\n        Frame_2: lm_local_2\n"
        "        @lmx: chosen e\\methods[0]\n"
        "        int: lm_t1_0 1\n        int: lm_t1_1 2\n"
        "        @Frame_1: lm_f1 @lm_local_1\n        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        + frame_lines(2, 2, 8)
        + "        @: lm_t2_0 chosen\n        lm_f2\\reference := lm_t2_0,\n"
        "        @: lm_r2 Lowered\\reference_to_ref\\bridge(e, lm_f2)\n"
        + give_back(2, 2, 8)
        + "        Bridge_1: lm_c1 cast: (Bridge_1) lm_r2\n"
        "        int: lm_r1 lm_c1(e, lm_f1)\n"
        "        int: r lm_r1\n        return: r\n"
        "LmBridge_0:\n    @Ctx: e\n    @: args\n    return: int\n    call:\n"
        "        Frame_3: lm_local_3\n"
        "        Frame_3: lm_values\n"
        "        c.memcpy(@lm_values, args, sizeof(Frame_3))\n"
        "        @Frame_3: lm_a @lm_values\n"
        + frame_lines(3, 1, 8)
        + "        int: lm_t1_0 lm_a\\a\n        int: lm_t1_1 lm_a\\b\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        int: lm_r1 probe\\Pair\\sum(e, lm_f1)\n"
        + give_back(3, 1, 8)
        + "        return: lm_r1\n"
        "LmRow_0:\n    @Ctx: e\n    @: arena\n    return: int\n    put:\n"
        "        Frame_4: lm_local_4\n        Frame_5: lm_local_5\n"
        "        if: e\\methods[0] = 0\n"
        + frame_lines(4, 1, 12)
        + "            @lmx: lm_t1_0 arena\n            lm_f1\\arena := lm_t1_0,\n"
        "            @lmx: lm_r1 Lowered\\arena_to_ref_lmx\\record(e, lm_f1)\n"
        + give_back(4, 1, 12)
        + "            e\\methods[0] := lm_r1,\n"
        + frame_lines(5, 2, 8)
        + "        @lmx: lm_t2_0 arena\n        @lmx: lm_t2_1 e\\methods[0]\n        @: lm_t2_2 (cast: (@) @LmBridge_0\\call)\n"
        "        lm_f2\\arena := lm_t2_0,\n        lm_f2\\key := lm_t2_1,\n        lm_f2\\pointer := lm_t2_2,\n"
        "        int: lm_r2 Lowered\\arena_key_pointer_to_int\\row(e, lm_f2)\n"
        + give_back(5, 2, 8)
        + "        return: lm_r2\n"
        "LmInstall:\n    @Ctx: e\n    @: arena\n    return: int\n    run:\n        LmRow_0\\put(e, arena)\n        return: 0\n"),
    # a DATA place whose default is the address of a method (section 7.1, item 7): P3 names the method, the default is the record e\\methods[0], and the function that
    # gives the frame its defaults takes the context for it (init_Frame_1 has @Ctx: e; the others have none); the call through the place reads it as f\\add; the groups of
    # the reference are written at the end of the method, after the frames of the call (the numbers 4, 5, 6)
    "ref_default": whole(
        "Lowered:\n    arena_to_ref_lmx:\n        @lmx: arena\n        return: @lmx\n        record:\n            return: 0\n"
        "    arena_key_pointer_to_int:\n        @lmx: arena\n        @lmx: key\n        @: pointer\n        return: int\n        row:\n            return: 0\n"
        "    reference_to_ref:\n        @: reference\n        return: @\n        bridge:\n            return: 0\n"
        "Shape:\n    int: a\n    int: b\n    return: int\n"
        "S :: @Shape\n"
        "Pair:\n    int: a\n    int: b\n    return: int\n    sum:\n        return: a + b\n"
        "Table:\n    @S: add @Pair\\sum\n    return: int\n    run:\n        return: add(1 2)\n",
        "    @@: methods 0\n"
        "struct: Frame_1\n    @lmx: add 0\n"
        "struct: Frame_2\n    int: a 0\n    int: b 0\n"
        "struct: Frame_3\n    @: reference 0\n"
        "struct: Frame_4\n    int: a 0\n    int: b 0\n"
        "struct: Frame_5\n    @lmx: arena 0\n"
        "struct: Frame_6\n    @lmx: arena 0\n    @lmx: key 0\n    @: pointer 0\n"
        "fnptr: Bridge_2 (@Ctx: e; @: args) int\n",
        "init_Frame_1:\n    @Ctx: e\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n        f\\add := e\\methods[0],\n"
        "init_Frame_2:\n    @Frame_2: f\n    init:\n        c.memset(f 0 sizeof(Frame_2))\n"
        "init_Frame_3:\n    @Frame_3: f\n    init:\n        c.memset(f 0 sizeof(Frame_3))\n"
        "init_Frame_4:\n    @Frame_4: f\n    init:\n        c.memset(f 0 sizeof(Frame_4))\n"
        "init_Frame_5:\n    @Frame_5: f\n    init:\n        c.memset(f 0 sizeof(Frame_5))\n"
        "init_Frame_6:\n    @Frame_6: f\n    init:\n        c.memset(f 0 sizeof(Frame_6))\n"
        "Lowered:\n"
        "    arena_to_ref_lmx:\n        @Ctx: e\n        @Frame_5: f\n        return: @lmx\n        record:\n            return: 0\n"
        "    arena_key_pointer_to_int:\n        @Ctx: e\n        @Frame_6: f\n        return: int\n        row:\n            return: 0\n"
        "    reference_to_ref:\n        @Ctx: e\n        @Frame_3: f\n        return: @\n        bridge:\n            return: 0\n"
        "Pair:\n    @Ctx: e\n    @Frame_4: f\n    return: int\n    sum:\n        return: f\\a + f\\b\n"
        "Table:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n"
        "    run:\n"
        "        Frame_2: lm_local_2\n        Frame_3: lm_local_3\n"
        "        int: lm_t1_0 1\n        int: lm_t1_1 2\n"
        "        @Frame_2: lm_f1 @lm_local_2\n        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        + frame_lines(3, 2, 8)
        + "        @: lm_t2_0 f\\add\n        lm_f2\\reference := lm_t2_0,\n"
        "        @: lm_r2 Lowered\\reference_to_ref\\bridge(e, lm_f2)\n"
        + give_back(3, 2, 8)
        + "        Bridge_2: lm_c1 cast: (Bridge_2) lm_r2\n"
        "        int: lm_r1 lm_c1(e, lm_f1)\n"
        "        return: lm_r1\n"
        "LmBridge_0:\n    @Ctx: e\n    @: args\n    return: int\n    call:\n"
        "        Frame_4: lm_local_4\n"
        "        Frame_4: lm_values\n"
        "        c.memcpy(@lm_values, args, sizeof(Frame_4))\n"
        "        @Frame_4: lm_a @lm_values\n"
        + frame_lines(4, 1, 8)
        + "        int: lm_t1_0 lm_a\\a\n        int: lm_t1_1 lm_a\\b\n"
        "        lm_f1\\a := lm_t1_0,\n        lm_f1\\b := lm_t1_1,\n"
        "        int: lm_r1 Pair\\sum(e, lm_f1)\n"
        + give_back(4, 1, 8)
        + "        return: lm_r1\n"
        "LmRow_0:\n    @Ctx: e\n    @: arena\n    return: int\n    put:\n"
        "        Frame_5: lm_local_5\n        Frame_6: lm_local_6\n"
        "        if: e\\methods[0] = 0\n"
        + frame_lines(5, 1, 12)
        + "            @lmx: lm_t1_0 arena\n            lm_f1\\arena := lm_t1_0,\n"
        "            @lmx: lm_r1 Lowered\\arena_to_ref_lmx\\record(e, lm_f1)\n"
        + give_back(5, 1, 12)
        + "            e\\methods[0] := lm_r1,\n"
        + frame_lines(6, 2, 8)
        + "        @lmx: lm_t2_0 arena\n        @lmx: lm_t2_1 e\\methods[0]\n        @: lm_t2_2 (cast: (@) @LmBridge_0\\call)\n"
        "        lm_f2\\arena := lm_t2_0,\n        lm_f2\\key := lm_t2_1,\n        lm_f2\\pointer := lm_t2_2,\n"
        "        int: lm_r2 Lowered\\arena_key_pointer_to_int\\row(e, lm_f2)\n"
        + give_back(6, 2, 8)
        + "        return: lm_r2\n"
        "LmInstall:\n    @Ctx: e\n    @: arena\n    return: int\n    run:\n        LmRow_0\\put(e, arena)\n        return: 0\n"),
    # sys\\bindNatives(arena) is the call of the installer the unit ends with, which calls the row of each reference
    "ref_natives": whole(
        "probe:\n    @lmx: arena\n    return: int\n    run:\n        sys\\bindNatives(arena)\n        return: 0\n",
        "struct: Frame_1\n    @lmx: arena 0\n",
        "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        LmInstall\\run(e, f\\arena)\n        return: 0\n"
        "LmInstall:\n    @Ctx: e\n    @: arena\n    return: int\n    run:\n        return: 0\n"),
    # the same-named occurrence of the bracket contract, section 10 (K50): the DATA keeps field six times, and the method stands in
    # the group whose DATA it is, so that the owner of the step is the frame f. The record carries each occurrence under its name
    # with its number, and a name met once under its name; a step written with an occurrence is the member it selects
    "occurrence_read": case(FIELDS, "int", ["return: probe\\[5]field"], ["return: f\\field_5"]),
    "occurrence_first": case(FIELDS, "int", ["return: probe\\[0]field"], ["return: f\\field_0"]),
    "occurrence_middle": case(FIELDS, "int", ["return: probe\\[3]field"], ["return: f\\field_3"]),
    "occurrence_write": case(FIELDS, "int", ["probe\\[5]field := 77", "return: probe\\[5]field"],
                             ["f\\field_5 := 77,", "return: f\\field_5"]),
    # the address of the selected place is the address of that field
    "occurrence_address": case(FIELDS, "int", ["@int: place 0", "place := @probe\\[5]field", "return: place[0]"],
                               ["@int: place 0", "place := @f\\field_5,", "return: place[0]"]),
    # a name the DATA keeps once is no occurrence: it is written as it is named, beside the occurrences
    "occurrence_name_once": case(FIELDS, "int", ["return: a + b + probe\\[4]field"], ["return: f\\a + f\\b + f\\field_4"]),
    # a step written with an occurrence whose number is a word selects at run time: the lowering refuses it until S5b
    "refuse_occurrence_expression": refusal(FIELDS + (("int", "k", "1"),), "int", ["return: probe\\[k]field"], "occurrence_expression"),
    # the C names of the places must differ: field_0 beside two field would be one place in the C
    "refuse_member_name_clash": refusal([("int", "field", "10"), ("int", "field", "20"), ("int", "field_0", "5")], "int",
                                        ["return: probe\\[1]field"], "member_name_clash"),
}


def main(argv):
    out = pathlib.Path(argv[0])
    parts = []
    for name, (source, declarations, methods) in CASES.items():
        sizes = [len(text.encode("utf-8")) for text in (source, declarations, methods)]
        parts.append(f"== {name} {sizes[0]} {sizes[1]} {sizes[2]}\n".encode("utf-8"))
        parts.append(source.encode("utf-8") + declarations.encode("utf-8") + methods.encode("utf-8"))
    out.write_bytes(b"".join(parts))
    print(len(CASES), "cases")


if __name__ == "__main__":
    main(sys.argv[1:])
