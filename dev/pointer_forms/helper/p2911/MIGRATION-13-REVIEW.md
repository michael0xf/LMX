# K13 re-lay of the -13 migration — done (helper, 4 December 2026)

Request: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**. Coder's review verdict on the -13 overlay
(`dev/pointer_forms/sonnet/s5/tests/graph/`, 102 rows: 37 K4 + 65 RED-CHANGED), applied to the working
tree. Nothing committed; at the -13 re-lay `dev/acceptance/a4-wide/graph-full-{1..4}.tsv` stayed
untouched, and the amendment (the section at the end) moved the approved pins into them; no builds;
only light single-row runs of ready binaries: the linux-s5-09 stage tool, the linux-str06 graph, and
one observation on the Windows `coder-ptrfix01` graph (D-101).

### Amendment, 4 December 2026, late (coder, К15): of the eight class-(4а) rows THREE stand on the removed
# fncall form and return to class (5): declsel_b10 (fncall F), computed_data_named and data_declared_method
# (fncall(int; outer\data\...)) -- the D-102 rule (rows on fncall are not translated and not pinned as success)
# covers 4а too: the receipt replaces the expectation only where the behavior is per the norm. Coder removed the five
# overlay copies (both texts with anchors + three .expected); the stage copies stand; the pins 0 1 0 unchanged.
# Accepted on linux-s5-10: 401 of 665 (53 new: class 1 -- 10, class 2 -- 4, 4а -- 5, D2 -- 1, К4 -- 33).
# The open list: the three rows return to it; the (4а) green count drops to five.

# The K13 rule (coder's verdict, recorded)

A row's pin changes ONLY where the new answer FOLLOWS from a book rule recorded as an anchor in the
program. If the executor answers «5 — a statement this slice does not execute» or «3 — unknown name» on
a form the norm defines while the program's intent is SUCCESS (headers like «runs, seen N»), the pin
STAYS at the intent (0 1 0), the `.expected` stays the ORIGINAL stage expectation, the row stays red,
and the row goes into the OPEN LIST «интерпретатор чистого графа не исполняет …» (plan 29.11.1 / 1a).
Expectations are never fitted to runs.

## Counts

- 65 RED-CHANGED rows re-laid: **class (1) 10** (4 anchors added, 6 anchors optional — not added),
  **class (2) 8** (each verified against its text; anchors added; the amendment moved declare_merge and
  declaration_site_reference here from class (4)), **class (3) 22**, **class (4) 26 — split by the
  amendment into (4а) 8** (the pin agrees with the observed answer; the drift is print-only; the row
  leaves the open list) **and (4б) 16** (18 minus the two amendment rows that became class (2)),
  **class (5) 1** (removed from -13 entirely).
- `.expected` actions: **36 reverted** to the stage copies (classes 3 + 4б, verified byte-equal),
  **26 at the receipt** (16 kept for classes 1+2 as laid; the amendment installed the receipts for the
  eight (4а) rows and the two amendment class-(2) rows — each hash-verified against its verdict),
  **1 deleted with the row** (class 5),
  **1 regenerated** by a fresh stage-tool run (D2 `declsel_b10direct`),
  **1 norm print installed** (D1 `declared_model_missing`).
- Anchor lines added to **14 texts** (4 + 8 + the two K4 rewrite anchors updated/rebuilt).
- Open list: **38 lines** (22 + 16).
- `check_dedent.py` over **all 152 texts** of the overlay dir (the 101 remaining -13 texts + the
  51 pre-existing; `declsel_fncall_self_measure.lm3` deleted): **deep dedents: 0**; the two amendment
  anchors re-checked after the edit: **deep dedents: 0**.
- The overlay texts of classes 3 + 4б re-verified byte-exact against the stage after the edits; the
  tracked `declaration_site_reference.expected` held the stage bytes after the -13 revert and now holds
  the receipt (class (2) keeps the receipt, like the other class-(2) rows); no other tracked file in the
  overlay dir changed beyond the rows named here.

## The re-lay of the 65 RED-CHANGED rows

