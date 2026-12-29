# count_waits.py (helper, 29 December 2026; fifth's request: the same count before and after apply_waits, on the start without arguments).
# The lines are found by their text inside the owing function of each lmx.c (see waits_count.sh) and given to this script in the environment:
#   LN_WALK      the head of each kept cell of the walk (`KernelLmx * holder = ...kept[0]`): a cell of the chain walked
#   LN_FOUR_W    the first statement of the four steps of the walk (`void * was = ...`): a walk cell that enters the four steps
#   LN_SET1      `settled_out[0] = settled_out[0] + 1U` (the first one): a closed cell of the walk
#   LN_SET2      the second one (base version only: the root cells loop): a closed root cell
#   LN_SHORT     the shortcut `if (((named != 0) && (holder == root)) && (index < from))` (apply_waits version only)
#   LN_SHORT_T   the line that sets stands = 1 inside the shortcut (SHORT + 2)
#   LN_R_HEAD    the root cells loop head (base version only): `if (...waits...(arena, root, r) != 0)`, one per root cell visited
#   LN_FOUR_R    the first statement of the four steps of a root cell (base version only)
# OWING counts the calls of the owing function. A line that is empty in the environment is not set.
import gdb
import os


def line_of(name):
    value = os.environ.get(name, "")
    return int(value) if value.isdigit() else 0


class Count(gdb.Breakpoint):
    def __init__(self, spec):
        super().__init__(spec, internal=False)
        self.hits = 0

    def stop(self):
        self.hits += 1
        return False


COUNTS = {}


def arm(key, spec):
    COUNTS[key] = Count(spec)


arm("owing", "l_Builder_arena_root_from_owing_31c8f1a3d87e73b3")
for key, name in [("walk", "LN_WALK"), ("four_walk", "LN_FOUR_W"), ("settle_walk", "LN_SET1"),
                  ("settle_root", "LN_SET2"), ("shortcut", "LN_SHORT"), ("shortcut_true", "LN_SHORT_T"),
                  ("root_cells", "LN_R_HEAD"), ("four_root", "LN_FOUR_R")]:
    n = line_of(name)
    if n:
        arm(key, "lmx.c:%d" % n)


def on_exit(event):
    parts = ["%s=%d" % (key, COUNTS[key].hits) for key in ["owing", "walk", "four_walk", "settle_walk", "settle_root",
                                                          "shortcut", "shortcut_true", "root_cells", "four_root"] if key in COUNTS]
    gdb.write("COUNTS " + " ".join(parts) + "\n")


gdb.events.exited.connect(on_exit)
gdb.write("COUNT-WAITS armed\n")
