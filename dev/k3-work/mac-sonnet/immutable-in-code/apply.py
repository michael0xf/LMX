# apply.py KERNELFOLDER: `immutable:` in a method body (mac-sonnet; FORM.md, accepted by fable_pc). Lays over the sources of 234 (build/texts/r234/gen/sources, C
# fcbb5128cb8d124c) with no refusal. Done on both roads: the block is read as a block, modifier blocks nest; a write by name, by path or by an element under it is
# refused (a pointer's own replacement is the one condition, `immutable_written`); a declaration whose target is not immutable is refused; `@n` of an immutable number
# is refused as not written yet; on the interpreter's road the Arrays and Structures declared take their rows, so a write through a pointer is refused, and the row
# leaves at the sweep. Seen on one generation of 234: the programs of mac-haiku/immutable-code-rows, and the rows of ROWS.tsv here. NOT done: three generations and
# the table (the lead).
import pathlib, sys

root = pathlib.Path(sys.argv[1])

def edit(name, pairs):
    path = root / name
    s = path.read_text(encoding='utf-8')
    for old, new, times in pairs:
        if s.count(old) != times:
            sys.exit('%s: not found %d time(s): %s' % (name, times, old.strip()[:100]))
        s = s.replace(old, new)
    path.write_text(s, encoding='utf-8', newline='\n')

WORDS = 'the place is immutable: nothing writes it (LMX_semantics 9.3.2)'
CONST = 'the binding is const: nothing writes it by name (LMX_semantics :1648)'

# the walk remembers that it met an `immutable:` block of a body: only then is a write asked about one (a program without one pays a comparison)
edit('layout.lm2', [
    ('            address_of :@@\n', '            address_of :@@\n            # 1 once the walk met an `immutable:` block of a method body\n            frozen_met :int\n', 1),
])

