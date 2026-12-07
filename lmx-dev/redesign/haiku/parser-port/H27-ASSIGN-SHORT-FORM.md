# H27: cases that depend on the old `:=` short form (applied)

Status: applied on 7 December on the lead's decisions. The records, registries and README now carry the §2.3 expectations listed in section 10. No former-P0 run was made (the compiler window is closed).

- Base: `main` at `c4c501620` (items 1–3 at `0c8f70f00`; label correction at `c4c501620`).
- Grammar: `html/LMX_grammar.en.md` §2.3 (line 351), changed in `a7af48307`. `html/LMX_grammar.ru.md` line 351 states the same rule.
- Scope: the 76 case sources under `tests/parser` that contain `:=`.

## 1. The old and the new rule

Old §2.3 (replaced in `a7af48307`): "A form using `:=` opens a short right-side form. In `f(a := 1; b := 2)`, the semicolon closes it before `b := 2`; a comma would leave it open."

New §2.3 (line 351): "The operator `:=` does not open a short form: `f(a := 1 b := 2)` and `f(a := 1, b := 2)` each supply two named actuals. A semicolon retains its structural role; it is not an ordinary actual separator."

Anchors (English line numbers; the Russian file has the same numbering for these lines):
- §6.2, lines 960–968: `:=` is retained as an operator token. `i := 4` places one token between `i` and `4`; `i: 4` is a Frame.
- §6.3, lines 975–982: whole groups can stand on either side of `:=`; the square region belongs to the item on the left.
- §2.3, line 332, and the graph rule, line 1441: a semicolon with no short form open divides the contents into anonymous Structures.
- §3.2, lines 627–653: operator tokens are fields; spaces around operator symbols can be omitted.

Rules applied to the 76 files:
- **R1, left item is a name, path, prefix or suffixed item.** `lhs := rest` gives the left item, the token `:=`, then the right side as separate fields. No Frame. The left item prints as the set prints that item elsewhere:
  - a plain name is an atom;
  - a plain path item (`node\payload`) is a frame head with an empty body (`blank_01_factory`, line 35: `product\read`);
  - an at-prefix item (`@int`) is two atoms, `@` and the name (`t233_f03_prefix_name`; `t233_f06_prefix_space_before`);
  - a suffixed item (`T[5]`, `values[::-1]`) keeps its suffix and prints as its atoms (`prefix_type_and_index_roles`; `r: T[5]`);
  - a backslash-prefix item has no record in the set; its print is to be confirmed.
- **R2, left item is a bounded group.** Unchanged. The old P0 already prints `:=` as `atom ":="` after a group (records `assign_group_*`).
- **R3, `:=` at the start of a field.** Unchanged (records `assign_token_bare`, `assign_token_first_in_group`).
- **R4, verdicts.** No verdict changes. No line below a name-headed `:=` is indented deeper (0 of 66 files), so no level changes; the only refusal whose source contains `:=` is `expr_str_fence`, whose refusal line (91) has no `:=`.

## 2. Counts

| Group | Files | Expected tree change | Verdict |
|---|---|---|---|
| R1, with a record | 13 | 12 trees changed (section 4); `expr_str_fence` has no tree | unchanged |
| R1, 7 December log, no record | 28 | all changed (registry entry) | unchanged; registry `accept` for all 28 |
| R1, neither record nor log | 25 | all changed (registry entry or report only) | no verdict recorded |
| R2, group head | 8 | none | unchanged (records) |
| R3, field start | 2 | none | unchanged (records) |
| **Total** | **76** | | |

## 3. Old P0 (second check): known divergence

The old P0 applied the short form only when a name stood before `:=`. For a name head it prints a Frame for the name. For a group head it prints `atom ":="` and no Frame, so the old P0 did not apply the old text to group heads either; the record authority cites DESIGN-ASSIGN-1 D1 for that. Under the new rule group heads need no change, and name heads diverge.

