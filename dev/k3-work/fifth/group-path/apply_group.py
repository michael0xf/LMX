# apply_group.py KERNEL_FOLDER: a field of a declaring group `int: x := 10, y := 20` of S is reached through the group's TYPE word, `S\int\x` (LMX_semantics, paths to single
# values and declaration groups: «The paths are `S\int\x` and `S\int\y`»); `S\x` is refused by words. The translator's road.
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
# the method: the TYPE word of the declaring group of container that holds name
("""        state_head_out_to_int:
""", """        state_container_name_to_ref_lmx:
            state :@WalkState
            container :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
            # the TYPE word of the declaring group of container that holds name (`int: x := 10` in S), 0 where no group of it does
            grouped:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) container\\storage)
                at :size_t 0U
                while: at < length(container)
                    head :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && head != 0 && Printer\\arena_name\\composite(arena head) = 0
                        if: Types\\arena_bytes_description\\get(arena (cast: (@char) head\\storage) length(head)) != 0
                            met :c.NameHit sys.c\\zero(c.NameHit)
                            met\\level := 2
                            state\\found := 0
                            Walk\\state_container_limit_into_to_int\\scan(state (cast: (@KernelLmx) cells[at]) (cast: (size_t) -1) @met)
                            if: met\\hits != 0
                                return: head
                            # a member written `x := v` or as a bare word (`@: a := 0, b := 0`, on one line or as a block) is declared by the group's own head
                            group :@KernelLmx (cast: (@KernelLmx) cells[at])
                            member :size_t 0U
                            while: member < length(group)
                                if: Walk\\state_member_to_ref_lmx\\declared(state group member) = name
                                    return: head
                                member := member + 1U
                    at := at + 1U
                return: 0
        ---
        state_head_out_to_int:
"""),
# the step: a block passed by its TYPE word is remembered (number -2) for the next step
("""                head_wanted :@KernelLmx state\\headed
                head_number :int state\\headed_number
                state\\headed := 0
                if: head_wanted != 0 && state\\headed_in = out\\container && out\\container != 0 && field = Printer\\field\\atom
                    return: Walk\\state_head_out_to_int\\named(state head_wanted head_number name out)
""", """                head_wanted :@KernelLmx state\\headed
                head_number :int state\\headed_number
                state\\headed := 0
                if: head_wanted != 0 && head_number != -2 && state\\headed_in = out\\container && out\\container != 0 && field = Printer\\field\\atom
                    return: Walk\\state_head_out_to_int\\named(state head_wanted head_number name out)
                passed_word :@KernelLmx 0
                if: head_wanted != 0 && head_number = -2 && state\\headed_in = out\\container
                    passed_word := head_wanted
"""),
("""                                    if: Printer\\arena_place\\field(arena block_cells + block_at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena block_cells + block_at) = name
                                        return: 0
""", """                                    if: Printer\\arena_place\\field(arena block_cells + block_at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena block_cells + block_at) = name
                                        state\\headed := name
                                        state\\headed_in := out\\container
                                        state\\headed_number := -2
                                        return: 0
"""),
# a place met in a group is reached only through its word
("""                                if: met\\hits = 1 && met\\unknown = 0 && met\\type != 0
                                    state\\pathtype := met\\type
""", """                                if: met\\hits = 1 && out\\view = 0
                                    group_word :@KernelLmx Walk\\state_container_name_to_ref_lmx\\grouped(state out\\container name)
                                    if: group_word != 0 && group_word != passed_word
                                        state\\wanted := name
                                        return: Walk\\state_rule_to_int\\refuse(state "a field of a declaring group is reached through the group's TYPE word, as S\\\\int\\\\x")
                                if: met\\hits = 1 && met\\unknown = 0 && met\\type != 0
                                    state\\pathtype := met\\type
"""),
# a path that ends on a group word is the group: only a selecting head is no value
("""                if: outcome = 0 && state\\headed != 0
                    state\\wanted := state\\headed
""", """                if: outcome = 0 && state\\headed != 0 && state\\headed_number != -2
                    state\\wanted := state\\headed
"""),
])
print("ok a field of a declaring group is reached by its word")
