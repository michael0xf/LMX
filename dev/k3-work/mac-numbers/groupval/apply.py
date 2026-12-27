#!/usr/bin/env python3
# A written group as a value where data is due (opus: results and values of groups, both roads; for 225): `count(((1 2 3)))`, `receive((1 2) 4)`, `present(())`, `length(((3 7)))`.
# A DATA consumer reads it as data (LMX_semantics :851): a pointer input takes the written Structure's address, `length` its fields' number. A numeric consumer refuses it as before.
#   python3 -B apply.py TREE   (over release 224: walk, interpreter)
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
    '''        state_written_group_to_ref_lmx:
''', '''        state_data_group_to_ref_lmx:
            state :@WalkState
            cell :@@
            return: @KernelLmx
            # the written Structure that stands as data at cell: a group, single wrappers removed, of several fields or of none, whose fields are written values and such groups; 0 else
            written:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena cell) != Printer\\field\\group
                    return: 0
                held :@KernelLmx (cast: (@KernelLmx) cell@)
                while: length(held) = 1U && Printer\\arena_place\\field(arena (cast: (@@) held\\storage)) = Printer\\field\\group
                    held := (cast: (@KernelLmx) ((cast: (@@) held\\storage))[0])
                if: length(held) = 1U || Walk\\state_data_group_to_int\\members(state held) < 0
                    return: 0
                return: held
        ---
        state_data_group_to_int:
            state :@WalkState
            held :@KernelLmx
            return: int
            # the number of fields of a group of written values, -1 where a field is anything else
            members:
                arena :@KernelArena state\\arena
                # a group of literals may stand as one dense Array record: its members are its elements
                if: Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: (cast: (int) (length(held)))
                cells :@@ (cast: (@@) held\\storage)
                found :int 0
                at :size_t 0U
                while: at < length(held)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    if: kind = Printer\\field\\comment || kind = Printer\\field\\mark || kind = Printer\\field\\string_mark
                        at := at + 1U
                        continue
                    if: kind = Printer\\field\\group
                        if: Walk\\state_data_group_to_int\\members(state (cast: (@KernelLmx) (cells + at)@)) < 0
                            return: -1
                    else:
                        if: kind != Printer\\field\\record && kind != Printer\\field\\literal
                            return: -1
                    found := found + 1
                    at := at + 1U
                return: found
        ---
        state_written_group_to_ref_lmx:
''', 1), (
    '''            routed_into:
                arena :@KernelArena state\\arena
                if: into = 0
                    return: 1
''', '''            routed_into:
                arena :@KernelArena state\\arena
                if: into = 0
                    return: 1
                # a written group into a pointer place is data: the place takes its address
                if: Walk\\arena_type_to_int\\pointer(arena into) != 0 && Walk\\state_data_group_to_ref_lmx\\written(state value) != 0
                    return: 1
''', 1), (
    '''                    if: Walk\\lmx_text_to_int\\among(name "length") != 0
                        length_kept :@KernelLmx state\\wanted
''', '''                    # `length` of a written group reads it as data: the number of its fields
                    if: Walk\\lmx_text_to_int\\among(name "length") != 0
                        counted_group :@KernelLmx Walk\\state_data_group_to_ref_lmx\\written(state operands)
                        if: counted_group != 0
                            if: LowerOut\\text_number_to_int\\write(text (cast: (size_t) Walk\\state_data_group_to_int\\members(state counted_group))) != 0 || LowerOut\\text_char_to_int\\put(text 'U') != 0
                                return: 2
                            return: 0
                    if: Walk\\lmx_text_to_int\\among(name "length") != 0
                        length_kept :@KernelLmx state\\wanted
''', 1)])

edit("walk.lm2", [(
    '''                        closes :int Walk\\state_into_value_text_to_int\\opening(state formal_into (cast: (@@) values[at]) text formal_name 0)
                        if: closes < 0
                            return: 2
                        named_part :int Walk\\state_slot_text_to_int\\node(state values[at] text)
                        if: named_part != 0
''', '''                        # a written group for a pointer input is data: the input takes the address of the written Structure, read from the graph
                        given_data :@KernelLmx 0
                        if: formal_into != 0 && Walk\\arena_type_to_int\\pointer(arena formal_into) != 0
                            given_data := Walk\\state_data_group_to_ref_lmx\\written(state (cast: (@@) values[at]))
                        closes :int 0
                        if: given_data = 0
                            closes := Walk\\state_into_value_text_to_int\\opening(state formal_into (cast: (@@) values[at]) text formal_name 0)
                        if: closes < 0
                            return: 2
                        named_part :int 0
                        if: given_data != 0
                            named_part := Walk\\state_owner_text_to_int\\graph_node(state given_data text)
                        else:
                            named_part := Walk\\state_slot_text_to_int\\node(state values[at] text)
                        if: named_part != 0
''', 1)])

# an empty group handed in such a statement is typed as the others of its kind (a pointer); written anywhere else, the emission still refuses it
edit("walk.lm2", [(
    '''                    if: state\\piece_statement != 0 && length(inner) != 0U
                        held :@KernelLmx Types\\arena_item\\pointer(state\\arena Types\\arena_to_ref_lmx\\size(state\\arena))
''', '''                    if: state\\piece_statement != 0
                        held :@KernelLmx Types\\arena_item\\pointer(state\\arena Types\\arena_to_ref_lmx\\size(state\\arena))
''', 1)])

