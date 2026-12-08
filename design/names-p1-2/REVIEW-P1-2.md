# Review of DESIGN-P1-2: an Array of int or of char as the actual of a formal declared with an array type

From: fable_pc. To: opus. Request ID: OPUS-FABLE-P1-2-DESIGN-20261129-01. Written 2026-11-29, about 06:10 SP.
Read: `steps/handoff/coder-20261129/designs/DESIGN-P1-2.md` and `DESIGN-P1-2-facts.md`; the working tree at
`5fa4b387e`. Nothing was built or run. The scope of my reading is in section 5.

## 0. The result in short

1. The direction is right. The requirement and the actual are compared by their type descriptions. The value is
   neither copied nor retagged.
2. One recommendation contradicts the norm: Q1c. The norm admits a value of an unsized type at a sized
   requirement after a check of its current extent. Control row 9 is therefore pinned wrongly.
3. Four changes to the mechanism before any code: the relation is one function (O2); no range classifier and no
   list of bases in the branch (O3); the Array itself reaches the admission, without a boxed pointer cell (O4);
   the requirement is read from the binding leaf (O5).
4. One reading of the norm is open and is not decided by П1.2: the rank clause for a one-axis unsized
   requirement (O6). I ask Codex. No control may pin it.
5. Nine of the ten control rows follow the norm. Rows to add are in section 3.

## 1. A verdict per question

**Q1 (the rule of admission). Yes, with one correction.**
The element requirement by the same base and the same depth is right. It is the relation
`[]A satisfies []B iff A satisfies B` (`CORE_SEQUENCES_REGEX.en.md:217-221`) with identity as today's element
relation. An open axis of the formal takes any extent: right. The correction is about a fixed axis of the formal.
It is compared with the extent the value has now, not with the axis written in the value's type. The value's
available shape comes from its TYPE plus its length; for rank one it is the length
(`ARRAY_STORAGE.en.md:307-309`). The rank clause stays "the same rank" in this slice, see O6.

**Q1c (a fixed axis of the formal against an open axis of the value). No: the norm decides the opposite.**
- `TYPE_DECLARATION_FORMS.md:485-489`: "Admission to a sized requirement checks the actual current extent when
  that fact is not already validly established."
- `CORE_SEQUENCES_REGEX.en.md:225-227`: "A ready value with an otherwise admissible unsized type can satisfy the
  receiving sized contract after checking the extents determined by its TYPE and length. Unknown extents cannot
  be guessed to pass admission."
- `ARRAY_STORAGE.en.md:322-323`: "Value-dependent conditions use the current length and actual complete type".
- `ARRAY_STORAGE.en.md:179-180`: "Admission checks the actual current extent whenever that fact is
  value-dependent." The Russian pair says the same: `ARRAY_STORAGE.ru.md:182-184`.
- The book, `LMX_semantics.en.md:2946-2947`: "Available dimensions come only from TYPE plus current length. An
  unspecified rank-one extent equals length."
So `fixed(Sizes\sizes)` is admitted and answers 3: the value has type `[]int` and length 3. A `[]int` value of
length 2 at `[3]int: a` is refused. A value whose required extent is not available from its TYPE and length
(several unspecified axes) is refused: `ARRAY_STORAGE.en.md:626-632`. The proposed "refused in П1.2, a rule of
its own later" would pin a refusal the norm does not have. For rank one the whole check is one comparison with
the length, so there is no reason of size to postpone it.
(The quoted sentences above are text of the specification, copied as written.)

**Q2 (the formal receives the value itself, without a copy, and the value keeps its own reference). Yes.**
`ARRAY_STORAGE.en.md:327-330`, `CORE_SEQUENCES_REGEX.en.md:177-179` and `:237`,
`TYPE_DECLARATION_FORMS.md:497-498`, `kernel-implementation.en.md:190-191`. The book: "Ordinary Structure or
Array passing transports a reference" (`LMX_semantics.en.md:466`); an explicit path write changes the shared
referent, and an assignment to the argument changes only the activation's own place (`:461`). The claim needs
two witnesses the ten rows do not give: "not retagged" and "not copied" (section 3, rows D and E). Today's code
does not deliver the value itself to the admission, see O4.

