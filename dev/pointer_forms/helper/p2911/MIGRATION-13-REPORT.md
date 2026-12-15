# K4 corpus migration, task -13 — done (helper, 4 December 2026)

Request: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**. The 37 wide-set programs of decision
[K4](../../LMX_blog/q/coder-self-answers-20261204.md) plus the 65 RED-CHANGED refusal-print drift rows,
delivered as OVERLAY copies in `dev/pointer_forms/sonnet/s5/tests/graph/`. Nothing committed;
`selfbuild/tests/graph` untouched; the base stage untouched; no builds.

## Counts

- 102 rows in scope, 102 written: **37 K4** (35 description anchors + 2 rewrites) and **65 RED-CHANGED**
  (texts copied byte-exact, expectations replaced by the observed prints).
- 204 files in `dev/pointer_forms/sonnet/s5/tests/graph/`: 102 texts + 102 `.expected`. 202 are new
  (git `??`); `declaration_site_reference.lm3` already existed and stays byte-identical to the stage;
  `declaration_site_reference.expected` is the one replaced tracked file (the 2 Dec copy held the old
  print; the new one is the receipt print — `git diff` shows it).
- `.expected` sources: **100 receipt-sourced** — the `GRAPH-AFTER` dump of the row's
  `linux-s5-09` receipt `interp.log`, sha256-verified against the row verdict's `interp:` hash
  (102/102 verified); **2 fresh-sourced** — light single-row runs of the stage tool
  (`stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe … -- run`) on the two MIGRATED
  texts, because the receipts belong to the pre-rewrite texts and cannot source them.
- Of the 100 receipt-sourced expectations, **95 changed bytes** against the stage's current copies;
  5 were already identical (their red was the pin, not the print): `c6_call_argument`,
  `c6_decl_folded`, `c6_sub_argument`, `select_sub_two_decls`, `declaration_site_overlap`.

## Method

- Texts: the STAGE copies (`/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/tests/graph/<name>.lm3`
  or `.lm2`), byte-exact, per K7 (the stage's tests are the line's texts; `selfbuild` lags). 17 of the
  37 stage texts differ from `selfbuild` — all 16 anchor-only differences are the stage's `;` actual
  separator where the selfbuild copies carry `,` (plus the same drift in `declsel_b10direct`'s fncall
  line); no other drift.
- Anchors: parsed mechanically from
  `dev/pointer_forms/helper/p2911/migration-k4/migration-k4.patch` (the wording prepared for the K4
  classes), one anchor block per program, inserted after the leading description block. The two
  rewrites follow the patch verbatim: `declared_model_missing` — the anchor after the description and
  `@: held FactModel FactValue` → `@FactModel: held @FactValue`; `declsel_b10direct` — the two
  author-quote lines kept, the three fncall description lines replaced in place by the migration
  anchor, and the call line rewritten to `shared\Observed\seen := call(@(Self\code))` (the stage's
  semicolon spelling `fncall(Self\return; Self\code)` handled explicitly).
- Cross-check: 21 of the 37 migrated texts are byte-equal to the prepared side copies
  (`dev/pointer_forms/helper/p2911/migration-k4/selfbuild/tests/graph/`); the other 16 become
  byte-equal after `;`→`,` normalization — the anchors and rewrites sit exactly where the patch put
  them, on the stage texts.
- Each of the 37 texts carries exactly one `# Migration (K4, coder 4 Dec 2026): ` line; no other file
  carries one.

## Class results against the K4 table (the stage tool of linux-s5-09)

The same tool agrees with `coder-ptrfix01` byte-for-byte on all 665 rows (README of the acceptance),
so the observed answers below are the accepted behavior of the fixed gate, not a drift artifact.

