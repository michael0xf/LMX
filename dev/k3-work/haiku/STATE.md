# haiku state note (22 December 2026, after the random source group)

Shared on main (mine): 182a57643 (parser_service, definition_collision_check, parser_stream); 5f63afbc8 (builder_pair); dfef8f097 (p0_right_tail); b910df996 (13 colon records); 68530b1cc (parser_random with the restored literals and the diagnostic block, red; colon_14_type_T); 6476a2b89 (colon_02_assign, colon_03_double_colon); 3365691e4 (this note); ba69d9024 (parser_parallel Reader version, RED: exit 4, fifth has it; and the p0_colon copy named as held); f791ebe56 (colon_e9_call, colon_e12_comma; source: group in parser_random, red).

Held in my folder, not on the kernel tree:
- tests/p0_colon.lm2: the Reader read of each sample and the Reader's print in the difference report; RED (exit 2). Records in the reader's own file for 18 of 36 samples. Missing: the declarations e6, e7, e8, e10, e11, e13, e14 (the {type value} print; e11 and e10 by the Reader's own form), and the operators e1, e2, 04, 09, 10, e4, e5 (write the grouped form by hand from the grammar's table, or take the oracle's grouped form when it exists, then compare), e3 withheld (the Reader alone does not settle `x :int a + b`). Lines 119-140 wait for the author's answer on portions.
- tests/parser_random.lm2: red, 174 blocks at d8c3f37eb. Class A, numerals, 29: the generator writes the old %g spelling, the Reader its own (LMX_semantics 199). B-H: operations (42 prefix @, 6 postfix @, 15 operators), structure counts 51, values 9, Structured 11, odd heads about 6: not classified (the oracle takes them; its loader needs the `source:` group).

Not started: the cut of P0 (77 methods of source_document.lm2, fields.lm2, parser.lm2, the ten records of layout.lm2; the group Document keeps the seven), after the compaction, from FILE-TO-COMPONENT-20261221.md.

Scratch: the trees and run folders of mine in the VM are removed; the trees of other agents (k3-root-canon, h31, h32) are not mine.

## P0 cut (WIP, from main 301a07c66)
- Step 0 done: 10 files of kernel-3 that main has deleted from the folder; kept tests/p0_colon.lm2 and tests/parser_parallel.lm2 (the first removal form was blocked by the safety check; the suggested rewrite with ${F:?} ran).
- Step 1 done: P0-CUT.md (script: ps10/p0cut_list.py in scratch): 87 leaves = 7 stay, 76 leave, 4 portions (parse_begin, parse_append, parse_continue, stream_wait_place); trace says 84 methods and 77 leaves, to reconcile.
- Next: step 2 (methods nobody calls, in groups of about ten, by fast_check with kernel_lines and reader_check).
- Step 2, group 1 (10 uncalled leaves: arena_source_count\parse_borrowed and nine more, the first ten of P0-CUT.md with 0 callers) prepared in scratch (hold/source_document_group1.lm2), NOT proven by fast_check (kernel_lines, reader_check), NOT shared. The next context runs that proof before any share; names such as else, advance, state_new still appear in the file and must be checked.
