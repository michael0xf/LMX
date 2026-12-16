# The census of lower_draft after the performance fix (16 December 2026, 07:15 to 07:23)

The same census as [census-1216-2a3ed814b.md](census-1216-2a3ed814b.md), run on tree `c4d6ec088` = main `4c5b3a0e0` plus ONE commit that changes no text the lowerer writes: the owner of a group the unit
already holds is found by its index (`LowerRef job_group_to_int owner`) and is no longer asked of Binding as the contract of the whole DATA of the group at every place a method names. Translation run
`20261216-070541-074c24acaf21` (296 s), natives 07:12:03 to 07:14:06, census native 07:15:19 to 07:22:53.

**Wall time of the census native: 454 s = 7.6 minutes** (1302 s on the tree without the fix, 524 s on the S6 tree, which lowered 995 methods against the 1283 of this one; peak working set 205 MiB). The census
table is IDENTICAL to that of `2a3ed814b` (1283 lowered, 589 refused, the same rules with the same counts); the outputs of `lower_run` (the printed C of the 46 cases and the refusals), `lower_case` and
`collision_assertions` are byte for byte those of the run of `2a3ed814b`; `lower` differs only in the number of the stale «owner packet failed» lines (55 against 59: the count varies from run to run).

How it was found: backtraces of the running native (gdb) at 06:49:20, 06:56:22 and 06:56:35 stood in the same chain, `place` → `job_group_to_int owner` → `walk_data_to_ref_data facts` →
`walk_level_word_occurrence_count`, for every place of a lexical group that a method names.

The rule table is that of the census after S7 and S8, see [census-1216-2a3ed814b.md](census-1216-2a3ed814b.md).
