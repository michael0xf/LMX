# product_walk_ysealed.gdb (helper, 29 December 2026; fifth's request on the ysealed tool): the product start of /tmp/k3-fifth-ysealedg/b/3 (lmx.c), the stop
# after the statement lm0_graph = l_Stub_load_graph... at lmx.c:198138, so the break is lmx.c:198139. The walk starts from lm0_graph in the frame's arena.
# Run: WALK_OUT=... gdb -batch -x product_walk_ysealed.gdb --args ./lmx   (lmx.lmx beside it; the start without arguments)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_place
break lmx.c:198139
commands
silent
python walk_place.run("arena", "lm0_graph")
kill
quit
end
run
