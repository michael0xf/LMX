#!/usr/bin/env python3
# user operators, step 1 (examples, 26 December 2026; opus): `sys.operators:` describes the program's own operators to the translator (LMX_semantics :623) and nothing of it runs: before, its
# records were read as calls of the code of the root. Over 18faae8e54. Usage: apply_1.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (name, old, text.count(old))
    texts[name] = text.replace(old, new)


lay("walk.lm2", """            statement_told:
                # A `test:` AMONG THE STATEMENTS""", """            statement_told:
                # `sys.operators:` describes the program's own operators to the translator (LMX_semantics :623): nothing of it goes into the C
                if: Printer\\arena_place\\field(state\\arena slot) = Printer\\field\\frame
                    described :@KernelLmx Names\\arena_slot\\lookup(state\\arena slot)
                    if: described != 0 && Printer\\arena_name_word\\equals(state\\arena described "sys.operators") != 0
                        return: 0
                # A `test:` AMONG THE STATEMENTS""")

lay("interpreter.lm2", """                # a check is the build's: its phase runs it, and nothing is done where the line is reached
""", """                # `sys.operators:` describes the program's own operators (LMX_semantics :623): nothing of it is run
                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "sys.operators") != 0
                    return: Interpreter\\flows\\next
                # a check is the build's: its phase runs it, and nothing is done where the line is reached
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
