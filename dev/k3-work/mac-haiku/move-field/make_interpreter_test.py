#!/usr/bin/env python3
# dev/k3-work/mac-haiku/move-field/make_interpreter_test.py (mac-haiku, 25 December 2026): the interpreter side of the ten-plus-five moveField cases.
# Each case program (cases/mfNN.lm2) is read as a text, without its include, import and comment lines, and checked by the interpreter with the harness
# of interpreter_forest.lm2 (the head of that file is copied: its text_expected method takes the text, the expected value and the words of a refusal).
# The answer is the same as the compiled one: the value 0, or the words of the refusal. The table of the cases is in rows.tsv.
#
#   python3 make_interpreter_test.py <kernel-3 tests folder with interpreter_forest.lm2>  > tests/interpreter_movefield.lm2

import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
CASES = HERE / "cases"

# the words of the refusal of each case that the table marks refused (the same words as the compiled program's refusal)
WORDS = {
    "MF07": "a move of a field held twice in its former parent",
    "MF08": "a move of a field into itself or into a descendant",
    "MF09": "a move of a field into itself or into a descendant",
    "MF10": "a move of a field past the length of its new parent",
    "MF11": "a move of a field past the length of its new parent",
    "MF12": "a dereference of a null pointer",
    "MF14": "moveField takes three arguments: the Structure, its new Parent and the index",
}


def text_of(path):
    lines = []
    for line in path.read_text(encoding="utf-8").split("\n"):
        stripped = line.strip()
        if stripped.startswith("#") or stripped.startswith("include:") or stripped == "import: @layout" or stripped == "":
            continue
        lines.append(line)
    text = "\n".join(lines) + "\n"
    if '"' in text or re.search(r"\\[nt\"]", text.replace("\\n", "")):
        sys.exit(f"{path.name}: a quote or an escape in the text; nothing is written")
    return text


def literal(text):
    # a backslash inside an LMX string is written doubled (the existing tests: "Model\\a"), then a line break as \n
    return '"' + text.replace("\\", "\\\\").replace("\n", "\\n") + '"'


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: make_interpreter_test.py <kernel-3 tests folder with interpreter_forest.lm2>")
    forest = pathlib.Path(sys.argv[1]) / "interpreter_forest.lm2"
    head = forest.read_text(encoding="utf-8").split("\n")
    run_at = head.index("    run:")
    header = [line.replace("InterpreterForest", "InterpreterMoveField") for line in head[: run_at + 1]]
    out = header
    out.append("        # every case through the interpreter: each prints its own name, a wrong answer counts once, and the exit is the number of wrong answers")
    out.append("        bad :int 0")
    for path in sorted(CASES.glob("mf*.lm2"), key=lambda p: int(re.search(r"\d+", p.stem).group())):
        case = path.stem.upper()
        words = WORDS.get(case)
        argument = literal(words) if words is not None else "0"
        out.append(f"        # {case}: {'refused: ' + words if words else 'the value 0'}")
        out.append(f"        if: InterpreterMoveField\\text_expected\\gives({literal(text_of(path))}, 0ULL, {argument}) = 0")
        out.append(f'            c.printf("case {case} as expected\\n")')
        out.append("        else:")
        out.append(f'            c.printf("case {case} DIFFERENT\\n")')
        out.append("            bad := bad + 1")
    out.append("        return: bad")
    out.append("end: InterpreterMoveField")
    print("\n".join(out))


if __name__ == "__main__":
    main()
