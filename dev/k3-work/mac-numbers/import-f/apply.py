#!/usr/bin/env python3
# The source of an `import` is an ordinary address from the place where it is written (opus, 25 December), one function for F and the translator.
#   python3 -B apply.py KERNEL   edits KERNEL/{builder,walk,layout}.lm2 in place; every block it replaces must stand there, else it stops and writes nothing
import sys, pathlib

K = pathlib.Path(sys.argv[1])
text = {}
for name in ("builder", "walk", "layout"):
    with open(K / (name + ".lm2"), encoding="utf-8", newline="") as f:
        text[name] = f.read()

def between(name, start, end, new):
    t = text[name]
    assert t.count(start) == 1, (name, "start", start, t.count(start))
    a = t.index(start)
    b = t.index(end, a)
    text[name] = t[:a] + new + t[b:]

def one(name, old, new):
    assert text[name].count(old) == 1, (name, old, text[name].count(old))
    text[name] = text[name].replace(old, new)

SOURCE = '''        arena_operand_owner_to_ref_lmx:
            arena :@KernelArena
            level :@KernelLmx
            slot :@@
            levels :@BuilderLevels
            told :@int
            return: @KernelLmx
            # THE SOURCE of one operand of an `import` written at level, an ordinary address from that place: `@K`, `@K\\G`, `@package.member\\G` (the author, 25 December:
            # `import: @sys.platform`). Asked by F, by the builder and by the translator. `K.*` is the package K of the root. told: 0, or 1 for `K.*`, or 4 where no source is told
            source:
                if: levels = 0
                    return: Builder\\arena_operand_source_to_ref_lmx\\resolved(arena level slot levels told)
                if: levels\\sources_room != 0U
                    at :size_t Builder\\arena_levels_slot_to_size_t\\place(levels slot)
                    if: levels\\sources_slot[at] = (cast: (@) slot)
                        told@ := (cast: (int) (levels\\sources_told[at]))
                        return: (cast: (@KernelLmx) levels\\sources_owner[at])
                owner :@KernelLmx Builder\\arena_operand_source_to_ref_lmx\\resolved(arena level slot levels told)
                Builder\\arena_levels_slot_to_int\\kept(levels slot owner (told@))
                return: owner
        ---
        arena_levels_slot_to_size_t:
            levels :@BuilderLevels
            slot :@@
            return: size_t
            # the place of the operand at slot in the table of the sources asked: its entry, or the empty one where it would stand
            place:
                at :size_t Names\\address_to_size_t\\hash((cast: (@) slot)) & (levels\\sources_room - 1U)
                while: levels\\sources_slot[at] != 0 && levels\\sources_slot[at] != (cast: (@) slot)
                    at := (at + 1U) & (levels\\sources_room - 1U)
                return: at
        ---
        arena_levels_slot_to_int:
            levels :@BuilderLevels
            slot :@@
            owner :@KernelLmx
            told :int
            return: int
            # the answer of the source at slot, kept for the pass. 1 where memory is short: nothing is kept then
            kept:
                if: (levels\\sources_used + 1U) * 2U >= levels\\sources_room
                    wide :size_t 32U
                    if: levels\\sources_room != 0U
                        wide := levels\\sources_room * 2U
                    slots :@@ (cast: (@@) Memory\\count_size\\allocate(wide sizeof(@)))
                    owners :@@ (cast: (@@) Memory\\count_size\\allocate(wide sizeof(@)))
                    tolds :@size_t (cast: (@size_t) Memory\\count_size\\allocate(wide sizeof(size_t)))
                    if: slots = 0 || owners = 0 || tolds = 0
                        Memory\\address\\free(slots)
                        Memory\\address\\free(owners)
                        Memory\\address\\free(tolds)
                        return: 1
                    Memory\\destination_value_count\\fill(slots 0 wide * sizeof(@))
                    old_slots :@@ levels\\sources_slot
                    old_owners :@@ levels\\sources_owner
                    old_tolds :@size_t levels\\sources_told
                    old_room :size_t levels\\sources_room
                    levels\\sources_slot := slots
                    levels\\sources_owner := owners
                    levels\\sources_told := tolds
                    levels\\sources_room := wide
                    k :size_t 0U
                    while: k < old_room
                        if: old_slots[k] != 0
                            to :size_t Builder\\arena_levels_slot_to_size_t\\place(levels (cast: (@@) old_slots[k]))
                            slots[to] := old_slots[k]
                            owners[to] := old_owners[k]
                            tolds[to] := old_tolds[k]
                        k := k + 1U
                    Memory\\address\\free(old_slots)
                    Memory\\address\\free(old_owners)
                    Memory\\address\\free(old_tolds)
                at :size_t Builder\\arena_levels_slot_to_size_t\\place(levels slot)
                if: levels\\sources_slot[at] = 0
                    levels\\sources_used := levels\\sources_used + 1U
                levels\\sources_slot[at] := (cast: (@) slot)
                levels\\sources_owner[at] := (cast: (@) owner)
                levels\\sources_told[at] := (cast: (size_t) told)
                return: 0
        ---
        arena_operand_source_to_ref_lmx:
            arena :@KernelArena
            level :@KernelLmx
            slot :@@
            levels :@BuilderLevels
            told :@int
            return: @KernelLmx
            # what arena_operand_owner_to_ref_lmx says of one operand, found here
            resolved:
                told@ := 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: word = 0
                    return: 0
                count :size_t length(word)
                if: count > 2U && ((cast: (@char) word\\storage))[count - 1U] = '*' && ((cast: (@char) word\\storage))[count - 2U] = '.'
                    told@ := 1
                    ats :size_t Builder\\word\\ats(word)
                    if: ats >= count - 2U
                        return: 0
                    package :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) + ats count - 2U - ats)
                    # the root of the tree first; a parsed source that stands apart from the program's graph has its own packages below it
                    here :@KernelLmx level
                    while: here\\parent != 0
                        here := here\\parent
                    root_slot :@@ Walk\\arena_named_to_ref_ref\\found(arena here package)
                    if: root_slot = 0 || Records\\value\\type_of((cast: (@byte) root_slot@)) != Types\\arena_to_ref_lmx\\structure(arena)
                        here := level
                        while: here\\parent != 0 && (root_slot = 0 || Records\\value\\type_of((cast: (@byte) root_slot@)) != Types\\arena_to_ref_lmx\\structure(arena))
                            root_slot := Walk\\arena_named_to_ref_ref\\found(arena here package)
                            here := here\\parent
                    if: root_slot = 0 || Records\\value\\type_of((cast: (@byte) root_slot@)) != Types\\arena_to_ref_lmx\\structure(arena)
                        told@ := 4
                        return: 0
                    return: (cast: (@KernelLmx) root_slot@)
                owner :@KernelLmx Builder\\arena_operand_step_to_ref_lmx\\at(arena level slot slot levels 0)
                if: owner = 0
                    told@ := 4
                return: owner
        ---
        arena_operand_step_to_ref_lmx:
            arena :@KernelArena
            level :@KernelLmx
            operand :@@
            slot :@@
            levels :@BuilderLevels
            marked :int
            return: @KernelLmx
            # the address at slot, a part of the operand of an `import`: an atom is the first word, `@` stands before it (marked) or in it; a path is its first step and the names after
            at:
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: word = 0
                    return: 0
                if: Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\structure(arena)
                    ats :size_t Builder\\word\\ats(word)
                    if: (marked = 0 && ats = 0U) || ats >= length(word)
                        return: 0
                    bare :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) + ats length(word) - ats)
                    return: Builder\\arena_operand_first_to_ref_lmx\\first(arena level operand bare levels)
                inner :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) inner\\storage)
                if: Printer\\arena_name_word\\equals(arena word "@") != 0
                    if: length(inner) != 1U
                        return: 0
                    return: Builder\\arena_operand_step_to_ref_lmx\\at(arena level operand cells levels 1)
                if: Printer\\arena_name_word\\equals(arena word "\\\\") = 0 || length(inner) < 2U
                    return: 0
                current :@KernelLmx Builder\\arena_operand_step_to_ref_lmx\\at(arena level operand cells levels marked)
                k :size_t 1U
                while: current != 0 && k < length(inner)
                    current := Builder\\arena_member_structure_to_ref_lmx\\named(arena current Names\\arena_slot\\lookup(arena cells + k) levels)
                    k := k + 1U
                return: current
        ---
        arena_operand_first_to_ref_lmx:
            arena :@KernelArena
            level :@KernelLmx
            operand :@@
            name :@KernelLmx
            levels :@BuilderLevels
            return: @KernelLmx
            # the Structure that the first word of an operand names at level: with the dot, a member of a package of the root; else the nearest declaration of the name back and up. At
            # level itself, its declarations and then what the imports written ABOVE the operand's line expose: an `import` acts when it is reached (15.3.2), so a line below has not
            # acted, nor the line itself. Each step goes to an earlier line or to an outer level, so it ends
            first:
                chars :@char (cast: (@char) name\\storage)
                dot :size_t 0U
                while: dot < length(name) && chars[dot] != '.'
                    dot := dot + 1U
                top :@KernelLmx level
                while: top\\parent != 0
                    top := top\\parent
                if: dot < length(name)
                    if: dot = 0U || dot + 1U >= length(name)
                        return: 0
                    module_word :@KernelLmx Names\\arena_bytes_count\\intern(arena chars dot)
                    member_word :@KernelLmx Names\\arena_bytes_count\\intern(arena chars + dot + 1U length(name) - dot - 1U)
                    slot_here :@@ Walk\\arena_named_to_ref_ref\\found(arena top module_word)
                    if: slot_here = 0 || Records\\value\\type_of((cast: (@byte) slot_here@)) != Types\\arena_to_ref_lmx\\structure(arena)
                        return: 0
                    return: Builder\\arena_member_structure_to_ref_lmx\\named(arena (cast: (@KernelLmx) slot_here@) member_word levels)
                if: levels = 0
                    return: Builder\\arena_operand_first_to_ref_lmx\\unlisted(arena level operand name levels)
                found :@KernelLmx 0
                matches :size_t 0U
                reason :int 0
                placed :int 0
                # at its own level an operand sees the declarations ABOVE its line alone (LMX_semantics :899, :908: a matching declaration that appears later is not its referent)
                Builder\\arena_above_cells_to_int\\scanned(arena level (Builder\\arena_cell_slot_to_size_t\\holding(arena level operand)) name @found @matches @reason @placed)
                if: level\\parent = 0 && matches != 0U && Walk\\arena_name_to_int\\heads_statement(arena name) != 0
                    found := 0
                    matches := 0U
                # the cell of the root that the operand stands in: a program's text does not see the kernel's names without the dot (the dot rule, as F)
                if: level\\parent = 0 && arena\\system_end != 0U && matches != 0U
                    line :size_t Builder\\arena_cell_slot_to_size_t\\holding(arena level operand)
                    if: line < length(level) && line >= arena\\system_end
                        Builder\\arena_root_cells_to_int\\seen_by_program(arena level name @found @matches)
                if: matches = 1U && reason = 0
                    return: found
                if: matches != 0U || placed != 0
                    return: 0
                earlier :size_t 0U
                through :@KernelLmx Builder\\arena_operand_above_to_ref_lmx\\imported(arena level operand name levels @earlier)
                if: earlier != 0U
                    return: through
                if: level\\parent = 0
                    return: 0
                above :@KernelLmx level\\parent
                position :size_t 0U
                if: above\\parent = 0
                    roots :@@ (cast: (@@) above\\storage)
                    while: position < length(above) && (cast: (@byte) roots[position]) != (cast: (@byte) level)
                        position := position + 1U
                told :int 0
                higher :@KernelLmx Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena above position levels name @told)
                if: told != 1
                    return: 0
                return: higher
            # the same for the builder's pass, which keeps no lists: the levels below the root are read, the root is asked by the name alone in one pass. An outer level is asked in
            # full, its own `import:` cells too (15.3.2), as F asks it: a source that the pass missed would let it bind a TYPE to a Structure further up that the import hides
            unlisted:
                here :@KernelLmx level
                while: here\\parent != 0
                    found :@KernelLmx 0
                    matches :size_t 0U
                    reason :int 0
                    placed :int 0
                    if: here = level
                        Builder\\arena_above_cells_to_int\\scanned(arena here (Builder\\arena_cell_slot_to_size_t\\holding(arena here operand)) name @found @matches @reason @placed)
                    else:
                        Builder\\arena_scope_cells_to_int\\scanned(arena here name @found @matches @reason)
                        placed := Builder\\arena_scope_places_to_int\\held(arena here name)
                    if: matches = 1U && reason = 0
                        return: found
                    if: matches != 0U || placed != 0
                        return: 0
                    if: here = level
                        earlier :size_t 0U
                        through :@KernelLmx Builder\\arena_operand_above_to_ref_lmx\\imported(arena level operand name levels @earlier)
                        if: earlier != 0U
                            return: through
                    else:
                        Builder\\arena_import_name_to_int\\brings(arena here 0 name @found @matches @reason)
                        if: matches != 0U
                            if: matches = 1U && reason = 0
                                return: found
                            return: 0
                    here := here\\parent
                if: here = level
                    own_found :@KernelLmx 0
                    own_matches :size_t 0U
                    own_reason :int 0
                    own_placed :int 0
                    Builder\\arena_above_cells_to_int\\scanned(arena here (Builder\\arena_cell_slot_to_size_t\\holding(arena here operand)) name @own_found @own_matches @own_reason @own_placed)
                    if: own_matches != 0U
                        if: own_matches = 1U && own_reason = 0
                            return: own_found
                        return: 0
                    root_above :size_t 0U
                    return: Builder\\arena_operand_above_to_ref_lmx\\imported(arena level operand name levels @root_above)
                root_slot :@@ Walk\\arena_named_to_ref_ref\\found(arena here name)
                if: root_slot != 0 && Records\\value\\type_of((cast: (@byte) root_slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                    return: (cast: (@KernelLmx) root_slot@)
                if: here != level
                    brought :@KernelLmx 0
                    count :size_t 0U
                    why :int 0
                    Builder\\arena_import_name_to_int\\brings(arena here 0 name @brought @count @why)
                    if: count = 1U && why = 0
                        return: brought
                    return: 0
                above :size_t 0U
                return: Builder\\arena_operand_above_to_ref_lmx\\imported(arena level operand name levels @above)
        ---
        arena_operand_above_to_ref_lmx:
            arena :@KernelArena
            level :@KernelLmx
            operand :@@
            name :@KernelLmx
            levels :@BuilderLevels
            matches :@size_t
            return: @KernelLmx
            # the Structure of name that the `import:` cells of level written above the one that holds operand expose; how many different ones into matches, 0 where not one alone
            imported:
                cells :@@ (cast: (@@) level\\storage)
                line :size_t Builder\\arena_cell_slot_to_size_t\\holding(arena level operand)
                found :@KernelLmx 0
                at :size_t 0U
                while: at < line && at < length(level)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: label != 0 && length(label) = 6U && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena) && Printer\\arena_name_word\\equals(arena label "import") != 0
                        given :@KernelLmx (cast: (@KernelLmx) cells[at])
                        operands :@@ (cast: (@@) given\\storage)
                        k :size_t 0U
                        while: k < length(given)
                            told :int 0
                            owner :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena level operands + k levels @told)
                            k := k + 1U
                            if: owner != 0
                                one :@KernelLmx Builder\\arena_member_structure_to_ref_lmx\\named(arena owner name levels)
                                if: one != 0 && one != found
                                    found := one
                                    matches@ := matches@ + 1U
                    at := at + 1U
                if: matches@ != 1U
                    return: 0
                return: found
        ---
        arena_above_cells_to_int:
            arena :@KernelArena
            body :@KernelLmx
            until :size_t
            name :@KernelLmx
            found :@@KernelLmx
            matches :@size_t
            reason :@int
            placed :@int
            return: int
            # what arena_scope_cells_to_int and arena_scope_places_to_int say of the cells of body before the cell number until, the modifier groups among them in full
            scanned:
                cells :@@ (cast: (@@) body\\storage)
                at :size_t 0U
                while: at < until && at < length(body)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: label != 0
                        if: reason@ = 0 && Walk\\lmx_text_to_int\\among(label "copy merge") != 0
                            reason@ := 2
                        kind :int Printer\\arena_place\\field(arena cells + at)
                        if: label = name && (kind = Printer\\field\\declaration || kind = Printer\\field\\record)
                            placed@ := 1
                        if: (kind = Printer\\field\\frame || kind = Printer\\field\\group) && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                            inner :@KernelLmx (cast: (@KernelLmx) cells[at])
                            if: label = name && Builder\\arena_cell_name_to_int\\declaring(arena inner name) = 0
                                found@ := inner
                                matches@ := matches@ + 1U
                            if: label != name && Modifiers\\arena_name_to_int\\modifier(arena label) != 0
                                Builder\\arena_scope_cells_to_int\\scanned(arena inner name found matches reason)
                                if: Builder\\arena_scope_places_to_int\\held(arena inner name) != 0
                                    placed@ := 1
                    at := at + 1U
                return: 0
        ---
        arena_cell_slot_to_size_t:
            arena :@KernelArena
            body :@KernelLmx
            slot :@@
            return: size_t
            # the number of the cell of body whose Structure has slot among its cells; 0 where none has
            holding:
                cells :@@ (cast: (@@) body\\storage)
                wanted :uintptr_t (cast: (uintptr_t) slot)
                at :size_t 0U
                while: at < length(body)
                    if: Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        one :@KernelLmx (cast: (@KernelLmx) cells[at])
                        start :uintptr_t (cast: (uintptr_t) one\\storage)
                        if: wanted >= start && wanted < start + (cast: (uintptr_t) (length(one) * sizeof(@)))
                            return: at
                    at := at + 1U
                return: length(body)
        ---
        arena_member_structure_to_ref_lmx:
            arena :@KernelArena
            owner :@KernelLmx
            name :@KernelLmx
            levels :@BuilderLevels
            return: @KernelLmx
            # the Structure of the name that owner holds, under its modifiers too; 0 where it holds none, or two
            named:
                if: owner = 0 || name = 0
                    return: 0
                held :@KernelLmx 0
                count :size_t 0U
                row :@BuilderLevel 0
                if: levels != 0
                    row := Builder\\arena_levels_to_ref_row\\get(arena levels owner)
                if: row != 0
                    spot :size_t Builder\\row_name_to_size_t\\place(row name)
                    if: row\\names[spot] != 0
                        held := (cast: (@KernelLmx) row\\held[spot])
                        count := row\\matches[spot]
                else:
                    ignored :int 0
                    Builder\\arena_scope_cells_to_int\\scanned(arena owner name @held @count @ignored)
                if: count != 1U
                    return: 0
                return: held
        ---
'''
between("builder", "        arena_operand_owner_to_ref_lmx:\n", "        arena_operand_name_to_int:\n", SOURCE)
one("builder", "                Memory\\address\\free(levels\\rows)\n                Memory\\address\\free(levels)\n",
    "                Memory\\address\\free(levels\\rows)\n                Memory\\address\\free(levels\\sources_slot)\n                Memory\\address\\free(levels\\sources_owner)\n                Memory\\address\\free(levels\\sources_told)\n                Memory\\address\\free(levels)\n")
