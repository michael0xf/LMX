# probe_product.gdb (helper, 29 December 2026): the product start of the so2g build (lmx.c:197846, after lm0_graph is set), then path_probe.py in mode product.
# Run: gdb -batch -x probe_product.gdb --args ./lmx   (lmx.lmx beside it; the start without arguments)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
python import walk_place
break lmx.c:197846
commands
silent
python import os
python os.environ["PROBE_MODE"] = "product"
python exec(open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/path_probe.py").read())
kill
quit
end
run