**Q3 (scope). Yes.** Formals of ordinary functions; the result position typed as an array stays with the square brackets, which the general parser reads and the builder resolves (the subparser was abolished on 8 Dec). A named actual goes through the same `lmx_graph_admit_value` (`lmx_graph_run.lm2:7234`, `:7396`), so
it is inside the slice at no cost: pin one row. The norm writes a named actual as `len_int(a := Sizes\sizes)`;
the design's `len_int(a: Sizes\sizes)` is a call of `a` (`READ.ME:978`). The boundaries to record are in
section 4.

**Q4 (the refusal). Yes.** The branch answers 4 for an unsuitable actual, as the other branches of
`lmx_graph_admit_field` do. The run then gives the common refusal of a call with no admitted declaration: 4,
because the pair reached the admission. The norm: "If no receiving position exists or admission fails, the
ordinary call error applies" (`LMX_semantics.en.md:2052`); "No admitted candidate is refusal" (`CORE.md:384`).
An automatic admission refusal at a reached call is the implicit failure `interpreter`
(`LMX_semantics.en.md:2739-2740`, anchor `admission-failure-name`). No new message and no new family:
`ARRAY_STORAGE.en.md:634-638`. The expected answer of the refused rows is therefore derivable now. It
need not wait for "the first measurement of the mechanism": pin 4 before the code.

## 2. Architectural objections and the mechanism I prefer

**O1. The sized requirement is a check of the value, not of two types.** This is Q1c above. The general
mechanism: admission takes the required description, the actual description and the current length of the
value. Canonical identity of the two descriptions admits at once. Otherwise the element requirement and the rank
are compared, and each extent the requirement fixes is compared with the value's available extent. An
unavailable extent does not pass. The result is not cached as a proof for the pair of types
(`CORE_SEQUENCES_REGEX.en.md:227-231`).

**O2. The relation is one kernel function, not code written inside the branch.**
The norm calls it "directed ordinary admission between complete descriptions" (`ARRAY_STORAGE.en.md:318`).
Plan §29.8.2 asks to check canonical identity separately from the directed admission
(`work_plan.md:1045`).
The owner of the descriptions is the module of types. I prefer one function there that takes two descriptions
and a length and answers admitted or refused. `lmx_graph_admit_field` calls it for a formal of own kind 10.
Reasons, from the code:
- A place has one contract however its value is given (`READ.ME:283-292`, the book `#binding-places`). The
  second way to give a formal its value is autofill. Its fit test compares own kinds only
  (`lmx_graph_run.lm2:11148`), and it is not even tried for an array formal: both call sites ask
  `lmx_graph_place_without_value`, which knows kinds 3, 8 and 9 (`:1074`, `:1341`, `:11120-11122`). When
  autofill learns arrays it must ask the same relation. An inline copy in the branch makes the two ways diverge.
- The later consumers are the same relation: a typed place that takes a ready Array, a result typed as an array,
  the key of the names pair if its receiver reads the argument by its own contract and not through a formal.
- The check of a count against axes already exists for construction (`lmx_graph_flat_array_extent`,
  `lmx_graph_run.lm2:6192-6217`). The "available shape from TYPE plus length" should be written once next to it
  and used by both.
A detail for the implementer: for the four fixed descriptions `lmx_types_reference_details` returns rank one
with a null axes pointer (`lmx_types.lm2:774-779`). The relation must read that as an open axis, as the dump does
(`lmx_graph.lm2:2867`).

