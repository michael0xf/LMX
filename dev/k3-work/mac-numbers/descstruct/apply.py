#!/usr/bin/env python3
# `sys.descriptor(S)` of a Structure value (opus, 28 December; «For an ordinary Structure or Array instance ... the addresses of the header fields»): a declared Structure by its
# name, or a pointer to one, goes the road of an Array value (descriptor/); a `lmx` that holds a system TYPE stays as it was. At the interpreter a value of TYPE lmx that is a
# Structure and no system TYPE takes the header road too.
#   python3 -B apply.py TREE   (walk.lm2, interpreter.lm2; over release 228, after descriptor/)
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
        assert t.count(old) == count, (name, old[:80], t.count(old))
        t = t.replace(old, new)
    p.write_bytes(t.replace("\n", ends).encode("utf-8"))


edit("walk.lm2", [
    # a declared Structure by its name is the Structure itself: its name is not typed as a value (that would be a call of its block)
    ('''                    given :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: given = 0
                        return: 1
                    shaped :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage) given)
''', '''                    if: Walk\\state_slot_to_ref_lmx_instance\\named(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)) != 0
                        headed :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "value_header_to_ref_lmx" "made")
                        if: headed = 0
                            return: Walk\\state_form_to_int\\note(state "the sys operations are not written in this slice" 0)
                        out\\sort := Operations\\sorts\\value
                        out\\type := Walk\\state_group_to_ref_lmx\\result(state Walk\\method_group_to_ref_lmx\\of(state headed))
                        return: 0
                    given :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: given = 0
                        return: 1
                    shaped :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage) given)
''', 1),
    # and its call is written whole here: the graph node of the Structure is the actual
    ('''                        change_call := Walk\\state_text_text_to_ref_lmx\\library(state "Records" "described_to_ref_lmx")
''', '''                        of_named :@KernelLmx 0
                        if: length(holder) = 1U
                            of_named := Walk\\state_slot_to_ref_lmx_instance\\named(state operands)
                        if: of_named != 0
                            heading_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Arrays" "value_header_to_ref_lmx" "made")
                            if: heading_call = 0
                                return: Walk\\state_form_to_int\\note(state "sys.descriptor" "A call of sys.descriptor is not written yet: the Arrays library method is missing.")
                            kept_heading :@KernelLmx state\\callee
                            state\\callee := heading_call
                            named_heading :int Walk\\state_slot_text_to_int\\named_path(state 0 text)
                            state\\callee := kept_heading
                            if: named_heading != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                                return: 2
                            node_said :int Walk\\state_owner_text_to_int\\graph_node(state of_named text)
                            if: node_said != 0
                                return: node_said
                            return: (cast: (int) (LowerOut\\text_char_to_int\\put(text ')') != 0)) * 2
                        change_call := Walk\\state_text_text_to_ref_lmx\\library(state "Records" "described_to_ref_lmx")
''', 1),
    # the TYPE of the call
    ('''                    # an Array value: the three addresses of its header
                    if: given\\type != 0 && Walk\\arena_type_to_int\\array(arena given\\type) != 0 && Walk\\arena_type_to_int\\pointer(arena given\\type) = 0
''', '''                    # an Array value, or a Structure value: the three addresses of its header
                    if: Walk\\state_slot_type_to_int_instance\\described(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage) given\\type) != 0
''', 1),
    # the call written
    ('''                            if: seen_value = 0 && of_value\\type != 0 && Walk\\arena_type_to_int\\array(arena of_value\\type) != 0 && Walk\\arena_type_to_int\\pointer(arena of_value\\type) = 0
''', '''                            if: seen_value = 0 && Walk\\state_slot_type_to_int_instance\\described(state operands of_value\\type) != 0
''', 1),
    # the Model of a bare place that takes it
    ('''                if: Walk\\lmx_text_to_int\\among(word "sys.descriptor") != 0 && length(node) = 1U && Walk\\state_array_of_to_ref_lmx\\of(state cells) != 0
''', '''                if: Walk\\lmx_text_to_int\\among(word "sys.descriptor") != 0 && length(node) = 1U && (Walk\\state_array_of_to_ref_lmx\\of(state cells) != 0 || Walk\\state_slot_type_to_int_instance\\described(state cells 0) != 0)
''', 1),
    ('''        state_array_of_to_ref_lmx:
''', '''        # the declared Structure that the cell names, where it is a bare name of one; 0 otherwise
        state_slot_to_ref_lmx_instance:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            named:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\atom
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: word = 0
                    return: 0
                kept_named :int state\\named
                kept_wanted :@KernelLmx state\\wanted
                kept_found :@KernelLmx state\\found
                # a place of the method or of an owner that bears the name is read first: it is no Structure name then
                state\\wanted := word
                state\\found := 0
                local :int Walk\\state_to_int\\find(state)
                state\\wanted := kept_wanted
                state\\found := kept_found
                met :@KernelLmx 0
                if: local != 1
                    met := Walk\\state_name_to_ref_lmx\\structure(state word)
                state\\named := kept_named
                return: met
        ---
        state_slot_type_to_int_instance:
            state :@WalkState
            slot :@@
            # the TYPE of the value as the walk tells it, or 0
            type :@KernelLmx
            return: int
            # 1 where `sys.descriptor` of the cell takes the header road: an Array by value, a declared Structure named, `@` of one, or a pointer to a Structure
            described:
                arena :@KernelArena state\\arena
                seen :@KernelLmx type
                if: seen = 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\atom && Names\\arena_slot\\lookup(arena slot) != 0
                    kept_wanted :@KernelLmx state\\wanted
                    kept_found :@KernelLmx state\\found
                    state\\wanted := Names\\arena_slot\\lookup(arena slot)
                    state\\found := 0
                    if: Walk\\state_to_int\\find(state) = 1
                        seen := state\\found
                    state\\wanted := kept_wanted
                    state\\found := kept_found
                if: seen != 0 && Walk\\arena_type_to_int\\array(arena seen) != 0 && Walk\\arena_type_to_int\\pointer(arena seen) = 0
                    return: 1
                if: seen != 0 && Walk\\arena_type_to_int\\pointer(arena seen) != 0
                    target :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena seen)
                    if: target != 0 && Walk\\arena_type_to_int\\structure(arena target) != 0
                        return: 1
                if: Walk\\state_slot_to_ref_lmx_instance\\named(state slot) != 0
                    return: 1
                # `@Held`
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena slot) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "@") != 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    return: (cast: (int) (Walk\\state_slot_to_ref_lmx_instance\\named(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)) != 0))
                return: 0
        ---
        state_array_of_to_ref_lmx:
''', 1),
])

