r"""Forms of L1 text that the lowering will write and the printers of P2 may not print yet: each is a pair of texts, the declarations and the methods
of a unit, which tests/lower_forms.lm2 reads with L1Graph and prints as C with L1Unit, writing the C or the rule that refused it. An exploration for
design/stage-3-translator/P5-LOWERING.md (the questions H1 to H6 to the printers); it asserts nothing but that the reading and the printing finish.

usage: python -I -B lower_forms.py OUT_FILE
OUT_FILE is tests/lower-forms-reference.txt: for each form a line `== name declarations-bytes methods-bytes`, then the two texts.
"""
import pathlib
import sys

FRAME = "struct: Ctx\n    @@: cells 0\nstruct: Frame_1\n    int: a 0\n    @int: p 0\n"
CTX = "struct: Ctx\n    @@: cells 0\n"

HEAD = "struct: Ctx\n    @@: cells 0\nstruct: Frame_1\n    int: a 0\nfnptr: Bridge_1 (@Ctx: e; @Frame_1: args) int\n"

FORMS = {
    # the address of a method of the unit as a value of a fnptr TYPE
    "address_of_method": (HEAD, "bridge:\n    @Ctx: e\n    @Frame_1: args\n    return: int\n    run:\n        return: 1\nprobe:\n    @Ctx: e\n    return: int\n    run:\n        Frame_1: lm_a\n        Bridge_1: p @bridge\\run\n        return: p(e, @lm_a)\n"),
    "address_cast": (HEAD, "bridge:\n    @Ctx: e\n    @Frame_1: args\n    return: int\n    run:\n        return: 1\nprobe:\n    @Ctx: e\n    return: @\n    run:\n        return: cast: (@) @bridge\\run\n"),
}


def main(argv):
    out = pathlib.Path(argv[0])
    parts = []
    for name, (declarations, methods) in FORMS.items():
        sizes = [len(text.encode("utf-8")) for text in (declarations, methods)]
        parts.append(f"== {name} {sizes[0]} {sizes[1]}\n".encode("utf-8"))
        parts.append(declarations.encode("utf-8") + methods.encode("utf-8"))
    out.write_bytes(b"".join(parts))
    print(len(FORMS), "forms")


if __name__ == "__main__":
    main(sys.argv[1:])
