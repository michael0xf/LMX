#!/usr/bin/env python3
# A local Array the method only reads is no place of the frame (dev/k3-actors/fable/LOCAL-ARRAY-STORAGE-20261226.md, last section; plan item 39): its written
# values are a constant table of the unit, written under `const:` as the author would write it (`lm_tab1 :[3]int [1 2 3]`), printed by L1 as
# `static const int lm_tab1_data[3]` with its header, and the local is the address of the header. A system scalar TYPE (integral or floating), any number of
# axes, extents written or counted from the values, a written list, a string of char that fills the whole Array, or no value (zeros). Only where the method
# reads elements under an index and asks `length`: any other use leaves an Array of the arena. The graph and the interpreter keep the declaration.
# Takes the place of dev/k3-work/helper/consttable/apply_consttable.py: do not lay that one. usage: python3 -I apply_readonly.py TREE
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

patch("l1_unit.lm2", [('''                        cell :@@ L1Graph\\slot_at\\address(group one)
                        one := one + 1U
''', '''                        cell :@@ L1Graph\\slot_at\\address(group one)
                        one := one + 1U
                        # a table of a system scalar TYPE, `lm_tab1 :[3]int [1 2 3]`, is a record of the graph whose value is the Array
                        if: Printer\\arena_place\\field(arena cell) = Printer\\field\\record
                            scalar :int L1Unit\\arena_record_to_int\\table(arena out cell)
                            if: scalar > 0
                                return: 0
                            if: scalar = 0
                                continue
'''), ('''        arena_refused_to_ref_char:
''', '''        arena_record_to_int:
            arena :@KernelArena
            out :@LowerText
            cell :@@
            return: int
            # written as `static const int lm_tab1_data[3] = {1, 2, 3};` and `static KernelLmx lm_tab1 = {0, 3U, (void *)lm_tab1_data};` under one mark of
            # splice.lm2; an Array of zeros has no initializer. 0 written; -1 where the cell holds no Array of a system TYPE; 1 where memory is short
            table:
                value :@byte Printer\\arena_slot_to_ref_byte\\recorded(arena cell)
                if: value = 0
                    return: -1
                type :@KernelLmx Records\\value\\type_of(value)
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                if: fields\\family != Types\\arena_to_ref_lmx\\characters(arena)
                    return: -1
                element :@KernelLmx Arrays\\arena_description\\dense(arena type)
                named :@KernelLmx L1Graph\\cell_name\\lookup(arena cell)
                if: element = 0 || named = 0
                    return: -1
                system :@KernelLmx Types\\arena_type_to_ref_lmx\\system_name(arena element)
                if: system = 0
                    return: -1
                element_c :@char L1Text\\ctype\\of((cast: (@char) system\\storage), length(system))
                if: element_c = 0
                    return: -1
                array :@KernelLmx (cast: (@KernelLmx) value)
                count :size_t length(array)
                if: LowerOut\\text_word_to_int\\add(out "/*@ table ") != 0 || LowerOut\\text_lmx_to_int\\add(out named) != 0 || LowerOut\\text_word_to_int\\add(out "*/\\nstatic const ") != 0 || LowerOut\\text_word_to_int\\add(out element_c) != 0
                    return: 1
                if: LowerOut\\text_char_to_int\\put(out ' ') != 0 || LowerOut\\text_lmx_to_int\\add(out named) != 0 || LowerOut\\text_word_to_int\\add(out "_data[") != 0 || LowerOut\\text_number_to_int\\write(out count) != 0 || LowerOut\\text_char_to_int\\put(out ']') != 0
                    return: 1
                if: Printer\\arena_value_to_int\\written(arena value) != 0
                    bytes_each :size_t Types\\item\\bytes(element)
                    if: LowerOut\\text_word_to_int\\add(out " = {") != 0
                        return: 1
                    at :size_t 0U
                    while: at < count
                        if: at != 0U && LowerOut\\text_word_to_int\\add(out ", ") != 0
                            return: 1
                        if: bytes_each = 1U
                            raw :int (cast: (int) (cast: (@char) array\\storage)[at])
                            if: raw < 0
                                if: LowerOut\\text_char_to_int\\put(out '-') != 0
                                    return: 1
                                raw := 0 - raw
                            if: LowerOut\\text_number_to_int\\write(out (cast: (size_t) raw)) != 0
                                return: 1
                        else:
                            item :@KernelLmx Printer\\arena_record_part_to_ref_lmx\\text(arena value Printer\\part\\element at)
                            if: item = 0 || LowerOut\\text_lmx_to_int\\add(out item) != 0
                                return: 1
                        at := at + 1U
                    if: LowerOut\\text_char_to_int\\put(out '}') != 0
                        return: 1
                if: LowerOut\\text_word_to_int\\add(out ";\\nstatic KernelLmx ") != 0 || LowerOut\\text_lmx_to_int\\add(out named) != 0 || LowerOut\\text_word_to_int\\add(out " = {0, ") != 0 || LowerOut\\text_number_to_int\\write(out count) != 0
                    return: 1
                if: LowerOut\\text_word_to_int\\add(out "U, (void *)") != 0 || LowerOut\\text_lmx_to_int\\add(out named) != 0 || LowerOut\\text_word_to_int\\add(out "_data};\\n") != 0
                    return: 1
                return: 0
        ---
        arena_refused_to_ref_char:
''')])