# the translator
edit('walk.lm2', [
    ('                state\\answer := (cast: (@OperationAnswer) Memory\\count_size\\allocate(1U sizeof(OperationAnswer)))\n',
     '                state\\answer := (cast: (@OperationAnswer) Memory\\count_size\\allocate(1U sizeof(OperationAnswer)))\n                state\\frozen_met := 0\n', 1),
    ('''                if: state\\flat != 0 && Walk\\lmx_text_to_int\\among(word "const") != 0
''', '''                if: state\\flat != 0 && Walk\\lmx_text_to_int\\among(word "immutable") != 0
                    state\\frozen_met := 1
                    if: Walk\\state_slot_to_int_unfrozen\\found(state slot) != 0
                        return: Walk\\state_rule_to_int\\refuse(state "a branch under `immutable:` refers to what is not immutable (LMX_semantics 9.3.2)")
                    if: Walk\\state_slot_to_int_numbers\\addressed(state slot) != 0
                        return: Walk\\state_rule_to_int\\refuse(state "the address of an immutable number is not written yet (LMX_semantics 9.3.2)")
                if: state\\flat != 0 && Walk\\lmx_text_to_int\\among(word "const immutable") != 0
''', 1),
    # a modifier over a modifier: the block that holds the name and every modifier block around it are asked
    ('''                label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) met\\owner))
                return: (cast: (int) (label != 0 && Printer\\arena_name_word\\equals(arena label "const") != 0))
        ---
        # a composite occurrence `(i)name`''', '''                block :@KernelLmx met\\owner
                while: block != 0
                    label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) block))
                    if: label = 0 || Modifiers\\arena_name_to_int\\modifier(arena label) = 0
                        return: 0
                    if: Printer\\arena_name_word\\equals(arena label "const") != 0
                        return: 1
                    block := block\\parent
                return: 0
        ---
        state_met_to_int_immutable:
            state :@WalkState
            met :@NameHit
            return: int
            held:
                if: met\\owner = 0
                    return: 0
                arena :@KernelArena state\\arena
                block :@KernelLmx met\\owner
                while: block != 0
                    label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) block))
                    if: label = 0 || Modifiers\\arena_name_to_int\\modifier(arena label) = 0
                        return: 0
                    if: Printer\\arena_name_word\\equals(arena label "immutable") != 0
                        return: 1
                    block := block\\parent
                return: 0
        ---
        state_slot_immutable_written:
            state :@WalkState
            slot :@@
            return: int
            # a write that an `immutable:` of the body forbids: the place by its name, unless it is a pointer, whose replacement writes no value (:1656; the one
            # condition), and a path or an element whose first name stands under it
            immutable_written:
                if: state\\frozen_met = 0
                    return: 0
                arena :@KernelArena state\\arena
                leaf :@@ Walk\\state_grouped_to_ref_ref\\left(state slot)
                name :@KernelLmx 0
                own :int 0
                if: Printer\\arena_place\\field(arena leaf) = Printer\\field\\atom
                    name := Names\\arena_slot\\lookup(arena leaf)
                    own := 1
                if: Walk\\arena_slot_to_int\\path(arena leaf) != 0
                    steps :@KernelLmx (cast: (@KernelLmx) leaf@)
                    if: length(steps) = 0U
                        return: 0
                    name := Names\\arena_slot\\lookup(arena (cast: (@@) steps\\storage))
                if: own = 0 && name = 0
                    name := Names\\arena_slot\\lookup(arena leaf)
                if: name = 0 || length(name) = 0U
                    return: 0
                # an element `a[i]` stands as the name `a[` over its index: a write of it writes the value of `a`
                if: ((cast: (@char) name\\storage))[length(name) - 1U] = '['
                    own := 0
                    name := Names\\arena_bytes_count\\find(arena (cast: (@char) name\\storage) length(name) - 1U)
                if: name = 0
                    return: 0
                kept :@KernelLmx state\\wanted
                state\\wanted := name
                met :c.NameHit sys.c\\zero(c.NameHit)
                found :int Walk\\state_into_to_int\\find(state @met)
                state\\wanted := kept
                if: (found != 1 && found != 2) || Walk\\state_met_to_int_immutable\\held(state @met) = 0
                    return: 0
                if: own = 0
                    return: 1
                return: (cast: (int) (met\\type = 0 || Walk\\arena_type_to_int\\pointer(arena met\\type) = 0))
        ---
        # a composite occurrence `(i)name`''', 1),
    ('''                            return: Walk\\state_rule_to_int\\refuse(state "%s")
                        fielded :@KernelLmx''' % CONST,
     '''                            return: Walk\\state_rule_to_int\\refuse(state "%s")
                        if: Walk\\state_slot_immutable_written\\immutable_written(state written + each_named) != 0
                            return: Walk\\state_rule_to_int\\refuse(state "%s")
                        fielded :@KernelLmx''' % (CONST, WORDS), 1),
    ('''        ---
        state_met_to_int_immutable:''', '''        ---
        state_slot_to_int_unfrozen:
            state :@WalkState
            slot :@@
            return: int
            # a declaration of an `immutable:` block of a body whose value is `@Name` of a Structure that is not immutable: what the text shows is refused at
            # translation (9.3.2, a stored external reference)
            found:
                arena :@KernelArena state\\arena
                block :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) block\\storage)
                at :size_t 0U
                while: at < length(block)
                    declared :@KernelLmx 0
                    if: Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared) != 0
                        body :@KernelLmx (cast: (@KernelLmx) cells[at])
                        inner :@@ (cast: (@@) body\\storage)
                        if: length(body) = 3U && Records\\value\\type_of((cast: (@byte) inner[2])) = Types\\arena_to_ref_lmx\\structure(arena) && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + 2U) "@") != 0
                            over :@KernelLmx (cast: (@KernelLmx) inner[2])
                            if: length(over) = 1U
                                aimed :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) over\\storage))
                                # the Structure of that name by the levels upward; one that is not found here is left to the run
                                node :@KernelLmx 0
                                up :@KernelLmx block
                                while: up != 0 && node = 0
                                    members :@@ (cast: (@@) up\\storage)
                                    k :size_t 0U
                                    while: k < length(up) && node = 0
                                        if: Names\\arena_slot\\lookup(arena members + k) = aimed && members[k] != 0
                                            if: Records\\value\\type_of((cast: (@byte) members[k])) = Types\\arena_to_ref_lmx\\structure(arena)
                                                node := (cast: (@KernelLmx) members[k])
                                        k := k + 1U
                                    up := up\\parent
                                if: node != 0 && Walk\\state_immutable_to_int\\holds(state node) = 0
                                    return: 1
                    at := at + 1U
                return: 0
        ---
        state_met_to_int_immutable:''', 1),
    ('''        ---
        state_met_to_int_immutable:''', '''        ---
        state_node_name_to_int_address:
            state :@WalkState
            node :@KernelLmx
            name :@KernelLmx
            return: int
            # whether `@name` stands anywhere in the tree of node
            taken:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) node\\storage)
                at :size_t 0U
                while: at < length(node)
                    if: cells[at] != 0 && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        held :@KernelLmx (cast: (@KernelLmx) cells[at])
                        label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: label != 0 && Printer\\arena_name_word\\equals(arena label "@") != 0 && length(held) = 1U
                            if: Names\\arena_slot\\lookup(arena (cast: (@@) held\\storage)) = name
                                return: 1
                        if: Walk\\state_node_name_to_int_address\\taken(state held name) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_slot_to_int_numbers:
            state :@WalkState
            slot :@@
            return: int
            # a number declared in an `immutable:` block whose address is taken in the method: an address with no row would let a write through it (not written yet)
            addressed:
                arena :@KernelArena state\\arena
                block :@KernelLmx (cast: (@KernelLmx) slot@)
                if: block\\parent = 0
                    return: 0
                cells :@@ (cast: (@@) block\\storage)
                at :size_t 0U
                while: at < length(block)
                    declared :@KernelLmx 0
                    named :@KernelLmx 0
                    held_type :@KernelLmx 0
                    if: Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared) != 0
                        body :@KernelLmx (cast: (@KernelLmx) cells[at])
                        inner :@@ (cast: (@@) body\\storage)
                        word :@KernelLmx Names\\arena_slot\\lookup(arena inner + 1U)
                        if: length(body) = 3U && word != 0 && Records\\value\\type_of((cast: (@byte) word)) = Types\\arena_to_ref_lmx\\characters(arena)
                            held_type := Types\\arena_bytes_description\\get(arena (cast: (@char) word\\storage) length(word))
                            named := declared
                    if: named = 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record
                        held_type := Records\\value\\type_of((cast: (@byte) cells[at]))
                        named := Names\\arena_slot\\lookup(arena cells + at)
                    if: named != 0 && held_type != 0 && Types\\item_to_ref_lmx\\numeric(held_type) != 0
                        if: Walk\\state_node_name_to_int_address\\taken(state block\\parent named) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_met_to_int_immutable:''', 1),
])

