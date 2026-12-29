"""COUNTING ONLY, not a part of any release (opus, 29 December; the author: «у списка нет типа, у массива есть»).

The translator writes one line to the file named by LMX_AXES_LOG where a TYPED Array (never a written list) is given to a place whose Array
has another number of axes: a declaration, an assignment, an input, a result, a field, a pointer to an Array. Nothing is refused.

    AXES|<kind>|<axes of the place>|<axes of the source>|<folder of the translation>|<method>|<the statement>

kind: open1 where the place has one axis with no written count (`[]int` from `[2][3]int`; fable_pc settles it), else axes.

A SECOND COUNT (DECISIONS #initial-value-names-what-is-above; the author, 29 December: a name is sought backward on its own level, and on
every side through the levels above; a path through `\\` is lawful in any direction): only a name of the SAME level written below.

    NAMES|<class>|<0, or outer:<level> where the name is also declared before on a level above>|<level>|<declared name>|<named>|<folder>|<statement>

A       a bare name in an initial value, written below on the same level
B       the same under `@`
A-type  the TYPE of a field names a Structure of the same level written below
U       (lawful, for the second column) a bare name in an initial value whose declaration stands on a level above, written below
U-type  (lawful) the same for the TYPE of a field

Not counted: paths, anything a level above, statements that are not declarations (a method's locals before declaration the translator
refuses already; a call in root code to a method written below is not looked for). A text inside a string and what is not translated is not seen.

    python3 count.py <folder lmx-dev/kernel-3/kernel of a base tree>
"""

import pathlib
import sys

walk = pathlib.Path(sys.argv[1]) / "walk.lm2"
text = walk.read_text()


def lines(indent, *rows):
    return "".join(" " * indent + r + "\n" for r in rows)


anchor = lines(12, "admits:") + lines(16,
    "arena :@KernelArena state\\arena",
    "if: receiver = 0 || source = 0 || Walk\\arena_type_to_int\\array(arena receiver) = 0 || Walk\\arena_type_to_int\\array(arena source) = 0",
    "    return: 0")
assert text.count(anchor) == 1, text.count(anchor)
added = lines(16,
    "# COUNTING ONLY: a typed Array given to a place of another number of axes",
    'logged :@char c.getenv("LMX_AXES_LOG")',
    "if: logged != 0",
    "    held_to :@KernelTypeFields (cast: (@KernelTypeFields) receiver\\storage)",
    "    held_from :@KernelTypeFields (cast: (@KernelTypeFields) source\\storage)",
    "    axes_to :@KernelLmx (cast: (@KernelLmx) (held_to\\axes)@)",
    "    axes_from :@KernelLmx (cast: (@KernelLmx) (held_from\\axes)@)",
    "    if: axes_to != 0 && axes_from != 0 && length(axes_to) != length(axes_from)",
    '        word :@char "axes"',
    "        if: length(axes_to) = 1U",
    "            only :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(axes_to 0U))",
    "            if: only = 0 || Records\\value\\type_of(only) != Types\\arena_to_ref_lmx\\size(arena)",
    '                word := "open1"',
    '        sink :@c.FILE c.fopen(logged "a")',
    "        if: sink != 0",
    '            here :@char c.getenv("PWD")',
    '            c.fprintf(sink "AXES|%s|%llu|%llu|%s|" word (cast: (ulonglong) length(axes_to)) (cast: (ulonglong) length(axes_from)) here)',
    "            if: state\\method != 0",
    "                who :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) state\\method))",
    "                if: who != 0",
    '                    c.fprintf(sink "%.*s" (cast: (int) length(who)) (cast: (@char) who\\storage))',
    "            c.fputc('|' sink)",
    "            if: state\\statement_cell != 0",
    "                one :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)",
    "                if: one != 0",
    "                    of_one :@@ (cast: (@@) one\\storage)",
    "                    of_one[0] := state\\statement_cell[0]",
    "                    shown :@KernelLmx Writer\\arena_structure\\text(arena one)",
    "                    if: shown != 0",
    "                        chars :@char (cast: (@char) shown\\storage)",
    "                        at :size_t 0U",
    "                        while: at < length(shown) && at < 200U",
    "                            if: chars[at] = '\\n'",
    "                                c.fputc('~' sink)",
    "                            else:",
    "                                c.fputc((cast: (int) chars[at]) sink)",
    "                            at := at + 1U",
    "            c.fputc('\\n' sink)",
    "            c.fclose(sink)")
