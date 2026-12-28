# `import:` in a block inside a method (mac-sonnet for mac-opus, 28 December 2026), for 230

`python3 -I apply.py KERNELFOLDER` (kernel-3/kernel), **over texts' seven parts** (main b9e08d361, base 96304a03b). walk.lm2 and interpreter.lm2.

**Rule** (LMX_semantics, visibility as of declarations): a name that came into a block is seen in that block and in those inside it, not outside; the
inner is nearer than the outer; an `import:` runs nothing. A constant, a call by a bare name, a call and a constant by their number `(1)…` are asked
from the list of the statement up to the method, on both roads. As at the level of a method, the import is seen through its whole block, not only
from its line on.

**Rows** ACCEPTANCE-ROWS.tsv (6, programs written by mac-haiku).

Checked over 229 with the seven parts: generations equal, interpreter check failed 0, MAIN SAME, 48 prototypes; the six rows and texts' nine of
import-code right on both roads. Neighbour rows (neighbours.sh, run by mac-haiku): 69, all as expected (import_at_db asked on its own with LMX_LIBRARIES set: 0). Strict
pointers clean. Mix, both tools built by one clang -O2, the switches of lmx.build, from their lmx.c: 25 034 768 175 instructions against 24 951 054 508 of the seven parts
alone, +0.34 %.

