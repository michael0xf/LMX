# tool_walk.gdb (helper, 29 December 2026): the whole graph at translation. The stop point is the start of the traversal of the program's graph:
# l_Splice_arena_root_text_size_table_count__c1c539008e07afdf (its arguments arena, rdi, and root, rsi), as probe_tool.gdb. WALK_OUT names the output file.
# Run: WALK_OUT=... gdb -batch -x tool_walk.gdb --args ./lmx <recipe> <src> <program> .
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_all
break l_Splice_arena_root_text_size_table_count__c1c539008e07afdf
commands
silent
python print("SPLICE hits before this stop: %d" % gdb.breakpoints()[0].hit_count)
python walk_all.run("(struct KernelArena *)$rdi", "$rsi")
kill
quit
end
run
