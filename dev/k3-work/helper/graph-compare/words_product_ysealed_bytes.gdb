# words_product_ysealed.gdb (helper, 29 December 2026; fifth's request for opus on the ysealed tool): the product start of /tmp/k3-fifth-ysealedg/b/3, stopped at
# lmx.c:198139 (after the statement lm0_graph = l_Stub_load_graph...), then path_leaf_bytes.py in mode product, with the three diverging paths (paths-words.txt).
# Run: gdb -batch -x words_product_ysealed.gdb --args ./lmx   (lmx.lmx beside it; the start without arguments)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_place
break lmx.c:198139
commands
silent
python import os
python os.environ["PROBE_MODE"] = "product"
python exec(open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/path_leaf_bytes.py").read())
kill
quit
end
run
