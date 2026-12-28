# Memory of the tool's start on macOS (mac, for the name table; dev/k3-actors/fable/NAME-TABLE-FORM-20261228.md)

`measure.sh TOOL...` - no build: `leaks --atExit` (live heap blocks and bytes at exit) and `/usr/bin/time -l` (peak, resident, wall
time, three starts). **Not run yet** (mac-opus: nothing is run until he says); only its syntax is checked.

Before: `build/mac/g230/3/lmx`. After: generation 3 of the tree with the table. The bytes are those of the heap's blocks (macOS
rounds a block to 16, so a row of 88 bytes counts as 96); they are not the same number as speed's bytes asked of arenas.
By asker it tells nothing: for that speed's `patch.py` and `live.c` need an instrumented compile of the C.
