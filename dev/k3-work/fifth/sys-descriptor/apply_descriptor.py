# apply_descriptor.py KERNEL_FOLDER (over the sys.indexof patch or without it): `sys.descriptor(TypeRef)` of a system TYPE gives that same canonical description
# (LMX_semantics, get type descriptor: it has priority over the header inspection of a Structure). The other branch, the three header field addresses of a value, stays refused
# by the walk with the words «the sys operations are not written in this slice» (15) until a value read through `\` of a bare pointer takes its TYPE (mac-opus's work).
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

edit("records.lm2", [("""        item_owner_to_int:
""", """        # `sys.descriptor(TypeRef)` of a program: the canonical system description itself; a value of TYPE lmx that is no system TYPE stops by words
        described_to_ref_lmx:
            value :@KernelLmx
            return: @KernelLmx
            typed:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: value = 0 || arena = 0 || Records\\value\\type_of((cast: (@byte) value)) != Types\\arena_to_ref_lmx\\meta(arena)
                    c.fprintf(c.stderr "sys.descriptor of what is no system TYPE is not written yet\\n")
                    c.exit(16)
                return: value
        ---
        item_owner_to_int:
""")])

edit("walk.lm2", [
("""                sys_method :@KernelLmx 0
                if: label != 0 && Walk\\lmx_system_to_int\\is(label) != 0
                    sys_method := Walk\\state_sys_to_ref_lmx\\method(state label)
""", """                # `sys.descriptor(TypeRef)`: an operand of TYPE lmx that names a system TYPE; a value's header addresses are not written yet
                if: label != 0 && Walk\\lmx_text_to_int\\among(label "sys.descriptor") != 0
                    if: length((cast: (@KernelLmx) slot@)) != 1U
                        return: Walk\\state_form_to_int\\note(state "the sys operations are not written in this slice" 0)
                    given :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: given = 0
                        return: 1
                    shaped :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage) given)
                    state\\top := state\\top - 1U
                    if: shaped != 0
                        return: shaped
                    if: given\\type != Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        return: Walk\\state_form_to_int\\note(state "the sys operations are not written in this slice" 0)
                    out\\sort := Operations\\sorts\\value
                    out\\type := given\\type
                    return: 0
                sys_method :@KernelLmx 0
                if: label != 0 && Walk\\lmx_system_to_int\\is(label) != 0
                    sys_method := Walk\\state_sys_to_ref_lmx\\method(state label)
"""),
("""                    # moveField(S, P, i) (LMX_semantics 13.6; no `sys.`)""", """                    # `sys.descriptor(TypeRef)`: the kernel's method Records\\described_to_ref_lmx
                    if: Walk\\lmx_text_to_int\\among(name "sys.descriptor") != 0
                        change_call := Walk\\state_text_text_to_ref_lmx\\library(state "Records" "described_to_ref_lmx")
                        if: change_call = 0
                            return: Walk\\state_form_to_int\\note(state "sys.descriptor" "A call of sys.descriptor is not written yet: the Records library method is missing.")
                        kept_described :@KernelLmx state\\callee
                        state\\callee := change_call
                        named_described :int Walk\\state_slot_text_to_int\\named_path(state 0 text)
                        state\\callee := kept_described
                        if: named_described != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                            return: 2
                    # moveField(S, P, i) (LMX_semantics 13.6; no `sys.`)""")])

edit("interpreter.lm2", [
("""                if: Printer\\arena_name_word\\equals(arena word "sys.changeParent") != 0 && length(holder) = 2U
                    return: Interpreter\\state_slot_to_int\\moved_under(state slot)
""", """                if: Printer\\arena_name_word\\equals(arena word "sys.changeParent") != 0 && length(holder) = 2U
                    return: Interpreter\\state_slot_to_int\\moved_under(state slot)
                if: Printer\\arena_name_word\\equals(arena word "sys.descriptor") != 0 && length(holder) = 1U
                    described :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage))
                    if: described != Interpreter\\flows\\next
                        return: described
                    if: state\\answer\\type != Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U)) || state\\answer\\magnitude = 0ULL
                        return: Interpreter\\state_rule_to_int\\refuse(state "sys.descriptor of a value is not interpreted yet")
                    pointed_type :@byte (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))
                    if: Records\\value\\type_of(pointed_type) != Types\\arena_to_ref_lmx\\meta(arena)
                        return: Interpreter\\state_rule_to_int\\refuse(state "sys.descriptor of what is no system TYPE is not interpreted yet")
                    return: Interpreter\\flows\\next
""")])
print("ok sys.descriptor of a system TYPE on both roads")