Evidence:
- **Recorded (12 trees):** `frame head="a" … {INLINE ASSIGN}` (`{ASSIGN}` for `a :=`); `frame head="a"` with no mark for `a := 5` after `Name :: A` (`double_colon_assign_kept`); `frame head="node\payload" body=structure fields=1`, twice (`blank_01_factory`); `frame head="T[5]" … {INLINE ASSIGN}` (`prefix_type_and_index_roles`).
- **7 December logs (28 files with no record):** `frame head="<name>"` in 22 logs. Index and C-field heads printed as frames (`xs[0]`, `c.branch.value`, `c.branchRef\length`, …) in 6 logs. The logs do not print `{INLINE ASSIGN}`, so the frame heads are the evidence there.
- **Not run (25 files):** divergence is expected by the same mechanism; it is not confirmed.

## 4. Recorded cases (13)

Each entry gives the source and the tree applied under R1. Verdicts: exit 0, and exit 1 for `expr_str_fence`.

### 4.1 `current/assign_kept_frame_glued.lmx`: `a:=b`
Applied:
```
structure fields=3 ##
  atom "a" ##
  atom ":=" ##
  atom "b" ##
```

### 4.2 `current/assign_kept_frame_spaced.lmx`: `a := b`
Applied: the same three atoms as 4.1.

### 4.3 `current/assign_kept_in_call.lmx`: `f(x := y)`
Applied:
```
structure fields=1 ##
  frame head="f" body=structure fields=3 ## {COMPACT}
    atom "x" ##
    atom ":=" ##
    atom "y" ##
```

### 4.4 `current/assign_kept_in_group.lmx`: `(a := b)`
Applied:
```
structure fields=1 ##
  structure fields=3 ##
    atom "a" ##
    atom ":=" ##
    atom "b" ##
```

### 4.5 `current/assign_kept_in_index.lmx`: `x[(a := b)]`
Applied:
```
structure fields=4 ##
  atom "x" ##
  atom "[" ##
  structure fields=3 ##
    atom "a" ##
    atom ":=" ##
    atom "b" ##
  atom "]" ##
```

### 4.6 `current/assign_kept_index_group_assign.lmx`: `x[(a := b): c]`
Applied:
```
structure fields=4 ##
  atom "x" ##
  atom "[" ##
  structure fields=3 ##
    structure fields=3 ##
      atom "a" ##
      atom ":=" ##
      atom "b" ##
    SliceSeparator atom ":" ## [SLICE_SEPARATOR]
    atom "c" ##
  atom "]" ##
```

### 4.7 `current/assign_kept_no_value.lmx`: `a :=`
Applied:
```
structure fields=2 ##
  atom "a" ##
  atom ":=" ##
```

### 4.8 `current/assign_kept_two_names.lmx`: `a b := c`
Applied:
```
structure fields=4 ##
  atom "a" ##
  atom "b" ##
  atom ":=" ##
  atom "c" ##
```

### 4.9 `current/prefix_type_and_index_roles.lmx`: line 5, `T[5] := value`
Applied: the root goes from five fields to ten. The first four fields are unchanged; the last Frame becomes six atoms `T`, `[`, `5`, `]`, `:=`, `value`, the index item printed as `r: T[5]` prints it in the same record.

### 4.10 `current/t237_a03_flags_assign.lmx`: `x := 5`
Applied:
```
structure fields=3 ##
  atom "x" ##
  atom ":=" ##
  atom "5" ##
```

### 4.11 `current/double_colon_assign_kept.lmx`: `Name :: A`, then `a := 5`
Applied: root `fields=6`: `atom "Name"`, `atom "::"`, `atom "A"`, `atom "a"`, `atom ":="`, `atom "5"`. (The record itself already showed the Frame without a mark.)

### 4.12 `current/blank_01_factory.lmx`: lines 9 and 12, `node\payload := 10`
Applied: each former Frame `frame head="node\payload" body=structure fields=1` (with its body `10` or `20`) becomes three fields in the same block: `frame head="node\payload" body=structure fields=0`, `atom ":="`, `atom "10"`. Each enclosing block (`small`, `large`) goes from two fields to four.

