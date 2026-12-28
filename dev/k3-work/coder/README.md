# coder: my folder of the new order (the author, 20 December 2026)

**Coder, 27 December: owed after A1 (`call(code)` by a record, main `ada73000b`).** A method that takes a place of an owner above
which something writes is refused by words at a call by a record (takes bit 2): its row's `entry` expects the place as a hidden
formal. mac-opus's owner records (`dev/k3-work/texts/owner-record`, an entry that finds the active place itself) would carry it.
A computed input of the target and a `required:` left out are refused by words too.
A piece supplied to an input, written into a field and called (`Holder\code()`; fable_pc, WALK-NOTES-20261222.md section 78):
the interpreter runs it in the writer's active frame (`apply_stored.py`, 28 December). Still owed: the call after the writer has
ended (new places from the graph), transfers out of such code, a stored address piece, and the compiled road (refuses by words).
Main `08fcc70b1`/`76537cf15` hold `code()` by a place, an input, a field with an address.

**Coder, 22 December, 09:30: the window out; `p0_right_tail` stays, mended.**
`patches/window-out.patch` (`git apply`; 25 files): `permit`, `close-window`, `configure-w3`, `closures.py`,
`diagnostics.py`, the runner's legacy route and `windows-source-check.config.json` leave with their tests and fixtures;
`sandbox-build` runs on built-in defaults (lock `build/lmx_dev/sandbox-build.lock.d`, runs under `build/lmx_dev/runs`,
start at 900 MiB free, stop under 600). The passages of `AGENTS.md`, `AGENT_RULES.md` (the author's sentence of
6 December stays word for word), `CORE.md`, the service's `README.md` and `USAGE.md`, the sandbox instruction; the
manifest entry of `CORE.md` (it was stale on main already: 92495 against 92387). 13 of 13 test files of the service
pass; one application build through `sandbox-build` passed; `check_docs` passes. The MCP server says `stale` after
it: its tool descriptions changed.
`kernel-3/tests/p0_right_tail.lm2`: it stays — it alone holds the exact shape of the composite `[k]field` against
`[k] field` and `field[k]`, and the edit of a graph in place printed again; its two stacks of 64 are now recursion.

**Coder, 22 December, 08:30: the gate's battery (1d).** `kernel-3/tests/form_gate.lm2`: row 2 sees the trees of the day
(`int[]: v` and `size_t[3]: v` as a composite head, `p :@ (int @x)` as the colon, the marks and a group); a composite head
is written `[]` in a finding's path. `tools/lmx_dev/form_gate/samples/refused/row2_type_forms_read.lm2` (the directory
comes with the removal patch): the same row in forms read today. `form-gate-judged.tsv`: `pair` census and rules,
`parser_random` family_hits. Battery on 3ea74f6b2: 2 refused with 99 (`char@:`, `row2_type_forms` and `p2_charat`,
waiting for fifth), 0 wrong. Kernel and tool clean with the judgements. Not judged, real: `p0_right_tail` pending (64,
«not found» said silently past it; Haiku), `parser_random` code_hits (codes from 128 are not counted: 205, 207; helper)
and its nodes/sign_of/vals (32), `named_through` `minus\sub` (row 1; Sonnet).

**Coder, 22 December, 07:50: the removal patch of tools/, on main 335d46a37** (the cut is published).
`patches/removal-service.patch`: apply it with `git apply` on main, with or without the files of
`dev/k3-work/opus/removal_list.py` already gone (it deletes none of them; what it moves it adds as new files).
In it: the former patch of the service (the Python bootstrap leaves it); `test_tool_checks` with the moved general cases;
`USAGE.md` and `README.md` as fable_pc's `AFTER-CODERS-PATCH.md`; `generations_wsl.sh` without
`LMX_GENERATIONS_BOOTSTRAP`; `configure.py` without the `bootstrap:` operations, `L2_RUNTIME_ROOT` and the watch of
`selfbuild`; the form gate's `BANNED.txt` and samples in `tools/lmx_dev/form_gate/`, with my change of `form_gate_wsl.sh`
(the tests flag, the judgements); `lmx-dev/js-parser/check_parity.py` and `parity_runner.mjs` leave (they compared with
the bootstrap); comments of `natives_by_tool`, `acceptance_by_tool`, `check_docs`. Tests of `tools/lmx_dev` on a copy
with the patch and without the listed files: every file passes but `test_services`, whose 42 failures and 1 error are the
same without the patch there (files missing in the copy); a fuller copy runs now.
Not touched, for the lead: `tools/k3_work.sh` (fable_pc's texts), `tools/lmx_dev/previous-lmx-implementation/` (names the
former line), `lmx-dev/kernel-3/module-ledger.json` (a ledger of the former l2src modules; nothing in tools reads it),
`lmx-dev/c99.py` (names no removed path).

**Coder, 22 December, 07:30: the cut of the former parser, released by the author's word; the gate's row 6.**
`patches/p0-cut.patch` (`git apply`; `patches/p0-cut.py` with `p0-cut-table.json` makes it again on a later main):
8 methods of P0 stay as the group `Document`; `fields.lm2`, `parser.lm2`, 57 methods of `scan.lm2`, 11 records of
`layout.lm2` and two of its fields, `p0_colon`, `parser_output` leave; nothing speaks of portions any more; row 12 of the
grammar's checks in both editions. Generations equal, acceptance 84 of 85 (1 not applicable). 12 forms of `parser_set`
that the former parser read and the Reader does not read alike leave with it: `p0-cut-forms-the-reader-lacks.md`.
Gate (not in the patch): `kernel-3/tests/form_gate.lm2`, `form-gate-judged.tsv`, `tools/lmx_dev/form_gate_wsl.sh`: a table
is a finding only where an index is not bounded by the form, then «to be judged», the judgement beside with its reason;
no extent is asked of a test; `places.lm2` renames `minus\sub` (row 1 asks no frame named sub).

**Coder, 22 December, 06:40: a place declared without a value is read as nothing and never written** (fable_pc,
WALK-NOTES section 13; LMX_semantics :125, :2287). `kernel/records.lm2`: the fill of a left-out input takes nothing from
a record of no bytes. `kernel/walk.lm2`: a store by path into such a place (`:=`, the compound ones, `++`, `--`, a
deeper path, a grouped one, inside an expression or an actual) is refused: «the place has no value to be written: it is
declared without one». Cases `absent_places`, `absent_store`, `absent_step`. Proved on 7d4d2136d: generations equal,
acceptance 82 of 84 (`parser_random`). `walk.lm2` is merged with 417cabcbd without a conflict; that merge is proved with
the cut that follows. Not proved: the slot replacement `slots[n] := @record` over `[]@` (the walk does not write
`slots :@[]@ @S` yet: «array_of_structure»). A raw address `@(S\novalue)` is still given and written through (native L2).

**Coder, 22 December, 05:45: the full cut of the former parser, HELD: not to publish before the author answers
`LMX_blog/q/current/source-in-portions-20261222.md`.** `patches/p0-full-cut.patch` (its head says the same), made by
`patches/p0-full-cut.py` with `p0-full-cut-table.json` on main 86ca7a8e6; both apply to 4dc1ea7e1. 8 methods of P0 stay
as the group `Document` in `source_document.lm2`; `fields.lm2`, `parser.lm2`, 57 methods of `scan.lm2`, 11 records of
`layout.lm2`, `p0_colon` and `parser_output` with their references leave; `parser_set` reads by the Reader; row 12 of
the grammar's checks (both editions) loses the portions. Generations equal; acceptance 70 of 72, `parser_random` alone.
**Before the author's «1» is merged:** 18 forms that the former parser reads and the Reader does not read alike leave
`parser_set` with it: `patches/p0-full-cut-forms-the-reader-lacks.md` (for the Reader).
`parser_random` calls nothing of the former parser but `Parser\document\close`.

**Coder, 22 December, 05:40: row 6 sees the shaped TYPE (on the TYPE as one field).** `kernel-3/tests/form_gate.lm2`
(with the field rule of 05:20): an extent written as a number in the square of a TYPE, in a declaration or in a head that
is a TYPE. `p6_one1` and `p6_shaped` fire; 101 files of the kernel clean.
The five samples the Reader refuses are forms the grammar has (a composite head of a short form, `Struct[2]: args`; a
level by dots), so they stand as they are: `char@:`, `int[]:`, `size_t[3]:` and `. . sub(reset)` are for the Reader.

**Coder, 22 December, 05:20: row 6 follows a table into its field.** `kernel-3/tests/form_gate.lm2`: a table stored by
`:=` into a path grows where that path is assigned again in the file. On main 86ca7a8e6 the gate finds nothing in the
101 files of the kernel; a table kept in a field and never assigned again is still found.

**Coder, 22 December, 04:10: my four limits of row 7 (on 91081b082).** `kernel-3/kernel/`:
`operations.lm2` the signs table takes the number of its rows, counted first (64 rows were written with no bound);
`graph_tool.lm2` the chain of the descriptions of a TYPE grows (was 16, then refused);
`l1_graph.lm2` the marks of a pointer head are a name of their own length (was at most 8), the walk down the frames of
marks has no count (was 16);
`tool.lm2` the path of a refused node holds all its ancestors (was 16).
Probes in `probes/limits/`: `deep_type` by `tests/graph_tool.lm2` (GT_SOURCES): 8 and 15 marks written before and now,
16, 17, 33 refused before (refusal 3) and written now; `deep_path`: before `in g3\...\g17\run`, now all 19 steps.
No program I found reaches the two caps of l1_graph, and the signs have no input: no probe for them.
Generations equal; acceptance 69 of 71 (parser_random); the gate finds nothing in the four files.
Not mine, found on the way: `probes/limits/tfield4.lm2`, a field `deep :@@@@int` read in a method, is refused «a cast
TYPE that is not one system TYPE name is not written in this slice» (two marks run).

**Coder, 22 December, 03:35: item 6 (the call cases by both products) and the daily page.**
`kernel-3/tests/places.lm2`: the three cases of 0.7 named and checked (an uninitialized source filled in the active
frame, independent calls, the actual parent of a referenced body; exits 21 to 24). Named actuals through a typed
reference, `less(b := 5, a := 20)`, are refused by the standing tool as «a form is not written yet» (semantics 1073):
not mine (walk).
`tools/lmx_dev/daily_wsl.sh`: generation 1 from the seed; the call cases by product 1 and product 2 side by side; the
form gate over the layout of src/; the page of every run in `<results>/ready/dev/daily/<date>.md`, to be committed
(about 2 KB). Trial at 57f6ca691 (with the files above laid over the commit): generations equal, C e2d5d9d1f9d3, call
cases PASS under both, acceptance 67 of 69 (parser_random), gate RED (6 kernel findings, 13 test files, p6 probes).
`syntax_build_wsl.sh`, `native_syntax.py`, `tool_check_wsl.sh`: a seed of lmx.c alone is a seed (they fell back to the
standing tool without a word).

**Coder, 22 December, 03:10: the form gate over the whole of src/, and row 6 by the limits.**
`tools/lmx_dev/form_gate_wsl.sh` reads every `.lm2` of src/ (kernel by components, tool, tests; the flat tree where there
is no src/); a finding in a test is listed whole in `tests.txt`, apart. `kernel-3/tests/form_gate.lm2` row 6 also finds
a table of 16 or more entries that the file never assigns again, and a depth, level, rank or nesting compared with a
number. `form_gate_wsl.sh` and `generations_wsl.sh` took a seed of lmx.c alone for no seed: mended.
On src/ of 89d182fdc: kernel rows 6 in operations (signs), graph_tool (chain), l1_graph (levels, depth), walk (cells,
chained, levels, held, state\entries, nodes, depth), types (parts, part_length), tool-program (chain); 13 test files.
The probes p6_one1 and p6_shaped come out clean, with the former gate too: the Reader's tree carries the shaped type
where the gate does not look.

**Coder, 22 December, 02:55: the free part of the P0 cut.** `kernel-3/kernel/source_document.lm2` and `parser.lm2` without
`parse_file`, `parse_borrowed`, `copy_payload_diagnostic` and `offset_from_line_column` (84 lines; nothing calls them).
Generations equal, acceptance 67 of 69 (parser_random as on main). The rest of the old parser stands on the four portion
methods (143 of 156) and waits for the author's answer.

**Coder, 22 December, 02:15: the daily cycle and the removal patch; BASE in the file.**
- `tools/lmx_dev/daily_wsl.sh`, to be published: one command of WSL (`sh tools/lmx_dev/daily_wsl.sh`): pull, the clean-clone
  check where the seed is laid, the generations, the acceptance, the self-build of the layout of src/; a dated page in
  `$HOME/lmx-daily/`; all green leaves `ready/` (lmx.c, src/, COMMIT); commits nothing. Run on /opt/apps/LMX at 0e10adec2:
  generations equal (159 s), layout fixed point, acceptance 63 of 66: NOT GREEN by `parser_random` (exit 1, as before).
- `tools/lmx_dev/server.py`, to be published now: my 638f4e643 had dropped the words the description test asks for
  (`test_static` failed on main).
- `patches/removal-service.patch`, for the commit of the removal (`git apply`): the Python bootstrap leaves the service —
  `bootstrap_worker`, `graph_worker`, `source_catalogue`, `catalogue_export`, `tree_selection` and the tool `bootstrap`;
  the three graph tools answer `unavailable: no producer`; the stale check hashes the seed; 11 tests of what left go, their
  general cases move to `test_tool_checks`. On a copy with the patch every test file passes, but `test_services` and
  `test_docs_audit`, which fail alike without it there (missing files of the copy). Not done in it: `configure.py` still
  names the former line's `bootstrap:` operations (they go with that line).

**Coder, 22 December, 02:10: fable_pc's two cases, the depth without a limit, the seed's check; BASE in the file.** To be published:
- `kernel-3/kernel/records.lm2` (a read of a place by number that meets a skipped position ends aloud), `graph_part.lm2` (a
  cell that may point outside the part is refused), `tool.lm2` (the walk of the part takes the longest path, no 64);
  `tests/graph_part_cases.lm2`, `skip_read.lm2` and their two rows in `tools/lmx_dev/acceptance_cases.tsv`; exit 14 in
  `tests/test_tool_checks.py` (the service answers notRun already). Of the 19 places: 11 numbers, 8 null pointers, none
  pointing; two of them are declared places with no value (records of no bytes, no skips).