one("layout", "        BuilderLevels:\n            rows :@@\n            slots :size_t, used :size_t\n",
    "        BuilderLevels:\n            rows :@@\n            slots :size_t, used :size_t\n            # the source of each operand of an `import` once asked (kernel/builder.lm2 arena_operand_owner_to_ref_lmx): its slot, the Structure it addresses or 0, what was told of it\n            sources_slot :@@, sources_owner :@@, sources_told :@size_t\n            sources_room :size_t, sources_used :size_t\n")

EXPOSED = '''            # 1 where the operand at slot of an `import` of level exposes a Structure of that name
            exposed:
                told :int 0
                owner :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena level slot 0 @told)
                if: owner = 0 || told = 1
                    return: 0
                cells :@@ (cast: (@@) owner\\storage)
                at :size_t 0U
                while: at < length(owner)
                    if: Names\\arena_slot\\lookup(arena cells + at) = name && Records\\value\\type_of((cast: (@byte) cells[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        return: 1
                    at := at + 1U
                return: 0
        ---
'''
between("builder", "            # 1 where the operand at slot of an `import` of level exposes a Structure of that name\n", "        arena_structure:\n", EXPOSED)

# the source kept beside a word goes: a source is asked from its place, and the lists of the levels answer each step at once
one("builder", "                Memory\\address\\free(row\\resolved)\n", "")
between("builder", "            # the source of an import that the root's walk found, kept beside its word;", "            # one Structure of the name more:", "")
one("builder", "                resolved :@@ (cast: (@@) Memory\\count_size\\allocate(wide sizeof(@)))\n", "")
one("builder", "                if: names = 0 || held = 0 || matches = 0 || resolved = 0 || places = 0\n                    Memory\\address\\free(resolved)\n",
    "                if: names = 0 || held = 0 || matches = 0 || places = 0\n")
