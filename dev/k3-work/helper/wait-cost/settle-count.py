# settle-count.py (helper, 29 December 2026; fifth's request after 72.3, second version). Counts on the start (no arguments) of the -g build lmx_g.
# The lines are those of its lmx.c (the owing function starts at 36673):
#   36749  if ((stands != 0) && (index < length(holder)))   evaluated for every kept cell walked            -> walked
#   36751  first statement of the block of the four steps   runs only where the check holds (named && stands) -> block
#   36752  owed (first step), called inside owing only     -> owed (inside owing)
#   36755  aimed (second step)                              -> aimed
#   36760  blocked (third step)                             -> blocked
#   36765  typed (fourth step)                              -> typed
#   36768  the slot value against `was`, after the four steps -> check
#   36770  settled_out[0] += 1: a closed cell (the slot value changed)  -> settle
# OWING: the calls of l_Builder_arena_root_from_owing (36673).
# Note: owed is also called from other places of the kernel; the first run counted every call of it (888785 in all); this run counts only the call inside owing.
import gdb


class Count(gdb.Breakpoint):
    def __init__(self, spec):
        super().__init__(spec, internal=False)
        self.hits = 0

    def stop(self):
        self.hits += 1
        return False


OWING = Count("l_Builder_arena_root_from_owing_31c8f1a3d87e73b3")
WALKED = Count("lmx.c:36749")
BLOCK = Count("lmx.c:36751")
OWED = Count("lmx.c:36752")
AIMED = Count("lmx.c:36755")
BLOCKED = Count("lmx.c:36760")
TYPED = Count("lmx.c:36765")
CHECK = Count("lmx.c:36768")
SETTLE = Count("lmx.c:36770")


def on_exit(event):
    gdb.write("COUNTS owing=%d walked=%d block=%d owed=%d aimed=%d blocked=%d typed=%d check=%d settle=%d\n" % (
        OWING.hits, WALKED.hits, BLOCK.hits, OWED.hits, AIMED.hits, BLOCKED.hits, TYPED.hits, CHECK.hits, SETTLE.hits))


gdb.events.exited.connect(on_exit)
gdb.write("SETTLE-COUNT armed\n")
