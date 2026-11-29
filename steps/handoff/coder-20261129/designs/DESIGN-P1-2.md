# П1.2 — an Array of int or of char as an actual of a formal declared with an array type

From: coder. Written 14:05 SP 2026-11-28, while the wide checks of П1.1 (`coder-p108`) run. No code before the
answer of Sol. The facts are in `DESIGN-P1-2-facts.md` (measured on `coder-p108`, Graph `d95ca7d6`).

## Author's decision on Q1 and Q1c, 29 November 2026

Use [directed type admission](../../../../docs/spec/LMX_semantics.en.md#admission) and the [Array cases](../../../../docs/spec/ARRAY_STORAGE.en.md#array-admission). The proposal below records the design and measurements of 28 November. Its blanket rank comparison in §3/Q1 and the proposed unconditional refusal in row 9/Q1c are superseded.

For П1.2, `len_int(M\m)` with `[2][3]int: m [1 2 3 4 5 6]` must receive the original matrix at `[]int: a`, keep its TypeRef and return 6. The equivalent flat requirement `[](1)int` admits it too. A sized flat formal `[6]int` additionally checks the guaranteed linear length of 6. A flat `[]int` of length 6 and a `[3][2]int` must both refuse at `[2][3]int` before the body. Apply the same relation to the char controls. For a sized one-axis formal, check the actual extent when it depends on the value. Row 9's one-axis `Sizes\sizes` currently has length 3, so `fixed(Sizes\sizes)` should return 3. A length-two control must refuse. These are acceptance criteria.

## 1. Why this is the next prerequisite

The pair of the names — `sys\place(owner; key; occurrence)` and `sys\field(owner; key; description)` — receives the
key as a `[]char` VALUE argument. Today no Array passes a formal on the graph route: an Array of int answers 4 as an
actual of `[]int: a` (a01), as long as an Array of char does today. П1.1 made the value; П1.2 lets a declared formal
receive it.

## 2. What the code does today (`lmx_graph_run.lm2`)

1. `lmx_graph_read_formal_value` evaluates the actual and calls `lmx_graph_admit_value`.
2. `lmx_graph_admit_value` takes the primitive branch (a scalar of the pool, or the formal's own int place); otherwise
   the cell goes to `lmx_graph_admit_field`.
3. `lmx_graph_admit_field` knows four formals: an int (`lmx_graph_own_kind` = 1), an int reference (kind 8), a
   reference place of a Structure (kind 6 or 9: the actual must be a Structure), and a declared Structure (kind 4:
   the model is resolved and `lmx_graph_admit_paths` compares the field paths of the code through the formal's name in
   the model and in the actual). Any other formal answers 5; the run prints 4 for a01.
4. `lmx_graph_own_kind` already names the formal we need: 10, a physical Array declaration, initialized or represented
   by its TypeRef alone (its comment, `lmx_graph_run.lm2:9743–9745`). The formal `([]int: a)` is such a declaration;
   under gdb its leaf has `lmx_graph_own_kind` 10 at the admission. `lmx_graph_admit_field` has no branch for it.
5. `lmx_graph_invoke_data_value` stores the admitted actuals by the formal's slot and opens the frame; a supplied
   actual suppresses the original DATA initializer of its formal (`lmx_graph_block_declaration`).

## 3. The proposal

One branch in `lmx_graph_admit_field`, before the Structure branches, for the formal of own kind 10.

- **The formal's requirement** is its own type reference: `lmx_types_record_reference(arena, formal)` with
  `lmx_types_reference_details` (base, depth, rank, axes). This is the same metadata П1.1 gave to the construction.
- **The actual** must be a value of an Array: `lmx_range_type_of(arena, actual)` is Array of int or Array of char, and
  its reference is read by the same two functions from the actual itself (the reference before its header).
- **The rule of admission** (Q1): the same base, the same depth, the same rank; for every axis, an open axis of the
  formal takes any extent, a fixed axis of the formal must equal the axis of the value. A fixed axis of the formal
  against an open axis of the value is refused (Q1c).
- **The formal receives the value itself**, as a Structure formal receives the Structure: `out[0] := actual`; no copy,
  no conversion, the value keeps its own reference. The call's roots already keep the actuals alive
  (`lmx_execution_roots_push` of `supplied` and `actuals` in `lmx_graph_invoke_data_value`).
- **In the body** the formal is an ordinary place whose cell is the Array: `length(a)`, `a[i]` read it as they read a
  root array today (П1.1: `lmx_graph_length`, `lmx_graph_index_parts`).
- **Nothing else changes.** The result position stays as it is: `fn: mk () []int` is split by the P0 today (t42), and
  an array returns through `return: @` (p06 of П1.1). A typed result belongs to the square subparser.

The book: `LMX_semantics.ru.md:237` — «требования размера ограничивают допускаемые значения, не вводя другого вида
хранения»; `reference/field-name-keys.md:9` — in the position of a value the string stays data.

## 4. The control of П1.2 (written before the code)

```
@: Sizes ([]int: sizes [2 2 3])
@: Fixed ([3]int: a [1 2 3])
@: K ([]char: k ['a' '+' 'b'])
fn: len_int ([]int: a) int
    return: length(a)
end: len_int
fn: len_char ([]char: k) int
    return: length(k)
end: len_char
fn: first ([]int: a) int
    return: a[0]
end: first
fn: fixed ([3]int: a) int
    return: length(a)
end: fixed
```

| call | today (`coder-p108`) | by the proposal |
| --- | --- | --- |
| `len_int(Sizes\sizes)` | run 4 | 3 |
| `len_char(K\k)` | run 4 | 3 |
| `len_char("a+b")` | run 4 | 3 |
| `first(Fixed\a)` | run 4 | 1 |
| `fixed(Fixed\a)` | run 4 | 3 |
| `len_char(Sizes\sizes)` (an Array of int at a formal of char) | run 4 | refused, one answer for the pair with int |
| `len_int(K\k)` (the pair) | run 4 | refused |
| `len_int("a+b")` | run 4 | refused |
| `fixed(Sizes\sizes)` (an open value at a fixed formal) | run 4 | refused (Q1c) |
| `len_int(Fixed\a)` (a fixed value at an open formal) | run 4 | 3 |

Measured by `p1-01/p12_check.py` (`p1-08/p12/control.out`): every row answers 4 at the run on `coder-p108`; on the base
the char rows answered 3 before П1.1. The pair rule of П1.1 holds: every char row answers what its int row answers.
The expectations of the refusals (the code) are fixed after the first measurement of the mechanism, not fitted: the
proposal asks only that the answer be the same for both bases.

## 5. What is not known yet, and how it is measured

1. Whether an Array cell passes `lmx_walk_value_cell` and `lmx_walk_scalar_snapshot` as a value of a slot of the frame
   (`lmx_graph_invoke_data_value` 5719–5724). If not, the slot takes the cell itself, the way a Structure does.
2. Whether the row of a supplied formal of own kind 10 is read by the body without reaching the declaration's
   initializer (`lmx_graph_work_open_row`, `lmx_graph_block_declaration`).
3. A named actual `len_int(a: Sizes\sizes)` and a method of a Structure with such a formal: methods answer 5 for every
   formal today (c01–c06), with an int formal too; that is a separate fact and is not touched by П1.2.

## 6. Questions

- **Q1.** The rule of admission: by the reference as written in section 3 (base, depth, rank, axis by axis)? My
  recommendation: yes. The alternative, the same canonical reference only, would refuse `[3]int` at `[]int`.
- **Q1c.** A fixed axis of the formal against an open axis of the value: refused, with no reading of the value's own
  extent at the admission. My recommendation: refused in П1.2; a dynamic admission by the length of the value is a rule
  of its own.
- **Q2.** The formal receives the value itself, without a copy, and keeps the value's own reference (a `[3]int` value
  at a `[]int` formal is seen by the body as the same Array of three elements). My recommendation: yes.
- **Q3.** Scope: formals of ordinary functions in this slice; the result position typed as an array stays for the
  square subparser. My recommendation: yes.
- **Q4.** The refusal of a mismatched Array at the admission: the common answer of a formal that does not receive its
  actual (as today 4 for the run), without a new message. My recommendation: yes, as in П1.1.
