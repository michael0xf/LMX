# П1.2, revision 2 — an Array of int or of char as the actual of a formal declared with an array type

> **Редакция автора 2 декабря** (`docs/spec/REVISION_2026-12-02_ARRAYS.md`, обзор `design/astra/`). Договор
> Array-аргумента (actual без копии, `row.cell = actual`, TYPE и тождество источника в формале) заменён: Array-формал
> получает копию в своё storage, alias — только указательным формалом; Q1c (открытый `[]int` длины 3 в `[3]int`) не
> переносится; `uninit_composed` для `[]char` снят; выбора одноимённых объявлений по типу actual нет. Проект
> переписывается до реализации (пункт 29.12, шаг 6; Astra, CALLS_NAMES_AND_DATA 4.2).

From: opus (lead of plan v3 since 2026-11-29). Revision of coder's `DESIGN-P1-2.md` (copy in git:
`steps/handoff/coder-20261129/designs/`) after Fable's review `OPUS-FABLE-P1-2-DESIGN-20261129-01`
(`design/names-p1-2/REVIEW-P1-2.md`). Every point of the review is taken. No code before Fable agrees
to this revision. The plan's item is §1, «буквальные идентификаторы и ключи из строк», item 2.

## 1. Decisions

| Question | Decision | Source |
| --- | --- | --- |
| Q1 | Same base and same depth; rank as in O6. An open axis of the formal takes any extent. A fixed axis of the formal is compared with the extent the value has now, from its TYPE plus its length. | Fable Q1; `ARRAY_STORAGE.en.md:307-309` |
| Q1c | A fixed axis of the formal against an open axis of the value is admitted after a check of the current extent. An extent that TYPE plus length cannot give is refused. | `TYPE_DECLARATION_FORMS.md:485-489`, `CORE_SEQUENCES_REGEX.en.md:225-227`, `ARRAY_STORAGE.en.md:179-180`, `:322-323`, `:626-632` |
| Q2 | The formal receives the value itself: no copy, no retagging. | `ARRAY_STORAGE.en.md:327-330`, `LMX_semantics.en.md:461`, `:466` |
| Q3 | Formals of ordinary functions, including a named actual (`len_int(a := Sizes\sizes)`) and a formal under a modifier. A result typed as an array stays with the square subparser. | Fable Q3, O5 |
| Q4 | A refused actual answers 4, the common refusal of a call that reached admission. No new message, no new family. | `LMX_semantics.en.md:2052`, `:2739-2740`, `CORE.md:384`, `ARRAY_STORAGE.en.md:634-638` |
| O6 | Decided by the author's clarification (Astra, `ASTRA-ARRAY-ADMISSION-20261129-opus`; it replaces her earlier answer to `FABLE-CODEX-P12-RANK-20261129-01`). Admission runs from the more specific type to the more general one. A formal of one open axis, `[]int: a`, receives a `[2][3]int` matrix as a flat sequence of int: `len_int(M\m)` gives 6. The value's TypeRef, both axes, backing and identity are kept. There is no reverse admission from `[]int` to `[2][3]int`: a length of 6 alone does not prove the shape 2×3. | the author via Astra; `ARRAY_STORAGE.en.md:325-327` |
| O6b | A one-axis requirement with a written size is flat too: `[N]T` sets T and the flat length N, so `[2][3]int` satisfies `[6]int: a` and the matrix passes with its own TypeRef. A requirement of two or more axes keeps its rank: `[2][3][4]int` at `[][4]int: a` is refused, since neither 24 nor 4 proves how three axes fold into two. Projecting several axes would need the author. | Astra via Codex, `FABLE-CODEX-P12-COARSER-20261129-01`; `ARRAY_STORAGE.en.md:125-126`, `CORE_SEQUENCES_REGEX.en.md:223-224` |

## 2. The mechanism