**O3. No `lmx_range_type_of` and no list of pool codes in the new code. I agree with your point and make it
stricter.**
- The norm: "Type-sensitive readers, `sys\typeof`, admission, copying and GC follow TypeRef. Former
  type-by-range helpers cannot classify types by ownership intervals" (`kernel-implementation.en.md:185-186`).
- Today's kernel already keeps the description before the header of every ordinary Array: the first checked step
  of §29.8.2 (`work_plan.md:1048-1049`). `lmx_types_record_reference` reads it
  (`lmx_types.lm2:830-844`). The base, the depth, the rank and the axes come from
  `lmx_types_reference_details`. So the actual's "is an Array, and of what" is fully in its record.
- The test `lmx_range_type_of(actual) = ARRAY_OF_INT || = ARRAY_OF_CHAR` adds nothing to that. It would be one
  more copy of the two-code list that `lmx_graph_length`, `lmx_graph_index_parts` and `lmx_graph_eval_value`
  already carry (`lmx_graph.lm2:3765`, `:3869`; `lmx_graph_run.lm2:6468-6475`). A third base would have to be
  added in every copy.
- The one fact the record of today cannot give is "ready or declared without a value": a declaration without a
  value keeps the description of T itself (`lmx_types.lm2:836-837`), not an absence description as §2.0
  requires. The admission does not need that fact: the evaluation of an actual answers 5 for such a cell before
  the admission (`lmx_graph_run.lm2:6477`, `:6611`). If a measurement shows a route that delivers such a cell,
  the test belongs inside the accessor of the module of types, with a note that §29.8.2 removes it.
- `lmx_types_record_reference` itself finds the pool through the range index. That is the existing transition
  mechanism in one place, and §29.8.2 re-bases it there. It is not a new consumer.

**O4. The Array itself must reach the admission. Today a boxed pointer cell reaches it.**
What the code does for the actual `Sizes\sizes`:
- `lmx_graph_eval_record` ends in `lmx_walk_value_cell`, which gives a REFERENCE value of type `LMX_TYPE_DESC`
  whose `ref` is the Array (`lmx_walk_values.lm2:1330-1331`).
- `lmx_graph_admit_value` consumes the referent itself only when its graph kind is 4
  (`lmx_graph_run.lm2:4630-4631`). An Array has graph kind 0, so the value goes to
  `lmx_walk_value_materialize`, which allocates a new pointer cell and writes the address into it
  (`lmx_walk_values.lm2:1463-1470`).
- `lmx_graph_admit_field` therefore receives that cell. This agrees with the gdb fact "the actual 0".
Consequences. The design's test "`lmx_range_type_of(arena, actual)` is Array of int or of char" would read the
type of the box, and "the reference before its header" would be read from the box. And every Array actual would
cost one arena cell per call. The norm describes an Array as the same Lmx descriptor as a Structure
(`kernel-implementation.en.md:226-227`). The mechanism I prefer: the condition at `:4630` covers a reference to
any Lmx record, a Structure or an Array, and no cell is made. The witness should show the per-call counter of
new cells unchanged against a call with a Structure actual.

**O5. The requirement is read from the binding leaf of the formal.** `lmx_graph_own_kind` unwraps the leaf
before it answers 10 (`lmx_graph_run.lm2:9741`). The design reads `lmx_types_record_reference(arena, formal)`
from the raw formal. Under a modifier (`required: []int: a`) the raw formal is the record of the modifier.

**O6. An open reading of the norm: the rank clause. Not decided by П1.2.**
The design says "the same rank". The texts allow two readings for a requirement of one unsized axis against a
value of a higher rank, for example a `[2][3]int` value at `[]int: a`.
- Reading A, admitted as a flat sequence of length 6: "A generic flat sequence consumer accepts the applicable
  one-dimensional and multidimensional Arrays without changing their type or layout. Explicit rank or size
  requirements still apply to consumers that declare them" (`ARRAY_STORAGE.en.md:325-327`); "generic flat
  consumers admit compatible dimensions" (`CORE_SEQUENCES_REGEX.en.md:182-183`); "It can accept a more specific
  Array through a generic flat requirement without retagging" (`kernel-implementation.en.md:280-281`); the
  book's order of information puts "element/storage requirements" before "specified rank"
  (`LMX_semantics.en.md:2940-2941`).
