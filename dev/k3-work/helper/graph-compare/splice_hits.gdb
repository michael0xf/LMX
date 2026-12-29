# splice_hits.gdb (helper, 29 December 2026): the translation from the sources runs to its end; each hit of the Splice symbol prints the root length (splice_hit.py).
# Run: gdb -batch -x splice_hits.gdb --args ./lmx <recipe> <src> <program> .   (cwd = an output folder of its own)
set pagination off
set confirm off
set disable-randomization off
break l_Splice_arena_root_text_size_table_count__c1c539008e07afdf
commands
silent
python exec(open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/splice_hit.py").read())
continue
end
run