# the interpreter
def sites(s):
    return s

interp = root / 'interpreter.lm2'
s = interp.read_text(encoding='utf-8')
def once(old, new, times=1):
    global s
    if s.count(old) != times:
        sys.exit('interpreter.lm2: not found %d time(s): %s' % (times, old.strip()[:100]))
    s = s.replace(old, new)

once('''                if: word != 0 && cell_kind = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "const") != 0
''', '''                if: word != 0 && cell_kind = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "immutable") != 0
                    return: Interpreter\\state_structure_to_int\\frozen(state (cast: (@KernelLmx) slot@))
                if: word != 0 && cell_kind = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "const") != 0
''')
# an `immutable:` block: its statements, then the values it declared take their rows, so that a write through any path or pointer is refused
once('''            walked:
                flow :int Interpreter\\flows\\next
                # a block that a suspended activation stands in has its level already
''', '''            # an `immutable:` block of a body: its statements, then the values that it declared take their rows of `immutable`, so that a write by any path or
            # through a pointer is refused (`protected`)
            frozen:
                flow :int Interpreter\\state_structure_to_int\\statements(state code)
                if: flow != Interpreter\\flows\\next
                    return: flow
                return: Interpreter\\state_structure_to_int\\marked(state code)
            marked:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) code\\storage)
                at :size_t 0U
                while: at < length(code)
                    named :@KernelLmx 0
                    # a declaration stands as its frame, or as the record the builder made of it (an Array)
                    if: Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @named) = 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record
                        named := Names\\arena_slot\\lookup(arena cells + at)
                    if: named != 0
                        found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                        if: found != 0 && found@ != 0
                            of_value :@KernelLmx Records\\value\\type_of((cast: (@byte) found@))
                            if: of_value != 0 && Interpreter\\state_type_to_int\\pointered(state of_value) != 0
                                # a pointer is not made immutable here; its Structure must be so already (9.3.2: a stored external reference)
                                target :@byte (cast: (@byte) (cast: (@@) found@)@)
                                if: target != 0 && Arena\\arena_address\\held_value(arena target) != 0 && Records\\value\\type_of(target) = Types\\arena_to_ref_lmx\\structure(arena) && Modifiers\\arena_node_to_int\\frozen(arena (cast: (@KernelLmx) target)) = 0
                                    return: Interpreter\\state_rule_to_int\\refuse(state "a branch under `immutable:` refers to what is not immutable (LMX_semantics 9.3.2)")
                            else:
                                if: of_value = Types\\arena_to_ref_lmx\\structure(arena) && GraphTransfer\\arena_node_branch_to_int_retained\\sound(arena (cast: (@KernelLmx) found@) (cast: (@KernelLmx) found@)) = 0
                                    return: Interpreter\\state_rule_to_int\\refuse(state "a branch under `immutable:` refers to what is not immutable (LMX_semantics 9.3.2)")
                                if: ModifierMarks\\arena_word_address_to_int\\add(arena ModifierMarks\\words\\immutable_word (cast: (@) found@)) != 0
                                    return: Interpreter\\flows\\memory
                    block :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: block != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Modifiers\\arena_name_to_int\\modifier(arena block) != 0
                        inner :int Interpreter\\state_structure_to_int\\marked(state (cast: (@KernelLmx) cells[at]))
                        if: inner != Interpreter\\flows\\next
                            return: inner
                    at := at + 1U
                return: Interpreter\\flows\\next
            walked:
                flow :int Interpreter\\flows\\next
                # a block that a suspended activation stands in has its level already
''')
once('if: headed != 0 && Printer\\arena_name_word\\equals(state\\arena headed "const") != 0\n',
     'if: headed != 0 && (Printer\\arena_name_word\\equals(state\\arena headed "const") != 0 || Printer\\arena_name_word\\equals(state\\arena headed "immutable") != 0)\n')
