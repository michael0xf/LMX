# apply222.py WALK.lm2: the getter of the running root judged by its use (fifth, 26 December; fable_pc's ruling; proof in BASE). By anchors, over 220 or later.
#   python3 -I apply222.py lmx-dev/kernel-3/kernel/walk.lm2
import io, sys
p = sys.argv[1]
raw = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
s = raw.replace('\r\n', '\n')
BLOCK = r'''        # THE ROOT BY ITS NAMES (fable_pc, 26 December): a program that holds the running root asks nothing of the kernel's graph where every use of the value is a
        # read of a member by a name written in the text, the name of a root Structure of the program that no root Structure of the kernel bears, or a comparison.
        # Every other use (a step, a store, a call, a return) stays a doubt
        arena_path_to_int:
            arena :@KernelArena
            slot :@@
            return: int
            # 1 where the cell holds the call of the getter of the running root
            getter:
                if: Records\value\type_of((cast: (@byte) slot@)) != Types\arena_to_ref_lmx\structure(arena)
                    return: 0
                path :@KernelLmx (cast: (@KernelLmx) slot@)
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0 || Printer\arena_name_word\equals(arena word "\\") = 0 || length(path) != 3U
                    return: 0
                parts :@@ (cast: (@@) path\storage)
                first :@KernelLmx Names\arena_slot\lookup(arena parts)
                second :@KernelLmx Names\arena_slot\lookup(arena parts + 1U)
                third :@KernelLmx Names\arena_slot\lookup(arena parts + 2U)
                if: first = 0 || second = 0 || third = 0 || Printer\arena_place\field(arena parts + 2U) != Printer\field\frame
                    return: 0
                return: (cast: (int) (Printer\arena_name_word\equals(arena first "Thread") != 0 && Printer\arena_name_word\equals(arena second "item_to_ref_lmx") != 0 && Printer\arena_name_word\equals(arena third "graph") != 0))
            # 1 where the cell holds a read of a member by name: `door.field\read(arena holder name)` (lmx-dev/libraries/door/door.lm2)
            reader:
                if: Records\value\type_of((cast: (@byte) slot@)) != Types\arena_to_ref_lmx\structure(arena)
                    return: 0
                read_path :@KernelLmx (cast: (@KernelLmx) slot@)
                sign :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: sign = 0 || Printer\arena_name_word\equals(arena sign "\\") = 0 || length(read_path) != 2U
                    return: 0
                pieces :@@ (cast: (@@) read_path\storage)
                library_word :@KernelLmx Names\arena_slot\lookup(arena pieces)
                method_word :@KernelLmx Names\arena_slot\lookup(arena pieces + 1U)
                if: library_word = 0 || method_word = 0 || Printer\arena_place\field(arena pieces + 1U) != Printer\field\frame
                    return: 0
                if: Printer\arena_name_word\equals(arena library_word "door.field") = 0 || Printer\arena_name_word\equals(arena method_word "read") = 0
                    return: 0
                call :@KernelLmx (cast: (@KernelLmx) pieces[1])
                return: (cast: (int) (length(call) = 3U))
        ---
        state_literal_to_int:
            state :@WalkState
            slot :@@
            return: int
            # 1 where the cell is a written text naming a root Structure of the program, and no root Structure of the kernel has that name
            program_root:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) != Printer\field\literal
                    return: 0
                literal :@KernelLmx WalkText\arena_slot_to_lmx\item(arena slot)
                if: literal = 0 || length(literal) = 0U
                    return: 0
                bytes :@char (cast: (@char) literal\storage)
                count :size_t length(literal)
                if: count >= 2U && bytes[0] = '"' && bytes[count - 1U] = '"'
                    bytes := bytes + 1
                    count := count - 2U
                top :@KernelLmx state\method
                while: top\parent != 0
                    top := top\parent
                cells :@@ (cast: (@@) top\storage)
                found :int 0
                at :size_t 0U
                while: at < length(top)
                    named :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: named != 0 && length(named) = count && Memory\left_right_count\compare((cast: (@char) named\storage) bytes count) = 0
                        if: at < state\arena\kernel_end
                            return: 0
                        # a root Structure of the program (fable_pc): a record or an alias of that name is none
                        if: Printer\arena_place\field(arena cells + at) = Printer\field\frame
                            found := 1
                    at := at + 1U
                return: found
        ---
        state_mention_to_int:
            state :@WalkState
            node :@KernelLmx
            name :@KernelLmx
            except :@KernelLmx
            depth :size_t
            return: int
            # 1 where the name stands as an atom in node, outside except
            mentions:
                arena :@KernelArena state\arena
                if: depth > 64U
                    return: 1
                cells :@@ (cast: (@@) node\storage)
                at :size_t 0U
                while: at < length(node)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\atom && Names\arena_slot\lookup(arena cells + at) = name
                        return: 1
                    if: Records\value\type_of((cast: (@byte) cells[at])) = Types\arena_to_ref_lmx\structure(arena)
                        child :@KernelLmx (cast: (@KernelLmx) cells[at])
                        if: child != except && child\parent = node && Walk\state_mention_to_int\mentions(state child name except depth + 1U) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_kept_to_int:
            state :@WalkState
            node :@KernelLmx
            node_word :@KernelLmx
            name :@KernelLmx
            depth :size_t
            return: int
            # 1 where every atom of the name in node is the holder of a read by name or an operand of a comparison
            uses:
                arena :@KernelArena state\arena
                if: depth > 64U
                    return: 0
                cells :@@ (cast: (@@) node\storage)
                compared :int 0
                if: node_word != 0 && (Printer\arena_name_word\equals(arena node_word "=") != 0 || Printer\arena_name_word\equals(arena node_word "!=") != 0)
                    compared := 1
                at :size_t 0U
                while: at < length(node)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\atom && Names\arena_slot\lookup(arena cells + at) = name
                        if: compared = 0
                            return: 0
                        at := at + 1U
                        continue
                    if: Records\value\type_of((cast: (@byte) cells[at])) != Types\arena_to_ref_lmx\structure(arena)
                        at := at + 1U
                        continue
                    child :@KernelLmx (cast: (@KernelLmx) cells[at])
                    if: child\parent != node
                        at := at + 1U
                        continue
                    child_word :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: Walk\arena_path_to_int\reader(arena cells + at) != 0
                        read_parts :@@ (cast: (@@) child\storage)
                        read_call :@KernelLmx (cast: (@KernelLmx) read_parts[1])
                        actuals :@@ (cast: (@@) read_call\storage)
                        if: Printer\arena_place\field(arena actuals + 1U) = Printer\field\atom && Names\arena_slot\lookup(arena actuals + 1U) = name
                            if: Walk\state_literal_to_int\program_root(state actuals + 2U) = 0
                                return: 0
                            if: Printer\arena_place\field(arena actuals) = Printer\field\atom && Names\arena_slot\lookup(arena actuals) = name
                                return: 0
                            at := at + 1U
                            continue
                    if: child_word != 0 && Printer\arena_name_word\equals(arena child_word "\\") != 0 && length(child) != 0U
                        steps :@@ (cast: (@@) child\storage)
                        if: Printer\arena_place\field(arena steps) = Printer\field\atom && Names\arena_slot\lookup(arena steps) = name
                            return: 0
                    if: Walk\state_kept_to_int\uses(state child child_word name depth + 1U) = 0
                        return: 0
                    at := at + 1U
                return: 1
        ---
        state_getters_to_int:
            state :@WalkState
            node :@KernelLmx
            node_word :@KernelLmx
            node_field :int
            depth :size_t
            return: int
            # the number of calls of the getter in node where each gives its value to a local used by names alone, or straight to a read by name; -1 where one
            # does not, or where the word `graph` stands in node in any other way (its address handed on, another spelling of the call)
            allowed:
                arena :@KernelArena state\arena
                if: depth > 64U
                    return: -1
                cells :@@ (cast: (@@) node\storage)
                calls :int 0
                at :size_t 0U
                while: at < length(node)
                    here :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: here != 0 && Printer\arena_name_word\equals(arena here "graph") != 0
                        return: -1
                    if: Records\value\type_of((cast: (@byte) cells[at])) != Types\arena_to_ref_lmx\structure(arena)
                        at := at + 1U
                        continue
                    child :@KernelLmx (cast: (@KernelLmx) cells[at])
                    if: child\parent != node
                        at := at + 1U
                        continue
                    if: Walk\arena_path_to_int\getter(arena cells + at) != 0
                        if: node_field != Printer\field\declaration || at != 2U || node_word = 0
                            return: -1
                        if: Walk\state_kept_to_int\uses(state state\method 0 node_word 0U) = 0
                            return: -1
                        top :@KernelLmx state\method
                        while: top\parent != 0
                            top := top\parent
                        # the program's own root items alone: the kernel's modules hold the word somewhere and give the method nothing
                        program_cells :@@ (cast: (@@) top\storage)
                        item :size_t state\arena\kernel_end
                        while: item < length(top)
                            if: Records\value\type_of((cast: (@byte) program_cells[item])) = Types\arena_to_ref_lmx\structure(arena)
                                program_item :@KernelLmx (cast: (@KernelLmx) program_cells[item])
                                if: program_item != state\method && Walk\state_mention_to_int\mentions(state program_item node_word state\method 0U) != 0
                                    return: -1
                            item := item + 1U
                        calls := calls + 1
                        at := at + 1U
                        continue
                    if: Walk\arena_path_to_int\reader(arena cells + at) != 0
                        given_parts :@@ (cast: (@@) child\storage)
                        given_call :@KernelLmx (cast: (@KernelLmx) given_parts[1])
                        given :@@ (cast: (@@) given_call\storage)
                        if: Walk\arena_path_to_int\getter(arena given + 1U) != 0
                            if: Walk\state_literal_to_int\program_root(state given + 2U) = 0
                                return: -1
                            calls := calls + 1
                            at := at + 1U
                            continue
                    inside :int Walk\state_getters_to_int\allowed(state child Names\arena_slot\lookup(arena cells + at) Printer\arena_place\field(arena cells + at) depth + 1U)
                    if: inside < 0
                        return: -1
                    calls := calls + inside
                    at := at + 1U
                return: calls
        ---
        state_rooted_to_int:
            state :@WalkState
            return: int
            # 1 where the method called is the getter of the running root and the method being written uses its value by names alone
            excused:
                method :@KernelLmx state\method
                # a value in a method's declarations is that method's, though it is walked with writing 0 (declarations_of)
                if: (state\writing = 0U && state\declarations_of = 0U) || method = 0 || Walk\state_node_root_to_int\kernel_cell(state method) != 0
                    return: 0
                if: state\callee != Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "item_to_ref_lmx" "graph")
                    return: 0
                return: (cast: (int) (Walk\state_getters_to_int\allowed(state method 0 0 0U) > 0))
        ---
'''


def one(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


assert 'state_rooted_to_int' not in s, 'already applied'
one('        state_step_to_size_t:\n', BLOCK + '        state_step_to_size_t:\n')
one('if: held_row[Splice\\word\\free] = 0U && Walk\\state_to_int\\asking(state) != 0',
    'if: held_row[Splice\\word\\free] = 0U && Walk\\state_rooted_to_int\\excused(state) = 0 && Walk\\state_to_int\\asking(state) != 0')
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
print('ok')
