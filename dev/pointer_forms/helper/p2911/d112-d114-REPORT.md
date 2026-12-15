# D-112 / D-113 / D-114 and the runner of tests/required_actual — the report

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. Stages: linux-s5-23
(the interpreter route; the graph binary `opus-linux-s5-23-graph02/graph_trans-prod.exe`).
Every expectation below is written from the rule BEFORE the run; the observed answers follow.

## D-112 — a declaration receiving a record without a value refuses 4

Rule. The author's package (plan item 2: «просто убираем "required"…неинициализированная
переменная это отдельный тип»); the controls README (`frame_read`): «Объявление, получающее
запись без значения, принимается: `v` объявлена без значения… отказ чтения возникает там, где
нужно значение»; #uninit-zero-payload.

Expectation written before any run. `frame_read`: 107 of 107 rows `exit 42` — 35 ready and
72 novalue rows admitted; the novalue READ refusals of the main set stay refusals.

Observed (reproduced on linux-s5-17 and linux-s5-23, `battery-s521/item4` +
`build2/coder-probes/wsl-fr-probe.sh`): 72 novalue rows answer `run 4`.

Cause (file:line; the hunt receipt: `build2/coder-probes/d112-hunt/FINDING.md`, 8 probe
runs with logs). The chain for `char: v S\x`:
`lm_graph_build_leaf` → the DECLARATION record `[v, (S \ x)]` → `lmx_graph_block_declaration`
(lmx_graph_run.lm2:9751) → `lmx_graph_block_declaration_record` :9671 →
`lmx_graph_declaration_parts` (lmx_graph.lm2:4144) → `lmx_graph_initializer_value` :589 →
`lmx_graph_read_received_value` :6712 → `lmx_graph_eval_value` :11837 → the path step
`lmx_graph_step_in` :5521 — **the path read admits the absent leaf** (:5537
`lmx_graph_slot_materialize` makes the absent leaf by `lmx_graph_leaf_write(model, 0)`;
eval_value :12090-12092 returns it, status 0) → back at :9743 **`lmx_graph_leaf_from_value`**
(:559-561) → **`lmx_graph_leaf_with_value` :1958-1959 (`if: value\present = 0 / return: 4`)**
→ the run answers 4.

The bracket probes (all on linux-s5-23): bare `char: v` = 42; the name consumer
`if: v = 65` over an absent v = **5** (operand_read); the path consumer `if: S\x = -1` =
**1** (the path read admits, the numeric load refuses downstream); the ready controls = 42.

Patch. ONE site — `lmx_graph_leaf_from_value` admits absence the way its four sibling
declaration routes already do (`work_open_declaration` :636-640, `slot_materialize`
:3969-3973, the Structure literal :15134, `load_side` :820):
`patches/d112-kernel.patch` — NOT applied to the line source. It fixes all five
declaration routes at once; `leaf_with_value` keeps 4-on-absent for its consumer-side
callers (:2657, :3497, :8957, :10896, :11583, :15086), and the read refusals stay 5/1.

## D-113 — a Structure admitted where int is the receiver

Rule. Plan item 2: a value used where T is needed is rejected by the ordinary type check;
the package expects `ordinary_type_refusal`, entered 0.

The kernel's existing rule, measured before the fix (one wrapped observation per FILE —
a wrong actual in any method body poisons the whole unit's graph: every entry then answers
3; probes `build2/coder-probes/d113-probe/`):

| actual shape | receiver | TODAY | rule |
|---|---|---|---|
| the int literal 66 for a char formal | `char` | **4**, entered 0 | the ordinary type refusal: 4 |
| the declaration `(int: member 1)` for a char formal | `char` | **4**, entered 0 | the same 4 |
| the int literal 7 for `@pointer` (and the null 0) | `@` | **11**, entered 0 | the pointer admission's own answer |
| the declaration `(int: member 1)` for an int formal | `int` | **admitted** (rc 0, entered 1) — coder's defect | refuses |

Answer code taken from the kernel: the ordinary type check answers **4** («a value the
place does not admit», lmx_graph_run.lm2 :9514). Patch site (for the fix after your ok):
the actual binding admission — `lmx_graph_admit_field` :8817 / `lmx_graph_admit` :8899 —
a Structure-valued actual does not satisfy a primitive receiver; the refusal = 4, entered 0.

## D-114 — the copied-method call answers 3

Rule/expectation. The package: copy retains the original method DATA; the explicit actual
is current — `return` 43, entered 1.

