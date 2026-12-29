# alloc_translation.gdb (helper, 29 December 2026; fifth's request): the translation of the sources (xsealed tree) with the sealed allocations logged (alloc_probe.py),
# until the entry of Tool\arena_root_made\compile. Run: ALLOC_OUT=... gdb -batch -x alloc_translation.gdb --args ./lmx <recipe> <src> <program> .
set pagination off
set confirm off
set disable-randomization off
python import sys
python exec(open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/alloc_probe.py").read())
rbreak ^l_Tool_arena_root_made_compile_
commands 2
silent
python final_report()
kill
quit
end
run