patch("walk.lm2", [
# 1. the branch in the declaration of a local Array, before anything is written for an Array of the arena
('''                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                # the axes, then the Array
''', '''                # an Array the method only reads is no place of the frame: its values are a constant of the code, as a string literal is
                # an input is no local only read: the caller may supply it, and then its elements are written into the place (its default comes as before)
                constant :int -1
                if: unless_given = 0
                    constant := Walk\\state_indent_name_to_int_constant\\table(state indent text name slot element shape element_cells record_value count listed chars_text source_cell)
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
            count :size_t
            listed :int
            spelled :@KernelLmx
            source :@@
            return: int
            # the local Array as a constant table of the unit: -1 where it is none (it is written as an Array of the arena); 0 written; 2 where memory is short
            table:
                arena :@KernelArena state\\arena
                if: count = 0U || element = 0 || shape = 0 || length(shape) = 0U || source != 0 || state\\method = 0 || state\\method = state\\code_root
                    return: -1
                # sys.translate of a selected Structure writes machine code from the unit's L1, which has no frame Array and no table: only where C is written
                if: state\\protos != 0
                    return: -1
                system :@KernelLmx Types\\arena_type_to_ref_lmx\\system_name(arena element)
                class :@KernelLmx Types\\item_to_ref_lmx\\numeric(element)
                if: system = 0 || (Walk\\arena_type_to_int\\integral(arena element) = 0 && (class = 0 || class != Types\\arena_to_ref_lmx\\floating_class(arena)))
                    return: -1
                if: L1Text\\ctype\\of((cast: (@char) system\\storage), length(system)) = 0
                    return: -1
                # a constant is a written, finished value of a size the table takes: a local with no written value has nothing to lay down (zeros, made as
                # before, or in the frame); so a decided constant always has its table
                if: (listed = 0 && spelled = 0) || count > 1048576U
                    return: -1
                if: listed != 0 && spelled = 0 && cells = 0 && record = 0
                    return: -1
                # every extent is a number written in the head, or is open and counted from the values: a computed one is evaluated in the frame
                open_axes :int 0
                axis :size_t 0U
                while: axis < length(shape)
                    extent :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape axis))
                    kind :@KernelLmx Records\\value\\type_of(extent)
                    if: kind != Types\\arena_to_ref_lmx\\size(arena)
                        if: kind != Types\\arena_to_ref_lmx\\absent_size(arena)
                            return: -1
                        open_axes := open_axes + 1
                    axis := axis + 1U
                # an open axis whose square holds an expression is computed in the frame (as the path of the arena reads it); a record the build made has none
                if: open_axes != 0
                    declared_name :@KernelLmx 0
                    head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena slot @declared_name)
                    if: head != 0 && Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\structure(arena)
                        head_slots :@@ (cast: (@@) head\\storage)
                        squares :size_t 0U
                        head_at :size_t 0U
                        while: head_at < length(head)
                            if: Builder\\arena_slot_to_size_t\\type_square(arena head_slots + head_at) != 0U
                                if: squares < length(shape)
                                    open_extent :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape squares))
                                    if: Records\\value\\type_of(open_extent) != Types\\arena_to_ref_lmx\\size(arena) && length((cast: (@KernelLmx) (head_slots + head_at)@)) != 0U
                                        return: -1
                                squares := squares + 1U
                            head_at := head_at + 1U
                # the declaration stands in the body of the method, not in the DATA of its group, where the inputs are; every use in the method only reads it
                body :@@ (cast: (@@) state\\method\\storage)
                at :size_t 0U
                inside :int 0
                while: inside = 0 && at < length(state\\method)
                    inside := Walk\\state_slot_to_int_holds\\cell(state body + at slot)
                    at := at + 1U
                if: inside = 0
                    return: -1
                at := 0U
                while: at < length(state\\method)
                    if: Walk\\state_slot_name_to_int_read\\only(state body + at name 0 slot) = 0
                        return: -1
                    at := at + 1U
                # the values as the walk writes them: a string as it stands, a list of number literals, or nothing for an Array of zeros
                values :@LowerText LowerOut\\to_ref_text\\new()
                if: values = 0
                    return: 2
                if: spelled != 0
                    # a char Array written as a string: the bytes the graph holds, then zeros, written as numbers (the reader of L1 takes such a list)
                    if: record = 0 || Arrays\\arena_description\\dense(arena Records\\value\\type_of(record)) != Types\\arena_to_ref_lmx\\character(arena)
                        LowerOut\\text_to_int\\release(values)
                        return: -1
                    held :@KernelLmx (cast: (@KernelLmx) record)
                    letters :@char (cast: (@char) held\\storage)
                    if: LowerOut\\text_word_to_int\\add(values " [") != 0
                        return: 2
                    at := 0U
                    while: at < count
                        if: at != 0U && LowerOut\\text_char_to_int\\put(values ' ') != 0
                            return: 2
                        one :int 0
                        if: at < length(held)
                            one := (cast: (int) letters[at])
                        if: one < 0
                            if: LowerOut\\text_char_to_int\\put(values '-') != 0
                                return: 2
                            one := 0 - one
                        if: LowerOut\\text_number_to_int\\write(values (cast: (size_t) one)) != 0
                            return: 2
                        at := at + 1U
                    if: LowerOut\\text_char_to_int\\put(values ']') != 0
                        return: 2
                else:
                    if: listed != 0
                        if: LowerOut\\text_word_to_int\\add(values " [") != 0
                            return: 2
                        at := 0U
                        while: at < count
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
                            if: Walk\\text_size_to_int\\literal(values from) = 0
                                LowerOut\\text_to_int\\release(values)
                                return: -1
                            at := at + 1U
                        if: LowerOut\\text_char_to_int\\put(values ']') != 0
                            return: 2
                if: state\\constants = 0
                    state\\constants := LowerOut\\to_ref_text\\new()
                    if: state\\constants = 0
                        return: 2
                state\\constant_count := state\\constant_count + 1U
                number :size_t state\\constant_count
                if: LowerOut\\text_word_to_int\\add(state\\constants "const:\\n    lm_tab") != 0 || LowerOut\\text_number_to_int\\write(state\\constants number) != 0 || LowerOut\\text_word_to_int\\add(state\\constants " :[") != 0 || LowerOut\\text_number_to_int\\write(state\\constants count) != 0 || LowerOut\\text_char_to_int\\put(state\\constants ']') != 0 || LowerOut\\text_lmx_to_int\\add(state\\constants system) != 0
                    return: 2
                if: LowerOut\\text_bytes_count_to_int\\add(state\\constants values\\bytes values\\used) != 0 || LowerOut\\text_char_to_int\\put(state\\constants '\\n') != 0
                    return: 2
                LowerOut\\text_to_int\\release(values)
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || Walk\\state_name_text_to_int\\declared(state name text) != 0 || LowerOut\\text_word_to_int\\add(text " :@KernelLmx @lm_tab") != 0 || LowerOut\\text_number_to_int\\write(text number) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
                    return: 2
                return: 0
        ---
        text_size_to_int:
            text :@LowerText
            from :size_t
            return: int
            # 1 where the text from `from` on is one literal of C: a number with an optional `-`, or a character in quotes
            literal:
                at :size_t from
                if: at >= text\\used
                    return: 0
                if: text\\bytes[at] = '\\''
                    return: (cast: (int) (text\\used > at + 2U && text\\bytes[text\\used - 1U] = '\\''))
                if: text\\bytes[at] = '-'
                    at := at + 1U
                if: at >= text\\used || ((text\\bytes[at] < '0' || text\\bytes[at] > '9') && text\\bytes[at] != '.')
                    return: 0
                while: at < text\\used
                    letter :char text\\bytes[at]
                    if: (letter < '0' || letter > '9') && (letter < 'a' || letter > 'f') && (letter < 'A' || letter > 'F') && letter != '.' && letter != 'x' && letter != 'X' && letter != '+' && letter != '-' && letter != 'u' && letter != 'U' && letter != 'l' && letter != 'L'
                        return: 0
                    at := at + 1U
                return: 1
        ---
        state_slot_to_int_holds:
            state :@WalkState
            slot :@@
            target :@@
            return: int
            # 1 where the cell target is a statement: the cell at slot, or a statement of a block below it. An expression is not entered: a list written in
            # it is a value without a name (a temporary of the arena), never a declaration
            cell:
                arena :@KernelArena state\\arena
                if: slot = target
                    return: 1
                field :int Printer\\arena_place\\field(arena slot)
                holder :@KernelLmx 0
                if: field = Printer\\field\\group
                    holder := (cast: (@KernelLmx) slot@)
                if: field = Printer\\field\\frame
                    word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: word != 0 && Walk\\lmx_text_to_int\\among(word "if else while for each until") != 0
                        holder := (cast: (@KernelLmx) slot@)
                if: holder = 0
                    return: 0
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Walk\\state_slot_to_int_holds\\cell(state cells + at target) != 0
                        return: 1
                    at := at + 1U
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
                        # the sign a head stands for: `var++` and `++var` for ++, `var@` for @
                        sign :@KernelLmx Operations\\list_name_to_ref_lmx\\sign(state\\ops word)
                        if: sign != 0 && Walk\\lmx_text_to_int\\among(sign "@ ++ --") != 0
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
