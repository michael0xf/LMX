#!/usr/bin/env python3
# native_row (red in the table of 224): a signature written inside a group, `Callee_Entry :: @(NativeRowCheck\callee_data)`, was taken for a method of a bare `@` field and its
# signature asked from the group around it (0 inputs). The group around is taken only where the shape is no header: a header holds declarations and `return: TYPE` alone, a method
# holds code.
#   python3 -B apply.py TREE   (over the join of 224, or 223 with sigorder/apply.py; stops if a block is not there)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
assert "state_holder_to_int_header" not in t, "applied already"


def once(old, new):
    global t
    assert t.count(old) == 1, (old[:120], t.count(old))
    t = t.replace(old, new)


once('''                if: shape\\parent != 0 && Walk\\state_group_to_int\\declares_result(state shape\\parent) != 0
                    above_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) shape\\parent))
                    if: above_name = 0 || Printer\\arena_name_word\\equals(arena above_name "::") = 0
                        shape := shape\\parent
''', '''                # the method of a bare `@` field has its group's signature; a header (a signature by `::`, `@(path)` to a group that only declares) stands for itself
                if: shape\\parent != 0 && Walk\\state_group_to_int\\declares_result(state shape\\parent) != 0 && Walk\\state_holder_to_int_header\\only(state shape) = 0
                    shape := shape\\parent
''')
once('''        ---
        state_holder_lines_to_int:
''', '''        ---
        state_holder_to_int_header:
            state :@WalkState
            holder :@KernelLmx
            return: int
            # 1 where the Structure is a header: declarations, blocks of one TYPE, `const:`, `required:`, `context:`, `throws:` and `return: TYPE`, no code
            only:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame
                        head :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        held :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                        if: head = 0
                            return: 0
                        if: Printer\\arena_name_word\\equals(arena head "return") != 0
                            if: length(held) != 1U
                                return: 0
                            child :@@ (cast: (@@) held\\storage)
                            kind :int Printer\\arena_place\\field(arena child)
                            child_word :@KernelLmx Names\\arena_slot\\lookup(arena child)
                            typed :int (cast: (int) (kind = Printer\\field\\composite))
                            if: kind = Printer\\field\\atom && child_word != 0 && Types\\arena_spelling\\system(arena child_word) != 0
                                typed := 1
                            if: kind = Printer\\field\\frame && child_word != 0 && Printer\\arena_name_word\\equals(arena child_word "@") != 0
                                typed := 1
                            if: typed = 0
                                return: 0
                        else: if: Printer\\arena_name_word\\equals(arena head "const") = 0 && Printer\\arena_name_word\\equals(arena head "required") = 0 && Printer\\arena_name_word\\equals(arena head "context") = 0 && Printer\\arena_name_word\\equals(arena head "throws") = 0 && Printer\\arena_name\\composite(arena head) = 0 && Types\\arena_spelling\\system(arena head) = 0 && ((cast: (@char) head\\storage))[0] != '@'
                            return: 0
                    at := at + 1U
                return: 1
        ---
        state_holder_lines_to_int:
''')
p.write_bytes(t.replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    rows = table.read_bytes()
    for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
        if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
            rows += row
    table.write_bytes(rows)
print("applied: a header stands for itself")