Pin values «now» are the pre-K13 fields of `dev/acceptance/a4-wide/graph-full-{1..4}.tsv` (read at -13;
the files themselves are not edited here). «receipt» = the -13 install (the GRAPH-AFTER dump of the
row's linux-s5-09 receipt, hash-verified then; kept in place).

| row | class | rule (the anchor) | pin action | `.expected` action |
| --- | --- | --- | --- | --- |
| select_both_one_field | (1) | success by book :1599; refusal 3 is the several declarations of one call name (К2, the author 4 Dec; :1584, :1598); the header's ambiguity is the removed W/E reading — anchor added | `1 1 3` → `0 1 0` | kept (receipt; seen 1) |
| select_opened_name_field | (1) | same rule — anchor added | `1 1 3` → `0 1 0` | kept (receipt; seen 1) |
| select_both_one_decl | (1) | same rule — anchor added | `1 1 3` → `0 1 0` | kept (receipt; seen 1) |
| receiving_bare_read | (1) | same rule; take(p) fits the one declaration and runs — anchor added | `1 1 3` → `0 1 0` | kept (receipt; calls 1) |
| descriptor_merge | (1) | success; the pin already says `0 1 0`; anchor optional — not added | stays `0 1 0` | kept (receipt) |
| merge_repeat | (1) | same — anchor optional, not added | stays `0 1 0` | kept (receipt) |
| select_receiver_sole_ref | (1) | same — anchor optional, not added | stays `0 1 0` | kept (receipt) |
| select_receiver_two_ref | (1) | same — anchor optional, not added | stays `0 1 0` | kept (receipt) |
| selector_admission | (1) | same — anchor optional, not added | stays `0 1 0` | kept (receipt) |
| selector_collision | (1) | same — anchor optional, not added | stays `0 1 0` | kept (receipt) |
| select_named_whole | (2) | two same-named `fn: f` on one level do not compile: the call name has several declarations, answer 3 before effects (the author 4 Dec, К2; :1584, :1598) — anchor added; VERIFIED against the text (two `fn: f`, one level) | `0 1 0` → `1 1 3` | kept (receipt; seen 0) |
| select_opened_value_field | (2) | same К2 rule — anchor added; VERIFIED (two `fn: f`, one level) | `0 1 0` → `1 1 3` | kept (receipt; seen 0) |
| bind_place_code_autofill_repeat | (2) | the redeclaration of one variable on one level is forbidden, answer 2 at the data opening (book :813, :2526; decision К12, the 1 Dec revision) — anchor added; VERIFIED (`int: x 3` + `int: x` in `fn: work`) | `0 1 0` → `1 1 2` | kept (receipt; seen 0) |
| bind_same_level_repeat | (2) | same — anchor added; VERIFIED (`int: x 5; int: x; int: a x; int: x 7`) | `0 1 0` → `1 1 2` | kept (receipt; seen 0) |
| root_repeat_refused | (2) | same — anchor added; VERIFIED (`int: x 1; int: x 2` at the root) | `0 1 0` → `1 1 2` | kept (receipt; seen 0) |
| root_occurrence_index | (2) | same — anchor added; VERIFIED (`int: x 2; int: x 3` at the root) | `0 1 0` → `1 1 2` | kept (receipt; seen 0) |
| call_named | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| computed_body_ordinary | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| computed_data_reentry | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declaration_site_formal_self | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declsel_c02 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`1 1 3`) | reverted to the stage copy |
| declsel_c03 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declsel_c09_by_name | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declsel_c09_data | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declsel_c11 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`1 1 3`) | reverted to the stage copy |
| declsel_c12 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`1 1 3`) | reverted to the stage copy |
| declsel_g04 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`1 1 3`) | reverted to the stage copy |
| declsel_t02 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declsel_t04 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declsel_t05 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`1 1 3`) | reverted to the stage copy |
| declsel_t06 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declsel_t08 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| declsel_t09 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`1 1 3`) | reverted to the stage copy |
| declsel_t10 | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| deferred_binding_priority | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| fn_return_forms | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| whole_arguments | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| descriptor | (3) | not norm — unimplementation; open list (answer 5) | untouched (`0 1 0`) | reverted to the stage copy |
| anonymous_code_value | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| c6_fncall_result | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| call_frame_local | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| defined_call_actuals | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| discarded_values | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| fn_new_name | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| known_data_ambiguous | (4а) | the pin agrees (3); the drift is print-only — the row leaves the open list | untouched (`1 1 3`) | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict) |
| known_data_construction | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| merge_arguments | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| merge_code_descriptions | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| merge_held | (4а) | the pin agrees (4); the drift is print-only — the row leaves the open list | untouched (`1 1 4`) | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict) |
| merge_nested_part | (4а) | the pin agrees (3); the drift is print-only — the row leaves the open list | untouched (`1 1 3`) | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict) |
| ordinary_nested_methods | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| reference_work | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| self_record_dispatch | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| select_computed_opened | (4б) | the rest — open list (answer 4) | untouched (`0 1 0`) | reverted to the stage copy |
| construction_paths | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| declaration_site_projection | (4б) | the rest — open list (answer 3) | untouched (`0 1 0`) | reverted to the stage copy |
| copy_declaration_refused | (4а) | the pin agrees (5); the drift is print-only — the row leaves the open list | untouched (`1 1 5`) | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict) |
| declsel_b10 | (4а) | the pin agrees (success); the drift is print-only — the row leaves the open list | untouched (`0 1 0`) | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict) |
| selector_ambiguous | (4а) | the pin agrees (3); the drift is print-only — the row leaves the open list | untouched (`1 1 3`) | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict) |
| computed_data_named | (4а) | the pin agrees (success); the drift is print-only — the row leaves the open list | untouched (`0 1 0`) | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict) |
| data_declared_method | (4а) | the pin agrees (success); the drift is print-only — the row leaves the open list | untouched (`0 1 0`) | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict) |
| declare_merge | (2) | a second declaration of the variable R on one level (two `@: R merge` declarations in the body of main) is forbidden — answer 2 at the data opening (book :813, :2526; decision К12, the 1 Dec revision) — anchor added; VERIFIED against the text (two `@: R merge`, one level) and the receipt («a second declaration of the variable 'R' on one level») | `0 1 0` → `1 1 2` | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict; `run 2`) |
| reference_model_refused | (4б) | the rest — open list (answer 5) | untouched (`1 1 4`) | reverted to the stage copy |
| declaration_site_reference | (2) | a second declaration of the variable p on one level (the head formal of `fn: declaration` and its body `@int: p`) is forbidden — answer 2 at the data opening (book :813, :2526; decision К12, the 1 Dec revision) — anchor added; VERIFIED against the text and the receipt («a second declaration of the variable 'p' on one level») | `1 1 3` → `1 1 2` | the receipt installed (s5-09 GRAPH-AFTER, hash-verified vs the verdict; `run 2`) |
| declsel_fncall_self_measure | (5) | REMOVED from -13: the program stands on the removed fncall form; the kernel still executes it, seen 7 = D-102 (coder records it, steps/defects.md) — not -13's scope | untouched (`1 1 4`) | the overlay text and `.expected` DELETED; the stage copy is the standing row (the tracked selfbuild `.expected` equals the stage bytes; the tracked selfbuild text carries the older `,` spelling of the fncall line — the К7 lag, not -13's scope) |