# the answer of the question: 0, 1 the binding is const, 2 the value is immutable
once('''                    return: (cast: (int) (state\\bound_cells[at + at + 1U] != 0))
''', '''                    if: state\\bound_cells[at + at + 1U] = (cast: (@) state\\bound_cells)
                        return: 2
                    return: (cast: (int) (state\\bound_cells[at + at + 1U] != 0))
''')
once('''                if: Printer\\arena_place\\field(state\\arena cell) = Printer\\field\\composite
                    answer := Walk\\state_slot_to_int_const\\bound(walking cell)
''', '''                if: Printer\\arena_place\\field(state\\arena cell) = Printer\\field\\composite
                    answer := Walk\\state_slot_to_int_const\\bound(walking cell)
                if: answer = 0
                    walking\\frozen_met := 1
                if: answer = 0 && Walk\\state_slot_immutable_written\\immutable_written(walking cell) != 0
                    answer := 2
''')
once('''                if: answer != 0
                    state\\bound_cells[at + at + 1U] := (cast: (@) cell)
                return: answer
''', '''                if: answer = 1
                    state\\bound_cells[at + at + 1U] := (cast: (@) cell)
                if: answer = 2
                    state\\bound_cells[at + at + 1U] := (cast: (@) state\\bound_cells)
                return: answer
''')
once('''                    if: flow = Interpreter\\flows\\next && Interpreter\\state_cell_to_int_const\\bound(state place_slot) != 0
                        flow := Interpreter\\state_rule_to_int\\refuse(state "%s")
''' % CONST, '''                    if: flow = Interpreter\\flows\\next && Interpreter\\state_cell_to_int_const\\bound(state place_slot) = 1
                        flow := Interpreter\\state_rule_to_int\\refuse(state "%s")
                    if: flow = Interpreter\\flows\\next && Interpreter\\state_cell_to_int_const\\bound(state place_slot) = 2
                        flow := Interpreter\\state_rule_to_int\\refuse(state "%s")
''' % (CONST, WORDS))
once('''                if: Interpreter\\state_cell_to_int_const\\bound(state cells) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "%s")
''' % CONST, '''                held_by :int Interpreter\\state_cell_to_int_const\\bound(state cells)
                if: held_by = 1
                    return: Interpreter\\state_rule_to_int\\refuse(state "%s")
                if: held_by = 2
                    return: Interpreter\\state_rule_to_int\\refuse(state "%s")
''' % (CONST, WORDS))
once('''                if: Interpreter\\state_cell_to_int_const\\bound(state (cast: (@@) holder\\storage)) != 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "%s")
''' % CONST, '''                held_by :int Interpreter\\state_cell_to_int_const\\bound(state (cast: (@@) holder\\storage))
                if: held_by = 1
                    return: Interpreter\\state_rule_to_int\\refuse(state "%s")
                if: held_by = 2
                    return: Interpreter\\state_rule_to_int\\refuse(state "%s")
''' % (CONST, WORDS))
once('''            addressed:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
''', '''            addressed:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) = 1U && Printer\\arena_place\\field(arena (cast: (@@) holder\\storage)) = Printer\\field\\atom
                    of_name :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))
                    if: of_name != 0 && of_name@ != 0
                        of_type :@KernelLmx Records\\value\\type_of((cast: (@byte) of_name@))
                        if: of_type != 0 && Types\\item_to_ref_lmx\\numeric(of_type) != 0 && Interpreter\\state_cell_to_int_const\\bound(state (cast: (@@) holder\\storage)) = 2
                            return: Interpreter\\state_rule_to_int\\refuse(state "the address of an immutable number is not written yet (LMX_semantics 9.3.2)")
''')
interp.write_text(s, encoding='utf-8', newline='\n')
print('immutable: in a method body')
