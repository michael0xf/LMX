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
                # of a path `S\\x` the first name is the one looked for
                if: name != 0 && Records\\value\\type_of((cast: (@byte) name)) = Types\\arena_to_ref_lmx\\characters(arena)
                    path_chars :@char (cast: (@char) name\\storage)
                    step_at :size_t 1U
                    while: step_at < length(name) && path_chars[step_at] != '\\\\'
                        step_at := step_at + 1U
                    if: step_at < length(name)
                        name := Names\\arena_bytes_count\\intern(arena path_chars step_at)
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

# the word of a TYPE that is declared above the block only is refused by the same words, not left to C (the question "is it declared anywhere" says yes for it)
edit("walk.lm2", [
("""                if: Walk\\state_word_to_int\\declared_anywhere(state word) != 0
                    return: 0
                state\\wanted := word
                return: 1
""", """                if: state\\group != 0 && Walk\\arena_group_name_to_int\\cut(state\\arena state\\group word) != 0
                    state\\wanted := word
                    Walk\\state_rule_to_int\\refuse(state "WORDS")
                    return: 1
                if: Walk\\state_word_to_int\\declared_anywhere(state word) != 0
                    return: 0
                state\\wanted := word
                return: 1
""".replace("WORDS", WORDS), 1)])

# a TYPE declared above an independent block (opus, 27 December): the word was not found and so went to C as a TYPE of C
edit("walk.lm2", [
("""                if: found = 0
                    return: 0
                described :@KernelLmx Walk\\state_owner_to_ref_lmx\\described(state found)
""", """                if: found = 0
                    if: state\\group != 0 && Walk\\arena_group_name_to_int\\cut(state\\arena state\\group tail) != 0
                        state\\wanted := tail
                        Walk\\state_rule_to_int\\refuse(state "WORDS")
                    return: 0
                described :@KernelLmx Walk\\state_owner_to_ref_lmx\\described(state found)
""".replace("WORDS", WORDS), 1)])
edit("interpreter.lm2", [
("""                if: c.strcmp(state\\rule "a place of this TYPE is not interpreted yet") != 0 || Printer\\arena_place\\field(state\\arena slot) != Printer\\field\\declaration
                    return: came
""", """                if: c.strcmp(state\\rule "a place of this TYPE is not interpreted yet") = 0
                    cut_named :@KernelLmx 0
                    cut_written :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(state\\arena slot @cut_named)
                    if: cut_written != 0 && Records\\value\\type_of((cast: (@byte) cut_written)) = Types\\arena_to_ref_lmx\\characters(state\\arena)
                        cut_ats :size_t Builder\\arena_word_to_size_t\\ats(state\\arena cut_written)
                        cut_word :@KernelLmx cut_written
                        if: cut_ats != 0U && cut_ats < length(cut_written)
                            cut_word := Names\\arena_bytes_count\\intern(state\\arena (cast: (@char) cut_written\\storage) + cut_ats length(cut_written) - cut_ats)
                        if: cut_word != 0 && Walk\\arena_group_name_to_int\\cut(state\\arena state\\frame\\group cut_word) != 0
                            state\\rule := "WORDS"
                            return: came
                if: c.strcmp(state\\rule "a place of this TYPE is not interpreted yet") != 0 || Printer\\arena_place\\field(state\\arena slot) != Printer\\field\\declaration
                    return: came
""".replace("WORDS", WORDS), 1)])