text = text.replace(anchor, anchor + added)

# the second count: a walk of the whole graph at the root, once; the names are asked of the walk's own scan of a level
method = r"""        # COUNTING ONLY: 1 where a cell of the data before limit defines a method of that name (the walk's scan of declarations does not see one)
        state_method_named_to_int:
            state :@WalkState
            level :@KernelLmx
            named :@KernelLmx
            limit :size_t
            return: int
            found:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) level\storage)
                seen :size_t 0U
                while: seen < length(level) && seen < limit
                    if: Names\arena_slot\lookup(arena cells + seen) = named && UnitDeclarations\arena_slot_to_int\is_method(arena cells + seen) != 0
                        return: 1
                    seen := seen + 1U
                return: 0
        ---
        # COUNTING ONLY (the author, 29 December): a name of the SAME level written below; all that stands a level above is seen on every side
        state_names_below_to_int:
            state :@WalkState
            level :@KernelLmx
            depth :size_t
            at :size_t
            declared :@KernelLmx
            named :@KernelLmx
            statement :@@
            kind :int
            value :@@
            under :int
            deep :size_t
            return: int
            counted:
                arena :@KernelArena state\arena
                logged :@char c.getenv("LMX_AXES_LOG")
                if: logged = 0 || level = 0 || depth > 120U
                    return: 0
                cells :@@ (cast: (@@) level\storage)
                seen :size_t 0U
                while: seen < length(level)
                    field_name :@KernelLmx 0
                    if: Builder\arena_place_declared_to_ref_lmx\head(arena cells + seen @field_name) = 0
                        field_name := 0
                        if: Printer\arena_place\field(arena cells + seen) = Printer\field\record
                            field_name := Names\arena_slot\lookup(arena cells + seen)
                    if: field_name != 0
                        typed_noted :int Walk\state_names_below_to_int\typed(state level 0U seen field_name)
                    child :@KernelLmx (cast: (@KernelLmx) (cells + seen)@)
                    if: child != 0 && Records\value\type_of((cast: (@byte) child)) = Types\arena_to_ref_lmx\structure(arena)
                        held_name :@KernelLmx 0
                        declaration :int 0
                        if: Builder\arena_place_declared_to_ref_lmx\head(arena cells + seen @held_name) != 0 && held_name != 0
                            declaration := 1
                        if: declaration != 0 && length(child) > 2U
                            parts :@@ (cast: (@@) child\storage)
                            part :size_t 2U
                            while: part < length(child)
                                noted :int Walk\state_names_below_to_int\used(state level 0U seen held_name 0 cells + seen 0 parts + part 0 0U)
                                part := part + 1U
                        inner :int Walk\state_names_below_to_int\counted(state child depth + 1U)
                    seen := seen + 1U
                return: 0
            # one value cell of the declaration at position `at` of level. kind: 0 ordinary, 1 a field step of a path, 2 the head of a longer path,
            # 3 the one cell of `\name`; under: inside `@`
            used:
                arena :@KernelArena state\arena
                if: deep > 60U || value = 0
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena value)
                below :@KernelLmx (cast: (@KernelLmx) value@)
                if: below != 0 && Records\value\type_of((cast: (@byte) below)) = Types\arena_to_ref_lmx\structure(arena)
                    addressed :int under
                    path :int 0
                    assigns :int 0
                    if: word != 0 && Printer\arena_name_word\equals(arena word "\\") != 0
                        path := 1
                    if: word != 0 && Printer\arena_name_word\equals(arena word ":=") != 0
                        assigns := 1
                    if: word != 0 && (Printer\arena_name_word\equals(arena word "@") != 0 || Printer\arena_name_word\equals(arena word "var@") != 0)
                        addressed := 1
                    # a Frame is named by its word alone: `helper(2)` is the Frame `helper`; a word that is no declared name is never found
                    if: kind != 1 && path = 0 && assigns = 0 && word != 0
                        asked_call :int Walk\state_names_below_to_int\asked(state level 0U at declared word statement addressed + Walk\state_names_below_to_int\formed(state level 0U at declared 0 statement kind))
                    items :@@ (cast: (@@) below\storage)
                    item :size_t 0U
                    while: item < length(below)
                        field_step :int 0
                        if: path != 0
                            field_step := 2
                            if: length(below) = 1U
                                field_step := 3
                            if: item > 0U
                                field_step := 1
                        if: assigns = 0 || item > 0U
                            noted :int Walk\state_names_below_to_int\used(state level 0U at declared 0 statement field_step items + item addressed deep + 1U)
                        item := item + 1U
                    return: 0
                if: kind = 1 || Printer\arena_place\field(arena value) != Printer\field\atom || word = 0
                    return: 0
                return: Walk\state_names_below_to_int\asked(state level 0U at declared word statement under + Walk\state_names_below_to_int\formed(state level 0U at declared 0 statement kind))
            formed:
                if: kind = 2 || kind = 3
                    return: 10
                return: 0
            # kind: 1 under `@`, 10 written through a path
            asked:
                arena :@KernelArena state\arena
                if: named = 0 || declared = 0 || named = declared || kind / 10 = 1
                    return: 0
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                state\wanted := named
                state\found := 0
                above :c.NameHit sys.c\zero(c.NameHit)
                above\level := 2
                Walk\state_container_limit_into_to_int\scan(state level at @above)
                everywhere :c.NameHit sys.c\zero(c.NameHit)
                everywhere\level := 2
                state\found := 0
                if: above\hits = 0 && Walk\state_method_named_to_int\found(state level named at) != 0
                    above\hits := 1
                if: above\hits = 0
                    Walk\state_container_limit_into_to_int\scan(state level (cast: (size_t) -1) @everywhere)
                    if: everywhere\hits = 0 && Walk\state_method_named_to_int\found(state level named (cast: (size_t) -1)) != 0
                        everywhere\hits := 1
                upward :int 0
                if: above\hits = 0 && everywhere\hits = 0
                    inner_level :@KernelLmx level
                    upper_level :@KernelLmx level\parent
                    steps :size_t 0U
                    while: upper_level != 0 && steps < 64U
                        stop_at :size_t (cast: (size_t) -1)
                        up_cells :@@ (cast: (@@) upper_level\storage)
                        turn :size_t 0U
                        while: turn < length(upper_level)
                            if: (cast: (@KernelLmx) (up_cells + turn)@) = inner_level
                                stop_at := turn + 1U
                            turn := turn + 1U
                        early :c.NameHit sys.c\zero(c.NameHit)
                        early\level := 2
                        state\found := 0
                        Walk\state_container_limit_into_to_int\scan(state upper_level stop_at @early)
                        if: early\hits != 0 || Walk\state_method_named_to_int\found(state upper_level named stop_at) != 0
                            break
                        later :c.NameHit sys.c\zero(c.NameHit)
                        later\level := 2
                        state\found := 0
                        Walk\state_container_limit_into_to_int\scan(state upper_level (cast: (size_t) -1) @later)
                        if: later\hits != 0 || Walk\state_method_named_to_int\found(state upper_level named (cast: (size_t) -1)) != 0
                            upward := 1
                            break
                        inner_level := upper_level
                        upper_level := upper_level\parent
                        steps := steps + 1U
                if: above\hits != 0 || (everywhere\hits = 0 && upward = 0)
                    state\wanted := kept_wanted
                    state\found := kept_found
                    return: 0
                # the same name at an enclosing level, declared before the place this one stands in: the author's rule would bind it there, silently
                outer_of :@KernelLmx 0
                inside :@KernelLmx level
                holder :@KernelLmx level\parent
                climbed :size_t 0U
                while: holder != 0 && outer_of = 0 && climbed < 64U
                    limit_in :size_t (cast: (size_t) -1)
                    held_cells :@@ (cast: (@@) holder\storage)
                    look :size_t 0U
                    while: look < length(holder)
                        if: (cast: (@KernelLmx) (held_cells + look)@) = inside
                            limit_in := look
                        look := look + 1U
                    met_outer :c.NameHit sys.c\zero(c.NameHit)
                    met_outer\level := 2
                    state\found := 0
                    Walk\state_container_limit_into_to_int\scan(state holder limit_in @met_outer)
                    if: met_outer\hits != 0
                        outer_of := holder
                    inside := holder
                    holder := holder\parent
                    climbed := climbed + 1U
                state\wanted := kept_wanted
                state\found := kept_found
                sink :@c.FILE c.fopen(c.getenv("LMX_AXES_LOG") "a")
                if: sink = 0
                    return: 0
                letter :@char "A"
                if: kind % 10 = 1
                    letter := "B"
                if: upward != 0
                    letter := "U"
                c.fprintf(sink "NAMES|%s|" letter)
                if: outer_of = 0
                    c.fputs("0|" sink)
                else:
                    named_level :@KernelLmx Names\arena_address\lookup(arena (cast: (@) outer_of))
                    if: named_level != 0
                        c.fprintf(sink "outer:%.*s|" (cast: (int) length(named_level)) (cast: (@char) named_level\storage))
                    else:
                        c.fputs("outer|" sink)
                of_level :@KernelLmx Names\arena_address\lookup(arena (cast: (@) level))
                if: of_level != 0
                    c.fprintf(sink "%.*s" (cast: (int) length(of_level)) (cast: (@char) of_level\storage))
                c.fprintf(sink "|%.*s|%.*s|%s|" (cast: (int) length(declared)) (cast: (@char) declared\storage) (cast: (int) length(named)) (cast: (@char) named\storage) c.getenv("PWD"))
                one :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                if: one != 0
                    of_one :@@ (cast: (@@) one\storage)
                    of_one[0] := statement[0]
                    shown :@KernelLmx Writer\arena_structure\text(arena one)
                    if: shown != 0
                        chars :@char (cast: (@char) shown\storage)
                        k :size_t 0U
                        while: k < length(shown) && k < 200U
                            if: chars[k] = '\n'
                                c.fputc('~' sink)
                            else:
                                c.fputc((cast: (int) chars[k]) sink)
                            k := k + 1U
                c.fputc('\n' sink)
                c.fclose(sink)
                return: 0
            # the TYPE of the field `declared`, at cell at of level, as written: each name in it that a level holds as a Structure
            typed:
                arena :@KernelArena state\arena
                logged :@char c.getenv("LMX_AXES_LOG")
                if: logged = 0 || declared = 0 || level = 0
                    return: 0
                held :@@ (cast: (@@) level\storage)
                field :@KernelLmx (cast: (@KernelLmx) (held + at)@)
                if: field = 0 || Records\value\type_of((cast: (@byte) field)) != Types\arena_to_ref_lmx\structure(arena) || length(field) < 2U
                    return: 0
                of_field :@@ (cast: (@@) field\storage)
                return: Walk\state_names_below_to_int\typed_in(state level 0U at declared 0 0 0 of_field + 1 0 0U)
            typed_in:
                arena :@KernelArena state\arena
                if: deep > 8U || value = 0
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena value)
                below :@KernelLmx (cast: (@KernelLmx) value@)
                if: below != 0 && Records\value\type_of((cast: (@byte) below)) = Types\arena_to_ref_lmx\structure(arena)
                    if: word != 0 && Printer\arena_name_word\equals(arena word "\\") != 0
                        return: 0
                    items :@@ (cast: (@@) below\storage)
                    item :size_t 0U
                    while: item < length(below)
                        inner :int Walk\state_names_below_to_int\typed_in(state level 0U at declared 0 0 0 items + item 0 deep + 1U)
                        item := item + 1U
                if: word = 0 || length(word) = 0U
                    return: 0
                letters :@char (cast: (@char) word\storage)
                skip :size_t 0U
                while: skip < length(word) && (letters[skip] = '@' || letters[skip] = '[' || letters[skip] = ']' || (letters[skip] >= '0' && letters[skip] <= '9'))
                    skip := skip + 1U
                if: skip >= length(word)
                    return: 0
                bare :@KernelLmx Names\arena_bytes_count\intern(arena letters + skip length(word) - skip)
                return: Walk\state_names_below_to_int\typed_probe(state level 0U at declared bare)
            typed_probe:
                arena :@KernelArena state\arena
                if: named = 0
                    return: 0
                here :@KernelLmx level
                placed :size_t at
                climbed :size_t 0U
                while: here != 0 && climbed < 64U
                    of_here :@@ (cast: (@@) here\storage)
                    found :size_t (cast: (size_t) -1)
                    turn :size_t 0U
                    while: turn < length(here) && found = (cast: (size_t) -1)
                        one :@KernelLmx (cast: (@KernelLmx) (of_here + turn)@)
                        if: one != 0 && Records\value\type_of((cast: (@byte) one)) = Types\arena_to_ref_lmx\structure(arena) && Names\arena_slot\lookup(arena of_here + turn) = named
                            its_name :@KernelLmx 0
                            if: Builder\arena_place_declared_to_ref_lmx\head(arena of_here + turn @its_name) = 0
                                found := turn
                        turn := turn + 1U
                    if: found != (cast: (size_t) -1)
                        if: found <= placed
                            return: 0
                        sink :@c.FILE c.fopen(c.getenv("LMX_AXES_LOG") "a")
                        if: sink = 0
                            return: 0
                        column :@char "A-type"
                        if: here != level
                            column := "U-type"
                        c.fprintf(sink "NAMES|%s|0|" column)
                        of_level :@KernelLmx Names\arena_address\lookup(arena (cast: (@) level))
                        if: of_level != 0
                            c.fprintf(sink "%.*s" (cast: (int) length(of_level)) (cast: (@char) of_level\storage))
                        c.fprintf(sink "|%.*s|%.*s|%s|\n" (cast: (int) length(declared)) (cast: (@char) declared\storage) (cast: (int) length(named)) (cast: (@char) named\storage) c.getenv("PWD"))
                        c.fclose(sink)
                        return: 0
                    upper :@KernelLmx here\parent
                    if: upper != 0
                        placed := Records\arena_list_child_to_size_t\position(arena upper here)
                    here := upper
                    climbed := climbed + 1U
                return: 0
        ---
"""
heading = "        state_array_text_to_int:\n"
assert text.count(heading) == 1
text = text.replace(heading, method + heading)
root_anchor = lines(16, "root_code :int (cast: (int) (state\\r0 != 0 && body = state\\method && state\\method = state\\code_root))")
assert text.count(root_anchor) == 1, text.count(root_anchor)
text = text.replace(root_anchor, root_anchor + lines(16, "if: root_code != 0", "    names_noted :int Walk\\state_names_below_to_int\\counted(state body 0U)"))
walk.write_text(text)
print("the counting lines of the axes and of the names below are in")
