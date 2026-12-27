# The share for 228: `asked`, `waiting`, `carried` over a copy of join228 (27 December)

Apply in this order over the kernel folder: `asked/apply.py`, `waiting/apply.py`, `carried/apply.py`. `prove.sh` (generations of both copies), `measure.sh` (the counts).

| Instructions, G (gcc -O1) | join228 as copied | with the three |
| --- | --- | --- |
| one translation of Mix's forms | 71.9 | 24.3 |
| astra_mcp | 16.4 | 13.4 (0.82) |
| Commander | 47.3 | 41.7 (0.88) |
| empty program | 8.98 | 7.88 (0.88) |
| the kernel's own unit | 147.8 | 147.0 |

Generations equal on both, 4 rows of 4. The kernel's unit translated from the same sources: `lmx.c` and `lmx.lmx` byte for byte. The products of the other two programs differ by the kernel they carry:
apart from that text the only new row of Mix's table of native methods is `waits` of `waiting`.
