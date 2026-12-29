# alloc_probe.py (helper, 29 December 2026; fifth's request): read only. The allocation function of the arena, l_Arena_arena_count_alignment_owner_behind_30e9a3f1a67d59c1
# (arena, count, alignment, owner, behind): for each call whose arena is sealed (arena->run != 0), one line to ALLOC_OUT: the sequence number, count, alignment,
# and the two callers (the frame above and the one above that, as bt 2 shows them). At the first such call, and at final_report(), the sizes of the name and
# spelling tables: spelled_count, spelled_room, names_mask, the non-empty names_slots, and whether names_behind (the older table joined in) is set.
import os
import gdb

FN = "l_Arena_arena_count_alignment_owner_behind_30e9a3f1a67d59c1"
out = open(os.environ["ALLOC_OUT"], "w")
seq = [0]
first_done = [False]


def tables(arena):
    mask = int(arena["names_mask"])
    slots = arena["names_slots"]
    filled = 0
    if int(slots) != 0:
        for i in range(mask + 1):
            if int(slots[i]) != 0:
                filled += 1
    return "spelled_count %d spelled_room %d names_mask %d names_filled %d names_behind %s" % (
        int(arena["spelled_count"]), int(arena["spelled_room"]), mask, filled, hex(int(arena["names_behind"])))


def final_report():
    # the tables at the stop (the arena of the graph is the last sealed arena seen)
    if last_arena[0] is not None:
        out.write("# at the stop: %s\n" % tables(last_arena[0]))
    out.write("# calls %d\n" % seq[0])
    out.close()


last_arena = [None]


class AllocBP(gdb.Breakpoint):
    def stop(self):
        f = gdb.selected_frame()
        arena = f.read_var("arena")
        if int(arena) == 0:
            return False
        a = arena.dereference()
        if int(a["run"]) == 0:
            return False
        last_arena[0] = a
        seq[0] += 1
        count = int(f.read_var("count"))
        alignment = int(f.read_var("alignment"))
        c1 = f.older()
        c2 = c1.older() if c1 is not None else None
        out.write("%d %d %d %s %s\n" % (seq[0], count, alignment,
                                         c1.name() if c1 is not None else "?",
                                         c2.name() if c2 is not None else "?"))
        if not first_done[0]:
            first_done[0] = True
            out.write("# first sealed call: %s\n" % tables(a))
        return False


AllocBP(FN)
