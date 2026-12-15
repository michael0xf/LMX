# П1.2 — typed passing of an Array: the facts measured before the design (coder, 13:55 SP 2026-11-28)

Not a design yet. Measured on the candidate coder-p108 (the Graph tool d95ca7d6) after the acceptance of П1.1.
Probes: `names-01/probes_names_12.py`, `-14.py`, `-15.py`; outputs `p1-08/p12/out12…15`.

## 1. The answers of today

| source | answer |
| --- | --- |
| `@: Sizes ([]int: sizes [2 2 3])`, `fn: f ([]int: a) int` with `return: length(a)`, call `f(Sizes\sizes)` | run answered 4 |
| `fn: f (@: a Sizes) int` with `return: length(a\sizes)`, call `f(Sizes)` | run answered 4 |
| `fn: mk () []int` with `return: Sizes\sizes`, `length(mk())` | run answered 3 |
| `fn: f (a Sizes) int` (a formal by value without a type) | build answered 5 |
| `length(Sizes\sizes)`, `Sizes\sizes[1][1]`, `typeof(A) = typeof(B)` by path | 3, 42, 1 |
| `@: C (return: @; D(Args(int: a 7); return: node\Args))` | seen 1 |
| a method of a Structure with any formal, `Provider\Make(Sizes\sizes)` and `Provider\Twice(21)` alike | run answered 5 |

## 2. The code path of an actual at a formal (`lmx_graph_run.lm2`)

- `lmx_graph_read_formal_value` (4668): a literal form is held as the int cell named by it; otherwise the actual is
  evaluated (`lmx_graph_eval_record`) and admitted by `lmx_graph_admit_value`.
- `lmx_graph_admit_value` (4608): the primitive branch (1: a scalar of the pool, 2: the formal's own int place);
  otherwise the cell is taken (a reference to a Structure keeps its record) and goes to `lmx_graph_admit_field`.
- `lmx_graph_admit_field` (4555): `lmx_graph_own_kind = 1` → an int, an independent cell; kind 8 → an int
  reference; kind 6 or 9 → the actual must be a Structure (else 4); `kind != 4` → 5; a declared formal → its model
  (`lmx_graph_formal_model`) is resolved and `lmx_graph_admit_paths` compares the field paths of the code through the
  formal's name in the model and in the actual; both must be Structures (else 4).
- `lmx_graph_invoke_data_value` (5622): the admitted actuals are stored as values by the formal's slot; the frame
  opens (`lmx_graph_work_open_parts`) and the body reads the formal.

## 3. Under gdb (`gdb_admit.txt`)

- a01 (the formal `[]int: a`, the actual `Sizes\sizes`): `lmx_graph_admit_field` is met once with the formal's raw
  of kind 0, `lmx_graph_own_kind` 10, and the actual 0; neither `lmx_graph_formal_model` nor `lmx_graph_admit_paths`
  is met; the run answers 4. The place that answers 4 is not found yet.
- a02 (the formal `@: a Sizes`, the actual `Sizes`): the formal's raw is of kind 4 with `lmx_graph_own_kind` 6; the
  actual's kind reads 0; `lmx_graph_formal_model` and `lmx_graph_admit_paths` are met; the run answers 4.

## 4. What is known about the written forms (the common P0, `probes_names_12…15`)

- The formal `([]int: a)` is one frame with the head `[]int` and the atom `a` (t41).
- The result `() []int` is split by the P0 into the atoms `[]` and `int` (t42); `() ([]int)` is a Square and an
  atom (t51); `() int[]` is four atoms (t52): the result position has no array type today (the square subparser).
- The reference result `return: @` works (p06 of П1.1: `length(Provider\Make())` gives 3).

## 5. Open before a design can be written

1. The place that answers 4 for a01, and what the formal's raw of kind 0 with own_kind 10 is.
2. How the body reads a formal: by the slot's value, or through a declared place reached at the entry.
3. Whether an Array cell passes `lmx_walk_value_cell` and `lmx_walk_scalar_snapshot` as a value of a slot.
4. The rule of admission of an Array to a formal with an array type: the same reference, or a reference of the same
   base and rank with open axes (a question for Sol and Astra).