## The K4 fixes (37 rows; review-table rows — the pins moved into the TSVs by the amendment, see the end)

- **D2 `declsel_b10direct` — DONE.** The call line rewritten to the plain structural call
  `shared\Observed\seen := Self()` (coder's K4 spelling `call(@(Self\code))` was an error; the fncall
  form is removed, book :1308-1310; the direct call goes by name; the probe `mm_call_self3` gives
  seen 7). The anchor updated in place. The `.expected` regenerated by a light single-row run of the
  stage tool: rc 0, no run answer, the dump holds `int: seen 7` (199 bytes, sha16 `559cd350449c5b04`).
  Pin (review table) `0 1 0` — the current pin already agrees; the -13 observed `1 1 5` belonged to the
  removed `call(@…)` spelling.
- **D1 `declared_model_missing` — DONE.** The text rebuilt per coder: the program's Structures go into
  a DATA Structure (the root declares none), the entry `Case\run` — coder's probe `mm_v6` is the form
  (`probes/mm/mm_v6.lm3`); the anchor records the norm (:774, :1588 п. 5) and D-101. Today's observed:
  **seen 1** — reproduced by helper on the Windows `coder-ptrfix01` graph (rc 0, `int: seen 1`): the
  typed pointer in DATA accepts the missing required place, the kernel defect D-101 coder records in
  `steps/defects.md`. AMENDMENT (coder, 4 Dec): the a4-wide row's ENTRY column becomes `Case\run` — the
  light runs of this row always go with the entry; the earlier note «the s5-09 stage tool and the
  linux-str06 graph answer `run 3` with the graph unexecuted» was the WRONG-ENTRY ARTIFACT (the
  run-from-own-root route answers 3 for ANY program without a root call; the entryless route carries no
  information). With the entry `Case\run` the s5-09 stage tool executes the same text today: rc 0, the
  dump holds `int: seen 1` — the D-101 print, as on ptrfix01. The installed `.expected` is the NORM
  expectation: the graph print with the observed place zeroed (`int: seen 0`; byte-identical to the
  ptrfix01 success print with seen zeroed — cross-checked; 221 bytes, sha16 `3822024dee70dafc`). Pin
  (review table) `1 1 4` (the TSV pin `2 1 4` → `1 1 4`, entry → `Case\run`); **the row stays red
  until D-101**.
