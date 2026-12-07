# H27: cases that depend on the old `:=` short form

Status: report for the lead. H27 changes nothing: no expectation, registry entry, README or source file is touched. Waiting for the lead's word.

- Repository: `main`, HEAD `c4c501620` (items 1–3 at `0c8f70f00`; label correction at `c4c501620`).
- Grammar: `html/LMX_grammar.en.md` §2.3 (line 351) changed in commit `a7af48307`. `html/LMX_grammar.ru.md` line 351 states the same rule, and its lines 960–968 have the same example.
- Scope: all 76 case sources under `tests/parser` that contain `:=`; their records in `current/expectations.json` (13 records); the registry in `current/imported_revision_2026-12-01/pending.json`; the 7 December check runs in `build2/lmx_dev/runs` (`receipt.json`, `output.log`). The former P0 was not run in this step: the compiler window is closed.

## 1. The old and the new rule

Old §2.3 (replaced in `a7af48307`): "A form using `:=` opens a short right-side form. In `f(a := 1; b := 2)`, the semicolon closes it before `b := 2`; a comma would leave it open."

New §2.3 (line 351): "The operator `:=` does not open a short form: `f(a := 1 b := 2)` and `f(a := 1, b := 2)` each supply two named actuals. A semicolon retains its structural role; it is not an ordinary actual separator."

Anchors used for the expectations (English line numbers):
- §6.2, lines 960–968: `:=` is retained as an operator token. `i := 4` places one token between `i` and `4`; `i: 4` is a Frame. This is the grammar's own statement of the P0 form.
- §6.3, lines 975–982: whole groups can stand on either side of `:=`; square regions belong to the item on the left of `:=`.
- §2.3, line 332, and the graph rule, line 1441: a semicolon with no short form open divides the contents into anonymous Structures.
- §3.2, lines 627–653: operator tokens are fields; spaces around operator symbols can be omitted.

Rules applied to the 76 files:
- **R1, left item is a name, path, index, C field or prefix head.** `lhs := rest` gives three kinds of field: the left item, the token `:=`, then each field of `rest` separately. No Frame. The left item keeps its square suffix or path (§6.3, line 982).
- **R2, left item is a bounded group.** Unchanged. The old P0 already prints `:=` as `atom ":="` after a group (records `assign_group_*`).
- **R3, `:=` at the start of a field.** Unchanged (records `assign_token_bare`, `assign_token_first_in_group`).
- **R4, verdicts.** No verdict is expected to change. Checked: (a) no line below a name-headed `:=` in the 66 files is indented deeper than that line, so no level changes; (b) the only refusal whose source contains `:=` is `expr_str_fence`, refused at 91:5. Its two `:=` lines (10 and 26) sit in while-bodies closed by level fences at lines 12 and 28, and the refusal line 91 has no `:=`.

## 2. Counts

| Group | Files | Expected tree change | Verdict |
|---|---|---|---|
| R1, with a record | 13 | 12 trees change (section 4); `expr_str_fence` has no tree | unchanged |
| R1, 7 December log, no record | 28 | all change | unchanged; registry `accept` for all 28 |
| R1, neither record nor log | 25 | all change | no verdict recorded |
| R2, group head | 8 | none | unchanged (records) |
| R3, field start | 2 | none | unchanged (records) |
| **Total** | **76** | | |

## 3. Old P0 (second check): known divergence

The old P0 applied the short form only when a name stood before `:=`. For a name head it prints a Frame for the name. For a group head it prints `atom ":="` and no Frame, so the old P0 did not apply the old text to group heads either; the record authority cites DESIGN-ASSIGN-1 D1 for that. Under the new rule group heads need no change, and name heads diverge.

Evidence:
- **Recorded (12 trees):** `frame head="a" … {INLINE ASSIGN}` (`{ASSIGN}` for `a :=`); `frame head="a"` with no mark for `a := 5` after `Name :: A` (`double_colon_assign_kept`); `frame head="node\payload" body=structure fields=1`, twice (`blank_01_factory`); `frame head="T[5]" … {INLINE ASSIGN}` for an index head (`prefix_type_and_index_roles`).
- **7 December logs (28 files with no record):** `frame head="<name>"` in 22 logs. Index and C-field heads printed as frames (`xs[0]`, `c.branch.value`, `c.branchRef\length`, …) in 6 logs. The logs do not print `{INLINE ASSIGN}`, so the frame heads are the evidence there.
- **Not run (25 files):** divergence is expected by the same mechanism; it is not confirmed.

## 4. Recorded cases (13)

Each entry gives the source, the old tree in the record, and the tree expected under R1. Verdicts stay as recorded: exit 0, and exit 1 for `expr_str_fence`.

