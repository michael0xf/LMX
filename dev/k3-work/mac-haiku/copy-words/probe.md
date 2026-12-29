# Probe case 4 and neighbour rows: graph copy refusal words

Prepared 29 December 2026. Read-only: nothing was built, translated or run, and no kernel file or table was edited.

## Files

- `probe_case4.lm2`: the case-4 probe (start as copy_probe.lm2; see below).
- `neighbour-rows.tsv`: the header line and the 46 rows whose name starts with `copy_`, `graph_copy_` or `thread_`.
- `probe.md`: this expected-results note.
- Already in this folder before this run finished, not written here and not modified: `apply.py` (the words patch) and `edits.md` (its notes). Both are the source of the five sentences below.

## Sources

- The task path `.../t232g/../../tools/lmx_dev/acceptance_cases.tsv` does not resolve. The table used is `dev/k3-work/opus/base232/acceptance_cases-232.tsv` in the repository (the 232 table of `base232/232.patch`, 3642 lines).
- The table inside the 232 tree (`scratchpad/t232g/tools/lmx_dev/acceptance_cases.tsv`) has only 39 of these rows. It lacks `copy_empty_fxtwo`, `copy_empty_grown`, `copy_empty_handed`, `copy_empty_local`, `copy_empty_places`, `copy_literal` and `copy_of_call`, although their programs exist in that tree. The 39 shared rows are identical in both tables.
- Start forms: `dev/k3-work/mac/copy-fail/copy_probe.lm2` and `dev/k3-work/mac-haiku/copy-fail/adjacent.lm2` in the repository. The `090774407979` paths in the task do not exist.
- Patched kernel: `scratchpad/t232g` is the 232 kernel with the copy-fail mend (its `lmx-dev/kernel-3/kernel/arena.lm2` has `spare :size_t 16U`; the unpatched `scratchpad/t232` has none), plus the words patch `copy-words/apply.py`, which is not applied to any tree.
- Anchors: the five anchor lines of `apply.py` (graph_transfer.lm2 lines 661, 1259, 1289, 1292, 1332) match `scratchpad/t232g/lmx-dev/kernel-3/kernel/graph_transfer.lm2`. The script was not run.

## Probe (probe_case4.lm2)

- Group `Adjacent` with `import: @layout`, pointer field `hit :@byte 0`, `run`, and a `whole` method that is never run (its `sys.translate` keeps the start whole).
- `run`: arena and fresh arena as in copy_probe.lm2. Then `Adjacent\hit := arena\first\bytes + arena\first\capacity - 128` (inside the first chunk, not a record), then `GraphTransfer\source_destination_graph_eternal_roots\copy(arena fresh arena\program_graph 0)`.
- Exits: 2 setup (no arena, no program graph, or no first chunk; the first-chunk test is the one addition over copy_probe.lm2), 4 no fresh arena, 5 copy refused (`COPY FAILED` on stdout), 0 copy made (`COPY OK` on stdout), 7 whole method does not translate (never run).

## Expected results

- Patched tool (t232g plus apply.py): exit 5; stdout `COPY FAILED`; stderr exactly one line, the code 4 sentence below. `Platform\text\warn` writes the text and a newline to stderr after flushing stdout (`lmx-dev/kernel-3/kernel/platform.lm2`, warn).
- Path: the pointer leads into the source arena to nothing the copy holds, so repair refuses at line 661 with code 4 (apply.py edit 1). `env\pointers` then gives 1, `result := 0`, and the copy block at line 1292 prints the code 4 sentence.
- Current state: no tree holds the words. `graph_transfer.lm2` in t232g has no "the graph copy is refused" text, and writes nothing to stderr. The stderr line cannot appear until apply.py is applied. Exit 5 and `COPY FAILED` are expected, not observed.

## The five refusal sentences

From `apply.py` (`CODE_TEXTS`). Each is printed on stderr with `Platform\text\warn` when the public entry returns 0 and the code is set; the copy block is at line 1292, merged at 1259, copy_free at 1332.

- Code 1: the graph copy is refused: no memory or a record could not be taken
- Code 2: the graph copy is refused: an Array of Structures, strings or TYPEs cannot be copied
- Code 3: the graph copy is refused: a body of a method or its native row cannot be carried
- Code 4: the graph copy is refused: a pointer of the copied graph leads into the source arena to nothing the copy holds
- Code 5: the graph copy is refused: a shared branch under `independent` and `immutable` is not sound

A refusal that sets no code prints nothing (edits.md caveat 4): copy at 1274, 1277, 1287-1288, 1302, 1305 and 1315-1316; merged at 1234-1238 and 1249.

Caveats in edits.md that can affect the neighbour check:

- Line 408 (`context_value\copy` of an external Message or Thread) writes code 3, so it prints the code 3 sentence with the wrong words. The texts are the owner's and were left unchanged.
- Four outer code 1 writes (480-483, 548-551, 844-847, 854-857) overwrite a nested code, so a nested code 2, 3 or 5 refusal prints the code 1 sentence.
- Code 4 also covers the `fields\external` and `fields\materialize` conditions at line 660.

## Neighbour rows (46: copy_ 36, graph_copy_ 1, thread_ 9)

Column 4 is 0 in 16 rows and not 0 in 30 rows, in four groups:

- Translator refusals, `refused:11` (4 rows): `copy_path_shared`, `copy_path_other`, `copy_path_store`, `copy_path_read_refused`. Each prints the existing sentence "a path into a Structure written as a `copy`: take it into the frame first, `c :@ (copy(..))`" with an entry suffix. That sentence is not one of the five, so these rows must match exactly as before.
- Deliberate abort (1 row): `copy_zero_step`.
- Two-program row (1 row): `graph_copy_bytes`, expected `two:graph_copy_run.lm2:GraphCopyRun\run:0`. Green when both programs give their exits.
- Program exit values, not refusals (24 rows): copy_length 2, copy_write 6, copy_length_bare 2, copy_computed 8, copy_conditional 5, copy_conditional_other 4, copy_empty 5, copy_mid 227, copy_negative 8, copy_outside 2, copy_own 4, copy_reverse 82, copy_step 62, copy_frame_shared 7, copy_frame_other 8, copy_frame_store 33, copy_own_method 13, copy_empty_local 43, copy_empty_handed 77, copy_of_call 122, copy_empty_grown 30, copy_empty_fxtwo 114, copy_empty_places 43, copy_literal 175. Many of their notes repeat one unrelated slice note.

Rule for green rows: the exit equals column 4, and none of the five sentences above is printed. The four `copy_path` rows print only the translator sentence.

Existing abort sentences in `arrays.lm2` (not among the five; a green row must not print them either): "lmx: copy: there is nothing to copy from", "lmx: copy: the copy could not be made", "lmx: merge: there is nothing to copy from", "lmx: merge: the copy could not be made".
