#!/usr/bin/env python3
# `length` of a plain number that is an element of an Array, `length(a[0])`: the translator wrote `->length` on a double and the C did not compile. It now refuses in the words
# the interpreter already says (opus, 27 December). Over release 225 (or 226).   python3 -B apply.py TREE   (walk.lm2)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert t.count(old) == count, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("walk.lm2", [(
    '''                return: (cast: (int) (held != 0 && Records\\value\\type_of(held) = Types\\arena_to_ref_lmx\\structure(arena)))
        ---
        state_pointer_value_to_int:
''', '''                return: (cast: (int) (held != 0 && Records\\value\\type_of(held) = Types\\arena_to_ref_lmx\\structure(arena)))
            # 1 where the element at cell is a plain number (a double, an int, a char): it has no length
            number:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena cell) != Printer\\field\\square
                    return: 0
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 0
                kept_callee :@KernelLmx state\\callee
                kept_wanted :@KernelLmx state\\wanted
                outcome :int Walk\\state_slot_out_to_int\\type(state cell shown)
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                if: outcome != 0 || shown\\type = 0
                    return: 0
                return: Walk\\arena_type_to_int\\number(arena shown\\type)
        ---
        state_pointer_value_to_int:
''', 1), (
    '''                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && (length_bare != 0 ||''', '''                    if: Walk\\lmx_text_to_int\\among(name "length") != 0 && Walk\\state_element_to_int\\number(state operands) != 0
                        return: Walk\\state_form_to_int\\note(state "a length of what is no Array and no pointer to a Structure" 0)
                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && (length_bare != 0 ||''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a length of a number that is an element of an Array is refused")