edit("interpreter.lm2", [
    ('''                    headed_of :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state (cast: (@@) holder\\storage))
''', '''                    of_name :@@ (cast: (@@) holder\\storage)
                    if: Printer\\arena_place\\field(arena of_name) = Printer\\field\\atom && Names\\arena_slot\\lookup(arena of_name) != 0 && Interpreter\\state_slot_to_ref_byte\\arrayed(state of_name) = 0
                        seeking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                        if: seeking = 0
                            return: Interpreter\\flows\\memory
                        declared_one :@KernelLmx Walk\\state_slot_to_ref_lmx_instance\\named(seeking of_name)
                        if: declared_one != 0
                            header_of_one :@KernelLmx (cast: (@KernelLmx) Arrays\\value_header_to_ref_lmx\\made(declared_one))
                            given_one :@StaticValue state\\answer
                            given_one\\state := Static\\states\\known
                            given_one\\negative := 0
                            given_one\\floating := 0
                            given_one\\exponent := 0
                            given_one\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                            given_one\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) header_of_one))
                            return: Interpreter\\flows\\next
                    headed_of :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state (cast: (@@) holder\\storage))
''', 1),
    ('''                    pointed_type :@byte (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))
                    if: Records\\value\\type_of(pointed_type) != Types\\arena_to_ref_lmx\\meta(arena)
''', '''                    pointed_type :@byte (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))
                    # a Structure that is no system TYPE: the three addresses of its header
                    if: Records\\value\\type_of(pointed_type) = Types\\arena_to_ref_lmx\\structure(arena)
                        of_structure :@KernelLmx (cast: (@KernelLmx) Arrays\\value_header_to_ref_lmx\\made((cast: (@KernelLmx) pointed_type)))
                        state\\answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) of_structure))
                        return: Interpreter\\flows\\next
                    if: Records\\value\\type_of(pointed_type) != Types\\arena_to_ref_lmx\\meta(arena)
''', 1),
    ('''                    if: state\\answer\\type != Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U)) || state\\answer\\magnitude = 0ULL
                        return: Interpreter\\state_rule_to_int\\refuse(state "sys.descriptor of a value is not interpreted yet")
''', '''                    # a pointer to a Structure: the Structure it holds the address of
                    if: state\\answer\\type != 0 && state\\answer\\magnitude != 0ULL && Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0
                        through_fields :@KernelTypeFields (cast: (@KernelTypeFields) state\\answer\\type\\storage)
                        through :@KernelLmx (cast: (@KernelLmx) (through_fields\\target)@)
                        if: through != 0 && Walk\\arena_type_to_int\\structure(arena through) != 0
                            of_pointed :@KernelLmx (cast: (@KernelLmx) Arrays\\value_header_to_ref_lmx\\made((cast: (@KernelLmx) (cast: (uintptr_t) state\\answer\\magnitude))))
                            state\\answer\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                            state\\answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) of_pointed))
                            return: Interpreter\\flows\\next
                    if: state\\answer\\type != Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U)) || state\\answer\\magnitude = 0ULL
                        return: Interpreter\\state_rule_to_int\\refuse(state "sys.descriptor of a value is not interpreted yet")
''', 1),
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
print("applied: sys.descriptor of a Structure value")
