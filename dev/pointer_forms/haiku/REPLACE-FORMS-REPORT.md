# REPLACE-FORMS-REPORT: phase B dry run (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B preparation (Opus). Rules and decisions: REPLACE-FORMS-README.md.
Run on a dry copy only (build2/haiku-pf-dry/, ignored by git). The tracked tree is not changed.
Source: main (commit fda8fe2c17b2bba1f7b21031b4cf21f4648140d2). Script: replace_forms.py.

## 1. Scope

In scope: 8683 tracked .lm2 and .lm3 files. Excluded (count):

- tests/*examples (derived from docs/, through their registrars): 934
- docs/ (documents; spec examples go through their registrars): 821
- history-named paths: 67
- steps/handoff (frozen hand-over snapshots): 18

## 2. Rules: changed lines and applications (run 1)

| rule | meaning | lines changed | applications |
|---|---|---:|---:|
| R1 | postfix declaration: T@: name v -> @T: name v (T@@ -> @@T) | 77816 | 77816 |
| R2 | postfix cast: (T@) -> (@T), also (const: T@) inside a cast | 72684 | 78337 |
| R3 | sizeof(T@) -> sizeof(@T) | 2389 | 2391 |
| R4 | postfix result T@ -> @T | 0 | 0 |
| R5 | @: name T v -> @T: name v (T concrete, a value follows) | 7006 | 7006 |
| R6 | @: name T -> @T: name (T concrete, statement end) | 982 | 982 |
| R7 | formal (@: p T) -> (@T: p) (T concrete, the group closes) | 97 | 97 |
| R8 | result @: T -> @T | 0 | 0 |
| R9 | @: name void v -> @: name v | 14713 | 14713 |

Lines changed (any rule): 146758 in 908 files. Lines flagged: 16461.

## 3. Flags: not changed, for a person (grouped by reason)

| reason | occurrences | distinct words | most frequent words (count) |
|---|---:|---:|---|
| 2-argument cast @: T (not in the table) | 10925 | 240 | void (4780), c.Lmx (1785), int (1041), char (522), c.LmxArena (484), c.LmP0Text (263) |
| postfix with three @ (not in the table) | 5590 | 16 | c.LmP0Node@@@ (3090), c.LmP0Text@@@ (1514), char@@@ (458), c.LmP0Document@@@ (122), c.L2GraphPlace@@@ (90), c.L2UsePlanEdge@@@ (74) |
| double prefix @@: with a type (not in the table) | 2489 | 74 | void (1696), int (369), char (152), c.Lmx (45), c.FILE (19), c.LmP0Text (15) |
| type before the name (@: T name) | 799 | 360 | char kind (58), char receiver (56), char impl (56), int p (41), char c0 (13), char c1 (13) |
| capitalised word after the name, not on the list: type or role? | 686 | 84 | ZeroX (78), Point (76), A (44), E (39), Box (36), D (36) |
| postfix type not on the concrete list | 636 | 26 | c.DevJson (281), c.DevMember (133), c.WCHAR (86), c.void (54), c.DevSection (19), c.LmxScalarLiteral (16) |
| capitalised name first (@: Name word): type or role? | 617 | 208 | Hw (65), MainLetter (24), MixaCell (21), Inner (18), A (17), R (15) |
| triple prefix @@@: (not in the table) | 548 | 80 | c.LmP0Node (132), c.LmP0Text (72), m_node_cell (29), own_decl_cell (21), own_name_cell (19), char (17) |
| c.X word not on the concrete list | 67 | 25 | c.void (13), c.LmxScalarType9 (12), c.WCHAR (6), c.LmxProcessDeadline (4), c.L2ForeignPair (3), c.PNode (3) |
| postfix in another context (not in the table) | 17 | 1 | c.LmxScalarABI@ (17) |

Full grouped list: REPLACE-FORMS-FLAGGED.tsv. Every flagged line: the --lines file (build2, not versioned).

## 4. Kept by rule (not changed, not flagged)

| kept as | occurrences | most frequent words (count) |
|---|---:|---|
| untyped reference @: name or @@: name | 17773 | @: value (1219), @: cell (1203), @: raw (982), @: Observed (598), @: main_case (465), @: source (406), @: target (392), @: leaf (385) |
| value expression after the name (call, path or index) | 3742 | c.lmx_graph_get_in (735), node (584), fd_cell (182), c.lmx_graph_int (144), lmx_graph_get_in (119), runtimeView (99), lmx_graph_formal_raw (88), c.lmx_graph_value_in (75) |
| lowercase word after the name: value (inventory-B rule) | 657 | raw (176), place (44), b (33), p (31), first (30), field (26), element (17), ref (16) |
| role word after the name (value, Model, Resource) | 215 | Model (204), value (11) |

## 5. Held by scope (not changed)

- fn:/sub: head lines: 53457 lines, 111875 withdrawn-looking forms in them. Phase C refuses these forms, so the heads need a decision before phase C.
- c.array lines: 31 lines (decided after the inventory, per Fable 3).

## 6. Per folder (run 1)

| folder | files | files changed | changed lines | flagged lines | held lines |
|---|---:|---:|---:|---:|---:|
| dev/l2src_sandbox | 2904 | 121 | 3160 | 5584 | 7833 |
| l2src/tests | 1213 | 0 | 0 | 138 | 1867 |
| steps/witnesses | 1123 | 163 | 468 | 554 | 3032 |
| selfbuild/tests | 1084 | 118 | 1378 | 1126 | 2935 |
| dev/test_migration | 861 | 27 | 46 | 90 | 67 |
| dev/leaf_writer | 523 | 213 | 80611 | 4918 | 19083 |
| dev/structural_call | 209 | 12 | 6474 | 88 | 1785 |
| dev/pointer_forms | 165 | 18 | 5534 | 179 | 2304 |
| dev/physical_write | 110 | 63 | 20389 | 999 | 5614 |
| dev/double_kernel | 97 | 2 | 4 | 0 | 30 |
| selfbuild/src | 75 | 68 | 23035 | 1199 | 5514 |
| tests/l2 | 59 | 0 | 0 | 0 | 0 |
| dev/mixa_sandbox | 55 | 0 | 0 | 861 | 648 |
| dev/script_ports | 45 | 44 | 1601 | 53 | 1152 |
| dev/names_p1_2 | 42 | 0 | 0 | 0 | 88 |
| selfbuild/tools | 37 | 35 | 1090 | 65 | 462 |
| l2src | 22 | 0 | 0 | 12 | 103 |
| dev/l2_frontend_diag | 16 | 2 | 4 | 0 | 32 |
| tests/parser | 16 | 0 | 0 | 15 | 18 |
| tools/lmx_dev | 16 | 11 | 372 | 387 | 141 |
| tools/l2 | 8 | 8 | 451 | 173 | 224 |
| dev/path_step | 3 | 3 | 2141 | 20 | 556 |

## 7. Sample diff per rule (first three changed lines per rule)

- R1 `dev/double_kernel/sonnet/cdouble/c_double_back_recursion.lm2:4`
  - before: `char@: endp 0`
  - after:  `@char: endp 0`
- R1 `dev/double_kernel/sonnet/cdouble/c_double_back_recursion.lm2:16`
  - before: `char@: tmp c.malloc(64U)`
  - after:  `@char: tmp c.malloc(64U)`
- R1 `dev/double_kernel/sonnet/cdouble/d_helper_original_recursion.lm2:4`
  - before: `char@: endp 0`
  - after:  `@char: endp 0`
- R2 `dev/leaf_writer/haiku/l1_2_sites/src/l2src/l2_graph_tool.lm2:62`
  - before: `char@: name (cast: (char@) c.lmx_graph_name_of(g, address))`
  - after:  `@char: name (cast: (@char) c.lmx_graph_name_of(g, address))`
- R2 `dev/leaf_writer/haiku/l1_2_sites/src/l2src/l2_graph_tool.lm2:81`
  - before: `char@: local (cast: (char@) name_storage\failure)`
  - after:  `@char: local (cast: (@char) name_storage\failure)`
- R2 `dev/leaf_writer/haiku/l1_2_sites/src/l2src/l2_graph_tool.lm2:82`
  - before: `char@: spelled (cast: (char@) name_storage\returned)`
  - after:  `@char: spelled (cast: (@char) name_storage\returned)`
- R3 `dev/leaf_writer/haiku/l1_2_sites/src/l2src/l2_graph_tool.lm2:309`
  - before: `c.Lmx@@: ordered (cast: (c.Lmx@@) c.calloc(limit, sizeof(c.Lmx@)))`
  - after:  `@@c.Lmx: ordered (cast: (@@c.Lmx) c.calloc(limit, sizeof(@c.Lmx)))`
- R3 `dev/leaf_writer/haiku/l1_2_sites/src/l2src/l2_graph_tool.lm2:1121`
  - before: `formals := (cast: (char@@) c.calloc(count + 1U, sizeof(char@)))`
  - after:  `formals := (cast: (@@char) c.calloc(count + 1U, sizeof(@char)))`
- R3 `dev/leaf_writer/haiku/l1_2_sites/src/l2src/l2_graph_tool.lm2:2776`
  - before: `names := (cast: (char@@) c.calloc(n, sizeof(char@)))`
  - after:  `names := (cast: (@@char) c.calloc(n, sizeof(@char)))`
- R5 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:96`
  - before: `@: th_n_cell int (cast: (@: int) (@ c.l1_th_n))`
  - after:  `@int: th_n_cell (cast: (@: int) (@ c.l1_th_n))`
- R5 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:97`
  - before: `@: in_finally_cell int (cast: (@: int) (@ c.l1_in_finally))`
  - after:  `@int: in_finally_cell (cast: (@: int) (@ c.l1_in_finally))`
- R5 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:98`
  - before: `@: fnn_cell int (cast: (@: int) (@ c.l1_fnn))`
  - after:  `@int: fnn_cell (cast: (@: int) (@ c.l1_fnn))`
- R6 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:191`
  - before: `@: names char`
  - after:  `@char: names`
- R6 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:192`
  - before: `@: th int`
  - after:  `@int: th`
- R6 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:193`
  - before: `@: thn int`
  - after:  `@int: thn`
- R7 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:286`
  - before: `const: (@: name_node c.LmP0Node)`
  - after:  `const: (@c.LmP0Node: name_node)`
- R7 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:287`
  - before: `const: (@: params_node c.LmP0Node)`
  - after:  `const: (@c.LmP0Node: params_node)`
- R7 `dev/l2src_sandbox/l1_backend_state_helpers.lm2:288`
  - before: `const: (@: third c.LmP0Node)`
  - after:  `const: (@c.LmP0Node: third)`
- R9 `dev/l2src_sandbox/l2_driver.lm2:227`
  - before: `@: head void item`
  - after:  `@: head item`
- R9 `dev/l2src_sandbox/l2_driver.lm2:243`
  - before: `@: head void c.lmx_arena_ref_value(item, 0U)`
  - after:  `@: head c.lmx_arena_ref_value(item, 0U)`
- R9 `dev/l2src_sandbox/l2_driver.lm2:275`
  - before: `@: value void 0`
  - after:  `@: value 0`

## 8. Idempotence

- Run 1 (apply to the snapshot of main): 146758 lines changed in 908 files.
- Run 2 (apply again to the run-1 output): 0 lines changed in 0 files. PASS: a second run changes nothing.

## 9. Lists

- Concrete type words: 245 (REPLACE-FORMS-TYPES.tsv, with the source of each word).
- Role words kept: Model, Resource, value.

