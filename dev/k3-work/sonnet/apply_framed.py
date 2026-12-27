#!/usr/bin/env python3
# Slice A of dev/k3-actors/fable/LOCAL-ARRAY-STORAGE-20261226.md (plan item 39): a local Array whose address cannot outlive its call lies in the C frame.
# It holds when its extents are written or counted from its values, its elements are a system scalar TYPE, the frame Arrays of the method take at most
# Target frame_arrays bytes (target.lm2), a call of C on its own line may take the Array itself, and otherwise the method only
# reads or writes its elements under an index and asks `length`; never `@`, never a call over the name, and the method calls no method of LMX at all (a
# callee may read the name as a hidden input and keep its address); so a method that calls itself or yields keeps the arena. Such an Array has its header `KernelLmx` in the frame too, so the reads, the filling and
# the values are written as before. L1 prints `lm_fr1 :[64]uint32_t` in a body as `uint32_t lm_fr1[64];`. Apply after apply_readonly.py.
# usage: python3 -I apply_framed.py TREE
import sys, pathlib
TREE = pathlib.Path(sys.argv[1]); K = TREE / "lmx-dev/kernel-3/kernel"

def load(name):
    b = (K / name).read_bytes()
    return b.decode("utf-8").replace("\r\n", "\n"), "\r\n" if b"\r\n" in b else "\n"

def store(name, s, nl):
    (K / name).write_bytes(s.replace("\n", nl).encode("utf-8"))

def rep(s, old, new, count=1):
    assert s.count(old) == count, (s.count(old), old[:120])
    return s.replace(old, new)

# 0. the bytes a method's frame takes are counted in the walk; the measure is a fact of the platforms (target.lm2)
s, nl = load("layout.lm2")
s = rep(s, """            constant_count :size_t
""", """            constant_count :size_t
            # the bytes of the frame Arrays of the method being written, from its first framed declaration
            framed_method :@KernelLmx
            framed_first :@@
            framed_bytes :size_t
""")
store("layout.lm2", s, nl)
s, nl = load("unit.lm2")
s = rep(s, """                state\\constant_count := 0U
""", """                state\\constant_count := 0U
                state\\framed_method := 0
                state\\framed_first := 0
                state\\framed_bytes := 0U
""")
store("unit.lm2", s, nl)
s, nl = load("target.lm2")
s = rep(s, """immutable:
    Target:
""", """immutable:
    Target:
        # THE MOST BYTES THE ARRAYS OF ONE METHOD TAKE IN ITS C FRAME (dev/k3-actors/fable/LOCAL-ARRAY-STORAGE-20261226.md, slice A). A Thread has
        # 8 MiB of stack on every platform (Platform thread_stack; the link of the WebAssembly build). A method that keeps an Array in its frame
        # calls no method of LMX, so this is added once, at the deepest point of any recursion: 4096 bytes, 1/2048 of the stack. Were the rule of
        # no calls lifted, this is the depth it would leave a method that calls itself: about 2000 levels
        frame_arrays:
            bytes :size_t 4096U
""")
store("target.lm2", s, nl)

# 1. walk.lm2
s, nl = load("walk.lm2")

# 1a. the eligibility is the table's own, with the mode 1: no text is written, writes of elements are allowed
s = rep(s, "table(state indent text name slot element shape element_cells record_value count listed chars_text source_cell)\n",
           "table(state indent text name slot element shape element_cells record_value count listed chars_text source_cell 0)\n")
s = rep(s, """            spelled :@KernelLmx
            source :@@
            return: int
""", """            spelled :@KernelLmx
            source :@@
            framing :int
            return: int
""")
s = rep(s, """                if: inside = 0
                    return: -1
                at := 0U
                while: at < length(state\\method)
                    if: Walk\\state_slot_name_to_int_read\\only(state body + at name 0 slot) = 0
                        return: -1
                    at := at + 1U
""", """                if: inside = 0
                    return: -1
                at := 0U
                # every use in the method only reads it; in the frame it may also write elements
                while: at < length(state\\method)
                    if: Walk\\state_slot_name_to_int_read\\only(state body + at name 0 slot framing) = 0
                        return: -1
                    at := at + 1U
                if: framing != 0
                    if: state\\framed_method != state\\method || state\\framed_first = slot
                        state\\framed_method := state\\method
                        state\\framed_first := slot
                        state\\framed_bytes := 0U
                    each :size_t Types\\item\\bytes(element)
                    if: each = 0U || count > Target\\frame_arrays\\bytes / each || count * each > Target\\frame_arrays\\bytes - state\\framed_bytes
                        return: -1
                    # a method of LMX called from here may read the name as a hidden input and keep its address: no call of LMX in the method. This
                    # also keeps in the arena a method that calls itself, directly or not, and one that yields
                    nowhere :@KernelLmx Names\\arena_bytes_count\\intern(arena "lm no name" 10U)
                    at := 0U
                    while: nowhere != 0 && at < length(state\\method)
                        if: Walk\\state_slot_name_to_int_read\\only(state body + at nowhere 0 slot 2) = 0
                            return: -1
                        at := at + 1U
                    state\\framed_bytes := state\\framed_bytes + count * each
                    return: 0
""")
# the constant's condition (a written value, a size the table takes) is not the frame's: an Array of zeros may lie in the frame
s = rep(s, "if: (listed = 0 && spelled = 0) || count > 1048576U\n", "if: framing = 0 && ((listed = 0 && spelled = 0) || count > 1048576U)\n")
# 1b. the scan: `written` 0 read, 1 element written, 2 address taken, 3 under a call; the frame takes 0 and 1
s = rep(s, """            skip :@@
            return: int
            # 1 where the name is only read""", """            skip :@@
            framing :int
            return: int
            # 1 where the name is only read""")
