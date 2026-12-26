#!/usr/bin/env python3
# A local Array the method only reads is no place of the frame (dev/k3-actors/fable/LOCAL-ARRAY-STORAGE-20261226.md, last section; plan item 39): its written
# values are a constant table of the unit, `const:` with `lm_k1 :[]int [1 2 3]` (L1 prints it static, apply_consttable.py of helper), and the local is the
# address of its header. First slice: one axis, a whole TYPE, a constant extent or `[]`, values that the walk writes as numbers; uses under an index that is not
# written and under `length`. The graph and the interpreter keep the declaration as written. usage: python3 -I apply_readonly.py TREE
import sys, pathlib
TREE = pathlib.Path(sys.argv[1]); K = TREE / "lmx-dev/kernel-3/kernel"

def patch(name, pairs):
    p = K / name; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
    s = b.decode("utf-8").replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:120])
        s = s.replace(old, new)
    p.write_bytes(s.replace("\n", nl).encode("utf-8"))

patch("layout.lm2", [('''            field_shapes :@LowerText
''', '''            field_shapes :@LowerText
            # the constant tables of the unit, one for each local Array that its method only reads (kernel/walk.lm2 array_local)
            constants :@LowerText
            constant_count :size_t
''')])

patch("unit.lm2", [('''                state\\field_shapes := 0
''', '''                state\\field_shapes := 0
                state\\constants := 0
                state\\constant_count := 0U
'''), ('''                if: outcome = 0 && declarations != 0 && state\\field_shapes != 0 && LowerOut\\text_bytes_count_to_int\\add(declarations state\\field_shapes\\bytes state\\field_shapes\\used) != 0
                    outcome := 2
''', '''                if: outcome = 0 && declarations != 0 && state\\field_shapes != 0 && LowerOut\\text_bytes_count_to_int\\add(declarations state\\field_shapes\\bytes state\\field_shapes\\used) != 0
                    outcome := 2
                # the tables are of the file and are printed from the text of its methods (L1Unit), not from the header part
                if: outcome = 0 && methods != 0 && state\\constants != 0 && LowerOut\\text_bytes_count_to_int\\add(methods state\\constants\\bytes state\\constants\\used) != 0
                    outcome := 2
''')])

