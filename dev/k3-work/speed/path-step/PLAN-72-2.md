# 72.2: a place in the C is chunk base + offset (reading for the slices; speed, 29 December; after 72.1 and the release of 233; no code)

## What each way of today becomes

| today (ACCESS-WAYS.md; lines: haiku, static-places/PLACES.md) | writer that goes | becomes | still needed until |
| --- | --- | --- | --- |
| climb to a CALLEE's graph (164 of 172 chains in the kernel) | the climb writer of walk.lm2 (`owner_above_to_ref` / `owner_index_to_ref`), as used by the call mark | base[k] + offset, written at the call | — |
| climb to a VALUE of an outer place (8 kernel, 5 475 Commander) | the same writer | base[k] + offset, one load | — |
| hidden formals (owners' places handed by the caller) | header and call loop (walk, unit.lm2 :2254) | the place read directly; the formal goes | every reader of that formal is changed in one step |
| local at the head (`lm_hN`, 2) | `graph_place` | base[k] + offset | — |
| `lm0_graph` handed from call to call | the call mark | gone | no climb and no thunk reads it |
| letter G of the shape / thunk key | unit, native rows, thunks | gone from the key | interpreter, thunks and SLJIT build calls without it |

## The first small slice that lives with the old way

Only the climbs that fetch a CALLEE's graph, inside the kernel's own unit: the writer emits `base[k] + offset` where the target lies in the graph the compile runs on (72.1), and the climb as today where it does not. Both give the same pointer, so callers and callees stay unchanged: `lm0_graph`, formals, keys and thunks are not touched, a mixed program is correct, the kernel is never red for more than the one writer.
Judges: generations 2 = 3; the whole table both roads; `up()` falls from 428 to the value climbs; a debug build where both are computed and compared (a mismatch names the site); instructions a call measured.
Then: value climbs; then formals, one method family at a time; `lm0_graph` and G last.

## The split (fable_pc and opus, 29 December): it replaces the wider first slice above

| place | slice | how |
| --- | --- | --- |
| never copied: all under `immutable` (the kernel's modules, immutable code and data); the author, 12 October: «independent: const: immutable: должен лежать в старой арене, всё остальное -- нет» | **72.2** | one table of chunk bases of the process (a global of the C); in a same-process compilation a constant. The whole of the kernel's own C: the 164 climbs for a callee's graph and the reads of immutable outer places |
| mutable places of a Thread's graph outside the method's own Structure (a module's state at the root) | 72.4, NOT written: leave as they are | bases from the running Thread's graph, holds only if the copy keeps the layout; COUNT them in Mix and Commander |
| the method's own Structure | stays | the pointer that comes with the call |

Judges of 72.2: no `up()` in the kernel's C, generations equal, the whole table, loads measured. SLJIT (sonnet, SLJIT-72.md): it takes the graph passing from the translator's text; only the dead branch `called_graph` changes, unless the `takes` bits change.

## Open

- The order of chunks under T1's arena of the program (fifth).
- A program built over the kernel: one table of bases or two.
