# tool_walk_place.gdb (helper, 29 December 2026; fifth's request for the so2 build): the whole graph at translation, with the place of each record (walk_place.py).
# The stop point is the start of the traversal of the program's graph: l_Splice_arena_root_text_size_table_count__c1c539008e07afdf (arena rdi, root rsi),
# the same symbol as in the 233 build. The hit count of that breakpoint is printed before the walk. WALK_OUT names the output file.
# Run: WALK_ROOT_SKIP=system WALK_OUT=... gdb -batch -x tool_walk_place.gdb --args ./lmx <recipe> <src> <program> .
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_place
break l_Splice_arena_root_text_size_table_count__c1c539008e07afdf
commands
silent
python print("SPLICE hits before this stop: %d" % gdb.breakpoints()[0].hit_count)
python walk_place.run("(struct KernelArena *)$rdi", "$rsi")
kill
quit
end
run