patch("walk.lm2", [
# 1. the branch in the declaration of a local Array, before anything is written for an Array of the arena
('''                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                # the axes, then the Array
''', '''                # an Array the method only reads is no place of the frame: its values are a constant of the code, as a string literal is
                constant :int Walk\\state_indent_name_to_int_constant\\table(state indent text name slot element shape element_cells record_value elements)
                if: constant >= 0
                    LowerOut\\text_to_int\\release(element_text)
                    Memory\\address\\free(element_cells)
                    return: constant
                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                # the axes, then the Array
'''),
# 2. the table and the scan of the uses
('''        ---
        state_slot_name_to_int:
            state :@WalkState
''', '''        ---
        state_indent_name_to_int_constant:
            state :@WalkState
            indent :size_t
            text :@LowerText
            name :@KernelLmx
            slot :@@
            element :@KernelLmx
            shape :@KernelLmx
            cells :@@
            record :@byte
            elements :size_t
            return: int
            # the local Array as a constant table of the unit: -1 where it is none (it is written as an Array of the arena); 0 written; 2 where memory is short
            table:
                arena :@KernelArena state\\arena
                if: (cells = 0 && record = 0) || elements = 0U || element = 0 || shape = 0 || length(shape) != 1U || state\\method = 0 || state\\method = state\\code_root || Walk\\arena_type_to_int\\integral(arena element) = 0 || Types\\arena_type_to_ref_lmx\\system_name(arena element) = 0
                    return: -1
                # the extent is written as a number, the count of the values, or is open: a computed one is evaluated in the frame
                extent :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape 0U))
                kind :@KernelLmx Records\\value\\type_of(extent)
                if: kind = Types\\arena_to_ref_lmx\\size(arena)
                    written_count :@size_t (cast: (@size_t) extent)
                    if: written_count[0] != elements
                        return: -1
                else:
                    if: kind != Types\\arena_to_ref_lmx\\absent_size(arena)
                        return: -1
                    declared_name :@KernelLmx 0
                    head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena slot @declared_name)
                    if: head = 0 || Records\\value\\type_of((cast: (@byte) head)) != Types\\arena_to_ref_lmx\\structure(arena)
                        return: -1
                    head_slots :@@ (cast: (@@) head\\storage)
                    head_at :size_t 0U
                    while: head_at < length(head)
                        if: Builder\\arena_slot_to_size_t\\type_square(arena head_slots + head_at) != 0U
                            if: length((cast: (@KernelLmx) (head_slots + head_at)@)) != 0U
                                return: -1
                        head_at := head_at + 1U
                # every use in the method only reads it
                body :@@ (cast: (@@) state\\method\\storage)
                at :size_t 0U
                while: at < length(state\\method)
                    if: Walk\\state_slot_name_to_int_read\\only(state body + at name 0 slot) = 0
                        return: -1
                    at := at + 1U
                # the values, each a whole number as the walk writes it
                values :@LowerText LowerOut\\to_ref_text\\new()
                if: values = 0
                    return: 2
                at := 0U
                while: at < elements
                    before :size_t values\\used
                    if: at != 0U && LowerOut\\text_char_to_int\\put(values ' ') != 0
                        return: 2
                    from :size_t values\\used
                    if: record != 0
                        item :@KernelLmx Printer\\arena_record_part_to_ref_lmx\\text(arena record Printer\\part\\element at)
                        if: item = 0 || length(item) = 0U || LowerOut\\text_lmx_to_int\\add(values item) != 0
                            LowerOut\\text_to_int\\release(values)
                            return: -1
                    else:
                        value_slot :@@ (cast: (@@) cells[at])
                        if: Printer\\arena_place\\field(arena value_slot) = Printer\\field\\frame || Walk\\state_slot_text_to_int\\node(state value_slot values) != 0
                            LowerOut\\text_to_int\\release(values)
                            return: -1
                    digit :size_t from
                    if: digit < values\\used && values\\bytes[digit] = '-'
                        digit := digit + 1U
                    if: digit >= values\\used
                        LowerOut\\text_to_int\\release(values)
                        return: -1
                    while: digit < values\\used
                        if: values\\bytes[digit] < '0' || values\\bytes[digit] > '9'
                            LowerOut\\text_to_int\\release(values)
                            return: -1
                        digit := digit + 1U
                    at := at + 1U
                if: state\\constants = 0
                    state\\constants := LowerOut\\to_ref_text\\new()
                    if: state\\constants = 0
                        return: 2
                state\\constant_count := state\\constant_count + 1U
                number :size_t state\\constant_count
                if: LowerOut\\text_word_to_int\\add(state\\constants "const:\\n    lm_k") != 0 || LowerOut\\text_number_to_int\\write(state\\constants number) != 0 || LowerOut\\text_word_to_int\\add(state\\constants " :[]") != 0 || LowerOut\\text_lmx_to_int\\add(state\\constants Types\\arena_type_to_ref_lmx\\system_name(arena element)) != 0
                    return: 2
                if: LowerOut\\text_word_to_int\\add(state\\constants " [") != 0 || LowerOut\\text_bytes_count_to_int\\add(state\\constants values\\bytes values\\used) != 0 || LowerOut\\text_word_to_int\\add(state\\constants "]\\n") != 0
                    return: 2
                LowerOut\\text_to_int\\release(values)
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || Walk\\state_name_text_to_int\\declared(state name text) != 0 || LowerOut\\text_word_to_int\\add(text " :@KernelLmx @lm_k") != 0 || LowerOut\\text_number_to_int\\write(text number) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
                    return: 2
                return: 0
        ---
        lmx_lmx_to_int_holds:
            word :@KernelLmx
            name :@KernelLmx
            return: int
            # 1 where the word holds the name as a word of its own: `@t`, `t[`, `t\\a` hold t, `at` does not
            bounded:
                if: word = 0 || name = 0 || length(name) = 0U || length(word) < length(name)
                    return: 0
                letters :@char (cast: (@char) word\\storage)
                wanted :@char (cast: (@char) name\\storage)
                at :size_t 0U
                while: at + length(name) <= length(word)
                    if: Memory\\left_right_count\\compare(letters + at wanted length(name)) = 0
                        inside :int 0
                        if: at > 0U
                            before :char letters[at - 1U]
                            inside := (cast: (int) (before = '_' || (before >= 'a' && before <= 'z') || (before >= 'A' && before <= 'Z') || (before >= '0' && before <= '9')))
                        if: inside = 0 && at + length(name) < length(word)
                            after :char letters[at + length(name)]
                            inside := (cast: (int) (after = '_' || (after >= 'a' && after <= 'z') || (after >= 'A' && after <= 'Z') || (after >= '0' && after <= '9')))
                        if: inside = 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_slot_name_to_int_read:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            written :int
            skip :@@
            return: int
            # 1 where the name is only read in the cell at slot (the cell skip, its declaration, apart): as the base of an index that is not written and under
            # `length`. Any other word that holds the name is a use a constant cannot serve
            only:
                arena :@KernelArena state\\arena
                if: slot = skip
                    return: 1
                field :int Printer\\arena_place\\field(arena slot)
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: field = Printer\\field\\atom
                    return: (cast: (int) (Walk\\lmx_lmx_to_int_holds\\bounded(word name) = 0))
                holder :@KernelLmx 0
                if: field = Printer\\field\\composite
                    holder := word
                else:
                    if: field = Printer\\field\\frame || field = Printer\\field\\group || field = Printer\\field\\square || field = Printer\\field\\declaration
                        holder := (cast: (@KernelLmx) slot@)
                if: holder = 0
                    return: 1
                cells :@@ (cast: (@@) holder\\storage)
                first_written :int written
                rest_written :int written
                indexed :int 0
                if: field != Printer\\field\\composite && word != 0 && length(word) = length(name) + 1U
                    spelled :@char (cast: (@char) word\\storage)
                    indexed := (cast: (int) (spelled[length(name)] = '[' && Memory\\left_right_count\\compare(spelled (cast: (@char) name\\storage) length(name)) = 0))
                if: indexed != 0
                    # `name[i]`, whatever field holds it: read, unless the place it stands in is written; the index inside is read
                    if: written != 0 || length(holder) != 1U
                        return: 0
                    first_written := 0
                else:
                    # what stands in the brackets of an index of another Array is read, also where that element is written
                    tail :char ' '
                    if: field != Printer\\field\\composite && word != 0 && length(word) > 1U
                        letters :@char (cast: (@char) word\\storage)
                        tail := letters[length(word) - 1U]
                    if: tail = '['
                        first_written := 0
                        rest_written := 0
                    # any other head that holds the name (a path from it, a call of it) is a use the constant cannot serve
                    if: field != Printer\\field\\composite && word != 0 && Walk\\lmx_lmx_to_int_holds\\bounded(word name) != 0
                        return: 0
                    if: field = Printer\\field\\frame && word != 0
                        if: length(holder) = 1U && Printer\\arena_name_word\\equals(arena word "length") != 0 && Printer\\arena_place\\field(arena cells) = Printer\\field\\atom && Names\\arena_slot\\lookup(arena cells) = name
                            return: 1
                        if: Walk\\lmx_text_to_int\\among(word "@ ++ --") != 0
                            first_written := 1
                            rest_written := 1
                        if: Walk\\lmx_text_to_int\\among(word ":= += -= *= /= %= <<= >>= &= |= ^= **=") != 0
                            first_written := 1
                at :size_t 0U
                while: at < length(holder)
                    side :int rest_written
                    if: at = 0U
                        side := first_written
                    if: Walk\\state_slot_name_to_int_read\\only(state cells + at name side skip) = 0
                        return: 0
                    at := at + 1U
                return: 1
        ---
        state_slot_name_to_int:
            state :@WalkState
''')])
print("applied readonly")
