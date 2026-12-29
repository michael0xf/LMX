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

**Later road, not now** (opus, 29 December): the walk builds the graph instead of writing the two texts: saves the 3 to 5 % and the texts themselves. A change of the walk's
whole output.