This corrects the first draft of this report (commit `1db899a66`), which gave five atoms `node`, `\`, `payload`, `:=`, `10`. Line 35 of the same record prints the plain path item `product\read` as a frame head with an empty body, and that is the set's print for a plain path item.

### 4.13 `imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_str_fence.lmx`: refused at 91:5
Applied: `17@91:5`. The code is the P0 diagnostic table entry for 'unindent does not match any outer indentation level' (`selfbuild/src/l2src/p0_parser.lm2`, lines 1163 and 3160). The former P0 printed 17@91:5 (run `20261207-151326-bc73623821cf`). Its two `:=` lines (10, 26) change tree only; no tree is recorded for this refusal.

## 5. Files with a 7 December log and no record (28)

Old P0 evidence comes from the log. The verdict is the registry's `accept`, unchanged. Each of the 28 registry entries now carries an `h27` note.

| File | Cohort | `:=` lines | Left items | Old P0 evidence | Verdict | Expected under §2.3 |
|---|---|---|---|---|---|---|
| `IMP/01-old-worked__tests__trans_c_surface_call_parens.lmx` | imported_revision_2026-12-01 | 52 | `value` | log 20261207-151409-5ec14e00a24d: index or C-field heads printed as frames | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/01-old-worked__tests__trans_index_bracket_spaces.lmx` | imported_revision_2026-12-01 | 8 | (suffixed) | log 20261207-151433-2dcbac5c2a62: index or C-field heads printed as frames | accept | left item, `:=`, right side as separate fields; no Frame; suffixed left item on line 8: its atoms, as r: T[5] prints (prefix_type_and_index_roles) |
| `IMP/01-old-worked__tests__trans_index_semantic_nested.lmx` | imported_revision_2026-12-01 | 23,26 | `result` | log 20261207-151438-b75be590b3d8: frame head=result | accept | left item, `:=`, right side as separate fields; no Frame; suffixed left item on line 26: its atoms, as r: T[5] prints (prefix_type_and_index_roles) |
| `IMP/01-old-worked__tests__trans_parser_managed_abi.lmx` | imported_revision_2026-12-01 | 26,32,42,43,44,51,55,65,71,80 | `arena_count`, `document`, `dump`, `foreign_thread`, `mutable_root`, `root` | log 20261207-151505-2638d7053ae7: frame head=arena_count,document,dump,foreign_thread,mutable_root,root,structure,trailer | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/01-old-worked__tests__trans_parser_thread_registry_isolation.lmx` | imported_revision_2026-12-01 | 26,27,29,31,32,34,37,39,41,43,46,48,49,51,58,63,65,68,70,72,73,75,80,83,85,88,90,92,96,98,101,105,107,109,111,116 | `arenaA`, `arenaB`, `documentA`, `documentB`, `dumpB`, `kindName` | log 20261207-151511-99d60f2b298a: frame head=arenaA,arenaB,documentA,documentB,dumpB,kindName,registryA,registryB,reusable,reusableDocument,status,threadA,threadB | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/01-old-worked__tests__trans_value_field_dot.lmx` | imported_revision_2026-12-01 | 33 | `value` | log 20261207-151517-eea5b1baf836: index or C-field heads printed as frames | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__l1src__make.lmx` | imported_revision_2026-12-01 | 21,59,73,76,87,104,105,106,110,113,128,129,130,133,137,142,145,159,163,168,169,172,174,176,178,209,210,211,212,213,224,225,228,232,235 | `ar`, `cc`, `cmake`, `count`, `index`, `length` | log 20261207-151532-e38911eddd55: frame head=ar,cc,cmake,count,index,length,output,ranlib,source,status,thread_provider,used,value | accept | left item, `:=`, right side as separate fields; no Frame; suffixed left item on line 105,129,224: its atoms, as r: T[5] prints (prefix_type_and_index_roles) |
| `IMP/02-lingvamyxa__tests__l1__expr_arg_segments.lmx` | imported_revision_2026-12-01 | 31,32,33,34,35,40 | `result` | log 20261207-151539-efccd21c7ee3: frame head=result | accept | left item, `:=`, right side as separate fields; no Frame; suffixed left item on line 31,32,33,34: its atoms, as r: T[5] prints (prefix_type_and_index_roles) |
| `IMP/02-lingvamyxa__tests__l1__expr_c_surface_reference.lmx` | imported_revision_2026-12-01 | 29,30,35,36,45 | `data`, `length` | log 20261207-151551-180fc38edd8f: index or C-field heads printed as frames | accept | left item, `:=`, right side as separate fields; no Frame; plain path item on line 29,30,35,36,45: frame head with an empty body (blank_01_factory line 35) |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_arg.lmx` | imported_revision_2026-12-01 | 14 | `p` | log 20261207-151609-74e80392a86e: frame head=p | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_assign.lmx` | imported_revision_2026-12-01 | 5,12,24,27,28 | `p`, `pp`, `slot` | log 20261207-151617-75b1f6bf9c90: frame head=p,pp | accept | left item, `:=`, right side as separate fields; no Frame; backslash-prefix item on line 5,12,28: no record; print to be confirmed |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_call.lmx` | imported_revision_2026-12-01 | 6,14 | `gp`, `hits` | log 20261207-151623-d86d3ab21566: frame head=gp,hits | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_mix.lmx` | imported_revision_2026-12-01 | 6,22,23 | `gp`, `hits`, `p` | log 20261207-151311-add80e3d9359: frame head=gp,hits,p | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_read.lmx` | imported_revision_2026-12-01 | 8,9 | `p`, `pp` | log 20261207-151630-6ec543d5e2f3: frame head=p,pp | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_field_arg.lmx` | imported_revision_2026-12-01 | 14,17,18 | `data`, `length`, `p` | log 20261207-151636-e65ec8c5a1f4: frame head=p | accept | left item, `:=`, right side as separate fields; no Frame; plain path item on line 17,18: frame head with an empty body (blank_01_factory line 35) |
| `IMP/02-lingvamyxa__tests__l1__expr_inc_arg.lmx` | imported_revision_2026-12-01 | 17,20,23,26,29,32,35 | `i`, `r` | log 20261207-151642-05ad8f3ccd8d: frame head=i,r | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_index_arg.lmx` | imported_revision_2026-12-01 | 14,15,16 | (suffixed) | log 20261207-151648-705f5b600311: index or C-field heads printed as frames | accept | left item, `:=`, right side as separate fields; no Frame; suffixed left item on line 14,15,16: its atoms, as r: T[5] prints (prefix_type_and_index_roles) |
| `IMP/02-lingvamyxa__tests__l1__expr_index_call.lmx` | imported_revision_2026-12-01 | 6,22,23 | `hits` | log 20261207-151655-cfb5d2ffd3a9: frame head=hits | accept | left item, `:=`, right side as separate fields; no Frame; suffixed left item on line 22,23: its atoms, as r: T[5] prints (prefix_type_and_index_roles) |
| `IMP/02-lingvamyxa__tests__l1__expr_index_deref.lmx` | imported_revision_2026-12-01 | 15,16,17,18,19 | `p` | log 20261207-151701-f5e6f772a6cc: frame head=p | accept | left item, `:=`, right side as separate fields; no Frame; suffixed left item on line 15,16,17,18: its atoms, as r: T[5] prints (prefix_type_and_index_roles) |
| `IMP/02-lingvamyxa__tests__l1__expr_index_inc.lmx` | imported_revision_2026-12-01 | 14,15,16,17 | (suffixed) | log 20261207-151707-8d322d42c1a6: index or C-field heads printed as frames | accept | left item, `:=`, right side as separate fields; no Frame; suffixed left item on line 14,15,16,17: its atoms, as r: T[5] prints (prefix_type_and_index_roles) |
| `IMP/02-lingvamyxa__tests__l1__expr_mix_anchor.lmx` | imported_revision_2026-12-01 | 11 | `i` | log 20261207-151714-ba56fbb0152a: frame head=i | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_nested_call.lmx` | imported_revision_2026-12-01 | 6 | `hits` | log 20261207-151720-1c00eba20953: frame head=hits | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_str_triple_args.lmx` | imported_revision_2026-12-01 | 14 | `i` | log 20261207-151738-adca32d4e1f0: frame head=i | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_str_triple_double.lmx` | imported_revision_2026-12-01 | 20 | `i` | log 20261207-151751-4d2219211edb: frame head=i | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_str_triple_single.lmx` | imported_revision_2026-12-01 | 20 | `i` | log 20261207-151757-82b3dfb2e720: frame head=i | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_strict_slash.lmx` | imported_revision_2026-12-01 | 26,29,30,31,32,33 | `length`, `p`, `pi`, `pp`, `pv` | log 20261207-151804-55878df7efd1: frame head=p,pi,pp,pv | accept | left item, `:=`, right side as separate fields; no Frame; plain path item on line 32: frame head with an empty body (blank_01_factory line 35); backslash-prefix item on line 33: no record; print to be confirmed |
| `IMP/02-lingvamyxa__tests__l1__integer_add.lmx` | imported_revision_2026-12-01 | 6 | `value` | log 20261207-151811-16d7c9fe7938: frame head=value | accept | left item, `:=`, right side as separate fields; no Frame |
| `IMP/02-lingvamyxa__tests__l1__shift_ops.lmx` | imported_revision_2026-12-01 | 6,9 | `v` | log 20261207-151823-52260007f056: frame head=v | accept | left item, `:=`, right side as separate fields; no Frame |

## 6. Files with neither a record nor a log (25)

Not run in the window; no verdict is recorded and none is given now. The 24 files covered by a cohort registry carry an `h27` note in that registry (data_frames 11, dynamic_binding 9, call_data_revision 1, prefix_revision 1, imported without a grammar entry 2). `current/t236_d08_assign_head.lmx` is at top level, where no registry file exists; it is listed here only.

| File | Cohort | `:=` lines | Left items | Old P0 evidence | Verdict | Expected under §2.3 |
|---|---|---|---|---|---|---|
| `call_data_revision/else_then_bare_return.lmx` | call_data_revision | 6,8 | `y` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `data_frames/001_own_and_retained_outer.lmx` | data_frames | 11,16,21,25 | `x` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `data_frames/002_multiple_depths.lmx` | data_frames | 8,12,17 | `count` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `data_frames/003_sibling_branches.lmx` | data_frames | 7,17 | `score` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `data_frames/004_recursive_own_data.lmx` | data_frames | 8 | `visits` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `data_frames/005_independent_activations.lmx` | data_frames | 6 | `count` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `data_frames/006_inactive_intermediate.lmx` | data_frames | 7,23,24 | `evaluations`, `value` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame; plain path item on line 7,23: frame head with an empty body (blank_01_factory line 35) |
| `data_frames/007_code_local_isolation.lmx` | data_frames | 14 | `value` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame; plain path item on line 14: frame head with an empty body (blank_01_factory line 35) |
| `data_frames/008_raw_graph_modifiers.lmx` | data_frames | 6,12,15,17 | `value` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame; plain path item on line 6,12,15,17: frame head with an empty body (blank_01_factory line 35) |
| `data_frames/010_root_without_data.lmx` | data_frames | 2 | `local` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `data_frames/011_repeated_argument_binding.lmx` | data_frames | 8,9,13,14,15,18,19 | `x`, `y` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `data_frames/012_code_local_and_raw_record.lmx` | data_frames | 7 | `local` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `dynamic_binding/001_typed_own.lmx` | dynamic_binding | 5 | `x` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `dynamic_binding/003_computed_local.lmx` | dynamic_binding | 5 | `x` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `dynamic_binding/004_external_place.lmx` | dynamic_binding | 5 | `x` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `dynamic_binding/007_source_write_permission.lmx` | dynamic_binding | 8 | `x` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `dynamic_binding/008_frame_value_binding.lmx` | dynamic_binding | 11,13,22 | `value` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame; plain path item on line 13: frame head with an empty body (blank_01_factory line 35) |
| `dynamic_binding/008_fused_update.lmx` | dynamic_binding | 15 | `values` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `dynamic_binding/009_fused_assignment.lmx` | dynamic_binding | 8 | `values` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `dynamic_binding/009_uninit_graph_write_rejected.lmx` | dynamic_binding | 6,7 | `value` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame; plain path item on line 7: frame head with an empty body (blank_01_factory line 35) |
| `dynamic_binding/010_matrix_bridge_models.lmx` | dynamic_binding | 19,20,20,20,32,35,37,39,48,49,52,53,54,56,58 | `access`, `array`, `axis`, `components`, `count`, `format` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame; plain path item on line 19,20,32,35,37,39,48,49,52,53,54,56,58: frame head with an empty body (blank_01_factory line 35); `;` on line 20: two anonymous Structures (lead's decision 1) |
| `IMP/01-old-worked__tests__short_form_body_after_inline_return.lmx` | imported_revision_2026-12-01 | 7 | `length` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `IMP/01-old-worked__tests__t2.lmx` | imported_revision_2026-12-01 | 109,120,134 | `attempt`, `k`, `redoFlag` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame |
| `prefix_revision_2026-12-01/named_signature_reference.lmx` | prefix_revision_2026-12-01 | 14,14 | `left`, `right` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame; `;` on line 14: two anonymous Structures (lead's decision 1) |
| `t236_d08_assign_head.lmx` | top-level | 1 | `int` | none (not run) | NOT_RUN | left item, `:=`, right side as separate fields; no Frame; at-prefix item on line 1: two atoms, @ and the name (t233_f03_prefix_name) |

## 7. Unchanged cases (10)

Group heads (R2; the records already print `atom ":="` and no Frame): `current/assign_group_after_indent.lmx`, `assign_group_call_glued.lmx`, `assign_group_call_semicolon.lmx` (its `[SEMICOLON]` mark stays as recorded), `assign_group_call_spaced.lmx`, `assign_group_in_field.lmx`, `assign_group_token_end.lmx`, `assign_group_two_groups.lmx`, `t233_g05_empty_group_assign.lmx`.

Field start (R3; records): `assign_token_bare.lmx`, `assign_token_first_in_group.lmx`.

## 8. Questions and the lead's answers (7 December)

1. **Semicolon.** Answered: the P0 tree of `f(a := 1; b := 2)` is two anonymous Structures of three fields each (§2.3); "two named actuals" is the semantic reading. Applied to `assign_call_semicolon_segments` (new), to `dynamic_binding/010_matrix_bridge_models.lmx` (line 20) and to `prefix_revision_2026-12-01/named_signature_reference.lmx` (line 14).
2. **Suffixed left item.** Answered: the item prints as the set prints it elsewhere, with its suffix. Applied: `prefix_type_and_index_roles` (atoms). For `values[::-1] := values` the same rule gives the suffixed item's atoms, then `:=`, then the value (no record).
3. **Path left item.** Answered: the item prints as the set prints a plain path item, which is a frame head with an empty body. My first draft's five atoms were wrong. Applied: `blank_01_factory` (section 4.12).
4. **Call-form records.** Answered: yes. Added: `assign_call_spaced_fields.lmx`, `assign_call_comma_fields.lmx`, `assign_call_semicolon_segments.lmx`.
5. **`@int := p`.** Answered: an at-prefix item prints as the set prints it elsewhere, as two atoms `@` and the name (`t233_f03`, `t233_f06`). The expectation is the four atoms `@`, `int`, `:=`, `p`. The file has no record; it is listed in section 6 only.

## 9. Not done

- No former-P0 run (the compiler window is closed). The divergences marked "expected, not confirmed" for the 25 unrecorded files remain unconfirmed.
- `expr_str_fence` keeps its verdict `refuse`; the diagnostic table is the former P0 source, and the port carries the same table (lead).
- `current/t236_d08_assign_head.lmx` has no registry file; its expectation is in section 6 only.

## 10. Applied state (7 December)

- `current/expectations.json`: twelve trees rewritten (sections 4.1–4.12); `expr_str_fence` diagnostic `17@91:5` with its authority; `invalid_deref_target` gained an exit-0 record with a hand-derived tree (flags true; the former P0 printed `end: external` as a trailer, a named divergence); three call-form records added (exit 0, flags true). Records 562; distinct paths 504 (499 current, five imported). Records derived from the grammar: 18 (H26: `blank_16_level_jump_without_blank`, `empty_end_other_target`; H27: the twelve assignment trees, the three call-form records, `invalid_deref_target`). Exact former-P0 records: 544.
- New source files: `current/assign_call_spaced_fields.lmx`, `current/assign_call_comma_fields.lmx`, `current/assign_call_semicolon_segments.lmx`.
- `current/blank_01_factory.tree`: two Frames replaced by three fields each; the two blocks go from two to four fields.
- Registries (verdicts unchanged): `imported_revision_2026-12-01/pending.json` (28 `grammar_expectations` entries and 2 `cases` entries gained `h27`; the notes of `expr_str_fence` and `invalid_deref_target` were updated); `data_frames/pending.json` (11), `dynamic_binding/pending.json` (9), `call_data_revision/pending.json` (1), `prefix_revision_2026-12-01/pending.json` (1) gained `h27`.
- README (en, ru): counts 562 records, 504 paths, 544 exact historical records and 18 derived records.
- Check: every changed or new tree was checked by a script for declared field counts against its children; all 15 agree.
