# probe_product.gdb (helper, 29 December 2026; fifth's probe): the product. The stop point is the place in main/stub where the C writes «lm0_graph =»; the
# walk starts right after that statement. The runner (run_probe.sh) puts the file and the line of that statement into PRODUCT_FILE and LINE, and checks that
# the arena name in the frame (ARENA_NAME, default "arena") is the arena of the root. Nothing here is run before fifth's line «инструмент 233D готов».
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-positions")
python import walk
break PRODUCT_FILE:LINE
commands
silent
python walk.run("ARENA_NAME", "lm0_graph")
kill
quit
end
run