1. **One relation in the module of types** (`selfbuild/src/l2src/lmx_types.lm2`):
   - `lmx_types_available_axes(axes; rank; length; out)` answers per axis (Fable, change 3). An axis fixed by the
     value's type is always available as written. An open axis is available only when it is the single open one,
     the product of the others is positive, and the division of the length by it is exact. Otherwise that one axis
     is "unavailable". The product is checked against wraparound, as `lmx_graph_run.lm2:6206` does. A null axes
     pointer of the four fixed descriptions reads as one open axis, as the dump reads it (`lmx_graph.lm2:2867`).
   - `lmx_types_array_admits(arena; required; actual; length)` answers 1 or 0, by the decided relation (O6, O6b):
     1. Canonical identity of the two descriptions admits at once.
     2. Otherwise both descriptions are read by `lmx_types_reference_details`, and the element requirement (base and
        depth) must be equal.
     3. A requirement of one axis admits a value of any rank. If its axis has a written size, the size is compared with
        the value's current length. The value's rank and type axes are not consulted.
     4. A requirement of two or more axes needs a value of the same rank. Each axis the requirement fixes is compared
        with the value's available extent; it refuses only when such an axis is unavailable or different. Example: a
        `[][][3][4]int` value at `[][][][4]int: a` is admitted, because the one required extent is fixed by the value's
        type (`ARRAY_STORAGE.en.md:320-321`).
     Nothing is cached for the pair of types.
   - `lmx_graph_flat_array_extent` (`lmx_graph_run.lm2:6192-6217`) answers another question: does a count fit the axes
     (Fable, change 4). It shares one scan of the axes with the helper: the product of the fixed axes, the number of open
     ones, a zero extent. If sharing would change any construction answer, for example the early answer on a zero
     extent (`:6203-6204`), the function stays as it is and the duplicate is recorded as a debt.
   - Only functions another module calls get a declaration in the generated header text and the names list of
     `tools/build.lm2` (`:1334`, `:3425`), as `lmx_types_record_reference` has.
2. **The Array itself reaches the admission, by the tag of the transport** (Fable O4 and change 2). In
   `lmx_graph_admit_value` (`lmx_graph_run.lm2:4630`) the condition reads no description. `lmx_walk_value_cell` already
   tags a reference to an Array as `LMX_TYPE_DESC` (`lmx_walk_values.lm2:1330-1331`), and `lmx_graph_result_cell`
   already takes a returned Array itself by that tag (`lmx_graph_run.lm2:5987-5990`). The condition takes the referent
   itself for graph kind 4 or for a reference tagged `LMX_TYPE_DESC`. `lmx_walk_value_materialize` no longer boxes an
   Array into a new pointer cell.
3. **The branch for a formal of own kind 10** in `lmx_graph_admit_field`, before the Structure branches:
   - The requirement is read from the binding leaf of the formal, unwrapped as `lmx_graph_own_kind` does
     (`lmx_graph_run.lm2:9741`), so a formal under `required:` reads its own declaration (Fable O5).
   - **The guard** (Fable, change 1): own kind 10 is wider than arrays. A typed pointer declared without a value gets
     the same cell: `lm_graph_build_typed_composition` (`l2_graph_build.lm2:1147`) ends in `lmx_types_uninit_composed`
     (`:1221-1222`), which accepts rank 0 with a depth (`lmx_types.lm2:816-827`). The array relation is entered only
     for a requirement of rank at least 1. A requirement of rank 0 keeps today's path and answer.
   - The actual's description is read from its own record (`lmx_types_record_reference`) and its length from its Lmx
     header. The new code uses no `lmx_range_type_of` and no list of pool codes (Fable O3). The range index inside
     `lmx_types_record_reference` stays the one existing transition point that §29.8.2 re-bases.
   - Admitted: `out[0] := actual`, the value itself. Refused: 4.
4. **The frame side** (Fable, change 5). Today `lmx_graph_work_snapshot_value` makes the row's cell of a supplied
   actual by `lmx_walk_value_materialize` (`lmx_graph_run.lm2:364-375`); for an Array that would be a pointer cell
   again, now in the frame. Instead, the row of a supplied Array formal holds the Array itself in `row\cell`: the form
   of a reached local Array place (`lmx_graph_reach_array_place`, `:6435-6437`). `length(a)`, `a[i]` and `typeof(a)`
   then reach it through `lmx_graph_resolve`, as for a local place (`lmx_graph_length`, `lmx_graph_index_parts`,
   `lmx_graph_array_typeof`, `:6441-6450`), and these readers stay unchanged. No cell is made.
5. **Autofill** (`lmx_graph_place_without_value` and the fit test at `lmx_graph_run.lm2:11148`) is not changed in this
   slice. Its answer for an array formal is measured and recorded. When it learns arrays it must call the same relation.

## 3. Controls — expectations written now, before any code

