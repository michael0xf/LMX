# walk_exit.py (helper, 29 December 2026; fifth's request for the so2 build). The translation from the sources calls l_Splice_arena_root_text_size_table_count
# once, and the root holds only the system cells and 11 program cells when that call starts: the splice adds the text when it returns. So the walk is made when
# the splice returns: arm() is called at the entry (rdi = arena, rsi = root) and sets a finish breakpoint on the return; its stop walks the root with walk_place.run.
# The walk is the same as walk_place.py (WALK_ROOT_SKIP=system skips the system cells); the stop returns True, so the batch run ends there.
import gdb
import walk_place


class WalkAtReturn(gdb.FinishBreakpoint):
    def stop(self):
        arena_expr = "(struct KernelArena *) %s" % hex(self.arena_val)
        root_expr = "(void *) %s" % hex(self.root_val)
        print("SPLICE returned: walking the root")
        walk_place.run(arena_expr, root_expr)
        return True

    def out_of_scope(self):
        print("SPLICE finish breakpoint out of scope: no walk")


def arm():
    arena_val = int(gdb.parse_and_eval("$rdi"))
    root_val = int(gdb.parse_and_eval("$rsi"))
    fb = WalkAtReturn(gdb.newest_frame(), internal=True)
    fb.arena_val = arena_val
    fb.root_val = root_val
