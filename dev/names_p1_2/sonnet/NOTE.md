# P1.2 code: delivery note (Request ID OPUS-SONNET-P1-2-CODE-20261129-01)

Patch: `dev/names_p1_2/sonnet/p12.patch`, SHA-256 `f09e9e2cb7ff80304a9a99babab1ac76ea45d08fc182995e40dae80852505e2a`.
Dry copies: `build2/sonnet-p12/dry/selfbuild/`. Base: HEAD `9c2d8d472`; the three files are unchanged since `5fa4b387e`.
`git apply --check` passes on the checkout; applying to HEAD copies reproduces the dry files byte for byte.
Not built, not run. The checkout, `inputs.sha256` and the lock were not touched.

## 0. Blocker found while reading: a `([]char: k)` formal is not an Array place

`selfbuild/src/l2src/l2_graph_build.lm2:1175-1189` returns 0 for a char base without a written square literal
(`if: item = 0 || (item flags and SQUARE) = 0U`). `typed_place` and `build_place` do not take the head `[]char`, so
the formal becomes a plain Frame headed `[]char`: own kind 0, a Structure-model formal. My branch is not entered.
With this patch alone rows 2, 3, C1b and C1c stay refused (4), and row 6 answers 4 through the Structure path, not
through the relation. Found by reading only; a graph dump of `p12_r02.lm3` would confirm it.

Recommendation (outside my three files): at `:1183` return 0 only when `item != 0` and it is not square, and call
`lm_graph_char_literals` only when `item != 0`. Then `[]char: k` without a literal reaches `:1222` and gets
`lmx_types_uninit_composed`, as `[]int: a` does. This changes every char array declaration without a value, locals
included, so it needs the regression set. I did not edit that file.

## 1. Files

| File | + | - |
| --- | --- | --- |
| `selfbuild/src/l2src/lmx_types.lm2` | 106 | 0 |
| `selfbuild/src/l2src/lmx_graph_run.lm2` | 41 | 13 |
| `selfbuild/tools/build.lm2` | 6 | 2 |

## 2. No range classifier by type, no pool code lists

The added lines hold no `lmx_range_type_of` and no `LMX_TYPE_ARRAY_OF_*`. The accessor asks
`lmx_range_cell_pool` once and reads the pool kind and the TypeRef prefix from that answer (your addendum).
Static checks only: no new level drop over one step, no blank line inside a block, no new binding name that is a
language word.

## 3. Branches and the design rows that reach them

| Branch | Rows |
| --- | --- |
| admits: required rank 0, returns -1 | Q |
| admits: same description, returns 1 | 1, 2*, 3*, 5, F, G; E, H (len) |
| admits: element base differs, 0 | 6*, 7, 8 |
| admits: one axis, written size equals / differs | 9, L / A, B, H (fixed), M, C2a-c (the other candidate) |
| admits: one open axis, any rank, 1 | 4, 10, D, I, J |
| admits: rank differs, 0 | K, N |
| admits: available extents match / differ or unavailable | O (w3 of M), P (6) / O (w3 of Q), P (9) |
| graph_run own 10: admitted 1 / 0 / -1 | admitted rows / refused rows / Q |
| admit_value: reference tagged DESC goes as it is | every Array actual |
| work_snapshot_value: row cell is the Array | admitted rows whose body reads the formal |

`*` needs section 0.

Reached by no row (named; remove or add a row):

- `admits`: required is no description (impossible under own kind 10); actual description 0 (null descriptor, an int
  or a Structure actual); `have_rank = 0U` (an Array record always has rank 1 or more); depth differs (pointer
  Arrays); `malloc` failure.
- `lmx_types_available_axes`: the invalid input guard; the null-axes cases (the relation calls it only for rank 2 or
  more); overflow; a zero product; a length that does not divide.
- `lmx_types_array_record`: `arena = 0`, `value = 0`, pool 0, a pool that is no Array, `type_ref = 0` (a char Array
  without a TypeRef, such as a message text).

Suggested rows: an int actual and a Structure actual at an Array formal, both expected 4.

## 4. Changed sites and what a caller with a non-array formal receives

`lmx_graph_admit_value`, the transport condition. A reference tagged DESC now reaches `lmx_graph_admit_field` as the
referent (null stays null) instead of a new pointer cell holding it. Callers: `l2_graph_tool.lm2:439` (emitted
native code) and `lmx_graph_run.lm2` HEAD lines 4688, 4696, 5884, 5901, 7140, 7151, 7234, 7309, 7320, 7396, 8388,
11480. By formal, read from the code:

| Formal | Before | Now |
| --- | --- | --- |
| int or profile scalar | returns before the condition | same |
| uninit int reference (kind 8) | 4 | 4 |
| reference place (kind 6 or 9) | 4 | 4 |
| Structure model (kind 4; today also `[]char: k`) | `admit_paths` refuses a non-Structure, 4 | same: it never receives the Array |
| other kinds | 5 | 5 |
| typed pointer, own kind 10 rank 0 | 5 | relation -1, then 5 |
| Array formal, own kind 10 | 5 | the relation: the Array itself, or 4 |

`lmx_graph_admit_field`: `lmx_graph_own_kind` is still asked once per call, so an int and a Structure formal make no
new range lookup. `lmx_graph_admit` reaches the same branch; I found no caller of it in `l2src`.

`lmx_graph_work_snapshot_value` (callers `:1335` supplied, `:413` captured with a held Value, from `:323` and `:874`):
for any DESC reference with a non-null `ref` the row cell is the referent, no longer a pointer cell; `row value` is
unchanged. For a captured descriptor of an existing caller, readers through the held Value answer as before; readers
through the row cell (`lmx_graph_resolve`: length, index) now see the Array itself.

Your three answers as written: (1) length is `c.lmx_graph_count`; (2) `lmx_types_array_record` in the module of types,
one pool lookup, null answers 0, comment names §29.8.2; (3) `row value` is kept, only `cell := value ref`. The readers
that need it: `lmx_graph_select_binding` (`:2743-2745`, held) into `lmx_graph_eval_record` (`:6032-6037`) and
`lmx_graph_work_require` (`:849-853`).

## 5. Open questions

1. Section 0: who changes the builder.
2. `type = c.LMX_TYPE_DESC` compares the whole type, as in the task. A negative (immutable) descriptor type would
   still be boxed and refused at an Array formal. I found no producer of one. If a row finds it, compare
   `c.lmx_type_base` in both places.
3. On `malloc` failure (rank 2 or more) the relation answers 0, so the caller sees 4. Recommendation: keep.
4. `lmx_graph_flat_array_extent` is unchanged. Sharing would need one more exported scan giving the zero flag, the
   open count and the product, keeping the early answer at the first zero. Please record the duplicate as a debt.
5. Names: the parameter `length` is `item_count`, because `length` is a receiver word
   (`lm_compiler_receiver_word`). `lmx_types_available_axes` is not exported: no other module calls it. The names
   list got two names (`lmx_types_array_admits`, `lmx_types_array_record`); if your «third exported name» meant the
   helper too, it is one line in each place.
