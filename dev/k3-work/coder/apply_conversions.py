# apply_conversions.py TREE, over refs/opus/232N and apply_tables_three.py. The author, 29 December, through opus: «Да не важно как, на lmx. В чем проблема подменить что-то или
# удалить в таблице?»; fable_pc the same day: the standard arithmetic pairs are rows too, the table is `[][3]@` {from, to, receiver}, a program names it `sys.conversions` (the
# common TYPEs `sys.commonTypes`) and changes it by ordinary means; an actor gets a copy of its own at its first naming, a made Thread gets its maker's as it stands;
# a choice is a direct walk of the Array, newest row first; an actor on the standard table keeps the answer by the rule of the kinds. Page:
# dev/k3-work/coder/CONVERSIONS-PER-ACTOR-20261229.md
import io, os, subprocess, sys

tree = sys.argv[1]
root = os.path.join(tree, "lmx-dev", "kernel-3")
files = {}


def read(name):
    if name not in files:
        files[name] = io.open(os.path.join(root, name), "r", encoding="utf-8", newline="").read()
        assert "\r" not in files[name], name
    return files[name]


def swap(name, old, new, count=1):
    s = read(name)
    assert s.count(old) == count, (name, s.count(old), count, old[:140])
    files[name] = s.replace(old, new)


def cut(name, first, stop, new):
    s = read(name)
    assert s.count(first) == 1, (name, first)
    a = s.index(first)
    b = s.index(stop, a + len(first))
    files[name] = s[:a] + new + s[b:]


K = "kernel/conversion_table.lm2"

# ---- the layout ------------------------------------------------------------------------------------------------------------------------------------------------------
swap("kernel/layout.lm2", r'''            conversions :@@
''', r'''            conversions :@@
            # the table as the start built it: an actor whose `conversions` still names it has the standard one, the rule of the kinds answers for it, and its first naming copies
            conversions_built :@@
''')
swap("kernel/layout.lm2", r'''            common_rows :@@
''', r'''            common_rows :@@
            common_built :@@
''')
swap("kernel/types.lm2", r'''                    roots\conversions := (cast: (@@) Records\arena_description_bytes_alignment_source\write(arena pointer sizeof(@) sys.alignof(@) @empty))
''', r'''                    roots\conversions_built := 0
                    roots\common_built := 0
                    roots\conversions := (cast: (@@) Records\arena_description_bytes_alignment_source\write(arena pointer sizeof(@) sys.alignof(@) @empty))
''')

