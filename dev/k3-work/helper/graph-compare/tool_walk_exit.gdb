# tool_walk_exit.gdb (helper, 29 December 2026; fifth's request for the so2 build): the whole graph of the translation from the sources, taken when the splice
# returns (walk_exit.py). The stop is the entry of l_Splice_arena_root_text_size_table_count__c1c539008e07afdf (its arguments arena rdi and root rsi); the walk
# is made at its return. The hit count is printed. WALK_ROOT_SKIP=system and WALK_OUT are set by the caller.
# Run: WALK_ROOT_SKIP=system WALK_OUT=... gdb -batch -x tool_walk_exit.gdb --args ./lmx <recipe> <src> <program> .
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_exit
break l_Splice_arena_root_text_size_table_count__c1c539008e07afdf
commands
silent
python print("SPLICE entry hit %d" % gdb.breakpoints()[0].hit_count)
python walk_exit.arm()
continue
end
run
