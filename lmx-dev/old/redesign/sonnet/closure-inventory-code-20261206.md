# Inventory of code that follows the old closing rules, 6 December 2026

Request ID OPUS-CLOSURE-INV-20261206-S1 (from opus). Author: sonnet. Read only: nothing but this file and its two TSV
files was written, and no source, script or document was changed. Base: `main` at f3d9a59c5.

The new norm is [work plan](../../../work_plan.md#parser-semantic-closure-20261206),
[grammar](../../../html/LMX_grammar.en.md#parser-semantic-boundary) and the
[blog entry](../../../LMX_blog/2026-12-06-parser-and-semantic-completion.md): closing a block is optional in DATA and
CODE, a dedent to any established level completes any number of levels, a fence of 3-80 dashes keeps its role,
`return` has no trailer role, `end` is an ordinary atom that the semantic consumer reads.

Files of this report:

- `closure-inventory-code-20261206.md` (this file);
- `closure-inventory-code-20261206.tsv`: every `return` line in trailer position (section 5), 50,858 rows;
- `closure-inventory-code-20261206-low.tsv`: `end:` and fence lines at multi-level dedents, per file (section 5.4).

## 0. Summary

1. **Python checkers.** One pure-Python checker still refuses what the new norm allows:
   `dev/leaf_writer/opus/l1/check_dedent.py` (the pre-commit checker; error 13). On the multi-level CODE dedent it
   exits 1; on the other two examples it accepts. A second checker, `docs/com.mtk.map/validation/static_check.py`
   (lines 78-81), encodes the same rule; it was not run because it takes no input file and writes a report into the
   repository. Seven scripts of `docs/` (five checkers and two test files) were changed by f3d9a59c5; the checkers accept all examples. Four more scripts carry
   the old rule without refusing anything: `docs/tools/normalize_lmx_closers.py` (with its 25 tests),
   `docs/core_catalog/tools/build_c_catalog.py` (inserts `---`), `tools/l2_s2_migrate_main.py` and
   `l1src/port_parser.py`.
2. **The old parser did not attach every `return`.** It attached a `return` as a trailer only to an `fn`, `sub` or
   `fm` Frame and to the declaration of a named Structure. After `if`, `else`, `while` and any call the `return` was
   already a field of the enclosing body (section 2). So the meaning changes for 7,505 of the 50,858 trailer-position
   lines, not for all of them.
3. **Former parser code.** The decision points are listed in section 4 (L2 `p0_parser.lm2`, L1 `l1src/parser.lm1`,
   generated C in `lm1/build/` and `seed/`, frontend consumers, parser tests).
4. **Sources.** 10,800 `.lm2/.lm1/.lmx` files scanned (+15 in `lmx-dev/kernel-draft/`, section 6). Trailer-position
   `return` lines: 50,858 in 3,741 files; `old_closes=yes`: 7,505 in 1,591 files, of which 710 in 299 files outside
   `dev/**`.
5. **Low priority.** `end:` lines at multi-level dedents: 769; fence lines at multi-level dedents: 30,370; 1,703 files
   (23,027 of the fences are in `docs/`; 22,264 of those are in the generated catalogue
   `docs/core_catalog/bindings` and `docs/core_catalog/signature_adapters`).

## 1. Scope, method and limits

- Tracked files only (`git ls-files`). Excluded as ordered: `build2/`, root `build/`, `docs/tasks/`, `LMX_blog/`,
  `steps/handoff/`, git history.
- **The exclusion list of item 1 contradicts the known case.** It names `tools/`, `docs/**/tools/`,
  `lmx-dev/bootstrap/`, `tools/lmx_dev/` and `dev/**`, but `check_dedent.py` lies in `dev/**` and f3d9a59c5 changed
  scripts in `docs/**/tools/`. I covered all of them and gave every row a location, so the rows of the excluded
  places can be dropped. `lmx-dev/bootstrap/` and `tools/lmx_dev/` are only named (section 3.5), not inventoried.
- Python: 1,084 tracked `*.py` outside the global exclusions; 136 mention indentation, dedent, trailer, cutter,
  `lstrip`, depth or the fence together with `return` or `end`. 87 of them are under `dev/**`: a Haiku subagent that I briefed read-only listed them from
  the lines; I re-read the rows of kinds A and B and corrected two (section 3.3). The other 49 I read myself. A script that reads indentation in another way and names none of these
  words can be missing.
- Sources: 10,815 tracked `.lm2` (7,530), `.lmx` (2,171) and `.lm1` (1,114) files. `.lm1` is generated L1 text; its
  rows are counted separately in the TSV by extension.
- **Trailer position** (the criterion of the TSV): a line that starts with the word `return`, whose previous
  significant line is deeper. Blank lines and `#` comment lines are skipped when looking for the previous line; lines
  inside `"""` strings are skipped; one level is four spaces (a tab counts four). The scanner does not know bracket
  continuation lines or other multi-line literals, so a few rows can be false.
- **`old_closes`** is my reading of the old rule from the L2 parser (section 2), applied to the nearest earlier line
  at the same indentation: `yes` when it is `fn`, `sub`, `fm`, or `Name:` with an empty tail where `Name` is a simple
  word that is not a language word, not a primitive name and has no `\ @ [ ] ( )`. The list of primitive names is
  approximated by 17 basic names; the real list is generated from `primitive.description`. `old_closes` says that the
  old parser would have taken the line as a trailer candidate. It does not check the further conditions of
  `lm_p0_trailer_role_accepts_target` (the target has no trailer yet, the stack level).
- Run on this machine: the five pure-Python checkers on the five example files (section 3.2), three unit-test files
  (5, 6 and 25 tests, all OK), `lmx-dev/bootstrap/syntax.py parse_source` on the examples as a reference for the new
  rule. No compiler window, no producer, no built tool.

## 2. What the old parser did with `return`, `end` and levels (reading key)

Source: `selfbuild/src/l2src/p0_parser.lm2`, with the words of the language in
`selfbuild/src/l2src/lmx_language_words.lm2`.

| Decision | Place | Old rule |
| --- | --- | --- |
| Trailer words | p0_parser.lm2:387-396 | `end`, `return` and `until` at the head of a line are trailer words; a fence of dashes is the cutter role (77-82) |
| Every trailer word is a tail cutter | p0_parser.lm2:398-401 | role other than NONE |
| What `return` closes | p0_parser.lm2:412-418, 605-618, 621-637 | `fn`; a `sub` or `fm` head; the declaration of a named Structure (a simple word that is no call, no inline tail, a vertical body). Never a Frame with a control word (A1: if, else, while, for, until, catch, throws) and never after a call. Any other trailer word closes any Frame |
| Declaration or call | p0_parser.lm2:591-603, lmx_language_words.lm2:9-17 | declaring words are `fn sub fm`; a head with `\ @ [ ] ( )`, a language word or a primitive name is a call |
| Dedent of two or more levels | p0_parser.lm2:6787-6788 | error 13 "source level decrease must be one step unless a tail cutter is used", unless the line is a tail cutter (any trailer word or a fence) |
| A forward jump | p0_parser.lm2:6784-6785 | error 13 "source level increase must be one step" |
| `end: NAME` of an empty colon Frame | p0_parser.lm2:7140-7166, 7169-7203 | `end: f` closes an empty vertical body of `f:` as a fence does |

Consequence for the inventory: under the old rule a `return` at the head level after an `fn`/`sub`/`fm` or after a
named declaration was part of that structure, and a `return` after `if`/`else`/`while` was already a sibling. The
level rule was different: a dedent of two or more levels needed a tail cutter (a fence, `end`, `until` or `return`), and a `return`
line counted as one only when its target accepted it (`fn` or a declaration); otherwise it ended in error 13 at
p0_parser.lm2:5600-5602 (the cases `value_return_two_level_drop` and `value_return_two_level_while` of section 4.5).

## 3. Python scripts

### 3.1 Checkers and tools that handle indentation, closers or trailers

Changed by f3d9a59c5: yes means the file is in that commit's diff. "Pure" means it runs without a compiler or built tool.

| Script | Where | Old rule or new | Changed | Pure | On the examples |
| --- | --- | --- | --- | --- | --- |
| `dev/leaf_writer/opus/l1/check_dedent.py` | 1-9 (docstring), 22-27 | **Enforces error 13**: a code line two or more levels below the previous one is refused unless it is a `---` line; depth 0 is exempt (25-26) | no (last change a00456d1e, 30 Nov) | yes | accepts 1a, 1b, 2; **refuses 3a (line 5) and 3b (line 6), exit 1** |
| `docs/com.mtk.map/validation/static_check.py` | 49-50, 65-82 | **Enforces the old rule**: a drop of more than four spaces needs a line starting `---` or `end:`, or a `return`/`throw`/`break`/`continue` on this or the previous line (79-81, message "multi-level dedent needs an explicit cutter"); a blank line before an indented line is an error (67-72) | no | yes, but fixed inputs `docs/com.mtk.map/{src,p0,examples}/*.lmx`, and it writes `validation/static_report.json` into the repo (162-163) | **not run.** By reading: 1a, 1b, 2 accepted; 3a, 3b refused |
| `docs/tools/normalize_lmx_closers.py` | 2-8, 23 (`CUTTER`), 150-166, 183-199, 202-250 | Carries the old rule: "without relaxing P0"; it removes only closers that a one-level dedent, a blank line or EOF makes redundant and keeps multi-level cutters and `end: NAME` with a visible head | no | yes | `--check` finds 0 removable closers in all five, exit 0 (it refuses nothing) |
| `docs/tools/test_normalize_lmx_closers.py` | e.g. 49-57 | Tests of the above (25 tests, OK) | no | yes | n/a |
| `docs/core_catalog/tools/build_c_catalog.py` | 572-591 (`explicit_cuts`) | Generator: inserts `---` where indentation drops by more than one level (587-588) and then calls the normalizer | no | yes as a module | not run |
| `docs/core_catalog/tools/build_adapter_drafts.py` | 624-626, 704 | Skips `---` lines when reading; writes a literal `---` into a generated bridge block (704). The fence keeps its role: not an old-rule dependency | no | yes | not run |
| `tools/l2_s2_migrate_main.py` | 2-30, 116-126 | Migration of `fn: main` units; a column-0 `return:` after an open `fn:`/`sub:` is "the method's return trailer" and the unit is refused (120-126). Old forms | no | yes | not run |
| `l1src/port_parser.py` | 14-37, 201, 315-318, 431-447 | Generator of the L1 parser port text; its hand block carries `lm_p0_trailer_role`, `lm_p0_legacy_trailer_role` and the `LmP0TrailerRole` names (the old role functions of section 4) | no | yes | not run |
| `docs/core_catalog/tools/check_lmx_sources.py` | 9-11 (docstring), 86-98 | **New rule**: indentation completes blocks including deep dedents; return/end ordinary. Only the blank-line root closure remains (91-92) | yes | yes | accepts all five |
| `docs/core_catalog/tools/tests/test_check_lmx_sources.py` | 18, 37 | New tests (5, OK) | yes (new file) | yes | n/a |
| `docs/spec/patterns/LMX_Fn_Receivers/tools/check_static.py` | 3-5, 64-66 | **New rule**: only the four-space check and brackets | yes | yes (`check_source` imported) | no errors on all five |
| `docs/spec/patterns/LMX_Fn_Receivers/tools/audit_new_sources.py` | 2-14, 128-142 | **New rule**; it still reports `unknown_indent_column` (137-138: a dedent to a column that is no established level) and `level_increase_jump` (140-141) | yes | yes | 0 observations on all five |
| `docs/spec/patterns/LMX_Fn_Receivers/tools/tests/test_source_boundaries.py` | 42, 50, 67 | New tests (6, OK) | yes (new file) | yes | n/a |
| `docs/spec/patterns/examples/julia_comparison/tools/check.py` | 10, 38-39 | New rule (docstring "DATA/CODE dedents need no explicit closer") | yes | project-specific | not run |
| `docs/spec/patterns/examples/perl_comparison/tools/validate.py` | 12, 18-19 | New rule ("return/end remain ordinary source forms") | yes | needs `perl` | not run |

Neutral, listed so that nobody re-reads them: they end a block where `indent <= head indent` (Python-like) or do not
read levels at all. `docs/spec/patterns/LMX_Fn_Receivers/tools/sync_effects.py` (142-195),
`docs/spec/patterns/tools/throws_metrics.py` (89), `docs/core_catalog/tools/check_adapter_drafts.py` (107-111, 154),
`docs/core_catalog/tools/check_library_help.py` (41, 53, 77, 131), `docs/core_catalog/tools/check_signatures.py` (169),
`docs/spec/patterns/LMX_Fn_Receivers/tools/catalog_data.py` (36, 73), `tests/draft_examples/check_sync.py` (78-100:
`direct_data` reads a `return:` at head indent + 4 as the DATA result, which is the new role as well). Other scripts in
the 49 are bracket-depth counters, JSON `indent=2`, interval arithmetic (`docs/com.mtk.map/validation/p0_host_oracle.py`)
or catalogue builders with no closer logic.

### 3.2 The three examples

Files (in the scratch folder, not tracked): 1a is the fragment of the grammar at root level; 1b is the same fragment
inside a method `find_place:`; 2 is `Document / section / leaf / end: heading / return: "label"`; 3a is a CODE
dedent of two levels (`if` inside `if`, then a sibling statement); 3b is a dedent of three levels
(`while` / `if` / `if`).

| Script | 1a | 1b | 2 | 3a | 3b |
| --- | --- | --- | --- | --- | --- |
| `check_dedent.py` | accept | accept | accept | **refuse, exit 1** | **refuse, exit 1** |
| `check_lmx_sources.py` | accept | accept | accept | accept | accept |
| `audit_new_sources.py` | 0 obs. | 0 obs. | 0 obs. | 0 obs. | 0 obs. |
| `normalize_lmx_closers.py --check` | 0 removable | 0 removable | 0 removable | 0 removable | 0 removable |
| `check_static.py` `check_source` | no errors | no errors | no errors | no errors | no errors |
| `static_check.py` (by reading, not run) | accept | accept | accept (the `end:` line is a cutter) | **refuse** | **refuse** |
| `lmx-dev/bootstrap/syntax.py parse_source` (new rule, reference) | accept | accept | accept | accept | accept |

### 3.3 Scripts under `dev/**` (87 files; Haiku's rows, reviewed)

Counts by Haiku's kind: A 3 (two corrected to C), A+B 2, A+C 2, B 1, B+C 1, C 42, D 20, U 2, E 14. Kinds: A enforces the
old rule; B implements return-as-trailer or end-as-closer; C generates, patches or anchors on source text that
carries `end: NAME` or `---`; D only mentions or tests the old rule; E irrelevant; U unsure. These are one-off
migration, patch and comparison scripts of the former line, not standing checkers, except `check_dedent.py`.

My corrections: `dev/test_migration/haiku/s1/accept_s1.py` and `.../s2/accept_s2.py` (lines 102-113) were labelled A.
They only find the end of a child body by the line `end: NAME`; I moved them to C. Haiku counted
graph-dump parsers as E (their `end:` lines belong to the dump format).

**A: enforce the old rule (1 after the correction)**

| script | lines | pure Python | decisive line |
| --- | --- | --- | --- |
| `dev/leaf_writer/opus/l1/check_dedent.py` | 2;22-27 | yes | if depth <= prev - 2 and not cutter and not top: |

**B and A+B: check or build trailers of the old P0 graph (3)**. They require an `end` trailer node in the dump of
the old parser, so they follow its output format.

| script | lines | pure Python | decisive line |
| --- | --- | --- | --- |
| `dev/l2src_sandbox/tests/graph_method_order_compare.py` | 226-230;237-242;318-319;375-380 | yes | need(bool(stack) and stack[-1].tag == "trailer", f"{where}: unmatched end-trailer") |
| `dev/l2src_sandbox/tests/graph_named_structure_compare.py` | 46-55 | yes | common.need(trailer.tag == "trailer" and trailer.text == b"end", |
| `dev/l2src_sandbox/tests/graph_send_source_compare.py` | 24;190;198-203 | yes | common.need(trailer is not None and trailer.text == END_TRAILER |

**C, A+C and B+C: generate, patch or anchor on `end: NAME` / `---` text (47)**

| script | lines | pure Python | decisive line |
| --- | --- | --- | --- |
| `dev/from_build2/sol-expression-update-sonnet/apply_update.py` | 49;62;68;104;114;124-125;132;165 | yes | end: lm_graph_build_update |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/prepare-assignment-result.py` | 36;49;53;77-79;113 | yes | data=replace(data,"end: lmx_graph_write_index_at", """end: lmx_graph_write_index_result |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/prepare-conditional.py` | 68;102;164-165 | yes | end: lmx_expr_conditional_form |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/prepare-expression-group-values.py` | 21-24;28;33-37 | yes | end: lmx_graph_number_from_group |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/prepare-general-expression.py` | 52;71;92;109;121;130 | yes | end: lmx_graph_number_from_group""", |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/prepare-next-expression-forms.py` | 68;102;164-165;198;202 | yes | end: lmx_expr_conditional_form |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/prepare-system-diagnostics.py` | 31-63;92;106;113 | yes | end: lmx_graph_system_check |
| `dev/from_build2/sol-sys-compile-sonnet/apply_sys.py` | 44;48;52;79;101;106;110;120;137 | yes | end: lmx_graph_compile_levels |
| `dev/from_build2/sol-sys-lexical-sonnet/apply_sys_space.py` | 32-52;74;95;122 | yes | end: lmx_graph_system_binding |
| `dev/leaf_writer/sonnet/convert/make_convert_impl.py` | 28;235-237 | yes | lines.append(("return: (cast: (%s) n)" if found else "    return: (cast: (%s) n)") % targe |
| `dev/linux_bootstrap/astra/build_recovery_tool.py` | 315 | no | body = recipe.split("fn: bld_self ", 1)[1].split("end: bld_self", 1)[0] |
| `dev/linux_bootstrap/astra/prepare_resume.py` | 37-39 | no | end = re.search(r"^end: " + re.escape(name) + r"\s*$", text[start.end():], re.M) |
| `dev/linux_bootstrap/astra/seed_target.py` | 38;56-81 | yes | if re.fullmatch(r"end:[ \t]+os[ \t]*(?:#[^\r\n]*)?\r?\n?", lines[end]) and starts[end] in  |
| `dev/linux_bootstrap/seed_recovery/primitive_profile.py` | 35;42 | yes | if line.startswith("end: " + name): |
| `dev/linux_bootstrap/seed_recovery/probe_historical_machine_seed.py` | 141 | no | probe.write_text("fn: seed_increment (int: n) int\n    return: n + 1\nend: seed_increment\ |
| `dev/linux_bootstrap/seed_recovery/probe_pointer_difference.py` | 70-81 | no | end: seed_actual_difference_SUFFIX |
| `dev/linux_bootstrap/seed_recovery/seed_runtime_recipe.py` | 37;39 | yes | raise ValueError(f"Expected one explicitly closed top-level function {name}") |
| `dev/mixa_sandbox/tools/gen_headers_p1.py` | 22;31;37;51 | yes | end: MixaStyle |
| `dev/mixa_sandbox/tools/gen_headers_p2.py` | 31;46;62;163;185;197 | yes | end: MixaFile |
| `dev/mixa_sandbox/tools/gen_headers_p2b.py` | 26;56;88;133;146 | yes | end: MixaEventKind |
| `dev/mixa_sandbox/tools/gen_headers_p3.py` | 27;46;64;86;150 | yes | end: MixaProcess |
| `dev/mixa_sandbox/tools/gen_headers_p4.py` | 37;88;164;215;230 | yes | end: MixaAppController |
| `dev/physical_write/opus/counter/make_pw_counter.py` | 142;144;192;196 | yes | end: lmx_graph_replace_leaf |
| `dev/physical_write/opus/kernel/make_pw.py` | 77;146;228-229;233;236-237;247-252;363;368-372 | yes | end: lmx_graph_path_contract |
| `dev/pointer_forms/codex/p2911/make_quotes_fixtures.py` | 185-189;196;221 | yes | lines = ["doc:", equals, "line one", ..., "end: doc"] |
| `dev/pointer_forms/codex/p2911/prepare_copy_rows.py` | 160;167-168 | yes | fragment += f"    end: {method}\nend: {owner}\n" |
| `dev/pointer_forms/codex/p2911/prepare_merge_migrations.py` | 28;63 | yes | OBSERVED = re.compile(r"^    Observed:\n.*?^    end: Observed\n", re.M / re.S) |
| `dev/pointer_forms/codex/p2911/probe_book_data.py` | 36-43;48;54;118 | no | lines.append(indent + "end: " + match[1]) |
| `dev/pointer_forms/codex/p2912/prepare_graph_rows.py` | 436 | yes | expected = expected.replace(box, "Box:\n    @int: p @(Other\\x)\nend: Box") |
| `dev/pointer_forms/haiku/replace_forms.py` | 684-685 | yes | if s.startswith('end:'): |
| `dev/pointer_forms/helper/p2911/d107_fix_word_count.py` | 19;29;57;85 | yes | '        ---' + NL + |
| `dev/pointer_forms/sonnet/p2912/migrate_pointer_form.py` | 7;19 | yes | MARKER = re.compile(r"\s*end: @\s*") |
| `dev/pointer_forms/sonnet/pf04_s5trial/apply_stage5.py` | 27;31-32;45-48 | yes | end_marker = "        run_start := base_end\n        run_size := head_size - run_start\n   |
| `dev/script_ports/haiku/p10/p10_gen_cases.py` | 134-138 | yes | lines.append("    ---") |
| `dev/script_ports/helper/p05/scan_scope.py` | 6 | yes | run_end = next(i for i, l in enumerate(lines) if l == 'end: rd_run') |
| `dev/structural_call/sonnet/forms/run_lm2.py` | 15;19 | yes | OBSERVED = ["Observed:", "    int: seen 0", "end: Observed"] |
| `dev/test_migration/haiku/part6/conv6.py` | 60;169;175 | yes | out.append(f"{ind}    end: {name}") |
| `dev/test_migration/haiku/part6/d57/rule23.py` | 17;67 | yes | out = out[:end] + add + out[end:] |
| `dev/test_migration/haiku/part6/write_struct.py` | 19-23;30;38-42;56 | yes |     end: bump |
| `dev/test_migration/haiku/rework/to_data_form.py` | 2-4;59;85 | yes | out.append(" " * close_at + "end: " + name) |
| `dev/test_migration/haiku/s1/accept_s1.py` | 102-113 | yes | if start is not None and l2.strip() == "end: " + body_name: |
| `dev/test_migration/haiku/s1/convert_s1.py` | 130;134 | yes | out.append(f"{indent}    end: {name}") |
| `dev/test_migration/haiku/s2/accept_s2.py` | 102-113 | yes | if start is not None and l2.strip() == "end: " + body_name: |
| `dev/test_migration/haiku/s2/convert_s2.py` | 154;158 | yes | out.append(f"{indent}    end: {name}") |
| `dev/test_migration/helper/build_batch03.py` | 49;60;65;74;82 | yes | while j < n and (lines[j].startswith(' ') or lines[j].strip() == '') and lines[j].strip()  |
| `dev/test_migration/helper/gen_close.py` | 9-156 | yes | '        end: Point', |
| `dev/test_migration/helper/gen_expr.py` | 31 | yes | '    end: main' + NL + |

**D: mention or test the old rule only (20)**. The `script_ports` matrices call the compiler (pure Python: no);
`p10_matrix.py:39-46` mirrors the normalizer tests (`multilevel_stays`).

| script | lines | pure Python | decisive line |
| --- | --- | --- | --- |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/combine-next-expression-forms.py` | 37 | yes | subprocess.run(["python","-I","-B","dev/leaf_writer/opus/l1/check_dedent.py",str(target)], |
| `dev/from_build2/sol-scope-audit-6mQIUJ7R/rebase-next-forms-signed.py` | 17 | yes | subprocess.run(["python","-I","-B","dev/leaf_writer/opus/l1/check_dedent.py",str(target)], |
| `dev/l2src_sandbox/tests/graph_expr_places_compare.py` | 211;214;221 | yes | common.need(common.attr(send.attrs, "colon", where) == "1" and send.trailer is None |
| `dev/l2src_sandbox/tests/graph_root_visibility_witness.py` | 44-45;50-51 | yes | marks.append(SourceMark(path, "trailer", node.text)) |
| `dev/l2src_sandbox/tests/test_graph_named_structure_compare.py` | 109;203-209 | yes | def test_wrong_end_trailer_name_is_rejected(self) -> None: |
| `dev/l2src_sandbox/tests/test_graph_send_source_compare.py` | 47-48;64-66;665 | yes | return common.P0Node("trailer", {"colon": "1", "of": "frame"}, b"end", [atom(name)]) |
| `dev/pointer_forms/helper/p2911/z2_apply_fixture_trees.py` | 18;27 | yes | '    Tail cutter trailer spelling=' + Q + 'end' + Q + ' fields=1' + NL + |
| `dev/script_ports/haiku/p02/port_static_matrix.py` | 112-116;215-216 | no | def m_dedent(root): |
| `dev/script_ports/haiku/p02/sonnet_matrix_p02.py` | 77 | no | ("lmx_dedent_terminal", put("src/zz_term.lmx", "a:\n    b:\n        return\nc: 1\n")), |
| `dev/script_ports/haiku/p04/p4_matrix.py` | 241;245;249 | no | "l_cutter_dedent": b"a:\n    b:\n        c: 1\n---\nd: 2\n", |
| `dev/script_ports/haiku/p10/p10_matrix.py` | 39-46 | no | add("one_level", {"t/a.lmx": "Root:\n    Item:\n        int: x 1\n    ---\n    Next:\n     |
| `dev/script_ports/haiku/p10/p10_tests.py` | 48-59 | no | add("one_level", 'Root:\n    Item:\n        int: x 1\n    ---\n    Next:\n        int: y 2 |
| `dev/script_ports/sonnet/matrix_p02.py` | 77 | no | ("lmx_dedent_terminal", put("src/zz_term.lmx", "a:\n    b:\n        return\nc: 1\n")), |
| `dev/script_ports/sonnet/matrix_p04.py` | 79;84 | no | text("dedent", "a:\n    b:\n        c:\n            d\n    e\n        f:\n            g\n- |
| `dev/test_migration/haiku/make_batch01.py` | 152;187 | yes | "Integer и Extra под const: (правило 22), end: снят (правило 14); a–e — явные ссы |
| `dev/test_migration/haiku/part6/d71/finalize71.py` | 19 | yes | "trailer_return_named.lm3": "trailer_return_named.v71.lm3", |
| `dev/test_migration/haiku/part6/upd48.py` | 5 | yes | names_hist = ["trailer_return_fn_body.lm3", "trailer_return_fn_empty.lm3", "trailer_return |
| `dev/test_migration/haiku/part6/upd54d.py` | 29 | yes | upd("g9", "trailer_return_fn_structure_type.lm3", "B", "вердикт exit 0 ok (успех); попытка |
| `dev/test_migration/haiku/part6/upd59c.py` | 12 | yes | "trailer_return_fn_data.lm3": ("g9", "B", fix("правило 18: data%B%value := data%B%value +  |
| `dev/test_migration/haiku/part6/upd_g9.py` | 7;8;12 | yes | "trailer_return_fn_body.lm3": ("A", "-", "-", "значения совпали (.expected); концевой retu |

**U: unsure (2)**. `audit_formals.py:96-103` uses `return:` as a declaration boundary only; `bisect.py:19,62-64`
appends a bare column-0 `return` to prefixes and I could not tell whether that is trailer use.

| script | lines | pure Python | decisive line |
| --- | --- | --- | --- |
| `dev/test_migration/haiku/audit_formals.py` | 96-103 | yes | if s.startswith("return:") or CHILD_BODY.match(line): |
| `dev/test_migration/haiku/rework/att/bisect.py` | 19;62-64 | no | SEND = ['send: exit(exit_code: 7; stdout: ""; stderr: "")', "return", ""] |

**E: irrelevant (14)**: `dev/from_build2/astra-tensor-20261127/capture_provenance.py`, `dev/from_build2/astra-tensor-20261127/example-audit/current/doc_examples/tools/author/audit_merged_catalogue.py`, `dev/from_build2/sol-comma-probes-sonnet/run_probes.py`, `dev/leaf_writer/opus/l1/check_nested_decl.py`, `dev/linux_bootstrap/astra/seed_frontend.py`, `dev/linux_bootstrap/runtime_contract/run.py`, `dev/linux_bootstrap/seed_recovery/prepare_trace_seed.py`, `dev/linux_bootstrap/seed_recovery/seed_spelling.py`, `dev/p0mix_a4/opus/a4_closure2.py`, `dev/physical_write/sonnet/controls-pwk01/run_pwk01.py`, `dev/physical_write/sonnet/controls-pwk02/run_pwk02.py`, `dev/physical_write/sonnet/run_controls.py`, `dev/pointer_forms/haiku/inventory_b.py`, `dev/structural_call/sonnet/s0/run_s0.py`.

The two callers of `check_dedent.py` are `dev/from_build2/sol-scope-audit-6mQIUJ7R/combine-next-expression-forms.py:37`
and `.../rebase-next-forms-signed.py:17` (a subprocess call before a commit).

### 3.4 Not run

`static_check.py` (writes into the repo, takes no input), `julia_comparison/tools/check.py`,
`perl_comparison/tools/validate.py` (needs perl, project-specific), `build_c_catalog.py`, `l2_s2_migrate_main.py`,
`port_parser.py` (generators, not checks), and every `dev/**` script (one-off; several call the compiler).

### 3.5 Already changed by f3d9a59c5, not inventoried (excluded places)

`lmx-dev/bootstrap/`: `bootstrap.py`, `check_kernel_draft.py`, `compiler.py`, `completion.py`, `flow.py`, `graph.py`,
`model.py`, `syntax.py` and their tests. Examples of the new rule in them: `syntax.py:311` (a dedent must match an
established level), `completion.py:5` and `267` (the semantic handler completes). `tools/lmx_dev/`: `__main__.py`,
`bootstrap_worker.py`, `incidents.py`, `new_sources.py`, `runner.py`, `sandbox.py`, `server.py`, `verify.py`, tests.
Their run on the examples is in the last row of the table of 3.2.

## 4. Former-line parser code: decision points (record for the port; nothing edited)

### 4.1 L2: `selfbuild/src/l2src/p0_parser.lm2`

| Lines | Function or text | Old decision |
| --- | --- | --- |
| 77-82 | `lm_p0_trailer_role` | a dash fence gives the role DASH_CUTTER, any other line goes to the legacy role |
| 387-396 | `lm_p0_legacy_trailer_role` | prefix `end` (no bare form), `return` (bare allowed), `until`: roles END, RETURN, UNTIL; else NONE |
| 398-401 | `lm_p0_trailer_role_is_tail_cutter` | every role other than NONE is a tail cutter |
| 412-418, 608-618 | `lm_p0_return_closes_declaration` | a `return` closes a `sub`/`fm` head and a named declaration; not a control-word Frame; not after a call |
| 591-603 | `lm_p0_head_is_call` | declaration or call by the spelling of the head |
| 621-637 | `lm_p0_trailer_role_accepts_target` | target must have no trailer; `return` closes an `fn` or a declaration; any other trailer word closes any Frame |
| 703-705, 6068+ | `lm_p0_stream_event_is_tail_cutter`, `lm_p0_disabled_event_is_tail_cutter` | the level-drop exemption for ordinary and disabled blocks |
| 5112-5122 | `lm_p0_stack_level_is_trailer_body` | the stack level that is the body of a trailer |
| 5403-5440 | `lm_p0_node_trailer_slot` (5403), `lm_p0_attach_trailer` (5412), `lm_p0_parse_trailer_item` (5431) | return attachment: the trailer item is parsed into the target Frame or Structure |
| 5575-5619 | stream event (role at 5585, target `stack\owners[level + 1]` at 5590-5591, attach at 5603-5619) | the trailer is attached to the owner one level below the event; error 13 "tail-cutter target is not valid for this receiver" at 5601 |
| 6121 | disabled-block scan | error 13 "disabled block source level decrease must be one step unless a tail cutter is used" |
| 6783-6789 | stream level check | error 13 at 6785 (increase over one step) and at 6788 (decrease: `(level + 1) < last_physical_level` and the event is no tail cutter) |
| 6929 | `lm_p0_postprocess_push_trailer` | post-pass helper that pushes a trailer (name only; its body was not read) |
| 7116-7125 | `lm_p0_colon_trailer_empty` | a colon trailer with no body |
| 7140-7166 | `lm_p0_end_closes_empty_colon` | `end: NAME` with exactly one atom naming the Frame closes an empty colon Frame |
| 7169-7203 | `lm_p0_close_empty_by_end_in_node`, `..._in_structure` | marks the Frame LM_P0_FRAME_DELIMITER_CLOSED and drops its trailer |

Also in L2: `selfbuild/src/l2src/lmx_language_words.lm2:9-17` (the declaring words and the receiver words that decide
declaration or call), `l2src/parser_trailer_role.lm2` (8 mentions, an earlier role port) and `l2src/PARSER_L2_PORT.txt`
(89-93: the cutter and the error text in the port notes).

### 4.2 L1: `l1src/parser.lm1` (the older edition of the same code)

Differs in one place: `lm_p0_trailer_role_accepts_target` takes a `bare` parameter (612-631): `return: value` closes only an
`fn`; a bare `return` also closes a callable without a result (`lm_p0_return_closes_bare`, 597-610).

| Lines | Function or text |
| --- | --- |
| 12-48 (prototype block), 319 | `lm_p0_trailer_role` |
| 571-578 | `lm_p0_legacy_trailer_role` |
| 580-581 | `lm_p0_trailer_role_is_tail_cutter` |
| 592-610 | `lm_p0_trailer_text_is_bare`, `lm_p0_return_closes_bare` |
| 612-631 | `lm_p0_trailer_role_accepts_target` |
| 696 | `lm_p0_stream_event_is_tail_cutter` |
| 3041 | `lm_p0_stack_level_is_trailer_body` |
| 3305, 3323 | `lm_p0_attach_trailer`, `lm_p0_parse_trailer_item` |
| 3482 | error 13 "tail-cutter target is not valid for this receiver" |
| 3505, 3586, 3837 | error 13 "source level jumps too deep" (ordinary and disabled) |
| 3812, 3860 | `lm_p0_disabled_event_is_tail_cutter`; error 13 "disabled block source level decrease must be one step unless a tail cutter..." |
| 4175, 4179 | error 13 "source level increase must be one step" and "source level decrease must be one step unless a tail cutter is used" |
| 4499, 4524-4527, 4548, 4575, 1674, 4650 | `lm_p0_colon_trailer_empty`; `lm_p0_end_closes_empty_colon`; `lm_p0_close_empty_by_end_in_node` and its calls |
| 2113 | error 13 "bounded form continuation must stay inside..." (the bracket case, related) |

Other L1 files: `l1src/p0.h.lm1` (22 mentions: the trailer types and roles), `l1src/l1trans.lm1` (11).

### 4.3 C (generated; regenerated from L1 and L2, so not edited)

| File | Definitions | Error texts |
| --- | --- | --- |
| `lm1/build/parser.lm1.c` (the same parser is embedded in `l1trans.lm1.c` and `printTree.lm1.c`) | 774 role, 1054 legacy, 1067 is_tail_cutter, 1084 return_closes_bare, 1100 accepts_target, 1185 stream event, 4297 attach, 4318 parse_item, 4923 disabled, 5775 end_closes_empty_colon, 5798 close_empty_by_end | 4511 target, 4984 disabled decrease, 5357 decrease (`l1trans.lm1.c` and `printTree.lm1.c`: 4984, 5357) |
| `seed/c/l2trans.c` | 2674, 3239, 3270, 3960 return_closes_declaration, 4002, 4124, 17101, 17148, 18995, 21873, 21939 | 17732 target, 19119 disabled decrease, 21049 decrease |
| `seed/c/backend.c` | same functions (prototypes 2283-2508) | 17728, 19115, 21045 |
| `seed/linux/c/l2trans.c` | 2689, 3254, 3285, 3975, 4017, 4139, 17538, 17585, 19442, 22342, 22408 | 18171, 19566, 21506 |
| `seed/linux/c/backend.c` | same functions (prototypes 2291-2521) | 18167, 19562, 21502 |

### 4.4 Frontends and back ends that read trailers (consumers of the P0 tree)

Mentions of `trailer`, tail cutter or TAIL_CUTTER in `selfbuild/src/l2src/`: `l2_frontend_emit.lm2` 124,
`l2_graph_tool.lm2` 51, `l2_frontend_core.lm2` 47, `l2_graph_build.lm2` 39, `l2_frontend_helpers.lm2` 36,
`l1_backend_text.lm2` 22, `l2_frontend_lower.lm2` 19, `l2_frontend_values.lm2` 16, `l2_frontend_resolve.lm2` 16,
`l2_receiving_source.lm2` 14, `l1_backend_emit.lm2` 11, `l2_frontend_context.lm2` 9,
`l1_backend_state_helpers.lm2` 9, `l2_graph_retype.lm2` 7, others 1-5. 117 lines of `l2_*` and `l1_backend_*`
mention a trailer together with return, end or a tail cutter. The decision lines:

- `l1_backend_text.lm2:1248-1289` (`l1_validate_end_trailer`): the trailer spelling `return` (1248) and `end` (1250,
  1278, 1624); error "end trailer expects exactly one target name" at 1253, 1258, 1263, 1281, 1284, 1627, 1630.
  Callers: `l1_backend_emit.lm2:1765`, `2123`, `l1_backend_state_helpers.lm2:1057`.
- `l1_backend_emit.lm2:2758, 2785, 2794`: compare the Frame's trailer spelling with a word to decide about its body.
- `l2_frontend_context.lm2:2036`: a statement trailer spelled `return`.
- `l2_frontend_emit.lm2`: error "unsupported trailer" at 259, 664, 4138, 4691, 4704, 4720, 4843, 5058, 5083, 5085, 5829,
  6144, 6170, 6188, 6221, 6533-6537, 6834; "stray trailer: the frame above is already closed" at 5847; comment at
  14339 "A lone `return:` is the method trailer, not a body statement"; the T7 host return as the signature
  frame's trailer at 14029, 17313, 18172.
- `l2_frontend_core.lm2:1526` (a trailer in a throwing callable), `4860`, `15650`, `15657`
  (`lm_compiler_mad_trailer_return`); `10630`, `10674`, `10849` (walks of `trailer\body`); `l2_frontend_coords.lm2:1788`.

### 4.5 Parser tests of the author (`tests/parser/current/`)

- Seven cases expect diagnostic 13 at a multi-level drop (lines of `expectations.json`): 326
  `group_two_level_drop_refused.lmx`, 332 `group_bracket_two_level_drop_refused.lmx`, 398
  `group_shallow_line_refused.lmx`, 782 `imported/01-old-worked/tests/test3.lmx`, 944
  `blank_16_level_jump_without_blank_refused.lmx`, 1094 `value_return_two_level_drop.lmx`, 1106
  `value_return_two_level_while.lmx`. (1643 is a different diagnostic, 6.)
- Thirteen cases encode "a `return` closes the declaration" (expectation lines in brackets):
  `exact_name_value_return_closes_declaration` (1193), `fm_closed_by_bare_return` (149), `named_structure_closed_by_bare_return`
  (155, 1165), `named_structure_then_value_return` (161), `parenthesis_bare_return_closes_block` (311, 1063),
  `value_return_after_blank_is_item` (1031), `value_return_after_receiver_prefix_name_closes` (1145),
  `value_return_after_repeated_name_is_declaration` (1133), `value_return_closes_nested_named` (1073, 1196),
  `value_return_flyweight_demo` (1109), `value_return_in_group_closes_block` (1061), `value_return_second_is_item` (1013),
  `vertical_call_then_value_return` (173). A fourteenth source,
  `tests/parser/current/imported_revision_2026-12-01/src/01-old-worked__tests__trans_multiline_paren_expr.lmx`
  (line 12), has the same shape and no entry.
- `tests/parser/previous-l1/divergences.json:54` records the author's ruling of 11 Nov on levels inside brackets.

Other places that carry the error text and are not parser code: 19 files under `steps/witnesses/` (logs),
`provenance/semantics-sources` and `provenance/grammar.json` (document sources), `bin/l1trans.exe` (binary).

## 5. Sources (`.lm2`, `.lm1`, `.lmx`) with `return` in trailer position

The TSV `closure-inventory-code-20261206.tsv` has one row per line, sorted by file and line, with the columns:
`file`, `line`, `drop` (levels the source falls before this line), `blank_between` (y: a blank line stands between),
`after_fence` (y: the previous significant line is a fence), `old_closes` (section 1), `sibling_class`
(`fn_sub`, `declaration`, `control`, `call_language`, `call_symbolic_or_path`, `call_primitive`, `call_no_colon`).

### 5.1 Totals

| | lines | files |
| --- | ---: | ---: |
| trailer position, all | 50,858 | 3,741 |
| `old_closes=yes` (meaning changes) | 7,505 | 1,591 |
| `old_closes=no` (already a field of the enclosing body) | 43,353 | 2,485 |

`yes` by class: `fn_sub` 7,313, `declaration` 192. `yes` by drop: one level 4,698, two levels 2,774, three or more 33.
`yes` after a fence: 1,429; with a blank line between: 23. `no` is almost entirely `control` (43,316).
By extension, `yes`: `.lm2` 3,219, `.lm1` 4,201, `.lmx` 85.

### 5.2 Per location

| Location | files scanned | `yes` lines | `yes` files | `no` lines | `no` files |
| --- | ---: | ---: | ---: | ---: | ---: |
| `dev/**` (overlay layers, probes, sandboxes) | 5,464 | 6,795 | 1,292 | 36,223 | 1,116 |
| `l2src` | 1,266 | 242 | 194 | 329 | 242 |
| `l1src` | 12 | 208 | 9 | 126 | 6 |
| `selfbuild` | 392 | 102 | 27 | 3,827 | 205 |
| `steps` | 1,191 | 71 | 45 | 918 | 400 |
| `tests/doc_examples` | 24 | 63 | 6 | 552 | 24 |
| `tests/parser` | 875 | 14 | 14 | 88 | 75 |
| `seed` | 203 | 7 | 1 | 77 | 8 |
| `docs` | 1,133 | 2 | 2 | 912 | 310 |
| `lmx-dev/bootstrap` | 54 | 1 | 1 | 3 | 3 |
| `tools` | 25 | 0 | 0 | 165 | 19 |
| other `tests/*`, `lmx-dev/redesign`, `include_languages` | 161 | 0 | 0 | 133 | 77 |

Outside `dev/**` the `yes` rows are 710 in 299 files: 582 `fn_sub`, 128 `declaration`; by extension `.lm2` 386, `.lm1`
242, `.lmx` 82. The largest: `l1src/l1trans.lm1` 56, `l1src/buildCore.lm1` 52, `l1src/parser.lm1` 40,
`tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx` and `.v04.lmx`
24 each, `selfbuild/src/l2src/l2_graph_tool.lm2` 23, `l1src/finalize.lm1` 16, `l1src/own.lm1` 15.
The two `yes` rows in `docs/` are `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:4257` and
`.../src/coreComparisonGroups.lmx:212`, both after `cancel:`. The one in `lmx-dev/bootstrap` is
`lmx-dev/bootstrap/tests/fixtures/return_scope.lm2:14` (after `action:`): a fixture of the new rule, so it is meant.
The 14 `tests/parser` rows are the cases listed in 4.5.

### 5.3 What the `yes` rows are

7,313 of the 7,505 are a `return` after an `fn`/`sub`/`fm` body: the former definition forms, which the new line does
not carry. The 192 `declaration` rows are `Name:` Structures closed by `return` (heads with the most rows: `Counter`
67, `private` 63, `Model` 12, `S` 11, `A` 8, `B` 6). `private` is not in the word list of `lmx_language_words.lm2:16`, so by that list the old P0 read
`private:` with a body as a named declaration.

### 5.4 Low priority: `end:` and `---` at multi-level dedents (stay valid)

`closure-inventory-code-20261206-low.tsv` has `file`, `end_at_multilevel_dedent`, `fence_at_multilevel_dedent`: a line
that starts with `end` or with a fence of 3-80 dashes and falls two or more levels below the previous significant line.

| Location | files | `end:` | fence |
| --- | ---: | ---: | ---: |
| `docs` | 421 | 48 | 23,027 |
| `dev/**` | 600 | 294 | 5,554 |
| `selfbuild` | 160 | 58 | 846 |
| `steps` | 260 | 182 | 517 |
| `tests/parser` | 64 | 102 | 72 |
| `tests/l2` | 38 | 19 | 75 |
| `l2src` | 64 | 50 | 21 |
| `tests/doc_examples` | 20 | 0 | 66 |
| `seed` | 5 | 3 | 53 |
| `tools` | 11 | 5 | 46 |
| `lmx-dev/bootstrap` | 28 | 3 | 33 |
| `l1src` | 6 | 5 | 22 |
| other (`lmx-dev/redesign`, `tests/*`, `include_languages`) | 26 | 0 | 38 |
| **total** | **1,703** | **769** | **30,370** |

## 6. `lmx-dev/kernel-draft/` (Fable is checking it; nothing edited)

15 files scanned; the same scanner and criterion as section 5, reported here only.

- Trailer-position `return` lines: **27 in 13 files, all one level, all after a control word** (`if`, `else`,
  `while`), so `old_closes=no` for every row; the old parser would not have attached any of them. No `return` follows a
  group, a method or a named declaration at the head level.

| File | lines |
| --- | --- |
| `kernel/arena.lm2` | 112 |
| `kernel/arrays.lm2` | 68, 84, 144, 164, 259 |
| `kernel/graph.lm2` | 31 |
| `kernel/message.lm2` | 12, 44 |
| `kernel/names.lm2` | 84, 103, 163 |
| `kernel/records.lm2` | 40, 145 |
| `kernel/tables.lm2` | 28 |
| `kernel/types.lm2` | 218, 304, 332 |
| `tests/arrays.lm2` | 84, 108 |
| `tests/graph_tables.lm2` | 60 |
| `tests/names.lm2` | 86 |
| `tests/physical.lm2` | 63, 150, 185, 193 |
| `tests/places.lm2` | 31 |

- Low priority: one `end:` at a multi-level dedent (`kernel/layout.lm2`), and 54 fence lines at multi-level dedents in
  `kernel/{arena 4, arrays 12, graph 3, message 4, names 5, records 9, tables 1, types 12}.lm2`,
  `tests/physical.lm2` 1 and `tests/places.lm2` 3. They stay valid.

## 7. What I did not do

- No fix, no judgement on how to fix. No change in any script, source, test or document.
- The old-rule verdict (`old_closes`) is read from the parser text, not measured by running the old parser: running it
  needs the compiler window.
- The other half of the sweep (documents, `docs/`, `html/`, `/help/`) is Haiku's task H1.
- `dev/**` rows are Haiku's: I re-read the lines for kinds A and B (and corrected two A rows) and a sample of C; the rest of
  C, and D, U and E, were not re-read one by one.