# ---- the module of the conversions -----------------------------------------------------------------------------------------------------------------------------------
cut(K, "        arena_source_target_forbidden_to_int:\n", "        # THE PRIMITIVE CONVERSIONS", r'''        # THE TABLES AS DATA OF THE PROGRAM: `[][3]@`, three cells a row, a free row has 0 in its first cell. The TYPE of the table
        arena_to_ref_lmx:
            arena :@KernelArena
            return: @KernelLmx
            threes:
                axes :@KernelLmx Graph\arena_parent_count\create(arena 0 2U)
                if: axes = 0
                    return: 0
                extent :size_t 3U
                cells :@@ (cast: (@@) axes\storage)
                cells[0] := (cast: (@) Records\arena_description\fresh(arena Types\arena_to_ref_lmx\absent_size(arena)))
                cells[1] := (cast: (@) Records\arena_description_source\write(arena Types\arena_to_ref_lmx\size(arena) @extent))
                if: cells[0] = 0 || cells[1] = 0
                    return: 0
                pointers :@KernelTypeFields (cast: (@KernelTypeFields) Types\arena_to_ref_lmx\pointer_array(arena)\storage)
                return: Types\arena_element_axes\intern(arena (cast: (@KernelLmx) (pointers\target)@) axes)
        ---
        arena_count_to_ref_lmx:
            arena :@KernelArena
            rows :size_t
            return: @KernelLmx
            made:
                shape :@KernelLmx ConversionTable\arena_to_ref_lmx\threes(arena)
                if: shape = 0
                    return: 0
                table :@KernelLmx Arrays\arena_description_parent_count_source\create(arena shape arena\root rows * 3U 0)
                if: table = 0
                    return: 0
                Memory\destination_value_count\fill(table\storage 0 rows * 3U * sizeof(@))
                return: table
        ---
        arena_table_to_ref_lmx:
            arena :@KernelArena
            table :@KernelLmx
            return: @KernelLmx
            copied:
                made :@KernelLmx Arrays\arena_description_parent_count_source\create(arena Records\value\type_of((cast: (@byte) table)) arena\root length(table) 0)
                if: made = 0
                    return: 0
                Memory\destination_source_count\copy(made\storage table\storage length(table) * sizeof(@))
                return: made
        ---
        # the number of a free row, the table grown by one where there is none; -1 where memory is short
        arena_table_to_long:
            arena :@KernelArena
            table :@KernelLmx
            return: long
            free:
                slots :@@ (cast: (@@) table\storage)
                rows :size_t length(table) / 3U
                at :size_t 0U
                while: at < rows
                    if: slots[at * 3U] = 0
                        return: (cast: (long) at)
                    at := at + 1U
                if: Arrays\arena_item_count\resize(arena table (rows + 1U) * 3U) != 0
                    return: -1L
                slots := (cast: (@@) table\storage)
                slots[rows * 3U] := 0
                slots[rows * 3U + 1U] := 0
                slots[rows * 3U + 2U] := 0
                return: (cast: (long) rows)
        ---
        # the arena's table made its own before it is written or given to a program: nothing to do where the root names its own already, or while the start builds it.
        # 0, or 1 where memory is short or a point of return is open (a table made inside a trial would leave the root naming freed memory)
        arena_to_int:
            arena :@KernelArena
            return: int
            owned:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                if: roots\conversions_built = 0 || (roots\conversions)@ != (roots\conversions_built)@
                    return: 0
                if: arena\journal != 0
                    return: 1
                table :@KernelLmx ConversionTable\arena_table_to_ref_lmx\copied(arena (cast: (@KernelLmx) (roots\conversions)@))
                if: table = 0
                    return: 1
                word :@ (cast: (@) table)
                cell :@@ (cast: (@@) Records\arena_description_bytes_alignment_source\write(arena Types\arena_to_ref_lmx\pointer(arena) sizeof(@) sys.alignof(@) @word))
                if: cell = 0
                    return: 1
                roots\conversions := cell
                return: 0
        ---
        # a new actor inherits its maker's tables as they stand at the making (semantics 24): the standard ones are shared (0 bytes), a table of the maker's own is copied
        arena_child_to_int:
            arena :@KernelArena
            child :@KernelArena
            return: int
            inherited:
                from :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                into :@KernelRootFields (cast: (@KernelRootFields) child\root\storage)
                if: (from\conversions)@ != (into\conversions)@
                    mine :@ (from\conversions)@
                    if: mine != (from\conversions_built)@
                        mine := (cast: (@) ConversionTable\arena_table_to_ref_lmx\copied(child (cast: (@KernelLmx) mine)))
                    cell :@@ (cast: (@@) Records\arena_description_bytes_alignment_source\write(child Types\arena_to_ref_lmx\pointer(child) sizeof(@) sys.alignof(@) @mine))
                    if: mine = 0 || cell = 0
                        return: 1
                    into\conversions := cell
                if: (from\common_rows)@ != (into\common_rows)@
                    paired :@ (from\common_rows)@
                    if: paired != (from\common_built)@
                        paired := (cast: (@) ConversionTable\arena_table_to_ref_lmx\copied(child (cast: (@KernelLmx) paired)))
                    other :@@ (cast: (@@) Records\arena_description_bytes_alignment_source\write(child Types\arena_to_ref_lmx\pointer(child) sizeof(@) sys.alignof(@) @paired))
                    if: paired = 0 || other = 0
                        return: 1
                    into\common_rows := other
                return: 0
        ---
        arena_source_target_forbidden_to_int:
            arena :@KernelArena
            @KernelLmx: source target
            forbidden :int
            return: int
            # the row of a pair of descriptors: 0, or 1 where memory is short
            stored:
                if: ConversionTable\arena_to_int\owned(arena) != 0
                    return: 1
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\conversions)@)
                if: table = 0
                    return: 1
                number :long ConversionTable\arena_table_to_long\free(arena table)
                if: number < 0L
                    return: 1
                slots :@@ (cast: (@@) table\storage) + (cast: (size_t) number) * 3U
                slots[1] := (cast: (@) target)
                slots[2] := 0
                if: forbidden != 0
                    slots[2] := (cast: (@) Types\arena_to_ref_lmx\absent_pointer(arena))
                slots[0] := (cast: (@) source)
                return: 0
        ---
''')

