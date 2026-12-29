# tool_walk_compile.gdb (helper, 29 December 2026; fifth's point for the so2 build): the graph of the sources at the entry of the translation's compile,
# Tool\arena_root_made\compile (C: l_Tool_arena_root_made_compile_..., tool.lm2:1941): the first argument is the product arena (rdi), the second the root of the
# graph (rsi). The walk starts from the second argument, before the translation: the records are those later written to lmx.lmx.
# compile_walk.py decides WALK_ROOT_SKIP at the stop: 0 when the root has 769 children (the product's count, no system cells), else 'system'.
# Run: WALK_OUT=... gdb -batch -x tool_walk_compile.gdb --args ./lmx <recipe> <src> <program> .
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_place
rbreak ^l_Tool_arena_root_made_compile_
commands 1
silent
python exec(open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/compile_walk.py").read())
kill
quit
end
run
