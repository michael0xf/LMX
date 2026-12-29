# T2: what reading its own unit back costs the translator (sonnet, 29 December; decided with opus)

The translator's walk writes two texts, `declarations` and `methods` (LMX), which are read back into a graph; that graph is the input of `L1Unit\write`, `NativeThunks` and
the unit's checks (`kernel/translator.lm2`, `arena_made_declarations_methods_to_ref_lmx`). So the reading is needed as the walk is now. Measured on the builder's version over 232D
(S1 with fifth's slice; `probe.py` prints the time, sizes and arena growth of each reading; callgrind for the instructions):

| translation | the reading back | the whole translation |
| --- | --- | --- |
| a program of seven lines | 336 M instructions, 128 ms, arena +1.28 MB | 6.58 G instructions (the run 20.7 G), 2.6 s, arena +23.8 MB |
| the kernel | 6.1 s (methods: 7.7 MB of text), arena +51 MB | 201 s, arena +124.6 MB |

Time 3 to 5 %; arena 41 % of the growth of the kernel's translation, and nearly all the records left dead in the graph (18 895 name rows after the seven lines; about 92 % from
the reading back and its settle). Decided: the reading stays and moves into the translator's `work` arena, given back whole (T2). Judges: the program's graph and its table
of names hold no record of the reading back after a translation; the C is byte-equal; helper's quarantine over `work` given back.

**Two working pieces of the walk** (opus, from mac-finder's list): `arena\spelled_names` (`unit.lm2`, `walk_text.lm2`: the names of the records a selected Structure's unit
spells, pairs that grow by a new piece) and `arena\aimed_left` (`unit.lm2`: a chain of pieces of two cells). Nothing reads either after the translation: every reader is inside
`Unit\arena_entries_declarations_methods_errors_to_int\write` (`unit.lm2`, `unit_declarations.lm2`, `walk_text.lm2`), and `walk_text` does nothing while `spelled_names` is 0.
They go to `work` with the walk's other scratch (the 178 rows of mac-sonnet's table marked "work: a spelling or a record of the walk", not yet anyone's); both fields are zeroed
when it is given back.

**Group 1 (the reading back in `work`, mac-sonnet's probe over S1 with T1, 232K) is not to be laid.** Generations are equal, the kernel's translation is the same and helper's
quarantine is clean, yet the same seven-line program translates into another C: 488 native thunks more (6,85 MB against 6,19 MB, none in any build without the move), 323 s
against 8,8 s, the peak 382 to 419 MB against 120 to 160 MB, `work` 141 MB with 1,6 million owner entries (`judge/release_sizes.py`). Not a walk of chunks.
**Cause, found the same day:** the walk notes the free definitions in `arena\free_names` of the translation's arena (`unit.lm2`), and `L1Unit` printed from `work`, where the field
is empty (`l1_emit_fn.lm2`): no definition was marked `free` (0 of 3912 in the tool's own C against 2449), so a program could take no method as stored and the whole kernel was
translated anew. Mended in mac-sonnet's probe (6932156ac, `work\free_names := arena\free_names`); generations and the judges of it wait for the end of the 232 table. Any field of the
arena that the walk fills and a later step reads is the same trap when the step moves to `work`. A judge of the small translation (instructions, peak, the C byte for byte) is ordered
by opus (helper's `tools/lmx_dev/translate_cost.sh` in the helper's folder).

**Later road, not now** (opus, 29 December): the walk builds the graph instead of writing the two texts: saves the 3 to 5 % and the texts themselves. A change of the walk's
whole output.