- **D3 `declaration_site_overlap`** — correct; pin `1 1 2` in the table (now `1 1 3`; the refusal comes
  at the DATA opening — execution, answer 2); nothing changed in the files.
- **D4 `construction_shape_controls`** — correct; pin `1 1 4` (now `0 1 0`).
- **D5 `whole_empty`** — correct; pin `1 1 5` (now `0 1 0`).

### The other 32 K4 rows (pins per the K4 table; `.expected` = the receipts, current state)

| rows | K4 class | rule | pin (review table) |
| --- | --- | --- | --- |
| c6_call_argument (now `1 1 5`), c6_call_result_type, c6_decl_folded (now `1 1 4`), c6_effect_after_selection, c6_effect_in_expression, c6_expr_type_selects, c6_sub_argument (now `1 1 5`), declsel_b01, declsel_b11, declsel_b12, declsel_g03, declsel_t11, declsel_t12, select_required_hidden, select_sub_two_decls (now `1 1 5`) — 15 | выбор цели | одноимённые методы различаются явным индексом; выбора по арности и типам нет (К2; книга :1584, :1598) — отказ 3 до эффектов | `1 1 3` |
| declsel_g02, struct_root_declares — 2 | выбор цели | same | `1 1 3` (already agrees) |
| select_opened_one, select_opened_two, declsel_t02b, declsel_t03 — 4 | раскрытие актуала | книга :1588 (п. 5), :1599, :1601 — отказ допуска 4 | `1 1 4` |
| declsel_b04, declarg_a16_ordinary_call_stays_call, fn_named_supply, named_arguments, nested_expressions, node_structure_given, own_publication, k1_data_producer — 8 | форма печати | значения по норме не изменились; печать перегенерирована | `0 1 0` (already agrees) |
| select_form_before_effect — 1 | форма печати | refusal 5 as pinned | `1 1 5` (already agrees) |
| reference_number_refused — 1 | форма печати | refusal 2 as pinned | `1 1 2` (already agrees) |
| declsel_g01 — 1 | форма печати (also class (1) above) | success by book :1599 (the K4 anchor) | `0 1 0` (now `1 1 3`) |

## The open list: «интерпретатор чистого графа не исполняет …» (plan 29.11.1 / 1a)

### Class (3) — answer 5 on a norm-defined form (receivers call/fncall, merge descriptors, computed bodies)