Diagnosis (the answer to the open question). `copy:` is LIVE in the norm: the book §20
(composition.copy_merge, docs/spec/LMX_semantics.en.md:2586-2596; the DATA example
`Copied: copy(@Original)`) and L2 §13 (docs/spec/L2_spec_en.md:846-910: «All three
receivers consume explicit sources through the common CODE argument mechanism, including
when written inside DATA»; «A copied method still uses its original parent/DATA»).
It is live in the kernel's EVAL route (`lmx_graph_copy_group`), **but the DATA
materialization never runs it**: the record `CopiedMethods: copy(@RequiredCode)` stays in
the graph as the call record — the AFTER dump prints `CopiedMethods: (copy RequiredCode)`
— so the name `CopiedMethods\read` has no source and the call answers 3, entered 0.
Both written forms (`copy: RequiredCode` and the book's `copy(@RequiredCode)`) behave the
same (probes d114_copy, d114_bookform). The case describes a live form the kernel's DATA
route does not execute yet: D-114 = fix the kernel (the record materialization applies the
composition receivers), not rewrite the case. Fix site: `lmx_graph_slot_materialize`
(:3945) and the record-opening route — apply `copy`/`merge` per L2 §13 at materialization.

## D-113 patch (per the ok; the mechanism = the receiver's description)

`patches/d113-kernel.patch` — the two scalar-admission sites (admit_field's leaf branch,
admit_value_in's kind-10 branch) judge the actual's value description by its ROW OF THE
CONVERSION TABLE (`lmx_types_admits(held, source)`) instead of the canonical equality: a
declaration record's canonical collapses to its leaf's row (which let the Structure slip
past the int receiver), while the row's own admission does not. No branch on "the actual
is a Structure". l2_check ok, `git apply --check` passing (verified this time).

Positive controls (expectations written now; the runs on linux-s5-24): the defect actual
`(int: member 1)` for the int receiver = 4, entered 0; an int literal for an int formal
stays admitted (the atom route, untouched); a fitting Structure for a Structure/model
formal stays admitted (the model-query route, untouched); the pointer admission's 11
unchanged — a separate observation, named here, not changed by this patch.

## The runner of tests/required_actual (plan item 4; K37 item 4)

Delivered in the tree (UNCOMMITTED until your ok on this report):
- `tests/required_actual/gen_rows.py` — the generator: per observation one wrapped unit
  `rows/<id>.lm2` (the unit = the single source, plus the Seen/Wrap or SeenPtr/Wrap
  wrapper; the entry body without `return`), `rows/<id>.expected` = the canonical dump
  form of the graph AFTER the observation **written from the rule** (the values are the
  pending expectation's, substituted mechanically; no run's dump is copied), and
  `rows/rows.tsv` (name, kind graph, source, pin, entry `Wrap\five`).
- Pins: `return` → `0 1 0`; `required_refusal` → `1 1 5`; `ordinary_absence_refusal` →
  `1 1 5` (confirmed from the kernel today: the absent-read actual refuses 5);
  `ordinary_type_refusal` → `1 1 4` (by D-113's kernel answer).
- The battery: `p2911/battery-s523/run_battery.sh` (my style: the direct launch + the
  value compare + the .expected-vs-AFTER form compare); receipts
  `p2911/battery-s523/` + `build2/coder-probes/battery-s523/`.

Result on linux-s5-23 (16 rows, the interpreter):

- **14 of 16 green — exactly as you predicted.** The .expected of all 14 green rows is
  byte-equal to the real AFTER dump (FORM_OK): the expectations were written from the
  rule and the runs agreed.
- explicit_copy: answer **3**, entered 0 (D-114) — red until the fix; its .expected diff =
  the defect's own difference.
- explicit_wrong_type: **admitted**, rc 0, entered 1 (D-113) — red until the fix.

Note for the review: the three modes (native, forced) run through the same rows.tsv by
the wide-row route after your ok; today's battery ran the interpreter, as your message
specified for the first pass.

## The converter (your review cf103170f / 75d2c568a)

Accepted: the anomaly closed (the strlen-into-buffer consequence — my error), the route
facts (part A) accepted, the prototype not accepted as the Step 4 unit. Per your
conditions, the next deliverable after items 1-4 = the record-tree proposal in
registry-converter-plan.md (the machine module of the tool; the math.lm2 record tree;
a line = text with a length; the byte-equal control per header). I will search the
kernel's line/section/builder facilities and propose — no code before your «ok».