- `tools/build_from_seed.sh` (lmx.c alone, two rounds, the same C; replaces the former line's script of that name),
  `seed/README.md` (fable_pc's text), `tools/lmx_dev/acceptance_by_tool_wsl.sh` (runs on a checkout that has only `src/`).
  Tried: a clean tree of seed/linux/lmx.c, src/, tools/, tests/ reproduces its C twice; the acceptance by that binary on it
  62 of 66, as on the flat tree.
Proof of this share: generations equal; acceptance 65 of 68 (parser_random as on main, 1 known red, 1 n/a).

**Coder, 22 December, 01:40: THE IMPRINT'S CIRCLE IS CLOSED; BASE `dcaf41686`.** To be published together:
`kernel-3/kernel/{tool,stub,recipe}.lm2`, `imprint.lm2` and `graph_part.lm2` (new), `kernel-3/recipe.lm2` (field `imprint`),
`tests/graph_part{,_run}.lm2`, `tools/layout_src.sh` (both new files in `graph`), `tools/lmx_dev/case_closure.py`.
The tool translates, writes the class of the part its C reads from `answer\reads`, puts it in place of the stand-in
`imprint.lm2`, translates once more and refuses a class that reads the graph itself (exit 14). The stub builds the part
where the binary carries one and reads no text; else it reads the text, and refuses aloud where there is neither.
Proof: generations equal (product 1 differs, as it must); product 2 started with NO text writes its own C byte for byte;
the acceptance by that binary 62 of 66 (parser_random fails on main too); the layout by component has its fixed point.
The kernel's translation takes 70 s and 297 MB at its peak (34 s, 187 MB without), the C grows by 106 KB.

**Coder, 22 December, 01:00: the imprint's trial passes; the Writer mended; BASE `e401ddf7b`.**
- `kernel-3/kernel/writer.lm2`: `sys.toLmx` lost skipped positions on a line-by-line form (the root, the cells below a head);
  between two cells N skips are N+1 commas. Cases added to `tests/pair-sources.txt`; the pair test failed on them before and
  passes after. Generations equal. To be published.
- `kernel-3/kernel/graph_part.lm2` (new, no caller yet): the part a set of places needs, made a graph of its own — positions
  kept, skipped positions elsewhere. `tests/graph_part.lm2` and `graph_part_run.lm2` (two programs, not in the table): for the
  19 places of `notes/imprint-places-d8c3f37eb.txt` the part has a root of 681 cells and 1,272 skips, its text of 5,317 bytes
  reads back into itself, the unchanged graph tool writes a class of 71 KB, and the graph that class builds is alike to the part.
- `tools/lmx_dev/case_closure.py`: a module name with `_` (`GraphBuilt_0`) was not found.

**Coder, 22 December, 00:10: static and translate on the kernel's tool; BASE `5f63afbc8`.** To be published together, all under
`tools/lmx_dev/`: `tool_checks.py`, `tool_check_wsl.sh`, `prepare_case.sh`, `case_closure.py` (new), `runner.py`, `server.py`,
`new_sources.py` (the status text), `incidents.py` («refused» is a rejected source), `acceptance_by_tool_wsl.sh` (the one
preparation; the same folders for all 62 cases), `README.md`, `USAGE.md`, `tests/test_tool_checks.py`,
`tests/test_new_sources.py`, `fixtures/static/`. Apart from that: `generations_wsl.sh` (git.exe skipped where there is no
.git, and bounded). Exit 11 is `notTranslated` (the lead, 00:2x), never passed, refused or unavailable.
After publishing, reconnect the service.

**Coder, 21 December, 23:25: the syntax checker is translated by the tool; BASE `9391968b8`.** `kernel-3/tests/syntax_check.lm2`
reads the files that are its launch values, one or many, each in an arena of its own, and has `import: @layout` (the tool
needs it) and no fall-back to P0. `tools/lmx_dev/`: `native_syntax.py` (the pin: binary and text, the inputs the whole
kernel and the checker; the service builds a stale checker itself), `syntax_build_wsl.sh` (the tool translates),
`syntax_many_wsl.sh` (one start), `__main__.py`, `doc_examples.py`, the tests. Proofs: 48 tests; 1,367 files (the parser
corpus and the grammar's fences): the tool-made checker answers each as the bootstrap-made one of the same program, exit
and lines, all in one start of 19.6 s (a start reads the 2.4 MB text of its graph: 1.05 s, 72 MB). The form gate and the
generations script are published and have left this folder.

**Coder, 21 December, 22:30: the graph tool is published (8f9430cbc), its files have left this folder; BASE `eba1d11c1`.**
In the folder now: `seed/` (the proof that the seed reproduces itself, and the list of what still names the bootstrap;
passed on 60a8f5b6d with the seed's two hashes), `tools/lmx_dev/generations_wsl.sh` (the generations from the seed's
tool; passed on the same seed; the lead publishes it), the notes. Running: the measure of which part of its graph the
kernel binary reads. Next: the form gate and the syntax checker translated by the tool (the P0 fall-back of the checker
out in the same step), the daily cycle (AFTER-THE-BOOTSTRAP, sections 2 and 5).

**Coder, 21 December, 21:10: the fresh arena is green; BASE moved to `892e0d5de`.** The copy of the kernel's graph was refused
in an arena of its own because of the comparer, not of the builder: `GraphTool\arena_pairs_left_right\target` asked
`family(arena left)` (the family the TYPE `left` describes) where it meant whether `left` is a TYPE (the family of
`type_of(left)`), so a pointer TYPE as a target was paired and compared by its bytes, which are addresses of its arena.
Shown on the two records (BASE bbd960e8a, generation 2, the class 12,700,596 bytes, pair 1194): each lies wholly in its
own arena and is what its own interner gives for that family, size, alignment and target. The last byte compare of
`record` took every TYPE not handled before; it takes numbers only now, a TYPE is compared as a TYPE, another TYPE is
refused (why 7). Native test `GraphToolTypes\check` (`kernel-3/tests/graph_tool_types.lm2`): red on the old comparer
(exit 1), green on the new (exit 0). The kernel's graph on the new comparer: `alike` in its arena and in an arena of its
own, `graph tool: PASS`. Not yet run on the new BASE.

**Terra, 21 December (handover):** BASE rebased from `64e056f5c47786eee03dad9eb9b5d0e495e40692` to `bbd960e8a5d1b88a19b467b0dbbd1bf728e17bf1`. `kernel/layout.lm2` was merged three-way without conflicts; the only difference from the new main layout is the existing four GraphTool records. No build or runtime check has yet been run on the rebased overlay. Detailed handover: `from_terra.md` in this folder; the earlier 237.17 s translation and fresh-arena failure refer to the old BASE.


**Terra, 21 December:** BASE advanced to `f20f1280eabf1b8e1464acd68474194c9a53e4e6`. Correction: Sonnet's `9c35b394f` one-pass walk was still in his overlay, not in this BASE kernel; its publication is pending. `kernel/layout.lm2` was merged three-way from BASE `3162bef63` with no conflicts; Coder's four graph-tool records and main's ScopeIndex changes are retained. At that share, the updated overlay had not yet been built or checked. The earlier BASE and receipts below are historical.

**Terra, 21 December:** the generated proof accepts `alike` only when it returns 1 in each arena. Previously 0 alone was rejected, so -1 (memory failure) could be mistaken for success. This fix is untested until the next gate.

**Terra, 21 December:** in the first proof driver the local `switch` is renamed `anyway_text`: the emitted C cannot use a C keyword as a local name. Its test and value are unchanged; the new spelling has since translated successfully, but has not yet been run.

**Terra, 21 December:** the small control found 12 index build/rebuild calls; 65,539 counts reinserted entries, not rebuild calls. The initial Fibonacci hash candidate was withdrawn before running it: Opus asked first to measure repeated identical page keys and compare them with collisions between distinct keys. At that point no arena change had been selected.

**Terra, 21 December:** after counters showed 899,624,993 different-key steps versus 42,652 same-key range misses on the small control, Opus directed a 64-bit Fibonacci high-bits page hash. `kernel/arena.lm2` carries the shared helper in lookup and insertion; rebuild uses insertion. Same-key continuation and index growth remain unchanged. At that share this candidate had not yet been tested.

**Terra, 21 December:** the Fibonacci page-index candidate passed a focused L2/native check (same-page chunks, different-page collision, null/range and growth) and a targeted MemoryCheck before/after comparison, both exit 0 with equal output. The small translation output and graph also match before/after; counters and timing are in `notes/terra-counts-20261221.md`. OOM fallback, 32-bit, the large graph, generations and the full native comparison remain open.

**Terra, 21 December:** the arena candidate has generation 2 = 3, equal program texts and a repeated generation 1 (`notes/terra-generations-20261221.md`). On a complete BEFORE root, 26 native pairs have identical exit and stdout: 24 exit 0 and two equal nonzero (`walk_check` 5, `extents` 3); `notes/terra-natives-20261221.md` and its JSON hold the receipt. The initial native attempt with an incomplete root was discarded. The 12.3 MB baseline translation reached its 3600-second limit without producing C; the candidate on the same old walk also timed out after 3600 seconds; the later run with Sonnet's published walk remains open.

**Terra, 21 December:** Opus published the arena page index and its focused test on main through `64e056f5c47786eee03dad9eb9b5d0e495e40692`, after his native parity check. Both published files were byte-identical to the coder copies and left this folder. BASE is now that commit; `kernel/layout.lm2` was merged three-way from `f20f1280e` with no conflicts, retaining the four tool records and published ScopeIndex/reach facts. The new BASE includes the published one-pass Walk. No build of this rebased overlay is claimed yet; earlier BASE descriptions and receipts below are historical.

Only the files I change, under their paths, and `BASE` with the commit of `main` they start from (AGENT_RULES.md#agent-folders; the first
line is the full name of the commit). Every edit goes to `main` at once by `sh tools/k3_share.sh coder "<state>: …"`; the lead merges the
folder into `lmx-dev/kernel-3` by hand, three-way from `BASE`. A run never uses the shared checkout: `sh tools/k3_work.sh run coder
<folder> [--wsl]`; the folder of a run goes when its result is read.

`BASE` = 3162bef63aab699d08dc47d58d6992f31a648d7b (main with Sonnet's one-pass walk as it stands and Haiku's bridges 4 and 5; the folder was
rebased to it at 07:14–07:17 on 21 December: `kernel/layout.lm2` is main's with my four records, merged three-way from 1fff5fa5a by
`git merge-file -p` with no conflict (main had added three lines of a record; my 79 lines are what they were); its run folder is
`/tmp/k3-work-coder-tool3` (made by `tools/k3_work.sh run coder /tmp/k3-work-coder-tool3 --wsl`), its tool of generation 2
`/tmp/k3-coder-gate/tool/gen2c/a/2/lmx`. With the rebase a leftover left the folder: `kernel-3/tests/pair.lm2`, older than main's by the
lead's correction, had stayed in it after the pair was published and had covered main's file in every run folder of mine.)

Before it the folder stood on 1fff5fa5adb30ec05d0382587aec6b1b8a758992 (the lead, 04:1x: «Main moved to 1fff5fa5a (the old road is gone: Binding, Expression,
Typing, Lower*); rebase before your next share»; the kernel is unchanged on main after it: 96 files). The folder was rebased at 04:16:
`kernel/layout.lm2` is main's with my four records, merged three-way from 67a690eb3 by `git merge-file` with no conflict (my 63 lines are
what they were); `LowerOut`, which the tool writes with, stays in main (`lower_text.lm2`). A run folder holds the kernel of the BASE it was
made at, so this BASE has a folder of its own, `/tmp/k3-work-coder-tool2`, made by `tools/k3_work.sh run coder /tmp/k3-work-coder-tool2 --wsl`
(the sixth argument of `tool_go.sh` names it); the tool of generation 2 of this tree is `/tmp/k3-coder-gate/tool/gen2b/a/2/lmx` (sha256
65dc71f116457672…). Before it the folder stood on 67a690eb30b1dee7eea53322c1863ba79c124a55 (the lead's publication of 20 December, 21:10:
«published, 67a690eb3: the pair (writer, graph_walk, sys toLmx, pair test with both source files, printer by the Reader with main's three
groups) together with Sonnet's chain. Set BASE to it; the merged files leave your folder. Go on with the tool»; its run folder
`/tmp/k3-work-coder-tool`, its tool of generation 2 `/tmp/k3-coder-gate/tool/gen2/a/2/lmx`, sha256 3c1e357d754e9a69…). Before it the
folder stood on 6f1dd2e2da56663856400a43795ba828a6934fa8, where GENERATIONS EQUAL was shown with the folder as it stood at 7c896d5ce (the
C of generations 2 and 3 sha256 d9a31dcb…, the binaries 50515abb…); the tool of that kernel for the fast loop was
`/tmp/k3-coder-tools/lmx-gen2-main6f1dd2e2d` in the VM.

State (20 December, 21:20): **the pair is published.** `kernel/writer.lm2`, `kernel/graph_walk.lm2`, `kernel/sys.lm2` (`toLmx`), the
three records of `kernel/layout.lm2`, `tests/pair.lm2`, `tests/pair-sources.txt`, `tests/pair-corpus.txt`, `tests/printer.lm2` (with
main's three groups at its end) and `tests/text_probe.lm2` are in `lmx-dev/kernel-3` of main, byte for byte as they left my folder
(`layout.lm2` there holds five lines of Sonnet's more); they have left this folder. What the proof gave is kept below («THE PROOF AS IT
STANDS»). **The author's tool is my present piece** (the lead's word after the pair: a graph in, LMX code that builds its exact copy;
its test: the sources by `fromLmx`, the code made, translated and run, the copy cell by cell by `alike` exact, no numeral rule; the
binding of compiled methods comes after it). Its record is «THE TOOL» below. The third form of the code is green on the pair (21 December,
07:10: 71 of the 71 copies alike by the second build of generation 2's tool, «THE TOOL: THE THIRD FORM»); the kernel's own graph is written
whole at the bound 100 (07:23: 13,313,786 bytes, 51.7 bytes a cell, 5.23 times the source; the lead, 07:28: «5.2 times is fine»), the
generations are EQUAL on the rebased tree (07:39), and the measure the lead asked is begun: which part of its graph the kernel's binary reads
when it runs (line 2 below). (The folder first went to main at b166ad77b, whose
message is the one of my share of 14:30 by my mistake; 7f7489522 has the same files and the right message. The same mistake once more at
6a4bdeef1, the share of 21:40: its message is the one of the share before it; the share that follows has the right one. Lesson 44.)

## THE TOOL: THE SECOND VERSION (21 December, 04:40: **GREEN on the pair** by the second build of generation 2's tool on BASE 1fff5fa5a: 71 of the 71 copies alike in the arena of their graph and in an arena of its own; the kernel's own graph is written whole by build 1, 67.8 MB of code, which the Reader of generation 2 cannot take in 1.2 GiB — so the third form of the code is ordered, «THE TOOL: THE THIRD FORM» below)

**The state (04:40): the pair is green on the rebased tree.** Build 1 on the 113 sources of the pair at cut 1 (v2n, 04:21–04:23, the new
BASE with the two mends below: the bootstrap 81 s of the wall; the native 0.39 s / 5,496 KiB): **71 sources written whole, 0 refused, 42
passed over by the Reader**; the tool 26 ms; the code 308,432 bytes. **The second build by the tool of generation 2 of the new tree** (v2n2,
04:33: the tool exit 0, 19.99 s, 171,404 KiB; the C 21,004 lines; TinyCC 0 warnings, 0.03 s; the native exit 0, 1.95 s / 72,904 KiB):
`cases 113`, **`alike 71`**, `read and build ms 5`, `start ms` 0 in the same arena and 0 in an arena of its own, **`graph tool: PASS`**. The
two mends that came with the rebase: (1) the pointer into the storage of an Array: a register `storage` of the state, set where
`GraphTool\state_pointed\resolve` finds the address in the storage of an Array, kept and given back with the other registers, and two commands
of GraphPut whose base is the storage (`…_target_offset_storage\pointer`, `arena_item_index_target_offset_storage\element`); (2) a form
of record that came to main with `numbers.lm2`: a record of an exact number is 16 bytes of a literal TYPE of the decimal or of the hex
family whose carrier is the decimal TYPE; my dispatch took the carrier for an integer and refused it (6 sources of the pair: pair_002, 011,
017, 082, 094, 095) — a record of the decimal or hex carrier is written by its bytes now, as a real is. The chain of the tool on the new
tree (04:24–04:32, under 1,212 MiB): generation 1 by the bootstrap on `ToolEntry\run` 117.83 s / 517,352 KiB (the C 292,495 lines);
generation 1 on the sources (98 files, 2,498,412 bytes) 364.46 s / 180,864 KiB; the C of generation 2 31,013 lines; TinyCC 0 warnings.

**The measure by generation 2's tool on the old tree (04:07–04:17), a number for the lead.** The Reader of the tool takes the whole `test`
component into one graph before any walk, and runs out of memory there: (a) the one class of the kernel's graph (67,807,925 bytes): exit 9
at 1,160,240 KiB (1,133 MiB) after 134.76 s; (b) one class for a file (119 classes, 67,845,024 bytes; the greatest 6,188,904, walk.lm2):
build 1 writes all 119 whole (v2per: the bootstrap 121.14 s / 931,984 KiB; the native 42.29 s / 537,344 KiB; the tool 26.4 s), and the tool
dies the same way: exit 9 at 1,227,084 KiB (1,198 MiB) after 155.40 s. Its one line both times: «…/kernel/array_commit.lm2:0: out of
memory while building the graph» (reader.lm2). So one class for a file changes nothing while the classes are one component; for comparison
build 1's native reads and writes the same 67.8 MB in 32 s at 727 MiB. The curve of one class alone and of the big class cut to 4, 8, 12
and 16 MB (`one_curve.sh`) is in «The runs» as it ends.

**The lead's answer (04:2x), verbatim:** «a clear number, thank you. Two lines, in this order: 1. The code is 20 times the source it copies
(68 MB for 3.2 MB) and the Reader takes ~18 bytes of memory a byte of text; the code shrinks, not the limit: a command a cell with
positional actuals and short command names (GraphPut's), runs of like cells in one command, no repeated paths. Aim at no more than ~3 times
the source; give me bytes a cell before and after. 2. The author's words are «ровно для той части ядра которая требуется как
Си-отпечаток» (LMX_blog/2026-12-20-kernel-graph-built-by-commands.md): not necessarily the whole graph. Measure which part the kernel's
binary actually reads from its own graph when it runs (translating itself, and the tool's run): which Structures of the Thread's graph are
touched. If it is a small part, that part is the imprint and the rest stays in the text beside the binary as for any program. Bring the
count; the choice of the part I bring to the author with your numbers. The curve you run now is useful for both; send it.» On the third
form as I proposed it (the stack walk, one `put`, runs, no branch a cell): «the form is right (the stack walk, one `put`, runs, no branch a
cell). One change: keep the kernel's naming, the group by its input and the method by its act: `GraphPut\put\open(put 69U)`, `\close`,
`\word`, `\words`, `\integer`, `\integers`, `\text`, `\pointer`, `\bytes`. Three or four bytes more a command, and the written code reads as
any LMX. Go.» And on the walk's refusal of a local read outside its block (04:1x): «that is the rule (a local belongs to its block), so
declaring at the head was right.»

**The bytes of a cell, before:** 275 bytes a cell of the kernel's graph (67,807,925 for 246,447), 200.6 bytes a command (338,118); the
source is 3.2 MB: 21 times.

**The order** (the lead, 00:5x, on the one open cell of the kernel's graph): «The open cell: write it now, but not as a case of Mix. The author's
words are «точную копию исходного графа», so any object a cell of the graph points to is part of the graph, in the slots or not; a mark is an
ordinary node (his words of today). The general form is the one your `values` table already has for cycles: an object is made when it is first
met by any route (a slot, a parent, a pointer of a literal), and a reference to an object not made yet is filled after it is made. If the walk
does not reach objects outside the slots, the walk is widened, once, for every pointer, not for this string. Then the 28 of the pair (composite
names, Arrays, big digits) by the same rule. On the 49 MB: measure first; if TinyCC or the start are heavy, the commands shrink (one line for a
run of cells of one kind), not the graph.» And (02:1x, on the three kinds of a TYPE description that types.lm2 names): «68 of 113, good. No repair
of the bootstrap: it leaves, and its three quirks are its own. Your second build (the written code translated, run, compared) goes by generation
2's tool from now on, not by the bootstrap; it is the translator that will translate this code for good, and that is the measure we want.
And keep within the rule: a run with ulimit -v 4 GB is over our ~1 GB per build; set ulimit -v to ~1.2 GB, and if generation 2 cannot take a
class within it, that is a number for me (the code shrinks then, one command for a run of cells).» And (02:35, on the same three kinds):
«agreed on the TYPEs: a shared descriptor is interned again by its key (the same row, as the kernel itself does), a recipe or a local descriptor
is an object the cell points at and is written as every object is. Share red now with what stands (v2 + the two mends), then hourly; the pair
green, then generation 2's measure.» And (01:2x, on a measure by the bootstrap): «the bootstrap is not the measure: the written code of the kernel's
graph will be translated by our tool (generation 2), the one that is to remain. Measure the 49 MB class (and the per-file classes) with
generation 2's tool: its time, its peak, TinyCC on its C, the start. The bootstrap's 2400 s only says the bootstrap is slow, which we know.
Keep the peak ≤ ~1 GB (ulimit -v) and say if it is not.» And (03:43): «your folder is from 02:25; share what stands (the pair run and the first
measure by generation 2, red is fine).»

**The rule of the second build (02:35).** The second build of the proof is made by the binary of generation 2 of the build tool on my tree (BASE
and the files of my folder), never by the Python bootstrap; every step of it under `ulimit -v` of 1,212 MiB. A class that the tool cannot take
within it is a number for the lead.

**The form as it is written** (`kernel/graph_tool.lm2`, 2,236 lines; `GraphPut` is made anew by a generator of the scratch,
`kernel/graph_put.lm2`, 1,327 lines):

- An object is met by any route that points at it: a slot (the walk of GraphWalk), a parent (`GraphTool\state_parent\number`), a name (a
  Structure bound as the name of a cell: `GraphTool\state_number\named`), a pointer of a record (`GraphTool\state_pointed\resolve`). The tool
  numbers the objects and the records of the graph in a table of its own (`state\cells`), each once, by the number of its first meeting: the
  root is 0, and the copy of the object of number n stands at `values[n + 1]`. A cell the walk says is written into the slot of its owner; an
  object met by another route takes the form that makes it and keeps it at its number (`arena_values_number_names_name_made\keep`, and the
  forms `…_held_type_…` for a record); a Structure among them goes into a queue, and its cells are written after the walk into the method of
  the root, by its owner and slot. A cell met before goes into its slot by
  `arena_values_number_owner_slot_names_name_held_type_target\again(arena values n owner slot name target)`.
- The ancestors of an object met by another route are met first, the outermost first (`GraphTool\state_lmx\chain`: the chain is walked, not
  recursed); an object met before keeps the number of its first meeting, the root among them.
- A TYPE: a system TYPE or a primary by its number (0..61); a shared description by its number from 100, in the table `held`, made in
  `types\fill` by `Types\…\intern(arena family bytes alignment target axes 0 0 0)`, its axes made anew by
  `GraphPut\arena_axes_size_t_size_t_int\axis` where it holds any; the description of a Structure has that Structure for its target, and the
  Structure is an object of the graph. The tool asks of each description that the interner finds it by its key (`Types\…\find`), as the
  kernel's own `Types\arena_type_to_int\shared` does; a system TYPE ends the chain of the descriptions (it is no row). Every description
  that has axes has a Structure of its own in `types\fill`, declared at the head of the method (`axes<n>`); the interner keeps a copy of them.
- The comparer of the tool, `GraphTool\arena_left_arena_right\alike(arena other left right @stopped @why @one @two)`: a graph and its copy
  object by object — the name, the TYPE, the length, the parent, the cells, the bytes of a string or an Array, a pointer by what it points
  at; a cell that is a Structure, a string or an Array is an object of the graphs and is compared as its own pair; a word (a record of no
  bytes) by its name and its place among the pairs; a TYPE by what it holds (the family, the bytes, the alignment, the target, the axes; a
  system TYPE and a primary by their number, so two arenas are compared as one); two objects met together keep their pair. 1 alike, 0 differs
  (`why`: 1 the length, 2 the parent, 3 a cell, 4 the bytes, 5 a pointer, 6 the name, 7 the TYPE), -1 memory. So the second build needs no
  rule of the pair's comparer.
- The proof (`tests/graph_tool.lm2`): build 1 as before, and the census always on (a cell refused is counted by the number of its refusal;
  the first three cells of each number are said); the second build (`GraphToolRun`, the last group of the file, written into it by
  `mk_run_source.py` of the scratch) reads the sources again, builds each copy in the arena of its graph and compares, then in an arena of
  its own, and compares there.

**The state at 04:10 (on the old BASE; superseded by the one above).** The second build goes by the tool of generation 2 (the rule above). Build 1 on the 113 sources of the pair at cut 1 (run
v2k, 03:53–03:55: the bootstrap 103 s, 931,896 KiB at the peak; TinyCC 0.16 s; the native 0.42 s / 5,564 KiB): **71 sources written whole, 0
refused, 42 passed over by the Reader**; the tool 33 ms; the code 308,253 bytes. **The second build by generation 2's tool** (v2kp2, 03:55: the
tool exit 0, 23.59 s, 195,328 KiB; the C 21,073 lines; TinyCC 0 warnings, 0.06 s; the native 2.73 s / 88,624 KiB): `cases 113`, **`alike 70`** —
in the arena of the graph and in an arena of its own alike —, `read and build ms 7`, `start ms 0` both ways. **One copy differs**: case 16
(pair_017: `f 1.5f 100L 0x1FU 017 1.0e3 0x1p3 2.5L a`), «what differs: 5 a pointer». Its cause is found and the mend is designed, not written:
in the graph the record of the pointer holds an address in the STORAGE of an Array (a string of two characters); `GraphTool\state_pointed\resolve`
reduces such an address to the owner and its offset, and the pointer command's base is `values[target]`, the Array OBJECT, whose first word
is its parent, not its storage (a record is `{parent, length, storage}`). The mend: a register `storage` of the state and two commands of GraphPut
whose base is the storage of the Array.

**The kernel's own graph by the second version** (v2kern, 04:02–04:05: the 119 files of the kernel as one source; the bootstrap 105.42 s /
931,460 KiB at the peak; the C 130,581 lines; TinyCC 0.12 s, 0 warnings; the native 32.25 s / 744,880 KiB): **written whole — 1 source, 0
cells refused, 0 passed over** (the first version left one cell open); the tool 19.7 s; the code **67,807,925 bytes, 683,830 lines**. 338,118
calls of the commands of GraphPut: 164,954 Structures, 134,625 words, 29,466 integers, 8,787 strings, 98 pointers (88 null), 18 reals, 10
Arrays, 11 objects kept, 2 cells met again. No control byte and no byte over 127 in the code; a string is spelled by escapes (`\"`, `\\`,
`\n`, `\t`, `\r`, `\0`, and a brace by its octal number). `code_check.py`: every call has its label and its count of actuals (its 834 lines
are its own count of brackets inside string literals: lesson 95). **The measure by generation 2's tool** (v2kern2, started 04:07:24: the
67.8 MB as one class, bounded by 7200 s, under 1,212 MiB) was in flight while this share was made; its numbers go into the next share.

**The tool of generation 2 on my tree** (`/tmp/k3-coder-gate/tool/gen2/a/2/lmx`, sha256 3c1e357d754e9a69…; built 02:34–02:44 by
`gen2_build.sh` of the scratch from BASE and the files of my folder laid over a copy of the kernel, under `ulimit -v` 1,212 MiB): generation 1 by
the bootstrap on `ToolEntry\run` 131.28 s / 655,348 KiB (its C 302,553 lines; TinyCC 0.42 s, 0 warnings); generation 1 on the sources (the C
of generation 2: 32,229 lines, 1,868,283 bytes) 434.39 s / 234,656 KiB; TinyCC 0.06 s, 0 warnings. Generations 2 and 3 take four arguments:
`<recipe.lm2> <sources folder> <program file> <product folder>`. Generation 3 is not built (EQUAL on my tree is not shown). The translator
was built from BASE and my overlay: the publication tree has neither `GraphPut` nor my records of `layout.lm2`.

**What the second build by generation 2's tool found in the writer (02:44–03:55), and the mends** (each refusal is the tool of generation 2 on the
code my writer wrote; its text names the line):

1. The name of a command was written without the underscore after `held_type` (`…held_typeparent_count\structure`,
   `…held_typetarget\again`: «a form is not written yet: path_level …», 95 + 66 + 1 lines); the reals of GraphPut were joined as one text
   (`b 0   b 1 …`) and their groups named without the underscore («name b», 3 lines); the scalar command had `_value\put` after its actuals
   («call_method …held_type_int(arena values 2U 1U 0U names 1U held 100U_value\put (cast: (int) 7))», 63 lines); a spelling met by another
   route wrote a third closing bracket; the last run of an Array gave 8 or 12 bytes to the command of sixteen. Mended in the writer and in the
   generator; `code_check.py` of the scratch (every call of the code against the groups of GraphPut: 3,464 calls, 0 findings) runs on the code
   of build 1 before every second build.
2. The first second build that translated (v2g2, 03:05: the tool 47.44 s / 213,988 KiB; the C 26,933 lines; the native 4.80 s): `alike 4` of
   113. By the diagnostics of the scratch (`diag_second.sh`: a copy of the code with a print of the two objects of the pair that differs, by
   `patch_shown.py`, `patch_dump.py`, `patch_dump2.py`, `patch_types.py`, `patch_point.py`), four faults of the writer:
   - the root, met again as the parent of its cells, was made a second time (two copies of the root more, the Frames' parent wrong; the code
     667,513 → 308,360 bytes): `state_lmx\chain` answers the number of an object met before, the root among them;
   - the registers of a cell met before (its address and its name) stayed those of the cell before it (the `again` commands were named
     «b»): they are set before the branch «met before / now», in the walk's loop and in `state\fill`;
   - one Structure `axes` for every description of `types\fill` (changed between two interns: the third Array TYPE took the key of the second):
     a Structure for each (`axes<n>`), declared at the head of the method;
   - the comparer: a Structure compared by its first word (its parent); a word by its TYPE alone; a system TYPE compared as a target by pair
     (so every copy in an arena of its own differed with «4 the bytes»). The comparer's rule is above.
3. The first form of the last mend (a local declared inside `if: arena != 0` and read outside it) was refused by the tool of generation 2
   («a form is not written yet: name axes0» ×17; exit 11, 28.58 s): **a local belongs to its block** (lesson 85).
4. The three refusals of the 02:12 state were two faults of the tool's reading, mended after the share of 02:25: a record of an axis was
   known by the number 34 where `arena_item\kind` gives `size` another number (the axes are read by identity); the target of a pointer TYPE (a
   system TYPE) was met as a Structure (a target is met only where it is a Structure). Run v2d (02:26): 71 / 0 / 42.

**The state at 02:12 (superseded by the one above).** The kernel with the second version is translated by the Python bootstrap (157 s, 930,680 KiB at the peak; TinyCC 0.36
s on a C of 129,748 lines; the native 1.94 s, 5,676 KiB). Build 1 on the 113 sources of the pair at cut 1, with the census on: **68 sources
written whole** (the first version wrote 43), **3 refused in some cells** (pair_009, pair_013, pair_017), **42 passed over by the Reader**;
the tool 95 ms; the code 645,237 bytes. **The pair is not green:** the second build (the comparer of the tool) has not run on the second
version yet, and the three refusals are one class — every Array whose TYPE has axes (pair_013: `a :[2][2]int`, `b :[][2]int`, `g`; pair_017:
two Arrays and one pointer record) is refused with 3: the tool asks that the interner finds the description by its key, and `find` gives 0 for
these. The diagnostic run (02:19, the bootstrap 120.85 s / 930,904 KiB; for each cell refused it says what the kernel's own
`Types\arena_type_to_int\shared` answers of its TYPE, what `find` gives for the key of it, how the tool reads the axes, and where the
description stands) says the cause: the kernel says of each of these TYPEs that it is shared, and `find` gives the item itself; what refuses
the cell is the tool's own reading of the axes: it knows a record of the axes for a size by the number 34, and `GraphTool\arena_item\kind`
gives the `size` TYPE another number — by all evidence the number of its slot in the namespace of the system TYPEs (`size_t`), as it gives
`int` 7 and not 38 (lesson 58; a line of the next run says it). The axes are to be read by identity (`Types\arena_to_ref_lmx\size`,
`…\absent_size`). The third source shows one more fault of the tool: after the descriptions are numbered, it met the target of a pointer TYPE
(the `char` the pointer points at, a system TYPE) as a Structure it describes; only a Structure (a target whose TYPE is the structure TYPE) is
met so. Both mends and a run of both builds follow this share.

The first run of the second version (01:40) died at pair_013 (exit 139) after nine sources written. Two faults of the tool, found at
01:58–02:08:

1. **The registers of a cell were those of the state.** The cell being written (its address, its name, its owner and slot, the offset of a
   pointer) stood in five fields of the state, and an object met by another route in the middle of a command — the parent of an Array that no
   slot of the walk had said yet — overwrote them with its own: the command then read the TYPE of that parent (`Types\item\bytes` of 0: the
   crash). An object met by another route is now written by registers of its own, and the five are given back (`GraphTool\state_lmx\kept`
   and `GraphTool\state_byte\lonely` keep them; the bodies are `GraphTool\state_lmx_object\kept` and `GraphTool\state_byte_record\lonely`).
2. **A system TYPE is no description.** The chain of the descriptions a TYPE is built on went down into the target of the innermost one
   without asking whether that is a system TYPE; it ends there now (a system TYPE is named by its number). A correction by reading: the
   refusal of pair_009 stayed, its cause is the class above.

**Not written yet (04:40):** the third form («THE TOOL: THE THIRD FORM»); the measure of the lead's line 2; a recipe or a local
descriptor as an object (the lead agreed: a shared descriptor is interned again by its key, a recipe or a local descriptor is written as every
object is; the pair's 71 sources and the kernel's own graph refuse none, so nothing asks for it yet). The string with a mark of Mix inside
it (text.lm2:36), the open cell of the first version, is written by the general form (the census of the kernel's graph: 0 refused); the copy
of the kernel's own graph has not been compared: its class does not enter the tool of generation 2 in the second form.

**Lessons of this portion:**

72. The parser of the Python bootstrap reads a BLANK LINE between the groups of a file as the end of the package: the file is then several
    top-level statements, and the bootstrap says «each bootstrap input needs one top-level package Structure» at 1:1, while the native
    kernel-3 reader (MCP `check_file`) accepts the file. A file of the kernel has one blank line, after its include; none between two groups
    and none inside one. (`top_count.py` of the scratch says how many top-level statements that parser sees in a file.)
73. The bootstrap refuses a label that has the name of a formal of its group («repeated declarations require occurrence addressing outside the
    bootstrap subset», `lmx-dev/bootstrap/model.py` 1396 and 1739): the labels `parent:` and `pointed:` are `given:` and `held:` now.
    (`label_scan.py` of the scratch finds them before a run.)
74. A formal named `parent` of a scalar TYPE is refused («graph access requires a ready terminal value; an uninitialized or computed
    declaration has no such place»): the word `parent` is a graph access. The name is `above` now; a formal `parent :@KernelLmx` passes.
75. Where a crash is to be found and the VM has no debugger: the C of the bootstrap is built once more by the pinned TinyCC with `-g`, with a
    main of its own that takes the faults (SIGSEGV, SIGBUS), prints the address of the instruction, the address it touched and the words of
    the stack that lie in the text of the program, and exits 139; `nm -n` gives the function of each address (`run_segv.sh`, `segv_main.c`
    of the scratch). The main the bootstrap prints is `int main(void)`. The main of the wrapper is compiled apart: with `-Dmain=…` on the
    command of both files the wrapper's own `main` is renamed too («defined twice»). A preload cannot do it: TinyCC keeps no constructor of
    a shared object, and the natives are stripped.
76. The fields of a state that say the cell being written are no stack: anything that may meet an object in their middle takes them by value
    and gives them back.
77. `Arrays\arena_description\dense` gives 0 for an Array whose element is a Structure or another Array TYPE, and `Types\item\bytes` of 0
    dies. Ask first, as the kernel's own `Arrays\arena_description_parent_count_source\create` does.
78. `Arena\arena_address\owns_value` says yes for an address inside the storage of an Array too (it looks at the eight bytes before only):
    the storage of an Array is asked first (`Arena\arena_address_to_ref_KernelOwned\read`), as `GraphTool\state_pointed\resolve` does.
79. The switch `anyway` is a file beside the scripts of the scratch: a run made while it stands is a measure, not a proof (the run of 01:40
    had it on: «the code is written without the cells refused»). It stands for a measure only and goes at once after it.
80. A list of sources given to `tool_go.sh` is in the form of the VM (`/mnt/c/…`): a path of Git Bash is «no list of sources».
81. A text with a backslash that a script writes into a tracked file is a raw string: `\b` of a patch of this record became a backspace
    (byte 8), and `tools/check_docs.py` of main stops on it («control bytes in tracked text»). Its scan goes before a share.
82. In the VM a command with quotes or `$(…)` inside it is a script file under the scratch folder, run as `MSYS_NO_PATHCONV=1 wsl -d Ubuntu
    -- sh /mnt/c/…/<script>`: an inline `sh -c '…'` loses them.
83. The three sentences of 72–74 are the behaviour of the Python bootstrap, to be reported to its owner and not repaired here (the lead).
84. `Platform\name\environment(name)` gives an empty text, not 0, for a variable that is set to nothing: `gate_boot3.sh` exports
    `GT_ANYWAY="${GT_ANYWAY:-}"`, so from 00:35 on every run made without the switch was a measure (the code of a refused graph written
    without the cells refused) and said so in its last line. The test reads a variable as named where it is set and not empty.
85. A local declared in an indented block belongs to that block: the tool of generation 2 refuses to read it outside («a form is not written
    yet: name axes0»), and what follows is a refusal of L1Unit («a cast TYPE that is not one system TYPE name is not written in this
    slice») at the cast of it. A local that is given in one branch and read in another is declared at the head of the method.
86. A record is `[the prefix word of the TYPE][bytes]`, and the three words of a Structure or a string are `{parent, length, storage}`: the
    first word of a Structure is its parent. I took it for the storage in a diagnostic and in the comparer. The storage is read by the field
    (`region\owner\storage` in `GraphTool\state_pointed\resolve`), never by the first word.
87. Names are one relation of an arena by the ADDRESS of the cell (`Names\arena_address\lookup`; `arena_slot\lookup` is the same relation
    «at the caller boundary only»). The name of a cell met before is looked up again at that cell.
88. A pointer to the characters of a string (`suffix :@char "ULL"`) holds an address in the storage of an Array, not the Array: a pointer
    command has two bases, the object (`values[target]`) and its storage (`(cast: (@char) pointed\storage) + offset`).
89. The diagnostics of the second build are patches of the run source (`diag_second.sh <patch of the source> <patch of the code> <code
    folder> <copy folder> <out folder> <list> <cut>`): `patch_shown.py` (the cells of the pair's two objects), `patch_dump.py` (a dump of
    both, depth at most 5), `patch_dump2.py` (the same and, where a copy differs, the whole graph from its root and the whole copy),
    `patch_types.py` (the TYPE of every object and cell: number, family, bytes, alignment, template, requirements, rank, target, axes),
    `patch_point.py` (for a record of 8 bytes: the address held, whether it is in the storage of an Array and at what offset, whether it is
    the start of a record, the words around). `dump_diff.py` (Windows) prints a graph and its copy object by object from the dump.
90. The out folders of `diag_second.sh` and `gen2_second.sh` must not exist: a run that stops at once leaves its own; look at it and remove
    it by its literal path before the next.
91. The Python of Windows cannot open `/tmp/…` in code: the path is passed as an argument (`"$(cygpath -w /tmp/<file>)"`) or the file is
    copied into the scratch. The `python3` of Git Bash is the broken one (`C:\OSGeo4W`): `.venv/lmx-dev/Scripts/python.exe` is the one to
    call, with the script in a file of the scratch.
92. The kind of a TYPE (`GraphTool\arena_item\kind`) is asked in the arena of the object: asked in another arena, it answers -1.
93. A TYPE cannot pass as an argument through `wsl` with `)` in it: it is passed without its brackets (`@`, `@char`).
94. The tool of generation 2 takes 23–48 s and 195–214 MiB on the 71 classes of the pair (308–667 KB of code); the bootstrap takes 93–155 s
    on build 1. The two are not one measure: the second build translates the code alone, build 1 the whole kernel with the tool in it.
95. `code_check.py` counts a bracket inside a string literal of the code as a bracket of the command (834 lines of the kernel's code, all
    `…\string` commands whose text holds a `(`): its count of brackets is to skip a literal; a finding of that kind is read by the line.
96. A comment of the kernel is a string of its graph, and a string of the graph comes into the code as a literal: every byte a literal cannot
    spell is an escape (`\"`, `\\`, `\n`, `\t`, `\r`, `\0`; a brace by its octal number). The scan for a control byte in the code is made
    before the second build: none in the 67.8 MB.
97. A new BASE has a run folder of its own: `tools/k3_work.sh run` lays my files over the kernel of the BASE named in `BASE`, and a folder
    made at another BASE keeps that kernel (the files that left main are still in it) — `tool_boot.sh` only lays my files over it again.
    The sixth argument of `tool_go.sh` names the folder; the tool of generation 2 is built anew on it (`gen2_build.sh <folder> <out>`),
    and the binary of the old tree goes on serving the measures made on that tree.
98. The rebase of an overlay: for a file that main changed, `git merge-file -p <mine> <the file of the old BASE> <the file of main>`
    (layout.lm2: no conflict; my 63 lines the same in both diffs); for a file that is mine alone nothing is to merge; `BASE` names the
    new commit, and the record says which run folder and which tool belong to it.
99. A record of an exact number (main's `numbers.lm2`) is 16 bytes of a literal TYPE whose carrier is the decimal TYPE: a TYPE is read by
    what it holds before its family is taken for the kind of an integer.
100. The Reader of the tool of generation 2 takes a whole component into one graph before any walk: the classes of one recipe share one
    memory budget, so «one class for a file» divides nothing while the classes are one component.
101. `gen2_second.sh` copies the kernel files of the checkout at its start, and its native reads the sources by the list it is given:
    `per_second.sh` freezes the sources and the list into a folder of their own, so that a new run folder may be made while it runs.
102. A form of code is measured by the CELLS of its own graph, not by its bytes alone: the Reader's memory and the time after the
    reading go by the cells (a command line of the second version holds some twenty; a command of the third form must cover more than
    one cell of the graph wherever the graph has a run).
103. A record is not named as a class: a record of the name of a class hides the groups of the class from the walk of the translator
    (`path_level` for every method of it, the first failure of a method alone said).
104. A method is named by its act, never by a word that names a system TYPE: `Walk\state_slot_to_int\callable` counts no such method
    callable, and `call_callable <the word>` is said of every call of it. `call_callable` names the LABEL called, not a result dropped.
105. Two texts that mean one thing are written by one rule: GraphPut read `-2` as «a parent that is none» and the writer wrote `0` there,
    as the second version had. Where a protocol has two ends, the constants of the one are read in the other before the first run.
106. The written code ran for the first time in the second build of generation 2: a protocol is proven by a run of both ends, build 1
    alone proves the writer. A probe for a count of failures: a copy of the code with `Platform\text_code\line("<n> <command>" put\failed)`
    after every command (`t3_probe.py`), run by the tool of generation 2 in 40 s.
107. A number is taken BEFORE the step that may number other objects: `state\cells\met_count - 1U` read after `GraphTool\state_cell\numbered`
    was the number of a name met by another route, not of the cell.
108. The stack of the code and the stack of the writer are one stack: every rule of the one (a Structure full is dropped; one of no cell is
    full at once; one not full is closed by a command) holds in the other at the same command.
109. A bound compares like with like: `depth` (Structures) against `frames` (slots) let a write past the stack.
110. A file that is published on main is to LEAVE my folder the same hour: `kernel-3/tests/pair.lm2` stayed three hours and covered
    main's corrected file in every run folder of mine (`tools/k3_work.sh` lays every file of the folder over the kernel of the BASE).
    After a rebase: `git ls-files dev/k3-work/coder` against `lmx-dev/kernel-3` of main, and every common file is compared.
111. The overlay of a share goes before the measure on a new BASE is waited for: the state proven on the old BASE is shared as it is, the
    rebase and the proof on the new BASE are a share of their own.
112. A Structure met the first time by its slot: the walk gives `begin` only for the structure TYPE (`GraphWalk\walk_to_int\step`: any
    other TYPE is a leaf), so a Structure of a described TYPE comes as a leaf and is kept, its cells written after the walk.

## THE TOOL: THE THIRD FORM (ordered by the lead at 04:2x: «Go»; 21 December, 07:10: **GREEN on the pair by the second build of generation 2's tool**: 71 of the 71 copies alike; the kernel's own graph with the bound 100 is next)

**Why.** The code of the second version is 21 times its source (275 bytes a cell), and the Reader of generation 2 cannot take 68 MB of it in
1.2 GiB. The lead: «the code shrinks, not the limit … Aim at no more than ~3 times the source; give me bytes a cell before and after.»

**The form** (the lead, 04:2x: «the form is right (the stack walk, one `put`, runs, no branch a cell). One change: keep the kernel's naming,
the group by its input and the method by its act … the written code reads as any LMX»), as it is written:

- `kernel/graph_put.lm2` (made by a generator of the scratch, `mk_graph_put3.py`: the integer commands are one text with the C type
  changed): the class `GraphPut`, 61 groups. The code makes one state, `put`, by `GraphPut\arena_held_cells_depth\put(arena held cells depth)`
  (the record `GraphPutState`: the arena, the table of the TYPE descriptions the code holds, the table of the objects the code numbered, the
  Structures open as a stack with the slot of the next cell of each, the root of the copy, whether the next object stands in no slot and under
  which parent, the count of the commands that failed); every command takes it first and answers `int`: 0 done.
- A command a cell, with positional actuals; no owner number and no slot: the parent of a Structure is the Structure open and its slot is
  the next one, so the tree is walked as a stack. The last cell of a Structure closes it: a Structure is full when every slot of it is taken,
  and the copy drops it from its stack then (`GraphPut\put\settle`); one whose cells were not all written is closed by
  `GraphPut\put\close(put)`.
- The commands, the group by its input and the method by its act: `GraphPut\put_int_type_count_name\origin` (the root of the copy, under
  the parent given), `\apart` (a Structure met by another route than a slot: made in no slot, its cells written after the walk),
  `GraphPut\put_type_count_name\shaped` and `GraphPut\put_count_name\open` (a Structure the walk goes into), `…\kept` (one it does not go
  into: a cell of a slot, its cells written after the walk, from `GraphPut\put_number\enter`), `GraphPut\put_name\word` (a word),
  `GraphPut\put_name\words` (a row of words in one command), `GraphPut\put_name_text\words` (a Structure whose cells are all words, one
  command), `GraphPut\put_chars_count\spelling` (a spelling that names itself), `GraphPut\put_chars_count_name\text` (a string of one
  command), `…put_type_count_capacity_reserved_name\array`, `put_number_count\zero`, `put_number_count_chars\piece`,
  `put_number_count_b0_…_b15\bytes` (an Array and runs of its bytes), `put_type_<the C type>_name\write` (an integer, 23 C types),
  `put_type_b0_…_name\real4`, `real8`, `real16` (a real or a record of an exact number by its bytes), `put_name\null`,
  `put_address_name\foreign`, `put_target_offset_name\pointer`, `put_target_storage_offset_name\pointer`,
  `put_type_target_offset_name\pointer`, `put_type_target_storage_offset_name\pointer` (a pointer),
  `arena_axes_size_t_size_t_int\axis` (an axis of a TYPE description),
  `put_target\again` (a cell met before), `put_cell_name\bind` (a name that is a Structure), `put_above\met`, `put_above\under` (the parent
  of the object the next command makes: given by a number, -2 none, -3 the root of the arena, else the object of that number). A TYPE is a
  number: 0..32 a system TYPE by its offset, 33..61 a primary, from 100 a description the code holds in `held` and interns again by its key.
- No branch a cell: a command that fails counts 1 in `put\failed` and changes nothing else; the start asks the count once:
  `copy :@KernelLmx 0`, `if: put\failed = 0 → copy := put\root`.
- The class is cut into methods by a bound (the commands a method holds at most; 1000 where the bound is 0): the commands of the first
  stand in `start\build`, then a call of every other method in order (`<Class>\part_<n>\build(put)`), then those methods, then `types\fill`.
  The stack is in `put`, so a method may end between two cells.

**The green (07:10, BASE 1fff5fa5a, the share 7096219c0).** Build 1 by the bootstrap on the 113 sources of the pair at bound 1000: the
bootstrap 98 s / 715,988 KiB; the native exit 0 / 5,388 KiB; **71 classes written, 42 passed over by the Reader, 0 refused**; 130,996 bytes
of code; `code_check.py` 0 findings. The second build by the tool of generation 2 of that tree (gen2b, sha256 65dc71f116457672…): the tool
exit 0, 17.89 s / 161,096 KiB; the C 18,036 lines, 814,730 bytes; TinyCC 0 warnings; the native exit 0 / 69,196 KiB: `cases 113`,
**`alike 71`**, no copy that differs or gives 0, **`graph tool: PASS`**. The numbers on the pair: 677 cells, 917 commands, **193.5 bytes a
cell, 142.9 a command** (the second version: 275 and 200.6); each class carries about 640 bytes of its own (the head, the state, the
release, `types\fill`) whatever its size, so the times of a small source say nothing: the kernel's graph is the measure.

**What the first runs of the written code showed** (the code had never run before the second build of generation 2 at 06:53):

1. Every class gave 0. The writer wrote a parent that is none as `0`, as the second version had, and GraphPut reads `-2` as none and `0` as
   the object of number 0: the root of every class was refused by its first command (`put\failed` was 1 and `copy` stayed 0). `-2` is
   written now (`GraphTool\text_int\given`). The heap error of that run (`free(): invalid next size (fast)`) was not seen after; its cell
   was not looked for.
2. 69 of 71 then (07:01). pair_086: `GraphTool\state_size_t_int\structure` opened the Structure on the stack of the writer under
   `state\cells\met_count - 1U` AFTER the cell was numbered, and the name of the cell was a Structure, met by another route meanwhile and
   numbered in between: the Structure open in the writer was that name, three cells long, so an `under` and a `close` stood in the code with
   no Structure for them (`close` at depth 0). The number is taken before the cell is numbered.
3. pair_113: a Structure of no cell that the pass after the walk enters stayed on the stack of the code (`GraphPut\put_number\enter` did not
   settle) while the writer dropped it at once; the next `enter` was past the bound and the word after it had no slot. `enter` settles now.
4. The bound of the stack of the state compared a count of Structures (`depth`) with a count of slots (`frames` = 2 × (the deepest + 1)): a
   write past the stack was possible where the code went deeper than declared. Slots are compared with slots.
5. `GraphTool\state_out\tail` wrote the calls of the other methods into the start BEFORE the commands of the first method. No class of the
   pair has a second method at bound 1000; the kernel's graph would have broken on it. The commands stand first.
6. `GraphPut\put\release` answered nothing in a group that answers `int` (two warnings of TinyCC): it answers 0.

**Two name rules, learned from the walk of the translator** (the lead, 06:50: ««call_callable» … is said when the name a call resolves to
is no callable method … Rename the record first and run»): a record is not named as a class — the record of the state was `GraphPut`, as
the class, and `path_level` found none of the 71 + 45 + 4 groups (`a RECORD named as the class hides the class's groups`); it is
`GraphPutState`. A method is named by its act, never by a word that names a system TYPE — the 23 integer commands were labelled `int`,
`uint`, `long`, `wchar_t`… and `call_callable` refused them (`Walk\state_slot_to_int\callable`: a word naming a system TYPE is no method
the walk counts callable); they are `write`. An int call as a statement is written by generation 2 as it is by C: the commands keep their
answers.

**The three defects of the first run of build 1** (06:10, mended before the share 60dd7bfc3): a Structure of words was not skipped in the
walk after its command, so the walk went into its words and their `end` closed the Structure open (the stack of the code lost one at each;
at depth 0 a count was written 8 bytes before a block: exit 134, `corrupted size vs. prev_size`; found by a trace of the returns of the
writer, `trace_patch.py`); every name stood between two pairs of quotes (`escaped` brings its own; `state_text_name\written` returns it
alone, and a row of words or a Structure of words is one literal by the new label `shown`); the commands of the first method stood after
the `---` of `start`.

**On the rebased tree (BASE 3162bef63; the run folder `/tmp/k3-work-coder-tool3`).** Build 1 of the pair by the bootstrap (07:16, the
files as at the share 549b90ce8): 74 classes written (the Reader there reads three sources more: 39 passed over), 136,143 bytes; the
bootstrap 94 s / 723,756 KiB. The tool of generation 2 of that tree (`gen2_build.sh`, 07:17:39–07:25:01): generation 1 by the bootstrap
124.71 s / 531,892 KiB (the C 297,698 lines); generation 1 on the sources 316.71 s / 186,600 KiB (the C 31,646 lines / 1,818,157 bytes,
sha256 2f4db46e0cb10de9…); TinyCC 0 warnings; `/tmp/k3-coder-gate/tool/gen2c/a/2/lmx`, sha256 466c39792e7bde9a….

**The kernel's own graph, bound 100 (07:23:30–07:25:19, on that tree, the code with every Structure as `shaped`).** Build 1 by the
bootstrap on the 98 files of the kernel as one source (`/tmp/k3-coder-gate/tool/t3kern/kernel.lmx`, 2,545,455 bytes / 47,818 lines;
`t3_k1.sh`): written whole (one source; 0 refused, 0 passed over); the tool 8.8 s (19.7 s before the one-pass walk); **13,313,786 bytes,
208,853 lines, 195,082 commands, 1,950 parts**; the native 18.40 s / 384,896 KiB; `put(arena held 257742U 27U)`: 257,741 objects
numbered, the deepest 27. **51.7 bytes a cell, 68.2 a command, 1.32 cells a command, 5.23 times the source** (the second version: 275 a
cell, 21 times). Where the bytes stand: the actuals with their brackets 5,334,012 (40.1 %); the path `GraphPut\<group>\` 4,836,682
(36.3 %); the indentation 2,340,984 (17.6 %); the labels 1,065,057 (8.0 %). The commands by count: `put_type_count_name\shaped` 96,241;
`put_name\words` 36,043; `put_name_text\words` 31,423; `put_type_int_name\write` 15,514; `put_chars_count_name\text` 6,487;
`put_type_uint_name\write` 5,035; `put_type_name\empty` 1,873; `put_type_schar_name\write` 1,306; `put_type_size_t_name\write` 594;
`put_type_ulonglong_name\write` 241; `put_above\under` 120; `put_name\null` 59; …; `put_number\enter` 16; `put_type_count_name\kept`
10; `put_int_type_count_name\apart` 6. The Structures of one cell: 14,938 hold one Structure; 5,834 one command of words; 4,468 one
integer; 485 one string.

I sent these numbers to the lead at 07:27 with three ways to make the code smaller: 1 the names of the groups gone (about −4.8 MB: 3.35
times); 2 the short `open` and `kept` for a Structure of the structure TYPE (about −0.39 MB); 3 one command for a chain of Structures of one
cell (about −1 MB). **The lead (07:28), verbatim:** «5.2 times is fine: the size mattered only for the Reader's memory, and 13 MB is far
under the limit. Keep the naming (no 1), keep 2, skip 3 unless the second build shows a need. When the second build of the kernel's graph
and the generations are through, line 2: which part of its graph the kernel's binary reads when it runs; then I take your numbers to the
author.» So 2 stands in `kernel/graph_tool.lm2` (the run folder `/tmp/k3-work-coder-tool4` has it): the dead test `index = 36` in
`state_text_index\head` and `state_size_t_int\structure` (the structure TYPE is 32 in the code, so `open` was never written and every
Structure stood as `32U`) is `GraphTool\structure_kind\number(state\arena)` now, and a Structure of the structure TYPE is written
`GraphPut\put_count_name\open(put <count>U "<name>")` or `\kept(put <count>U "<name>")`: four bytes less a Structure. 1 and 3 are not made.

**The generations on the rebased tree (ended 07:39:48; `/tmp/k3-work-coder-tool3`, the files as at the share 549b90ce8;
`tools/lmx_dev/generations_wsl.sh`; `/tmp/k3-coder-gate/tool/gens3`).** **GENERATIONS EQUAL, THE TEXTS OF THE PROGRAM EQUAL, generation 1
repeats its product.** Generation 1 by the bootstrap 122.45 s / 531,572 KiB, built 0.51 s / 38,676 KiB; generation 1 on the sources 379.90 s
/ 183,504 KiB (the C of generation 2: 31,646 lines, 1,818,157 bytes); generation 2 on the sources **35.04 s / 167,484 KiB**; the C of
generations 2 and 3 one sha256 (2f4db46e0cb10de9…), the binaries one (466c39792e7bde9a…), the texts of the program one (2,282,520 bytes,
0e9e27645c41c5ef…); generation 1 again 384.13 s / 183,280 KiB. TinyCC fb07d3c3d5d2ee7f…, libatomic d4a3c900a38ad280…. The files of the
folder changed after it began (the short `open`): the generations run again on the final tree.

**What the graph holds, by count** (the code of the kernel's graph as the second version wrote it, 338,118 commands): 164,955 Structures
(141,482 of them named by a spelling), 134,625 words (each named by itself), 29,466 integers, 8,787 strings, 98 pointers (88 null), 18
records of bytes, 10 Arrays, 11 objects kept, 2 cells met again. A Structure is most often a leaf of two words, a node of two Structures, or
a word and an integer: so `words` (a Structure of words in one command) is the run that counts.

**Two facts of the tool of generation 2 that the form meets** (the curve, «The runs»): the Reader takes the whole component into one
graph, about 60 bytes a cell of the code; and the time after the reading grew faster than the class with the former walk (a class of
5.2 MB: more than ten minutes, against 20 s for the kernel's own 2.5 MB) — so a class is cut into methods of a bounded size, and a command
covers more than one cell wherever the graph has a run.

## THE TOOL: THE FIRST VERSION AS IT STOOD (21 December, 00:45: **green on the 43 sources it writes; one cell of the kernel's own graph open**; superseded by the second version above)

**The second build is through and green.** On the 113 sources of the pair (cut 1): build 1 (the bootstrap 94 s, 887 MiB at the peak; the tool
13–16 ms) writes 43 classes (3,246 lines, 143,230 bytes), passes 42 sources over (the Reader refuses a single file) and refuses 28; build 2
(the bootstrap 105 s, 945 MiB at the peak; TinyCC 0.17 s on a C of 173,097 lines) reads the sources again, calls the 43 starts and compares
each copy with its graph: `alike 43`, no rule of the comparer used, no copy that differs or gives 0; `read and build ms 19`, `start ms, the
same arena 2`, `start ms, an arena of its own 3`. Exit 1 only by the contract of the test: the 28 sources refused. The mends of the bootstrap's
refusals of the code are in: a value is written `(cast: (<the C type of the command's formal>) <digits>U)` (`LL` too where it is of eight
bytes); the root of the code is `(cast: (@KernelLmx) values[0U])`; the `end` step of the walk is no cell (a command was written twice for
the last cell of every Structure); a space before a parent; the bytes of a real one actual each.

**The kernel's own graph** (the 119 files of the kernel read as one source, 3,253,194 bytes, 60,323 lines; the Reader and the Builder
14 s). The tool goes through it in 9.4 s. It holds 246,447 cells; 246,446 are written: 4,417 spellings, 55 TYPE descriptions, 192 methods at
cut 1 (`root`, 191 `part_<k>`, `spellings`, `types`, `start`). The code is **49,447,637 bytes, 499,518 lines** — 15 times the source it is
the copy of (13 bytes of the source a cell, 200 a command). Two kinds of cells were not written at 23:45:

1. *A pointer to the characters of a string a declaration gives it* (`suffix :@char "ULL"`, fold.lm2:634): the Builder makes for it an Array
   of a fixed extent with one zero past it, outside the slots of the graph (`Admission\arena_type_literal_negate\record` → `pointer_string`),
   and the record of the pointer holds the address of its first character. **Written now** by the command
   `GraphPut\arena_values_number_owner_slot_names_name_held_type_character_count_text_offset\terminated`: the Array by the constructor of
   Admission itself, the characters copied, the pointer at its offset. The tool finds it by the region of the arena that holds the address
   (`Arena\arena_address_to_ref_KernelOwned\read`), asks that it is such an Array (the family characters, one axis of a fixed extent equal
   to its length, the element the target TYPE of the pointer) and refuses any other address still. The comparer of the pair needs no change:
   its rule of two pointers compares the strings they point at.
2. *One cell open:* `structure :@char " \t\r\n,;()[]{}#`\"'"` (text.lm2:36), a string with a mark of Mix inside it. The graph holds an
   Array of `char` of a fixed extent whose parent is a Structure outside the slots of the graph (the cell of the literal points at it), and
   that Structure's parent is the CODE of the method. It is the form of a mark of Mix that the pair counts among its two known refusals of
   the writer; the tool refuses it as `parent`. A copy of it needs an object outside the slots that stands in a cell of the graph too, so a
   pointer or a parent written after the cell it names: a second pass of the code (the design «aside» below). One cell of 246,447.

**Two means of the proof, for this measure.** (a) *The census:* where `counts` and `first` are given, the tool no longer stops at the first
cell refused; it counts the cells by the number of the refusal, keeps the first eight of each number, cuts the command begun out of its
method and goes on to the end; the answer is the refusal met first. So one run tells every kind of cell a graph holds that the tool cannot
write (the kernel's graph: one `pointer`, one `parent`; no composite name, no Array of another TYPE, no wide string). (b) *`GT_ANYWAY`:*
where it is named, the class of a refused graph is written all the same, without the cells refused, and the source counts as written (the
verdict 4): a measure of the length and the time, **not a proof** (the copy differs in the cells left out; build 2 says so). The diagnostics of
a refusal name the cell by its place (`@634 > Text > value > is_word_byte > structure > cell 1`), its TYPE, and for a pointer the Array it
points at.

**The second build on the kernel's graph** (cut 1, `GT_ANYWAY`: 49.4 MB of code translated by the Python bootstrap, TinyCC, the start in the
same arena and in an arena of its own) **ended at the timeout of the bootstrap** (2400 s): it measures the bootstrap only («The runs»; the
lead, 01:2x: the bootstrap is not the measure). The measure by the tool of generation 2 is still to be made. Before it the estimate: a command line holds
about 25 cells, so the code of 246,446 commands is read as 6 millions of cells, 25 times the source it copies.

**Next:** the numbers of the three cuts (0, 1, 2) and the three questions to the lead (the files of the snapshot: one class for the whole
kernel or one for a file; the root the tool is given; the grouping of the methods, where TinyCC or the start is heavy); the 28 refusals of
the pair's sources and the cell of the mark of Mix by the design «aside»; the fixed `tests/pair.lm2` (the census of a source counts from
zero: the comparer adds into `rules`) is in this folder from this share on, as helper asked.

## THE TOOL AS IT STOOD (20 December, 23:45: **red**)

The tool, its commands and its proof are written, and the first build stands: the kernel with them is translated by the Python bootstrap
(97–130 s, 887 MiB at the peak) and runs by the pinned TinyCC. **The second build is not through yet.** Three times the bootstrap refused
the code the tool wrote, and each refusal is mended: (1) 22:55, `a continued bounded line must be deeper than its opening line`: the
closing parenthesis of a command, the `U` of two actuals and a space were not written; (2) 23:05, `vertical call actuals are outside the
bootstrap subset`: the code of a group stood under a label `build:` while the group was called by its own name — the code of a group
stands under a label and is called by it (`GraphBuilt_n
oot\build`), as in the kernel; (3) 23:25, `an unreached CODE call`: the second
build called `GraphBuilt_0…42` while a class is named by the number of its source (to 112). The run with the three is going. The numbers
of the kernel's own graph are not measured yet. This section goes before the design of the first version («THE TOOL: THE FIRST DESIGN»
below), which it supersedes.

| the file | what it holds |
| --- | --- |
| `kernel-3/kernel/graph_tool.lm2` | `GraphTool`, another writer over `GraphWalk`. `GraphTool\arena_structure_name_cut_out_refused_counts_first\write(arena structure name cut out @refused counts first)`: the source of one class `<name>` into the `LowerText` out, the code that builds an exact copy of the Structure in an arena that has started; 0, or the number of a refusal (`GraphTool\refusal`: memory 1, name 2, type 3, parent 4, text 5, array 6, pointer 7, value 8, wide 9) with the cell refused in `refused@`; `counts` and `first` (or 0) ask the census. |
| `kernel-3/kernel/graph_put.lm2` | `GraphPut`, the commands the written code calls. A command is the constructors of the kernel in order (`Graph\arena_parent_count\create`, `Records\arena_description_source\write`, `Records\arena_description\fresh`, `Records\arena_description_parent_count\create`, `Graph\arena_owner_index_value\put`, `Names\arena_address_record\bind`) and what no one constructor of the kernel does: the cell kept at its number in `values`, put into the slot of its owner and named, in one call. 0 where done, 1 where a step fails. |
| `kernel-3/kernel/layout.lm2` | BASE's file and three records after it: `GraphToolTable` (the addresses met and their numbers), `GraphToolPart` (a method begun: its body and the place it began at), `GraphToolState`. |
| `kernel-3/tests/graph_tool.lm2` | the proof in two builds (below). |
| `notes/old-route-reader-differ.md` | for haiku: the 154 graphs whose reading by the route of the old road (his two writer forms) differs from main's — 142 of the parser set, 11 samples of the stream, the single trip — each with its place and its line. |

**The code the tool writes.** One class, `GraphBuilt_<n>`, for one graph (the name is the caller's); the code of a group stands under
a label and is called by it:

- `start\build(arena)` makes three tables: `values` (the copy of the cell of number k stands at `values[k + 1]`; the root at `values[0]`;
  the numbers are those of `GraphWalk`), `names` (one record a spelling, by `Names\arena_bytes_count\intern`; filled by
  `spellings\fill`), `held` (the TYPE descriptions that are neither of the system set nor primaries, by the intern of `Types`; filled by
  `types\fill`); it calls `root\build` and gives `(cast: (@KernelLmx) values[0])`.
- `root\build` makes the root (its parent: 0, the root of the arena, or a cell of the graph; its count of cells), then calls
  `part_<k>\build` for every Structure at depth 1. `part_<k>\build` holds the commands of the cells of that Structure and of the
  Structures under it down to the cut: the cut is the greatest depth at which a Structure begins a method of its own.
- A cell is one line: `if: GraphPut\<command>(arena values <number>U <owner>U <slot>U names <name>U held <type>U …) != 0` and
  `return: 1` under it. A TYPE is a number: 0..32 the system TYPE at that offset of the namespace; 33..61 a primary; from 100 a
  description of `held` by its number less 100. A name is the number of its spelling in `names`; 0 is no name.
- The commands: `make` (the root), `structure`, `word` (a record of no bytes), `null`, `pointer` (to the copy of a cell met before, by its
  number), `again` (a cell met before), `string`, `terminated` (a pointer to the characters of a string a declaration gives it),
  `<type>_value\put` (23 integer types), `real4`, `real8`, `real16` (a real by its bytes, the least significant first).

**The proof** (`tests/graph_tool.lm2`), two builds, both by the Python bootstrap in the VM: build 1 is `GraphToolCheck\make`: every path
of the file `GT_SOURCES` is read by `Platform\path_out_count\read`, read as `sys.fromLmx` reads (the Reader, the Builder), the graph is
given to the tool, and the class it writes goes to `GT_OUT` as `graph_built_<n>.lm2`; at its end: the sources, those written, those
passed over, the ms of the tool, the bytes. Build 1 also writes `graph_tool_run.lm2`, the class `GraphToolRun`: build 2 is
`GraphToolRun\run`, translated with the classes written. It reads the same sources, calls `GraphBuilt_n\start\build(arena)` in the arena
of the graph, compares the copy with the graph by `Pair\arena_left_right_rules\equal` and asks that none of its four rules was used (so the
equality is exact; a copy alike by a rule only is a failure), then calls it once more in an arena of its own and says the time of both. End: `cases`, `alike`, `read and build ms`, `start ms, the same arena`, `start ms, an arena of its own`, `graph tool: PASS`.

**The numbers so far** (the 113 sources of the pair as single files, cut 1, 22:55, build 1): the tool took 15 ms for them all and wrote
43 classes (3,203 lines, 138,632 bytes; the smallest 1,497 bytes); 42 sources are passed over (the Reader refuses a single file of
them); 28 are refused by the tool: 19 by `name` (a Structure bound as a name: a composite name), 6 by `type` (an Array: a string of
integers, a string of `wchar_t`), 3 by `pointer` (the digits record of a big number, `99999999999999999999` and `1e999`: a cell no slot
of the graph holds).

**Next:** the second build green on these sources; the kernel's one source (`/tmp/k3-coder-gate/tool/one/list` in the VM: 119 files
read as one, 3,250,728 bytes) at cut 0, 1, 2 for the three numbers (the length of the code; the translator and TinyCC on it; the start in
the same arena and in an arena of its own); then the questions to the lead with the numbers.

## THE ORDER AND THE DECISIONS OF THE AUTHOR (20 December, by the lead)

- «Не надо никакие настройки нигде хранить -- Live Graph сохраняется toLmx и из него же восстанавливается … мы его реализуем
  _в точности как написано_». So: (1) the text beside the C is what `sys.toLmx(@root)` writes; (2) the start of every program is
  `sys.fromLmx(text)`, the Reader and the Builder; no length, no hash, no check in the start; (3) `fromLmx(toLmx(root)) = root` is the
  proof, and what differs is a defect of toLmx: the first ones go to the lead; (4) no settings beside the graph; (5) the binding of
  compiled methods is the next piece.
- «при создании кроссплатформенного генерируемого Си-отпечатка ядра вы имеете полное право написать методы которые печатают Си команды
  для создавния такого графа в памяти без парсинга LMX. … Главное чтобы такой граф был единственным в соответствующем L3 Thread _и потом
  печатался toLmx для полной самосборки из fromLmx_». Then: «ЗАЧЕМ ЭТОМУ ИНСТРУМЕНТУ ПЕЧАТАТЬ СИ ЕСЛИ LMX->L1->СИ ПЕЧАТАЕТ ТРАНСЛЯТОР».
  Nobody prints C or L1 but the translator. So: **the start by fromLmx is held** (its draft is kept in `drafts/`, nothing more is written
  for it); **toLmx with the proof of the pair is my present piece**; the tool that builds a graph in memory without parsing is mine right
  after it, and its shape waits for the page of fable_pc: «надо написать тулзу которая _принимает готовый LMX граф_ … и создает LMX код
  который уже строит точную копию исходного графа -- всё». Its test: the sources read by `sys.fromLmx`, the graph given to the tool, the
  code it made translated and run, the copy compared with the first graph by `alike`. **The state of the tool is in «THE TOOL AS IT
STANDS» above.**
- «cut toLmx in two from the start: the walk (which cell comes next, its kind, its name, a value met before) and the writer of a form. No
  general framework for it, only that the walk does not print.»
- **The brackets (the lead, 14:35).** «The parser retains every group» (html/LMX_grammar.en.md:1244): a bracket is a node, so toLmx writes
  one exactly where the graph holds a group and nowhere else. Everything else is written plainly, `a * b + c`, and the Reader's own
  priorities give the same Frames back. One case stays, a graph made by a program and not from a text: an operand whose plain spelling
  would be read back as another tree (`+` under `*` with no group). There the cell gets a bracket of one element, which evaluation takes
  off (:723). The question is asked of the one table of the signs (Operations), not of a second list.

## THE PRINTER'S RULE (the lead, 12:35)

`sys.toLmx` writes the base grammar only, in its simplest spelling, by one rule for each kind of cell: an operation of two operands; no
priorities; one operand with its sign adjoined (`@x`, `-x`, `p@`); a path `a\b\c`, an index `a[i]`, a call `f(a, b)`, a conditional by its
one structure; a TYPE where the Reader reads one; a head with a body: `if:` with its condition on the line, any other Structure as `name:`
and its fields below, one by a line; names by the exact-name rule of html «Exact names» (html/LMX_grammar.en.md:164–188); comments as the
Structures they are; literals as spelled; no Mix. A kind of cell without a spelling in the base grammar goes to the lead. THE PROOF is a
TEST in tests/, called by its own program. CARE: the texts of single records that the walk and the old lowerer take from the Printer
(`Lower\arena_slot_to_lmx\item`) stay byte-equal; gates: printer, lower_draft, the generations. No history in the comments of the sources
(the lead, 13:12): a comment says what the code does now.

## The files

What the folder holds now: `BASE`, this record, the files of the tool («THE TOOL AS IT STANDS»: `kernel-3/kernel/graph_tool.lm2`,
`kernel-3/kernel/graph_put.lm2`, `kernel-3/kernel/layout.lm2`, `kernel-3/tests/graph_tool.lm2`, `notes/old-route-reader-differ.md`),
`kernel-3/tests/pair.lm2` (main's file and one mend: the census of a source counts from zero) and two files that are not of the kernel's tree. A path that begins with `kernel-3/` lands under `lmx-dev/` in a checkout of a run.

| the file | what it holds |
| --- | --- |
| `drafts/stub.start-by-fromLmx.lm2` | the draft of the start by fromLmx, written 12:10 and held (the lead, 17:20: Sonnet takes the draft over) |
| `notes/graph-program-counts.md` | the count of the cells of the kernel's graph by kind and of the calls a graph built by commands needs (sent to fable_pc) |

## The files as they left the folder (published in 67a690eb3)

| the file | what it held |
| --- | --- |
| `kernel-3/kernel/graph_walk.lm2` | `GraphWalk`: the walk of a graph on a stack of its own. `GraphWalk\arena_structure\open(arena structure)`; `GraphWalk\walk_to_int\step(walk)` gives the next step: `over`, `begin` (a Structure at `walk\slot`), `leaf` (a cell that is no Structure), `end` (the Structure that closed is `walk\place`), `short` (memory). For a cell: its place, kind (`Printer\arena_place\field`), name, TYPE, value, the number of its address and whether it was met before (`again`). It writes nothing. |
| `kernel-3/kernel/writer.lm2` | `Writer`: the writer of a form on a stack of 16-or-more forms (`WriterForm`). `Writer\arena_structure\text(arena structure)` is what `sys.toLmx` calls; `Writer\arena_structure_to_int\refusal(arena structure @text @place)` gives 0 and the text, or the number of the failure (`Writer\failure`) with the cell it failed on. A composite name and the head of a TYPE are written by the jobs of the old Printer on the page of the writer. |
| `kernel-3/kernel/layout.lm2` | main's file and three records after `PrinterJob`: `GraphWalkState`, `WriterForm`, `WriterState` |
| `kernel-3/kernel/sys.lm2` | `toLmx:` calls the writer |
| `kernel-3/tests/pair.lm2` | the proof: `Pair\run` reads three kinds of sources: `lmx-dev/kernel-3/tests/pair-sources.txt` and `lmx-dev/kernel-3/tests/pair-corpus.txt` under `LMX_KERNEL_TEST_ROOT` (the form of printer-sources.txt: a source after `== ` on its first line, its next lines after `=+ `; any other line is passed over), and every file of the kernel that `LMX_KERNEL_TEST_MODULES` names, a file a source read whole (as `lower_draft.lm2` takes its modules; without the list they are no cases and it is said). For every source: the graph the Reader and the Builder make (as the start by `sys.fromLmx` reads a source), the text `sys.toLmx` writes, the graph read from it, and the two compared cell by cell (the TYPE of a cell, its name, a Structure under a Structure) by four named rules: the numeral that waits against a finished primitive; the three known differences of the Reader (a real computed, an open integer computed, the least long long). A source the Reader refuses is passed over with its message and counted by the code; two refusals of the writer are known and counted by name (a mark of Mix outside a string; a name in quotes: case 124); a written text that the Reader refuses back is the Reader's, counted apart by its code. For every source the graph read first is printed on one line (every cell `<kind>name`, a Structure `name{…}`, a group `(…)`, a square `name[…]`, a comment `#text`), then the text written; where the writer fails otherwise or the graphs differ, the cell in `[[ ]]` (a comment with every byte of its text) and the cells about the first difference in both graphs. Exit 0 where every source that reads is written and read back into an equal graph or passed over and counted; 1; 2 no root, no file or no arena; 3 memory short. The census (the cells of the graphs by their kind, the counts by name, the codes of the Reader) is one line at the end. The second entry, `pair.lm2:Pair\pair`, compares two texts (the two lines of `build/probe/scratch/pair.txt`, or two texts of any number of lines with a line `===` between them): a means of development, not a gate; the comparer is checked by pairs meant to differ. |
| `kernel-3/tests/pair-sources.txt` | the 113 sources of the proof in the form of printer-sources.txt: g01–g17, the sources of main's printer test whose text of `sys.toLmx` it expected (a source and its graph are the pair now), and the 96 squares q_001–q_096 of printer-sources.txt |
| `kernel-3/tests/pair-corpus.txt` | the samples of the study (six batches: i, h, t, k, m, n; 308) and the texts of the corpus of reader_check (1507 of its 1508: one holds a NUL byte, which a tracked text file cannot carry, and is named in the head of the file), in the same form; made by `mk_pair_corpus.py` of the scratch |
| `kernel-3/tests/printer.lm2` | the printer gate by the Reader (the lead, on Q1): its whole set kept (the 17 sources of its own, the parser set with its 1100, the stream with its 149, the 96 squares); the spellers of records, literals and TYPEs that the walk uses are checked as before (checks 21–45); the former-text cases are out (they are the pairs of pair.lm2). A source the Reader refuses is counted by the code of its refusal and printed, never as a failure of the writer; the two known refusals of the writer are counted by name; a written text that the Reader refuses back is counted apart. Exit 0 with the census and the codes at the end. **The groups `arena_text`, `arena_left_right` and `arena_type_left_right` at the end of the file are main's, unchanged**: 22 other tests make their texts by `PrinterCheck\arena_text\made`, and `tests/p0_right_tail.lm2` compares by `PrinterCheck\arena_left_right\equal`. My rewrite of 20 December had dropped them; the lead found it in the joined tree (l1_unit, l1_emit_decl, l1_emit_stmt, forms and lower_run refused by the bootstrap: «path does not select a runtime value») and put the first back there; the three are in this folder since the share after 35e0e97c0, and the bootstrap takes the kernel and the 120 tests together again. |
| `kernel-3/tests/text_probe.lm2` | the oracle of the study: the graph of every text on one line; not a gate |
| `drafts/stub.start-by-fromLmx.lm2` | the start by fromLmx, written 12:10 and held; Sonnet takes the draft over (the lead, 17:20) |
| `notes/graph-program-counts.md` | the count of the cells of the kernel's graph by kind and of the calls a graph built by commands needs (sent to fable_pc) |

Not in this folder any more: `stub.lm2` with the pieces of the Thread (main's now), the probes of the stub, the scratch tests `zc*.lm2`.

## THE TOOL: THE FIRST DESIGN (21:30; superseded by «THE TOOL AS IT STANDS» above, kept for what was read of the kernel)

**The order** (the lead, 20 December, after the pair): «you go to the author's TOOL now (a graph in, LMX code that builds its exact copy out; its test:
sources by fromLmx, the code made, translated and run, the copy cell by cell with `alike` exact, no numeral rule). The binding of compiled methods
by name comes after the tool.» And: «the page is dev/k3-actors/fable/GRAPH-COMMANDS-TOOL-20261220.md. Read it with this order of authority: the
author's sentence in LMX_blog/2026-12-20-kernel-graph-built-by-commands.md is the specification; from the page take section 1 (where to look) and
section 3 (your graph_walk is the walk, the tool is another writer over it). Anything on that page about printing C or L1 is superseded: the tool
writes LMX source, the translator does the rest.»

**The specification** (the author, `LMX_blog/2026-12-20-kernel-graph-built-by-commands.md`): «надо написать тулзу которая _принимает готовый LMX
граф_!!!который таким образом может быть взят и из исходников через fromLmx!!! и создает LMX код который уже строит точную копию исходного графа --
всё»; «Это просто тулза на LMX которая в откомпилированном состоянии _СТРОИТ ГРАФ В ПАМЯТИ БЕЗ ПАРСИНГА_!!!! ЭТО ОЧЕНЬ ВАЖНО ПОТОМУ ЧТО ЭТО
ПРВЕРКА ЗАЯВЛЕННЫХ ВОЗМОЖНОСТЕЙ ЯЗЫКА!!!»; «И надо отдельно указать что граф такой в памятии ничем не отличается от графа который пришел от
fromLmx»; «что значит это фраза? Я не вводил ограничение на число генерируемых Си функций из метода LMX».

**What the page gives** (fable_pc, the two sections the lead named): section 1, the old tool of the former chain
(`dev/leaf_writer/opus/l1/tree13/src/l2src/l2_graph_tool.lm2`) and its order — one map of the addresses met before, each address written once by
its number: the TYPEs, the nodes (a Structure exists before any edge to it is followed), the name rows, the parents at the end; and the list of what
a graph is made of (scope, structure, word, value, absent, array, string pointer, name, comment), with the constructors of `kernel/records.lm2`,
`kernel/names.lm2` and `kernel/builder.lm2` as what the commands call. Section 3: the tool is the walk of `sys.toLmx` with another output — the
same walk, a writer of LMX CODE instead of LMX DATA.

**What a graph is, where the commands meet it** (read in the kernel's sources on 20 December, BASE 67a690eb3):

- A value is its TYPE's description, then its bytes: `Records\value\type_of(value)`. A Structure, a string and an Array are a `KernelLmx`
  (`parent`, `length`, `storage`); the cells of a Structure are the pointers in its storage. The parent of a Structure is its first field
  (`sys.changeParent(value parent)`), not a cell.
- The constructors the commands have: `Graph\arena_parent_count\create(arena parent count)` (a Structure of absent pointers),
  `Graph\arena_owner_index_value\put(arena owner index value)`, `Records\arena_description_source\write(arena description source)` (a record of
  any TYPE from the bytes at an address), `Records\arena_description\fresh(arena description)` (a record of no bytes: a word),
  `Records\arena_description_parent_count\create(arena description parent count)` (a string or an Array of an element TYPE),
  `Literal\arena_bytes_count\text(arena bytes count)`, `Memory\destination_source_count\copy`, `sys.changeParent`.
- A name is a relation of the arena, not a field: `Names\arena_bytes_count\intern(arena bytes count)` makes the spelling (one record per text)
  and `Names\arena_address_record\bind(arena address record)` binds it to the address of a cell; a composite name is a Structure of parts.
- A TYPE is one of three things (types.lm2): the 33 TYPEs of the closed set, each a slot of the namespace `roots\types` by its spelling
  (`int` and `uint` are the primaries `integer` and `unsigned_integer` under their spellings); a primary (`Types\arena_to_ref_lmx\<name>`); or a
  shared description, interned once in the rows of the canonical arena by its key (family, bytes, alignment, target, axes):
  `Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\intern`. A description with a template or a marker of requirements
  or rank is a recipe: made for one execution, never found by a key.

**The shape of the tool and of its code** (as it is written; the numbers and the refusals met come here as they are measured):

- `kernel/graph_tool.lm2`: `GraphTool`, another writer over `GraphWalk`: `GraphTool\arena_structure_out\write(arena structure out)` writes into a
  `LowerText` the source of one class, the code that builds a copy of the Structure in an arena that has started. The walk says each cell once by
  the number of its address; the code holds a table `values` where the copy of the cell of that number is put, so a cell met before is one read.
- `kernel/graph_put.lm2`: `GraphPut`, the commands the written code calls, one for a kind of cell: a word, a scalar of a TYPE, a string, a
  Structure. Each is the constructors above in order: make, put into the slot, bind the name; 0 when done, 1 where memory is short.
- A Structure of the graph is a method of the written class: it makes the Structure, keeps it in `values`, fills its cells, gives it back. The
  methods call one another by the numbers of the walk, so a cycle and a cell met before are one read of `values`.
- The test (`tests/graph_tool.lm2`): each source is read by `sys.fromLmx`; the tool writes the code; that code, translated with the kernel, is
  run on the same source: the copy is compared with the graph of the Reader by `alike` exact.

**Open, to ask the lead with the first numbers:** the files of the snapshot (the commands cover that part alone); the root the tool is given (the
document of one text, or the graph of the Thread); a recipe TYPE (refused by the first version, counted).

## THE PROOF AS IT STANDS

The pair `fromLmx(toLmx(root)) = root`: a source is read by the Reader and the Builder, the graph is written by `sys.toLmx`, the text is
read again, and the two graphs are compared cell by cell. A source the Reader refuses is the Reader's: counted by the code of its refusal
and passed over. Two refusals of the writer are known and counted by name: a mark of Mix outside a string (until Mix is ported) and an
atom whose name keeps the quotes of a string with a mark inside (case 124 of the parser set). A written text that the Reader refuses back
is the Reader's too, counted apart by its code. Nothing else is passed over (the lead, 20 December, on Q1).

| the set | sources | alike | differ | refused by the writer (not known) | known | refused by the Reader | a written text the Reader refuses |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `tests/pair-sources.txt`: its 113 sources | 113 | 70 | 0 | 0 | 0 | 42 | 1 |
| — the 17 sources of the printer test (g01–g17) | 17 | 15 | 0 | 0 | 0 | 2 | 0 |
| — the 96 squares of printer-sources.txt | 96 | 55 | 0 | 0 | 0 | 40 | 1 |
| the samples of the study (six batches: i, h, t, k, m, n), in `tests/pair-corpus.txt` | 308 | 266 | 0 | 0 | 0 | 42 | 0 |
| the corpus of reader_check (the texts of its four reference files; one with a NUL byte is not in the file), in `tests/pair-corpus.txt` | 1507 | 951 | 0 | 0 | 38 | 518 | 0 |
| the 117 files of the kernel of the checkout, each a case of its own, by the module list of the driver | 117 | 117 | 0 | 0 | 0 | 0 | 0 |
Of the 951 alike of the corpus, 32 stand by a named rule of the comparer and say so after their verdict: 13 by the rule of the numeral that
waits, 15 a real computed, 2 an open integer computed, 2 the least long long (the three last: known differences of the Reader). Of the 38
known refusals of the writer: 37 a mark of Mix outside a string, 1 a name in quotes. The one written text the Reader refuses is
`A [+: 1:0; reduce := min] B` (the square q_033, below).

The one graph: alike, 1 cell counted by the rule of the numeral that waits, the text written 37066 lines. By the native of the tool
(`lmx-gen2-main6f1dd2e2d`, 17:45–18:50): 8.25 s, 153.7 MiB at the peak; by the native of the bootstrap (the evening: the tool does not take
`pair.lm2` as it reads its file of sources): 38.7 s, 223.6 MiB. Before the two words it differed by the one cell of the fold.

**The two routes of reading (20 December, 18:45).** The 1250 sources of main's printer gate (its `single` trip, 1100 of the parser set,
149 of the stream) were read twice by a scratch probe (`zcold.lm2`, by the bootstrap: 93 s, 880 MiB): by the parser service, as
`sys.fromLmx` of main reads (`ParserService\…\read`: `Parser\arena_source_count\parse` and `Builder\arena_root\graph`), and by the
Reader, as the pair reads (`Reader\arena_source_count\read` and the Builder). Each graph was written by my writer and its text read again
by the same route.

| sources | by the old parser (main's gate) | by the Reader (the pair) | the two graphs |
| --- | --- | --- | --- |
| 573 | round trip alike | alike | equal |
| 65 | alike | alike | DIFFER |
| 126 | alike | refused | — |
| 129 | refused | refused | — |
| 220 | my writer refuses the old graph (name 115, mark 58, comment 13, depth 28, disabled group 6) | refused | — |
| 87 | my writer refuses the old graph (name) | alike | DIFFER |
| 38 | my writer refuses (mark 37 + case 124) | my writer refuses | equal |
| 9 | written; refused back or read back otherwise by the old route | refused | — |
| 2 | written; another graph by the old route | alike | DIFFER |
| 1 | another graph by the old route (`t233_a26_compact_ref`: `@name` an atom by the old route, `@{name}` by the Reader) | alike | equal |

By the old parser: 764 alike, 345 refused by my writer, 12 written but read back otherwise, 129 refused. By the Reader: 728 alike, 38
known, 0 that differ, 484 refused. The two graphs differ in 154 sources: the parser service leaves an operation as atoms (`x + 1`: `x`,
`+`, `1`; the Reader `+{x 1}`), `@name` an atom, a headless form, a declared name (`q :[2]Point`: a Structure `q{ { :| [ } }`). So the
printer gate reads by the Reader from now on (the lead, on Q1: «the old route's graph is another graph, and the old route goes»).

**The lead's two words (20 December, 17:05) and what was done:**

1. **A Mix mark inside a string** (`Printer\field\string_mark`, kind 8). The Reader makes a Structure named `{` and the number of the
   characters of the token before the mark, after the cell of the literal (reader.lm2:1652–1699). The cells of three files: text.lm2:36 (the
   literal of the signs that end a word, `structure :@char "…[]{}#…"`, holds `{}`), l1_emit_expr.lm2:1344 (`"){0}"`) and l1_receivers.lm2
   (253–290). The lead: «Mix marks inside a string belong to that string and remain in its text» (html/LMX_grammar.en.md 2.8.3): «toLmx writes
   the literal and passes over the marks that follow a string; reading the text makes them again, and the pair holds cell by cell. No literal
   of the kernel changes. Only a mark OUTSIDE a string stays a refusal until the port of Mix.» Done: where a mark begins after a literal,
   the literal is written by `Writer\page_units_count_element\string` (a copy of the printer's writer of a string without its fence
   `"""…"""`, which the Reader refuses with code 99, and without the octal brace: a brace stands as it is), the mark is passed over by
   `GraphWalk\walk\skip` and counted into the `written` of its form; `Writer\state_form_at\pause` passes over the marks at the end of a node;
   `Writer\arena_list_to_int\quiet` passes over the tree of a mark, which is no comment of the form.
2. **A finished primitive and a numeral that still waits.** l1_headers.lm2:871, `23U + 6U + 1U + named_a + …`: the fold of the Reader makes
   the left of the chain a record of TYPE `uint`, 4 bytes, the value 30, named `30U`; written as `30U` it reads back as a literal: TYPE
   `decimal` over `uint`, 4 bytes, the value 30. The lead: «a numeral that still waits as a spelling and a finished primitive count as one
   where the name is one, the value is one and the TYPE of the numeral's target is the TYPE of the primitive; anything else differs. … Count
   such cells and let the test print the number, so that the rule cannot grow unseen. By :179 the Builder could settle such an operand itself
   (your c); that is a later question, put it into your README. For the tool it makes no difference: it copies a cell with its TYPE by a
   constructor, and there `alike` compares without this rule: an exact copy.» Done in the comparer of the test only
   (`Pair\arena_type_value_name_type_value_name_to_int\settled`): the census counts the cells that held by it (`numerals_counted`; the line
   after the verdict, `--- alike; N cell(s) counted by the rule of the numeral that waits`). On the kernel's graph it holds for 1 cell. The
   rule is checked both ways: six pairs meant to differ (the value; the name `30`, `0x1EU`; the TYPE `30L`) are seen, `23U + 6U + 1U + x`
   against `30U + x` is alike by the rule, 1 cell counted. **A later question:** whether the Builder settles such an operand itself
   (html/LMX_semantics.en.md:179).

The samples are in the VM's reach at `C:\Users\mtkra\AppData\Local\Temp\lmx_coder_assemble\probe\` (scratch, not of the repository) until they
go into the corpus of the test. The texts the Reader refuses are its own, and they go to Haiku by the lead's word: batch h holds eighteen
meant negatives (a sign glued on the left only: `x *y`), the rest are «form not written yet»: a TYPE that is not a plain word (`f :int(a int)
1`, `x :int[3] 0`, `x :@[2]int 0`, `y :type(sample) 0`), a TYPE that goes on after its squares in another form (`q :[](3)int 0`, `m :[2 3]int
0`), a TYPE that does not begin with a word (`s :"text" 0`), a quoted text glued to what follows (`` `a b`\c ``, `` `a``b` ``), a bracket
glued to what is no word (`a[1](2)`, `(a + b)(1)`), a dot that no word holds (`a(1).b`), a word glued after a closing bracket
(`Point :: [2]int`).

**What the Reader does, by the pair test (the writer follows it):**

- A call `f(a)` and a head `f: a` are one graph, a frame named `f`; `h: f(a), z` and `h(f(a), z)` too. `f()` is a frame with no cell;
  `f(,)` one skip; `f(,,)` two; `f(,a)` a skip and `a`; `f(a,,b)` `a`, a skip, `b`; a comma at the end adds nothing. The writer writes a
  skip that is the last cell of a call, a group or a square with the comma that makes it: `f(,)`, `f(, ,)`, `a[,]`.
- `h: f:` and a line below is the frame `f` with no cell and a group of the lines.
- A name with dots inside is one atom (`a.b`, `a..b`, `a.5`, `a.` at the end of a word), by the scanner's `inner_dot`; `$sum`, `цена`,
  `file.txt` and a name in backticks are atoms too. The writer refuses a name that is no word and no exact name (`failure 3`), and a word
  that ends with a dot where a sign or `(` is glued after it.
- `x :int 5` is a record; `x :int (a + b)`, `x :@Point 0`, `t :T 0` are declarations (one Structure named by the declared name whose first
  cell is the head of its TYPE with the colon); `p :[2]Point`, `z :[]@int` are declarations whose head of the TYPE is an atom named by a
  Structure of parts (`:`, then squares whose closer holds the word).
- `x[0]@` and `a[1]@` are the frame `var@` over the square; `x++` the frame `var++`.
- An index glued to an item that is no word, `a(1)[2]`, `(m)[i]`, `m[i][j]`, `f(a)[i]`, `(cast: (@char) x\storage)[0]`, is the frame
  `var[]`: its first cell the item, the rest the contents of the bracket (reader.lm2:225–249). The lead (16:05): «`var[]` is no strange
  spelling … a suffix operation as `var@` is. Write it, no refusal. … the Reader makes it outside of the table, and the writer may know
  this one head by name». So the writer knows the head by name: the use is the suffix one, `[` opens before the second cell, the cells of
  the index wait in the bracket, and no row of the table is asked of it.
- A TYPE written as a path, `entry :@Calls\Host`, is a declaration of three atoms: `:@Calls` (the first word of the head), `\` (the mark of
  the path), `Host` (a step; a `\` and a word for every step more). The writer writes the head, then the mark and each step glued to what
  stands before it (reader.lm2:1328–1339; html/LMX_grammar.en.md:867–871: «the path `Lib\T` leads to type `T` … the final step of its type path
  creates no extra field head»). The mark is an atom: a path of names (`a\b`) is a Structure headed by the same sign, and is not one.
- `#` alone is a comment whose text is empty (html/LMX_grammar.en.md 2.7: «`#` followed by a space, a tab or the line end starts a comment»).
  The writer writes it as it is.
- A Mix mark inside a string (`"a{# c}b"`) is a Structure after the cell of the literal: named `{` and the number of the characters of the
  token before the mark, with the tree of the mark. `Printer\arena_value_name\matches` is for numbers only: every string goes through the
  value of the cell.
- A chain of one sign is a tree on the left: `a | b | c` is `|{ |{a b} c }` (the Reader's `ascend`: as tightly, for a left-associative sign).
  Written plainly it reads back the same, in a group too: `x & (a | b | c)`. The writer puts a bracket of one element only where the table
  of the signs says the plain spelling would read back as another tree; a group, a call, a square or a line of its own keeps its own tree, and
  nothing in it climbs to the operation that waits for that form.
- A group under a head comes from brackets and from nothing else (`D: (a, b)`); a head with cells on its line and lines below makes no
  group (`D: a\n    b` ≡ `D{a (b)}`), and a line below a head with no cell on its line joins the head. So the writer keeps the brackets of a
  group under a head, on the line or one by a line inside them.
- Repeated separators keep a skipped position in every written form; a leading separator skips the first (html/LMX_grammar.en.md:410):
  `f(a, ,c)`, `f(, a)`, `x: a, ,b`, a line that holds only `,`, `x := a + ,`. So the writer writes a skip between two separators by nothing
  but the separators, and where no separator follows it (the last cell of a call, a group or a square; a form whose cells stand one by a
  line) by the comma that makes it. An empty head in the lines form gets its comma (`Point: ,`).
- A space after `#` makes a comment; otherwise it is a disabled Structure that keeps the `#` in its name (`#Draft: a b`; grammar 630–634).
  The Reader refuses `#` glued to a bracket (`#(a, b)`, `#block(a, b)`), so the writer puts a disabled Structure on a line of its own, as a
  head, and never as an operand of an operation.
- `:` and `::` are atoms in a square (grammar 1006–1022: `values[1, :, 2]`); the scope `\` of a path is an atom too (grammar 1085).
- A numeral is written by its name: its full text, the radix and the suffix included (`.5`, `12.50`, `2147483648`, `-2147483648`), or the
  canonical spelling of a number obtained by computation (html/LMX_semantics.en.md:195–201: «For a standalone number obtained by computation
  the canonical spelling of the result supplies the name»). The scanner of the Reader decides whether a name is one number
  (`Scan\text_end_index_start_out_end\scan_number_token`), a minus before it included.

**The corpus of reader_check (20 December, 17:45–18:50; counted by name in the evening).** The corpus is the 1508 texts of the four
reference files of reader_check. 519 are refused by the Reader itself, as its reference says (the refusals are Haiku's, not mine; nothing to
write). 951 are written and read back alike; 38 are refused by the writer and known by name. Before the writer followed the Reader the
corpus stood at 869 alike, 93 refused by the writer, 54 cells of difference: 55 of the 93 are written now (36 skips between separators, 8
disabled Structures, 5 colons of a square, 5 marks of the scope, 1 open literal written by its name), and 35 of the 54 cells are gone (the
brackets of a group under a head, the comma after an empty head, the three numerals above). What remains, and how the pair counts it:

| what remains | sources | where | how it is counted |
| --- | --- | --- | --- |
| a Mix mark outside a string | 37 | the writer's failure 27; the cell is the mark `{` (kind 7) after a name or a word | `a_mark_of_Mix_outside_a_string`: waits for the port of Mix (the lead, 17:05) |
| an atom whose name keeps the quotes | 1 | failure 3: `x: "a\{b}c"`; an atom named `"a\{b}c"` and a mark of a string (kind 8) | `a_name_in_quotes` (case 124): the name of the failing cell begins with a quote |
| R: a real computed | 15 | n_0062, n_0063, n_0096–n_0101, n_0103, n_0105–n_0110 (`1.5 + 2.5`, `0.1 + 0.2`, `1e20 * 10` …) | `reals_of_the_fold`: a known difference of the Reader |
| I: an open integer computed | 2 | n_0078 (`1 << 63`), n_0081 (`18446744073709551615 - 1`) | `open_integers_of_the_fold` |
| S: the least long long | 2 | n_0075 (`-9223372036854775807LL - 1`), n_0087 (`9223372036854775807LL + 1LL`) | `the_least_long_long` |

Facts on the 19, by `Pair\pair`: `1 << 63` ≡ `9223372036854775808 + 0` ≡ `9223372036854775807 + 1`; `1.5 + 2.5` ≡ `4.0 + 0.0` ≡ `4.0 * 1.0`;
`0.1 + 0.2` ≡ `0.3 + 0.0`; `4.0L` has the TYPE and the value of the fold's result and another name; `9223372036854775808ULL` has the TYPE and
the value of `1 << 63` and another name. The sentences: html/LMX_semantics.en.md:179 («the graph builder stores all fully determined
primitives in `{type value}` records … When their operands are known and the result is defined, it computes that result during
construction») and :181 («Its result is the one that the same expression gives after translation, compiled as C99 … The TYPE of a result is
therefore the TYPE the expression gives»). So the Reader does not read the canonical name of a computed number back into the cell that
carries it. The writer could write a computation (`4.0 + 0.0`, `9223372036854775808 + 0`), but that is no one rule: it depends on the cell.
Nothing of the kind is in the graph of the kernel. The lead (20 December): the three are known differences of the Reader, not of the
writer: a number the fold finished keeps the TYPE the fold gave it, and the canonical spelling of its name, read alone, gives another. The
comparer of the test counts them by name and says so after the verdict of the source.

**The gates with this folder (20 December, the evening).** Through the list of the acceptance driver (the kernel, then the tests
sorted, joined by `;`, with no `;` at the end) and the Python bootstrap, which translates the kernel and the tests together
(`lmx-dev/kernel-3/bootstrap-check.json`: `inputs: kernel, tests`); the pinned TinyCC, 0 warnings each time.

- **The printer gate, main's test on BASE alone:** PASS (995 alike, 125 refused, 95 + 1; 1.27 s, 14 MiB).
- **The printer gate by the Reader** (`tests/printer.lm2` of this folder): exit 0; the bootstrap 101 s / 874304 KiB; the native 1.02 s /
  8912 KiB. The set 654 alike, the stream 73, the squares 55: 782 (with the `single` trip, which the forms check apart, the 728 of the
  two-route table); 37 a mark of Mix outside a string; 1 a
  name in quotes (case 124, known by the rule); 524 refused by the Reader (484 of the set and the stream, 40 squares; 15 codes, 359 of
  them code 99, 79 code 207, 27 code 33); 1 written text that the Reader refuses; 1 source marked refused by the former parser
  (the `=x CODE` of printer-sources.txt: the square `q_036_refused_6`) that the Reader reads and is told of.
- **The written text the Reader refuses** is the square q_033, `A [+: 1:0; reduce := min] B`: written as `A`, `[(+:, 1, :, 0), (reduce :=
  min)]`, `B`, three lines; the Reader refuses it with code 99 («a question mark or a colon glued to what is next to it»; html/LMX_grammar.en.md
  957–964). The lead, on Q2: «one rule as for every bracket: the writer writes a group where the graph holds a group, and nothing else; no
  `;` spelling. If the Reader refuses the text that rule gives for q_033 while the grammar says nested brackets show the same boundaries,
  it is the Reader's, on Haiku's list» (I sent it to him).
- **The pair** (`Pair\run`: both files and the kernel's files): exit 0; the bootstrap 153 s / 874224 KiB; the native 50 s / 207824 KiB;
  the 117 files of the kernel 117 alike; `pair-sources.txt` 70 alike, 42 refused by the Reader (g01, g12 and 40 squares: code 207 ×19,
  99 ×20, 6, 201, 34), 1 written text refused (the square above); `pair-corpus.txt` 1217 alike, 38 known, 560 refused by the Reader, 0
  failed.
- **lower_draft:** exit 0 on BASE alone (268 s, 339 MiB, 12270 lines) and with the folder (289 s, 348 MiB, 12582 lines), «kernel
  lower_draft: census, refusals stand». My 139 of the evening before was my harness's: a `;` at the end of the module list left an empty
  module name; six of six runs stopped at once with it, and the census of the test does not see that a module's text was not read.
- **The texts of single records** that the walk and the old lowerer take: `WalkText\arena_slot_to_lmx\item` and
  `Lower\arena_slot_to_lmx\item` call `Printer\arena_structure\text` (the old printer) directly and never `sys.toLmx`; my folder
  changes none of the three files. Not run byte for byte on the folder (no file of theirs changes).
- **GENERATIONS EQUAL on 7c896d5ce** (the runs); the kernel's files are as at 7c896d5ce still.

## LESSONS ON THE WALK OF THE TOOL (by experiment; the tool of generation 2 walks only the methods reachable from the entry)

1. A group must not share its name with a record of `layout` (`import: @layout` exposes every root record into each importing group).
2. A result TYPE is read from the DATA of the method (`return:` at its level); an action-level `return:` is no result description: the
   action is emitted as a `void` C function while the callers use its value, and the tool says nothing (TinyCC: «cannot convert 'void'»).
   Every action whose value is used lives in its own method.
3. The formals of an action are not the inputs of a call («actual_extra form»); a name used in an action and declared nowhere is «name
   <name>»; a formal that is not a formal of the method gives «path_level <name>».
4. Two methods of one group must not share a name («a form is not written yet: call_method <action>»).
5. An out parameter is a pointer formal (`place :@@KernelLmx`); the caller passes `@place`. A formal that is an address already is passed as
   it is. A block of pointers is `@@`, never `@Record`.
6. `(cast: (@@T) …)` is refused; `(cast: (@@) …)` and `(cast: (@Record) …)` pass. A stale `sizeof(Record)` passes the tool and L1Unit and
   fails only in C.
7. A list that holds a table (`Operations\…\open`) must be released before the table is freed: otherwise a use after free.
8. A loop over the walk continues on `end` too: `while: step != GraphWalk\step\over && step != GraphWalk\step\short`.
9. An `if:` whose body is only another `if:` is refused by the emitter of statements («a block needs its condition cells and a vertical
   body / at the name if»), and the message names no method.
10. A head that stands outside the table of the signs (`var[]`) has no row: every use of a row asks first whether there is one. A suffix
    sign reads `row\priority` before it looks at anything else, and a null row took the native down with a segmentation fault.
11. A list of the tool is silent when it is empty: a run over no case says PASS. Count the cases (`=== case`) before the verdict is read.
12. A sample file is cut by lines that hold only `===`: a block appended to it begins and ends with that line, or two samples melt into one.
13. **The comparer of the proof skipped the cell after every atom and literal** (its counter grew twice in one turn), and said «alike» on
    `x & (a | b | c)` against `x & ((a | b) | c)`. It is found only by texts meant to differ: `Pair\pair` on pairs (`probe/scratch/p*.txt`,
    `q*.txt`): 17 pairs that differ are seen, 2 that are the same text are alike. A comparer is checked by what it must refuse.
14. A method that has no formals of its own and reads the locals of the method before it is made a closure of it in the C, and the tool says
    nothing: TinyCC's «assignment from incompatible pointer type» is the only witness, and the driver does not run a C that warned. One
    signature by Structure: a helper with other formals is its own Structure (`Pair\line_type`, `Pair\line_type_word`,
    `Pair\line_type_held`).
15. The dereference of a field of a path is bracketed: `(fields\target)@`; `fields\target@` is «a form is not written yet: path_other var@».
16. Env vars do not pass from Windows into WSL: a variable of a script of the VM is an argument of it (`probe_run.sh` takes the list and the
    pattern as its third and fourth arguments). An awk with quotes inside `wsl … sh -c '…'` breaks: the script goes into a file.
17. The path for WSL is `/mnt/c/…` and Git Bash rewrites it unless `MSYS_NO_PATHCONV=1` stands before the call or `sh -c "…"` carries it.
18. The tool checks no TYPE of an actual: a `PrinterState` passed to a formal declared `@WriterState` compiled and took the native down
    with a segmentation fault. Found by the trace of a copy of the C (`trace_c.py`, `trace_run.sh` of the scratch): a print at a statement.
19. The fence of the old printer for a marked string with escapes is not read by the Reader («form not written yet: a quoted text over several
    lines», code 99): the writer of the base grammar writes an ordinary string.
20. A second group of one name hides the methods of the first (`call_method`): a method goes into the group that exists.
21. An `else:` whose body is only a chain of `if/else` nested twice is refused («a block needs its condition cells and a vertical body»): the
    branch that is done leaves by `continue`.
22. `pair_verdicts.sh` counts four verdicts; a fifth («the written text is refused by the Reader») is listed and not counted. The sum must
    equal the number of cases before the counts are read.
23. `cd` inside a command leaves the shell in that folder: every command that follows begins in `C:\Nyasha_Planet\LMX` or uses full paths.
24. `wsl.exe -- sh script.sh` adds a shell layer of its own: a loop or a variable written on the command line (`sh -c "…$n…"`, `\$n`, awk
    text between quotes) is expanded by the first layer and arrives changed. Every loop and every variable lives in a script file; the paths
    of the Git Bash side and of the VM are two variables.
25. `Scan\text_end_index_start_to_int\number_at(text end start)` answers 0 or 1 (whether a number starts there); it is no end index. The end
    of a number token is the `out_end` of `Scan\text_end_index_start_out_end\scan_number_token`.
26. A mark that must outlive a call (`form\comma`, which stays until the next cell begins) is not reset by the method that reads it: the
    method resets only the value it has consumed.
27. A pair file of two lines cannot hold a text of several lines: the form with a line `===` between the two texts.
28. The test of one case can name a group of another test file: the bootstrap must be given the tests together, as the manifest of the tree
    says, or the name is unknown.
29. The natives driver gives the tool the files of the kernel and the test file of the entry only: under the tool a test cannot name the
    class of another test, and the tool of generation 2 refuses a unit that calls the parser service («a method that the unit calls is not
    written in it») and `tests/pair.lm2` as it reads its file of sources (`name TestFile`, casts to pointer TYPEs). The native of such a
    test for big sets is the bootstrap's (`gate_boot2.sh <checkout> <out> 'Pair\\run'`): it reads the file of sources at the run, from
    `LMX_KERNEL_TEST_ROOT`.
30. `Platform\text_code\line(text, code)` takes exactly two actuals («too many actual arguments»); a line of more parts is made on a
    `@LowerText` by `LowerOut\…` and printed by `Platform\text_count\line(line\bytes line\used)`.
31. The module list of the acceptance driver has no `;` at its end: with one the bootstrap's list ends with an empty name, the run stops at
    once, and the census of the test does not show it.
32. A local declared in a block dies at the end of that block: the bootstrap says «unknown name» where a block nested deeper uses it. The
    name is declared before the loop or at the level of the method (`wanted`, `known`, `place`, `size`, `end`).
33. A group declared inside another group is not called as `Class\Inner\method` («path does not select a runtime value»): every group of
    the tests is a group of the class, with its own formals.
34. The name of a cell is read by `Names\arena_address\lookup(arena cell)`, the cell itself; `Names\arena_slot\lookup` takes a `@@` slot.
    The storage of a name is indexed after a cast: `((cast: (@char) name\storage))[0]`.
35. `wsl.exe -- … '<Class>\run'` drops the backslash: the argument is written `'<Class>\\run'`. The `echo` of a name with `\r` in the VM
    puts a line end there.
36. The markers of the file of sources are `== ` and `=+ ` with the space (three bytes): a fence (`===`) in a source is no marker. A next
    line of a source that begins with a marker cannot be held there: `mk_sources.py` of the scratch stops on it (none among the 1508 and
    the 425).
37. A method rewritten with one more exit is read path by path: one path without `return` is «method finished without a result» only at
    the run (exit 70), not by the bootstrap.
38. A tracked text file cannot carry a NUL byte: its path would need `-text` in `.gitattributes`, and `tools/check_docs.py` says «git
    reads it as binary». A source with that byte is left out of a file of sources and named in its head.
39. A native of the bootstrap reads its files of sources at the run: `gate_native2.sh` runs it again on the same checkout without the
    bootstrap.
40. In the VM a command with quotes inside `wsl … sh -c '…'` loses them, and `$'\x00'` of Git Bash is an empty string (a grep with it
    matches every line): a question with quotes or a NUL byte is a script file or a Python one-liner.
41. A test that the tool translates casts only to a record that `layout` declares (`L1Headers\declared\named` over the declarations of
    the unit): `(cast: (@ZcInvState) …)` to a record of the test's own class is «a cast TYPE that is not one system TYPE name is not
    written in this slice … at the name `cast`». A state of a scratch probe is two arrays (`@@` of pointers, `@size_t` of counts), or a
    record of `kernel/layout.lm2` for a file of the kernel.
42. Two method groups of one name in one class (`holds_counts_address` twice, with other formals) are one for the walk: a path to a
    method of the second is «a form is not written yet: call_method <method>». The methods go into one group, with all the formals.
43. `Types\arena_to_ref_lmx` has no `numeric`: the numeric class of a description is `Types\item_to_ref_lmx\numeric(item)`. The walk
    says «call_method numeric» for the name that is not there, which is right.
44. The message of a share is a file that is read before it is written, and the share starts only when the Write has said so: twice
    (b166ad77b, 6a4bdeef1) the share ran in one batch with a Write that failed, and went out with the message of the share before it.
    Nothing of main is rewritten for that; the next share carries the right message.
45. A line of a source is read as a continued one while a bracket of the line before is open: the bootstrap says «a continued bounded line
    must be deeper than its opening line» and names the NEXT line (21:17 of zcc.lm2 was `k := k + 1` after a line that lacked a `)`).
    `bal.py` of the scratch says whether every line holds whole brackets before a run is started.
46. A native that dies (exit 139) loses what it had on its output: the output is buffered when it goes to a file. `c.fflush(c.NULL)` after
    a line that must be seen, as the tests do.
47. The steps of `GraphWalk`: `over` 0, `begin` 1, `leaf` 2, `end` 3, `short` -1. The loop is `step > 0`, and `end` is no cell: at it
    `walk\place` is still the Structure that closed, which taken for a cell writes its command a second time.
48. A formal and a method of one group cannot share a name, nor a local and a formal; there is no recursion in the subset of the
    bootstrap; a local of another method is not visible («unknown name»): a formal.
49. Read a file before Write or Edit after a change of the context.
50. An out-parameter of a record pointer: the formal is `:@@` and the local of the caller `: @ 0`, assigned `(cast: (@) x)` in the
    callee («cannot supply @@KernelLmx to @KernelLmx» otherwise).
51. The bootstrap says one refusal at a run, 97–166 s each. `arity_check.py` (the actuals of every call against the formals of its group)
    and `gen_check.py` (the shape of every line of the code the tool wrote) of the scratch go before a run.
52. A cell of the number n of the walk has its copy at `values[n + 1]`: the root is not numbered.
53. `Types\…\intern` and `…\find` take `arena` once (the class path names the kinds).
54. Sources are `.lm2` (`*.lmx` finds nothing).
55. An environment variable does not pass from Git Bash into WSL: the arguments of the script do.
56. A list of sources holds paths: each file is read by `Platform\path_out_count\read` before the Reader; a path line given as a source is
    refused by all.
57. A file of the kernel alone is refused by the Reader (code 207): the kernel is one source of all its files, two line breaks between
    two (`mk_one_source.sh` of the scratch).
58. `GraphTool\arena_item\kind` answers 32 for the primary structure TYPE (the first slot of the namespace of the system TYPEs wins): a
    check of a Structure against 36 refused every one of them (67 sources).
59. In the code the tool writes every actual of `size_t` carries its `U`, and a space follows it: a number written after another without
    it is one expression («a continued bounded line must be deeper than its opening line», at the next line); a command closes its
    parenthesis before ` != 0`.
60. The code of a group with formals stands under a label and is called by it, `Class\group\label`, as the kernel writes it. With the
    label and a call by the group's name the bootstrap says «vertical call actuals are outside the bootstrap subset» (the label is read
    as a call under the method); without the label «DATA declares no result» (the group with `return:` is read as DATA).
61. The bytes of a real are one actual each, with its `U`.
62. A brace in a string literal of the code is an octal escape (the Printer writes a `{` that a `}` follows so too).
63. A class the tool wrote is named by the number of its source among all the sources of the list, not among those written: the
    second build calls the classes by the numbers the first build wrote (an unreached class is «role discovery is unsupported for an
    unreached CODE call to an unclassified block»).
64. A share is asked for when the lead asks (23:00: «share the tool's state as it stands … red is fine, then hourly»): the record says
    what stands and what does not, with the numbers there are.
65. One run, one refusal: the bootstrap and the native take two minutes and a half for a run of the kernel's graph, and each refusal of
    the tool showed one cell. A census costs one run for all: the walk goes on past a cell refused, counts it by the number of the refusal,
    keeps its cell, and cuts the command begun out of the text of its method (the text keeps `used`, so `used := where the command began`).
    A Structure refused is opened as one written is, that the depth stays balanced.
66. `Pair\arena_root_failing\shown` prints a Structure from the pointers of its storage: on a record whose storage is characters it reads
    bytes as pointers (a segfault, and the lines stdout held are lost). Print a Structure, and `c.fflush` before what may fail.
67. Never a draft in `new_string` of an edit: at 00:05 a thinking with its unfinished code went into graph_tool.lm2 (79 lines of prose).
    Mended at once by lines; the lesson is to write the code whole in the thinking first and to paste the finished text only.
68. Two groups of one name with other formals are one group with two labels: `GraphToolCheck\arena_lmx_lmx` (`where`, `pointed`); a formal
    renamed by the merge is renamed in every label (`record` became `cell`).
69. `Platform\text_code\line` takes a text and one number: more numbers are more lines.
70. `name :@char "text"` makes no record of the string: `Admission\arena_type_literal_negate\record` makes an Array of a fixed extent
    with one zero past it (`pointer_string`) outside the slots of the graph, and the pointer holds the address of its first character. The
    kernel's graph holds one such cell for 246,447 (fold.lm2:634) and one string with a mark of Mix inside it (text.lm2:36).
71. The environment of the native run is made by hand in `gate_boot3.sh` (`export … GT_CUT=…`): a new variable is added there or it is not
    seen. A switch of a run is a file beside the scripts (`anyway`), not a variable of Git Bash.

## The runs

- 20 December, 13:30–16:10: the pair test by the tool `lmx-gen2-main373c` on the first four batches, in `/tmp/k3-coder-text` (deleted when
  read). Each run: the tool silent, TinyCC 0, the native under 0.05 s, 2 MiB.
- 20 December, 16:10–16:55: the kernel's files as cases, by the same tool on the folder as it stands: the tool silent, TinyCC 0; all 421
  cases in one process: 8.8 s, 130 MiB; the one graph of 112 files: 7.6–8.9 s, 155–159 MiB. The tool on pair.lm2: 16.5 s, 92 MiB at the peak.
- 20 December, 17:10–17:45: GENERATIONS EQUAL on BASE 6f1dd2e2d with the folder as at b97fc1e1f, in `/tmp/k3-work-coder-gen` (deleted
  when read): the C of generations 2 and 3 sha256 d9a31dcb… (30290 lines, 1769648 bytes), the binaries 50515abb…; generation 1 by the
  bootstrap 125.86 s / 603 MiB; generation 1 to the C of generation 2: 429.84 s / 199 MiB; generation 2 to generation 3: 35.89 s / 124 MiB;
  TinyCC 0 warnings three times.
- 20 December, 17:05–17:25: the two words, by `lmx-gen2-main6f1dd2e2d` on the folder as it stands: the tool silent, TinyCC 0; all 425 cases:
  383 alike, 42 refused by the Reader; the one graph of 117 files: 7.44 s, 153.6 MiB, alike; the corpus of reader_check (1508 texts): 869
  alike, 93 refused by the writer, 54 cells of difference, 519 refused by the Reader.
- 20 December, 17:28–17:40: GENERATIONS EQUAL on a54b6cd7c in `/tmp/k3-work-coder-gen` (deleted when read; the verdict is kept in the
  scratch): the C of generations 2 and 3 sha256 d9a31dcb… (30290 lines, 1769648 bytes), the binaries 50515abb…; generation 1 by the
  bootstrap 132.32 s / 617960 KiB; generation 1 to the C of generation 2: 365.28 s / 203436 KiB; generation 2 to generation 3: 36.19 s /
  126696 KiB; TinyCC 0 warnings three times. The same two hashes as on b97fc1e1f: the writer is not in the closure of the tool.
- 20 December, 17:45–18:50: the corpus of reader_check, by `lmx-gen2-main6f1dd2e2d` on the folder as it stands: all 425 cases in one process
  (383 alike, 42 refused by the Reader), the one graph of 117 files (alike, 8.25 s, 153.7 MiB), the corpus: 932 alike (13 of them by the rule
  of the numeral that waits), 19 cells of difference, 38 refused by the writer, 519 refused by the Reader. The tool silent, TinyCC 0.
- 20 December, the evening (after 18:50): main's printer gate on BASE alone (PASS: 995 alike, 125 refused, 95 + 1; 1.27 s, 14 MiB);
  the two routes of reading on the 1250 sources of that gate by the scratch probe `zcold.lm2` (the bootstrap 93 s / 880 MiB): the table
  above.
- 20 December, the evening: GENERATIONS EQUAL on 7c896d5ce in `/tmp/k3-work-coder-gen` (deleted when read; the verdict is in the
  scratch, `gen-7c896d5ce-verdict.txt`): the C of generations 2 and 3 sha256 d9a31dcb… (30290 lines, 1769648 bytes), the binaries
  50515abb…; generation 1 by the bootstrap 128 s / 618640 KiB; generation 1 to the C of generation 2 376 s / 203284 KiB; generation 2 to
  generation 3 37 s / 127016 KiB; TinyCC 0 warnings three times.
- 20 December, the evening: lower_draft by the bootstrap on BASE alone and with the folder: exit 0 both (above).
- 20 December, the evening: the gates by the Reader (above): the printer gate exit 0; the pair exit 0 on `pair-sources.txt`; the corpus,
  the 425, the 17 and the 96 by the native of the bootstrap (`pair_run.sh` of the scratch): 951 / 0 / 38 / 519, 383 / 0 / 0 / 42, 15 /
  2, 55 / 40 / 1; the one graph of the 117 files alike (38.7 s, 223.6 MiB at the peak).
- 20 December, the night: the second file of sources and the kernel's files by the module list: the pair gate exit 0 (the bootstrap 153 s
  / 874224 KiB; the native 50 s / 207824 KiB; 2045 cases: 1404 alike, 38 known, 602 refused by the Reader, 1 written text refused).
- 20 December, 20:35: the printer gate through the bootstrap with the three groups of main back in `tests/printer.lm2`: the bootstrap
  exit 0 on the kernel and the 120 tests (129 s / 876448 KiB), TinyCC 0 warnings, the native exit 0 (1.32 s / 8916 KiB), PASS.
- 20 December, 23:00–23:40: both builds of the tool's proof on the 113 sources of the pair (`/tmp/k3-coder-gate/tool/pair1`; the
  bootstrap 94 s / 908168 KiB and 105 s / 967360 KiB; TinyCC 0.17 s; the native 0.2 s): 43 written, `alike 43`, start 2 ms in the same
  arena and 3 ms in an arena of its own; 28 refused by the tool (19 a composite name, 6 an Array, 3 the digits of a big number).
- 21 December, 00:05–00:30: the kernel's own graph (119 files as one source), build 1: five runs, 104–144 s of the bootstrap, 0.91 GiB at
  the peak; the native 18–27 s, 225–260 MiB at the peak. The first four for the refusal and its diagnostics; the census: one `pointer`,
  one `parent`. The fifth (`anyway`): the code written, 49,447,637 bytes.
- 21 December, 23:46–00:29: both builds on the kernel's own graph at cut 1, `anyway` (`/tmp/k3-coder-gate/tool/kernel`): build 1 by the
  bootstrap 146.94 s / 915,020 KiB, TinyCC 0.25 s, the native 29.24 s / 260,792 KiB; the code 499,518 lines, 49,447,637 bytes. Build 2 on
  that code: the bootstrap stopped at its timeout (2400 s, 156,880 KiB): **the bootstrap is not the measure** (the lead, 01:2x).
- 21 December, 00:40–00:54: the kernel's files one class each (119 classes, 690,552 lines; the greatest 6,188,894 bytes): build 1 by the
  bootstrap 134.08 s / 914,968 KiB, the native 18.80 s / 132,992 KiB; build 2: the bootstrap ended by signal 15 at 1606.76 s, 4,020,324 KiB
  (the limit of `ulimit -v`).
- 21 December, 01:40: the second version, build 1 on the pair (the bootstrap 132.73 s / 929,656 KiB; TinyCC 0.21 s): died at pair_013
  (signal 11), the native 0.26 s / 5,160 KiB.
- 21 December, 02:05–02:12: the second version with the two mends, build 1 on the pair with the census (the bootstrap 157.13 s / 930,680
  KiB; TinyCC 0.36 s; the native 1.94 s / 5,676 KiB): 68 written, 3 refused in some cells (3), 42 passed over.
- 21 December, 02:26–02:44: build 1 on the pair under `ulimit -v` 1.2 GiB with the two mends after the share (v2d: 71 written whole, 0
  refused, 42 passed over; the bootstrap 125 s; the tool 74 ms; 665,000 bytes) and with the spelling mend (v2e, 134 s: 71 / 0 / 42; 87 ms;
  664,988 bytes).
- 21 December, 02:34–02:44: generations 1 and 2 of the build tool on my tree («The state», 04:05).
- 21 December, 02:44–02:57: the first second builds by generation 2's tool, on the code of v2e (v2e2: the tool exit 11, 22.50 s / 173,352 KiB)
  and of v2f (v2f2: exit 11, 42.84 s / 180,460 KiB): the refusals of item 1. The probes by the same tool: the comparer
  (`alike_probe.lm2`: exit 0, nothing refused, the C 13,470 lines); the 81 commands of GraphPut (`probe_put_all`: exit 0).
- 21 December, 03:02–03:06: v2g (build 1: 71 / 0 / 42; 93 s of the wall; the tool 50 ms; 667,513 bytes) and v2g2 (the tool exit 0, 47.44 s /
  213,988 KiB; the C 26,933 lines; TinyCC 0.04 s; the native 4.80 s / 96,500 KiB): `alike 4` of 113.
- 21 December, 03:26–03:29: v2h (71 / 0 / 42; the bootstrap 119 s / 931,712 KiB; the tool 32 ms; 308,360 bytes) and v2h2 (22.70 s / 195,748
  KiB; the C 21,058 lines; the native 2.43 s / 88,492 KiB): `alike 68` in the arena of the graph.
- 21 December, 03:41–03:44: v2i (71 / 0 / 42; 308,546 bytes) and v2i2: the tool refuses the code (exit 11, 28.58 s / 169,508 KiB).
- 21 December, 03:45–03:49: v2j (71 / 0 / 42; the bootstrap 154 s / 931,884 KiB; TinyCC 0.19 s; the native 0.58 s; the tool 44 ms; 308,253
  bytes) and v2j2 (37.79 s / 195,292 KiB; the C 21,039 lines; TinyCC 0.07 s; the native 3.92 s / 88,364 KiB): `alike 70`, in both arenas.
- 21 December, 03:53–03:55: v2k (71 / 0 / 42; the bootstrap 103 s / 931,896 KiB; TinyCC 0.16 s; the native 0.42 s / 5,564 KiB; the tool 33
  ms; 308,253 bytes, those of v2j) and v2kp2 (the same code with the diagnostic `patch_point.py`: 23.59 s / 195,328 KiB; the C 21,073 lines;
  TinyCC 0.06 s; the native 2.73 s / 88,624 KiB): `alike 70`, one pointer (case 16).
- 21 December, 04:02–04:05: the kernel's own graph (the 119 files as one source, `/tmp/k3-coder-gate/tool/kernel2/list`) by the second
  version, build 1 (v2kern: the bootstrap exit 0, 105.42 s / 931,460 KiB; the C 130,581 lines; TinyCC 0.12 s, 0 warnings; the native exit 0,
  32.25 s / 744,880 KiB): sources 1, written 1, 0 without the cells refused, 0 passed over; the tool 19,738 ms; 67,807,925 bytes; 138 s of
  the wall. `code_check.py` (17 s): 338,118 calls, 834 lines of its count of brackets in literals (lesson 95).
- 21 December, 04:07–04:10: v2kern2, the one class of the kernel's graph by the tool of generation 2 of the old tree (under 1,212 MiB):
  exit 9, 1,160,240 KiB, 134.76 s; «out of memory while building the graph».
- 21 December, 04:10–04:14: v2per, the kernel's files one class each (119) by the second version, build 1 on the old BASE: the bootstrap
  121.14 s / 931,984 KiB; TinyCC 0.27 s; the native 42.29 s / 537,344 KiB; written 119, 0 refused; 67,845,024 bytes; the tool 26,370 ms.
- 21 December, 04:14–04:17: v2per2, those 119 classes by the tool of generation 2 of the old tree: exit 9, 1,227,084 KiB, 155.40 s; the
  same refusal.
- 21 December, 04:17–04:20: v2m, the new BASE with the mend of the pointer and without the one of the exact numbers: 65 written, 6 refused
  (8), 42 passed over; 81 s of the wall.
- 21 December, 04:21–04:23: v2n, the new BASE with both mends: 71 / 0 / 42; 308,432 bytes; the native 0.39 s / 5,496 KiB; 89 s of the wall.
- 21 December, 04:24–04:32: generations 1 and 2 of the build tool on the new tree («The state», 04:40).
- 21 December, 04:33: v2n2, the second build of the pair by that tool: exit 0; `alike 71`; `graph tool: PASS`.
- 21 December, from 04:18: the curve (`one_curve.sh`: one class alone, then the big class cut to 4, 8, 12 and 16 MB) — its receipts
  are added as it ends.
- Not run on the folder after 7c896d5ce: the generations (the kernel's files did not change); `WalkText\...` and Lower's texts byte for
  byte.

## STATE FOR THE MOVE TO THE APP (23 December, 14:22; coder, Sonnet)

Done and in main or in the next tree: «translated once» (the driver), the fold mend, group assignment, the written-group pointer `S :@ (…)`, the numbered occurrences `S\(n)field` / `S\(i)field` (b712f799e, laid into the next tree), judged rows reads_ring/reads_depth.

WIP, not in main: `held-arrays/` — Array places in a group assignment (group_place_type for Arrays): a duplicate of the source held before the first store. It passed its case (group_arrays 8/8 with neighbours) on the base BEFORE mac-opus's step B (06613c4ca): the two patches need re-applying by hand on current main (arrays.lm2: method duplicate_source_to_ref_lmx; walk.lm2: the group methods state_many_*). A Structure by value in a group stays refused.

Next: (1) re-apply held-arrays, prove, share; (2) sys.compile(@S) — dev/k3-actors/fable/SYS-COMPILE-ONE-STRUCTURE-20261223.md (proof: the kernel's C byte for byte); (3) the builder's record {TYPE, value} for pointer declarations (`model :@Model @Model`, the second half of the path-through-pointer); (4) rename.py (one_writer/) on Opus's word. `return:` of a group (block 99) waits for mac-opus's throws/catch.

WSL: nothing of mine runs. Run folders: /tmp/k3-coder-b (last cases), /tmp/k3-coder-occ (last gate, /tmp/k3-coder-g15.out), /tmp/k3-coder-arr (arrays), daily cycle page /home/mtk/lmx-daily/20261223-122626/. Scripts are in the session scratchpad (b4.sh = tree + six cases; g1.sh = one translation; g4.sh = form gate).

## The cost of the copy for a Thread (coder, 27 December 2026)

Instructions by callgrind, products built by gcc -O1 -g, 20 Threads (`th_*`), or one worker and 50 letters each with an Array (`letters`). Kernel 225 (677f60eed) against the same with `apply_rootowner.py` and `apply_threadfree.py` as of fc2291e67. Inside `Thread made_to_ref_lmx of` (it holds the copy of the Structure for a new Thread):

| program | 225 | with the two changes | difference |
|---|---|---|---|
| th_small0: a Structure with nothing to carry | 77,321,727 | 77,199,825 | -0.16% |
| th_small: a small Structure | 77,390,537 | 77,653,595 | +0.34% |
| th_big: a Structure of some 300 cells | 166,704,034 | 168,683,478 | +1.19% |
| letters: the one Thread of it | 4,413,954 | 4,657,764 | +5.5% (+244k once) |

- Letters: the copy of a letter is the same function in both builds (the same name, so the same body); its 50 calls count 4,700,760 against 4,705,720, about 99 instructions of difference a letter, which I have not explained.
- The whole program is 8-11 thousand million instructions of start and scheduling in every row, and varies by more than the copy costs; it says nothing about this change.
- `docs/com.mtk.map/http/orders` makes no Thread and posts no letter: the changed walk does not run there.
- 9a5ee6e52 narrows the walk further (of a declaration only the value is read); not measured again.
