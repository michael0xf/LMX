# product_walk.gdb (helper, 29 December 2026): the whole graph at the product start. The stop point is the line after the statement that writes lm0_graph
# (lmx.c:197477 in the 233 build: KernelLmx * lm0_graph = l_Stub_load_graph_...(arena, argc, argv)); the walk starts with lm0_graph in the frame's arena.
# Run: WALK_OUT=... gdb -batch -x product_walk.gdb --args ./lmx   (lmx.lmx beside it, the start without arguments)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_all
break lmx.c:197478
commands
silent
python walk_all.run("arena", "lm0_graph")
kill
quit
end
run