cut(K, "        row:\n            arena :@KernelArena\n            @KernelLmx: from to\n            return: long\n", "        # THE RULE of the arithmetic TYPEs", r'''        row:
            arena :@KernelArena
            @KernelLmx: from to
            return: long
            # the number of the newest row of the pair, -1 where the table has none: the Array walked from its end
            find:
                if: arena = 0 || from = 0 || to = 0
                    return: -1L
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\conversions)@)
                if: table = 0
                    return: -1L
                slots :@@ (cast: (@@) table\storage)
                at :size_t length(table) / 3U
                while: at > 0U
                    at := at - 1U
                    if: slots[at * 3U] = (cast: (@) from) && slots[at * 3U + 1U] = (cast: (@) to)
                        return: (cast: (long) at)
                return: -1L
        ---
        admits:
            arena :@KernelArena
            @KernelLmx: from to
            return: int
            allowed:
                if: arena = 0 || from = 0 || to = 0
                    return: 0
                if: from = to
                    return: 1
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                # the standard table holds every pair the rule admits (a loss is written by a row or `cast:`, LMX_semantics 2.6): the rule answers for it without a walk
                if: roots\conversions_built != 0 && (roots\conversions)@ = (roots\conversions_built)@
                    kind :int ConversionTable\arithmetic_kind\of(arena from to)
                    if: kind >= 0 && kind != 5
                        return: 1
                candidate :long ConversionTable\row\find(arena from to)
                if: candidate >= 0L
                    slots :@@ (cast: (@@) ((cast: (@KernelLmx) (roots\conversions)@))\storage)
                    return: (cast: (int) (slots[(cast: (size_t) candidate) * 3U + 2U] != (cast: (@) Types\arena_to_ref_lmx\absent_pointer(arena))))
                return: 0
        ---
''')

swap(K, r'''            authored:
                refused :int 0
                refused := refused + ConversionTable\arena_number_to_int\from(arena "size_t")''', r'''            authored:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                rows :@KernelLmx (cast: (@KernelLmx) (roots\type_rows)@)
                types :size_t RowTable\table_to_size_t\counted(rows)
                # the arithmetic pairs the rule admits, counted and then written, the standard rows after them (a lookup walks from the end and meets these first)
                pairs :size_t 0U
                pass :int 0
                table :@KernelLmx 0
                slots :@@ 0
                while: pass < 2
                    pairs := 0U
                    i :size_t 0U
                    while: i < types
                        held :@@ RowTable\table_width_row_column_to_ref_ref\cell(rows 1U i 0U)
                        source :@KernelLmx (cast: (@KernelLmx) held@)
                        i := i + 1U
                        if: ConversionTable\arithmetic_class\of(arena source) < 0
                            continue
                        j :size_t 0U
                        while: j < types
                            other :@@ RowTable\table_width_row_column_to_ref_ref\cell(rows 1U j 0U)
                            target :@KernelLmx (cast: (@KernelLmx) other@)
                            j := j + 1U
                            if: target = source
                                continue
                            kind :int ConversionTable\arithmetic_kind\of(arena source target)
                            if: kind < 0 || kind = 5
                                continue
                            if: pass = 1
                                slots[pairs * 3U] := (cast: (@) source)
                                slots[pairs * 3U + 1U] := (cast: (@) target)
                            pairs := pairs + 1U
                    if: pass = 0
                        table := ConversionTable\arena_count_to_ref_lmx\made(arena pairs + 7U)
                        if: table = 0
                            return: 1
                        (roots\conversions)@ := table
                        slots := (cast: (@@) table\storage)
                    pass := pass + 1
                refused :int 0
                refused := refused + ConversionTable\arena_number_to_int\from(arena "size_t")''')
