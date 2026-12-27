# speed, 26 December: a counted `while:` of the program runs in pieces, so that no call stands in its inner loop (DESIGN.md). `while: k < N` with the last statement
# `k := k + 1` (or `k += 1`), N a literal or a plain name, both integers, no call, return, break, continue, redo or retry inside, no other write of k or N, and
# `@k`, `@N` nowhere in the method. The flag is read as often as before: a piece is at most 10000 / weight turns. apply.py KERNEL_FOLDER (over storage-once)
import sys

p = sys.argv[1] + "/walk.lm2"
s = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")
def put(old, new):
    global s
    assert s.count(old) == 1, (old[:90], s.count(old))
    s = s.replace(old, new)

methods = r'''        # A COUNTED LOOP RUNS IN PIECES (dev/k3-work/speed/polled/DESIGN.md): the count of the work and the reading of the flag stand between the pieces, and the inner loop
        # has no call, so that a compiler of C keeps in registers what the body reads
        state_slot_indent_text_to_int_pieces:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # 1 where the statement `name` or a Structure below it writes `k` (N alike), takes its address, or transfers control
            touched:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: field != Printer\field\frame && field != Printer\field\group && field != Printer\field\square && field != Printer\field\declaration
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: name != 0 && length(holder) != 0U
                    first :@KernelLmx Names\arena_slot\lookup(arena cells)
                    written :int Walk\lmx_text_to_int\among(name ":= += -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var @")
                    if: written != 0 && first != 0 && (first = (cast: (@KernelLmx) state\found) || first = (cast: (@KernelLmx) state\wanted))
                        return: 1
                at :size_t 0U
                while: at < length(holder)
                    if: Walk\state_slot_indent_text_to_int_pieces\touched(state cells + at 0U 0) != 0
                        return: 1
                    at := at + 1U
                return: 0
            # 1 where no cell of a statement list is a bare atom (a `break`, a `redo`, a call by its bare name)
            plain:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                at :size_t 0U
                if: name != 0 && Walk\lmx_text_to_int\among(name "if while elif") != 0
                    at := 1U
                while: at < length(holder)
                    field :int Printer\arena_place\field(arena cells + at)
                    if: field = Printer\field\atom
                        return: 0
                    if: field = Printer\field\group && Walk\state_slot_indent_text_to_int_pieces\plain(state cells + at 0U 0) = 0
                        return: 0
                    if: field = Printer\field\frame
                        under :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                        if: under != 0 && Walk\lmx_text_to_int\among(under "if while elif else") != 0 && Walk\state_slot_indent_text_to_int_pieces\plain(state cells + at 0U 0) = 0
                            return: 0
                    at := at + 1U
                return: 1
            # 1 where the loop `slot` may run in pieces; state\wanted and state\found are the names of its counter and of its bound then
            counted:
                arena :@KernelArena state\arena
                if: Walk\state_to_int\system_method(state) != 0 || state\method = 0
                    return: 0
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(body) < 2U
                    return: 0
                cells :@@ (cast: (@@) body\storage)
                if: Printer\arena_place\field(arena cells) != Printer\field\frame
                    return: 0
                sign :@KernelLmx Names\arena_slot\lookup(arena cells)
                if: sign = 0 || Printer\arena_name_word\equals(arena sign "<") = 0
                    return: 0
                condition :@KernelLmx (cast: (@KernelLmx) cells@)
                if: length(condition) != 2U
                    return: 0
                sides :@@ (cast: (@@) condition\storage)
                if: Printer\arena_place\field(arena sides) != Printer\field\atom
                    return: 0
                counter :@KernelLmx Names\arena_slot\lookup(arena sides)
                bound :@KernelLmx Names\arena_slot\lookup(arena sides + 1U)
                if: counter = 0 || bound = 0
                    return: 0
                counter_type :@KernelLmx Walk\state_cell_type_to_ref_lmx_still\of(state sides)
                if: counter_type = 0 || Walk\arena_type_to_int\integral(arena counter_type) = 0
                    return: 0
                if: Printer\arena_place\field(arena sides + 1U) = Printer\field\atom
                    bound_type :@KernelLmx Walk\state_cell_type_to_ref_lmx_still\of(state sides + 1U)
                    if: bound_type = 0 || Walk\arena_type_to_int\integral(arena bound_type) = 0
                        return: 0
                else:
                    if: ((cast: (@char) bound\storage))[0] < '0' || ((cast: (@char) bound\storage))[0] > '9'
                        return: 0
                # the statements of the body are the cells after the condition, or the cells of the one group that holds them
                list :@@ cells
                size_t: from := 1U, stop := length(body)
                if: length(body) = 2U && Printer\arena_place\field(arena cells + 1U) = Printer\field\group
                    held :@KernelLmx (cast: (@KernelLmx) cells[1])
                    list := (cast: (@@) held\storage)
                    from := 0U
                    stop := length(held)
                if: stop <= from
                    return: 0
                last :@@ list + (stop - 1U)
                if: Printer\arena_place\field(arena last) != Printer\field\frame
                    return: 0
                step :@KernelLmx Names\arena_slot\lookup(arena last)
                if: step = 0 || Walk\lmx_text_to_int\among(step ":= +=") = 0
                    return: 0
                stepped :@KernelLmx (cast: (@KernelLmx) last@)
                if: length(stepped) != 2U
                    return: 0
                places :@@ (cast: (@@) stepped\storage)
                if: Names\arena_slot\lookup(arena places) != counter
                    return: 0
                one :@@ places + 1U
                if: Printer\arena_name_word\equals(arena step ":=") != 0
                    sum :@KernelLmx Names\arena_slot\lookup(arena one)
                    if: sum = 0 || Printer\arena_place\field(arena one) != Printer\field\frame || Printer\arena_name_word\equals(arena sum "+") = 0
                        return: 0
                    added :@KernelLmx (cast: (@KernelLmx) one@)
                    if: length(added) != 2U
                        return: 0
                    terms :@@ (cast: (@@) added\storage)
                    if: Names\arena_slot\lookup(arena terms) != counter
                        return: 0
                    one := terms + 1U
                amount :@KernelLmx Names\arena_slot\lookup(arena one)
                if: amount = 0 || (Printer\arena_name_word\equals(arena amount "1") = 0 && Printer\arena_name_word\equals(arena amount "1U") = 0)
                    return: 0
                # the body: no call and no return (storage-once's `rests`), no bare atom for a statement, no write of the counter or the bound but the step, no address of either
                at :size_t from
                while: at < stop
                    field :int Printer\arena_place\field(arena list + at)
                    if: field = Printer\field\atom
                        return: 0
                    if: Walk\state_slot_indent_text_to_int_still\rests(state list + at 0U 0) = 0
                        return: 0
                    if: field = Printer\field\group && Walk\state_slot_indent_text_to_int_pieces\plain(state list + at 0U 0) = 0
                        return: 0
                    if: field = Printer\field\frame
                        under :@KernelLmx Names\arena_slot\lookup(arena list + at)
                        if: under != 0 && Walk\lmx_text_to_int\among(under "if while elif else") != 0 && Walk\state_slot_indent_text_to_int_pieces\plain(state list + at 0U 0) = 0
                            return: 0
                    at := at + 1U
                state\wanted := counter
                state\found := bound
                at := from
                while: at + 1U < stop
                    if: Walk\state_slot_indent_text_to_int_pieces\touched(state list + at 0U 0) != 0
                        return: 0
                    at := at + 1U
                method_cells :@@ (cast: (@@) state\method\storage)
                at := 0U
                while: at < length(state\method)
                    if: Walk\state_slot_indent_text_to_int_pieces\addressed(state method_cells + at 0U 0) != 0
                        return: 0
                    at := at + 1U
                return: 1
            # 1 where `@name` of the counter or the bound stands anywhere below
            addressed:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: field != Printer\field\frame && field != Printer\field\group && field != Printer\field\square && field != Printer\field\declaration
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: name != 0 && length(holder) = 1U && Printer\arena_name_word\equals(arena name "@") != 0
                    taken :@KernelLmx Names\arena_slot\lookup(arena cells)
                    if: taken != 0 && (taken = (cast: (@KernelLmx) state\wanted) || taken = (cast: (@KernelLmx) state\found))
                        return: 1
                at :size_t 0U
                while: at < length(holder)
                    if: Walk\state_slot_indent_text_to_int_pieces\addressed(state cells + at 0U 0) != 0
                        return: 1
                    at := at + 1U
                return: 0
            # the head of a piece: how many turns it takes, then the inner loop; lm_p and lm_q are numbered by the indent
            opened:
                arena :@KernelArena state\arena
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) body\storage)
                condition :@KernelLmx (cast: (@KernelLmx) cells@)
                sides :@@ (cast: (@@) condition\storage)
                if: state\heads = 0
                    state\heads := LowerOut\to_ref_text\new()
                if: state\heads = 0
                    return: 2
                line :@char "    lm_work :int "
                size :size_t Memory\text\measure(line)
                seen :int 0
                at :size_t 0U
                while: seen = 0 && at + size <= state\heads\used
                    if: Memory\left_right_count\compare(state\heads\bytes + at line size) = 0
                        seen := 1
                    at := at + 1U
                if: seen = 0
                    if: LowerOut\text_word_to_int\add(state\heads line) != 0 || LowerOut\text_number_to_int\write(state\heads (cast: (size_t) Thread\poll\work)) != 0 || LowerOut\text_char_to_int\put(state\heads '\n') != 0
                        return: 2
                weight :size_t Walk\arena_slot_to_size_t\weight(arena slot)
                if: weight = 0U
                    weight := 1U
                if: weight > (cast: (size_t) Thread\poll\work)
                    weight := (cast: (size_t) Thread\poll\work)
                # one turn more than fits: a full piece leaves the budget below 0, so the flag is read after every one, as often as without pieces
                piece :size_t (cast: (size_t) Thread\poll\work) / weight + 1U
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "lm_p")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_word_to_int\add(text " :size_t cast: (size_t) ((")
                state\list := condition
                state\index := 1U
                if: Walk\state_slot_indent_text_to_int\expression(state sides + 1U indent text) != 0
                    return: 2
                LowerOut\text_word_to_int\add(text ") - (")
                state\list := condition
                state\index := 0U
                if: Walk\state_slot_indent_text_to_int\expression(state sides indent text) != 0
                    return: 2
                LowerOut\text_word_to_int\add(text "))\n")
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "if: lm_p")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_word_to_int\add(text " > ")
                LowerOut\text_number_to_int\write(text piece)
                LowerOut\text_word_to_int\add(text "U\n")
                LowerOut\text_count_to_int\spaces(text indent + 4U)
                LowerOut\text_word_to_int\add(text "lm_p")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_word_to_int\add(text " := ")
                LowerOut\text_number_to_int\write(text piece)
                LowerOut\text_word_to_int\add(text "U\n")
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "lm_q")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_word_to_int\add(text " :size_t lm_p")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_char_to_int\put(text '\n')
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "while: lm_q")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_word_to_int\add(text " != 0U\n")
                return: 0
            # the end of a piece: the turns counted down inside the inner loop, the work of the piece charged after it
            closed:
                arena :@KernelArena state\arena
                again :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "work_to_int" "again")
                if: again = 0
                    return: Walk\state_form_to_int\note(state "the check of running: the tree has no Thread\\work_to_int\\again" 0)
                weight :size_t Walk\arena_slot_to_size_t\weight(arena slot)
                if: weight = 0U
                    weight := 1U
                if: weight > (cast: (size_t) Thread\poll\work)
                    weight := (cast: (size_t) Thread\poll\work)
                LowerOut\text_count_to_int\spaces(text indent + 4U)
                LowerOut\text_word_to_int\add(text "lm_q")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_word_to_int\add(text " := lm_q")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_word_to_int\add(text " - 1U\n")
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "lm_work := lm_work - cast: (int) (lm_p")
                LowerOut\text_number_to_int\write(text indent)
                LowerOut\text_word_to_int\add(text " * ")
                LowerOut\text_number_to_int\write(text weight)
                LowerOut\text_word_to_int\add(text "U)\n")
                LowerOut\text_count_to_int\spaces(text indent)
                LowerOut\text_word_to_int\add(text "if: lm_work < 0\n")
                LowerOut\text_count_to_int\spaces(text indent + 4U)
                LowerOut\text_word_to_int\add(text "lm_work := ")
                callee :@KernelLmx state\callee
                state\callee := again
                written :int Walk\state_slot_text_to_int\named_path(state 0 text)
                state\callee := callee
                if: written != 0 || LowerOut\text_word_to_int\add(text "()\n") != 0
                    return: 2
                return: 0
        ---
'''
put("        state_slot_indent_text_to_int_still:\n", methods + "        state_slot_indent_text_to_int_still:\n")
# the loop writer
put("""                        polled :int Walk\\state_slot_indent_text_to_int\\polled(state slot indent + 4U text)
                        if: polled != 0
                            return: polled
                    at :size_t 1U
                    while: at < length(body)
                        state\\list := body
                        state\\index := at
                        outcome :int Walk\\state_slot_indent_text_to_int_piece\\statement(state inner + at indent + 4U text)
                        if: outcome != 0
                            return: outcome
                        at := at + 1U
""", """                        kept_counter :@KernelLmx state\\wanted
                        kept_bound :@KernelLmx state\\found
                        in_pieces := Walk\\state_slot_indent_text_to_int_pieces\\counted(state slot 0U 0)
                        state\\wanted := kept_counter
                        state\\found := kept_bound
                        if: in_pieces != 0
                            if: Walk\\state_slot_indent_text_to_int_pieces\\opened(state slot indent + 4U text) != 0
                                return: 2
                        else:
                            polled :int Walk\\state_slot_indent_text_to_int\\polled(state slot indent + 4U text)
                            if: polled != 0
                                return: polled
                    deeper :size_t 4U
                    if: said = Builder\\cells\\word_while && in_pieces != 0
                        deeper := 8U
                    at :size_t 1U
                    while: at < length(body)
                        state\\list := body
                        state\\index := at
                        outcome :int Walk\\state_slot_indent_text_to_int_piece\\statement(state inner + at indent + deeper text)
                        if: outcome != 0
                            return: outcome
                        at := at + 1U
                    if: said = Builder\\cells\\word_while && in_pieces != 0
                        if: Walk\\state_slot_indent_text_to_int_pieces\\closed(state slot indent + 4U text) != 0
                            return: 2
""")
put("""                    if: said = Builder\\cells\\word_while
                        redone :int Walk\\state_slot_region_from_indent_text_to_int_restart\\headed(state 0 body 1U indent + 4U text)
""", """                    in_pieces :int 0
                    if: said = Builder\\cells\\word_while
                        redone :int Walk\\state_slot_region_from_indent_text_to_int_restart\\headed(state 0 body 1U indent + 4U text)
""")
# `m[i][j]` is one Frame `var[]` (its first cell the indexed item, its second the index): an index like `a[`, as a value and as a place (this also lets
# storage-once take the Arrays of two axes)
put("""index :int (cast: (int) (length(name) > 1U && (cast: (@char) name\\storage)[length(name) - 1U] = '['))""",
    """index :int (cast: (int) (length(name) > 1U && ((cast: (@char) name\\storage)[length(name) - 1U] = '[' || Printer\\arena_name_word\\equals(arena name "var[]") != 0)))""")
put("""if: (target != Printer\\field\\frame && target != Printer\\field\\square) || Printer\\arena_name\\composite(arena target_name) != 0 || length(target_name) < 2U || (cast: (@char) target_name\\storage)[length(target_name) - 1U] != '['""",
    """if: (target != Printer\\field\\frame && target != Printer\\field\\square) || Printer\\arena_name\\composite(arena target_name) != 0 || length(target_name) < 2U || ((cast: (@char) target_name\\storage)[length(target_name) - 1U] != '[' && Printer\\arena_name_word\\equals(arena target_name "var[]") = 0)""")
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
