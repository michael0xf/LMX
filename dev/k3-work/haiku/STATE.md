# haiku state note (22 December 2026, after the random source group)

## 23 December 2026, pause for the move (state for the next session)

Opus asked for READY with the hash, then GO ON. Nothing of mine runs; no WSL process of mine is alive.

Shared on main (mine, today): 8d07dd348 (arithmetic rule instead of the 76 rows of the conversion table; generations equal; child, conversion_rule, conversions PASS on the rule root; arena memory at start 69961 -> 63225 bytes); c617237ad (matrix over all ordered pairs, 1200 cells, 0 differs, control catches a wrong cell; places on 06613c4ca; the refusals of 36 acceptance rows with refused:15). The hash of the latest share is in the READY line.

Done today:
- Matrix over all pairs on the rule tool: family/conversions/table/matrix/out-rule-tool (summary.tsv and every full output); control in out-control (differs=1).
- On the shared tool 06613c4ca the matrix is refused («no route»), as expected: the rule is not in the common tree yet.
- Places on 06613c4ca: family/conversions/results/places-06613c4ca (19 ok; 4 wrong: PArrInPos, PArrInName, PArrInFrame, PArrResult; 27 refused by name).
- Refusals of the 36 acceptance rows with refused:15 on 06613c4ca: family/conversions/table/refusals-06613c4ca.tsv and refusals/<case>.txt (the translator's own words per row).
- NUMBERS-A (for mac-numbers): 16 compiles (decContext, decQuad, decNumber, decimal128; Linux TinyCC 0.9.27 and the win32 cross TinyCC; plain and -Wall), all exit 0, no messages. Sent; delivery not confirmed by the bridge.
- Memory red (tests/memory.lm2 exit 139): reproduced on the rule tool (run /tmp/k3-family/mem-rule-141153: lmx, lmx.c, lmx.lmx, run.err). An instrumented copy (trace at each function head) did not fail: it was stopped by the 300 s timeout at 3.9 GB of trace, mostly text parsing. My earlier reading of a loop was wrong; the trace does not show the place.

Found by reading (Opus): width_rank (int) is a bare number among the cells of a TYPE record; every cell of such a record is a pointer for the ownership walk (ownership.lm2:245-263), so 64 or 128 is taken as an address: 139 in memory and in the other arena-opening cases; join_index: exit 6.

Not done (the mend, after GO ON; about 40 minutes with the checks):
- (1) layout.lm2: width_rank :@int, as bytes :@size_t beside it.
- (2) types.lm2 fill (the maker around line 579 of 06613c4ca) and the maker around line 233: fields\width_rank set to a cell that holds 0; check frame_types.lm2:44 (a record made by Records...create).
- (3) spelled_numeric\mark: write the int into an arena cell (Records\arena_description_source\write with an int type) only where the rank is not 0.
- (4) arithmetic_rank: 0 where the pointer is 0 (or the cell holds 0), else the cell's int.
- Check who copies a TYPE record field by field: ownership.lm2:241-310, graph_transfer.lm2:230-242.
- Then join_index first; generations; cases memory, refused_test_no_input, refused_test_of_requirement, test_of_requirement, child, conversions, conversion_rule, collect*, retention*, physical, pair. Then share and send the hash to Opus.
- Opus's list «not written yet»: table dev/k3-work/haiku/NOT-WRITTEN-YET-20261223.md. Inputs: refusals-06613c4ca.tsv (36 rows); finder's note(state) list dev/k3-work/finder/NOTE-STATE-LIST.md (289 calls: walk 278, unit 11, unit_declarations 0); EXAMPLES-LM2-LIST.md (129 .lm2: kernel-3 15, programs 114). The reading of the book's sentence is mine.

WSL runs kept (VM, /tmp): /tmp/k3-family/mem-rule-141153 (the 139 product); /tmp/k3-coder-fast-haiku-rule3-135555 (generations of the rule tool, b/3 = the matrix tool, FAST-DONE, acceptance 3 of 3); /tmp/k3-root-haiku-rule2-134756 (main 06613c4ca plus my rule files); /tmp/k3-root-haiku-main-140258 (main 06613c4ca).
Removed today: the run folders rp-, rr-, mx-, mem-base/new, and the 3.9 GB trace folder.
Older roots /tmp/k3-root-haiku-* (about 40, from 22 December and earlier) remain; each comes from git archive and can be removed on request.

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

## Form gate findings (task from Opus, 22 December; main 452710f81)
- Gate run: exit 1; findings in tests.txt (scratch: formgate/tests.txt). 12 files to mend, parser_random is helper's.
- graph_dump: place encoded (:[4]char, a 4-byte UTF-8 buffer; decide: counted form or keep and name it).
- graph_part: way (65 size_t entries allocated, 64 passed to select; mend by the count of parts).
- kernel_lines_check: table, texts, stats (fixed-size tables).
- losses_return_local_array: buf, pending (may hold the form on purpose: name to Opus and coder, do not edit).
- pair: census (table), depth (bounded level).
- places: f (row 1). printer: census. running: state_a, state_b (tables).
- squares: grid, literal. terra_arena_page_index: pages (keys, chunks). walk_check: stats, forms, counts.
- Done so far: none edited.
- graph_part way: GraphPart\arena_numbers_starts_lengths_count (kernel/graph_part.lm2:11) takes deepest; the test allocates 65 and passes 64. Counted form = the depth of the test's graph, computed from it (not yet done).
- pair census: 128 ints, fixed layout (test lines 40-41: four counts from 23, 32 places from 32, 16 from 96). Not 'never assigned': the layout uses all of it. Mend needs the layout written as a count; not done; name to Opus and coder.
- kernel_lines_check table(96 size_t), texts(48 char pointers), stats(20 size_t): stats are named counters printed by name (lines 51-60), a fixed layout, not an open table. Question to Opus: is a fixed set of named counters the forbidden form; not mended yet.
- places f (line 219, f :[2][3]int): HELD ON PURPOSE by the test (length 6 of the complete fixed TYPE against d :[]int length 0, lines 218-220). Not edited; to Opus and coder with that reason.
- running state_a, state_b (80 size_t each, filled at fixed offsets 0 and 16 for three captured arenas, lines 471-484): same class as pair census (fixed layout); not mended; for Opus's ruling.
- losses_return_local_array buf :[8]char (line 10): HELD ON PURPOSE (header lines 3-4: a local with its own extent whose element address is returned). Not edited; named to Opus and coder.

## Form gate rulings (Opus, 22 December; CORE 0.1 row 7: sizes come from counts)
- Fixed named counters (kernel_lines_check stats; pair census 0-31): a Structure with named fields (stats\equal ...), declared in DATA with size_t:, passed by address. No assertion changes.
- pair census from 32 and from 96: growing tables (a small table of pairs that doubles, one method for both).
- kernel_lines_check table (96) and texts (48): counted before (lines or cells), else grown.
- graph_part way: count the depth of the test's own graph (one walk, as kernel/tool.lm2 counts longest), pass that.
- Stay (tests about the form): places :219 f :[2][3]int; losses_return_local_array buf :[8]char; squares literal :[4]char and grid :[2][3]int (line 5: the extent of a literal is the subject); the same for any test about the form.
- Still to do: walk_check (stats, forms, counts), terra_arena_page_index (pages: keys, chunks), printer census, graph_dump encoded (4-byte buffer, decide), pair depth (bounded level).
- Share when the cases pass; proof with fast_check on those cases only.
- graph_part way: counted from the longest place, PASS, shared (WIP). Opus's revised rulings: named counters (kernel_lines_check stats, pair census 0-31, running state_a/state_b) are NOT rewritten: false findings, to coder. Ceilings to mend: pair census from 32 and 96 (grow), kernel_lines_check table (96) and texts (48) (counted or grown).

## Form gate: per-finding plan (22 December, after graph_part cc7d6ac0a)
- graph_dump encoded [4]char: UTF-8 code point is at most 4 bytes (a fixed property of the encoding): FALSE finding, to coder; not edited.
- running state_a/state_b, kernel_lines_check stats, walk_check stats: named counters = fixed place per named thing: FALSE, to coder; not edited.
- pair census 0-31 counts: FALSE. pair census from 32 (codes of Reader refusals) and from 96 (codes of written-text refusals): ceiling; the last place holds the others (lines 1276-1278): GROW, one method for both (builder.lm2:35-43 doubling idiom). Needs a record with slots/used/room (not yet done).
- kernel_lines_check table (96)/texts (48): ceiling; refusals beyond 48 are DROPPED (line 262-264). GROW via a record (admission walk idiom: walk\grown). Not yet done.
- walk_check forms (32) / counts (32): distinct forms, filled up to stats[15], no growth. GROW via a record. Not yet done.
- printer census (104): check (likely as pair census).
- terra_arena_page_index pages keys/chunks (16, mask 15, probe up to 128): the size IS the subject of the test (hash mask, distance). QUESTION to Opus.
- pair depth (line 799, 814: depth >= 2): the two-level layout of the TYPE description (spec, line 801). QUESTION to Opus: display depth, not storage.
- squares literal :[4]char, grid :[2][3]int: tests about the form (line 5): STAY (as Opus ruled for places and losses).
- p0_right_tail pending: check (gate list put it there by file header offset).

## Form gate state (22 December, after walk_check c7303a639)
- Shared: graph_part cc7d6ac0a; kernel_lines_check 0e940dd63 (proof on 4a6f34: PASS); walk_check c7303a639 (proof on 4a6f34: PASS).
- False or held, named to coder (not edited): graph_dump encoded; running state_a/state_b; kernel_lines stats; walk_check stats; terra pages keys/chunks; pair depth 814; places f; losses buf; squares literal and grid.
- pair census: rewritten (CensusTable record with counts and two PairTable records, growing; one method for both), held in scratch hold/pair_census_record_unproven.lm2, NOT shared: pair.lm2 has no acceptance case (fast_check cannot prove it). Printer calls Pair's kind method with its own census (census code 8U 32U; census code 72U 16U): one share with pair.
- printer census: not started (blocked on Opus's answer: which case proves pair; may printer use the same record).
- parser_random: helper's; p0_right_tail: skipped (Opus: it leaves with coder's cut).
