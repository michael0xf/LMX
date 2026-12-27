# apply_own.py KERNEL_FOLDER: in the interpreter a bare name that the program and a module of the kernel both give a Structure selects the program's (`Reader\read()` with the
# program's own `Reader`; also `Numbers`, `Target` and others). A program's root holds its own names, the kernel's are reached by a dot (KERNEL-NAMES-AND-PROGRAM-NAMES,
# fable_pc, 23 December; the grammar :1087-1093); the translator does so, the interpreter took the two for two of one level and refused the call (49 of 51 book programs).
import io, sys
K = sys.argv[1]
p = K + "/interpreter.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
old = """                found :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(walking name)
                if: walking\\named != 1
                    return: 0
                return: found
        ---
        state_callee_to_int_faults:
"""
new = """                found :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(walking name)
                if: walking\\named != 1
                    if: walking\\named > 1
                        return: Interpreter\\state_name_to_ref_lmx\\own(state name)
                    return: 0
                return: found
            # the one Structure of this name among the program's own cells of the root, where the running method is the program's; 0 where there is none or two
            own:
                arena :@KernelArena state\\arena
                if: state\\frame = 0 || state\\frame\\group = 0 || arena\\kernel_end = 0U
                    return: 0
                root :@KernelLmx state\\frame\\group
                top :@KernelLmx root
                while: root\\parent != 0
                    top := root
                    root := root\\parent
                cells :@@ (cast: (@@) root\\storage)
                at :size_t 0U
                while: at < arena\\kernel_end && at < length(root)
                    if: cells[at] = (cast: (@) top)
                        return: 0
                    at := at + 1U
                mine :@KernelLmx 0
                counted :int 0
                while: at < length(root)
                    if: Names\\arena_slot\\lookup(arena cells + at) = name && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        mine := (cast: (@KernelLmx) cells[at])
                        counted := counted + 1
                    at := at + 1U
                if: counted != 1
                    return: 0
                return: mine
        ---
        state_callee_to_int_faults:
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok interpreter: the program's own Structure comes before the kernel's of the same name")
