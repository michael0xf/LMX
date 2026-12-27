# apply_independent.py KERNEL_FOLDER: the search for a name stops at an `independent:` block: its Structures have no external lexical parent (LMX_semantics, `independent`:
# «it has no implicit access to an x found only in S's former textual surroundings»; «External names reached only through the removed parent link are unavailable»). The
# graph is kept as written; only the climbs of the search stop: the translator's level by level, the search of a Structure by its name, and the interpreter's two.
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert s.count(old) == count, (name, old[:80], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))

def stop(indent, node, end):
    pad = " " * indent
    return (pad + "cut_name :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) " + node + "))\n"
            + pad + "if: cut_name != 0 && Printer\\arena_name_word\\equals(state\\arena cut_name \"independent\") != 0\n"
            + pad + "    " + end + "\n")

edit("walk.lm2", [
("""                        while: into\\hits = 0 && outer != 0 && (outer\\parent != 0 || Walk\\state_to_int\\system_method(state) = 0)
""", """                        while: into\\hits = 0 && outer != 0 && (outer\\parent != 0 || Walk\\state_to_int\\system_method(state) = 0)
                            # an `independent:` block: nothing above it is this Structure's surroundings
""" + stop(28, "outer", "break"), 1),
("""                while: holder != 0
                    found :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state holder name)
""", """                while: holder != 0
""" + stop(20, "holder", "return: 0") + """                    found :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state holder name)
""", 1)])

edit("interpreter.lm2", [
("""                here :@KernelLmx state\\frame\\group
                while: here != 0
                    cells :@@ (cast: (@@) here\\storage)
""", """                here :@KernelLmx state\\frame\\group
                while: here != 0
""" + stop(20, "here", "return: 0") + """                    cells :@@ (cast: (@@) here\\storage)
""", 3)])

# the frames of the lexical owners, which a name is read through: none above an independent block
edit("interpreter.lm2", [
("""                above :@KernelLmx group\\parent
                while: above != 0
                    held :@InterpreterFrame Interpreter\\state_group_to_ref_InterpreterFrame\\active(state above)
                    if: held != 0
                        return: held
                    above := above\\parent
""", """                above :@KernelLmx group\\parent
                own_name :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) group))
                if: own_name != 0 && Printer\\arena_name_word\\equals(state\\arena own_name "independent") != 0
                    return: 0
                while: above != 0
                    held :@InterpreterFrame Interpreter\\state_group_to_ref_InterpreterFrame\\active(state above)
                    if: held != 0
                        return: held
""" + stop(20, "above", "break") + """                    above := above\\parent
""", 1)])

# a path with a leading `\` is a path from the root of its graph: from inside an independent branch the root is the branch itself
edit("walk.lm2", [
("""                    while: held_in = 0 && out\\container != 0 && out\\container\\parent != 0
""", """                    while: held_in = 0 && out\\container != 0 && out\\container\\parent != 0
                        branch_name :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) out\\container\\parent))
                        if: branch_name != 0 && Printer\\arena_name_word\\equals(state\\arena branch_name "independent") != 0
                            break
""", 1)])
# where a name is not found, the refusal says why if the name is declared above an `independent` block that the method stands in: one method for both roads
WORDS = "the name stands outside of an independent block: give it as an input, or by context"
edit("walk.lm2", [
("""        state_into_to_int:
""", """        arena_group_name_to_int:
            arena :@KernelArena
            group :@KernelLmx
            name :@KernelLmx
            return: int
            # 1 where name is declared only above an `independent` block that group stands in: the search stops there (LMX_semantics, independent)
            cut:
                here :@KernelLmx group
                passed :int 0
                while: here != 0 && name != 0
                    if: passed != 0
                        found :@KernelLmx 0
                        matches :size_t 0U
                        reason :int 0
                        seen :int Builder\\arena_scope_cells_to_int\\scanned(arena here name @found @matches @reason)
                        if: seen != 0 || matches != 0U
                            return: 1
                    said :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) here))
                    if: said != 0 && Printer\\arena_name_word\\equals(arena said "independent") != 0
                        passed := 1
                    here := here\\parent
                return: 0
        ---
        state_into_to_int:
""", 1),
("""            note:
                if: state\\form = 0
                    state\\form := form
""", """            note:
                if: state\\form = 0 && Memory\\left_right_count\\compare(form "name" 5U) = 0 && Walk\\arena_group_name_to_int\\cut(state\\arena state\\group state\\wanted) != 0
                    return: Walk\\state_rule_to_int\\refuse(state "%s")
                if: state\\form = 0
                    state\\form := form
""" % WORDS, 1)])

edit("interpreter.lm2", [
("""                if: found = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")
                record""", """                if: found = 0 && Walk\\arena_group_name_to_int\\cut(state\\arena state\\frame\\group named) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "%s")
                if: found = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")
                record""" % WORDS, 1),
("""                            return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")
                        ready :int""", """                            if: Walk\\arena_group_name_to_int\\cut(state\\arena state\\frame\\group named) != 0
                                return: Interpreter\\state_rule_to_int\\refuse(state "%s")
                            return: Interpreter\\state_rule_to_int\\refuse(state "a name that no place of the method has is not interpreted yet")
                        ready :int""" % WORDS, 1)])

# the builder's lexical lookups, which the translator asks too (one resolution of a declared name): none goes above an independent block
edit("builder.lm2", [
("""                here :@KernelLmx level
                while: here != 0
                    lines :@@ (cast: (@@) here\\storage)
""", """                here :@KernelLmx level
                while: here != 0
""" + stop(20, "here", "return: 0").replace("state\\arena", "arena") + """                    lines :@@ (cast: (@@) here\\storage)
""", 1),
("""                while: here != 0 && found = 0
                    found := Builder\\arena_level_name_to_ref_lmx\\only(arena here name)
""", """                while: here != 0 && found = 0
""" + stop(20, "here", "break").replace("state\\arena", "arena") + """                    found := Builder\\arena_level_name_to_ref_lmx\\only(arena here name)
""", 1),
("""                here :@KernelLmx level
                while: here != 0
                    found :@KernelLmx 0
                    matches :size_t 0U
                    placed :int 0
""", """                here :@KernelLmx level
                while: here != 0
""" + stop(20, "here", "break").replace("state\\arena", "arena") + """                    found :@KernelLmx 0
                    matches :size_t 0U
                    placed :int 0
""", 1)])

# what an activation takes at its entry from the levels above (the names of the outer levels that the method's text names, and those the methods it calls need): none above an independent block
edit("interpreter.lm2", [
("""                here :@KernelLmx group\\parent
                while: failed = 0 && here != 0 && here\\parent != 0
                    cells :@@ (cast: (@@) here\\storage)
""", """                here :@KernelLmx group\\parent
                while: failed = 0 && here != 0 && here\\parent != 0
""" + stop(20, "here", "break") + """                    cells :@@ (cast: (@@) here\\storage)
""", 1),
("""                            while: here != 0 && record = 0 && open = 0
                                held :@@ (cast: (@@) here\\storage)
""", """                            while: here != 0 && record = 0 && open = 0
""" + stop(32, "here", "break") + """                                held :@@ (cast: (@@) here\\storage)
""", 1),
("""                                while: level != 0 && level\\parent != 0 && given_kind = 0
""", """                                while: level != 0 && level\\parent != 0 && given_kind = 0
""" + stop(36, "level", "break"), 1)])

print("ok the search for a name stops at an independent block")