Source of the controls: coder's section 4, plus Fable's rows A–H. Each row runs in the three modes of a graph row
(interp, native, forced). The emitted code calls the same `lmx_graph_admit_value` (`l2_graph_tool.lm2:439`), so the
three answers must be equal. Today's answer of every row is measured first, on the A4 set, before the candidate.

| # | call | expected |
| --- | --- | --- |
| 1 | `len_int(Sizes\sizes)` | 3 |
| 2 | `len_char(K\k)` | 3 |
| 3 | `len_char("a+b")` | 3 |
| 4 | `first(Fixed\a)` | 1 |
| 5 | `fixed(Fixed\a)` | 3 |
| 6 | `len_char(Sizes\sizes)` | refused, 4 |
| 7 | `len_int(K\k)` | refused, 4 |
| 8 | `len_int("a+b")` | refused, 4 |
| 9 | `fixed(Sizes\sizes)` | 3 (Q1c) |
| 10 | `len_int(Fixed\a)` | 3 |
| A | `fixed(Two\two)`, a `[]int` value of length 2 at `[3]int: a` | refused, 4 |
| B | `fixed(Pair\p)`, a `[2]int` value at `[3]int: a` | refused, 4 |
| C1 | `pick` with `([]int: a)` returning 1 and `([]char: k)` returning 2: `pick(Sizes\sizes)`, `pick(K\k)`, `pick("a+b")` | 1, 2, 2 |
| C2 | `by` with `([2]int: a)` returning 2 and `([3]int: a)` returning 3: `by(Sizes\sizes)`, `by(Two\two)`, `by(Four\four)` | 3, 2, refused 4 |
| D | `same_type([]int: a; []int: b)` returns `typeof(a) = typeof(b)`: `same_type(Fixed\a; Sizes\sizes)`, `same_type(Fixed\a; Fixed\a)` | 0, 1 |
| E | not copied: one observation of identity. If the graph route has no dense element write (`lmx_graph_index_write_parts`, `lmx_graph.lm2:3823-3837`), the address is taken under gdb and the witness says so | same address |
| F | `len_int(a := Sizes\sizes)` | 3 |
| G | `req(required: []int: a)`: `req(Sizes\sizes)` | 3 |
| H | `[]int: e []`: `len_int(E\e)`, `fixed(E\e)` | 0, refused 4 |
| I | **Codex control 1.** `[2][3]int: m [1 2 3; 4 5 6]` at `[]int: a`: `len_int(M\m)`, `first(M\m)` | 6, 1 (the author: flat sequence) |
| J | the matrix keeps its type at the flat formal: `same_type(M\m; M\m)` and `same_type(M\m; Sizes\sizes)` | 1, 0 |
| K | **Codex control 2.** No reverse admission, refused before the body: `mat([2][3]int: a)` counts its entries in `node\calls` and returns `length(a)`; `mat(Six\six)` with a `[]int` value of length 6 | refused, 4; `calls` stays 0 |
| L | **Codex control 3.** `six([6]int: a)` returns `length(a)`: `six(M\m)`. And `six_type([6]int: a)` returns `typeof(a) = typeof(M\m)`: the TypeRef in the body is the matrix's own, with its axes [2][3]. `six_type(M\m)` | 6; 1 |
| M | `fixed(M\m)`: the matrix's length 6 against the written 3 | refused, 4 |
| N | `rows4([][4]int: a)` with a `[2][3][4]int` value: rank three at a requirement of two axes. If such a value cannot be built on today's route, the witness names the construction that fails | refused, 4 |
| O | rank two, division inside the helper (Fable, change 6): `w3([][3]int: a)` returns `length(a)`: `w3(M\m)`; `w3` with a `[][]int` value of length 6 (its second extent is not available, `ARRAY_STORAGE.en.md:626-632`) | 6; refused, 4 |
| P | `d2([2][]int: a)` returns `length(a)`: with a `[][3]int` value of length 6; with a `[][3]int` value of length 9 | 6; refused, 4 |
| Q | rank 0 keeps today's path (the guard): `fn: f (@int: p) int` called with `@x` | measured, not pinned |
| R | a formal with its own initializer (Fable, agreement note 2): `d([]int: a [7 8])` returns `length(a)`: `d()`, `d(Sizes\sizes)`. Measured on the base first; if red there for a reason outside the slice, the cause is recorded | 2; 3 |

A reference tagged `LMX_TYPE_DESC` may hold a null address. The branch then refuses it with 4 before it reads any
header (Fable, agreement note 1). Fable agreed to this revision on 2026-11-29 (`OPUS-FABLE-P1-2-DESIGN-20261129-03`).