| class | observed on every row | agrees with K4 |
| --- | --- | --- |
| выбор цели (17) | `graph: run answered 3`, graph before effects (`BEFORE == AFTER`, Observed zeroed) | yes — refusal 3 before effects |
| раскрытие актуала (4) | answered 4, zeroed | yes — admission refusal 4 |
| форма печати (11) | 8 rows complete, prints regenerated; `select_form_before_effect` 5, `reference_number_refused` 2 (their pins already say so); `declsel_g01` **succeeds** (exit 0, `seen 1`) | yes — values unchanged; `declsel_g01` confirms the anchor "success by book :1599"; the stale pin `1 1 3` was its only red |
| whole_empty | answered 5 | yes — `zero(zero\data)` line; see D5 |
| construction_shape_controls | answered 4 | the refusal lands on the first refusing line; see D4 |
| declared_model_missing (rewritten) | answered 3 on the migrated text | **disagreement**, see D1 |
| declsel_b10direct (rewritten) | answered 5, `seen 0`, nothing ran | **disagreement**, see D2 |
| declaration_site_overlap | answered 2 | the answer agrees with K4; the stage differs, see D3 |

## Disagreements and notes (recorded, not fitted)

- **D1 `declared_model_missing`.** The migrated text (`@FactModel: held @FactValue`) parses: the
  stage tool builds the graph and answers `run 3` at the run stage, nothing executed. The K4 row says
  "the absence of the required place of the model is an admission refusal before execution", and the
  kernel's answer table names 2 as the admission refusal — the observed 3 is "not resolved in
  preflight". The installed `.expected` is the observed dump of the migrated text; coder accepts per
  the table (the candidate may answer 2; the print then stays, the answer moves).
