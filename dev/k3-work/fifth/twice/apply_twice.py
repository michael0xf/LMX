# apply_twice.py KERNEL_FOLDER: a call by a path whose name stands twice at the level is refused by the interpreter in the translator's words
# (fifth, 26 December; opus, LMX_semantics :902): `Library\read()` with two `read` answered the first. By anchors over 80b4601155 (222).
import io, sys
K = sys.argv[1]
p = K + "/interpreter.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)
SAID = 'the name is declared more than once at this level; write (i)name'
once("""                    if: base != 0 && counted_call = 0
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))
""", """                    if: base != 0 && counted_call = 0
                        if: Interpreter\\structure_name_to_size_t\\times(arena base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U)) > 1U
                            return: Interpreter\\state_rule_to_int\\refuse(state \"""" + SAID + """\")
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))
""")
once("""                    if: base != 0
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base named)
""", """                    if: base != 0
                        if: Interpreter\\structure_name_to_size_t\\times(arena base named) > 1U
                            return: Interpreter\\state_rule_to_int\\refuse(state \"""" + SAID + """\")
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base named)
""")
once("""        state_base_name_to_ref_lmx:
""", """        structure_name_to_size_t:
            arena :@KernelArena
            structure :@KernelLmx
            name :@KernelLmx
            return: size_t
            # how many Structures of that name the level holds
            times:
                cells :@@ (cast: (@@) structure\\storage)
                counted :size_t 0U
                at :size_t 0U
                while: at < length(structure)
                    if: Names\\arena_slot\\lookup(arena cells + at) = name && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        counted := counted + 1U
                    at := at + 1U
                return: counted
        ---
        state_base_name_to_ref_lmx:
""")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok interpreter: a doubled name of a call by a path is refused")
