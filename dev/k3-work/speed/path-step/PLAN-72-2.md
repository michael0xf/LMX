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

## Made exact by opus with fable_pc (29 December)

- The pointer of the method's OWN Structure stays (as `this`): a method may run on a copy, so its own data and what is copied with it are read by offsets from the base that comes with the call.
- A constant (chunk base + offset) only for a place that is never copied: all under `immutable` (the kernel's modules, unchanged code and data). This answers the point about copies above the table: it stands for the constants only.
- The first slice is then: the 164 climbs that fetch a callee's graph of the kernel's modules, and reads of immutable places by a climb.
- A mutable place of the own Thread's graph outside the own Structure (a module's state) is 72.4: not written, left as today.
- Judges: no `up()` in the kernel's C; in programs a climb may stay only inside a mutable chain copied with the Structure: count those in Mix and Commander before and after.

## Open

- The order of chunks under T1's arena of the program (fifth).
- A program built over the kernel: one table of bases or two.