# the same words where the interpreter calls by a path or takes an address, and where the translator writes the header of an input
edit("interpreter.lm2", [
("""                if: callee = 0 || callee\\parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee (cast: (@KernelLmx) steps[last]) 0)
""", """                if: (callee = 0 || callee\\parent = 0) && Walk\\arena_group_name_to_int\\cut(state\\arena state\\frame\\group Names\\arena_slot\\lookup(arena steps)) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "WORDS")
                if: callee = 0 || callee\\parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee (cast: (@KernelLmx) steps[last]) 0)
""".replace("WORDS", WORDS), 1),
("""                    if: model = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "the address of what is no place of an activation is not interpreted yet")
""", """                    if: model = 0 && Walk\\arena_group_name_to_int\\cut(state\\arena state\\frame\\group Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage))) != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "WORDS")
                    if: model = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "the address of what is no place of an activation is not interpreted yet")
""".replace("WORDS", WORDS), 1)])
edit("unit.lm2", [
("""Memory\\left_right_count\\compare(state\\form "test (" 6U) = 0 || Memory\\left_right_cou""", """Memory\\left_right_count\\compare(state\\form "test (" 6U) = 0 || Memory\\left_right_count\\compare(state\\form "the name stands o" 17U) = 0 || Memory\\left_right_cou""", 1)])

# a call of a name that stands outside only: the same words, not "a call reached through a path is not written yet"
edit("walk.lm2", [
("""                # a name the program declares somewhere, which the translator does not reach from here, is not a method it lacks
                top_level :@KernelLmx group
""", """                if: Walk\\arena_group_name_to_int\\cut(arena group name) != 0
                    return: "WORDS"
                # a name the program declares somewhere, which the translator does not reach from here, is not a method it lacks
                top_level :@KernelLmx group
""".replace("WORDS", WORDS), 1)])

# an `import:` of a source that is nowhere was passed over in silence (opus, 27 December): one pass over the program's tree at the translator's entry; both roads are built by it.
# Of a name that stands above an independent block only, the words of the block
IMPORT_METHOD = """        arena_node_to_int_import:
            arena :@KernelArena
            refused :@@KernelLmx
            node :@KernelLmx
            return: int
            # every `import` cell of node and of the Structures it holds: each operand has a source (Builder arena_operand_owner_to_ref_lmx, the one the walk asks); else a refusal. 0, or 1
            # where memory is short
            checked:
                if: node = 0
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                at :size_t 0U
                while: at < length(node)
                    element :@byte (cast: (@byte) cells[at])
                    if: element != 0 && Records\\value\\type_of(element) = Types\\arena_to_ref_lmx\\structure(arena)
                        child :@KernelLmx (cast: (@KernelLmx) element)
                        label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: label != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena label "import") != 0
                            operands :@@ (cast: (@@) child\\storage)
                            k :size_t 0U
                            while: k < length(child)
                                told :int 0
                                source :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena node operands + k 0 @told)
                                if: source = 0
                                    if: Unit\\arena_node_slot_to_int_import\\nowhere(arena refused node operands + k) != 0
                                        return: 1
                                k := k + 1U
                        else:
                            if: child\\parent = node && Unit\\arena_node_to_int_import\\checked(arena refused child) != 0
                                return: 1
                    at := at + 1U
                return: 0
        ---
        arena_node_slot_to_int_import:
            arena :@KernelArena
            refused :@@KernelLmx
            node :@KernelLmx
            slot :@@
            return: int
            # the refusal of the operand at slot of an `import` of node, told with its first name
            nowhere:
                spot :@@ slot
                marked :int 0
                while: Printer\\arena_place\\field(arena spot) = Printer\\field\\frame
                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena spot) "@") != 0
                        marked := 1
                    inner :@KernelLmx (cast: (@KernelLmx) spot@)
                    if: length(inner) = 0U
                        break
                    spot := (cast: (@@) inner\\storage)
                word :@KernelLmx Names\\arena_slot\\lookup(arena spot)
                first :@KernelLmx 0
                # a word with no `@` and no `.*` is no source (the book writes `import: @Name` and `import: name.*`)
                bare_word :int 0
                if: word != 0 && Records\\value\\type_of((cast: (@byte) word)) = Types\\arena_to_ref_lmx\\characters(arena)
                    chars :@char (cast: (@char) word\\storage)
                    ats :size_t Builder\\arena_word_to_size_t\\ats(arena word)
                    stop :size_t length(word)
                    if: stop > 2U && chars[stop - 1U] = '*' && chars[stop - 2U] = '.'
                        stop := stop - 2U
                        marked := 1
                    if: marked = 0 && ats = 0U
                        bare_word := 1
                    if: ats < stop
                        first := Names\\arena_bytes_count\\intern(arena chars + ats stop - ats)
                rule :@LowerText LowerOut\\to_ref_text\\new()
                if: rule = 0
                    return: 1
                if: bare_word != 0
                    LowerOut\\text_word_to_int\\add(rule "an import takes an address, `@Name`, or a package, `name.*`: a word without `@` brings nothing")
                else:
                    if: first != 0 && Walk\\arena_group_name_to_int\\cut(arena node first) != 0
                        LowerOut\\text_word_to_int\\add(rule "WORDS")
                    else:
                        LowerOut\\text_word_to_int\\add(rule "the source of this import is nowhere: no Structure and no package of this name stands above it or further out")
                if: first != 0
                    LowerOut\\text_char_to_int\\put(rule ' ')
                    LowerOut\\text_lmx_to_int\\add(rule first)
                noted :int Unit\\arena_refused_text_node_to_int\\note(arena refused rule node)
                LowerOut\\text_to_int\\release(rule)
                return: noted
        ---
""".replace("WORDS", WORDS)
p = K + "/unit.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
anchor = """        arena_refused_word_node_to_int:
            arena :@KernelArena
"""
assert s.count(anchor) == 1, "unit anchor"
s = s.replace(anchor, IMPORT_METHOD + anchor)
entry_old = """                    if: outcome = 0
                        root := top
                        if: top = entry
"""
assert s.count(entry_old) == 1, "unit entry"
s = s.replace(entry_old, """                    if: outcome = 0 && top != root
                        # once for each tree: the sources of its imports
                        before_imports :size_t length(state\\unwritten)
                        if: Unit\\arena_node_to_int_import\\checked(arena @(state\\unwritten) top) != 0
                            outcome := 1
                        if: outcome = 0 && length(state\\unwritten) != before_imports
                            outcome := 1
                    if: outcome = 0
                        root := top
                        if: top = entry
""")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))

