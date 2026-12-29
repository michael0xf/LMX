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

## The form that stands (29 December, opus after the author's word through fable_pc)

The requirement «a constant only for what is immutable, the base of the own Structure with the call» is WITHDRAWN: it was our limit, not his. What stands is his: «Компилируемый нативный код строится от статичной структуры. То есть он знает смещения и адрес этой структуры. Всё… все остальное это ваши ограничения»; «компиляция проходит _на построенном графе_»; «компиляция только на endturn». What the frame makes (a merge, an actor, a letter) is a new graph, another structure.

So 72.2: every place of the structure the code is built from is its address or base + offset, by ways of the table above; the climbs, `lm0_graph` handed on, the formals with owners' places, the head local and the letter G go.
Judges are of behaviour: a copy and a made Thread read THEIR OWN data; the whole table answers as before on both roads; no `up()` in the kernel's C; generations equal; loads measured.
The sections above about the immutable split are history.

**To show by rows, not by argument** (haiku writes them): a merged instance that changes its own field and reads it; a made Thread that writes a module's state and reads it, its maker reading the old one; two instances of one method side by side.

## Open

- The order of chunks under T1's arena of the program (fifth).
- A program built over the kernel: one table of bases or two.
