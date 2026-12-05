# D-113 — the chain, the census, and the contradiction (no patch applied)

helper, 6 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## The chain, named line by line (from the named actual to the int)

1. `RequiredData\read(value := (int: member 1))` -> the structural call ->
   `lmx_graph_eval_structural` -> `lmx_graph_eval_structural_fields` -> the actuals
   streaming: `lmx_graph_actual_ready_range` (:13413) -> `lmx_graph_stream_fields` ->
   `lmx_graph_drain_actuals` (:13372) -> `lmx_graph_actual_unit` (:13339) ->
   `lmx_graph_actual_field` (:13440): the named actual splits (`value` := the group
   `(int: member 1)`, :13468-13472) -> **`lmx_graph_actual_receive` (:13776)**.
2. In actual_receive: the form-1 test (:13812-13814) asks
   `c.lmx_graph_declaration_place_name(g, raw)` on the GROUP — the one-field wrapper
   `( … )` hides the declaration, the test answers 0 -> **form 0**.
3. Form 0 -> **`lmx_graph_eval_record` (:13833)** -> the group-of-one unwrap
   (:11006-11007) -> the declaration record -> its value read
   (`lmx_graph_declaration_value` :10904) -> **the field's leaf value = int 1**.
4. -> `lmx_graph_admit_value_in` (:13860) -> the kind-10 formal's description check —
   the int 1's row = the int formal's row -> admitted -> the frame store -> the body
   runs (entered 1), returns 1.

The rule the reading contradicts: L2_spec_en.md#declaration-arguments — the received
material is its written declaration as an ordinary Structure, «not … the result of
evaluating its initializer».

## The census — the reading is load-bearing

The same written shape (`R(int: name N)` — a declaration actual supplying the field's
value to the formal) is exercised by the corpus:

- wide fixtures: `tests/graph/select_computed_opened.lm3` (:10 `A(int: a 1)`, :11
  `B(int: b 2)`), `tests/graph/path_write.lm3` (:20 `Inner(int: v 1)`, :23
  `sub: bump (int: d 1)`), `tests/graph/computed_body_unknown.lm3` (:9
  `args: (int: a 2)`), `tests/graph/copy_scope_methods.lm3` (:17, :23),
  `tests/graph/known_data_own_mask.lm3` (:4), `tests/graph/node_inner_write.lm3` (:12),
  `tests/graph/selector_unclosed.lm3`, `tests/graph/fresh_traversals.lm3`,
  `tests/graph/launch_extra_field_refused.lm3`;
- kernel self-tests: the same file names under selfbuild/tests/graph/ plus
  `descriptor.expected`.

A form-1 reroute of the declaration actual (my patch candidate: the form-1 test reads
through `lmx_graph_ungroup`, so `(int: member 1)` reaches
`lmx_graph_read_formal_value_in` — the written-declaration-as-DATA receiver, :13862)
would re-route ALL of these: the rows' written intent (the value delivered to the
matching formal) and their verdicts stand on the collapse reading.

## The contradiction, named

- The norm: a supplied declaration is DATA — a Structure; a Structure does not satisfy
  the int receiver (the package's expectation: `ordinary_type_refusal`, entered 0).
- The corpus: `R(int: name N)` = the supply idiom — the collapse delivers N to the
  matching formal and the fixtures' verdicts expect it.

The two cannot both hold without a decision. Per the rule I stop here: no patch is
applied or proposed as ready; the decision (the norm's reading with the corpus
migrated, or the idiom kept and the package's case rewritten as another shape) is yours
to take to the author. The draft patch (the ungroup form-1 test) exists in my working
notes and can be produced as a git diff the hour the decision lands, with the probe
pair: (a) the site probe — `(int: member 1)` for the int receiver answers 4, entered 0;
(b) the controls that must not change — the literal int actual admitted, the Structure
actual for a Structure-model formal admitted, and the census rows' verdicts reproduced
unchanged (that reproduction is exactly what the norm reading cannot give without the
migration decision).