# the kernel's own dead operand, the first find of the check: `@numbers` names nothing (the module is `Numbers`, its methods are called by path)
edit("admission.lm2", [("""        import: @layout @numbers
""", """        import: @layout
""", 1)])

# an `import:` inside an independent block does not find an outer Structure (opus: packages only): the operand's climb stops at the block, both of the builder's roads
edit("builder.lm2", [
("""                if: level\\parent = 0
                    return: 0
                above :@KernelLmx level\\parent
""", """                if: level\\parent = 0
                    return: 0
                blocked_word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) level))
                if: blocked_word != 0 && Printer\\arena_name_word\\equals(arena blocked_word "independent") != 0
                    return: 0
                above :@KernelLmx level\\parent
""", 1),
("""                            return: 0
                    here := here\\parent
                if: here = level
""", """                            return: 0
                    stopped_word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) here))
                    if: stopped_word != 0 && Printer\\arena_name_word\\equals(arena stopped_word "independent") != 0
                        return: 0
                    here := here\\parent
                if: here = level
""", 1)])
# the interpreter's other call road says the words too
edit("interpreter.lm2", [
("""                    return: NativeRows\\state_slot_char_char_to_int\\c_made(state slot "*" 0)
                if: callee = 0 || callee\\parent = 0
""", """                    return: NativeRows\\state_slot_char_char_to_int\\c_made(state slot "*" 0)
                if: (callee = 0 || callee\\parent = 0) && Walk\\arena_group_name_to_int\\cut(state\\arena state\\frame\\group word) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "WORDS")
                if: callee = 0 || callee\\parent = 0
""".replace("WORDS", WORDS), 1)])

print("ok the search for a name stops at an independent block")
