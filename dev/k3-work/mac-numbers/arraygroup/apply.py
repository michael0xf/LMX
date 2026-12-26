#!/usr/bin/env python3
# Inputs written as a group under one Array TYPE, `[]int: a b` (cloud-sonnet-2: 8 programs on «an input of the group has no TYPE text»): each is an Array formal like `a :[]int`,
# written `lm_in_a :@KernelLmx` in the header and copied into the method's own Array.
# The interpreter's road is not mended: the program's carried text writes the group `[]int(a, b)`, which reads back as one glued value (the names are no inputs there).
#   python3 -B apply.py TREE   (over kernel 223; stops if a block is not there)
import pathlib, shutil, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1])
p = tree / "lmx-dev/kernel-3/kernel/walk.lm2"
t = p.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
assert "state_word_to_ref_lmx_arrayed" not in t, "applied already"


def once(old, new):
    global t
    assert t.count(old) == 1, (old[:120], t.count(old))
    t = t.replace(old, new)


# the header: an input of a block headed by an Array TYPE is an Array formal
once('''                    if: state\\want_head = 0
                        array_of := Walk\\state_formal_to_ref_lmx\\declared(state state\\want_cell)
''', '''                    if: state\\want_head = 0
                        array_of := Walk\\state_formal_to_ref_lmx\\declared(state state\\want_cell)
                    else:
                        array_of := Walk\\state_head_to_ref_lmx\\arrayed(state state\\want_head)
''')
# the body: its own Array, copied from the caller's
once('''                    input_cell :@@ state\\want_cell
                    state\\want_on := 0
                    state\\want_name := 0
                    index := index + 1U
                    if: input_cell = 0
                        continue
''', '''                    input_cell :@@ state\\want_cell
                    input_head :@KernelLmx state\\want_head
                    state\\want_on := 0
                    state\\want_name := 0
                    index := index + 1U
                    if: input_cell = 0
                        continue
''')
once('''                    listed :@KernelLmx Walk\\state_formal_to_ref_lmx\\declared(state input_cell)
                    if: listed = 0 || Walk\\arena_type_to_int\\array(arena listed) = 0 || Walk\\arena_type_to_int\\pointer(arena listed) != 0
                        continue
                    # a declaration cell is read by its parts with the TYPE given; a record holds its own TYPE
                    if: Printer\\arena_place\\field(arena input_cell) = Printer\\field\\declaration
                        state\\array_kind := listed
''', '''                    listed :@KernelLmx Walk\\state_formal_to_ref_lmx\\declared(state input_cell)
                    # a member of a block headed by an Array TYPE, `[]int: a b`, takes the head's
                    headed_array :int 0
                    if: listed = 0 && input_head != 0
                        listed := Walk\\state_head_to_ref_lmx\\arrayed(state input_head)
                        headed_array := 1
                    if: listed = 0 || Walk\\arena_type_to_int\\array(arena listed) = 0 || Walk\\arena_type_to_int\\pointer(arena listed) != 0
                        continue
                    # a declaration cell is read by its parts with the TYPE given; a record holds its own TYPE
                    if: headed_array != 0 || Printer\\arena_place\\field(arena input_cell) = Printer\\field\\declaration
                        state\\array_kind := listed
''')
once('''                if: kind != 0 && square = 0 && written_literal = 0
                    # a declaration cell: its value is the square among its children, whose cells are the elements
''', '''                if: kind != 0 && square = 0 && written_literal = 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\declaration
                    # a declaration cell: its value is the square among its children, whose cells are the elements
''')
# the signature rows name the Array of a head too
once('''                    if: state\\want_cell != 0 && state\\want_head != 0
                        head_text :@LowerText LowerOut\\to_ref_text\\new()
''', '''                    of_head :@KernelLmx 0
                    if: state\\want_cell != 0 && state\\want_head != 0
                        of_head := Walk\\state_head_to_ref_lmx\\arrayed(state state\\want_head)
                    if: of_head != 0
                        if: Walk\\state_type_line_to_int\\classed(state of_head line) != 0
                            return: 1
                    if: state\\want_cell != 0 && state\\want_head != 0 && of_head = 0
                        head_text :@LowerText LowerOut\\to_ref_text\\new()
''')
# the Array TYPE a head names, 0 for another
once('''        state_head_to_ref_lmx:
''', '''        state_word_to_ref_lmx_arrayed:
            state :@WalkState
            word :@KernelLmx
            return: @KernelLmx
            arrayed:
                arena :@KernelArena state\\arena
                status :int 0
                into :@KernelLmx Walk\\state_view_to_ref_lmx\\classify(state word @status 0 0 Walk\\state_head_to_ref_lmx\\base(state word))
                if: status != 0 || into = 0 || Walk\\arena_type_to_int\\array(arena into) = 0 || Walk\\arena_type_to_int\\pointer(arena into) != 0
                    return: 0
                return: into
        ---
        state_head_to_ref_lmx:
''')
t = t.replace("Walk\\state_head_to_ref_lmx\\arrayed(", "Walk\\state_word_to_ref_lmx_arrayed\\arrayed(")
p.write_bytes(t.replace("\n", ends).encode("utf-8"))
if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    rows = table.read_bytes()
    for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
        if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
            rows += row
    table.write_bytes(rows)
print("applied: inputs under one Array TYPE")