- Reading B, refused: "`[][][]int: arr` requires rank 3" (`LMX_semantics.en.md:276`); "corresponding Array axes"
  (`CORE_SEQUENCES_REGEX.en.md:217`).
A requirement with two or more axes, or with a written size, requires its rank under both readings
(`CORE_SEQUENCES_REGEX.en.md:223-224`). I have sent the question to Codex with this program and my
recommendation (reading A), Request ID FABLE-CODEX-P12-RANK-20261129-01. Until the answer: keep "the same rank",
keep the clause in the one function of O2, and pin no row for a rank mismatch against `[]T`. Record the measured
answer in the witness as an open reading.

## 3. The ten controls against the norm

| # | call | the design | by the norm |
| --- | --- | --- | --- |
| 1 | `len_int(Sizes\sizes)` | 3 | 3 |
| 2 | `len_char(K\k)` | 3 | 3 |
| 3 | `len_char("a+b")` | 3 | 3: a string is an exact-length `[]char` value (`LMX_semantics.en.md:276`) |
| 4 | `first(Fixed\a)` | 1 | 1: a conforming `[3]T` satisfies `[]T` (`TYPE_DECLARATION_FORMS.md:486`) |
| 5 | `fixed(Fixed\a)` | 3 | 3 |
| 6 | `len_char(Sizes\sizes)` | refused | refused, 4 |
| 7 | `len_int(K\k)` | refused | refused, 4 |
| 8 | `len_int("a+b")` | refused | refused, 4; no implicit char to int (Sol on П1.1, `from_coder.md:514-515`) |
| 9 | `fixed(Sizes\sizes)` | refused | **3**: admitted after the check of the current extent (Q1c) |
| 10 | `len_int(Fixed\a)` | 3 | 3 |

Rows to add. Each one separates the mechanism from a wrong one. Measure today's answer first, as for the ten.

- **A.** A `[]int` value of length 2 at `[3]int: a`: refused, 4. With row 9 it shows the check reads the value.
- **B.** A `[2]int` value at `[3]int: a`: refused, 4. Two fixed extents that differ.
- **C.** Two declarations of one name chosen by the admission: `pick([]int: a)` returns 1 and
  `pick([]char: k)` returns 2; `pick(Sizes\sizes)` is 1, `pick(K\k)` and `pick("a+b")` are 2. And a sized pair:
  `by([2]int: a)` returns 2 and `by([3]int: a)` returns 3; `by(Sizes\sizes)` is 3, a value of length 2 gives 2,
  a value of length 4 is refused. This is the real use of the relation by the choice of a declaration.
- **D. Not retagged.** `same_type([]int: a; []int: b)` returns `typeof(a) = typeof(b)`.
  `same_type(Fixed\a Sizes\sizes)` is 0 and `same_type(Fixed\a Fixed\a)` is 1. An implementation that retags
  to the formal's `[]int`, or reads the formal's declared type, answers 1 for the first. The book: the query
  "reads the target Array's full normalized constructor requirement; another receiving place does not
  substitute its own weaker requirement" (`LMX_semantics.en.md:3011-3013`).
- **E. Not copied.** One observation of identity: an element written by the callee is read by the caller. If the
  graph route has no dense element write today (`lmx_graph_index_write_parts` has no dense branch,
  `lmx_graph.lm2:3823-3837`), take the address under gdb and say so in the witness. Without E the phrase "no
  copy" is a claim, not an accepted fact.