swap(K, r'''                refused := refused + ConversionTable\add\forbidden(arena "int" "void")  # none, forbidden
                return: refused
''', r'''                refused := refused + ConversionTable\add\forbidden(arena "int" "void")  # none, forbidden
                word :@ (roots\conversions)@
                roots\conversions_built := (cast: (@@) Records\arena_description_bytes_alignment_source\write(arena Types\arena_to_ref_lmx\pointer(arena) sizeof(@) sys.alignof(@) @word))
                if: roots\conversions_built = 0
                    return: 1
                return: refused
''')

# ---- the common TYPEs --------------------------------------------------------------------------------------------------------------------------------------------------
C = "kernel/common_table.lm2"
swap(C, r'''                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\common_rows)@)
                if: table = 0
                    table := RowTable\arena_kind_parent_next_width_room_to_ref_lmx\made(arena Types\arena_to_ref_lmx\pointer_array(arena) arena\root 0 3U 16U)
                    if: table = 0
                        return: 1
                    (roots\common_rows)@ := table
                number :long RowTable\arena_table_width_to_long\opened(arena table 3U)
                if: number < 0L
                    return: 1
                at :size_t (cast: (size_t) number)
                failed :int RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 0U) (cast: (@) first))
                failed += RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 1U) (cast: (@) second))
                failed += RowTable\arena_table_cell_word_to_int\written(arena table RowTable\table_width_row_column_to_ref_ref\cell(table 3U at 2U) (cast: (@) made))
                return: failed
''', r'''                if: CommonTable\arena_to_int\owned(arena) != 0
                    return: 1
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\common_rows)@)
                if: table = 0
                    table := ConversionTable\arena_count_to_ref_lmx\made(arena 7U)
                    if: table = 0
                        return: 1
                    (roots\common_rows)@ := table
                number :long ConversionTable\arena_table_to_long\free(arena table)
                if: number < 0L
                    return: 1
                slots :@@ (cast: (@@) table\storage) + (cast: (size_t) number) * 3U
                slots[1] := (cast: (@) second)
                slots[2] := (cast: (@) made)
                slots[0] := (cast: (@) first)
                return: 0
''')
cut(C, "        arena_left_right_to_ref_lmx:\n", "        build:\n", r'''        arena_left_right_to_ref_lmx:
            arena :@KernelArena
            @KernelLmx: left right
            return: @KernelLmx
            find:
                if: arena = 0 || left = 0 || right = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                table :@KernelLmx (cast: (@KernelLmx) (roots\common_rows)@)
                if: table = 0
                    return: 0
                slots :@@ (cast: (@@) table\storage)
                at :size_t length(table) / 3U
                while: at > 0U
                    at := at - 1U
                    if: slots[at * 3U] = (cast: (@) left) && slots[at * 3U + 1U] = (cast: (@) right)
                        return: (cast: (@KernelLmx) slots[at * 3U + 2U])
                return: 0
        ---
        arena_to_int:
            arena :@KernelArena
            return: int
            owned:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                if: roots\common_built = 0 || (roots\common_rows)@ != (roots\common_built)@
                    return: 0
                if: arena\journal != 0
                    return: 1
                table :@KernelLmx ConversionTable\arena_table_to_ref_lmx\copied(arena (cast: (@KernelLmx) (roots\common_rows)@))
                if: table = 0
                    return: 1
                word :@ (cast: (@) table)
                cell :@@ (cast: (@@) Records\arena_description_bytes_alignment_source\write(arena Types\arena_to_ref_lmx\pointer(arena) sizeof(@) sys.alignof(@) @word))
                if: cell = 0
                    return: 1
                roots\common_rows := cell
                return: 0
        ---
''')
swap(C, r'''                refused := refused + CommonTable\add\row(arena "int" "bigint" "bigint")
                return: refused
''', r'''                refused := refused + CommonTable\add\row(arena "int" "bigint" "bigint")
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                word :@ (roots\common_rows)@
                roots\common_built := (cast: (@@) Records\arena_description_bytes_alignment_source\write(arena Types\arena_to_ref_lmx\pointer(arena) sizeof(@) sys.alignof(@) @word))
                if: roots\common_built = 0
                    return: 1
                return: refused
''')

