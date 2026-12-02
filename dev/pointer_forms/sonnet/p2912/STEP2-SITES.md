# Plan 29.12, step 2: where the kernel makes and reads an Array declared without a value

Sonnet, 2 December 2026, for Opus's design of step 2 ("An Array declaration creates its instance; no `uninit:Array`"; `next_core_tasks_v3.md#revision-20261202`).
Read-only: nothing here changes a file of s5. Lines are those of the stage `build2/opus-lw/stage-r1a/src/l2src` (equal to the editable source of each module at
head 21b0183d2: `lmx_graph`, `l2_graph_build`, `l2_graph_tool`, `lmx_types`, `lmx_checks` in `dev/pointer_forms/sonnet/s5/src/l2src`; `lmx_graph_run` in
`dev/pointer_forms/helper/s5/src/l2src`; `lmx_walk_values` in `dev/pointer_forms/haiku/s5/src/l2src`; the others are tree files). The probes ran on `l14d`.

## 0. The thing itself

A declaration `[3]int: a` or `[]int: a` without a value is today a **record of absence of composed TYPE**: one pointer cell of the pool of the type
`LMX_TYPE_UNINIT_COMPOSED` that holds the address of the TypeRef (`lmx_types.lm2:2099` `lmx_types_uninit_composed`, `:2104` makes the pool by
`lmx_arena_pointer_cells_profiled`, `:2118` `lmx_types_record_reference` reads the held address as the record's TypeRef, so `typeof` works on it).
It is no `LmxArray`: no storage, no length, no parent, no descriptor of an instance. The `uninit` constructor of a TypeRef (`LMX_TYPE_CTOR_UNINIT`) is another thing and stays:
it types the absence of an int, a word and a pointer (`lmx_types.lm2:365-367, 391-413, 1172, 1211, 1230, 1596, 1723`).
`lmx_types_uninit_array` (`:2090`) is the guard (only `CTOR_ARRAY` types) over `uninit_composed`; its one caller is the self-test `tests/dyn/types_ref_prefix.lm2:101` (row 120).
Both names are in the export list of `lmx_types` (`s5/tools/build.lm2:3580` and `:3583`) and have prototypes in the hand text `decl_types` (`build.lm2:1346`); the constant
`LMX_TYPE_UNINIT_COMPOSED 1001030` is a line of `decl_lmx` (`build.lm2:1157`).
`lmx_types_uninit_composed` also stands for a MODEL requirement without a value (`T: x` of a Structure model): the function tests `ctor != NONE`, not `ctor = ARRAY`; `lm_graph_build_absence` (below) gates by payload kind 3.

## 1. Producers: the sites that build an Array declaration without a value

| # | file:line | function | when it makes the record |
| --- | --- | --- | --- |
| P1 | `l2_graph_build.lm2:978` | `lm_graph_build_absence` (955) | a declaration `T: name` whose TYPE (a row, or a composed TYPE built by `lm_graph_build_type_reference`) has payload kind 3: no value written, no `nil`. Other payload kinds go to `lmx_graph_leaf_write` (a leaf of absence) |
| P2 | `l2_graph_build.lm2:1503` | `lm_graph_build_typed_composition` (1454) | `T: name nil`, the explicit declaration without a value, for a TYPE of payload kind != 2 (not a pointer); two or more values refuse (answer 2); names the record by `lmx_graph_name_address` |
| P3 | `l2_graph_build.lm2:1564` | `lm_graph_build_typed_composition` | an Array declaration with no initializer (`[3]int: a`, `[]int: a`, `[2][5]int: a`, a formal `[]int: a` of DATA): `if: initializer = 0` makes the record, else `lmx_graph_array_literal` builds the instance |
| P4 | `lmx_graph.lm2:4429` | `lmx_graph_publish_typed` (4388) | a computed declaration of a `type_form = 3` carrier published at execution: ctor ARRAY with one value (the name) |
| P5 | `lmx_graph_run.lm2:7740` | `lmx_graph_array_place` (7702) | an Array declaration reached in CODE at run time: the pieces compose (counts computed at execution through `lmx_graph_piece_counts_run`), a written literal builds the instance, otherwise the record |
| P6 | `l2_graph_tool.lm2:114-115` | `lm_graph_emit_node` (73) | the emitter of the native route writes the call `lmx_types_uninit_composed(arena, TypeRef)` into the generated code for each record of the pool type; the live Array is written by `lmx_array_new_int_with_reference` in the `else:` (line 117) |
| P7 | `types_ref_prefix.lm2:101` | self-test `type_ref_prefix_check` row 120 | the unit test of the record: `lmx_types_uninit_array(@ other, address_array)`, `record_reference` = the address, `lmx_range_stride` = `sizeof(@)` |

The Array **instance** producers, for the other branch of P3/P5 (what a declaration "creates the instance" would take over): `lmx_array_new_dense`, `_described`, `_typed`
(`lmx_array_owned.lm2`), `lmx_array_new_int_with_reference` (P6's `else:`), the literal builders `lmx_graph_array_literal` (called by P3, P5) and `lmx_graph_array_literal_described`
(`lmx_graph_run.lm2`). The axes of a written count are in the TypeRef (`lmx_types_reference_parts`); the computed ones are known only at P5.

## 2. Readers that treat the record differently from an Array instance

A. **Direct tests of the pool type `LMX_TYPE_UNINIT_COMPOSED`**

| file:line | function | what it does with the record |
| --- | --- | --- |
| `lmx_graph.lm2:1979` | `lmx_graph_is_nil` (1969) | the comparison with `nil` ("a record of a composed or model requirement without a value"); a ready empty Array answers 0 |
| `lmx_graph.lm2:5020-5021` | `lmx_graph_dump_formal` (5009) | prints a formal of the DATA that is such a record as `T: name` (`lmx_graph_dump_absent_place`, 5000) |
| `lmx_graph.lm2:5319-5330` | `lmx_graph_dump_at` (5266) | prints a field of the graph: a named record as `T: name`, an unnamed one as `nil: T` (`lmx_graph_dump_nil`, 3087) |
| `lmx_graph_run.lm2:7946-7947` | `lmx_graph_eval_value` (7911) | an operand that is the record: answer **5** (a place without a value) before the scalar/array arms |
| `lmx_graph_run.lm2:8107-8108` | `lmx_graph_eval_value` | the same for a value read from a place/path: answer **5** |
| `l2_graph_tool.lm2:114` | `lm_graph_emit_node` | P6 |
| `lmx_types.lm2:2118` | `lmx_types_record_reference` (2112) | the record's TypeRef is the held address, not a prefix word (a live Array has `pool\type_ref` and a prefix) |
| `lmx_checks.lm2:36-70` | `lmx_l3_type` | no arm for the type: a record of this pool answers 0 (a live Array's pool role decides elsewhere) |

B. **Readers that take the record and a live Array alike through `lmx_types_record_reference` (they see the TypeRef; whether the Array has storage is decided later, if at all)**

| file:line | function | role |
| --- | --- | --- |
| `lmx_graph.lm2:523` | `lmx_graph_record_class` | the class of a typed record from its TypeRef |
| `lmx_graph.lm2:1837` | `lmx_graph_pointer_admit_in` | admission of an address into a pointer by the TypeRef of the target |
| `lmx_graph.lm2:2079` | `lmx_graph_array_step` | the element stride: guarded first by `lmx_graph_dense_array`, which is 0 for the record (answer 4) |
| `lmx_graph.lm2:3058, 3075` | `lmx_graph_print_element` (3048) | `@(path[i])` for a target that is an element of a dense Array: a record never matches |
| `lmx_graph.lm2:3651` | `lmx_graph_typeof` | `sys\typeof`: "the canonical description of its typed record, an absence one included" |
| `lmx_graph.lm2:3742` | `lmx_graph_declaration_parts` | parts of a declaration from the record's TypeRef |
| `lmx_graph.lm2:4818-4821` | `lmx_graph_dump_token` (4757) | token form of an unnamed record: `nil: T` through `lmx_graph_is_nil` |
| `lmx_graph.lm2:5001, 5284, 5333, 5366, 4914, 5149, 5017` | `dump_absent_place`, `dump_at`, `dump_formal`, `dump_block`, `lmx_graph_typed_place` users | the print of a typed place, named record or live Array |
| `lmx_graph_run.lm2:3054` | `lmx_graph_binding_name` | a typed record is a place (`place[0] := 1`) |
| `lmx_graph_run.lm2:6423` | `lmx_graph_block_declaration` (6316) | `required_kind := 10`: a typed record is a leaf for the `required` receiver of a block declaration |
| `lmx_graph_run.lm2:6536` | `lmx_graph_block_body` (6475) | a typed record counts as a declaration-like statement of the body |
| `lmx_graph_run.lm2:7903-7908` | `lmx_graph_array_typeof` (7889) | `typeof` of an Array operand: the TypeRef of the record or the instance |
| `lmx_graph_run.lm2:11526` | `lmx_graph_own_kind` (11522) | "Physical Array declaration, initialized **or represented by its TypeRef alone**": answers 10 for both |
| `lmx_graph_copy_owned.lm2:2453` | `lmx_copy_dense_new` | the TypeRef of the source of a dense copy |
| `lmx_walk_values.lm2:3861` | `lmx_value_array_at` | the element type of an Array value |
| `l2_graph_tool.lm2:108, 146, 215` | `lm_graph_emit_node` | the TypeRef is emitted first, then the record or the instance |

C. **`required`, path read, GC: no direct test, the behaviour comes from A and from the walker**

- `required`: `lmx_graph_formal_required` (`lmx_graph_run.lm2:1441`) reads the mark of the declaration; the reached line `required: a` is `lmx_graph_block_required` (13037), which refuses 5 when
  `held\present = 0` or the row is not loaded. An Array record is not a `present = 0` value of the walker (no arm for it in `lmx_walk_values.lm2`; the `own\present := 0` at 5763 is the DEFAULT of an input), so
  **`required: a` after `[3]int: a` is accepted today** (probe). That is a result of the record being a typed place (6423), not a test of the absent Array.
- path read: the answer 5 of 7946 and 8107 is the whole of it (`a[1]`, `length(a)`, `S\a`).
- GC: `lmx_gc_graph.lm2:187-190` reads the one held address of any pointer pool through `pool\pointer_read`, so the record keeps its TypeRef alive; `lmx_gc_mark_types` (628) keeps the interned TYPEs.
  There is no UNINIT_COMPOSED arm in the collector, the copier (`lmx_graph_copy_owned`, `lmx_reparent`) or the walker.

D. **Absences that are NOT the Array's and stay** (so step 2 does not touch them): the leaf of absence of a row (`lmx_types_absent_of`, `lmx_types_uninit_description`: `lmx_graph.lm2:425, 1691, 1748, 1849, 1884, 1976, 1997, 2434-2459, 2577, 3193`;
`lmx_graph_run.lm2:5002, 5038, 5476, 5561, 5566, 5597`; `l2_graph_tool.lm2:153, 342-346, 379-383`), the null pointer, the `uninit` ctor of int/word/pointer.

## 3. What the current build answers (probes on `l14d`, programs in the scratchpad `defect/probes/s2_*.lm3`)

| program (inside `run:`) | answer | read as |
| --- | --- | --- |
| `[]int: a` then `if: a = nil` | run 4 | the comparison `Array = nil` is not evaluated at all on this build, record or not |
| `[3]int: a` then `data\seen := length(a) + 39` | run 5 | P3 record: `length` of it refuses 5 (place without a value) |
| `[3]int: a`, `a[1] := 5`, then `a[1]` | run 5 | the write through the index refuses 5 |
| `[3]int: a`, `data\seen := a[1] + 42` | run 5 | the read refuses 5 |
| `[3]int: a`, `required: a` | exit 0 | accepted (section 2C) |
| `[]int: a`, `[]int: b [1 2]`, `typeof(a) = typeof(b)` | exit 0, seen 42 | the record has the TypeRef of the instance |
| `[3]int: a`, `[3]int: b [1 2 3]`, `a := b` | run 4 | Array assignment is not there yet (step 3) |

## 4. My controls whose expectation changes by this step (written under the old norm, `controls/EXPECTED.tsv`)

The `_absent` rows of an Array head expect `if: x = nil` to hold (typed absence); under step 2 an Array declaration has an instance, so they change:
`T03_absent` (`[]Model: arr`), `T04_absent` (`[]int: values`), `C03_absent` (`[]@int: pointers`), `C05_absent` (`[][]int: plane`), `C06_absent` (`[][][]int: arr`),
`C07_absent` (`[][3]int: plane`), `C08_absent` (`[2][5]int: plane`), `C09_absent` (`[2]Model: models`), `C10_absent` (`[]@[]int: links`), `C11_absent` (`[]@@int: chains`),
`C13_absent` (`[]@: refs`), `D08_absent` (`[5]@: voidarray`), `Z01_absent` (`[0]int: z`). The rows with a POINTER head (`C04`, `C12`, `C14`, `Q02`: `@[]int`, `@[]@int`, `@[]Model`, `@[]Lib\T`)
keep the typed absence of a pointer. I rewrite them when step 2 is designed (the expected value is the norm's: an instance, `length` and `typeof` readable, no `nil`), not before.

## 5. Questions the sites raise for the design (not decided here)

1. P1 and P2 gate on payload kind 3 and on "not a pointer", which also catches a MODEL requirement (`Model: x`, `[]Model`). Step 2 names only Arrays: does the record for a model requirement without a value stay (it is `uninit_composed` too)?
2. P5 (the run-time place) has computed counts: an Array "with all axes given is fixed" only after `lmx_graph_piece_counts_run`; whether a computed count is a given axis (allocate at once) is a rule of the step.
3. Readers 2A `eval_value` answer 5 for the record: with an instance the read must instead meet storage. "No zero-fill promise": an element read before a write has no defined value, so the read of an element of an unwritten dense store needs a norm (today only a record reads 5).
4. `lmx_graph_own_kind` (11526) already answers 10 for "represented by its TypeRef alone"; after step 2 only the instance branch remains.
5. Native emission (P6): the generated code for an Array declaration has to call the instance constructor with the axes; the record call disappears from emitted programs and the emitter's `if:` at 114 goes.
