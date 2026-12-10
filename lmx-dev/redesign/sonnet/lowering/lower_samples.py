r"""The expected results of tests/lower.lm2 (stage 3, phase P5): a method lowered into the L1 text of its unit.

usage: python -I -B lower_samples.py OUT_FILE

A case is a source whose group `probe` holds the DATA places and the method `run`; Binding binds it, Expression groups and types it, and
Lower writes the unit: the declarations text (the include of the frames, the context record and the frame record of the owner of the DATA, a
field for each place) and the methods text (the function that gives the frame its defaults, then the group of the method: the parameters e
and f for its DATA, the result, and the method with the lines of its CODE). A case whose name starts with refuse_ expects the refusal of the lowering: the rule is the text where the declarations
are, and the methods text is empty. The expectations are written by hand from the rules of design/stage-3-translator/P5-LOWERING.md and the
printers of P2 (P2-C-BODIES 7l, 7m, 7n), never taken from a run. OUT_FILE is tests/lower-reference.txt: for each case a line
`== name source-bytes declarations-bytes methods-bytes`, then the source, the declarations and the methods.
"""
import pathlib
import sys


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
        declarations += "struct: Frame_1\n" + "".join(f"    {kind}: {label} 0\n" for kind, label, _ in places)
        # the function that gives the frame its defaults: zero bytes, then the literal each place was written with
        methods += "init_Frame_1:\n    @Frame_1: f\n    init:\n        c.memset(f 0 sizeof(Frame_1))\n"
        methods += "".join(f"        f\\{label} := {value},\n" for _, label, value in places if value)
    methods += "probe:\n    @Ctx: e\n"
    if places:
        methods += "    @Frame_1: f\n"
    if result:
        methods += f"    return: {result}\n"
    methods += "    run:\n" + "".join("        " + line + "\n" for line in body)
    return (source, declarations, methods)


def refusal(places, result, code, rule):
    """a case whose method the lowering refuses: the first block after the source is the name of the rule, the second is empty; the name of the
    case starts with refuse_, which the check reads"""
    source = case(places, result, code, [])[0]
    return (source, rule, "")


A = ("int", "a", "1")
B = ("int", "b", "2")
C = ("int", "c", "3")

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
    # a place the printers do not write as the head of an assignment is refused by the rule that names it, and not written through a temporary
    "refuse_deref_head": refusal([("@int", "p", "")], "int", ["\\p := 3", "return: \\p"], "deref_head"),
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
