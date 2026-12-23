#!/usr/bin/env python3
# dev/k3-work/mac-haiku/make_decimal_refused.py (mac-haiku, 23 December 2026, for mac-numbers): writes the refusal cases of the
# decimal TYPE into decimal-type/refused/: one L2 program per form, each top module NumbersRefused<Form>, method run, a :decimal,
# b :decimal, and the form ONCE; then three controls that must translate. No .sources and no c. headers: nothing is built.
#   python3 -B dev/k3-work/mac-haiku/make_decimal_refused.py
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "decimal-type", "refused")

# (module suffix, file stem, the form as written, its statement lines, what kind of form it is)
FORMS = [
    # two operands
    ("Add", "add", "+", ["r :decimal a + b"], "two operands"),
    ("Sub", "sub", "-", ["r :decimal a - b"], "two operands"),
    ("Mul", "mul", "*", ["r :decimal a * b"], "two operands"),
    ("Div", "div", "/", ["r :decimal a / b"], "two operands"),
    ("Rem", "rem", "%", ["r :decimal a % b"], "two operands"),
    ("BitAnd", "bit_and", "&", ["r :decimal a & b"], "two operands"),
    ("BitOr", "bit_or", "|", ["r :decimal a | b"], "two operands"),
    ("BitXor", "bit_xor", "^", ["r :decimal a ^ b"], "two operands"),
    ("Shl", "shl", "<<", ["r :decimal a << b"], "two operands"),
    ("Shr", "shr", ">>", ["r :decimal a >> b"], "two operands"),
    ("Lt", "lt", "<", ["t :int a < b"], "two operands"),
    ("Le", "le", "<=", ["t :int a <= b"], "two operands"),
    ("Gt", "gt", ">", ["t :int a > b"], "two operands"),
    ("Ge", "ge", ">=", ["t :int a >= b"], "two operands"),
    ("Eq", "eq", "=", ["t :int a = b"], "two operands"),
    ("Ne", "ne", "!=", ["t :int a != b"], "two operands"),
    ("And", "and", "&&", ["t :int a && b"], "two operands"),
    ("Or", "or", "||", ["t :int a || b"], "two operands"),
    # compound assignment
    ("AddAssign", "add_assign", "+=", ["a += b"], "compound"),
    ("SubAssign", "sub_assign", "-=", ["a -= b"], "compound"),
    ("MulAssign", "mul_assign", "*=", ["a *= b"], "compound"),
    ("DivAssign", "div_assign", "/=", ["a /= b"], "compound"),
    ("RemAssign", "rem_assign", "%=", ["a %= b"], "compound"),
    ("ShlAssign", "shl_assign", "<<=", ["a <<= b"], "compound"),
    ("ShrAssign", "shr_assign", ">>=", ["a >>= b"], "compound"),
    ("AndAssign", "and_assign", "&=", ["a &= b"], "compound"),
    ("OrAssign", "or_assign", "|=", ["a |= b"], "compound"),
    ("XorAssign", "xor_assign", "^=", ["a ^= b"], "compound"),
    # power
    ("Pow", "pow", "**", ["r :decimal a ** b"], "power"),
    # one operand
    ("Neg", "neg", "-", ["r :decimal -a"], "one operand"),
    ("Plus", "plus", "+", ["r :decimal +a"], "one operand"),
    ("BitNot", "bit_not", "~", ["r :decimal ~a"], "one operand"),
    ("Not", "not", "!", ["t :int !a"], "one operand"),
    ("PreInc", "pre_inc", "++", ["++a"], "one operand, before"),
    ("PostInc", "post_inc", "++", ["a++"], "one operand, after"),
    ("PreDec", "pre_dec", "--", ["--a"], "one operand, before"),
    ("PostDec", "post_dec", "--", ["a--"], "one operand, after"),
    # ternary of a decimal and an int
    ("Ternary", "ternary", "?:", ["t :int 1", "r :decimal t ? a : 1"], "ternary of a decimal and an int"),
    # casts
    ("CastInt", "cast_int", "(cast: (int) a)", ["t :int (cast: (int) a)"], "cast"),
    ("CastDouble", "cast_double", "(cast: (double) a)", ["d :double (cast: (double) a)"], "cast"),
    ("CastDecimal", "cast_decimal", "(cast: (decimal) 1)", ["r :decimal (cast: (decimal) 1)"], "cast"),
    # conversions without a row
    ("AssignInt", "assign_int", ":= 1", ["a := 1"], "conversion"),
    ("AssignLiteral", "assign_literal", ":= 0.10", ["a := 0.10"], "conversion"),
    ("AssignFromInt", "assign_from_int", ":= x (x :int)", ["x :int 1", "a := x"], "conversion"),
    ("AssignFromDouble", "assign_from_double", ":= y (y :double)", ["y :double 1.0", "a := y"], "conversion"),
    ("DeclFromInt", "decl_from_int", "n :int a", ["n :int a"], "conversion"),
    ("DeclDecimalInt", "decl_decimal_int", "d :decimal 1", ["d :decimal 1"], "conversion"),
    ("DeclDecimalLiteral", "decl_decimal_literal", "d :decimal 0.10", ["d :decimal 0.10"], "conversion"),
]

