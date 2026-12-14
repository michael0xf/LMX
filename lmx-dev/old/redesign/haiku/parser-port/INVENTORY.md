# P0 parser port: inventory of the old code (H21)

Report for H21 from Opus (stage 2 of the work plan: the old lm2 parser is ported under the clarification of
6 December, [work_plan.md](../../../../work_plan.md#parser-semantic-closure-20261206)). Report only: no source was edited.
Read on the main checkout at `origin/main` 0c5fad2de and later; the sources audited are unchanged since then.

Scope: `selfbuild/src/l2src/p0_parser.lm2` (8705 lines), `p0_own.lm2` (321), `p0_scan.lm2` (305), `p0_text.lm2` (109);
the modules they call; the author's set `tests/parser/current` with its two READMEs.

Rule used to classify (6 December, [work_plan.md](../../../../work_plan.md#parser-semantic-closure-20261206), rules 1–4):

1. An explicit close of a block is not required in any context, CODE included. A dedent of any number of levels closes the nesting.
2. A `---` line of 3–80 dashes keeps its role as an explicit structural boundary.
3. `return` has no trailer role. It acts where it is written: in CODE it returns the result, in DATA it describes it.
4. P0 keeps `end` as an ordinary node. Its handling belongs to the semantic consumer of its context, MIX included.

How the figures were made: five read-only passes (module map; small files and entry points; trailer and closing logic;
author's cases; old-form counts). A figure marked **checked** was re-counted by grep or re-read in the source in this
session. A figure marked **estimate** comes from a script heuristic of one pass and was not re-derived.

## Summary

| § | Subject | Result | Detail |
|---|---|---|---|
| 1 | Module map | `p0_parser`: 311 definitions (249 `fn`, 62 `sub`), 276 `end:` lines (checked). `p0_own` 25 rows, `p0_scan` 16, `p0_text` 15 | [p0-module-map.md](p0-module-map.md) |
| 2 | Entry points, records, dependencies | 57 P0 names used from outside; 30 record types written; one former-kernel name used, **missing** in the draft | §2 below |
| 3 | Trailer and closing logic | 55 sites: 31 change, remove or decide; 24 keep. One source line (7125) needs indenting. The `until` decision is open | [trailer-sites.md](trailer-sites.md) |
| 4 | Author's parser set | 726 case files: 588 unchanged, 46 change, 92 decide | [author-cases.md](author-cases.md) |
| 5 | Old forms the new semantics does not admit | 5327 `fn:`, 195 `sub:`, 26542 `return:`, 4934 `end:` (checked) | §5 below |

## 1. Module map

The full tables, with line ranges and purpose, are in [p0-module-map.md](p0-module-map.md).

- `p0_parser.lm2` header: five predefs (`l1src/p0.h.lm1`, `l2src/p0_own.h.lm1`, `l2src/p0_text.h.lm1`,
  `l2src/p0_scan.h.lm1`, `l2src/lmx_language_words.h.lm1`). Its header comment also requires that
  "the existing L3 ABI writer must provide the three activation scratch records" (lines 1–3). Not checked against the draft.
- 311 definitions and 276 `end:` lines (checked). The 35 definitions without an `end:` line (marked † in the map)
  have their body end where the indentation returns, as the map records it.
- Sections follow the file's own `# Original:` and `# ----` comments: 198 in `p0_parser`.

## 2. Entry points, outputs and dependencies

**How P0 is called.** 57 names are called from outside the four files: 713 call sites in 36 code files (subagent count;
791 twin sites in the L1 trees are excluded because they define the same names).
- Whole source: `lm_p0_parse_bytes`. File: `lm_p0_parse_file` (reads with `c.fopen` and `c.fread`, `p0_parser.lm2` about 7722–7739)
  and `lm_p0_parse_file_observed`. Streaming: `lm_p0_parse_begin`, then `lm_p0_parse_append`, then `lm_p0_parse_continue`
  (with `lm_p0_stream_wait_place`).
- Reading the result: `lm_p0_document_root`, `lm_p0_document_mutable_root`, `lm_p0_document_diagnostic`. Release:
  `lm_p0_document_destroy`. Dump: `lm_p0_dump_alloc`, `lm_p0_free`. Kind names: `lm_p0_node_kind_class_name`. Type lowering: `lm_p0_lower_types`.
- Callers: the self-build (14 files of `selfbuild/src/l2src`, 19 of the names); the L1 driver `l1src/l1trans.lm1`; the L1 twin
  `l1src/parser.lm1`; `l1src/printTree.lm1`; older root `l2src/parser_*.lm2`; tests in `l2src/tests/`,
  `tests/parser/current/imported_revision_2026-12-01/src/*.lmx`, and `tests/vm/patha/*_main.c`.

**Records P0 builds** (writer = a function that assigns `base\field`; checked against the map pass):
- Output tree: `LmP0Document` (root, diagnostic, arenas, source), `LmP0Node` (kind, flags, span, as, marks),
  `LmP0Span` (line, column, offset, length), `LmP0NodeAs` (structure, frame or atom), `LmP0Structure`
  (first field, last field, field count), `LmP0Field` (value, next), `LmP0Frame` (head, body), `LmP0Trailer`
  (spelling, body, flags), `LmP0Text` (data, length), `LmP0Diagnostic` (code, line, column, message).
- Allocation: `LmOwnArena`, `LmOwnPtrStack` (in `p0_own.lm2`).
- Parse state, not in the output: 14 record types (stream state and events, stacks, indent stack, layout and fence scans,
  pending delimiter and mix, disabled scan and state, boundary probe and row, field-parse loop frame, post-process frame).
- Dump: `LmP0Dump`, `LmP0DumpFrame`, `LmP0DumpScratch`, `LmP0FileScratch`.
- Total: 30 record types (10 output, 2 allocation, 14 parse state, 4 dump and scratch).

**Former-kernel APIs used by P0, mapped to the kernel draft** (`lmx-dev/kernel-draft/kernel`). This is every name that
P0 uses and that its own four files do not define:

| Name | Where P0 uses it | Provider in the draft now |
|---|---|---|
| `c.lmx_language_call_word` (defined in `selfbuild/src/l2src/lmx_language_words.lm2:22`) | `p0_parser.lm2:602`, one call, in `lm_p0_head_is_call` | **missing**. No call-word or language-word lookup exists in the draft (grep). The word `words:` at `retention.lm2:244` is a DATA field name, unrelated. The only caller is removed by rule 3 (see §3, rows 3 and 18 of the trailer table), so the port needs no provider. |
| predef `l2src/lmx_language_words.h.lm1` | `p0_parser.lm2:8` | same as above |
| predef `l1src/p0.h.lm1` and the other four predefs | `p0_parser.lm2:4–8` | headers of the former line, not kernel APIs |
| `c.LM_UNUSED` macro | `p0_parser.lm2:3115` | macro in the former header `l1src/p0.h:6`; a C macro |
| `lm_own_*` allocator family | defined in `p0_own.lm2`, a file of P0's own set | not former-kernel. Candidates in the draft: the `Arena` group (`arena.lm2`) and the `Memory` group (`memory.lm2`). The per-function mapping is **not done** here. |
| C library and C operators: `c.memset`, `c.memcpy`, `c.memcmp`, `c.memchr`, `c.strlen`, `c.calloc`, `c.realloc`, `c.free`, `c.fopen`, `c.fread`, `c.fseek`, `c.ftell`, `c.fclose`, `c.snprintf`, `c.isalpha`, `c.isalnum`, `c.isxdigit`, `c.sizeof` | many | C, not kernel APIs |

The callback parameters `delete_item` and `destroy_fields` are not APIs.

## 3. Trailer and closing logic

The 55 sites, each with file:line, class, what the code does, the rule it falls under and the required change, are in
[trailer-sites.md](trailer-sites.md). By class: (a) return, trailer roles and `until`: 21; (b) `end`: 10;
(c) multi-level close, refusals and counters: 11; (d) `---`: 13. Verdicts: 31 change, remove or decide (a 18, b 9, c 4);
24 keep (a 3, b 1, c 7, d 13).

Points that matter for the port, with the checks made:

1. **A source line must be indented in the port.** `selfbuild/src/l2src/p0_parser.lm2:7125` is `return: 1` at column 0
   (checked: the only column-0 `return:` in the four files). It is the final return of `lm_p0_colon_trailer_empty`
   (lines 7116–7125, body indented four spaces). Today the trailer rule attaches it to the function. Under rule 3 it becomes
   a top-level sibling and the function loses its final return.
2. **`until` is decided by the author (7 Dec, blog 7c1d2081c).** The parser gave `until` a trailer role
   (`lm_p0_legacy_trailer_role`, lines 393–394). Now `until` has no trailer role: its written form and level stay, and
   the loop's semantic consumer attaches the preceding block, as the consumer of `end` does. The trailer machinery
   (rows 9–12: lines 1046–1059, 5403–5492, 661–700, 6929–6938, 8629–8635) has no producer left and goes with the
   `end` and `return` rows. The row-level marks are in [trailer-sites.md](trailer-sites.md).
3. **Multi-level refusals to remove** (rule 1): `p0_parser.lm2:6785–6789` (main stream: "source level decrease must be one
   step unless a tail cutter is used", checked); `6120–6122` (disabled block, same text), `6168–6173` (diagnostic 22 at end
   of file, "unterminated disabled block") and diagnostic 13 at `5600–5602` for return and end targets (audit lines, not re-read).
4. **`end` is an ordinary node** (rule 4): `lm_p0_end_closes_empty_colon` (7140–7166), its chain (7169–7203) and its calls
   (2345 and 7506) are removed; the sources keep their `end:` lines as sibling closers for the semantic consumer.
   Count of `end: name` lines (checked): 335 in the five files (p0_parser 276, p0_own 25, p0_scan 16, p0_text 15,
   lmx_language_words 3).
5. **Keep:** dedent that pops several levels (1148–1167 and 3119–3162, already multi-level); bracket and blank-line rules
   (paired brackets, 3367, 3430, 4752–4760, 6260–6306); the `---` fence (validation 864–909, closure 5495–5533,
   stream 5744–5757, 7103–7113).
6. **Flagged, outside rules 1–4:** `LM_P0_LAYOUT_DELIMITER_STACK_LIMIT` is 256 (lines 1606–1625). Beyond it a delimiter is
   not pushed and the matching-closer check is skipped, without any diagnostic. That is a fixed ceiling, against the
   no-fixed-limits rule. Decision for the lead.

## 4. The author's parser set (`tests/parser/current`)

Full per-case table with classification and rule number: [author-cases.md](author-cases.md).

- 726 case files: 725 `.lmx` and 1 `.lm2` (checked by `find`); 132 of them in cohort subdirectories (subagent count).
- Classification: unchanged 588; changes 46; decide 92 (subagent count, spot-checked below).
- Recorded status: accepted 386, refused 102, mixed 6, pending without an exact output 232 (subagent count).
- The README (`tests/parser/README.en.md`) says the set "retains exact historical P0 expectations for unchanged inputs",
  which are "expected observations, not a new passing run", plus pending cohorts. Parser, build and runtime are marked NOT_RUN.
- **Count mismatch** (checked): `current/expectations.json` holds 556 records; the README says 531 records for 474 input files.
- **Names that say "refused" but record exit 0** (checked for all of them): `nested_record_empty_ping_refused`,
  `empty_end_other_target_refused`, `empty_colon_then_statement_refused`, `graph_refused_unclosed` (two graph records).
  All four are in the "decide" group.
- Expected outputs that contain `return` or `end`: 69 cases (subagent count). None contains `close`, `closed` or `unclosed`.

## 5. Old forms the new semantics does not admit

Counts over `selfbuild/src/l2src` (76 files, 173,100 lines), checked by grep unless marked:

| Form | Count | Files | Note |
|---|---|---|---|
| `fn:` definitions | 5327 | 74 | the new semantics has no function definitions (AGENTS.md) |
| `sub:` definitions | 195 | 28 | the same; 62 of them in `p0_parser` |
| `return:` lines | 26542 | 74 | ordinary return actions in CODE; the trailer ones are about 52 (estimate) |
| `end:` lines | 4934 | 65 | closers of `fn` and `sub` (estimate: 4762 for `fn`, 113 for `sub`) and of other blocks (estimate: 8) |
| `---` fence lines | 10549 | 68 | kept by rule 2; not a form to remove |
| Working-graph code (`lmx_graph_work_*`, `LmxGraphWork`) | 199 lines | 3 | checked: `lmx_graph_run.lm2` 192 (30 `fn:` definitions named `lmx_graph_work_*`), `l2_graph_tool.lm2` 4, `lmx_gc_graph.lm2` 3. Judged the working graph: `docs/spec/LMX_semantics.en.md:109` says the structure "that survived for months and was called the working graph must not exist" |
| Other graph-like records (`LmxGraphFrame`, `LmxWalkWork`) | about 145 lines | 5 | estimate; ambiguous, not counted |
| `until:` lines | 0 | 0 | `until` appears in 14 word tests only |
| `predef:` / `include:` | 437 / 83 | 74 | outside rules 1–4; not counted |

The subagent's split of `fn` and `sub` closers did not add up to its own totals (4926 with `end:` and 578 without, against
5327 `fn:`). The closer pair (4762 and 113) is used here as an estimate only.

## Open items for the lead

- `until`: decided by the author on 7 Dec (§3, point 2).
- The 92 "decide" author cases (§4). The count mismatch (531 against 556 records) and the four "refused" names with exit 0
  are the items for the lead at the top of [author-cases.md](author-cases.md).
- The fixed delimiter ceiling of 256 (§3, point 6): decided by the lead (H21): no fixed ceiling in the port; the stack
  grows, and a mismatch past any depth gets its diagnostic.
- The header's "three activation scratch records" from the L3 ABI writer: not checked against the draft.
- `lmx_language_call_word` has no draft provider. The port needs none if rule 3 removes its only caller.
- Nothing was run: no parser, translator or test suite. The verdicts come from reading the code, grep counts and the grammar text.