### 4.1 `current/assign_kept_frame_glued.lmx`: `a:=b`
Old: `frame head="a" body=structure fields=1 {INLINE ASSIGN}` with `atom "b"`.
Expected:
```
structure fields=3
  atom "a"
  atom ":="
  atom "b"
```
The glued spelling gives the same fields: `:=` is a complete operator token (§6.2, §3.2).

### 4.2 `current/assign_kept_frame_spaced.lmx`: `a := b`
Expected: the same three atoms as 4.1.

### 4.3 `current/assign_kept_in_call.lmx`: `f(x := y)`
Old: `frame head="f" body=structure fields=1 {COMPACT}` containing `frame head="x" … {INLINE ASSIGN}`.
Expected:
```
structure fields=1
  frame head="f" body=structure fields=3 {COMPACT}
    atom "x"
    atom ":="
    atom "y"
```

### 4.4 `current/assign_kept_in_group.lmx`: `(a := b)`
Expected:
```
structure fields=1
  structure fields=3
    atom "a"
    atom ":="
    atom "b"
```

### 4.5 `current/assign_kept_in_index.lmx`: `x[(a := b)]`
Expected:
```
structure fields=4
  atom "x"
  atom "["
  structure fields=3
    atom "a"
    atom ":="
    atom "b"
  atom "]"
```

### 4.6 `current/assign_kept_index_group_assign.lmx`: `x[(a := b): c]`
Expected:
```
structure fields=4
  atom "x"
  atom "["
  structure fields=3
    structure fields=3
      atom "a"
      atom ":="
      atom "b"
    SliceSeparator atom ":" [SLICE_SEPARATOR]
    atom "c"
  atom "]"
```

### 4.7 `current/assign_kept_no_value.lmx`: `a :=`
Old: `frame head="a" body=structure fields=0 {ASSIGN}`.
Expected:
```
structure fields=2
  atom "a"
  atom ":="
```

### 4.8 `current/assign_kept_two_names.lmx`: `a b := c`
Old: `atom "a"` and `frame head="b" … {INLINE ASSIGN}` with `atom "c"`.
Expected:
```
structure fields=4
  atom "a"
  atom "b"
  atom ":="
  atom "c"
```

### 4.9 `current/prefix_type_and_index_roles.lmx`: line 5, `T[5] := value`
Old: the last field of the root (root `fields=5`) is `frame head="T[5]" body=structure fields=1 {INLINE ASSIGN}` with `atom "value"`.
Expected: root `fields=10`. The first four fields are unchanged. The last field becomes six atoms:
```
  atom "T"
  atom "["
  atom "5"
  atom "]"
  atom ":="
  atom "value"
```
The index form printed as four atoms follows `r: T[5]` in the same record (question 2).

### 4.10 `current/t237_a03_flags_assign.lmx`: `x := 5`
Old: `frame head="x" … {INLINE ASSIGN}` with `atom "5"`.
Expected:
```
structure fields=3
  atom "x"
  atom ":="
  atom "5"
```

### 4.11 `current/double_colon_assign_kept.lmx`: `Name :: A`, then `a := 5`
Old: root `fields=4`: `atom "Name"`, `atom "::"`, `atom "A"`, and `frame head="a" body=structure fields=1` with no mark, holding `atom "5"`. The record already shows this Frame without any mark.
Expected: root `fields=6`: `atom "Name"`, `atom "::"`, `atom "A"`, `atom "a"`, `atom ":="`, `atom "5"`.

### 4.12 `current/blank_01_factory.lmx`: lines 9 and 12, `node\payload := 10`
Old: two `frame head="node\payload" body=structure fields=1`, with no mark.
Expected: each Frame becomes five fields in the same block: `atom "node"`, `atom "\"`, `atom "payload"`, `atom ":="`, `atom "10"`. The backslash is its own atom, as in `r: S\[5]name` of `prefix_type_and_index_roles`. Each occurrence adds four fields to its block (question 3).

### 4.13 `imported_revision_2026-12-01/src/02-lingvamyxa__tests__l1__expr_str_fence.lmx`: refused at 91:5
Verdict: refuse, unchanged. No tree is recorded. Only lines 10 and 26 change (`n := n + 1` and `i := i + 1` become `n`, `:=`, `n`, `+`, `1` and so on). The refusal at line 91 does not depend on them (R4).

## 5. Files with a 7 December log and no record (28)

Old P0 evidence comes from the log. The verdict comes from the registry; all 28 are `accept`.