FORM_BODY = """# decimal refusal, form `{form}` ({kind}): the translator refuses it, exit 11 with a place; no C.
NumbersRefused{suffix}:
    return: int
    run:
        a :decimal
        b :decimal
{stmts}
        return: 0
"""

SPECIAL = [
    ("return_as_int", """# decimal refusal, a decimal returned where the method declares int: the translator refuses it, exit 11 with a place; no C.
NumbersRefusedReturnAsInt:
    return: int
    run:
        a :decimal
        b :decimal
        return: a
"""),
    ("pass_as_int", """# decimal refusal, a decimal passed to an int input: the translator refuses it, exit 11 with a place; no C.
NumbersRefusedPassAsInt:
    return: int
    take:
        n :int
        return: int
        keep:
            return: n
    run:
        a :decimal
        b :decimal
        got :int NumbersRefusedPassAsInt\\take\\keep(a)
        return: got
"""),
    ("if_decimal", """# decimal refusal, a decimal as the condition of if: the translator refuses it, exit 11 with a place; no C.
NumbersRefusedIfDecimal:
    return: int
    run:
        a :decimal
        b :decimal
        if: a
            return: 1
        return: 0
"""),
    ("while_decimal", """# decimal refusal, a decimal as the condition of while: the translator refuses it, exit 11 with a place; no C.
NumbersRefusedWhileDecimal:
    return: int
    run:
        a :decimal
        b :decimal
        while: a
            return: 1
        return: 0
"""),
]

CONTROLS = [
    ("control_pointer", """# decimal control, `@a` taken into a :@decimal: it must translate, exit 0 of the tool; no C is asked for here.
NumbersRefusedControlPointer:
    return: int
    run:
        a :decimal
        b :decimal
        p :@decimal @a
        return: 0
"""),
    ("control_assign", """# decimal control, `b := a` between two decimals: it must translate, exit 0 of the tool.
NumbersRefusedControlAssign:
    return: int
    run:
        a :decimal
        b :decimal
        b := a
        return: 0
"""),
    ("control_return", """# decimal control, a method that returns a decimal with return: decimal: it must translate, exit 0 of the tool.
NumbersRefusedControlReturn:
    return: int
    give:
        return: decimal
        make:
            a :decimal
            return: a
    run:
        b :decimal NumbersRefusedControlReturn\\give\\make()
        return: 0
"""),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    written = []
    for suffix, stem, form, stmts, kind in FORMS:
        body = "\n".join("        " + line for line in stmts)
        text = FORM_BODY.format(form=form, kind=kind, suffix=suffix, stmts=body)
        written.append(("refused_" + stem + ".lm2", text))
    for stem, text in SPECIAL:
        written.append(("refused_" + stem + ".lm2", text))
    for stem, text in CONTROLS:
        written.append((stem + ".lm2", text))
    for name, text in written:
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as handle:
            handle.write(text)
    print(f"wrote {len(written)} files into {os.path.relpath(OUT, HERE)}")


if __name__ == "__main__":
    main()
