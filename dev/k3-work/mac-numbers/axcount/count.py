"""COUNTING ONLY, not a part of any release (opus, 29 December; the author: «у списка нет типа, у массива есть»).

The translator writes one line to the file named by LMX_AXES_LOG where a TYPED Array (never a written list) is given to a place whose Array
has another number of axes: a declaration, an assignment, an input, a result, a field, a pointer to an Array. Nothing is refused.

    AXES|<kind>|<axes of the place>|<axes of the source>|<folder of the translation>|<method>|<the statement>

kind: open1 where the place has one axis with no written count (`[]int` from `[2][3]int`; fable_pc settles it), else axes.

A SECOND COUNT (opus, the same day; the author: «запрет смотреть вперёд это общее правило и в кадре и в графе», «code знает поля своего
data так как будто они у него в шапке», «Путь через \\ законен в любую сторону»): a name that looks forward, one line in the same file:

    NAMES|<class>|<0, or outer:<level> where the name is declared before on an enclosing level>|<level>|<declared name>|<named>|<folder>|<statement>

A  a bare name in an initial value of DATA, declared below on the same level: an error, to be moved.
B  the same under `@`.
C  a method's code names, bare, what its own data declares below it: lawful.
D  a name in an initial value written through a path (`\\name`, `name\\…`): lawful. Paths in code are not reported.
E  `catch` and other operators with an order of their own: lawful; not reported.
F  code names, bare, what is written below on an outer level, or a local before its declaration: a list for fable_pc, untouched.

The names of a path after its first step, the input named on the left of `:=` in a call, and the TYPE of a declaration are not asked.
A program's text inside a string of a test and whatever is not translated is not seen.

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
method = r"""        # COUNTING ONLY: the Structure that the TYPE of the field `declared`, at cell seen of level, leads to; 0 where none
        state_type_model_to_ref_lmx:
            state :@WalkState
            level :@KernelLmx
            seen :size_t
            declared :@KernelLmx
            return: @KernelLmx
            modelled:
                arena :@KernelArena state\arena
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                state\wanted := declared
                state\found := 0
                met :c.NameHit sys.c\zero(c.NameHit)
                met\level := 2
                Walk\state_container_limit_into_to_int\scan(state level seen + 1U @met)
                state\wanted := kept_wanted
                state\found := kept_found
                if: met\hits = 0 || met\type = 0
                    return: (cast: (@KernelLmx) 0)
                return: Walk\state_model_to_ref_lmx\of_type(state met\type 0)
        ---
        # COUNTING ONLY: the TYPE of a declaration names a Structure defined further on (fable_pc, 29 December: under the rule, class A-type); a
        # circle (the Structure leads back by its own TYPEs) is marked: it is mended by a path `:@\Later`, never by a move
        state_type_below_to_int:
            state :@WalkState
            level :@KernelLmx
            seen :size_t
            declared :@KernelLmx
            model :@KernelLmx
            depth :size_t
            return: int
            noted:
                arena :@KernelArena state\arena
                logged :@char c.getenv("LMX_AXES_LOG")
                if: logged = 0 || declared = 0 || level = 0
                    return: 0
                target :@KernelLmx Walk\state_type_model_to_ref_lmx\modelled(state level seen declared)
                if: target = 0
                    return: 0
                here :@KernelLmx level
                placed :size_t seen
                climbed :size_t 0U
                while: here != 0 && climbed < 64U
                    if: here = target
                        return: 0
                    if: target\parent = here
                        where_defined :size_t Records\arena_list_child_to_size_t\position(arena here target)
                        if: where_defined <= placed
                            return: 0
                        circle :int Walk\state_type_below_to_int\reaches(state level seen declared target 0U)
                        sink :@c.FILE c.fopen(logged "a")
                        if: sink = 0
                            return: 0
                        column :@char "A-type"
                        if: circle != 0
                            column := "A-type-circle"
                        c.fprintf(sink "NAMES|%s|" column)
                        if: here = level
                            c.fputs("0|" sink)
                        else:
                            c.fputs("outer|" sink)
                        of_level :@KernelLmx Names\arena_address\lookup(arena (cast: (@) level))
                        if: of_level != 0
                            c.fprintf(sink "%.*s" (cast: (int) length(of_level)) (cast: (@char) of_level\storage))
                        c.fprintf(sink "|%.*s|" (cast: (int) length(declared)) (cast: (@char) declared\storage))
                        of_target :@KernelLmx Names\arena_address\lookup(arena (cast: (@) target))
                        if: of_target != 0
                            c.fprintf(sink "%.*s" (cast: (int) length(of_target)) (cast: (@char) of_target\storage))
                        c.fprintf(sink "|%s|\n" c.getenv("PWD"))
                        c.fclose(sink)
                        return: 0
                    upper :@KernelLmx here\parent
                    if: upper != 0
                        placed := Records\arena_list_child_to_size_t\position(arena upper here)
                    here := upper
                    climbed := climbed + 1U
                return: 0
            # 1 where model holds a field whose TYPE leads back to level
            reaches:
                arena :@KernelArena state\arena
                if: depth > 6U || model = 0 || Records\value\type_of((cast: (@byte) model)) != Types\arena_to_ref_lmx\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) model\storage)
                walked :size_t 0U
                while: walked < length(model)
                    member :@KernelLmx 0
                    if: Builder\arena_place_declared_to_ref_lmx\head(arena cells + walked @member) = 0
                        member := 0
                        if: Printer\arena_place\field(arena cells + walked) = Printer\field\record
                            member := Names\arena_slot\lookup(arena cells + walked)
                    if: member != 0
                        onward :@KernelLmx Walk\state_type_model_to_ref_lmx\modelled(state model walked member)
                        if: onward != 0 && onward != model
                            if: onward = level
                                return: 1
                            if: Walk\state_type_below_to_int\reaches(state level seen declared onward depth + 1U) != 0
                                return: 1
                    walked := walked + 1U
                return: 0
        ---
        # COUNTING ONLY: 1 where a cell of the data before limit defines a method of that name (the walk's scan of declarations does not see one)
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
        # COUNTING ONLY: an initial value of DATA that names what is declared only below it on the same level (classes A, B, D)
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
                        typed_noted :int Walk\state_type_below_to_int\noted(state level seen field_name)
                    child :@KernelLmx (cast: (@KernelLmx) (cells + seen)@)
                    if: child != 0 && Records\value\type_of((cast: (@byte) child)) = Types\arena_to_ref_lmx\structure(arena)
                        held_name :@KernelLmx 0
                        declaration :int 0
                        if: Builder\arena_place_declared_to_ref_lmx\head(arena cells + seen @held_name) != 0 && held_name != 0
                            declaration := 1
                        code :int 0
                        if: declaration = 0 && UnitDeclarations\arena_slot_to_int\is_method(arena cells + seen) != 0
                            if: Unit\state_slot_to_int\holds_method(state cells + seen) = 0 && Walk\state_cell_check_to_int\form(state cells + seen) = 0
                                code := 1
                        if: code != 0
                            coded :int Walk\state_code_names_to_int\scanned(state child)
                        else:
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
                if: named = 0 || declared = 0 || named = declared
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
                if: above\hits != 0 || everywhere\hits = 0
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
                if: kind / 10 = 1
                    letter := "D"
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
        ---
        # COUNTING ONLY: a bare name in a method's code that is declared only further on (classes C, F)
        state_code_names_to_int:
            state :@WalkState
            method :@KernelLmx
            names :@@KernelLmx
            count :@size_t
            top :size_t
            value :@@
            input :int
            deep :size_t
            named :@KernelLmx
            return: int
            scanned:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) method\storage)
                list :@@KernelLmx (cast: (@@KernelLmx) Memory\count_size\allocate(4096U sizeof(@)))
                if: list = 0
                    return: 0
                list_count :size_t 0U
                seen :size_t 0U
                while: seen < length(method)
                    field_name :@KernelLmx 0
                    if: Builder\arena_place_declared_to_ref_lmx\head(arena cells + seen @field_name) = 0
                        field_name := 0
                        if: Printer\arena_place\field(arena cells + seen) = Printer\field\record
                            field_name := Names\arena_slot\lookup(arena cells + seen)
                    if: field_name != 0
                        typed_noted :int Walk\state_type_below_to_int\noted(state method seen field_name)
                    noted :int Walk\state_code_names_to_int\used(state method list @list_count seen cells + seen 0 0U)
                    kept :int Walk\state_code_names_to_int\declare(state method list @list_count seen cells + seen 0)
                    seen := seen + 1U
                Memory\address\free(list)
                return: 0
            # one cell of the statement number top. input: 1 an argument of a call (the left of `:=` names an input), 2 a step of a path after its
            # first; 3 (declare) an `name := value` of `T: a := x, b := y`. What a block declares stands only inside it: the count goes back on leaving
            used:
                arena :@KernelArena state\arena
                if: deep > 80U || value = 0
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena value)
                below :@KernelLmx (cast: (@KernelLmx) value@)
                if: below != 0 && Records\value\type_of((cast: (@byte) below)) = Types\arena_to_ref_lmx\structure(arena)
                    path :int 0
                    assigns :int 0
                    calling :int 0
                    typed :int 0
                    if: word != 0 && (Printer\arena_name_word\equals(arena word "catch") != 0 || Printer\arena_name_word\equals(arena word "catch:") != 0)
                        return: 0
                    if: word != 0 && Printer\arena_name_word\equals(arena word "\\") != 0
                        path := 1
                    if: word != 0 && Printer\arena_name_word\equals(arena word ":=") != 0
                        assigns := 1
                    # `T: a := x, b := y` declares a and b; the Frame of such a line is named `T`
                    if: word != 0 && length(word) > 1U
                        if: Printer\arena_name\composite(arena word) != 0 || ((cast: (@char) word\storage))[0U] = '@'
                            typed := 3
                    if: word != 0 && (Printer\arena_name_word\equals(arena word "int") != 0 || Printer\arena_name_word\equals(arena word "size_t") != 0 || Printer\arena_name_word\equals(arena word "char") != 0 || Printer\arena_name_word\equals(arena word "longlong") != 0 || Printer\arena_name_word\equals(arena word "ulonglong") != 0 || Printer\arena_name_word\equals(arena word "long") != 0 || Printer\arena_name_word\equals(arena word "uint") != 0 || Printer\arena_name_word\equals(arena word "byte") != 0 || Printer\arena_name_word\equals(arena word "double") != 0)
                        typed := 3
                    start :size_t 0U
                    local_name :@KernelLmx 0
                    if: Builder\arena_place_declared_to_ref_lmx\head(arena value @local_name) != 0 && local_name != 0
                        start := 2U
                    else:
                        if: path = 0 && assigns = 0 && typed = 0 && input != 2 && word != 0
                            asked_head :int Walk\state_code_names_to_int\asked(state method names count top value 0 0U word)
                    entry :size_t count@
                    items :@@ (cast: (@@) below\storage)
                    item :size_t start
                    while: item < length(below)
                        holds :@KernelLmx (cast: (@KernelLmx) items[item])
                        nested :int 1
                        if: holds = 0 || Records\value\type_of((cast: (@byte) holds)) != Types\arena_to_ref_lmx\structure(arena)
                            nested := 0
                        skipped :int 0
                        handed :int calling
                        if: path != 0
                            if: nested = 0
                                skipped := 1
                            if: item > 0U
                                handed := 2
                        # the left of a nested `:=` is mostly the name of an input of the callee; only a statement of the method writes to a place
                        if: assigns != 0 && item = 0U && deep != 0U && nested = 0
                            skipped := 1
                        if: skipped = 0
                            noted :int Walk\state_code_names_to_int\used(state method names count top items + item handed deep + 1U)
                        kept :int Walk\state_code_names_to_int\declare(state method names count top items + item typed)
                        item := item + 1U
                    # (what a `T: a := x` line declares stands on for the lines below it)
                    if: typed = 0
                        count@ := entry
                    return: 0
                if: input = 2 || word = 0 || Printer\arena_place\field(arena value) != Printer\field\atom
                    return: 0
                bare :@KernelLmx word
                if: length(word) > 1U && ((cast: (@char) word\storage))[length(word) - 1U] = '['
                    bare := Names\arena_bytes_count\intern(arena (cast: (@char) word\storage) length(word) - 1U)
                return: Walk\state_code_names_to_int\asked(state method names count top value 0 0U bare)
            declare:
                arena :@KernelArena state\arena
                if: value = 0
                    return: 0
                added :@KernelLmx 0
                cell_kind :int Printer\arena_place\field(arena value)
                if: cell_kind = Printer\field\declaration || cell_kind = Printer\field\record
                    added := Names\arena_slot\lookup(arena value)
                if: cell_kind = Printer\field\frame || cell_kind = Printer\field\group
                    local_head :@KernelLmx 0
                    if: Builder\arena_place_declared_to_ref_lmx\head(arena value @local_head) != 0
                        added := local_head
                    if: added = 0 && input = 3
                        pair :@KernelLmx (cast: (@KernelLmx) value@)
                        pair_word :@KernelLmx Names\arena_slot\lookup(arena value)
                        if: pair != 0 && pair_word != 0 && Printer\arena_name_word\equals(arena pair_word ":=") != 0 && length(pair) != 0U
                            added := Names\arena_slot\lookup(arena (cast: (@@) pair\storage))
                if: added != 0 && count@ < 4096U
                    names[count@] := added
                    count@ := count@ + 1U
                return: 0
            asked:
                arena :@KernelArena state\arena
                if: named = 0
                    return: 0
                have :size_t 0U
                while: have < count@
                    if: names[have] = named
                        return: 0
                    have := have + 1U
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                state\wanted := named
                letter :@char 0
                here :c.NameHit sys.c\zero(c.NameHit)
                here\level := 2
                state\found := 0
                Walk\state_container_limit_into_to_int\scan(state method top + 1U @here)
                settled :int (cast: (int) (here\hits != 0))
                if: settled = 0
                    whole :c.NameHit sys.c\zero(c.NameHit)
                    whole\level := 2
                    state\found := 0
                    Walk\state_container_limit_into_to_int\scan(state method (cast: (size_t) -1) @whole)
                    if: whole\hits != 0
                        settled := 1
                        letter := "F"
                inside :@KernelLmx method
                holder :@KernelLmx method\parent
                own :int 1
                climbed :size_t 0U
                while: settled = 0 && holder != 0 && climbed < 64U
                    held_cells :@@ (cast: (@@) holder\storage)
                    limit_in :size_t (cast: (size_t) -1)
                    look :size_t 0U
                    while: look < length(holder)
                        if: (cast: (@KernelLmx) (held_cells + look)@) = inside
                            limit_in := look + 1U
                        look := look + 1U
                    near :c.NameHit sys.c\zero(c.NameHit)
                    near\level := 2
                    state\found := 0
                    Walk\state_container_limit_into_to_int\scan(state holder limit_in @near)
                    if: near\hits = 0 && Walk\state_method_named_to_int\found(state holder named limit_in) != 0
                        near\hits := 1
                    if: near\hits != 0
                        settled := 1
                    else:
                        far :c.NameHit sys.c\zero(c.NameHit)
                        far\level := 2
                        state\found := 0
                        Walk\state_container_limit_into_to_int\scan(state holder (cast: (size_t) -1) @far)
                        if: far\hits = 0 && Walk\state_method_named_to_int\found(state holder named (cast: (size_t) -1)) != 0
                            far\hits := 1
                        if: far\hits != 0
                            settled := 1
                            letter := "F"
                            if: own != 0
                                letter := "C"
                    own := 0
                    inside := holder
                    holder := holder\parent
                    climbed := climbed + 1U
                state\wanted := kept_wanted
                state\found := kept_found
                if: letter = 0
                    return: 0
                sink :@c.FILE c.fopen(c.getenv("LMX_AXES_LOG") "a")
                if: sink = 0
                    return: 0
                c.fprintf(sink "NAMES|%s|0|" letter)
                of_data :@KernelLmx 0
                if: method\parent != 0
                    of_data := Names\arena_address\lookup(arena (cast: (@) method\parent))
                if: of_data != 0
                    c.fprintf(sink "%.*s\\" (cast: (int) length(of_data)) (cast: (@char) of_data\storage))
                of_method :@KernelLmx Names\arena_address\lookup(arena (cast: (@) method))
                if: of_method != 0
                    c.fprintf(sink "%.*s" (cast: (int) length(of_method)) (cast: (@char) of_method\storage))
                c.fprintf(sink "||%.*s|%s|" (cast: (int) length(named)) (cast: (@char) named\storage) c.getenv("PWD"))
                one :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)
                if: one != 0
                    of_one :@@ (cast: (@@) one\storage)
                    of_one[0] := ((cast: (@@) method\storage))[top]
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
