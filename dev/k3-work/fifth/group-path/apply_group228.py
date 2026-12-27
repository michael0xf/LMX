# apply_group228.py KERNEL_FOLDER (228, over 226 = d52cb02c7): a field of a declaring group `int: x := 10, y := 20` of S is reached through the group's TYPE word, `S\int\x`
# (LMX_semantics, paths to single values and declaration groups; a group of one is a group too; a head that is not one word gives its members no step, fable_pc 27 December).
# The member is told by the scan that finds the name (its `block` flag), so a group is searched only where the step found a member of one.
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:80], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))

edit("walk.lm2", [
# a member of a declaring block says so: 1 where the block names several, 2 where it names one
(r"""                        Walk\state_known_cell_block_into_to_int\hit(state known (inner + at) (cast: (int) (names > 1U)) into)
""", r"""                        Walk\state_known_cell_block_into_to_int\hit(state known (inner + at) 2 - (cast: (int) (names > 1U)) into)
"""),
(r"""                if: met\block != 0 && state\flat = 0
""", r"""                if: met\block = 1 && state\flat = 0
"""),
# the method: the head of the declaring group of container that holds name, 0 where no group of it does
(r"""        state_head_out_to_int:
""", r"""        state_container_name_to_ref_lmx:
            state :@WalkState
            container :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
            # the head of the declaring group of container that holds name (`int: x := 10`, `@char: s := "a"`, `@: a := 0, b := 0` in one line or as a block)
            grouped:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) container\storage)
                at :size_t 0U
                while: at < length(container)
                    head :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\frame && head != 0
                        compound :int (cast: (int) (Printer\arena_name\composite(arena head) != 0))
                        if: compound = 0 && length(head) != 0U
                            first :char ((cast: (@char) head\storage))@
                            compound := (cast: (int) (first = '@' || first = '['))
                        if: compound != 0 || Types\arena_bytes_description\get(arena (cast: (@char) head\storage) length(head)) != 0
                            met :c.NameHit sys.c\zero(c.NameHit)
                            met\level := 2
                            state\found := 0
                            Walk\state_container_limit_into_to_int\scan(state (cast: (@KernelLmx) cells[at]) (cast: (size_t) -1) @met)
                            if: met\hits != 0
                                return: head
                            group :@KernelLmx (cast: (@KernelLmx) cells[at])
                            member :size_t 0U
                            while: member < length(group)
                                if: Walk\state_member_to_ref_lmx\declared(state group member) = name
                                    return: head
                                member := member + 1U
                    at := at + 1U
                return: 0
        ---
        state_head_out_to_int:
"""),
# the step: a block passed by its TYPE word is remembered (number -2) for the next step
(r"""                head_wanted :@KernelLmx state\headed
                head_number :int state\headed_number
                state\headed := 0
                if: head_wanted != 0 && state\headed_in = out\container && out\container != 0 && field = Printer\field\atom
                    return: Walk\state_head_out_to_int\named(state head_wanted head_number name out)
""", r"""                head_wanted :@KernelLmx state\headed
                head_number :int state\headed_number
                state\headed := 0
                if: head_wanted != 0 && head_number != -2 && state\headed_in = out\container && out\container != 0 && field = Printer\field\atom
                    return: Walk\state_head_out_to_int\named(state head_wanted head_number name out)
                passed_word :@KernelLmx 0
                if: head_wanted != 0 && head_number = -2 && state\headed_in = out\container
                    passed_word := head_wanted
"""),
(r"""                                    if: Printer\arena_place\field(arena block_cells + block_at) = Printer\field\frame && Names\arena_slot\lookup(arena block_cells + block_at) = name
                                        return: 0
""", r"""                                    if: Printer\arena_place\field(arena block_cells + block_at) = Printer\field\frame && Names\arena_slot\lookup(arena block_cells + block_at) = name
                                        state\headed := name
                                        state\headed_in := out\container
                                        state\headed_number := -2
                                        return: 0
"""),
# a place met in a group is reached only through its word
(r"""                                if: met\hits = 1 && met\unknown = 0 && met\type != 0
                                    state\pathtype := met\type
""", r"""                                if: met\hits = 1 && out\view = 0 && met\block != 0
                                    group_word :@KernelLmx Walk\state_container_name_to_ref_lmx\grouped(state out\container name)
                                    if: group_word != 0 && group_word != passed_word
                                        grp_compound :int (cast: (int) (Printer\arena_name\composite(arena group_word) != 0))
                                        if: grp_compound = 0 && length(group_word) != 0U
                                            grp_first :char ((cast: (@char) group_word\storage))@
                                            grp_compound := (cast: (int) (grp_first = '@' || grp_first = '['))
                                        grp_owner :@KernelLmx Names\arena_address\lookup(arena (cast: (@) out\container))
                                        grp_said :@char (cast: (@char) Memory\count_size\allocate(256U 1U))
                                        grp_words :@char "a field of a declaring group is reached through the group's TYPE word"
                                        if: grp_said != 0
                                            if: grp_compound = 0 && grp_owner != 0
                                                c.snprintf(grp_said 256U "%s: write %.*s\\%.*s\\%.*s" grp_words (cast: (int) length(grp_owner)) (cast: (@char) grp_owner\storage) (cast: (int) length(group_word)) (cast: (@char) group_word\storage) (cast: (int) length(name)) (cast: (@char) name\storage))
                                            else:
                                                c.snprintf(grp_said 256U "a group whose head is not one word gives its fields no step: declare %.*s singly" (cast: (int) length(name)) (cast: (@char) name\storage))
                                            grp_kept :@KernelLmx Names\arena_bytes_count\intern(arena grp_said Memory\text\measure(grp_said) + 1U)
                                            if: grp_kept != 0
                                                grp_words := (cast: (@char) grp_kept\storage)
                                        Memory\address\free(grp_said)
                                        state\wanted := 0
                                        return: Walk\state_rule_to_int\refuse(state grp_words)
                                if: met\hits = 1 && met\unknown = 0 && met\type != 0
                                    state\pathtype := met\type
"""),
# a path that ends on a group word is the group: only a selecting head is no value
(r"""                if: outcome = 0 && state\headed != 0
                    state\wanted := state\headed
""", r"""                if: outcome = 0 && state\headed != 0 && state\headed_number != -2
                    state\wanted := state\headed
"""),
])
# the interpreter read such a member by the group's inner lines (`lined`) and said nothing (opus: s0296/01b gave 10): refused on both of its path roads, the value and the address,
# where the path starts at a Structure's name. Behind a place (`p\x`, a pointer) both roads read as before: `p\int\x` is not written there yet (226 refuses it too)
edit("interpreter.lm2", [
(r"""                    if: group_head = 0 && count = 0U
                        found := Interpreter\arena_level_name_to_ref_ref\lined(arena base last)
                        if: found != 0
                            count := 1U
""", r"""                    if: group_head = 0 && count = 0U
                        found := Interpreter\arena_level_name_to_ref_ref\lined(arena base last)
                        if: found != 0
                            if: Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(arena steps)) = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a field of a declaring group is reached through the group's TYPE word")
                            count := 1U
"""),
(r"""                    if: count = 0U
                        found := Interpreter\arena_level_name_to_ref_ref\lined(arena base last)
                        if: found != 0
                            count := 1U
""", r"""                    if: count = 0U
                        found := Interpreter\arena_level_name_to_ref_ref\lined(arena base last)
                        if: found != 0
                            # this road drops the group's word from the base (`headed`) and finds the member by its name: with the word it is the right path
                            if: Interpreter\state_holder_to_ref_lmx\headed(state path) = 0 && Interpreter\state_name_to_ref_ref\visible(state Names\arena_slot\lookup(arena (cast: (@@) path\storage))) = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a field of a declaring group is reached through the group's TYPE word")
                            count := 1U
"""),
])
print("ok a field of a declaring group is reached by its word (228)")
