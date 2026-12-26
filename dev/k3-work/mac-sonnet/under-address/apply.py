# apply.py KERNELFOLDER (26 December 2026, mac-sonnet; over 222 and the Array shares of texts). walk.lm2, interpreter.lm2.
# `length(F[0])` and `length(@(F[0]))`, where the element is a Structure, and `length(@Def)`, `length(@(Def\bump))`, where a method stands under `@`
# (finds of cloud-fable-3, FINDS-RULES 17; LMX_semantics :119-124, :524, grammar :30, :363, :459, :745): the element is what the cell holds, and
# a Structure under `@`, a method too, is its node of the graph.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''        state_pointer_value_to_int:
            state :@WalkState
''', '''        # 1 where the cell is an element `F[i]` whose value is a Structure: the cell holds its address
        state_element_to_int:
            state :@WalkState
            cell :@@
            return: int
            structure:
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
                if: shown\\type = Types\\arena_to_ref_lmx\\structure(arena) || Walk\\arena_type_to_int\\structure(arena shown\\type) != 0
                    return: 1
                if: Walk\\arena_type_to_int\\pointer(arena shown\\type) = 0
                    return: 0
                pointee :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena shown\\type)
                if: pointee = 0
                    # the pass that writes C has no target yet: the graph tells what the cell holds
                    return: Walk\\state_element_to_int\\written_structure(state cell)
                if: pointee = Types\\arena_to_ref_lmx\\structure(arena)
                    return: 1
                of_pointee :@KernelTypeFields (cast: (@KernelTypeFields) pointee\\storage)
                return: (cast: (int) (of_pointee\\family = Types\\arena_to_ref_lmx\\structure(arena)))
            # an element of a Structure of the graph with a written number: 1 where its cell holds a Structure
            written_structure:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena cell)
                if: word = 0 || length(word) < 2U
                    return: 0
                kept_wanted :@KernelLmx state\\wanted
                base :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) length(word) - 1U))
                state\\wanted := kept_wanted
                holder :@KernelLmx (cast: (@KernelLmx) cell@)
                if: base = 0 || length(holder) != 1U
                    return: 0
                digits :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage))
                if: digits = 0 || length(digits) = 0U
                    return: 0
                at :size_t 0U
                number :size_t 0U
                while: at < length(digits)
                    one :char ((cast: (@char) digits\\storage))[at]
                    if: one < '0' || one > '9' || number > 100000000U
                        return: 0
                    number := number * 10U + (cast: (size_t) (one - '0'))
                    at := at + 1U
                if: number >= length(base)
                    return: 0
                held :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(base number))
                return: (cast: (int) (held != 0 && Records\\value\\type_of(held) = Types\\arena_to_ref_lmx\\structure(arena)))
        ---
        state_pointer_value_to_int:
            state :@WalkState
''')
lay('walk.lm2', '''                    if: Walk\\lmx_text_to_int\\among(name "length") != 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\frame
                        after_it :@KernelLmx (cast: (@KernelLmx) operands@)
''', '''                    # a Structure of the graph under `@` (a method too): its node, whose length is the number of its fields
                    record_under :@KernelLmx 0
                    if: Walk\\lmx_text_to_int\\among(name "length") != 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\frame
                        after_it :@KernelLmx (cast: (@KernelLmx) operands@)
''')
lay('walk.lm2', '''                            if: Walk\\state_pointer_value_to_int\\written(state pointed_by) != 0
                                operands := pointed_by
''', '''                            if: Walk\\state_pointer_value_to_int\\written(state pointed_by) != 0
                                operands := pointed_by
                        else: if: length(after_it) = 1U && Operations\\list_node_to_int\\usage(state\\ops after_it) = 2 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena operands) "@") != 0
                            under :@@ Walk\\state_grouped_to_ref_ref\\left(state (cast: (@@) after_it\\storage))
                            if: Walk\\state_element_to_int\\structure(state under) != 0
                                operands := under
                            else:
                                addressed_node :@KernelLmx Walk\\state_data_to_ref_lmx\\node(state under 2)
                                if: addressed_node != 0
                                    record_under := addressed_node
''')
lay('walk.lm2', '''                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && (length_bare != 0 || Printer\\arena_place\\field(arena operands) = Printer\\field\\frame || Walk\\state_local_to_ref_lmx\\pointed(state operands) != 0)))
''', '''                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && (length_bare != 0 || Printer\\arena_place\\field(arena operands) = Printer\\field\\frame || Walk\\state_local_to_ref_lmx\\pointed(state operands) != 0 || Walk\\state_element_to_int\\structure(state operands) != 0)))
''')
lay('walk.lm2', '''                    named_record :@KernelLmx 0
                    if: frame_operand != 0 && Walk\\lmx_text_to_int\\among(name "length") != 0 && Walk\\arena_slot_to_int\\path(arena operands) != 0
''', '''                    named_record :@KernelLmx record_under
                    if: named_record = 0 && frame_operand != 0 && Walk\\lmx_text_to_int\\among(name "length") != 0 && Walk\\arena_slot_to_int\\path(arena operands) != 0
''')
lay('interpreter.lm2', '                    if: Interpreter\\state_type_to_int\\header(state counted\\type) = 0 && Interpreter\\state_type_to_ref_lmx_record\\described(state counted\\type) = 0\n                        by_path :@@ (cast: (@@) holder\\storage)\n', '                    # an element of a Structure that is a Structure comes as a bare pointer to it: what stands there says so\n                    bare_node :int 0\n                    if: counted\\magnitude != 0ULL && Interpreter\\state_type_to_int\\pointered(state counted\\type) != 0\n                        behind :@byte (cast: (@byte) (cast: (uintptr_t) counted\\magnitude))\n                        if: Arena\\arena_address\\held_value(arena behind) != 0 && Records\\value\\type_of(behind) = Types\\arena_to_ref_lmx\\structure(arena)\n                            bare_node := 1\n                    if: bare_node = 0 && Interpreter\\state_type_to_int\\header(state counted\\type) = 0 && Interpreter\\state_type_to_ref_lmx_record\\described(state counted\\type) = 0\n                        by_path :@@ (cast: (@@) holder\\storage)\n')
lay('interpreter.lm2', '                    asked :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage))\n                    if: asked != Interpreter\\flows\\next\n                        return: asked\n                    counted :@StaticValue state\\answer\n', '                    # `@` over an element: the element\'s Structure is its own address (the translator takes the same road)\n                    measured_cell :@@ (cast: (@@) holder\\storage)\n                    if: Printer\\arena_place\\field(arena measured_cell) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena measured_cell) "@") != 0 && length((cast: (@KernelLmx) measured_cell@)) = 1U\n                        element_cell :@@ (cast: (@@) (cast: (@KernelLmx) measured_cell@)\\storage)\n                        while: Printer\\arena_place\\field(arena element_cell) = Printer\\field\\group && length((cast: (@KernelLmx) element_cell@)) = 1U\n                            element_cell := (cast: (@@) (cast: (@KernelLmx) element_cell@)\\storage)\n                        if: Printer\\arena_place\\field(arena element_cell) = Printer\\field\\square\n                            measured_cell := element_cell\n                    asked :int Interpreter\\state_slot_to_int\\computed(state measured_cell)\n                    if: asked != Interpreter\\flows\\next\n                        return: asked\n                    counted :@StaticValue state\\answer\n')
print('under-address laid')