1. call_named — не исполняет именованные актуалы ресиверов call/fncall (R22 п. 4, M11 5b) — ответ 5.
2. computed_body_ordinary — не исполняет вычисляемые тела обычных методов (prepared/code; D(C)) — ответ 5.
3. computed_data_reentry — не исполняет вычисляемые fn/sub-значения в собственном DATA при повторном запуске — ответ 5.
4. declaration_site_formal_self — не исполняет call(Args Self Self) над Self места объявления — ответ 5.
5. declsel_c02 — не исполняет call(P), где P держит ссылки на data и на code — ответ 5.
6. declsel_c03 — не исполняет call(code := P), именованный аргумент ресивера — ответ 5.
7. declsel_c09_by_name — не исполняет запуск по имени (форма call(code code)) — ответ 5.
8. declsel_c09_data — не исполняет тот же блок в data — ответ 5.
9. declsel_c11 — не исполняет call(C) с одно полеем Inner (имя) — ответ 5.
10. declsel_c12 — не исполняет call(C) с полем code := D — ответ 5.
11. declsel_g04 — не исполняет f(S), где одно поле S — Structure (чтения W/E; норма отвечает допуском) — ответ 5.
12. declsel_t02 — не исполняет f(S) целиком на формал-модель — ответ 5.
13. declsel_t04 — не исполняет f(S) с двумя формалами — ответ 5.
14. declsel_t05 — не исполняет f(S), где обе трактовки подходят — ответ 5.
15. declsel_t06 — не исполняет f(a := Pair), именованная подача целиком — ответ 5.
16. declsel_t08 — не исполняет вызов двух объявлений со Structure-аргументом — ответ 5.
17. declsel_t09 — не исполняет вызов двух объявлений, где обе трактовки подходят — ответ 5.
18. declsel_t10 — не исполняет f(3; 4) над двумя объявлениями — ответ 5.
19. deferred_binding_priority — не исполняет затенение внешнего отложенного места (формал/своё/data) — ответ 5.
20. fn_return_forms — не исполняет формы требования результата-ссылки (@: c.FILE; p1/p2/p3) — ответ 5.
21. whole_arguments — не исполняет цельные Structure-актуалы (tst(Pack), tst(Holder\Inner), …) — ответ 5.
22. descriptor — не исполняет дескрипторы fn\data как значения (f2\data; merge(f2\data; (int: q 3))) — ответ 5.

### Class (4б) — the rest: what is not implemented / which answer (16 rows after the amendment; class (4а) — eight rows — left the list: their pins agree with the observed answers, the drift is print-only, the receipt is the `.expected`; declare_merge and declaration_site_reference moved to class (2))

23. anonymous_code_value — самостоятельные записанные группы как значения (Body, математические формы) — ответ 3.
24. c6_fncall_result — f(fncall(int; Self\code)), пара C6 — ответ 3.
25. call_frame_local — контроли кадра вызова (локали не публикуются; снимки) — ответ 3.
26. defined_call_actuals — вызовы слитой функции g с актуалами (g(1; 2), g(b := 7; a := 6)) — ответ 3.
27. discarded_values — захват значений графа в корневых sub (сброшенный @calls) — ответ 3.
28. fn_new_name — fn: g merge(f1, f2) на корне — ответ 3.
29. known_data_construction — построения по известным ссылкам (функции, вложенности, поля) — ответ 3.
30. merge_arguments — слияние актуалов (mytest\args + a) — ответ 3.
31. merge_code_descriptions — fn: h merge(d1, d2) в data-части — ответ 3.
32. ordinary_nested_methods — вложенные методы HG2-B с записями через data\ — ответ 3.
33. reference_work — собственные ссылки (p := B; published; pending) — ответ 3.
34. self_record_dispatch — диспетчеризация call(Self) / call(D; Worker) — ответ 3.
35. select_computed_opened — f(merge(A; B)): вычисленный единственный актуал раскрывается — ответ 4.
36. construction_paths — пути и вхождения по структурам (cp_path_*, cp_occurrence_*) — ответ 3.
37. declaration_site_projection — уровни объявления в code (Code/Inline x) — ответ 3.
38. reference_model_refused — поданное место данных против вида кода-модели — ответ 5.

## Method and raw records

- The class assignment is coder's verdict verbatim; the 65 texts were byte-exact stage copies before
  the edits (verified), and the classes 3+4 texts remain so after (re-verified). The 48 reverts are
  byte-equal copies of `/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/tests/graph/<name>.expected`.
