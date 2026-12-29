# words_compile.gdb (helper, 29 December 2026): the translation's graph at the entry of Tool\arena_root_made\compile (so2g), then path_leaf_bytes.py in mode compile.
# Run: gdb -batch -x words_compile.gdb --args ./lmx <recipe> <src> <program> .   (cwd = an output folder of its own)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_place
rbreak ^l_Tool_arena_root_made_compile_
commands 1
silent
python import os
python os.environ["PROBE_MODE"] = "compile"
python exec(open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/path_leaf_bytes.py").read())
kill
quit
end
run
