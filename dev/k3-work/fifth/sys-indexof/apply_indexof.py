# apply_indexof.py KERNEL_FOLDER: `sys.indexof(field parent)` and `sys.indexof(field index parent)` on both roads (LMX_semantics, a field's index in its parent): the
# physical index of the occurrence of that reference among the immediate elements of parent; without an index there is one occurrence, none or two an error by words.
# Compiled: a call of the kernel's methods of Records (the road of sys.changeParent). Interpreted: a branch beside sys.changeParent's.
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))

body = """            field :@
%(extra)s            parent :@KernelLmx
            return: size_t
            %(method)s:
                if: parent = 0
                    c.fprintf(c.stderr "a dereference of a null pointer\\n")
                    c.exit(16)
                cells :@@ (cast: (@@) parent\\storage)
                counted :size_t 0U
                at :size_t 0U
                found :size_t 0U
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                while: at < length(parent)
                    same :int (cast: (int) (cells[at] = field))
                    element :@byte (cast: (@byte) cells[at])
                    if: same = 0 && element != 0 && arena != 0
                        # an element that is a record of a pointer TYPE (`c :lmx @One`) is an occurrence of what it holds
                        element_type :@KernelLmx Records\\value\\type_of(element)
                        if: element_type != 0 && element_type != Types\\arena_to_ref_lmx\\structure(arena) && element_type\\storage != 0
                            fields :@KernelTypeFields (cast: (@KernelTypeFields) element_type\\storage)
                            if: fields\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                                same := (cast: (int) (((cast: (@@) element))[0] = field))
                    if: same != 0
                        %(chosen)s
                        counted := counted + 1U
                    at := at + 1U
                if: %(refused)s
                    c.fprintf(c.stderr "%(words)s\\n")
                    c.exit(16)
                return: found
        ---
"""
one = body % {"extra": "", "method": "only", "chosen": "found := at", "refused": "counted != 1U",
    "words": "sys.indexof: the field does not stand once among the elements of the parent"}
many = body % {"extra": "            count :size_t\n", "method": "chosen", "chosen": "if: counted = count\n                            found := at",
    "refused": "count >= counted", "words": "sys.indexof: the parent holds no occurrence of the field at that number"}
edit("records.lm2", [("""        item_owner_to_int:
""", """        # `sys.indexof(field parent)` and `(field index parent)` of a program (the interpreter's found_index does the same): by the address of the field
        field_parent_to_size_t:
""" + one + "        field_count_parent_to_size_t:\n" + many + """        item_owner_to_int:
""")])

edit("walk.lm2", [
("""                sys_method :@KernelLmx 0
                if: label != 0 && Walk\\lmx_system_to_int\\is(label) != 0
                    sys_method := Walk\\state_sys_to_ref_lmx\\method(state label)
""", """                # `sys.indexof(field parent)`, `sys.indexof(field index parent)`: the physical index, a size_t
                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sys.indexof") != 0
                    if: length((cast: (@KernelLmx) slot@)) != 2U && length((cast: (@KernelLmx) slot@)) != 3U
                        return: Walk\\state_rule_to_int\\refuse(state "sys.indexof takes the field and the parent, or the field, the occurrence and the parent")
                    placed_index :int foreign()
                    if: placed_index != 0
                        return: placed_index
                    out\\type := Literal\\arena_spelled\\system(arena "size_t")
                    return: 0
                sys_method :@KernelLmx 0
                if: label != 0 && Walk\\lmx_system_to_int\\is(label) != 0
                    sys_method := Walk\\state_sys_to_ref_lmx\\method(state label)
"""),
("""                    # moveField(S, P, i) (LMX_semantics 13.6; no `sys.`)""", """                    # `sys.indexof(field parent)` and `(field index parent)`: the kernel's methods of Records, by their number of actuals
                    if: Walk\\lmx_text_to_int\\among(name "sys.indexof") != 0
                        if: length(holder) = 2U
                            change_call := Walk\\state_text_text_to_ref_lmx\\library(state "Records" "field_parent_to_size_t")
                        else:
                            change_call := Walk\\state_text_text_to_ref_lmx\\library(state "Records" "field_count_parent_to_size_t")
                        if: change_call = 0
                            return: Walk\\state_form_to_int\\note(state "sys.indexof" "A call of sys.indexof is not written yet: the Records library method is missing.")
                        kept_finder :@KernelLmx state\\callee
                        state\\callee := change_call
                        named_finder :int Walk\\state_slot_text_to_int\\named_path(state 0 text)
                        state\\callee := kept_finder
                        if: named_finder != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                            return: 2
                    # moveField(S, P, i) (LMX_semantics 13.6; no `sys.`)""")])