- The first-diff lines of the 48 reverts against their receipt prints are collected in
  `/tmp/k13-runs/drift.tsv` (WSL; volatile — the durable record is this file and the rows themselves).
- Fresh single-row runs of the stage tool (read-only, no driver, no lock):
  `declsel_b10direct` rc 0, dump holds `int: seen 7`. The earlier record «`declared_model_missing`
  (entry `Case\run`) rc 1, `run 3`, the graph unexecuted; same `run 3` on the linux-str06 graph» is
  WITHDRAWN as the wrong-entry artifact (AMENDMENT, coder 4 Dec): those runs went without the row's
  entry. With the entry `Case\run` (`run FILE 1 'Case\run'`) the s5-09 stage tool executes the row text:
  rc 0, the dump holds `int: seen 1` (D-101), recorded 4 Dec by helper. The D-101 observation (seen 1)
  also reproduces on the Windows
  `coder-ptrfix01` graph (`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`)
  for `mm_v6` and for the row text (rc 0, `int: seen 1`).
- The anchors sit after the leading description block of each text; the wording follows declsel_g01's
  K4 anchor (the header's refusal claim named history, the book rule named, the observed norm value).
- `check_dedent.py` (`dev/leaf_writer/opus/l1/check_dedent.py`) over all 152 texts: deep dedents 0.

## The amendment (coder's conditional ok, applied 4 Dec; Request CODER-HELPER-CORPUS-MIGRATION-20261204-13)

- **Class (4а) — eight rows** (known_data_ambiguous, merge_held, merge_nested_part,
  copy_declaration_refused, selector_ambiguous, declsel_b10, computed_data_named,
  data_declared_method): the pin already agrees with the observed answer (print drift, like the К4
  печать class) — pins UNCHANGED in the TSVs, `.expected` restored from the s5-09 receipt
  (`graph-part*/graph-rows/<name>/interp.log` GRAPH-AFTER, the same extraction the -13 worker used),
  each sha256-verified against the row's `interp:` verdict hash; the rows leave the open list.
- **Amendment-2 verdict lines** (each verified against its TEXT and its receipt before the pin edits):
  - `declare_merge` (observed 2): a second declaration of one variable on one level — two `@: R merge`
    declarations in the body of main; the receipt says «a second declaration of the variable 'R' on one
    level». **Class (2)**: pin `1 1 2`, anchor added (the rule + book :813), `.expected` = the receipt.
  - `declaration_site_reference` (pin was `1 1 3`, observed 2): also a second same-level declaration —
    the head formal `(@int: p)` of `fn: declaration` and its body `@int: p @(B\x)`; the receipt says
    «a second declaration of the variable 'p' on one level». **Class (2)**: pin `1 1 2`, anchor added,
    `.expected` = the receipt. (No row stays open on this amendment.)
- **Class (4б)**: the remaining class-(4) rows keep the -13 layout (pin untouched, `.expected` the
  stage copy, open list), minus the two amendment rows above.
- **Amendment 3 — D1 `declared_model_missing`**: the a4-wide row's ENTRY column becomes `Case\run`
  (the run-from-own-root route answers 3 for ANY program without a root call — the witness needs the
  entry); the light runs of this row always go with the entry; the s5-09/str06 answer-3 note was the
  wrong-entry artifact (withdrawn above). Verified by a light entry run on the s5-09 stage tool.
- **The pins moved into `dev/acceptance/a4-wide/graph-full-{1..4}.tsv`** on 4 Dec per this amendment:
  class (1) — the rows the table lists, at `0 1 0`; class (2) — the observed refusal pins; К4 — the 32
  rows of the K4 table, D2 → `0 1 0`, D1 → `1 1 4` + entry `Case\run`; classes (3) and (4б) untouched.
  Only the pin and entry columns changed; the tab format kept byte-exact. Per-file counts and the
  before→after list are in the amendment report to coder.

## Acceptance

Coder, on this file: the class (1)/(2) pin actions and the D1–D5 pins moved into
`dev/acceptance/a4-wide/graph-full-{1..4}.tsv` per the amendment (no commits — coder reviews the
working tree); the open list (38 lines) goes to plan 29.11.1 / 1a.
