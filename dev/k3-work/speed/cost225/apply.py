# speed, 27 December: Walk arena_named_to_ref_ref found scans a body cell by cell (the root: a thousand cells, into every `immutable` block), and a walk asks it
# tens of thousands of times for some fifty pairs `body, name`. The walk now keeps the answers, «not found» too, in its state (128 places, four probes; a full
# place is asked anew). The walk takes the graph as fixed already (the indexes of the names); a new walk has a new state. apply.py KERNEL_FOLDER (over the join of 225)
import sys

D = sys.argv[1] + "/"
def edit(f, old, new, count=1):
    s = open(D + f, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in s else "\n"
    s = s.replace("\r\n", "\n")
    assert s.count(old) == count, (f, old[:90], s.count(old))
    open(D + f, "w", encoding="utf-8", newline="").write(s.replace(old, new).replace("\n", nl))

edit("layout.lm2", """            still_slot :@@, still_names :@@
""", """            # the answers of Walk arena_state_named_to_ref_ref kept, 128 triples `body, name, slot`
            named_kept :@@
            still_slot :@@, still_names :@@
""")
edit("walk.lm2", """                Memory\\address\\free((cast: (@) state\\still_names))
""", """                Memory\\address\\free((cast: (@) state\\still_names))
                Memory\\address\\free((cast: (@) state\\named_kept))
""")
edit("walk.lm2", """        arena_holder_text_to_ref_lmx:
            arena :@KernelArena
""", """        # Walk arena_named_to_ref_ref found, its answers kept in the walk (state may be 0: then nothing is kept)
        arena_state_named_to_ref_ref:
            arena :@KernelArena
            state :@WalkState
            body :@KernelLmx
            name :@KernelLmx
            return: @@
            kept:
                if: state = 0 || body = 0 || name = 0
                    return: Walk\\arena_named_to_ref_ref\\found(arena body name)
                if: state\\named_kept = 0
                    state\\named_kept := (cast: (@@) Memory\\count_size\\allocate(384U sizeof(@)))
                    if: state\\named_kept = 0
                        return: Walk\\arena_named_to_ref_ref\\found(arena body name)
                mixed :size_t ((cast: (size_t) (cast: (uintptr_t) body)) / sizeof(@) * 2654435761U + (cast: (size_t) (cast: (uintptr_t) name)) / sizeof(@) * 40503U)
                at :size_t ((mixed ^ (mixed >> 15U)) & 127U)
                probes :size_t 0U
                while: probes < 4U && state\\named_kept[3U * at] != 0
                    if: state\\named_kept[3U * at] = (cast: (@) body) && state\\named_kept[3U * at + 1U] = (cast: (@) name)
                        return: (cast: (@@) state\\named_kept[3U * at + 2U])
                    at := (at + 1U) & 127U
                    probes := probes + 1U
                slot :@@ Walk\\arena_named_to_ref_ref\\found(arena body name)
                if: state\\named_kept[3U * at] = 0
                    state\\named_kept[3U * at] := (cast: (@) body)
                    state\\named_kept[3U * at + 1U] := (cast: (@) name)
                    state\\named_kept[3U * at + 2U] := (cast: (@) slot)
                return: slot
        ---
        arena_holder_text_to_ref_lmx:
            arena :@KernelArena
            state :@WalkState
""")
# every asker that has a walk asks the kept answers
for old in ("arena top word)", "arena top module_name)", "arena top Names\\arena_bytes_count\\intern(arena \"Records\" 7U))", "arena top piece)",
            "arena top Names\\arena_bytes_count\\intern(arena module_word Memory\\text\\measure(module_word)))", "arena root registry)", "arena here step_name)"):
    edit("walk.lm2", "Walk\\arena_named_to_ref_ref\\found(" + old, "Walk\\arena_state_named_to_ref_ref\\kept(arena state " + old[len("arena "):])
edit("walk.lm2", "Walk\\arena_holder_text_to_ref_lmx\\module(arena top module_word)", "Walk\\arena_holder_text_to_ref_lmx\\module(arena state top module_word)")
edit("unit.lm2", "Walk\\arena_holder_text_to_ref_lmx\\module(arena root word_of)", "Walk\\arena_holder_text_to_ref_lmx\\module(arena state root word_of)")
edit("unit.lm2", "Walk\\arena_holder_text_to_ref_lmx\\module(arena root group_of)", "Walk\\arena_holder_text_to_ref_lmx\\module(arena state root group_of)")
print("ok")
