# apply_begun.py KERNEL_FOLDER: the interpreter calls a method through a field that holds a pointer where the path starts at the bare name of the field (`model :@ @Model`,
# `click: model\increment()`): no frame holds the field, so the start of the path was looked for only as a Structure of that name, and the call was refused. Now, from the
# group of the running method up, the first level that names it decides: a Structure of the name, or what its pointer field points at (the road `Holder\model\...` takes).
import io, sys
K = sys.argv[1]
p = K + "/interpreter.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = """                placed :@@ Interpreter\\state_name_to_ref_ref\\visible(state name)
                if: placed = 0 || placed@ = 0
                    return: Interpreter\\state_name_to_ref_lmx\\modeled(state name)
"""
new = """                placed :@@ Interpreter\\state_name_to_ref_ref\\visible(state name)
                if: placed = 0 || placed@ = 0 || Printer\\arena_place\\field(state\\arena placed) = Printer\\field\\declaration
                    # a field of a group above that holds a pointer (`model :@ @Model`), which no frame holds as a value: the path starts at what it points at, unless a
                    # Structure of that name stands nearer
                    here :@KernelLmx 0
                    if: state\\frame != 0 && name != 0
                        here := state\\frame\\group
                    while: here != 0
                        behind :@KernelLmx Interpreter\\state_base_name_to_ref_lmx\\pointed(state here name)
                        if: behind != 0
                            return: behind
                        if: Interpreter\\structure_name_to_size_t\\times(state\\arena here name) != 0U
                            break
                        here := here\\parent
                    return: Interpreter\\state_name_to_ref_lmx\\modeled(state name)
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
old2 = """                if: Interpreter\\state_type_to_int\\pointered(state kind) = 0 || Interpreter\\state_type_to_ref_lmx_record\\registered(state kind) != 0 || Interpreter\\state_type_to_ref_lmx_record\\described(state kind) = 0
                    return: Interpreter\\state_name_to_ref_lmx\\modeled(state name)
                return: (cast: (@KernelLmx) ((cast: (@@) placed@))@)
            modeled:
"""
new2 = """                if: Interpreter\\state_type_to_int\\pointered(state kind) = 0 || Interpreter\\state_type_to_ref_lmx_record\\registered(state kind) != 0
                    return: Interpreter\\state_name_to_ref_lmx\\modeled(state name)
                if: Interpreter\\state_type_to_ref_lmx_record\\described(state kind) = 0
                    # a bare `@`: what it holds now, where that is a Structure the run holds
                    aimed_now :@byte (cast: (@byte) ((cast: (@@) placed@))[0])
                    if: aimed_now != 0 && Arena\\arena_address\\held_value(state\\arena aimed_now) != 0 && Records\\value\\type_of(aimed_now) = Types\\arena_to_ref_lmx\\structure(state\\arena)
                        return: (cast: (@KernelLmx) aimed_now)
                    return: Interpreter\\state_name_to_ref_lmx\\modeled(state name)
                return: (cast: (@KernelLmx) ((cast: (@@) placed@))@)
            modeled:
"""
assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, new2)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok interpreter: a path that starts at a pointer field is begun at what it points at")