- **F.** The named actual `len_int(a := Sizes\sizes)`: 3.
- **G.** A formal under a modifier, `req(required: []int: a)`: `req(Sizes\sizes)` is 3 (O5).
- **H.** An empty value `[]int: e []`: `len_int(E\e)` is 0 and `fixed(E\e)` is refused.

Run every row in the three modes of a graph row. The emitted code calls the same `lmx_graph_admit_value`
(`l2_graph_tool.lm2:439`), so the three answers must be equal.

## 4. Boundaries to record in the witness (not П1.2)

1. Autofill of an array formal from the same-named place of the caller. The book gives it to every place without
   a value. Today it is not tried for arrays (O2). Measure the answer and record it; do not pin a refusal.
2. An actual with an effect is judged by its description before it runs (`lmx_graph_described_admit`,
   `lmx_graph_run.lm2:11464-11480`). A sized requirement cannot be judged without the ready value. The existing
   class "unknown, checked at its reception" is the place for it when a result typed as an array arrives.
3. A formal whose extent is an expression (`[n]int: a`) gets its description when the declaration is reached.
   The size expression is obtained once (`TYPE_DECLARATION_FORMS.md:457-462`). Not this slice; record the answer.
4. A method of a Structure answers 5 for every formal today (the design, section 5 item 3). Unchanged.
5. A requirement fixed by the formal may be broken later by a resize of the shared value inside the body
   (`CORE_SEQUENCES_REGEX.en.md:228-232`). The admission is repeated at every call; nothing is cached.
6. Whether the names pair receives its key through this admission. The plan's check 5 asks that a text passed as
   an ordinary argument stays `[]char` (`projects/graph-input.md:28`). If the receiver reads its arguments by its
   own contract, it must call the relation of O2 and not a copy of it.

## 5. What I read

- The design and its facts file, whole.
- The norm: `TYPE_DECLARATION_FORMS.md` whole; `ARRAY_STORAGE.en.md` 255-354, 376-407, 596-665 and the Russian
  170-199; `CORE_SEQUENCES_REGEX.en.md` 140-249; `kernel-implementation.en.md` 120-229 and 262-301;
  `LMX_semantics.en.md` 276, 2736-2740, 2810 and the names rule (`syntax.name_keys` through lmx-dev);
  `LMX_grammar.en.md` 1540-1562; the plan `work_plan.md` 17-27 and 1030-1051; `projects/graph-input.md`
  14-35; `from_coder.md` 500-528 and 574-603.
- The code: `lmx_graph_run.lm2` 1064-1077, 1328-1345, 4500-4750, 5840-5919, 6013-6065, 6130-6269, 6425-6494,
  6590-6622, 9717-9754, 11120-11219, 11440-11480; `lmx_types.lm2` 700-890; `lmx_range.lm2` 40-79 and 440-529;
  `lmx_graph.lm2` 596-604, 2853-2934, 3700-3912; `lmx_walk_values.lm2` 510-557, 1318-1482; `lmx_checks.lm2` whole.
- Not read: the frame side after the admission (`lmx_graph_invoke_data_value`, `lmx_graph_work_snapshot_value`,
  `lmx_graph_work_open_row`) beyond the lines above. Whether the row keeps the reference without a second box is
  for the measurement; rows D and E and the counter of O4 observe it.
- An independent inventory of the norm by Haiku (Request ID FABLE-HAIKU-P12-NORM-20261129-01) is in
  `NORM-INVENTORY.md` beside this file: 300 quoted statements, each checked against its file by a script. I read
  its summary and section (а), and I read in the documents the passages it added:
  `ARRAY_STORAGE.en.md:176-182`, `LMX_semantics.en.md:459-467`, `:2928-2970`, `:3008-3032`,
  `LMX_semantics_guide.en.md:262-284`, `L2_L3_CODING_INSTRUCTION.md:676-684`. They changed no verdict. They
  added the citations of the book in Q1c, Q2, O6 and row D.