# ---- the words of the program ----------------------------------------------------------------------------------------------------------------------------------------
swap("kernel/sys.lm2", r'''        # `sys.capacity(S)`''', r'''        # `sys.conversions` and `sys.commonTypes`: the actor's table of conversions and of common TYPEs, data of the program (three cells a row); its own copy is made before
        # the address is given (the author, 29 December)
        conversion_table:
            arena :@KernelArena
            return: @KernelLmx
            conversion_table:
                if: ConversionTable\arena_to_int\owned(arena) != 0
                    Platform\text\warn("sys.conversions: memory is short, or a point of return is open")
                    c.abort()
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                return: (cast: (@KernelLmx) (roots\conversions)@)
        common_table:
            arena :@KernelArena
            return: @KernelLmx
            common_table:
                if: CommonTable\arena_to_int\owned(arena) != 0
                    Platform\text\warn("sys.commonTypes: memory is short, or a point of return is open")
                    c.abort()
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\root\storage)
                return: (cast: (@KernelLmx) (roots\common_rows)@)
        # `sys.capacity(S)`''')

W = "kernel/walk.lm2"
swap(W, r'''                if: state\wanted != 0 && length(state\wanted) = 13U && Printer\arena_name_word\equals(arena state\wanted "sys.operators") != 0
                    state\found := Builder\arena_element_count_to_ref_lmx\array(arena Literal\arena_spelled\system(arena "lmx") 1U 0)
                    into\type := state\found
''', r'''                rooted :int Walk\arena_name_to_int_rooted\rooted(arena state\wanted)
                if: rooted != 0
                    if: rooted = 1
                        state\found := Builder\arena_element_count_to_ref_lmx\array(arena Literal\arena_spelled\system(arena "lmx") 1U 0)
                    else:
                        canonical :@KernelArena Types\arena_to_ref_KernelArena\canonical(arena)
                        base :@KernelRootFields (cast: (@KernelRootFields) canonical\root\storage)
                        built :@ (base\conversions_built)@
                        if: rooted = 3
                            built := (base\common_built)@
                        state\found := Records\value\type_of((cast: (@byte) built))
                    into\type := state\found
''')
swap(W, r'''                if: state\wanted != 0 && length(state\wanted) = 13U && Printer\arena_name_word\equals(arena state\wanted "sys.operators") != 0
                    if: Walk\state_array_name_text_to_int\written(state state\wanted text) != 0
''', r'''                if: Walk\arena_name_to_int_rooted\rooted(arena state\wanted) != 0
                    if: Walk\state_array_name_text_to_int\written(state state\wanted text) != 0
''')
swap(W, r'''                    if: Walk\state_name_to_size_t_still\number(state base) = 0U && Printer\arena_name_word\equals(arena base "sys.operators") = 0
''', r'''                    if: Walk\state_name_to_size_t_still\number(state base) = 0U && Walk\arena_name_to_int_rooted\rooted(arena base) = 0
''')
swap(W, r'''                if: name = 0 || length(name) != 13U || Printer\arena_name_word\equals(arena name "sys.operators") = 0
                    return: LowerOut\text_name_to_int\add(text name)
                kept_sys_name :@KernelLmx state\sys_name
                table_of :@KernelLmx Walk\state_sys_to_ref_lmx\method(state Names\arena_bytes_count\intern(arena "sys.operator_table" 18U))
''', r'''                rooted :int Walk\arena_name_to_int_rooted\rooted(arena name)
                if: rooted = 0
                    return: LowerOut\text_name_to_int\add(text name)
                kept_sys_name :@KernelLmx state\sys_name
                method :@KernelLmx Names\arena_bytes_count\intern(arena "sys.operator_table" 18U)
                if: rooted = 2
                    method := Names\arena_bytes_count\intern(arena "sys.conversion_table" 20U)
                if: rooted = 3
                    method := Names\arena_bytes_count\intern(arena "sys.common_table" 16U)
                table_of :@KernelLmx Walk\state_sys_to_ref_lmx\method(state method)
''')
swap(W, r'''        state_array_name_text_to_int:
''', r'''        # the Array of a root cell of the actor a name asks: 1 `sys.operators`, 2 `sys.conversions`, 3 `sys.commonTypes`, 0 none
        arena_name_to_int_rooted:
            arena :@KernelArena
            name :@KernelLmx
            return: int
            rooted:
                if: name = 0
                    return: 0
                if: length(name) = 13U && Printer\arena_name_word\equals(arena name "sys.operators") != 0
                    return: 1
                if: length(name) != 15U
                    return: 0
                if: Printer\arena_name_word\equals(arena name "sys.conversions") != 0
                    return: 2
                if: Printer\arena_name_word\equals(arena name "sys.commonTypes") != 0
                    return: 3
                return: 0
        ---
        state_array_name_text_to_int:
''')

