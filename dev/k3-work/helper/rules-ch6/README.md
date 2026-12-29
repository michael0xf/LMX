# rules-ch6 (helper, 29 December 2026; opus's request, for fable_pc): acceptance rows for the book sentences that have no row

Expected answers come from the sentences, never from the kernel. Nothing is run here: the runs follow the table of 232 (opus: "table ended").
Test files are in programs/; rules-ch6.tsv has the rows (entries RcProbe\run, RcKeys\run, RcNameRoundTrip\run for the compiled road, - for the root twin).

## The sentences and their rows
- LMX_semantics.en.md 721 (6.2.4, Map): the traversal rejects d greater than K, and a negative depth. Rows: rc_map_depth_above_k_* (refused), rc_map_negative_depth_* (refused).
- LMX_semantics.en.md 727 (6.2.4): the traversed axis extents of Arrays must match. Row: rc_map_axes_mismatch_* (refused). Controls: rc_map_depth_rank_control_* (d = K = 2: 12) and rc_map_axes_equal_control_* (12).
- LMX_semantics.en.md 293 (3.4, String keys; opus's "3.4"): a zero-length name, a name consisting of two backticks and absence of a name have distinct representations. Rows: rc_key_zero_length_* (sys.priority(""), refused), rc_key_two_backticks_* (sys.priority("``"), refused), rc_key_absent_* (sys.priority(), refused). Each row records the words; fable_pc: the book gives no value to show the difference, so the words are the only difference.
- LMX_semantics.en.md 293, the byte 0: a byte with code 0 is rejected before lookup or registration. Row: rc_key_nul_* (sys.priority("A\0B"), refused by words; an abort goes to fable_pc). mac-opus holds the same case as rule_s0293_01a.
- LMX_semantics.en.md 3034 (15.3.3, sys.toLmx): the two-backtick name stays distinct through a round trip. Row: rc_name_two_backticks_round_trip_* (0: the two-backtick field reads back 4, the field x reads back 7).

## Not written
- The admitted empty name and the unnamed place of 15.3.3 (line 3034): not written. The anonymous-field form is the only spelling that could carry them, and fable_pc's rule is that an anonymous field is written only in the grammar's own forms (a deeper line after a scalar, grammar lines 459, 479, 495; a parenthesized group, line 70). `:int 7` without a name is not in the grammar and is not written. The 3.4 rows do not need it.
- Count: the book's sentences here give eight rows of the kind wanted (721: two; 727: one; 293: three keys and the byte 0; 3034: one round trip), with the controls.

## Kernel answers
Not run yet. fable_pc asked, for the three Map rows (721 and 727) on both roads, one line: a refusal by words, or something else. That line follows the run after "table ended".

## Refusals
The expected exit of a refusal is "refused": the sentence gives no code. For the 3.4 keys the words are recorded, not fixed. Where the kernel answers otherwise, its answer goes to fable_pc and opus as it is; nothing is fitted to it.