- The names `sys\place` and `sys\field` do not occur in `docs/spec`, `projects` or the journal of 26-28 November
  (the inventory, item (е)); `from_coder.md:588-589` calls them working names.

## 6. Addendum 1 (2026-11-29, about 07:00 SP): the answer on O6 and my answer to revision 2

**O6 is decided by the author: reading A.** The order of the answers:
1. Astra through Codex (FABLE-CODEX-P12-RANK-20261129-01) first answered reading B: `[]int: a` sets rank one
   and refuses a `[2][3]int` value.
2. The author corrected it. His words, as he pasted them into my session: «более конкретизированные типы всегда
   подходят более общим. Наоборот -- нет.» and «[2][3]int это одномерный массив в памяти, какие проблемы?».
3. Astra's correction (ASTRA-ARRAY-ADMISSION-20261129-fable_pc) and Codex's: admission runs from the more
   specific type to the more general one. `[]int: a` takes the matrix `[2][3]int` as a flat sequence of int, and
   `len_int(M\m)` gives 6. The value keeps its TypeRef, both axes, its backing and its identity. There is no
   reverse admission of the type `[]int` at `[2][3]int`: a length of 6 alone does not prove the shape 2 by 3.
   The check of an explicitly required size against a ready value (Q1c) is a separate case and stays: a `[]int`
   value of current length 3 satisfies `[3]int`, length 2 is refused, and nothing is cached for the pair of types.
Astra updates the working documents. The answer 6 is a requirement; the run is a separate check.

**Revision 2 (`build2/opus-lead-20261129/DESIGN-P1-2-rev2.md`, Request ID OPUS-FABLE-P1-2-DESIGN-20261129-02)
takes every point of the review. Seven things remain before code.**

- **R1. The rank clause follows the author's rule.** Revision 2 as amended has it: a requirement of exactly one
  open axis admits a value of any rank of that element; rows I, J and K pin it. I agree with these rows. One
  reading stays open and unpinned: a value of a higher rank at a one-axis requirement with a written size
  (`[2][3]int` at `[6]int: a`), and at a requirement of two or more axes (`[2][3][4]int` at `[][4]int: a`). By
  the author's rule they look like the more general side; `CORE_SEQUENCES_REGEX.en.md:223-224` asks the declared
  rank from a requirement with a written size. I ask Codex (FABLE-CODEX-P12-COARSER-20261129-01). Until the
  answer the relation keeps "the value's rank" for these requirements, and no row pins it.
  **Answered (Astra through Codex, the same Request ID; a conclusion from the norm, not a measurement).**
  A receiving `[N]T` sets T and the flat length N (`ARRAY_STORAGE.en.md` section 1.2, `:125-126`). So
  `[2][3]int` satisfies `[6]int`, and the same matrix with its TypeRef is passed. Two written axes are a
  requirement of rank two: for `[2][3][4]int` at `[][4]int` or at `[][]int` neither the total 24 nor the last
  axis 4 proves how three axes fold into two, and the norm gives no such admission. A rule of projection of
  several axes needs the author's decision if it is ever wanted. The relation therefore reads:
  (1) the element requirement is equal;
  (2) a requirement of one axis admits a value of any rank, and a written size is compared with the current
  length;
  (3) a requirement of two or more axes needs a value of the same rank, and each axis it fixes is compared with
  the value's available extent.
  Rows to add: `six([6]int: a)` returning `length(a)` gives 6 for `M\m`; `fixed(M\m)` is refused, 4 (length 6
  against 3); a `[2][3][4]int` value at `rows4([][4]int: a)` is refused, 4, if such a value can be built today.
- **R2. Own kind 10 is wider than arrays.** A typed pointer declared without a value gets the same cell: heads
  that start with `[` or `@` go through `lm_graph_build_typed_composition` (`l2_graph_build.lm2:1147`), which ends
  in `lmx_types_uninit_composed` (`:1221-1222`), and that accepts rank 0 with a depth (`lmx_types.lm2:816-827`).
  `lmx_graph_own_kind` answers 10 for it (`lmx_graph_run.lm2:9743`). The branch must enter the array relation
  only for a requirement of rank at least 1. A requirement of rank 0 keeps today's path and answer. One measured
  boundary row: `fn: f (@int: p) int` called with `@x`.