swap("kernel/interpreter.lm2", r'''                if: name != 0 && length(name) = 13U && Printer\arena_name_word\equals(state\arena name "sys.operators") != 0
                    made :@KernelLmx sys.operator_table(state\arena)
                    if: made = 0
                        return: 0
                    roots :@KernelRootFields (cast: (@KernelRootFields) state\arena\root\storage)
                    return: roots\operators
''', r'''                rooted :int Walk\arena_name_to_int_rooted\rooted(state\arena name)
                if: rooted != 0
                    made :@KernelLmx 0
                    if: rooted = 1
                        made := sys.operator_table(state\arena)
                    if: rooted = 2
                        made := sys.conversion_table(state\arena)
                    if: rooted = 3
                        made := sys.common_table(state\arena)
                    if: made = 0
                        return: 0
                    roots :@KernelRootFields (cast: (@KernelRootFields) state\arena\root\storage)
                    if: rooted = 2
                        return: roots\conversions
                    if: rooted = 3
                        return: roots\common_rows
                    return: roots\operators
''')

# ---- the two ways an actor is made -----------------------------------------------------------------------------------------------------------------------------------
swap("kernel/graph_transfer.lm2", r'''                        else:
                            (made_roots\operators)@ := table
''', r'''                        else:
                            (made_roots\operators)@ := table
                    # its maker's tables of conversions and common TYPEs as they stand at the making: the standard ones shared, the maker's own copied by the same map
                    own_maker :@KernelRootFields (cast: (@KernelRootFields) source\root\storage)
                    own_made :@KernelRootFields (cast: (@KernelRootFields) destination\root\storage)
                    if: result != 0 && (own_maker\conversions)@ != (own_made\conversions)@
                        mine :@ (own_maker\conversions)@
                        if: mine != (own_maker\conversions_built)@
                            mine := context_value\copy(context, (cast: (@byte) mine) 0)
                        cell :@@ (cast: (@@) Records\arena_description_bytes_alignment_source\write(destination Types\arena_to_ref_lmx\pointer(destination) sizeof(@) sys.alignof(@) @mine))
                        if: mine = 0 || cell = 0
                            result := 0
                        else:
                            own_made\conversions := cell
                    if: result != 0 && (own_maker\common_rows)@ != (own_made\common_rows)@
                        paired :@ (own_maker\common_rows)@
                        if: paired != (own_maker\common_built)@
                            paired := context_value\copy(context, (cast: (@byte) paired) 0)
                        other :@@ (cast: (@@) Records\arena_description_bytes_alignment_source\write(destination Types\arena_to_ref_lmx\pointer(destination) sizeof(@) sys.alignof(@) @paired))
                        if: paired = 0 || other = 0
                            result := 0
                        else:
                            own_made\common_rows := other
''')
swap("kernel/child.lm2", r'''                if: copied != 0
                    child := Thread\arena_graph_limit_view\create(child_arena copied limit source_arena)
''', r'''                if: copied != 0
                    child := Thread\arena_graph_limit_view\create(child_arena copied limit source_arena)
                if: child != 0 && ConversionTable\arena_child_to_int\inherited(source_arena child_arena) != 0
                    child := 0
''')

# ---- the collector ------------------------------------------------------------------------------------------------------------------------------------------------------
swap("kernel/collection.lm2", r'''state_table_width_to_int\kept(state (cast: (@KernelLmx) (roots\conversions)@) 3U) != 0 || state_table_width_to_int\kept(state (cast: (@KernelLmx) (roots\common_rows)@) 3U) != 0''', r'''state_value_ref_to_int\push(state (roots\conversions)@) != 0 || state_value_ref_to_int\push(state (roots\common_rows)@) != 0''')

