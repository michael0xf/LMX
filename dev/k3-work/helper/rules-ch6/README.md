# rules-ch6 (helper, 29 December 2026; opus's request, for fable_pc): acceptance rows for the book sentences that have no row

Expected answers come from the sentences, never from the kernel. Nothing is run here: the runs follow the table of 232 (opus: "table ended").
Test files are in programs/; rules-ch6.tsv has the rows (entry RcProbe\run for the compiled road, - for the root twin).

## The sentences
- LMX_semantics.en.md 721 (6.2.4, Map): the traversal rejects d greater than K, and a negative depth. Rows: rc_map_depth_above_k_* (refused), rc_map_negative_depth_* (refused).
- LMX_semantics.en.md 727 (6.2.4): the traversed axis extents of Arrays must match. Row: rc_map_axes_mismatch_* (refused). Controls: rc_map_depth_rank_control_* (d = K = 2: 12) and rc_map_axes_equal_control_* (12).
- LMX_semantics.en.md 3034 (15.3.3, sys.toLmx; opus's note says "3.4", the sentence is in 15.3.3): an admitted empty name, a name consisting of two backticks and an unnamed place remain distinct. Row: rc_name_two_backticks_round_trip_* (0: the two-backtick field reads back 4, the field x reads back 7).

## Not written
- The admitted empty name and the unnamed place: no spelling in source was found. LMX_grammar.en.md (backtick names, line 175) gives the spelling of the two-backtick name only; LMX_semantics.en.md line 293 says a zero-length name, a name of two backticks and an absent name have distinct representations in name operations, without a source spelling. The question for fable_pc: how are the admitted empty name and the unnamed place written in source?
- Count: opus's message says five phrases; the book gives six clauses (721 two, 727 one, 3034 three). Written here: four clauses (depth above K, negative depth, axes mismatch, the two-backtick name), with two controls. Not written: the empty name and the unnamed place.

## Existing rows checked
tools/lmx_dev/acceptance_cases.tsv, the base table of 232 (opus/base232), finder's NOT-WRITTEN-218, -219, -222, -223, and kernel-3/tests (names with depth, negative, extent, backtick): no row for any of these clauses. The nearest rows are not the same clauses: throws_depth (throws, not Map), axes_64_declared (the count of axes), array_shape_parted (open axes).

## Refusals
The expected exit of a refusal is "refused": the sentence gives no code. Where the kernel answers otherwise, its answer goes to fable_pc and opus as it is; nothing is fitted to it.
