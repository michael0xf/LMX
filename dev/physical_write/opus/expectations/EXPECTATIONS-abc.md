# The new expectations of rows a, b and c (physical write)

Opus, 30 November 2026. Fable decided the outcomes of these rows in 9.7 (`OPUS-FABLE-PW-COUNTER-LISTS-20261130-02`). He
asked for the exact lines of the new expectations before the candidate's run. The lines follow from table 3.1 of the
design (draft 7) and from the graph printer, `lmx_graph_dump_at` in `lmx_graph.lm2`, :3388-3440:
- a kind-5 record prints `@: name int @target`;
- a kind-6 record on a named Structure prints `@: name Target`;
- an int record prints `int: name n`.

The new `.expected` files are in `tests/graph/` here. Each differs from `selfbuild/tests/graph/` only by the lines
below. The pins are in `dev/acceptance/a4-wide/graph-full-*.tsv`, column `pin`. They change when the candidate's set
lists are made.

## a. `checks_reference_path_int_takes_structure`

`shared\Observed\q := A[0]`: `A[0]` is an untyped reference (kind 7) to the Structure B. By rule e, q becomes a kind-6
record on B. `shared\Observed\seen := 1` runs, and the answer is 0.

```diff
-        int: seen 0
-        @: q int
+        int: seen 1
+        @: q B
```

Pin (`graph-full-1.tsv:34`): `1 1 4` → `0 1 0`.

## b. `checks_reference_path_structure_takes_int`

`shared\Observed\p := A[0]`: `A[0]` is an untyped reference to the int cell of v. By rule e, p becomes a kind-5 record
on v. `seen := 1` runs, and the answer is 0.

```diff
-        int: seen 0
-        @: p 0
+        int: seen 1
+        @: p int @v
```

Pin (`graph-full-2.tsv:33`): `1 1 4` → `0 1 0`.

## c. `uninit_reference_visibility`

`D\p := 0` writes `{int 0}` named p by rule b. Then `typeof(D[0])` is the type of an int cell, 2 (`typeof.expected`:
`t_cell 2`). The printed data of `build` show D as `@: p int` after both writes today; they do not show the writes of
the activation (Fable 9.7). Only `after_null` changes.

```diff
-        int: after_null 1001025
+        int: after_null 2
```

The pin (`graph-full-1.tsv:167`) stays `0 1 0`.
