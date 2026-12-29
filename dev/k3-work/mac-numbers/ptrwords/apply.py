"""A pointer to an Array of another shape is refused by the interpreter in the words of the translator (233; opus, 29 December).

The translator says «the Array does not take that shape: its written extents and the source's differ» where `@[3][2]int` takes the
address of a `[2][3]int`; the interpreter said «a place of this TYPE is not interpreted yet» (an input, a declaration) or «a pointer place
takes a pointer of its TYPE or 0» (an assignment, a result). Where both sides are pointers to Arrays of one element TYPE and the
interpreter's own rule of pointer TYPEs does not pass them, the shape is what differs: its words are said.

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over 232K)
"""

import pathlib
import sys

root = pathlib.Path(sys.argv[1])
path = root / "lmx-dev" / "kernel-3" / "kernel" / "interpreter.lm2"
text = path.read_text()

WORDS = '"the Array does not take that shape: its written extents and the source\'s differ"'


def swap(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


def found(start):
    """the one line that begins (after its indent) with `start`, whole"""
    got = [l for l in text.splitlines(keepends=True) if l.lstrip(" ").startswith(start)]
    assert len(got) == 1, (len(got), start)
    return got[0]


# 1. the question
head = lines(8, "state_type_type_to_int:") + lines(12, "state :@InterpreterState", "place :@KernelLmx", "given :@KernelLmx", "return: int")
swap(head, head + lines(12,
    "# 1 where both are pointers to Arrays of one element TYPE whose shapes the rule of pointer TYPEs does not pass",
    "shaped_apart:",
    "    wanted_to :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state place)",
    "    given_to :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state given)",
    "    if: wanted_to = 0 || given_to = 0 || Interpreter\\state_type_to_ref_lmx\\element(state wanted_to) != Interpreter\\state_type_to_ref_lmx\\element(state given_to)",
    "        return: 0",
    "    return: (cast: (int) (Interpreter\\state_type_type_to_int\\passes(state place given) = 0))"))

# 2. an input of a pointer TYPE: the record that cannot be made, with the words kept for the refusal that follows
line = found("if: value\\floating != 0 || (Interpreter\\state_type_to_int\\pointered(state value\\type) != 0 && Interpreter\\state_type_type_to_int\\passes(state type value\\type) = 0 && value\\magnitude != 0ULL)")
indent = len(line) - len(line.lstrip(" "))
swap(line, lines(indent,
    "if: Interpreter\\state_type_type_to_int\\shaped_apart(state type value\\type) != 0",
    "    state\\library_rule := " + WORDS,
    "    return: 0") + line)


# 3. a pointer place written, and a pointer result
for start, given in (
        ("if: value\\floating != 0 || (Interpreter\\state_type_to_int\\pointered(state value\\type) != 0 && Interpreter\\state_type_type_to_int\\passes(state type value\\type) = 0 && Interpreter\\", "value\\type"),
        ("if: result\\floating != 0 || (Interpreter\\state_type_to_int\\pointered(state result\\type) != 0 && Interpreter\\state_type_type_to_int\\passes(state type result\\type) = 0", "result\\type")):
    line = found(start)
    indent = len(line) - len(line.lstrip(" "))
    swap(line, lines(indent,
        "if: Interpreter\\state_type_type_to_int\\shaped_apart(state type %s) != 0" % given,
        "    return: Interpreter\\state_rule_to_int\\refuse(state " + WORDS + ")") + line)
path.write_text(text)
print("a pointer of another shape is refused in the translator's words")