| File | Cohort | `:=` lines | Left names | Old P0 evidence | Verdict | Expected under §2.3 |
|---|---|---|---|---|---|---|
| `IMP/01-old-worked__tests__trans_c_surface_call_parens.lmx` | imported_revision_2026-12-01 | 52 | `value` | log 20261207-151409-5ec14e00a24d: index or C-field heads printed as frames | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/01-old-worked__tests__trans_index_bracket_spaces.lmx` | imported_revision_2026-12-01 | 8 | (suffixed) | log 20261207-151433-2dcbac5c2a62: index or C-field heads printed as frames | accept | three fields per `:=` (left, `:=`, right); no Frame; suffixed left item on line 8: keeps the suffix (Q2) |
| `IMP/01-old-worked__tests__trans_index_semantic_nested.lmx` | imported_revision_2026-12-01 | 23,26 | `result` | log 20261207-151438-b75be590b3d8: frame head=result | accept | three fields per `:=` (left, `:=`, right); no Frame; suffixed left item on line 26: keeps the suffix (Q2) |
| `IMP/01-old-worked__tests__trans_parser_managed_abi.lmx` | imported_revision_2026-12-01 | 26,32,42,43,44,51,55,65,71,80 | `arena_count`, `document`, `dump`, `foreign_thread`, `mutable_root`, `root` | log 20261207-151505-2638d7053ae7: frame head=arena_count,document,dump,foreign_thread,mutable_root,root,structure,trailer | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/01-old-worked__tests__trans_parser_thread_registry_isolation.lmx` | imported_revision_2026-12-01 | 26,27,29,31,32,34,37,39,41,43,46,48,49,51,58,63,65,68,70,72,73,75,80,83,85,88,90,92,96,98,101,105,107,109,111,116 | `arenaA`, `arenaB`, `documentA`, `documentB`, `dumpB`, `kindName` | log 20261207-151511-99d60f2b298a: frame head=arenaA,arenaB,documentA,documentB,dumpB,kindName,registryA,registryB,reusable,reusableDocument,status,threadA,threadB | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/01-old-worked__tests__trans_value_field_dot.lmx` | imported_revision_2026-12-01 | 33 | `value` | log 20261207-151517-eea5b1baf836: index or C-field heads printed as frames | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__l1src__make.lmx` | imported_revision_2026-12-01 | 21,59,73,76,87,104,105,106,110,113,128,129,130,133,137,142,145,159,163,168,169,172,174,176,178,209,210,211,212,213,224,225,228,232,235 | `ar`, `cc`, `cmake`, `count`, `index`, `length` | log 20261207-151532-e38911eddd55: frame head=ar,cc,cmake,count,index,length,output,ranlib,source,status,thread_provider,used,value | accept | three fields per `:=` (left, `:=`, right); no Frame; suffixed left item on line 105,129,224: keeps the suffix (Q2) |
| `IMP/02-lingvamyxa__tests__l1__expr_arg_segments.lmx` | imported_revision_2026-12-01 | 31,32,33,34,35,40 | `result` | log 20261207-151539-efccd21c7ee3: frame head=result | accept | three fields per `:=` (left, `:=`, right); no Frame; suffixed left item on line 31,32,33,34: keeps the suffix (Q2) |
| `IMP/02-lingvamyxa__tests__l1__expr_c_surface_reference.lmx` | imported_revision_2026-12-01 | 29,30,35,36,45 | `data`, `length` | log 20261207-151551-180fc38edd8f: index or C-field heads printed as frames | accept | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 29,30,35,36,45 (Q3) |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_arg.lmx` | imported_revision_2026-12-01 | 14 | `p` | log 20261207-151609-74e80392a86e: frame head=p | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_assign.lmx` | imported_revision_2026-12-01 | 5,12,24,27,28 | `p`, `pp`, `slot` | log 20261207-151617-75b1f6bf9c90: frame head=p,pp | accept | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 5,12,28 (Q3) |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_call.lmx` | imported_revision_2026-12-01 | 6,14 | `gp`, `hits` | log 20261207-151623-d86d3ab21566: frame head=gp,hits | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_mix.lmx` | imported_revision_2026-12-01 | 6,22,23 | `gp`, `hits`, `p` | log 20261207-151311-add80e3d9359: frame head=gp,hits,p | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_deref_read.lmx` | imported_revision_2026-12-01 | 8,9 | `p`, `pp` | log 20261207-151630-6ec543d5e2f3: frame head=p,pp | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_field_arg.lmx` | imported_revision_2026-12-01 | 14,17,18 | `data`, `length`, `p` | log 20261207-151636-e65ec8c5a1f4: frame head=p | accept | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 17,18 (Q3) |
| `IMP/02-lingvamyxa__tests__l1__expr_inc_arg.lmx` | imported_revision_2026-12-01 | 17,20,23,26,29,32,35 | `i`, `r` | log 20261207-151642-05ad8f3ccd8d: frame head=i,r | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_index_arg.lmx` | imported_revision_2026-12-01 | 14,15,16 | (suffixed) | log 20261207-151648-705f5b600311: index or C-field heads printed as frames | accept | three fields per `:=` (left, `:=`, right); no Frame; suffixed left item on line 14,15,16: keeps the suffix (Q2) |
| `IMP/02-lingvamyxa__tests__l1__expr_index_call.lmx` | imported_revision_2026-12-01 | 6,22,23 | `hits` | log 20261207-151655-cfb5d2ffd3a9: frame head=hits | accept | three fields per `:=` (left, `:=`, right); no Frame; suffixed left item on line 22,23: keeps the suffix (Q2) |
| `IMP/02-lingvamyxa__tests__l1__expr_index_deref.lmx` | imported_revision_2026-12-01 | 15,16,17,18,19 | `p` | log 20261207-151701-f5e6f772a6cc: frame head=p | accept | three fields per `:=` (left, `:=`, right); no Frame; suffixed left item on line 15,16,17,18: keeps the suffix (Q2) |
| `IMP/02-lingvamyxa__tests__l1__expr_index_inc.lmx` | imported_revision_2026-12-01 | 14,15,16,17 | (suffixed) | log 20261207-151707-8d322d42c1a6: index or C-field heads printed as frames | accept | three fields per `:=` (left, `:=`, right); no Frame; suffixed left item on line 14,15,16,17: keeps the suffix (Q2) |
| `IMP/02-lingvamyxa__tests__l1__expr_mix_anchor.lmx` | imported_revision_2026-12-01 | 11 | `i` | log 20261207-151714-ba56fbb0152a: frame head=i | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_nested_call.lmx` | imported_revision_2026-12-01 | 6 | `hits` | log 20261207-151720-1c00eba20953: frame head=hits | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_str_triple_args.lmx` | imported_revision_2026-12-01 | 14 | `i` | log 20261207-151738-adca32d4e1f0: frame head=i | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_str_triple_double.lmx` | imported_revision_2026-12-01 | 20 | `i` | log 20261207-151751-4d2219211edb: frame head=i | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_str_triple_single.lmx` | imported_revision_2026-12-01 | 20 | `i` | log 20261207-151757-82b3dfb2e720: frame head=i | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__expr_strict_slash.lmx` | imported_revision_2026-12-01 | 26,29,30,31,32,33 | `length`, `p`, `pi`, `pp`, `pv` | log 20261207-151804-55878df7efd1: frame head=p,pi,pp,pv | accept | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 32,33 (Q3) |
| `IMP/02-lingvamyxa__tests__l1__integer_add.lmx` | imported_revision_2026-12-01 | 6 | `value` | log 20261207-151811-16d7c9fe7938: frame head=value | accept | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/02-lingvamyxa__tests__l1__shift_ops.lmx` | imported_revision_2026-12-01 | 6,9 | `v` | log 20261207-151823-52260007f056: frame head=v | accept | three fields per `:=` (left, `:=`, right); no Frame |

## 6. Files with neither a record nor a log (25)

Not run in the window, and no verdict is recorded (the cohort status is NOT_RUN, or the file is not in the registry). The expected change is R1 only.

| File | Cohort | `:=` lines | Left names | Old P0 evidence | Verdict | Expected under §2.3 |
|---|---|---|---|---|---|---|
| `call_data_revision/else_then_bare_return.lmx` | call_data_revision | 6,8 | `y` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `data_frames/001_own_and_retained_outer.lmx` | data_frames | 11,16,21,25 | `x` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `data_frames/002_multiple_depths.lmx` | data_frames | 8,12,17 | `count` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `data_frames/003_sibling_branches.lmx` | data_frames | 7,17 | `score` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `data_frames/004_recursive_own_data.lmx` | data_frames | 8 | `visits` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `data_frames/005_independent_activations.lmx` | data_frames | 6 | `count` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `data_frames/006_inactive_intermediate.lmx` | data_frames | 7,23,24 | `evaluations`, `value` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 7,23 (Q3) |
| `data_frames/007_code_local_isolation.lmx` | data_frames | 14 | `value` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 14 (Q3) |
| `data_frames/008_raw_graph_modifiers.lmx` | data_frames | 6,12,15,17 | `value` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 6,12,15,17 (Q3) |
| `data_frames/010_root_without_data.lmx` | data_frames | 2 | `local` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `data_frames/011_repeated_argument_binding.lmx` | data_frames | 8,9,13,14,15,18,19 | `x`, `y` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `data_frames/012_code_local_and_raw_record.lmx` | data_frames | 7 | `local` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `dynamic_binding/001_typed_own.lmx` | dynamic_binding | 5 | `x` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `dynamic_binding/003_computed_local.lmx` | dynamic_binding | 5 | `x` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `dynamic_binding/004_external_place.lmx` | dynamic_binding | 5 | `x` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `dynamic_binding/007_source_write_permission.lmx` | dynamic_binding | 8 | `x` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `dynamic_binding/008_frame_value_binding.lmx` | dynamic_binding | 11,13,22 | `value` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 13 (Q3) |
| `dynamic_binding/008_fused_update.lmx` | dynamic_binding | 15 | `values` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `dynamic_binding/009_fused_assignment.lmx` | dynamic_binding | 8 | `values` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `dynamic_binding/009_uninit_graph_write_rejected.lmx` | dynamic_binding | 6,7 | `value` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 7 (Q3) |
| `dynamic_binding/010_matrix_bridge_models.lmx` | dynamic_binding | 19,20,20,20,32,35,37,39,48,49,52,53,54,56,58 | `access`, `array`, `axis`, `components`, `count`, `format` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame; path or backslash-prefix left item on line 19,20,32,35,37,39,48,49,52,53,54,56,58 (Q3); `;` on line 20 delimits anonymous Structures (Q1) |
| `IMP/01-old-worked__tests__short_form_body_after_inline_return.lmx` | imported_revision_2026-12-01 | 7 | `length` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `IMP/01-old-worked__tests__t2.lmx` | imported_revision_2026-12-01 | 109,120,134 | `attempt`, `k`, `redoFlag` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame |
| `prefix_revision_2026-12-01/named_signature_reference.lmx` | prefix_revision_2026-12-01 | 14,14 | `left`, `right` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame; `;` on line 14 delimits anonymous Structures (Q1) |
| `t236_d08_assign_head.lmx` | top-level | 1 | `int` | none (not run) | NOT_RUN | three fields per `:=` (left, `:=`, right); no Frame; prefix head on line 1 (Q5) |

## 7. Unchanged cases (10)

Group heads (R2; the records already print `atom ":="` and no Frame): `current/assign_group_after_indent.lmx`, `assign_group_call_glued.lmx`, `assign_group_call_semicolon.lmx` (its `[SEMICOLON]` mark stays as recorded), `assign_group_call_spaced.lmx`, `assign_group_in_field.lmx`, `assign_group_token_end.lmx`, `assign_group_two_groups.lmx`, `t233_g05_empty_group_assign.lmx`.

Field start (R3; records): `assign_token_bare.lmx`, `assign_token_first_in_group.lmx`.

## 8. Questions for the lead (no change until answered)

1. **Semicolon.** The text makes `;` delimit anonymous Structures when no short form is open (lines 332 and 1441), and §2.3 says it "is not an ordinary actual separator". The lead's message says `f(a := 1; b := 2)` supplies two named actuals. Under the text, the expected tree is two anonymous Structures, each of three fields (`a`, `:=`, `1` and `b`, `:=`, `2`); "named actual" would then be a stage-3 reading. Which is the P0 expectation? It affects `prefix_revision_2026-12-01/named_signature_reference.lmx` (line 14) and `dynamic_binding/010_matrix_bridge_models.lmx` (line 20).
2. **Suffixed left item.** §6.3 (line 982) keeps the square suffix with the left item, so `values[index - 1] := 99` is one item, then `:=`, then the value. The only record of this shape prints the item as atoms (`r: T[5]`). Confirm that a suffixed left item prints the same way.
3. **Path left item without a colon.** `node\payload := 10` is expected as atoms `node`, `\`, `payload`, following `r: S\[5]name`. No record shows a bare path field. Confirm.
4. **§2.3 examples.** The set has no case for `f(a := 1 b := 2)` or `f(a := 1, b := 2)`. Add two small records with trees (exit 0)?
5. **Prefix head without a colon.** `@int := p` (`t236_d08_assign_head.lmx`) has no record, and no record shows how such a head prints. Decide, or leave it NOT_RUN?

Note on the old P0, not a request: it did not apply the old text to group heads (section 3). The records show this.

## 9. Not done in H27

- No record, registry entry, README or source file was changed.
- No check was run; the compiler window is closed.
- Method, not committed: a scanner classifies each `:=` by the item before it, and the 7 December receipts and logs supply the run evidence. The per-file rows in sections 5 and 6 were generated from that data.
