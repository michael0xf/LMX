# AUTHOR-SET: the 92 «decide» cases and the README items (H25)

Report only. Nothing under `tests/` was changed; every check was read-only over the repository, and scratch scripts stayed in the session scratchpad. Read at HEAD `49b31af43` (main). The author decides what changes.

Anchors: `G` = `html/LMX_grammar.en.md` (line numbers checked against the file); `R` = the 6 December rule in `work_plan.md` (anchor `parser-semantic-closure-20261206`, rule items at lines 223 = rule 1, 225 = rule 2, 226 = rule 3, 229 = rule 4, 232 = CODE calls and same-level return); `K` = `docs/spec/kernel-implementation.en.md`.

## Summary for the decision

1. **Count.** `expectations.json` has 556 records for 499 paths (494 current, 5 imported; 109 with exit 1). The README (lines 3 and 21) says 531 records for 474 inputs. The 25 extra records came from two later commits (section 1).
2. **The four «refused» names with exit 0.** The grammar accepts three of them (`empty_colon_then_statement_refused`, `empty_end_other_target_refused`, `nested_record_empty_ping_refused`), so their names are wrong. `graph_refused_unclosed` is refused by the grammar, but its exit-0 records are partial readings (`need-more`), and no whole-file record exists (section 2).
3. **Recorded expectations that disagree with the grammar and the 6 December rule.** `blank_16_level_jump_without_blank_refused` (recorded refused; rule 1 and G l.384 accept it). The tree of `empty_end_other_target_refused` (recorded trailer role; rule 4 makes `end` an ordinary node).
4. **Recorded refusals that agree:** `group_shallow_line_refused` (G l.360, l.410–412) and the three `quotes_unclosed_*` cases (G l.219, l.999).
5. **Points the grammar text does not settle.** A backslash followed by a space: `trans_anonymous_structure_quoted_names` line 14 and `expr_deref_mix` lines 32, 34, 36. G l.929–931 admits only a name or a square region directly after `\`; whether a spaced `\` is an operator token (G l.637) is not stated.
6. **Refused by the grammar, not recorded:** `invalid_deref_target` (`\: 1` at line 5; G l.929–931 and G l.737–751 for heads) and `expr_str_fence` (`end: main` at column 4 at line 91, after the structural `---` at column 0 on line 34 closed `main`; G l.360 if an established level means a level currently open).
7. **Imported sources (55).** The partial check finds no violation in 51 of them. 44 of the 55 have no entry in `imported_revision_2026-12-01/pending.json`, so for them the «pending» status is only the cohort-level statement. Keep-or-retire is the author's decision; the grammar gives no P0 ground for retiring the 51.

## 0. Method and limits

- Read: `tests/parser/current/expectations.json` (556 records: `path`, `exit`, `authority`, `stdout_exact` or `stdout_file`, `diagnostic`); `call_data_revision/pending.json` (51 CURRENT_PENDING, 1 RETIRED); `imported_revision_2026-12-01/pending.json` (81 cases: 56 CURRENT_PENDING, 25 REMOVED_RULE); `prefix_revision_2026-12-01/pending.json` (133 cases: 105 CURRENT_PENDING, 28 RETIRED_RULE); `data_frames/pending.json` and `dynamic_binding/pending.json` (cohort-level, `NOT_RUN`); the 92 sources; `tests/parser/README.en.md`; `G`; `R`.
- Mirror check: the SHA-256 of each `data_frames` and `dynamic_binding` source against its canonical example under `docs/spec/examples/`. All 24 are byte-identical, and the recorded hashes match.
- Partial structural check (scratch, not committed): bracket and quote balance (G l.187–259), blank line inside an open bracket (G l.528, l.997), backslash that is not a path step (G l.929–931), dedent to a level that is not open (G l.360). Calibration on the 493 recorded records under `current/`: 84 disagree with their exit codes. The main causes are Mix regions (K l.144 gives Mix its own local root), dotted notation, and rules the check does not implement (for example a two-level dedent inside brackets). So the check is used only to flag a specific violation, never as the P0 verdict.
- Not run: the accepted P0 syntax check (`lmx-dev` `check:syntax`). Its closure has no permit (`service_status`, 07 December). The verdicts below are therefore derived from the grammar text, with the partial check as support.

## 1. README count mismatch

| source | records | distinct paths | current paths | imported paths | exit 1 records |
|---|---|---|---|---|---|
| `tests/parser/README.en.md`, lines 3 and 21 | 531 | 474 | 469 | 5 | not stated |
| `tests/parser/current/expectations.json` now | 556 | 499 | 494 | 5 | 109 (447 exit 0) |

35 paths have more than one record. History of `expectations.json` (record and path counts per commit):

| commit | date | records | paths | change |
|---|---|---|---|---|
| `3938a5165` | 2026-12-01 | 531 | 474 | the state the README describes |
| `5d2d70c2e` | 2026-12-03 | 532 | 475 | `[test] Check P0 segments and the arguments of all four call spellings`: +1 |
| `7d2c6538b` | 2026-12-04 | 556 | 499 | `[helper] The strings task, part one`: +24, all `quotes_*` paths, including the three `quotes_unclosed_*` cases of section 3 |
| `4cbd9db42` | 2026-12-05 | 556 | 499 | `[helper] Strings, part two`: no change in count |

The README header says «reviewed 2026-12-02»; the 25 extra records were added after that review, by the two commits above. Nothing in the README was edited after 1 December.

## 2. The four «refused» names with exit 0

| case | records (exit) | recorded output | grammar verdict | name | agreement |
|---|---|---|---|---|---|
| `empty_colon_then_statement_refused.lmx` | 1 (0) | `f` with an empty body, `g` with atom `1` | accepted: `f:` with no deeper line has an empty body (G l.317); `g` is a sibling (G l.301) | wrong | exit and tree agree; name disagrees |
| `empty_end_other_target_refused.lmx` | 1 (0) | `f` with `Tail cutter trailer spelling="end"` holding `h` | accepted: `end: h` at level 0 is an ordinary Frame, sibling of `f` (G l.472; R l.229) | wrong | exit agrees; tree disagrees (trailer role removed by rule 4); name disagrees |
| `graph_refused_unclosed.lmx` | 2 (0), `lines` and `chunk` | `GRAPH-PARTS … need-more 3` and `need-more 1`: partial readings | refused: `f(` is not closed by the blank line at line 4 (G l.528) and an open bracket at the end of the text is an error (G l.999) | right | the records show only partial reads; no whole-file refused record exists; the exit-0 status does not express the verdict |
| `nested_record_empty_ping_refused.lmx` | 1 (0) | `c` with `ping` (empty) and `field` = 1 | accepted: empty `ping:` (G l.317); the fence at level 0 closes the tail of `c` (G l.441) | wrong | exit and tree agree; name disagrees |

Diagnostics for the other explicit records: `blank_16…` 13@5:1; `group_shallow…` 13@3:5; `quotes_unclosed_double…` 4@1:4.

## 3. The 92 cases

Numbering follows the case table of `author-cases.md` (rows at lines 90–536). «Recorded» gives the status from the expectation file or from a pending entry.

### 3.1 Explicit records (cases 1, 29, 30, 31, 32, 88, 90, 91, 92)

| no. | case | recorded | expected outcome (grammar and 6 December rule) | agrees? |
|---|---|---|---|---|
| 1 | `blank_16_level_jump_without_blank_refused.lmx` | exit 1, diagnostic 13@5:1 (line 5) | **accepted.** The dedent from `d` (level 3) to `E` (level 0) decreases through several levels; it completes the intervening blocks and follows an established level (G l.384, l.387; R l.223). The recorded refusal is check 16 of 2026-11-20, which rule 1 replaces. The decide question (does rule 1 accept any dedent) is answered by G l.384 and R l.223. | **no** |
| 29 | `empty_colon_then_statement_refused.lmx` | exit 0; tree `f` (empty), `g` = 1 | **accepted** (G l.317, l.301). | exit and tree yes; name no |
| 30 | `empty_end_other_target_refused.lmx` | exit 0; tree has `Tail cutter trailer spelling="end"` under `f` | **accepted**, with `end: h` an ordinary Frame at level 0 (G l.472; R l.229). The tree must show `end` as a field of the root, not a trailer. | exit yes; tree **no**; name no |
| 31 | `graph_refused_unclosed.lmx` | two graph records, exit 0, `need-more` (partial) | **refused** at the blank line (G l.528) and at the document end (G l.999). The decide question (is the unclosed call bracket an error at EOF) is answered yes. | name yes; exit 0 not a verdict; no whole-file record |
| 32 | `group_shallow_line_refused.lmx` | exit 1, diagnostic 13@3:5 (line 3) | **refused.** Inside a bounded form the same source-level rules apply (G l.410–412). After the first body line (column 8), the line at column 4 returns to an indentation that is not an established level (G l.360). The decide question (does a dedent close the group) is answered no: a bounded group closes only at its matching `)` (G l.410–412). | **yes** |
| 88 | `nested_record_empty_ping_refused.lmx` | exit 0; tree `c` with `ping` (empty) and `field` = 1 | **accepted** (G l.317, l.301, l.441). | exit and tree yes; name no |
| 90 | `quotes_unclosed_double_refused.lmx` | exit 1, diagnostic 4@1:4 | **refused.** A block closes only at exactly N matching quotes (G l.219); text lines and blank lines inside it are contents (G l.219–225); an open quote at the end of the text is an error (G l.999). The decide question (does the optional explicit close extend to quoted blocks) is answered no: R l.223 makes explicit markers optional, but a quoted block has its own closer. | **yes** |
| 91 | `quotes_unclosed_n80_refused.lmx` | exit 1 | **refused**, as case 90. The run is 80 quotes, admitted (3 ≤ N ≤ 80, G l.219). | **yes** |
| 92 | `quotes_unclosed_single_refused.lmx` | exit 1 | **refused**, as case 90 (single quotes, G l.219). | **yes** |

### 3.2 `call_data_revision` (cases 2, 3, 4)

Pending entries exist and their `current_source_sha256` matches the files. Status `CURRENT_PENDING`, `NOT_RUN`.

| no. | case | expected outcome | agrees? |
|---|---|---|---|
| 2 | `t233_c02_group_depth2_bare_return.lmx` | **accepted.** The bare `return` at level 2 is an ordinary item beside the group `@@(Model):` inside `run`. It has no trailer role and continues the surrounding CODE (G l.501; R l.226, l.232). | no output recorded |
| 3 | `t233_c04_group_plain_bare_return.lmx` | **accepted**, as case 2, with `(Model):`. | no output recorded |
| 4 | `t237_a06_nodes_positions_lines.lmx` | **accepted.** `return: int` (level 1) is a DATA description; `return: 0` (level 2) is CODE in `run` (G l.501; R l.226). `end: run` (level 1) and `end: Owner` (level 0) are ordinary Frames at their own levels (G l.472; R l.229). The case itself says the expectation is to be regenerated. | no output recorded (regenerate) |

### 3.3 `data_frames` (cases 5–16) and `dynamic_binding` (cases 17–28)

All 24 files are byte-identical to their canonical examples (`docs/spec/examples/data_frames/*.lm3`, `docs/spec/examples/dynamic_binding/*.lm3`), and the recorded hashes match. `registered_in_current_expectations` is false for `dynamic_binding`, and both cohorts are `NOT_RUN`. So there is no recorded output to compare. The expected P0 shape is given below.

| no. | case | `return` / `end` lines (line:column) | expected outcome | agrees? |
|---|---|---|---|---|
| 5 | `data_frames/001_own_and_retained_outer` | return 3:4, 5:8, 7:8, 9:12, 12:12, 19:8, 23:8, 27:8; end 13:8 (`end: write`), 14:4 (`end: Deep`) | mirror identical. Each `end:` is an ordinary Frame at its written level (G l.472; R l.229); return items keep their written places (G l.501; R l.226) | no output; mirror yes |
| 6 | `data_frames/002_multiple_depths` | return 3:4, 24:8; end 9:16, 10:12, 14:12, 15:8, 19:8, 20:4 | as 5 | as 5 |
| 7 | `data_frames/003_sibling_branches` | return 3:4, 28:8; end 8:12, 9:8, 12:8, 13:4, 18:12, 19:8, 22:8, 23:4 | as 5 | as 5 |
| 8 | `data_frames/004_recursive_own_data` | return 3:4, 6:8, 11:16, 14:16, 15:12, 20:8; end 16:8, 17:4 | as 5 | as 5 |
| 9 | `data_frames/005_independent_activations` | return 3:4, 12:8, 15:4, 19:8; end 7:8, 8:4 | as 5 | as 5 |
| 10 | `data_frames/006_inactive_intermediate` | return 5:4, 8:8, 12:4, 16:12, 18:16, 26:8; end 19:12, 20:8, 21:4 | as 5 | as 5 |
| 11 | `data_frames/007_code_local_isolation` | return 3:4, 5:8, 12:4, 15:8, 18:4, 24:8, 27:4, 29:8, 32:8 | return items at written places (G l.501; R l.226) | as 5 |
| 12 | `data_frames/008_raw_graph_modifiers` | return 4:4, 7:8, 10:4, 18:8 | as 11 | as 5 |
| 13 | `data_frames/009_primitive_graph_records` | **none** (no return, end or fence) | mirror identical; no return or end rule applies. The classification «return words» is wrong for this file | no output; mirror yes |
| 14 | `data_frames/010_root_without_data` | **none** | mirror identical; the classification «return words» is wrong for this file | no output; mirror yes |
| 15 | `data_frames/011_repeated_argument_binding` | return 4:4, 6:8, 11:8, 16:8, 20:8 | as 11 | as 5 |
| 16 | `data_frames/012_code_local_and_raw_record` | return 2:4, 4:8, 9:8 | as 11 | as 5 |
| 17 | `dynamic_binding/001_typed_own` | return 3:4, 6:8, 9:4, 13:8 | mirror identical; return items at written places (G l.501; R l.226) | no output; mirror yes |
| 18 | `dynamic_binding/002_computed_formal` | return 3:4, 5:8, 8:4, 11:8, 14:4, 17:8 | as 17 | as 17 |
| 19 | `dynamic_binding/003_computed_local` | return 2:4, 6:8, 9:4, 13:8 | as 17 | as 17 |
| 20 | `dynamic_binding/004_external_place` | return 8:4, 12:8 | as 17 | as 17 |
| 21 | `dynamic_binding/005_lexical_and_default` | return 4:8, 6:12, 10:4, 12:8, 15:4, 18:8, 21:4 | as 17 | as 17 |
| 22 | `dynamic_binding/006_unmarked_missing` | return 3:4, 5:8, 8:4, 11:8 | as 17 | as 17 |
| 23 | `dynamic_binding/007_source_write_permission` | return 4:8, 6:12, 9:12, 12:4, 15:8, 18:4, 21:8 | as 17 | as 17 |
| 24 | `dynamic_binding/008_frame_value_binding` | return 3:4, 5:8, 9:4, 14:8, 18:4, 20:8, 23:8 | as 17 | as 17 |
| 25 | `dynamic_binding/008_fused_update` | return 12:4, 16:8, 23:4, 26:8 | as 17 | as 17 |
| 26 | `dynamic_binding/009_fused_assignment` | return 5:4, 9:8 | as 17 | as 17 |
| 27 | `dynamic_binding/009_uninit_graph_write_rejected` | return 4:4, 8:8 | as 17 | as 17 |
| 28 | `dynamic_binding/010_matrix_bridge_models` | return 14:4, 23:8, 28:4, 40:8, 44:4, 59:8 | as 17 | as 17 |

### 3.4 `prefix_revision_2026-12-01` (case 89)

| no. | case | expected outcome | agrees? |
|---|---|---|---|
| 89 | `named_signature_reference.lmx` | **accepted.** `PairSignature :: (…)` declares a signature: «Only `::` declares signatures» (`tests/parser/README.en.md` line 15); heads are G l.737–751. `return: int` at lines 1, 6 and 11 are DATA descriptions (G l.501 for DATA; R l.226). `return: right * 10 + left` (line 8) returns from `encode`. `return: chosen(left := 2; right := 7)` (line 14) returns from `demo`. The value is 7 × 10 + 2 = 72, which is the pending `expected_property`. Entry status `CURRENT_PENDING`, sha matches. | no output recorded; consistent |

### 3.5 `imported_revision_2026-12-01/src` (cases 33–87)

Columns: `pending` = entry in `imported_revision_2026-12-01/pending.json` (matched by the original path, `tests/parser/imported/…`); `ret/end/fence` = counts of return, end and `---` lines at the structural level; `partial` = result of the partial check. Default verdict: **accept** (partial check passes; G l.501 and l.472 for return and end, G l.441 for `---`, R l.225, l.226, l.229).

| no. | case (file prefix `01-old-worked__tests__` or `02-lingvamyxa__…`) | pending | ret/end/fence | partial | expected outcome | agrees? |
|---|---|---|---|---|---|---|
| 33 | `repeat_head_groups` | yes, CURRENT_PENDING | 2/2/0 | pass | accept | pending, no output; property («return checks retained») consistent with R l.226 |
| 34 | `short_form_body_after_inline_return` | yes | 2/0/0 | pass | accept | as 33 |
| 35 | `t1` | yes | 4/8/0 | pass | accept | as 33 |
| 36 | `t2` | yes | 3/12/0 | pass | accept | as 33 |
| 37 | `trans_anonymous_structure_quoted_names` | no | 6/2/0 | **spaced backslash, line 14** | undecided: `\` followed by a space is neither a path step (G l.929–931) nor established as an operator (G l.637) | no record |
| 38 | `trans_array_reference_quoted_formal` | no | 4/1/1 | pass | accept | no record |
| 39 | `trans_c_surface_call_parens` | no | 6/6/0 | pass | accept | no record |
| 40 | `trans_c_surface_compact` | no | 2/5/0 | pass | accept | no record |
| 41 | `trans_c_surface_variable_expr` | no | 2/2/0 | pass | accept | no record |
| 42 | `trans_contextual_literal_none_ok` | yes | 2/2/0 | pass | accept | as 33 |
| 43 | `trans_getenv_index_probe` | no | 8/2/0 | pass | accept | no record |
| 44 | `trans_index_bracket_spaces` | no | 2/2/0 | pass | accept | no record |
| 45 | `trans_index_semantic_nested` | no | 7/2/0 | pass | accept | no record |
| 46 | `trans_l2_table_module_c_surface_prefix_collision` | no | 2/4/0 | pass | accept | no record |
| 47 | `trans_l4_generic_table_key` | yes | 2/3/0 | pass | accept | as 33 |
| 48 | `trans_multiline_paren_expr` | no | 2/2/0 | pass | accept | no record |
| 49 | `trans_nested_call_namespace` | no | 6/2/0 | pass | accept | no record |
| 50 | `trans_parser_managed_abi` | no | 20/1/0 | pass | accept | no record |
| 51 | `trans_parser_thread_registry_isolation` | no | 2/1/0 | pass | accept | no record |
| 52 | `trans_registry_default_lookup` | yes | 2/4/0 | pass | accept | as 33 |
| 53 | `trans_registry_empty_join` | yes | 2/4/0 | pass | accept | as 33 |
| 54 | `trans_registry_multicolumn` | yes | 2/3/0 | pass | accept | as 33 |
| 55 | `trans_registry_none_cell` | yes | 2/5/0 | pass | accept | as 33 |
| 56 | `trans_registry_view_parity` | yes | 2/10/0 | pass | accept | as 33 |
| 57 | `trans_value_field_dot` | no | 2/5/0 | pass | accept | no record |
| 58 | `02-lingvamyxa__l1src__make` | no | 56/2/10 | pass | accept | no record |
| 59 | `…__l1__expr_arg_segments` | no | 10/1/2 | pass | accept | no record |
| 60 | `…__l1__expr_binop_unary_arg` | no | 5/1/1 | pass | accept | no record |
| 61 | `…__l1__expr_c_surface_reference` | no | 16/1/2 | pass | accept | no record |
| 62 | `…__l1__expr_cast` | no | 7/1/1 | pass | accept | no record |
| 63 | `…__l1__expr_cast_bound` | no | 6/1/1 | pass | accept | no record |
| 64 | `…__l1__expr_deref_arg` | no | 5/1/1 | pass | accept | no record |
| 65 | `…__l1__expr_deref_assign` | no | 8/1/2 | pass | accept | no record |
| 66 | `…__l1__expr_deref_call` | no | 6/1/1 | pass | accept | no record |
| 67 | `…__l1__expr_deref_mix` | no | 13/1/2 | **spaced backslash, lines 32, 34, 36** | undecided, as case 37 | no record |
| 68 | `…__l1__expr_deref_read` | no | 4/1/0 | pass | accept | no record |
| 69 | `…__l1__expr_field_arg` | no | 6/1/1 | pass | accept | no record |
| 70 | `…__l1__expr_inc_arg` | no | 12/1/1 | pass | accept (suffix positions such as `counter++`: G l.637–653) | no record |
| 71 | `…__l1__expr_index_arg` | no | 5/1/1 | pass | accept | no record |
| 72 | `…__l1__expr_index_call` | no | 8/1/2 | pass | accept | no record |
| 73 | `…__l1__expr_index_deref` | no | 6/1/1 | pass | accept | no record |
| 74 | `…__l1__expr_index_inc` | no | 6/1/1 | pass | accept | no record |
| 75 | `…__l1__expr_mix_anchor` | no | 8/1/1 | pass (braces inside quotes are contents) | accept | no record |
| 76 | `…__l1__expr_nested_call` | no | 8/1/2 | pass | accept | no record |
| 77 | `…__l1__expr_parens` | no | 7/1/1 | pass | accept | no record |
| 78 | `…__l1__expr_str_fence` | no | 19/2/3 | **dedent to a closed level at line 91 (`end: main`, column 4)** | **refused** if an established level means a level open at that point (G l.360); the structural `---` at column 0 (line 34) had closed `main` (G l.441). The author decides | no record |
| 79 | `…__l1__expr_str_quoted` | no | 7/1/1 | pass | accept | no record |
| 80 | `…__l1__expr_str_triple_args` | no | 11/2/2 | pass (line 36: a 4-quote run is contents, G l.219–225) | accept | no record |
| 81 | `…__l1__expr_str_triple_double` | no | 13/2/2 | pass (C escapes in ordinary quotes, G l.187–203) | accept | no record |
| 82 | `…__l1__expr_str_triple_single` | no | 12/2/2 | pass | accept | no record |
| 83 | `…__l1__expr_strict_slash` | no | 12/1/2 | pass | accept | no record |
| 84 | `…__l1__integer_add` | no | 2/1/0 | pass | accept | no record |
| 85 | `…__l1__invalid_deref_target` | no | 2/1/0 | **`\: 1` at line 5, a backslash followed by a colon** | **refused**: a backslash must be followed by a name or a square region (G l.929–931); a head is built from names, `@`, `[]` and groups (G l.737–751). The name («invalid») agrees | no record |
| 86 | `…__l1__quote_run` | no | 2/1/0 | pass (the one-line `"""` runs are valid, G l.219–225) | accept | no record |
| 87 | `…__l1__shift_ops` | no | 4/1/0 | pass | accept | no record |

For the 44 files marked «no» under `pending` (cases 37–41, 43–46, 48–51, 57–87), the status «accepted (pending)» in `author-cases.md` rests on the cohort-level statement; they are not registered in `imported_revision_2026-12-01/pending.json`. The `02-lingvamyxa` files (58–87) have no entry at all.

## 4. Classification problems found

1. `data_frames/009_primitive_graph_records` and `010_root_without_data` are classified «canonical data-frame example with return words». Neither file contains a return, end or fence line.
2. Cases 37–41, 43–46, 48–51, 57–87 (44 files) have no entry in `imported_revision_2026-12-01/pending.json`. Their «pending» status comes from the cohort-level statement only.
3. Case 1 cites check 16 of 2026-11-20 as its authority. Rule 1 (`work_plan.md` l.223) and G l.384 supersede it.
4. Case 30's recorded tree shows a trailer role, which rule 4 (`work_plan.md` l.229) removes; its tree needs regenerating, not only its name.
5. Case 85 is classified `decide` with «keep as P0 input or retire». The grammar already refuses its backslash (G l.929–931), so its recorded expectation, if one is written, should be a refusal.

## 5. Decisions left to the author (no change made here)

- Case 1: whether the 2026-11-20 refusal of a level jump stays. The grammar accepts it under rule 1.
- Cases 29, 30, 88: names say «refused»; the grammar accepts them. Rename, or change the expectation.
- Case 31: add a whole-file refused record, or treat the chunk records as the expectation.
- Case 30: regenerate the tree with `end` as an ordinary field.
- Cases 37 and 67 (four lines): whether a spaced backslash is an operator token (G l.637) or a refused path step (G l.929–931).
- Case 78: whether `end: main` at column 4 after the structural `---` at column 0 is a refusal (G l.360 with «established» as «open») or accepted.
- Case 85: keep as a refusal case, or retire.
- The 44 imported files without a pending entry: register them or retire them.

## 6. Sources (checked by line)

- `html/LMX_grammar.en.md`: §1.4.1 l.187–216 (ordinary quotes, C99, unescaped newline l.203); §1.4.2 l.217–257 (N-quote block, closes at exactly N, l.219; contents l.219–225); §1.4.3 l.258 (block text with `=` fences); §2.1 l.284–303 (colon form opens body at N+1, l.301); §2.2 l.304–329 (empty `f:`, l.317); §2.4 l.355–400 (levels: l.360 dedent to an established level, l.383 increase by more than one, l.384 decrease through several levels, l.387 decrease closes intervening blocks); §2.5 l.410–431 (bounded forms, l.410–412); §2.6 l.432–447 (structural boundaries; l.434 end and return retained as fields; l.440 decrease to an established level; l.441 `---`; l.443 EOF); §2.6.2 l.470–486 (`end: head`, l.472); §2.6.3 l.487–505 (return in DATA and CODE, l.501, l.503); §2.6.4 l.506–530 (blank lines, l.508, l.524, l.528); §3.2 l.637–653 (operator tokens); §4.1 l.737–752 (heads); §6.1 l.927–957 (path steps, l.929–931); §7.2 l.993–1018 (nesting, l.995, l.997, l.999).
- `work_plan.md`: anchor `parser-semantic-closure-20261206` l.207; rule 1 l.223; rule 2 l.225; rule 3 l.226; rule 4 l.229; CODE calls and same-level return l.232.
- `docs/spec/kernel-implementation.en.md`: Mix is a separate document with a local root, l.144.
- `tests/parser/current/expectations.json`; `call_data_revision/pending.json`; `imported_revision_2026-12-01/pending.json`; `prefix_revision_2026-12-01/pending.json`; `data_frames/pending.json`; `dynamic_binding/pending.json`; canonical examples under `docs/spec/examples/`.
- `lmx-dev/redesign/haiku/parser-port/author-cases.md`: case table (lines 37–767) and counts (lines 768–789; 92 decide, 83 of them accepted pending).

## 7. Corrections after H26 (commit 7dcd68f18)

- **Case 31 (`graph_refused_unclosed.lmx`).** The file has no blank line. The bracket `(` opened on line 2 at column 5 is still open at the end of input, so the refusal is at the end of input (G l.443, l.999). Sections 2 and 3.1 said «blank line at line 4», which was wrong. A whole-file refusal record with diagnostic `5@2:5` was added under the Slice 1a rule (code 5 at the first opening bracket left without its pair). The two graph records are kept.
- **Counts.** After H26, `expectations.json` holds 557 records for 499 paths. The added refusal record makes 557, not 556.
- **Renames in H26** (names said refused, expectation exit 0): `blank_16_level_jump_without_blank_refused` became `blank_16_level_jump_without_blank` (its expectation changed to exit 0, so it was renamed by the same rule as 29, 30 and 88); `empty_colon_then_statement_refused` became `empty_colon_then_statement`; `empty_end_other_target_refused` became `empty_end_other_target`; `nested_record_empty_ping_refused` became `nested_record_empty_ping`. Sections 1 to 3 use the old names.
- **Case 32 (`group_shallow_line_refused.lmx`) is not settled.** My H25 verdict («refused») read «established level» as a column (line 4 is not an established column). Decision 6 for case 78 reads levels by count (a line at a shallower column after a deeper body line is a sibling at the same level). Under that count reading, G l.410–412 admits a line deeper than its opener, so case 32 would be accepted. The two cases have the same shape. Flagged to the lead; no expectation was changed.
- **The 44 imported cases without an entry** are now registered in `imported_revision_2026-12-01/pending.json` under `grammar_expectations`: 41 accept, 2 undecided (cases 37 and 67, spaced backslash; the former P0 decides), 1 refuse (case 85; no diagnostic code assigned). Their exact trees are not derived.
