# apply_length.py KERNEL_FOLDER: `length(p)` where `p :@` (work_plan item 37, fable_pc): the length that the record at that address carries, read at
# run. Places of a known TYPE stay as they are. Over 80b4601155 with my 223 parts, and after step-by-name/apply_step.py.
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)
once("""                    if: Walk\\lmx_text_to_int\\among(name "length") != 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\atom
                        length_name :@KernelLmx Names\\arena_slot\\lookup(arena operands)
""", """                    length_bare :int 0
                    if: Walk\\lmx_text_to_int\\among(name "length") != 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\atom
                        length_name :@KernelLmx Names\\arena_slot\\lookup(arena operands)
""")
once("""                        if: length_unfit != 0 && Walk\\state_local_to_ref_lmx\\pointed(state operands) = 0
                            return: Walk\\state_form_to_int\\note(state "a length of what is no Array and no pointer to a Structure" 0)
""", """                        # a bare `@` or `lmx`: the length that the record at the address carries, an Array's or a Structure's, read at run
                        if: length_unfit != 0 && Walk\\state_local_to_ref_lmx\\pointed(state operands) = 0
                            if: length_told != Types\\arena_to_ref_lmx\\pointer(arena) && length_told != Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                                return: Walk\\state_form_to_int\\note(state "a length of what is no Array and no pointer to a Structure" 0)
                            length_bare := 1
""")
once("""                        length_unfit :int 0
""", """                        length_unfit :int 0
                        length_told :@KernelLmx 0
""")
once("""                            if: length_seen = 1 && state\\found != 0 && Walk\\arena_type_to_int\\array(arena state\\found) = 0
""", """                            if: length_seen = 1
                                length_told := state\\found
                            if: length_seen = 1 && state\\found != 0 && Walk\\arena_type_to_int\\array(arena state\\found) = 0
""")
once("""                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && (Printer\\arena_place\\field(arena operands) = Printer\\field\\frame || Walk\\state_local_to_ref_lmx\\pointed(state operands) != 0)))
""", """                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && (length_bare != 0 || Printer\\arena_place\\field(arena operands) = Printer\\field\\frame || Walk\\state_local_to_ref_lmx\\pointed(state operands) != 0)))
""")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: length of the record behind a bare pointer")
