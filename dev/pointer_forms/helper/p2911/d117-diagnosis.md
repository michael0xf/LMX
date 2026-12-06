# D-117 — the diagnosis (the chains from Wrap\five, HEAD 7b938e22e)

helper, 6 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. The formal in
every probe: `fn: use (@: value Q) int` with `return: value\x` (the pointer-model formal
named `value`; Q = `int: x 0`); the entry `Wrap\five` = `Seen\value := use(<actual>)`.
Today's answers reproduced on linux-s5-25/27 (the logs d117.*.log in ra-probe/d113b/):
k4 = 3, entered 0; k7 = 3, entered 0; k11/k12 = pass; k13 = 3, entered 1; k14 = 8,
entered 1 (the probe's body is `value\x + 1`, so 8 = the rule's answer — the control).

## The common chain to the actual binding

`Wrap\five` -> the structural call -> `lmx_graph_eval_structural` ->
`lmx_graph_eval_structural_fields` -> `lmx_graph_actual_ready_range`
(lmx_graph_run.lm2:13413) -> `lmx_graph_stream_fields` -> `lmx_graph_drain_actuals`
(:13372) -> `lmx_graph_actual_unit` (:13339) -> `lmx_graph_actual_field` (:13440) ->
**`lmx_graph_actual_receive` (:13776)**. With fix #4 in place, the form-1 test
(:13902-13908) reads through `form_record` (the ungroup), so a parenthesized
declaration reaches the DATA route as the written declaration, and the receiver is
called with `given` = the declaration (:13971, `lmx_graph_read_formal_value_in`
:9228 with `positional` = `path\prior = 0`).

## k13 — `use(value := int: x 7)`: 3 AFTER the body

1. actual_field splits the named actual (:13468-13472): name = `value`, raw = the
   declaration.
2. The form-1 test answers 1 (the declaration; `decl_form := 1`).
3. `lmx_graph_read_formal_value_in` (:9228), the kind-10 declaration branch (:9240):
   **`if: positional = 0` (:9265) — the NAMED route — reads the written leaf's VALUE**:
   `c.lmx_graph_leaf_walk_value(g, raw, out)` -> the int 7, then
   `lmx_graph_admit_value_in(...)` admits it — the collapse INSIDE the DATA receiver's
   named branch: the initializer's value travels instead of the written declaration.
4. The body runs on the wrong value (entered 1); its `return: value\x` reads the field
   `x` on an int -> **3 at the body's own field read** (the field-read refusal on a
   value that is not the model Structure). This answers «why the body is executed»: the
   named route delivers the evaluated initializer, so the callee starts.

## k4 — `use(int: x 7)`: 3 BEFORE the body

The same streaming, but positional (`path\prior = 0`, no name): actual_receive's form-1
branch calls read_formal_value_in with `positional = 1`, which takes the
**positional declaration route (:9270-9284)**: `lmx_graph_primitive_branch(formal)` ->
the pointer-model formal -> the form-record/leaf route -> the admission of the written
form against the model. The refusal 3 lands in this route before the callee starts
(entered 0). The exact refusing line inside the admission needs one more read pass with
a probe that distinguishes the admission's branches (the rule: a probe that says WHAT
answers at the site) — named as the remaining item of the diagnosis, not guessed.

## k7 — `use((Q))`: 3 before the body; k11 `use(Q)` passes

`(Q)` = the one-field group around the reference name. The form tests do not see a
declaration (`declaration_place_name` = 0), so the actual goes to the form-0 route ->
`lmx_graph_eval_record` -> the group-of-one unwrap -> the bare name `Q` -> the VALUE of
Q. The bare `Q` (k11) travels as the REFERENCE (the actual-link route gives the
address; the pointer-model formal admits it — entered, Seen 1). The grouped spelling
delivers the VALUE where the pointer formal asks for the reference — the refusal 3
before the body. The exact refusing line = the same remaining read pass as k4's (the
admission's branch), with the distinguishing probe: `use((@Q))` (the explicit
reference in brackets) — by the rule it must pass like k11; if it does, the bracketed
group's loss of reference-ness is confirmed and located.

## The rule contrast

kernel-implementation.en.md#declaration-arguments: a supplied declaration is an
ordinary Structure actual under the ordinary admission of the current positional input;
there are no found/not-found branches for the inner name. The expectation 7/7/1
follows. Today: the named route evaluates the initializer (k13), the positional route
refuses the form admission (k4), and the bracketing strips the reference-ness (k7).

## The distinguishing probe (run)

use((@Q)) -- the explicit reference inside the brackets -- PASSES: rc 0, value\x = 0
(Q\s written x), entered 0. The bracketed group\s loss of reference-ness is
confirmed by contrast: (Q) delivers the VALUE (3), (@Q) delivers the REFERENCE (the
rule\s answer). The refusing line of k7/k4 = the pointer admission\s reference
requirement and the form admission\s model paths respectively -- both named as the
remaining one-read items with the probes that distinguish their branches now in
ra-probe/d113b/ (d117.d117ref.log).
