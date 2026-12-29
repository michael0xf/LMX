# product_walk_place.gdb (helper, 29 December 2026; fifth's request for the so2 build): the whole graph at the product start, with the place of each record
# (walk_place.py). The stop point is the line after the statement that writes lm0_graph: lmx.c:197846 in the so2g build (lines 197845 = the statement,
# 197846 = the statement after it). The walk starts with lm0_graph in the frame's arena.
# Run: WALK_OUT=... gdb -batch -x product_walk_place.gdb --args ./lmx   (lmx.lmx beside it; the start without arguments)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_place
break lmx.c:197846
commands
silent
python walk_place.run("arena", "lm0_graph")
kill
quit
end
run
