# Haiku state page: where things stand and what comes next (25 December 2026)

Read this first when continuing. Everything measured is in the files named; nothing here is a claim without its file.

## Done (on main; share bf2b0e05d and later)

- Count over 203, all 714 rows, 20 s (/tmp/k3-haiku-count-203all, classified-203all.tsv): right 339 (338 value same + skip_read as the abort class);
  different 17 (14 c_call_* = second count's place; interpreter_context = unknown callers; interpreter_standing; post_timeout = turn loop).
- Count over 204, all 730 rows, 20 s (/tmp/k3-haiku-count-204, classified-204.tsv): value same 396, note 245, refused by the build 29, different 18,
  hang 15 (300-s round still running in the background, one lane), not run 19, ended 5, not a value row 2, crash 1 (skip_read = abort, right).
  Different by name: post_timeout 3/0, owner_lent 4/0, interpreter_standing 2/0, interpreter_context 14/0, 14 c_call_* 1/0.
- Families (116 rows, /tmp/fam-union.txt): base 204 116 of 116 PASS; trial without the row «address → int» (its b/3) 114 of 116:
  cast_places (refused 11), conversions (FAIL 32, conversion_table.lm2:81).
- Windows rows of 204 on this machine: 7 of 7 PASS (copy_merge_frame, real_places, sys_priority, index_paths, bigint_signs, to_lmx_fresh, ai_message);
  real_suffix_refused: tool refusal 11, as expected.
- bigint_signs: `deep :longlong` (tests/bigint_signs.lm2 in dev/k3-work/haiku/lmx-dev/kernel-3/tests/), on main de1b425c5 (BASE bb7bdfc9e).
- Pair of facts for the explicit cast: dev/k3-work/haiku/cast-pair-25dec.md (with the row: implicit works, explicit does not compile; without: neither).
- shared-ref (dev/k3-work/haiku/shared-ref/): tests 1 and 5 pass; test 2 gives no text (forward pointer, the Writer's); test 3 expects the Writer's
  form `SharedRef3Parent: SharedRef3Child(` (coder's ruling).

## Next, in order (opus, 25 December; no hurry)

1. THE CAST (mine). OPUS'S PLACE (25 Dec, authoritative): walk.lm2 on main, NOT l1_emit_expr: the TYPE is told at `converted:` (about line 11230:
   `made` = TYPE of the cast, `at\type` = TYPE of the operand); the text is written at about lines 17388–17430, `if: Walk\lmx_text_to_int\among(name "cast") != 0`,
   which writes `(cast: (T) expression)`. Wanted: operand TYPE an address and T an integer TYPE not of the pointer's width -> `(cast: (int) (cast: (size_t) p))`;
   size_t, ssize_t, uintptr_t, intptr_t need none; long gets it. One rule by the TYPE's record ("integer"), no name list. Then compare the kernel's C, cases, equal generations.
   (Older note, superseded:) WHERE (found 25 Dec): the contract of `cast:` is written in lmx-dev/kernel-3/kernel/l1_emit_expr.lm2 (comment near line 9,
   "the value of a cast is the second actual, by the contract cast: (T) value"); the walk's own casts (walk.lm2 lines 26–186) are NOT the printing of a
   user cast. The branch that writes `(T)` for a user cast is still to be found in l1_emit_expr.lm2 / l1_emit_decl.lm2 (grep the writer of the
   cast's C type). Explicit `(cast: (int) p)` of an address to an integer TYPE of another width prints C that TinyCC refuses
   ("cast between pointer and integer of different size"). Fix: print `(T)(size_t)p` (the unsigned integer of the pointer's width), by TYPE,
   one rule for every integer TYPE: int, uchar, ushort, long (32 bits on Windows, 64 on Linux), ulonglong, size_t. The other direction (a number
   into an address) stays as it is. Printing of `cast:` in lmx-dev/kernel-3/kernel/walk.lm2 (the cast branch; find it by the word "cast" in the
   printing code). Base 10c3b39fc. Equal generations (b/2, b/3) of the changed kernel; the C of the kernel must not change byte for byte
   (if it has such a cast it could not have been built). Cases: the probe /tmp/k3-haiku-trialprobe/lmx-dev/kernel-3/tests/cast_probe.lm2
   (entry CastProbe\run, exit 0) extended per type; then the run without the row (the trial tree /tmp/k3-coder-helper-trial/tree).
2. owner_lent 4 (on 204, expected 0): the program returns 4 when `length(answer\errors) = 0U || answer\l1 != 0`
   (lmx-dev/kernel-3/tests/owner_lent.lm2, return at line 32). Smallest text that shows it -> mac-opus.
3. The 300-second tail of the 204 hang rows (15 left at the last classify; a background job writes table-I.md in /tmp/k3-haiku-count-204/full/tables).
   Reclassify with classify_expected.py (--table /tmp/k3-haiku-tree-204/tools/lmx_dev/acceptance_cases.tsv --rows .../full/tables --out ...).
4. The trial without size_t (lines 224–225 of conversion_table.lm2), on its own copy and its own generation b/3. Not started.
5. The second count over 204: mac-opus's own_count.py (dev/k3-work/texts/own-count/own_count.py) with the 204 tool and the 204 tests folder; rows
   whose table note names packages (`packages:`) are judged ONLY by the second count (mac-opus). The first count's 14 c_call_* and interpreter_context
   also go there. type_of_value: right by the second count (mac-opus, 25 December).

## Known open items

- The count tree of 203 and 204 now links the repo's tests/ (the first count of 203 did not have it: parser_set, lexer, atoms_in_graph ran without it).
- interpreter_context (14) is mac-opus's, class apart (unknown callers).
- Second count over 203: blocked by the tool's walk on the immutable group of 203 (`real` type word of 204); a second count is made over 204 only.

## Scratch paths (WSL, not in git)

- counts: /tmp/k3-haiku-count-203all, /tmp/k3-haiku-count-204 (each: population.tsv, full/tables, classified-*.tsv, gen, wrapper)
- trees: /tmp/k3-haiku-tree-203c, /tmp/k3-haiku-tree-204 (tests linked), /tmp/k3-haiku-trialprobe (helper's trial copy + cast_probe)
- families: /tmp/k3-coder-fam204-haiku (base), /tmp/k3-coder-trial-fam-haiku (trial)
- Windows: scratch win204-results.tsv, win203-results.tsv; coord-log in scratch bisect/coord-log.md