- **D2 `declsel_b10direct`.** `call(@(Self\code))` translates — the clean-graph print carries
  `:=: ((shared \ Observed) \ seen) (call (@ (Self \ code)))` — but the run answers 5 and `seen`
  stays 0: Self did not run through its code part on the stage tool. The K4 intent (the call receiver
  runs Self, seen 7) is not observed here. This is the flag the K4 preparation already carried (no
  `call(@…)` form existed in the corpus; the spelling is confirmed on the candidate's row). The
  installed `.expected` is the observed dump of the migrated text.
- **D3 `declaration_site_overlap`.** The receipt answers **2** — the K4 answer — but at the **run**
  stage with a dump (`BEFORE == AFTER`), while the K4 wording says "refusal at construction" (which
  would print no dump). The installed `.expected` is the observed dump; if the candidate moves the
  refusal into construction, the row loses its dump and the pin becomes `2 1 2`.
- **D4 `construction_shape_controls`.** The program refuses at its FIRST refusing line —
  `(take(unknown := touch()))`, the unknown name of book :1587, answer 4 — before `take 5` and the
  named supply run (`effects` stays 0). The `take 5 → 7`, named supply → 7 and the :1601 group-actual
  refusal in the K4 row are per-line probes, not effects of this program's run. The anchor quotes all
  the book lines of the class; the installed print is the observed state at the first refusal.
- **D5 `whole_empty`.** The refusal is at the `z1` line (`zero(zero\data)`, answer 5), and no root
  initializer executes: the root data construction refuses before effects (the print holds the
  declarations as written, Observed zeroed). The `z0=7` / `d0=3` values of the K4 row come from the
  per-line probes (`we_z0only`, `we_z0d0`), not from this program.
- **A1 six rows now succeed** but their pins still expect refusals: `declsel_g01` (K4 print-form
  class) and the RED-CHANGED `select_both_one_field`, `select_opened_name_field`,
  `declsel_fncall_self_measure`, `receiving_bare_read`, `select_both_one_decl`. Their `.expected` hold
  the success prints (receipt-sourced, hash-verified).

## Pins (read, not edited)

The `pin` fields (`expected_exit runs interp_exit`) of `dev/acceptance/a4-wide/graph-full-{1..4}.tsv`
still hold the pre-K4 expectations. Editing them is outside this task's scope; the receipt-derived
values (**76 updates, 26 already agree**) are tabulated below for coder's acceptance.

### Pins needing the update (current -> receipt-derived)

| row | pin now | receipt-derived |
| --- | --- | --- |
| c6_call_argument | `1 1 5` | `1 1 3` |
| c6_call_result_type | `0 1 0` | `1 1 3` |
| c6_decl_folded | `1 1 4` | `1 1 3` |
| c6_effect_after_selection | `0 1 0` | `1 1 3` |
| c6_effect_in_expression | `0 1 0` | `1 1 3` |
| c6_expr_type_selects | `0 1 0` | `1 1 3` |
| c6_sub_argument | `1 1 5` | `1 1 3` |
| declsel_b01 | `0 1 0` | `1 1 3` |
| declsel_b11 | `0 1 0` | `1 1 3` |
| declsel_b12 | `0 1 0` | `1 1 3` |
| declsel_g03 | `0 1 0` | `1 1 3` |
| declsel_t11 | `0 1 0` | `1 1 3` |
| declsel_t12 | `0 1 0` | `1 1 3` |
| select_required_hidden | `0 1 0` | `1 1 3` |
| select_sub_two_decls | `1 1 5` | `1 1 3` |
| select_opened_one | `0 1 0` | `1 1 4` |
| select_opened_two | `0 1 0` | `1 1 4` |
| declsel_t02b | `0 1 0` | `1 1 4` |
| declsel_t03 | `0 1 0` | `1 1 4` |
| declsel_g01 | `1 1 3` | `0 1 0` |
| whole_empty | `0 1 0` | `1 1 5` |
| declared_model_missing | `2 1 4` | `1 1 3` (D1: the K4 norm may want the admission answer 2 on the candidate) |
| construction_shape_controls | `0 1 0` | `1 1 4` |
| declsel_b10direct | `0 1 0` | `1 1 5` (D2: observed on the migrated text) |
| declaration_site_overlap | `1 1 3` | `1 1 2` (D3) |
| computed_body_ordinary | `0 1 0` | `1 1 5` |
| declaration_site_formal_self | `0 1 0` | `1 1 5` |
| declaration_site_reference | `1 1 3` | `1 1 2` |
| declsel_t05 | `1 1 3` | `1 1 5` |
| declsel_t09 | `1 1 3` | `1 1 5` |
| defined_call_actuals | `0 1 0` | `1 1 3` |
| discarded_values | `0 1 0` | `1 1 3` |
| fn_return_forms | `0 1 0` | `1 1 5` |
| merge_code_descriptions | `0 1 0` | `1 1 3` |
| reference_model_refused | `1 1 4` | `1 1 5` |
| root_repeat_refused | `0 1 0` | `1 1 2` |
| select_both_one_field | `1 1 3` | `0 1 0` |
| select_opened_name_field | `1 1 3` | `0 1 0` |
| bind_place_code_autofill_repeat | `0 1 0` | `1 1 2` |
| c6_fncall_result | `0 1 0` | `1 1 3` |
| call_frame_local | `0 1 0` | `1 1 3` |
| declsel_c11 | `1 1 3` | `1 1 5` |
| declsel_t06 | `0 1 0` | `1 1 5` |
| declsel_t10 | `0 1 0` | `1 1 5` |
| known_data_construction | `0 1 0` | `1 1 3` |
| select_computed_opened | `0 1 0` | `1 1 4` |
| select_named_whole | `0 1 0` | `1 1 3` |
| self_record_dispatch | `0 1 0` | `1 1 3` |
| anonymous_code_value | `0 1 0` | `1 1 3` |
| bind_same_level_repeat | `0 1 0` | `1 1 2` |
| call_named | `0 1 0` | `1 1 5` |
| declsel_c02 | `1 1 3` | `1 1 5` |
| declsel_c09_by_name | `0 1 0` | `1 1 5` |
| declsel_c12 | `1 1 3` | `1 1 5` |
| declsel_t02 | `0 1 0` | `1 1 5` |
| deferred_binding_priority | `0 1 0` | `1 1 5` |
| descriptor | `0 1 0` | `1 1 5` |
| fn_new_name | `0 1 0` | `1 1 3` |
| merge_arguments | `0 1 0` | `1 1 3` |
| reference_work | `0 1 0` | `1 1 3` |
| root_occurrence_index | `0 1 0` | `1 1 2` |
| computed_data_reentry | `0 1 0` | `1 1 5` |
| construction_paths | `0 1 0` | `1 1 3` |
| declaration_site_projection | `0 1 0` | `1 1 3` |
| declare_merge | `0 1 0` | `1 1 2` |
| declsel_c03 | `0 1 0` | `1 1 5` |
| declsel_c09_data | `0 1 0` | `1 1 5` |
| declsel_fncall_self_measure | `1 1 4` | `0 1 0` |
| declsel_g04 | `1 1 3` | `1 1 5` |
| declsel_t04 | `0 1 0` | `1 1 5` |
| declsel_t08 | `0 1 0` | `1 1 5` |
| ordinary_nested_methods | `0 1 0` | `1 1 3` |
| receiving_bare_read | `1 1 3` | `0 1 0` |
| select_both_one_decl | `1 1 3` | `0 1 0` |
| select_opened_value_field | `0 1 0` | `1 1 3` |
| whole_arguments | `0 1 0` | `1 1 5` |

### Rows whose pin already agrees (26)

`declsel_g02` `1 1 3`, `struct_root_declares` `1 1 3`, `declsel_b04` `0 1 0`,
`declarg_a16_ordinary_call_stays_call` `0 1 0`, `fn_named_supply` `0 1 0`, `named_arguments` `0 1 0`,
`nested_expressions` `0 1 0`, `node_structure_given` `0 1 0`, `own_publication` `0 1 0`,
`k1_data_producer` `0 1 0`, `select_form_before_effect` `1 1 5`, `reference_number_refused` `1 1 2`,
`copy_declaration_refused` `1 1 5`, `declsel_b10` `0 1 0`, `known_data_ambiguous` `1 1 3`,
`selector_ambiguous` `1 1 3`, `merge_held` `1 1 4`, `merge_repeat` `0 1 0`,
`computed_data_named` `0 1 0`, `merge_nested_part` `1 1 3`, `select_receiver_sole_ref` `0 1 0`,
`selector_admission` `0 1 0`, `selector_collision` `0 1 0`, `data_declared_method` `0 1 0`,
`descriptor_merge` `0 1 0`, `select_receiver_two_ref` `0 1 0`.

## Dedent

`check_dedent.py` over **all 153 texts** of the overlay dir (the 102 of this task + the 51
pre-existing): **deep dedents: 0**.

## Per-program table

Stage text prefix for every row:
`/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/tests/graph/`; receipt prefix:
`/opt/apps/LMX/build2/opus-lw/linux-s5-09/graph-partN/graph-rows/<name>/interp.log` (the part per
row below); fresh runs: `/tmp/mig13-runs/<name>.<ext>.out` on WSL. "obs" is the interpreter's answer
(`run N` = `graph: run answered N`, `-` = the program completed).

| program | class | text | .expected source | obs | verdict |
| --- | --- | --- | --- | --- | --- |
| c6_call_argument | choice of the target (17) | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| c6_call_result_type | choice of the target (17) | .lm3 | receipt part1 GRAPH-AFTER | run 3 | migrated |
| c6_decl_folded | choice of the target (17) | .lm3 | receipt part2 GRAPH-AFTER | run 3 | migrated |
| c6_effect_after_selection | choice of the target (17) | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| c6_effect_in_expression | choice of the target (17) | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| c6_expr_type_selects | choice of the target (17) | .lm3 | receipt part1 GRAPH-AFTER | run 3 | migrated |
| c6_sub_argument | choice of the target (17) | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| declsel_b01 | choice of the target (17) | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| declsel_b11 | choice of the target (17) | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| declsel_b12 | choice of the target (17) | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| declsel_g02 | choice of the target (17) | .lm3 | receipt part2 GRAPH-AFTER | run 3 | migrated |
| declsel_g03 | choice of the target (17) | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| declsel_t11 | choice of the target (17) | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| declsel_t12 | choice of the target (17) | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| select_required_hidden | choice of the target (17) | .lm3 | receipt part2 GRAPH-AFTER | run 3 | migrated |
| select_sub_two_decls | choice of the target (17) | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| struct_root_declares | choice of the target (17) | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| select_opened_one | actual opening (4) | .lm3 | receipt part2 GRAPH-AFTER | run 4 | migrated |
| select_opened_two | actual opening (4) | .lm3 | receipt part3 GRAPH-AFTER | run 4 | migrated |
| declsel_t02b | actual opening (4) | .lm3 | receipt part4 GRAPH-AFTER | run 4 | migrated |
| declsel_t03 | actual opening (4) | .lm3 | receipt part3 GRAPH-AFTER | run 4 | migrated |
| declsel_b04 | print form (11) | .lm3 | receipt part3 GRAPH-AFTER | - | migrated |
| declarg_a16_ordinary_call_stays_call | print form (11) | .lm3 | receipt part1 GRAPH-AFTER | - | migrated |
| fn_named_supply | print form (11) | .lm3 | receipt part2 GRAPH-AFTER | - | migrated |
| named_arguments | print form (11) | .lm3 | receipt part3 GRAPH-AFTER | - | migrated |
| nested_expressions | print form (11) | .lm3 | receipt part4 GRAPH-AFTER | - | migrated |
| node_structure_given | print form (11) | .lm3 | receipt part3 GRAPH-AFTER | - | migrated |
| own_publication | print form (11) | .lm3 | receipt part3 GRAPH-AFTER | - | migrated |
| k1_data_producer | print form (11) | .lm3 | receipt part2 GRAPH-AFTER | - | migrated |
| select_form_before_effect | print form (11) | .lm3 | receipt part3 GRAPH-AFTER | run 5 | migrated |
| reference_number_refused | print form (11) | .lm3 | receipt part2 GRAPH-AFTER | run 2 | migrated |
| declsel_g01 | print form (11) | .lm3 | receipt part1 GRAPH-AFTER | - (exit 0) | migrated; note A1 (the stage tool agrees: success, seen 1) |
| whole_empty | foreign DATA supply | .lm3 | receipt part1 GRAPH-AFTER | run 5 | migrated; note D5 (no root initializer executes) |
| declared_model_missing | removed pointer form (rewrite) | .lm3 | fresh stage-tool run on the migrated text | run 3 | migrated; note D1 (observed run 3, K4 says admission refusal) |
| construction_shape_controls | CODE-position record | .lm2 | receipt part4 GRAPH-AFTER | run 4 | migrated; note D4 (refuses at the first refusing line, :1587) |
| declsel_b10direct | removed receiver (rewrite) | .lm3 | fresh stage-tool run on the migrated text | run 5 | migrated; note D2 (call(@...) translates, run refuses 5, seen 0) |
| declaration_site_overlap | variable repeat | .lm3 | receipt part3 GRAPH-AFTER | run 2 | migrated; note D3 (answer 2 at the run stage, dump present) |
| computed_body_ordinary | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 5 | migrated |
| copy_declaration_refused | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 5 | migrated |
| declaration_site_formal_self | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 5 | migrated |
| declaration_site_reference | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 2 | migrated |
| declsel_b10 | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | - | migrated |
| declsel_t05 | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 5 | migrated |
| declsel_t09 | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 5 | migrated |
| defined_call_actuals | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 3 | migrated |
| discarded_values | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 3 | migrated |
| fn_return_forms | RED-CHANGED drift | .lm2 | receipt part1 GRAPH-AFTER | run 5 | migrated |
| known_data_ambiguous | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 3 | migrated |
| merge_code_descriptions | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 3 | migrated |
| reference_model_refused | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 5 | migrated |
| root_repeat_refused | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 2 | migrated |
| select_both_one_field | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | - (exit 0) | migrated |
| select_opened_name_field | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | - (exit 0) | migrated |
| selector_ambiguous | RED-CHANGED drift | .lm3 | receipt part1 GRAPH-AFTER | run 3 | migrated |
| bind_place_code_autofill_repeat | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 2 | migrated |
| c6_fncall_result | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 3 | migrated |
| call_frame_local | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 3 | migrated |
| declsel_c11 | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 5 | migrated |
| declsel_t06 | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 5 | migrated |
| declsel_t10 | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 5 | migrated |
| known_data_construction | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 3 | migrated |
| merge_held | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 4 | migrated |
| merge_repeat | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | - | migrated |
| select_computed_opened | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 4 | migrated |
| select_named_whole | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 3 | migrated |
| self_record_dispatch | RED-CHANGED drift | .lm3 | receipt part2 GRAPH-AFTER | run 3 | migrated |
| anonymous_code_value | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| bind_same_level_repeat | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 2 | migrated |
| call_named | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 5 | migrated |
| computed_data_named | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | - | migrated |
| declsel_c02 | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 5 | migrated |
| declsel_c09_by_name | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 5 | migrated |
| declsel_c12 | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 5 | migrated |
| declsel_t02 | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 5 | migrated |
| deferred_binding_priority | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 5 | migrated |
| descriptor | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 5 | migrated |
| fn_new_name | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| merge_arguments | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| merge_nested_part | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| reference_work | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 3 | migrated |
| root_occurrence_index | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | run 2 | migrated |
| select_receiver_sole_ref | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | - | migrated |
| selector_admission | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | - | migrated |
| selector_collision | RED-CHANGED drift | .lm3 | receipt part3 GRAPH-AFTER | - | migrated |
| computed_data_reentry | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 5 | migrated |
| construction_paths | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| data_declared_method | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | - | migrated |
| declaration_site_projection | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| declare_merge | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 2 | migrated |
| declsel_c03 | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 5 | migrated |
| declsel_c09_data | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 5 | migrated |
| declsel_fncall_self_measure | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | - (exit 0) | migrated |
| declsel_g04 | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 5 | migrated |
| declsel_t04 | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 5 | migrated |
| declsel_t08 | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 5 | migrated |
| descriptor_merge | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | - | migrated |
| ordinary_nested_methods | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| receiving_bare_read | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | - (exit 0) | migrated |
| select_both_one_decl | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | - (exit 0) | migrated |
| select_opened_value_field | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 3 | migrated |
| select_receiver_two_ref | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | - | migrated |
| whole_arguments | RED-CHANGED drift | .lm3 | receipt part4 GRAPH-AFTER | run 5 | migrated |

## Tools and raw records

- `dev/pointer_forms/helper/p2911/migration13/run_migration13.py` — the migration run (WSL);
  `make_table.py`, `make_pins.py` — the report tables.
- `/tmp/mig13-summary.tsv` (WSL) — the per-row record: class, receipt dir, answer, hash check,
  expected source, pin, fresh-run answers, side-copy comparison, flags.
- `/tmp/mig13-runs/declared_model_missing.lm3.out`, `/tmp/mig13-runs/declsel_b10direct.lm3.out` —
  the two fresh stage-tool observations of the migrated texts.

## Acceptance

Coder, per the K4 table (`LMX_blog/q/coder-self-answers-20261204.md:90–99`), over the overlay copies;
the pins above are coder's separate decision. The two rewrites carry the preparation's flag: their
exact behavior is judged on the candidate build's row (D1, D2).
