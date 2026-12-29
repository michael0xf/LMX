#!/usr/bin/env python3
# THE SIGNS AND `[*]` OVER ARRAYS WHOSE EXTENT IS NOT WRITTEN (mac-numbers, 28 December): a slice `a[0:2]` or an `[]T` beside an Array of a written shape was refused by
# the interpreter as "the sizes of the axes ... do not agree": it compared the extents written in the TYPE, and an open axis says none. It compares the extents the
# Arrays have: the written one, else the count of the elements by the other axis. The translator takes written shapes alone and refuses the rest by words.
#   python3 -B apply.py TREE   (interpreter.lm2; over 231, which holds examples' array-operators)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
K = tree / "lmx-dev/kernel-3/kernel"


def edit(name, pairs):
    p = K / name
    t = p.read_bytes().decode("utf-8")
    ends = "\r\n" if "\r\n" in t else "\n"
    t = t.replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:100], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


actual = r'''        state_array_actual_to_size_t:
            state :@InterpreterState
            type :@KernelLmx
            object :@KernelLmx
            axis :size_t
            return: size_t
            # the extent of the axis of an Array: the written one; where it is not written (`[]T`, a slice) the count of the elements, by the other axis of a matrix
            # where that one is written; 0 where neither is
            extent:
                written :size_t Interpreter\state_array_axis_to_size_t\extent(state type axis)
                if: written != 0U
                    return: written
                ranks :size_t Interpreter\state_array_axis_to_size_t\rank(state type 0U)
                if: ranks = 1U
                    return: length(object)
                if: ranks = 2U
                    other :size_t Interpreter\state_array_axis_to_size_t\extent(state type 1U - axis)
                    if: other != 0U
                        return: length(object) / other
                return: 0U
        ---
        state_array_element_to_int:
            state :@InterpreterState
            element :@KernelLmx
'''

edit("interpreter.lm2", [
    (r'''        state_array_element_to_int:
            state :@InterpreterState
            element :@KernelLmx
''', actual),
    (r'''                        if: Interpreter\state_array_axis_to_size_t\extent(state left\type axis) != Interpreter\state_array_axis_to_size_t\extent(state right\type axis)
''', r'''                        if: Interpreter\state_array_actual_to_size_t\extent(state left\type one axis) != Interpreter\state_array_actual_to_size_t\extent(state right\type two axis)
'''),
    (r'''                rows :size_t 1U
                inner :size_t Interpreter\state_array_axis_to_size_t\extent(state left\type 0U)
                if: rank_one = 2U
                    rows := inner
                    inner := Interpreter\state_array_axis_to_size_t\extent(state left\type 1U)
                columns :size_t 1U
                if: rank_two = 2U
                    columns := Interpreter\state_array_axis_to_size_t\extent(state right\type 1U)
                if: inner != Interpreter\state_array_axis_to_size_t\extent(state right\type 0U)
''', r'''                rows :size_t 1U
                left_object :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) left\magnitude))
                right_object :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) right\magnitude))
                inner :size_t Interpreter\state_array_actual_to_size_t\extent(state left\type left_object 0U)
                if: rank_one = 2U
                    rows := inner
                    inner := Interpreter\state_array_actual_to_size_t\extent(state left\type left_object 1U)
                columns :size_t 1U
                if: rank_two = 2U
                    columns := Interpreter\state_array_actual_to_size_t\extent(state right\type right_object 1U)
                if: inner != Interpreter\state_array_actual_to_size_t\extent(state right\type right_object 0U)
'''),
])
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: the interpreter compares the extents the Arrays have, not those their TYPEs write")