# ---- the two checks of the former form of the table ----------------------------------------------------------------------------------------------------------------
R = "tests/conversion_rule.lm2"
swap(R, """            if: ConversionTable\\row\\find(arena from_type to_type) >= 0L
                return: 6
""", """            # the standard table holds a row for every pair of two TYPEs the rule admits (fable_pc, 29 December)
            listed :int 0
            if: ConversionTable\\row\\find(arena from_type to_type) >= 0L
                listed := 1
            wanted :int admitted
            if: from_type = to_type
                wanted := 0
            if: listed != wanted
                return: 6
""")
s_rule = read(R)
for line in s_rule.split("\n"):
    if line.startswith("# table holds no row for them"):
        swap(R, line, line.replace("table holds no row for them, and admission answers from the rule (a row of the table wins where it exists)", "standard table holds them as rows, written by the rule; admission answers from the rule for an arena on the standard table"))

T = "tests/conversion_table.lm2"
swap(T, """        rows :@KernelLmx (cast: (@KernelLmx) (roots\\conversions)@)
        at :size_t RowTable\\table_to_size_t\\counted(rows)
        newest :long -1L
        while: at > 0U && newest < 0L
            at := at - 1U
            left :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(rows 3U at 0U)
            if: left@ = (cast: (@) int_type)
                newest := (cast: (long) at)
        if: newest < 0L
            return: 20
        right :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(rows 3U (cast: (size_t) newest) 1U)
        if: right@ != (cast: (@) void_type)
            return: 21
""", """        # `[][3]@`: three cells a row, the newest last; the standard rows stand after the arithmetic pairs
        rows :@KernelLmx (cast: (@KernelLmx) (roots\\conversions)@)
        slots :@@ (cast: (@@) rows\\storage)
        at :size_t length(rows) / 3U
        newest :long -1L
        while: at > 0U && newest < 0L
            at := at - 1U
            if: slots[at * 3U] = (cast: (@) int_type)
                newest := (cast: (long) at)
        if: newest < 0L
            return: 20
        if: slots[(cast: (size_t) newest) * 3U + 1U] != (cast: (@) void_type)
            return: 21
""")
swap(T, """        at := RowTable\\table_to_size_t\\counted(rows)
        while: at > 0U
            at := at - 1U
            from_cell :@@ RowTable\\table_width_row_column_to_ref_ref\\cell(rows 3U at 0U)
            if: from_cell@ = (cast: (@) long_type)
                return: 23
        if: ConversionTable\\row\\find(arena int_type long_type) >= 0L
            return: 6
""", """        if: ConversionTable\\row\\find(arena long_type int_type) < 0L
            return: 23
        if: ConversionTable\\row\\find(arena int_type long_type) < 0L
            return: 6
""")
swap(T, """        if: ConversionTable\\row\\find(arena int_type uchar_type) >= 0L
            return: 24
""", """        if: ConversionTable\\row\\find(arena int_type uchar_type) < 0L
            return: 24
""")
swap(T, """        if: ConversionTable\\row\\find(arena int_type long_type) >= 0L || ConversionTable\\row\\find(arena long_type int_type) >= 0L
            return: 29
""", """        if: ConversionTable\\row\\find(arena int_type long_type) < 0L || ConversionTable\\row\\find(arena long_type int_type) < 0L
            return: 29
""")

