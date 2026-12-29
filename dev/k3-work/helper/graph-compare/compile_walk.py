# compile_walk.py (helper, 29 December 2026): run at the stop of tool_walk_compile.gdb, the entry of the translation's compile function (so2g:
# l_Tool_arena_root_made_compile_7487bf6dab24cd52; its parameters are KernelLmx *, KernelArena *, KernelLmx *, size_t, void **, int, and the debug information
# names the arena and the root). The arena and the root are read BY NAME (frame.read_var), not by register: the first two register guesses were wrong.
# The product's graph has 769 children and no system cells: WALK_ROOT_SKIP is 0 then; if the root carries the 758 system cells first, it is 'system'.
import os
import gdb
import walk_place

frame = gdb.selected_frame()
arena_val = int(frame.read_var("arena"))
root_val = int(frame.read_var("root"))
n = int(gdb.parse_and_eval("*(unsigned long *)(%d + 8)" % root_val))
forced = os.environ.get("WALK_ROOT_SKIP_FORCE")
os.environ["WALK_ROOT_SKIP"] = forced if forced is not None else ("0" if n == 769 else "system")
print("COMPILE entry hit %d: arena %s, root %s, root length %d, WALK_ROOT_SKIP=%s"
      % (gdb.breakpoints()[0].hit_count, hex(arena_val), hex(root_val), n, os.environ["WALK_ROOT_SKIP"]))
walk_place.run("(struct KernelArena *) %s" % hex(arena_val), "(void *) %s" % hex(root_val))