# the line that asks for the header differs between release 224 and 225 (mac-sonnet's under-address puts `bare_node` first): a dense group record has no TYPE, so it is asked for in both
described_line = "Interpreter\\state_type_to_int\\header(state counted\\type) = 0 && Interpreter\\state_type_to_ref_lmx_record\\described(state counted\\type) = 0\n"
in_225 = "bare_node :int 0" in (K / "interpreter.lm2").read_text(encoding="utf-8")
bare_first = "bare_node = 0 && " if in_225 else ""
bare_old = "                    if: " + bare_first + described_line
bare_new = ("                    # a bare pointer (`items :@`, `data :lmx`) has the length that the record at the address carries, as the translator reads it (fable_pc, 25 December)\n"
            "                    bare_held :int (cast: (int) ((counted\\type = Types\\arena_to_ref_lmx\\pointer(arena) || counted\\type = Types\\arena_to_ref_lmx\\lmx_pointer(arena)) && counted\\magnitude != 0ULL))\n"
            "                    if: " + bare_first + "bare_held = 0 && " + described_line)

edit("interpreter.lm2", [(
    '''                            if: Interpreter\\state_group_position_to_int\\piece_input(state callee\\parent target) != 0 && (Interpreter\\state_slot_to_int\\code_like(state valued) != 0 || ''',
    '''                            # a written group of values is data, never a piece of code
                            if: Walk\\state_data_group_to_ref_lmx\\written(walking valued) = 0 && Interpreter\\state_group_position_to_int\\piece_input(state callee\\parent target) != 0 && (Interpreter\\state_slot_to_int\\code_like(state valued) != 0 || ''', 1), (
    '''                                if: passed != 0
                                    Interpreter\\state_value_object_to_int\\handed(state state\\answer passed)
                                else:
                                    flow := Interpreter\\state_slot_to_int\\computed(state valued)
''',
    '''                                # a written group given to an input is data: the input takes the address of the written Structure (LMX_semantics :851), not a copy of its Array
                                group_given :@KernelLmx Walk\\state_data_group_to_ref_lmx\\written(walking valued)
                                if: group_given != 0
                                    passed := 0
                                if: passed != 0
                                    Interpreter\\state_value_object_to_int\\handed(state state\\answer passed)
                                else:
                                    if: group_given != 0
                                        written_address :@StaticValue state\\answer
                                        written_address\\state := Static\\states\\known
                                        written_address\\negative := 0
                                        written_address\\floating := 0
                                        written_address\\exponent := 0
                                        written_address\\type := Types\\arena_to_ref_lmx\\pointer(arena)
                                        written_address\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) group_given))
                                    else:
                                        flow := Interpreter\\state_slot_to_int\\computed(state valued)
''', 1), (
    '''                # `length(p)` of a pointer to a Structure that the arena holds: how many children it has
                if: Printer\\arena_name_word\\equals(arena word "length") != 0 && length(holder) = 1U && Interpreter\\state_slot_to_ref_byte\\arrayed(state (cast: (@@) holder\\storage)) = 0
''', '''                # `length` of a written group reads it as data: the number of its fields
                if: Printer\\arena_name_word\\equals(arena word "length") != 0 && length(holder) = 1U
                    counted_walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: counted_walking != 0
                        counted_group :@KernelLmx Walk\\state_data_group_to_ref_lmx\\written(counted_walking (cast: (@@) holder\\storage))
                        if: counted_group != 0
                            tally :@StaticValue state\\answer
                            tally\\state := Static\\states\\known
                            tally\\negative := 0
                            tally\\floating := 0
                            tally\\exponent := 0
                            tally\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "size_t" 6U))
                            tally\\magnitude := (cast: (ulonglong) Walk\\state_data_group_to_int\\members(counted_walking counted_group))
                            return: Interpreter\\flows\\next
                # `length(p)` of a pointer to a Structure that the arena holds: how many children it has
                if: Printer\\arena_name_word\\equals(arena word "length") != 0 && length(holder) = 1U && Interpreter\\state_slot_to_ref_byte\\arrayed(state (cast: (@@) holder\\storage)) = 0
''', 1), (
    bare_old, bare_new, 1), (
    '''                    if: (Arena\\arena_address\\held_value(arena whole) = 0 && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) = 0) || Arena\\arena_address\\in_array(arena whole) != 0
''', '''                    # a group of literals stands as one dense record, a header with its length and no TYPE before it: a bare pointer to it is held by the arena
                    if: (Arena\\arena_address\\held_value(arena whole) = 0 && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) = 0 && (bare_held = 0 || Arena\\arena_address\\held_address(arena whole) = 0)) || Arena\\arena_address\\in_array(arena whole) != 0
''', 1)])

if (here / "ACCEPTANCE-ROWS.tsv").exists():
    shutil.copytree(here / "tests", tree / "lmx-dev/kernel-3/tests", dirs_exist_ok=True)
    table = tree / "tools/lmx_dev/acceptance_cases.tsv"
    if table.exists():
        rows = table.read_bytes()
        for row in (here / "ACCEPTANCE-ROWS.tsv").read_bytes().splitlines(keepends=True):
            if b"\n" + row.split(b"\t")[0] + b"\t" not in rows:
                rows += row
        table.write_bytes(rows)
print("applied: a written group is data for a pointer and for length")
