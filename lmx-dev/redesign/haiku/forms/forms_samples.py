"""Hand-written samples for the printers of P2 on the forms that P5 writes (design/stage-3-translator/P5-LOWERING.md,
section 7, requests H1 to H6). Each case is the declarations text and the methods text of one L1 unit, and a text the C
written by L1Unit must contain. The expected texts are written by hand from the form; they are never taken from a run.

Run from the LMX root: python lmx-dev/redesign/haiku/forms/forms_samples.py
It writes lmx-dev/kernel-draft/tests/forms-reference.txt, read by tests/forms.lm2 (FormsCheck):
  == name declarations-bytes methods-bytes expected-bytes
  <declarations text><methods text><expected text>
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "lmx-dev/kernel-draft/tests/forms-reference.txt"

DECLARATIONS = "struct: Ctx\n    @@: cells 0\nstruct: Frame_1\n    int: a 0\n"
FNPTR_DECLARATIONS = DECLARATIONS + "fnptr: Bridge_1 (@Ctx: e; @Frame_1: args) int\n"
# a Frame with a pointer field, for a place written through a dereference
DECLARATIONS_POINTER = "struct: Ctx\n    @@: cells 0\nstruct: Frame_1\n    @int: p 0\n"

CASES = [
    # H1: an else after an if is the else branch of that if, not a call
    ("else_block", DECLARATIONS,
     "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        int: i 0\n"
     "        if: i = 5\n            i := i + 1,\n        else:\n            i := i + 2,\n        return: i\n",
     "} else {\n"),
    # H2: a local whose TYPE is a record of the layout is a declaration, written as its TYPE and its name
    ("record_local", DECLARATIONS,
     "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        Frame_1: local\n        return: 1\n",
     "Frame_1 local;\n"),
    # H3: a cast to a pointer to a record the unit declares is ((T *)operand), written with the record's C name
    ("cast_record_pointer", DECLARATIONS,
     "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: @Frame_1\n    run:\n        return: cast: (@Frame_1) e\\cells[7]\n",
     "((Frame_1 *)e -> cells[7])"),
    # H5: a dereferenced place is an assignment target, written as the place and then the value
    ("deref_target", DECLARATIONS_POINTER,
     "probe:\n    @Ctx: e\n    @Frame_1: f\n    return: int\n    run:\n        \\ (f\\p) := 3,\n        return: 1\n",
     "*(f -> p) = 3;"),
    # H1 (repair): an else block with several statements prints all of them; the first one is the one a last-cell reading lost
    ("else_statements", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        int: x 0\n        if: x = 0\n            x := 1,\n        else:\n            x := 5,\n            x := x + 1,\n        return: x\n",
     "x = 5;"),
    # H4: the record lmx is a TYPE of the printers, spelled Lmx (the C struct of the runtime): a pointer local of it
    ("lmx_local", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        @lmx: p\n        return: 0\n",
     "Lmx * p;"),
    # H4: a field of the record lmx is a pointer to the C struct Lmx
    ("lmx_field", "struct: Ctx\n    @@: cells 0\nstruct: Frame_1\n    @lmx: parent\n",
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        return: 0\n",
     "Lmx * parent;"),
    # H7: the registry tls is printed as the OS-thread-local places of the unit, after the declarations
    ("tls_places", DECLARATIONS + "tls:\n    size_t: lmx_unattributed 0\n",
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        return: 1\n",
     "static LMX_THREAD_LOCAL size_t lmx_unattributed = 0;"),
    # H4: a cast to a pointer to the record lmx is ((Lmx *)operand)
    ("lmx_cast", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: @lmx\n    run:\n        return: cast: (@lmx) e\\cells[0]\n",
     "((Lmx *)e -> cells[0])"),
    # H1 (repair): an else block with three statements prints the first of them, which a last-cell reading lost
    ("else_three_statements", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        int: x 0\n        if: x = 0\n            x := 1,\n        else:\n            x := 5,\n            x := x + 1,\n            x := x * 2,\n        return: x\n",
     "x = 5;"),
    # an address of a name written as one word (@b) is an operand: after an operand of a call it takes the comma between the actuals
    ("actual_address_word", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        int: a 1\n        int: b 2\n        ext(a @b)\n        return: 0\n",
     "ext(a, &b);"),
    # H1 (repair): an else block that starts with a declaration prints the declaration with its initializer
    ("else_declaration", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        int: x 0\n        if: x = 0\n            x := 1,\n        else:\n            int: y 2\n            x := y,\n        return: x\n",
     "int y = 2;"),
    # H8: a decimal floating literal is a C floating constant: the digits that read the value back, written as they stand where the value has a point or an exponent
    ("float_literal", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        return: (cast: (int) (2.5 * 4.0))\n",
     "2.5 * 4.0"),
    # H8: a double that is a whole number gets the point its digits lack, so that C does not make it an integer constant
    ("float_literal_whole", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        double: z 0.0\n        return: 0\n",
     "double z = 0.0;"),
    # H8: a float has the suffix f, and 9 digits read it back
    ("float_literal_single", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        float: s 0.0f\n        return: 0\n",
     "float s = 0.0f;"),
    # H8: 0.1 is the double nearest to it, and the fewest digits that read back as that double are the one digit written
    ("float_literal_digits", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        double: h 0.1\n        return: 0\n",
     "double h = 0.1;"),
    # H8: a double that 0.1 does not reach by its short spelling takes the digits it needs: the double after 0.3 is 0.30000000000000004 (17 digits)
    ("float_literal_more_digits", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        double: n 0.30000000000000004\n        return: 0\n",
     "double n = 0.30000000000000004;"),
    # H8: a float takes the fewest digits that read back as the float: 0.1f is the float nearest 0.1, and its single digit reads back as it
    ("float_literal_single_digits", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        float: s 0.1f\n        return: 0\n",
     "float s = 0.1f;"),
    # H11: the null pointer of a typed local, @T: p 0, is the number 0 and no suffix: a pointer TYPE holds no other literal
    ("pointer_zero_local", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        @int: p 0\n        return: 0\n",
     "int * p = 0;"),
    # H12: a number of a TYPE narrower than int (a char, a short, an unsigned char) is written with no suffix: the declaration converts the constant; a char holds the number of
    # its byte, whatever the spelling it was read from ('a' is 97)
    ("char_local", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        char: c 'a'\n        return: 0\n",
     "char c = 97;"),
    ("short_local", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        short: n 5\n        return: 0\n",
     "short n = 5;"),
    ("uchar_local", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        uchar: u 200\n        return: 0\n",
     "unsigned char u = 200;"),
    # H13: the address of an element, @names[i], is &names[i]
    ("element_address", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        @int: base 0\n        @int: item @base[1]\n        return: 0\n",
     "int * item = &base[1];"),
    # H14: the door c. of the head of an assignment names a C symbol, written without it
    ("door_assignment", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        c.counter := 5,\n        return: 0\n",
     "    counter = 5;\n"),
    # H8: 2 to the 64 is written with an exponent, the 17 digits of the double 18446744073709551616
    ("float_literal_exponent", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        double: big 18446744073709551616.0\n        return: 0\n",
     "double big = 1.8446744073709552e+19;"),
    # H9: a cast to the bare @ is a pointer to void
    ("cast_void_pointer", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: @\n    run:\n        return: cast: (@) e\\cells[3]\n",
     "((void *)e -> cells[3])"),
    # H9: a cast to @@ is a pointer to a pointer to void
    ("cast_void_pointer_pointer", DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: @@\n    run:\n        return: cast: (@@) e\\cells[3]\n",
     "((void **)e -> cells[3])"),
    # H4b: the layout record named lmx is the C struct Lmx, in its typedef and in its definition (the system TYPE lmx has the same spelling)
    ("struct_lmx_forward", "struct: lmx\n    @lmx: parent\n    size_t: length 0\n    @@: storage 0\n",
     "probe:\n    return: int\n    run:\n        return: 0\n",
     "typedef struct Lmx Lmx;"),
    ("struct_lmx_definition", "struct: lmx\n    @lmx: parent\n    size_t: length 0\n    @@: storage 0\n",
     "probe:\n    return: int\n    run:\n        return: 0\n",
     "struct Lmx {\n    Lmx * parent;\n    size_t length;\n    void ** storage;\n};"),
    # H10: a function pointer type with two parameters (the parameters of a header form are separated by ;)
    ("fnptr_two_params", FNPTR_DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        return: 0\n",
     "typedef int (*Bridge_1)(Ctx * e, Frame_1 * args);"),
    # H10: a local of a function pointer type the unit declares is a declaration with a value (a cast to the type by its name is by value), and a
    # call through it is the call of its name. The address of a method is a case of the unit check (it needs the walk of binding)
    ("fnptr_local_cast_call", FNPTR_DECLARATIONS,
     "probe:\n    @Ctx: e\n    return: int\n    run:\n        Frame_1: lm_a\n        Bridge_1: p cast: (Bridge_1) e\\cells[0]\n        return: p(e, @lm_a)\n",
     "Bridge_1 p = ((Bridge_1)e -> cells[0]);"),
]


def main() -> None:
    chunks = []
    for name, declarations, methods, expected in CASES:
        d, m, e = (text.encode("utf-8") for text in (declarations, methods, expected))
        chunks.append(f"== {name} {len(d)} {len(m)} {len(e)}\n".encode("utf-8"))
        chunks.extend((d, m, e))
    OUT.write_bytes(b"".join(chunks))
    print(f"wrote {len(CASES)} cases to {OUT}")


if __name__ == "__main__":
    main()