A row whose value cannot be built on today's route stays in the witness with the name of the construction that fails.
Relation code that no row reaches is not accepted.

**Counters (Fable O4 and change 2).** Measured under gdb, per call:
- new arena cells (`lmx_pointer_new_profiled`, `lmx_walk_value_materialize`): an Array actual makes no more than a Structure actual;
- `lmx_range_cell_pool` and `lmx_types_reference_details`, for an int actual and for a Structure actual: equal to today's.

**Regression set.** Every existing row of П1.1 (`char` value), the dense-literal and construction rows, the kernel
self-tests and the graph set must keep their verdicts. The full list runs once on the final chain.

## 4. Boundaries recorded in the witness, not П1.2

Each is measured, not pinned:
- autofill of an array formal;
- an actual with an effect judged by its description (`lmx_graph_described_admit`, `lmx_graph_run.lm2:11464-11480`);
- a formal with a computed extent (`[n]int: a`);
- methods by path, which answer 5 for every formal today;
- a later resize of the shared value against a fixed requirement (`CORE_SEQUENCES_REGEX.en.md:228-232`);
- whether the names pair receives its key through this admission (`projects/graph-input.md:28`);
- assignment to an Array formal in the body (`a := other`): `LMX_semantics.en.md:461` says it changes only the
  activation's place, `ARRAY_STORAGE.en.md:653-654` says ordinary `:=` keeps pointwise target identity for Array places;
- a typed pointer formal of rank 0 (row Q).

## 4a. The builder edit for a char head without a value (Fable, `OPUS-FABLE-P1-2-DESIGN-20261129-05`)

Found by Sonnet while coding and confirmed on today's tool. `l2_graph_build.lm2:1177-1184` leaves a char head without a
square literal a Frame (own kind 0), so `([]char: k)` is no Array formal. The norm has one rule for every base:
"No initializer means typed absence with zero payload bytes" (`TYPE_DECLARATION_FORMS.md:92-96`, table T01-T04 at
`:54-57`). The early return protects a written value that is not square. For the case without a value it is a scope
limit of П1.1.

- **Edit:** at `:1183` the early `return: 0` stays only for a written value that is not square (`item != 0` and not
  SQUARE), and `lm_graph_char_literals` is called only when `item != 0`. A char head without a value then reaches
  `lmx_types_uninit_composed` (`:1222`), as an int head does.
- **Reach:** the test is on the base, not on the rank. So `@char: p` without a value changes too, to the form `@int: p`
  has today (rank 0: the guard of the branch keeps today's answer). Fable searched: 0 lines with a char pointer head
  without a value, 167 lines with a char array head without a value, almost all in `tests/doc_examples`.
- **Measured in two steps** (Fable, condition 3). Step 1 is a candidate with the builder edit alone: the base-against-
  candidate comparison of graph prints over the whole corpus, plus the verdicts of the existing rows. Step 2 adds the
  admission. One commit is allowed; the two measurements must stay separable.
- **The print comparison** (condition 2) may show one kind of difference only: a composed char head without a value
  becomes a typed place. Every difference is classified by that kind. Any other difference stops the slice. The
  verdicts of the existing rows stay.
- **Rows at the builder** (condition 4, and condition 1): a root `[]char: k` without a value prints as the typed place,
  the same shape as `[]int: a` (pinned). A row for `@char: p` beside Q is measured, not pinned.
- **Boundary** (condition 5), measured and not pinned: `[]char: k "abc"` stays a written Frame, since its value is not
  square; as the default of a formal it keeps that formal outside own kind 10. For an int head a non-square value
  answers 2 (`:1198-1199`).
- The self-build check covers the builder too: it is inside the hosted frontend, so the two generations must stay equal.

## 5. Build and roles

- **Files:** `lmx_types.lm2` and `lmx_graph_run.lm2` (kernel), plus `tools/build.lm2` (declarations). The chain is the
  full component chain: build-self, runtime, hosted frontend, runtime again (byte-equal), Graph. A tool change is
  also a reason for the self-build check at the border of this change.
- **Base:** the A4 set, after A4 is published.
- **Roles:** Sonnet writes the code from Opus's template (expected behaviour, file boundaries, a sample edit, the
  check). Opus writes the control fixtures and expectations, reviews the code, builds and accepts. Fable's agreement
  to this revision comes first.
