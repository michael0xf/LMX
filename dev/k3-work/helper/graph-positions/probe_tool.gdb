# probe_tool.gdb (helper, 29 December 2026; fifth's probe): the tool built from b/3/lmx.c with -g -O0. The stop point is the start of the traversal of the
# program's graph: l_Splice_arena_root_text_size_table_count_to_int_held (splice.lm2:318), arguments arena (rdi) and root (rsi), called at unit.lm2:165;
# if it does not work, l_Unit_arena_entries_declarations_methods_errors_to_int_write (fifth). ASLR is on (gdb turns it off by default).
# Run: gdb -batch -x probe_tool.gdb --args ./lmx <arguments of the tool> > run1.tsv   (twice, the same text; compare the two files line by line)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-positions")
python import walk
break l_Splice_arena_root_text_size_table_count__c1c539008e07afdf
commands
silent
python walk.run("(struct KernelArena *)$rdi", "$rsi")
kill
quit
end
run