# ---- the judge: a kernel test ----------------------------------------------------------------------------------------------------------------------------------------
files["tests/conversions_actor.lm2"] = r'''include: "<stddef.h>"

# Each actor has its own table of conversions (semantics 24; dev/k3-work/coder/CONVERSIONS-PER-ACTOR-20261229.md): the standard table is shared until the actor names it or
# adds a row; what it takes out is refused to it and not to others; a child made after sees what its maker had, not the maker's later changes. Exit 0, else the check
ConversionsActor:
    import: @layout
    return: int
    run:
        canonical :@KernelArena Arena\chunk_size\create(4096U)
        if: canonical = 0 || Types\arena_to_int\start(canonical) != 0
            return: 2
        first :@KernelArena Message\canonical_chunk_size\open(canonical 4096U)
        second :@KernelArena Message\canonical_chunk_size\open(canonical 4096U)
        child :@KernelArena Message\canonical_chunk_size\open(canonical 4096U)
        if: first = 0 || second = 0 || child = 0
            return: 3
        from :@KernelLmx Types\arena_spelled_description\get(first "int")
        to :@KernelLmx Types\arena_spelled_description\get(first "double")
        other :@KernelLmx Types\arena_spelled_description\get(first "long")
        if: from = 0 || to = 0 || other = 0
            return: 4
        mine :@KernelRootFields (cast: (@KernelRootFields) first\root\storage)
        if: (mine\conversions)@ != (mine\conversions_built)@ || ConversionTable\admits\allowed(first from to) = 0
            return: 5
        # the program's naming: a copy of its own, the standard one untouched
        table :@KernelLmx sys.conversion_table(first)
        if: table = 0 || (cast: (@) table) = (mine\conversions_built)@ || length(table) != length((cast: (@KernelLmx) (mine\conversions_built)@))
            return: 6
        number :long ConversionTable\row\find(first from to)
        if: number < 0L
            return: 7
        slots :@@ (cast: (@@) table\storage)
        slots[(cast: (size_t) number) * 3U] := 0
        if: ConversionTable\admits\allowed(first from to) != 0
            return: 8
        if: ConversionTable\admits\allowed(second from to) = 0 || ConversionTable\admits\allowed(canonical from to) = 0
            return: 9
        # a child made now has what its maker had; the maker's later change it does not see
        if: ConversionTable\arena_child_to_int\inherited(first child) != 0
            return: 10
        if: ConversionTable\admits\allowed(child from to) != 0 || ConversionTable\admits\allowed(child from other) = 0
            return: 11
        later :long ConversionTable\row\find(first from other)
        if: later < 0L
            return: 12
        slots[(cast: (size_t) later) * 3U] := 0
        if: ConversionTable\admits\allowed(first from other) != 0 || ConversionTable\admits\allowed(child from other) = 0
            return: 13
        # an added row
        if: ConversionTable\add\row(first "int" "double") != 0 || ConversionTable\admits\allowed(first from to) = 0
            return: 14
        # a maker on the standard table gives it
        theirs :@KernelRootFields (cast: (@KernelRootFields) second\root\storage)
        if: ConversionTable\arena_child_to_int\inherited(second second) != 0 || (theirs\conversions)@ != (theirs\conversions_built)@
            return: 15
        if: Ownership\arena\release(child) != 0
            return: 16
        if: ConversionTable\row\find(first from to) < 0L
            return: 17
        # the common TYPEs by the same way
        if: CommonTable\add\row(second "double" "int" "long") != 0 || (theirs\common_rows)@ = (theirs\common_built)@
            return: 18
        double_type :@KernelLmx to
        if: CommonTable\arena_left_right_to_ref_lmx\find(second double_type from) = 0 || CommonTable\arena_left_right_to_ref_lmx\find(first double_type from) != 0
            return: 19
        Platform\text\line("kernel conversions of an actor: PASS")
        return: 0
end: ConversionsActor
'''

table = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
rows = io.open(table, "r", encoding="utf-8", newline="").read()
assert "\r" not in rows
if "\nconversions_actor\t" not in rows:
    rows += "conversions_actor\tconversions_actor.lm2\tConversionsActor\\run\t0\tan actor's own table of conversions: copied at its first naming, seen by a child made after, by no other\n"
    io.open(table, "w", encoding="utf-8", newline="").write(rows)

for name, body in sorted(files.items()):
    io.open(os.path.join(root, name), "w", encoding="utf-8", newline="").write(body)
# the root's record grew: the test of the places of the layout is made again
generator = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cloud-opus", "gen", "places.py")
subprocess.run([sys.executable, "-I", generator, tree, os.path.join(root, "tests", "sljit_places.lm2")], check=True)
print("ok the tables of conversions are data of the program: " + " ".join(sorted(files)))