s = rep(s, "if: written != 0 || length(holder) != 1U\n", "if: written > framing || length(holder) != 1U\n")
s = rep(s, """                        if: sign != 0 && Walk\\lmx_text_to_int\\among(sign "@ ++ --") != 0
                            first_written := 1
                            rest_written := 1
                        if: Walk\\lmx_text_to_int\\among(word ":= += -= *= /= %= <<= >>= &= |= ^= **=") != 0
                            first_written := 1
""", """                        if: sign != 0 && Walk\\lmx_text_to_int\\among(sign "@") != 0
                            first_written := 2
                            rest_written := 2
                        if: sign != 0 && Walk\\lmx_text_to_int\\among(sign "++ --") != 0
                            if: first_written < 1
                                first_written := 1
                            if: rest_written < 1
                                rest_written := 1
                        if: Walk\\lmx_text_to_int\\among(word ":= += -= *= /= %= <<= >>= &= |= ^= **=") != 0 && first_written < 1
                            first_written := 1
                        # any other head is a call: what it is handed may be kept, and a body handed to it may run later
                        head_end :char ' '
                        if: length(word) > 0U
                            head_letters :@char (cast: (@char) word\\storage)
                            head_end := head_letters[length(word) - 1U]
                        calls_not :@char "@ ++ -- if else while for do return break continue cast length \\\\ : := += -= *= /= %= <<= >>= &= |= ^= **= + - * / % ** < > <= >= = != && || ! ~ << >> & | ^ ( [ var[] until choose when retry redo catch var+ var-"
                        if: framing != 0 && head_end != '[' && sign != 0 && Walk\\lmx_text_to_int\\among(sign calls_not) = 0 && Walk\\lmx_text_to_int\\among(word calls_not) = 0
                            # (framing 2 asks only whether there is a call; a C function takes no hidden input)
                            of_c :int 0
                            if: length(word) > 2U
                                c_letters :@char (cast: (@char) word\\storage)
                                of_c := (cast: (int) (c_letters[0] = 'c' && c_letters[1] = '.'))
                            if: framing = 2 && of_c = 0
                                return: 0
                            first_written := 3
                            rest_written := 3
""")
s = rep(s, "if: Walk\\state_slot_name_to_int_read\\only(state cells + at name side skip) = 0\n",
           "if: Walk\\state_slot_name_to_int_read\\only(state cells + at name side skip framing) = 0\n")

# 1d. the statements of a method: a call of C that stands as a statement may take the Array itself (what it gives is dropped, so only the C function
# could keep the address, the program's error as in C); everywhere else the scan is that of an expression
s = rep(s, """                    if: Walk\\state_slot_name_to_int_read\\only(state body + at name 0 slot framing) = 0
                        return: -1
""", """                    if: Walk\\state_slot_name_to_int_read\\statement(state body + at name slot framing) = 0
                        return: -1
""")
s = rep(s, """        ---
        state_slot_name_to_int:
            state :@WalkState
""", """        ---
        state_slot_name_to_int_statement:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            skip :@@
            framing :int
            return: int
            # 1 where the statement at slot leaves the name usable: only() for any expression; the statements of a group and of the blocks of
            # if, else, while, for, each and until; and a call of C on its own line, whose argument that is the name alone is allowed in the frame
            at_slot:
                arena :@KernelArena state\\arena
                if: slot = skip
                    return: 1
                field :int Printer\\arena_place\\field(arena slot)
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: framing = 0 || (field != Printer\\field\\frame && field != Printer\\field\\group)
                    return: Walk\\state_slot_name_to_int_read\\only(state slot name 0 skip framing)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0 || (field = Printer\\field\\frame && word = 0)
                    return: Walk\\state_slot_name_to_int_read\\only(state slot name 0 skip framing)
                cells :@@ (cast: (@@) holder\\storage)
                of_c :int 0
                block :int 0
                other :int 0
                if: field = Printer\\field\\frame
                    if: length(word) > 2U
                        c_letters :@char (cast: (@char) word\\storage)
                        of_c := (cast: (int) (c_letters[0] = 'c' && c_letters[1] = '.'))
                    block := (cast: (int) (Walk\\lmx_text_to_int\\among(word "if else while for each until") != 0))
                    if: of_c = 0 && block = 0
                        return: Walk\\state_slot_name_to_int_read\\only(state slot name 0 skip framing)
                    if: block != 0
                        other := (cast: (int) (Printer\\arena_name_word\\equals(arena word "else") != 0))
                at :size_t 0U
                while: at < length(holder)
                    part :int Printer\\arena_place\\field(arena cells + at)
                    ok :int 1
                    if: of_c != 0
                        if: part != Printer\\field\\atom || Names\\arena_slot\\lookup(arena cells + at) != name
                            ok := Walk\\state_slot_name_to_int_read\\only(state cells + at name 0 skip framing)
                    else:
                        if: field = Printer\\field\\group || (part = Printer\\field\\group && (at > 0U || other != 0))
                            ok := Walk\\state_slot_name_to_int_statement\\at_slot(state cells + at name skip framing)
                        else:
                            ok := Walk\\state_slot_name_to_int_read\\only(state cells + at name 0 skip framing)
                    if: ok = 0
                        return: 0
                    at := at + 1U
                return: 1
        ---
        state_slot_name_to_int:
            state :@WalkState
""")
s = rep(s, """Walk\\state_slot_name_to_int_read\\statement(state body + at name slot framing)""", """Walk\\state_slot_name_to_int_statement\\at_slot(state body + at name slot framing)""")