edit("interpreter.lm2", [
("""                if: Printer\\arena_name_word\\equals(arena word "sys.changeParent") != 0 && length(holder) = 2U
                    return: Interpreter\\state_slot_to_int\\moved_under(state slot)
""", """                if: Printer\\arena_name_word\\equals(arena word "sys.changeParent") != 0 && length(holder) = 2U
                    return: Interpreter\\state_slot_to_int\\moved_under(state slot)
                if: Printer\\arena_name_word\\equals(arena word "sys.indexof") != 0 && (length(holder) = 2U || length(holder) = 3U)
                    return: Interpreter\\state_slot_to_int\\found_index(state slot)
"""),
("""            moved_under:
""", """            # `sys.indexof(field parent)`, `(field index parent)` (the compiled Records\\field_parent_to_size_t does the same)
            found_index:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                first :int Interpreter\\state_slot_to_int\\computed(state cells)
                if: first != Interpreter\\flows\\next
                    return: first
                if: Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) = 0 || state\\answer\\magnitude = 0ULL
                    return: Interpreter\\state_rule_to_int\\refuse(state "sys.indexof takes the address of a field as its first argument")
                sought :@byte (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))
                numbered_at :size_t 0U
                if: length(holder) = 3U
                    number :int Interpreter\\state_slot_to_int\\computed(state cells + 1U)
                    if: number != Interpreter\\flows\\next
                        return: number
                    if: state\\answer\\floating != 0 || state\\answer\\negative != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "sys.indexof: the occurrence is a whole number from 0")
                    numbered_at := (cast: (size_t) state\\answer\\magnitude)
                second :int Interpreter\\state_slot_to_int\\pointed(state cells + length(holder) - 1U)
                if: second != Interpreter\\flows\\next
                    return: second
                parent :@KernelLmx (cast: (@KernelLmx) state\\target)
                if: parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                elements :@@ (cast: (@@) parent\\storage)
                counted :size_t 0U
                at :size_t 0U
                found :size_t 0U
                while: at < length(parent)
                    element :@byte (cast: (@byte) elements[at])
                    same :int (cast: (int) (element = sought))
                    if: same = 0 && element != 0
                        element_type :@KernelLmx Records\\value\\type_of(element)
                        if: element_type != 0 && element_type != Types\\arena_to_ref_lmx\\structure(arena) && Interpreter\\state_type_to_int\\pointered(state element_type) != 0
                            same := (cast: (int) ((cast: (@byte) ((cast: (@@) element))[0]) = sought))
                    if: same != 0
                        if: counted = numbered_at
                            found := at
                        counted := counted + 1U
                    at := at + 1U
                if: length(holder) = 2U && counted != 1U
                    return: Interpreter\\state_rule_to_int\\refuse(state "sys.indexof: the field does not stand once among the elements of the parent")
                if: numbered_at >= counted
                    return: Interpreter\\state_rule_to_int\\refuse(state "sys.indexof: the parent holds no occurrence of the field at that number")
                Memory\\destination_value_count\\fill(state\\answer 0 sizeof(StaticValue))
                state\\answer\\state := Static\\states\\known
                state\\answer\\type := Literal\\arena_spelled\\system(arena "size_t")
                state\\answer\\magnitude := (cast: (ulonglong) found)
                return: Interpreter\\flows\\next
            moved_under:
""")])
print("ok sys.indexof on both roads")
