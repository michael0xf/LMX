# product_walk_xsealed.gdb (helper, 29 December 2026; fifth's main measurement): the product start of the xsealed tool (/tmp/k3-fifth-xsealedg/b/3, lmx.c): the stop is
# lmx.c:198116, the statement after lm0_graph is set (lmx.c:198115); the walk starts from lm0_graph in the frame's arena (product_walk_place.gdb with that line).
# Run: WALK_OUT=... gdb -batch -x product_walk_xsealed.gdb --args ./lmx   (lmx.lmx beside it; the start without arguments)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_place
break lmx.c:198116
commands
silent
python walk_place.run("arena", "lm0_graph")
kill
quit
end
run