# 1c. the declaration: in the frame where the table says so, the block of the arena otherwise
a = s.index("""                # the axes, then the Array
""")
b = s.index("""                    return: checked_array
""", a) + len("""                    return: checked_array
""")
start = s.index("\n", a) + 1
block = s[start:b]
indented = "".join(("    " + line) if line.strip() else line for line in block.splitlines(True))
frame = """                framed :int -1
                if: unless_given = 0
                    framed := Walk\\state_indent_name_to_int_constant\\table(state indent text name slot element shape element_cells record_value count listed chars_text source_cell 1)
                if: framed = 0 && structure_base = 0
                    system_word :@KernelLmx Types\\arena_type_to_ref_lmx\\system_name(arena element)
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_fr") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " :[") != 0 || LowerOut\\text_number_to_int\\write(text count) != 0 || LowerOut\\text_char_to_int\\put(text ']') != 0 || LowerOut\\text_lmx_to_int\\add(text system_word) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_hd") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " :KernelLmx\\n") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text " :@KernelLmx @lm_hd") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_char_to_int\\put(text '\\n') != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\parent := 0\\n") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\length := ") != 0 || LowerOut\\text_number_to_int\\write(text count) != 0 || LowerOut\\text_word_to_int\\add(text "U\\n") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                    if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text "\\\\storage := (cast: (@) lm_fr") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text ")\\n") != 0
                        LowerOut\\text_to_int\\release(element_text)
                        return: 2
                else:
"""
s = s[:start] + frame + indented + s[b:]
store("walk.lm2", s, nl)

# 2. l1_emit_stmt.lm2: an Array without values in a body is a C array of the frame
s, nl = load("l1_emit_stmt.lm2")
s = rep(s, """                line :@char L1EmitDecl\\declaration_text(arena := arena, declared_cell := cell, refused_rule := refused_rule, refused_node := refused_node)
""", """                # a local Array of the frame (`lm_fr1 :[64]uint32_t`, no values): the reader made it a record whose value is the Array
                if: Printer\\arena_place\\field(arena cell) = Printer\\field\\record
                    held :@byte Printer\\arena_slot_to_ref_byte\\recorded(arena cell)
                    held_type :@KernelLmx Records\\value\\type_of(held)
                    held_fields :@KernelTypeFields (cast: (@KernelTypeFields) held_type\\storage)
                    if: held_fields\\family = Types\\arena_to_ref_lmx\\characters(arena) && Printer\\arena_value_to_int\\written(arena held) = 0
                        element :@KernelLmx Arrays\\arena_description\\dense(arena held_type)
                        system :@KernelLmx Types\\arena_type_to_ref_lmx\\system_name(arena element)
                        element_c :@char 0
                        if: system != 0
                            element_c := L1Text\\ctype\\of((cast: (@char) system\\storage), length(system))
                        if: element_c != 0 && variable != 0
                            digits :@LowerText LowerOut\\to_ref_text\\new()
                            if: digits = 0 || LowerOut\\text_number_to_int\\write(digits length((cast: (@KernelLmx) held))) != 0
                                failed := 1
                                return: 1
                            word\\add(element_c)
                            word\\add(" ")
                            bytes\\add((cast: (@char) variable\\storage) length(variable))
                            word\\add("[")
                            bytes\\add(digits\\bytes digits\\used)
                            word\\add("];\\n")
                            LowerOut\\text_to_int\\release(digits)
                            return: 0
                line :@char L1EmitDecl\\declaration_text(arena := arena, declared_cell := cell, refused_rule := refused_rule, refused_node := refused_node)
""")
store("l1_emit_stmt.lm2", s, nl)
print("applied framed")