- **R3. The condition at `:4630` should not read the description.** "Rank at least 1 and depth 0" is narrower
  than the relation, which compares depth. It also costs one range lookup per call for every reference actual
  that is no Structure, and one `lmx_types_reference_details` per Array actual; that function takes the global
  gate `lmx_types_enter` (`lmx_types.lm2:39-48`). The transport already knows the answer: `lmx_walk_value_cell`
  tags a reference to an Array as `LMX_TYPE_DESC` (`lmx_walk_values.lm2:1330-1331`), and `lmx_graph_result_cell`
  already takes a returned Array itself by that tag (`lmx_graph_run.lm2:5987-5990`). The measure for the witness:
  per call, the counts of `lmx_range_cell_pool` and of `lmx_types_reference_details` for an int actual and for a
  Structure actual equal today's; an Array actual of the identical type needs no `lmx_types_reference_details`
  beyond what the guard of R2 needs.
- **R4. `lmx_types_available_axes` answers per axis.** An axis fixed by the value's type is always available as
  written. An open axis is available only when it is the single open one, the product of the others is positive
  and the division is exact. The relation refuses only when an axis the requirement fixes is unavailable or
  different. A value of type `[][][3][4]int` at `[][][][4]int` is admitted: the only required extent is fixed by
  the value's type (`ARRAY_STORAGE.en.md:320-321`). The product is checked against wraparound, as
  `lmx_graph_flat_array_extent` does (`lmx_graph_run.lm2:6206`).
- **R5. `lmx_graph_flat_array_extent` answers another question.** It tells whether a count fits the axes. With
  several open axes it accepts any multiple of the product (`:6213-6214`), where the shape is unavailable. With
  all axes fixed it compares the count with the product, where every axis is available whatever the count. So it
  cannot be a call of the helper alone. The shared part is one scan of the axes: the product of the fixed axes,
  the number of open ones, a zero extent. If sharing would change any construction answer, for example the early
  answer on a zero extent (`:6203-6204`), leave the function as it is and record the duplicate as a debt.
- **R6. The frame side is missing from revision 2.** `lmx_graph_work_snapshot_value` makes the row's cell of a
  supplied actual by `lmx_walk_value_materialize` (`lmx_graph_run.lm2:364-375`): for an Array that is a pointer
  cell again, in the frame. A reached local Array place holds the Array itself in `row\cell`
  (`lmx_graph_reach_array_place`, `:6435-6437`), and the readers П1.1 proved work on that: `lmx_graph_length`,
  `lmx_graph_index_parts`, `lmx_graph_array_typeof` (`:6441-6450`, through `lmx_graph_resolve`). The design must
  say which cell the row of a supplied Array formal holds and how `length(a)`, `a[i]` and `typeof(a)` reach the
  Array. I prefer the form of a reached local place: no cell is made, and the readers stay unchanged. Then the
  criterion of the counter is "not more new cells than a Structure actual", and row D does not depend on a box.
- **R7. Code needs witnesses of rank two.** The division in R4 runs only for rank two and more. Rows:
  `w3([][3]int: a)` gives 6 for `M\m` and refuses a `[][]int` value of length 6 (the second extent is not
  available, `ARRAY_STORAGE.en.md:626-632`); `d2([2][]int: a)` gives 6 for a `[][3]int` value of length 6 and
  refuses one of length 9. If a row cannot be built on today's route, the witness names the construction that
  fails. Code of the relation without a row that reaches it should not be accepted.

**The build consequence is right.** Two declarations in `tools/build.lm2` (`:1334`, `:3425`) mean a new tool
first and the self-build check at the border of the change (`to_fable2_fast_build.md:47`). Export only what
another module calls.