one("builder", "                old_resolved :@@ row\\resolved\n", "")
one("builder", "                row\\resolved := resolved\n", "")
one("builder", "                        row\\resolved[to] := old_resolved[at]\n", "")
one("builder", "                Memory\\address\\free(old_resolved)\n", "")
one("layout", "            # beside a name, the source of an import that the root holds more than once, once found (kernel/builder.lm2 arena_operand_owner_to_ref_lmx)\n            resolved :@@\n", "")

# the translator: the Structures that an import exposes
WALK = '''        state_slot_name_to_ref_lmx:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            return: @KernelLmx
            # for a caller that has no level of its own (the sljit package of docs/runtime_server and its test): the operand is asked from the root, and the provider is in import_owner
            exposed:
                top :@KernelLmx state\\method
                while: top != 0 && top\\parent != 0
                    top := top\\parent
                if: top = 0
                    return: 0
                return: Walk\\state_level_slot_name_to_ref_lmx\\exposed(state top slot name)
        ---
        state_level_slot_name_to_ref_lmx:
            state :@WalkState
            level :@KernelLmx
            slot :@@
            name :@KernelLmx
            return: @KernelLmx
            # an operand of an `import` written at level, `@layout`, `@sys.platform`, `@K\\G` (semantics 15.3.2: «`import` reads one or more explicit sources and exposes their root constant
            # declarations»): the Structure that the operand addresses from that place (Builder arena_operand_owner_to_ref_lmx, which F asks too), and among its cells the Structures named
            # name, which that import exposes, each counted in state named; the first one is the answer; 0 where there is none
            exposed:
                arena :@KernelArena state\\arena
                if: state\\levels = 0
                    state\\levels := Builder\\arena_to_ref_levels\\open(state\\arena)
                told :int 0
                owner :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena level slot state\\levels @told)
                if: owner = 0
                    return: 0
                state\\import_owner := owner
'''
between("walk", "        state_slot_name_to_ref_lmx:\n", "                cells :@@ (cast: (@@) owner\\storage)\n", WALK)
one("walk", "Walk\\state_slot_name_to_ref_lmx\\exposed(state operands + k name)", "Walk\\state_level_slot_name_to_ref_lmx\\exposed(state holder operands + k name)")

# the translator: the constants that an import exposes
one("walk", '''                top_of :@KernelLmx 0
                here :@KernelLmx state\\group
''', '''                here :@KernelLmx state\\group
''')
one("walk", '''                    if: top_of = 0
                        top_of := state\\method
                        while: top_of != 0 && top_of\\parent != 0
                            top_of := top_of\\parent
                        if: top_of = 0
                            return: 0
''', "")
between("walk", "                            source_name :@KernelLmx 0\n", "                            if: source = chosen\n",
'''                            if: state\\levels = 0
                                state\\levels := Builder\\arena_to_ref_levels\\open(state\\arena)
                            told :int 0
                            source :@KernelLmx Builder\\arena_operand_owner_to_ref_lmx\\source(arena here given + k state\\levels @told)
                            k := k + 1U
                            if: source = 0
                                continue
''')

for name, t in text.items():
    with open(K / (name + ".lm2"), "w", encoding="utf-8", newline="") as f:
        f.write(t)
print("applied")