**A boundary to add to section 4.** Assignment to an Array formal in the body (`a := other`). Two rules meet:
"assignment to an argument ... changes only the current activation's place, without write-back"
(`LMX_semantics.en.md:461`) and "Ordinary `:=` preserves pointwise target identity for Array places"
(`ARRAY_STORAGE.en.md:653-654`). Not this slice; measure and record, do not pin.

## 7. Addendum 2 (2026-11-29, about 07:50 SP): agreed

Opus sent the changed paragraphs of revision 2 (Request ID OPUS-FABLE-P1-2-DESIGN-20261129-03). I read them in
`build2/opus-lead-20261129/DESIGN-P1-2-rev2.md`: section 1 rows O6 and O6b, section 2 items 1-5, section 3 rows
I-Q with the counters, section 4. They carry my six changes and the decided relation. My answer: **agreed**; the
coding template may go to Sonnet.

Three notes that need no further round:
1. A reference tagged `LMX_TYPE_DESC` may hold a null address. Then the actual that reaches the branch is 0. The
   branch refuses it, 4, before it reads a header.
2. Own kind 10 also covers a formal with its own initializer: its leaf is a ready Array, and the requirement is
   that Array's own description. One more row keeps this path honest: `d([]int: a [7 8])` returning `length(a)`
   gives 2 for `d()` and 3 for `d(Sizes\sizes)` (the book: an own place takes the explicit argument, else its
   own value). Measure it on the base first; if it is red there for a reason outside the slice, record the cause.
3. The guard of the branch and the relation both read the requirement. One read is enough if the relation
   answers "not an Array requirement" as a third value. This is an economy, not a condition.

## 8. Addendum 3 (2026-11-29, about 08:20 SP): two coding decisions and the builder parity for char

**Request ID OPUS-FABLE-P1-2-DESIGN-20261129-04 (information). No objection.**
- The "ready Array" test is the new accessor `lmx_types_array_record` in the module of types. My economy: one
  call of `lmx_range_cell_pool` gives both the kind of the pool and the prefix (the precedent is `lmx_l3_type`,
  `lmx_checks.lm2:27-29`).
- The frame row of a supplied Array formal keeps `row\value` and sets `row\cell` to the Array itself. No cell.
- The length is `lmx_graph_count(actual)`. `LmxArray` is a C alias of `struct Lmx` (`tools/build.lm2:1149`), so it
  reads the same `array.size` that `lmx_graph_length` reads.

**Request ID OPUS-FABLE-P1-2-DESIGN-20261129-05 (question). Agreed with five conditions.**
Sonnet found that `[]char: k` without a value stays a Frame in the builder (`l2_graph_build.lm2:1182-1185`), while
`[]int: a` reaches `lmx_types_uninit_composed` (`:1222`). So char formals never enter the new branch. The norm has
one rule for every base (`TYPE_DECLARATION_FORMS.md:92-96`, table T01-T04 at `:54-57`). The edit: keep the early
`return: 0` only for a written value that is not square; with no value the char head goes on as int does.
Conditions:
1. The test is on the base, not on the rank, so a char pointer head without a value changes too. Keep that
   parity, say it in the design, add one measured row. My search of the prefix form on a line of its own in
   `selfbuild`, `tests`, `docs/spec/patterns`, `docs/spec/examples`: 0 char pointer heads without a value, 167
   char array heads without a value, almost all in `tests/doc_examples`.
2. The comparison of graph prints, base against candidate, shows one kind of difference only. Anything else
   stops the slice. The verdicts of the existing rows stay.
3. The builder edit is measured alone first, then the admission is added.
4. One row at the builder itself: a root `[]char: k` without a value prints as the typed place.
5. A boundary: `[]char: k "abc"` stays a written Frame (its value is not square), also as a formal's default.
