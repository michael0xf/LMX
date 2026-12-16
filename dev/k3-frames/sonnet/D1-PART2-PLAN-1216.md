# D1 part 2: connecting the shape writers to the lowerer (Sonnet, 16 December 2026)

Status: a plan, with Opus's four rulings of 16 December recorded in section 3. Nothing of it is written yet. It is made from the code on main `d14c349b7` (D1 part 1 included), from Terra's design (`K3-D1-DESIGN.md`)
and from his connected WIP series (`3fb85de02` .. `e56911378`, in the repository, not on main). Every line number below is of main.

## 1. What is on main and what the lowerer still emits

Part 1 added writers that no ordinary path calls: the signature record per SHAPE (`LowerPlan unit_arena_text_to_int_shapes write`, named `S_<cname>_<hash>`,
fields `formal_i`, `fcell_i`, `result`), the head of an F cell (`LmFCellHead`, states unresolved/absent/pending/evaluating/ready), the caller lines of a call
(`LowerCall arena_owner_site_indent_text_to_int prepare`: `v<k> :S_..`, `s<k> :@S_.. @v<k>`, `v<k> := sys\c\zero(c.S_..)`), the lines of an unresolved cell
(`unit_owner_formal_arena_site_indent_text_to_int unresolved`), the capture of the facts of an owner from the contract (`LowerRef job_owner_to_int capture_bound`,
`job_owner_data_to_int capture`), `Typing arena_made_other_to_int known_relation`, `Types find/shared`.

The lowerer still emits the older shape: a method is `e :@Ctx`, `f :@Frame_N`, `return: T`; a place is `f\name`; a lexical place is `lm_x<N>\name` read from `e\cells[N-1]`;
a call is begin/end in `lower_call.lm2` 307-440 (`job_node_indent_discard_to_int`, begin 312, end 358), which REFUSES every ordinary call whose owner has places
(`kernel3_separate_invocation_frames_pending`, `lower_call.lm2` 330 and 378, and `lower_synth.lm2` 71). So no call to a method with DATA is lowered at all today; what lowers is a method without places, a literal, a reference with a bridge.

The places of an owner are spelled from the rows of the CALLER's walk (`Lower job_data_to_int owner`, `lower.lm2` 386-505, `LowerRef job_slot_to_int spelled`): a place of
a callee has no row there, hence `place_type` (class C6 of the failure map, 9 cases).

## 2. The slices

Each slice is its own commit stack, its own batch (entries named per slice), and its own REQUEST-START through you; the call graph (cyclic components of the kernel) is
compared with main before every run, and every batch that touches what the lowerer reaches carries `lower`, `lower_run`, `lower_case`.

**S0, target facts from the contracts (no new text emitted).** Adopt the connected part of Terra's WIP that only changes where a fact is read from: `Lower job_to_int method`
calls `capture_bound` for the owner of the method being lowered (`lower.lm2` +8); a call target's owner and result type come from `Binding walk_result_to_ref_data target`
(`LowerRef job_call_result_to_int target_owner`, `data\result_head`); `LowerSynth` takes the contract once for its site (`planned`, freed on every path). The places of an
owner are spelled from its captured facts, so `place_type` disappears for owners whose contract is known; an unknown contract is the exact refusal `target_shape_unknown`.
Result: the failure texts of the nine C6 cases move from `place_type` to the frame refusal. No case turns green. Expected: lower_run 18 as before (names), nothing new.

**S1, complete calls through the ONE protocol (Opus ruling 1: prepare, actuals, Entry, body, restore, from the first slice; two call forms would be a special case).**
A call whose actuals give every place of the target owner once (and a target with a known shape) is lowered as: the caller writes `prepare` at the call opening (a record `v<k>` of the
shape, zeroed by the aggregate zero, its pointer `s<k>`), evaluates the actuals into `t<k>_<w>` in the order written (as today), assigns `s<k>\formal_<i> := t<k>_<w>`, calls
`LmEntry_<cname(target)>\run(e, s<k>)` and keeps the value in `r<k>`. For every target method that is called, the unit prints the ordinary L1 group `LmEntry_<cname(target)>` with
the method `run` (it enters the body and restores what it saved on every exit; the publication of the activation into the context chain is empty in S1 and is filled in S2); the second
group of the design, `LmPrepare_<cname(target)>\run` (fills one formal by its index at its first demand), is printed only when a call needs it, that is from S3: with every place supplied
nothing calls it, and an unused generated function in every unit would be dead text. The call form is final from S1. The C names of the generated groups are
checked before the unit is published: a repeated definition of one C name or two paths of one C name is an exact refusal that names the C name and both paths (Terra's controls:
user TYPEs `Frame_1`, `FrameMeta_1`, `Storage_1`, `Frame`, `Storage`, fields `lm_ready_0`, `lm_fact_0`, `meta`, `frame`, `base`, a literal clash with a generated full name).
The callee body is `e :@Ctx`, `s :@S_<name>`, `return: T`; every place of its own DATA is `s\formal_<i>` (the index is the position in the places of the owner, which is the index
of the contract); the unit declares the shapes (`unit_arena_text_to_int_shapes write`) instead of `struct: Frame_N` for the owners that use them; the exported entry
(`unit_arena_lmx_char_to_int entry`) builds the record of the shape of the exported method's owner WITH THE DECLARED VALUES, by the existing writer `inits` (lower_unit.lm2 484/577): an entry gets no actuals, so the declared value is the SOURCE of its place (semantics :2124; L2 :554 «apply the declaration's own data or default»; Opus, from fable_pc). A zeroed record would return 0 for `probe: x :int 5, run: return: x` with no refusal. New case `declared_value_in_the_entry` = 5. Any other call to such an owner (unsupplied place,
a place named twice, lexical place, call through a reference, a typed or dynamic target, a synthetic call, a callback) keeps an EXACT refusal with its own text
(`kernel3_incomplete_call_pending` for the first, the old text for the others).
Cases turned green (expected values): `sum_literals` 3, `sum_nested_actual` 31, `sum_through_doubled` 11, `recursion_on_the_shared_place` **120**, and two new cases of the design,
added to `tests/lower-run-reference.txt` (three copies; Opus ruling 4): P01 `fact(5)` 120 with the caller's `n` kept after the return, P03 `bump(5)` leaves the caller's place alone (106).
4 of the 18 failing names go and 2 new cases pass; the strict comparer of part 1 (`compare_part1_six.py`: the set of `lower_run` ids and its baseline `d1-part1-baseline.json`) is
updated in the same commit.

**S2, lexical places and publication.** `lm_x<N>` and `e\cells` are replaced by the publication of the active activation of an owner in the context chain, which the Entry of S1
now does (empty until here), and its restoration at every exit (the pair `LmPrepare_<cname>\run` / `LmEntry_<cname>\run` is the one of S1, used by the direct call and the typed
descriptor alike, Terra's section "Контракт выдачи L1"); `FrameMeta` links the previous activation, the record and the Storage of the method. Cases: `lexical_place_without_a_frame`
(its refusal today is C8 of the L1 header, independent), P04 (the helper writes the free place of the active lexical owner: 21), and the SIX repaired cases of the lexical family
(section 3, ruling 3): `or_stops_at_a_true_left` 11, `or_goes_on_at_a_false_left` 12, `and_stops_at_a_false_left` 1, `and_goes_on_at_a_true_left` 12, `named_actual_effect_order` 0
and `recursion_with_a_copy` 1201 (the last one needs only `n\check(1)`; the others need the free name).

**S3, unsupplied places: inheritance, F cells, demand.** An unsupplied place takes the state of the SAME place of the active activation of the same owner (ready value or the
shared F), else its declared value in the graph; when it has neither, and the translator can know it, the read is refused STATICALLY with the text the bootstrap uses
(«read of uninitialized place '<name>'», Opus's refinement of ruling 3, section 3); the first read evaluates the F once, a write before a read disconnects the place, an address of an
unready place is a demand, branches and loops keep ready / waits for F / maybe ready with the same F (`LmFCellHead` states of part 1); early demand from the Binding rows (Terra's analysis
`grouping_data_call_to_int early` in the WIP). Cases: `lexical_place_with_the_frame` 7, `fill_shares_the_frame` (stored 17, the call rule gives **11**: `read()` omits `a` and takes the
value of the active `fill`), P02, and the static refusals of an unsupplied read without a source (new controls). The six cases of the lexical family (below) are S2, not S3.

**S4, the other paths:** a call through a reference (`bridge`, `Bridge_N`, `lm_values :Frame_N`), `LowerSynth`, `LowerCallback`, typed descriptors with the call-stack storage
(Terra's TYPED-STORAGE decision), C7's one-cell statement writer (already written, `k3-c7`), the nine C6 and three C7 cases that meet a call.

## 3. Rulings of Opus, 16 December 2026 (recorded here as the project's rule for a test that disagrees with an approved rule requires)

1. **One protocol from S1.** Every call goes prepare, actuals, Entry, body, restore; the per-method groups `LmPrepare_`/`LmEntry_` and the C-name collision check are in S1; S2 fills the
   publication of Entry. The order is S0, S1, S2, S3, S4, after the names batch and the timed drafts.
2. **Expectation changes, approved by rule 01 §11** («вложенный вызов имеет собственный кадр и собственные объявленные аргументы»; the author's rule that an ordinary call fills only its own frame).
   The stored values came from the old design of one frame per group. Each change is also recorded in the commit message of its slice:

   | case | rule | old | new | why |
   | --- | --- | --- | --- | --- |
   | `recursion_on_the_shared_place` (S1) | 01 §11, own frame per call | 1 | 120 | the old frame is shared by the recursion: `shared(5)` ends with `n` = 1 and gives `product * n` = 1; with an own `n` per call it is 5*4*3*2*1 |
   | `fill_shares_the_frame` (S3) | 01 §11, own frame per call | 17 | 11 | `read(7)` fills only the frame of that call, so the place `a` of `fill` stays 1 and `first * 10 + read()` is 1*10 + 1 |

3. **A read of an unsupplied place with no source** (ruling of 16 December, refined the same day after fable_pc's review, checked against the norms). The author, 14 December, verbatim:
   «нативный L2 пишет что хочет, это язык низкого уровня. Проверки по максимум в L3 и в интерпертаторе L2-L3»; asked whether this covers ALL protections, including initialization: «да, ничего не
   проверяет, это язык низкого уровня». So (b) the native runtime checks nothing. But the translator «checks known requirements before emitting code» (LMX_semantics.en.md:84), «without a source
   `uninit:T` remains … explicit 0 and nil differ from omission» (:2124), consuming `uninit:T` where T is required is rejected by ordinary type checking with no runtime channel (:2406), and each
   invocation owns its formals, an omitted input takes the active lexical instance's value, a FREE lexical name with no declaration in the callee's DATA writes the outer owner's place
   (L2_spec_en.md:554). Hence (a) a read of an unsupplied place with no source is refused STATICALLY when the translator can know it (the bootstrap already says «read of uninitialized place
   'calls'»), and (c) **NO test may expect a number that comes from zeroed bytes.** This corrects Terra's design point «absent refuses at a reached demand» (the refusal is static, at the
   translator) and my own first reading of the ruling («absent reads the zeroed place»), which is withdrawn: the aggregate zero at prepare is an implementation detail, never an expectation.
   **Consequence for the stored expectations** (they came from the old one-frame-per-group design, in which `ask` and `run` shared `calls`): in `or_stops_at_a_true_left`, `or_goes_on_at_a_false_left`,
   `and_stops_at_a_false_left`, `and_goes_on_at_a_true_left` the place `calls` is a formal of BOTH `ask` and `run` (same parent `tick`), so by the call rule `run` never sees the count of `ask`;
   `named_actual_effect_order` has the same problem with `next`. They are NOT refrozen (10 and 0 would let `or_stops` and `and_stops` pass even if the right side were always evaluated). The SOURCES are
   repaired, as fable_pc proposes: the counter lives in an outer Structure that `ask` does not declare, so a free name writes the active outer owner's place and the write is visible at once; the
   caller supplies 0. That keeps the stored numbers 11, 12, 1, 12 and 0. `recursion_with_a_copy` calls `n\check(1)` instead of `n\check()`, which gives the place a source and keeps 1201. All six
   depend on the lexical places of S2, not on S3. fable_pc's probe of these forms is committed under `dev/k3-frames/fable/` and is the reference for the repaired sources (read it before writing them). In the repaired cases `probe` stands FIRST, because the harness enters the first root `run` (binding_draft.lm2:190, lower_run.lm2:90); his first probe ran: old form 10 10 0 10, new form 11 12 1 12, effect order 11 and 21, `n\check(1)` 1201; he commits seven ready cases in the reference format with exact sizes, and they are taken as they are.
4. **The new probes are new cases of `tests/lower-run-reference.txt`** (three copies, the file tiled by sizes), the same harness. The strict comparer's `lower_run` id set and its baseline are updated in the same commit.

## 4. Gates and what I expect to see

S0: binding/typing/static/s3a_machine/expression/data_contract unchanged (byte-equal to the published run), lower 3, lower_run 18 with the nine C6 names showing the frame refusal.
S1: lower_run 14 failing (the 18 minus four) with the two new cases (24 in the file) passing; the lower entry still exit 3. Each slice also needs a static check (names, copies, manifests, call graph) and the translation
of `lower`, `lower_run`, `lower_case` in the batch, which is where a nested-run flow cycle showed up last time (the printer, `891178ffe`).

## 5. State after the writing of S0 and S1 (16 December 2026, 01:50; Opus's answer of the same hour)

S0 and S1 are written and statically checked, NOT run: tree k3-rb, main `9f5e5e771` plus `f528def67` (S0), `222167b85` (S1, the protocol), `c3e5603b9` (S1, review fixes and the `lower_run` cases), `cc6e27d94` (S1,
the expected text of `rec_text`) and the comment commit that follows. Opus read it and accepted four choices of mine, with one condition:

1. **The cell publication of the Entry stays in S1 and is TEMPORARY until S2.** The Entry saves `e\cells[N-1]`, publishes its record there, calls the body and restores the cell, as the old frames did, so that the
   lexical places (`lm_x<N>\formal_<i>`) and `lexical_place_without_a_frame` keep working; S2 replaces it by the chain of the active activations. No new mechanism is added (comment in `LowerPlan unit_arena_to_int entries`).
   This corrects the sentence of S1 above that says the publication is empty in S1.
2. **The C-name collision check is S1b, right after the S1 batch, and S1 and S1b are PUBLISHED TOGETHER** after the batch of S1b: S1 removes the member-name clash check of the old frame record, so main must never
   hold the protocol without the collision refusal. (The refusal already exists in the L1 emitter for two definitions of one C name, `l1_emit_fn.lm2` 86; S1b adds the generated names `S_`, `LmEntry_`, `LmInit_` and the user TYPEs
   of Terra's controls to what it checks before the unit is published.)
3. `recursion_with_a_copy` (`n\check(1)`, 1201) is in S1: it has only places of its own.
4. **Every method has the parameter `s`, also the method of an owner without places** (its shape still carries `result`): the uniform protocol, not a special case. So the lowering case `rec_text` of
   `tests/lower-reference.txt`, which `lower_case` runs in its no-entry mode and which passes on main, changes its expected texts: declarations 50 -> 103 bytes (`struct: S_l_probe_f97691246db266f1` with `result :int 0`
   after `struct: Ctx`), methods 99 -> 134 bytes (`s :@S_l_probe_f97691246db266f1` after `e :@Ctx`). Rule: one signature record per shape and one parameter for it in every method; the name is `S_` + the C name of the
   path `probe` (FNV-1a-64 of the path, checked against the names of `tests/l1_cname`). If the hash is wrong the failing case prints the real texts, and they are frozen only after reading that they differ ONLY in the hash.

**Corrected expectation of the S1 batch** (the entries `lower`, `lower_run`, `lower_case`; no binding, typing, printer or l1 file changed): `lower_case` 0; `lower` 3 with ONE line different (the refusal of the translation test,
`kernel3_incomplete_call_pending` instead of `kernel3_separate_invocation_frames_pending`: its call `Bad\read()` omits two places, which is S3's flow, and the other 63 cases of `lower-reference.txt` stay masked behind it);
`lower_run` 25 cases (22 + `fact_keeps_the_caller_place` 120, `bump_leaves_the_caller_place` 106, `declared_value_in_the_entry` 5), exit **12**: green 13 = the old five + `sum_literals`, `sum_nested_actual`, `sum_through_doubled`,
`recursion_on_the_shared_place` (120), `recursion_with_a_copy`, and the three new ones; red 12 = `named_actual_effect_order`, `fill_shares_the_frame`, the four or/and cases, `lexical_place_with_the_frame`, the five `ref_*` cases.
The comparer and `d1-part1-baseline.json` are pinned from the real result, after reading it.

## 6. S1b: the reserved prefix `lm_` (Opus's scope of 16 December 2026, 02:00; written before the S1 batch, tip `686a6c0ae`)

The rule (Opus: «no silent collision; impossible by construction where we can, an exact refusal where we cannot»):

1. **Every generated VALUE name in a method of the lowered text begins with `lm_`.** User DATA places no longer appear in the text (`lm_s\formal_<i>`, `lm_x<N>\formal_<i>`), so only user CODE words can clash. The parameters are
   `lm_e :@Ctx` (the context) and `lm_s :@S_<cname>` (the signature record); the variables of the writers are `lm_v<k>`, `lm_s<k>`, `lm_t<k>_<w>`, `lm_r<k>`, `lm_x<N>`, `lm_spare_<N>`, `lm_cf_<n>`. They are
   the same in the method headers, the `LmEntry_`/`LmInit_` groups, the bridge, row and installer groups, the callback release function (it embeds method bodies), the text of `@M` (`lm_e\methods[k]`) and the
   function pointer type of a bridge.
2. **A CODE word that begins with `lm_` is the exact refusal `generated_name_clash`** at its slot (`Lower job_to_int reserved`, which reads the words of the lists the walk logged in the CODE of the method). No kernel
   CODE word begins with `lm_` (grep: only strings and comments), and the kernel's own locals named `e` (types.lm2:792) stay valid because the generated parameter is no longer `e`.
3. **No new lowerer check for `S_`, `LmEntry_`, `LmInit_` against user names.** User C names are `l_<path>_<hash>`; a door-declared C name is guarded by the L1 refusal `duplicate C name ... for paths ... and ...`
   (`l1_emit_fn.lm2` 86) and the header refusal `duplicate type name in header unit` (`l1_headers.lm2` 203).
4. **Controls:** `rec_text` takes `lm_e`/`lm_s` (methods 134 -> 140 bytes); the new case `rec_refuse_reserved_prefix` (a local `lm_x`) expects `generated_name_clash`; `tests/lower.lm2` reads a case named `rec_refuse_` as a
   refusal like `refuse_`, so the no-entry mode of `lower_case` (the prefix `rec_`) runs it. Still to write, after the batch: Terra's four programs (`dev/k3-frames/terra/definition_collision_check.lm2`,
   `definition_collision_layers.lm2`, `definition_unreached_check.lm2`, `frame_name_check.lm2` with `collision_assertions.lm2`) as one test entry, plus one case of a generated name against a door-declared C name,
   which must refuse through L1's text.

S1, S1b and the controls are PUBLISHED TOGETHER (Opus's condition); the S1 batch runs the tip with the rename (`686a6c0ae`), and its expected results are those of section 5.

## 7. Result of the S1 batch (16 December 2026, 02:51) and the plan of S1c

**The batch.** Tree `3087423c2` (main `9f5e5e771`, S0, S1, S1b, the controls, two commits of test data; `622e3d695` pins the strict comparer on top). Translation runs `20261216-023524-7276bacca8c7` (lower, lower_run,
collision) and `20261216-022816-b8efe4b74923` (lower_case); the first attempt on `bdfd2c5a9` was refused by the resolver of the bootstrap for one variable of mine declared in a block and used after it. Natives 02:49 to 02:51.
Results against the predictions: `lower` 3 (one changed line, as predicted), `collision` 0 (as predicted), `lower_case` 0 after `rec_number` was moved to the signature record (the reference holds THREE `rec_` cases,
the file packs its cases with no line feed between them), `lower_run` **13** (25 cases, 12 lowered and every value right when the C is compiled and run: sum_literals 3, sum_nested_actual 31, sum_through_doubled 11,
fact_keeps_the_caller_place 120, bump_leaves_the_caller_place 106, declared_value_in_the_entry 5, ref_default_in_the_entry 7, string_literal 5, char_literals 75, hex_and_octal 39, float_literal 10,
lexical_place_without_a_frame 5). The probes write the CALL FIRST (`fact(n - 1) * n`, `bump(5) + x`) so that the place of the caller is read after the callee ran: with one frame shared by the calls they give 1 and 12.
**My prediction was wrong about `recursion_*`**: they and `named_actual_effect_order` and the ref_ cases are refused by `statement_field`, which is not about frames (below).

**S1c, a CODE declaration whose value is an expression with calls** (`product :int shared(n - 1)`; all over the kernel, the self-lowering needs it everywhere, and it unlocks `recursion_on_the_shared_place`,
`recursion_with_a_copy`, `named_actual_effect_order` and three ref_ cases).
- *What stops it.* `Lower job_root_indent_to_int statement` writes a CODE statement of the field kinds group, record (a declaration with a LITERAL value, written as toLmx prints it), atom and frame, and refuses
  every other with `statement_field`. A declaration with a non-literal value is the field kind `declaration` of the printer: a Structure named by the variable it declares, whose first cell is the head of its TYPE
  (`Builder arena_place_declared_to_ref_lmx head` is the one reader), and one value after it.
- *Which walk owns the value.* The Expression walk already does: its list for a declaration (class `declared` or `declaring`) has the first field and ONE value as roots (E17, `Expression walk contract`: a
  declaration of one cell is the head of its TYPE and one value, count at most 2), Typing types the value against the head (`typing.lm2` 56 to 61), and the calls inside the value are nodes of that walk like the
  calls of any statement. So nothing new is walked: the lowerer reads the list.
- *How its result fills the place.* The local IS the place: the line `name :TYPE <value>` declares it with the value as its initial value. The value is written exactly as the existing writer of the declaration whose
  TYPE is a path does (`Lower job_root_indent_to_int declaration`, count 2): `LowerCall job_root_indent_discard_to_int prelude` first writes the lines of the calls of the value root (prepare, actuals, Entry, the
  result `lm_r<k>`) at the indent of the statement and marks the call nodes as substituted, then the line `name :TYPE` + the value expression (`Lower job_node_to_int expression`, which writes `lm_r<k>` for a call)
  + a line feed. The admission of the value to the place (`LowerRef job_slot_node_to_int admit`) is the same.
- *The change.* One branch in `statement`: `if: field = Printer\field\declaration` calls a method `declared` of the same group, which (1) takes the list of the item and its roots, count 1 (a local with no value:
  `name :TYPE`) or 2; (2) reads the name and the TYPE head with the shared reader (name through its declared out parameter, the head as written, `@KernelLmx` where the head names a reference description as in
  `declaration`); (3) for count 2 writes the prelude of the value root, then the line. A declaration with more than two roots keeps its refusal `declaration_form`. The reserved prefix refusal covers the name.
- *Tests.* The stored cases need no change: `recursion_on_the_shared_place` (120), `recursion_with_a_copy` (1201), the declaration forms of `fact` and `bump` can come back as two more cases next to the call-first
  ones (`rest :int fact(n - 1)` is the form that decides whether a call may stand as a value of a declaration), and `named_actual_effect_order` needs the lexical `Counter\step\next` chain (S2). One batch of its own.

## 8. Result of the S3a, S1c and S2 batches (16 December 2026, 03:51)

**The stack** (six commits on `c0f91fdbd`, tip `3cba6116f` in the development tree): `73f5d916c` S3a, `82ebe7a6f` S1c, `08ad0f09d` the repaired counter sources and the new cases, `7b10dfa3a` S2 (the owner rule in Binding),
`cb5e9a9fa` the diagnostic of the translation test (squashed), `3cba6116f` the pinned comparer baseline. Translation runs `20261216-032459-4543f495a7f7` (tree `f068bd644`: lower, lower_run, lower_case) and
`20261216-033506-e0a88a751999` (tree `cb5e9a9fa`: lower); the two trees differ in `tests/translation.lm2` only.

**The numbers.** `lower_run` exit 4: 28 cases, **24 lowered and all 24 values right** (the printed C compiled and run: sum_literals 3, sum_nested_actual 31, sum_through_doubled 11, fact_keeps_the_caller_place 120,
bump_leaves_the_caller_place 106, fact_through_a_declaration 120, bump_through_a_declaration 106, recursion_on_the_shared_place 120, recursion_with_a_copy 1201, fill_shares_the_frame 11,
omitted_input_takes_the_active_value 120, lexical_place_with_the_frame 7, lexical_place_without_a_frame 5, declared_value_in_the_entry 5, ref_default_in_the_entry 7, the five counter cases 11, 12, 1, 12 and 0, and the
four literal cases); 4 refused with their rule: ref_call_through_a_reference and ref_bare_method `kernel3_reference_call_pending`, ref_assignment_and_actual and ref_default_address `target_shape_unknown` (S4).
`lower_case` exit 0. `lower` exit 3: its first stage passes since S3a (the selected tree reaches the Binding refusal B5 that stage expects).

**What the batches taught** (the lessons are rules for the next slices):
1. *«Lowered» is not «right».* The first S3 natives lowered 24 cases, and five of them gave wrong values: the write of a nested method to the counter of an outer Structure was lost. Only compiling and running the
   printed C showed it. **Every lowered case of lower_run is run before its slice is called done.**
2. *The owner of a place has one source.* `calls` was declared `int: calls`, a declaration group of the DATA of `tick`; Binding gives the word that group as its container, and the lowerer took the container for the
   owner, which made a second owner with another frame number than the one the Entry publishes in `lm_e\cells`. The rule «the owner is the first Structure at or above the container that is the group of the walk or one of
   the groups above it» is **`Binding walk_result_to_lmx owner`**, called by the lowerer at its two sites; no copy of it stands in the lowerer.
3. *A diagnostic is code.* My first change of `tests/translation.lm2` numbered the silent exits by a script and turned the last `return: result` of `platform`, the normal result, into a failure, with a message that said
   «no condition changed». Every instrumentation change is read as a diff before the claim is made; the correction and the squash keep main free of the false message.
4. *A test that stops at its first failure hides the stages behind it.* After S3a made stage 1 pass, the other seven stages ran for the first time since D1. Each now runs by itself and says its stage.

**Stale items that `lower` now shows** (listed, not fixed in this publication): stage 4 (`TranslationResultCheck`) fails with no point inside it; 69 lines «translation service: owner packet failed» (the helper
`arena_asker_service packets` of `tests/translation_service_start.lm2:50`) are printed while stages 6, 7 and 8 report no failure; the 63 stale cases of `lower-reference.txt` stay masked behind them.

**Next.** S3b (the translator refuses a read of a place that has no source when it can know it, and the F cells), S4 (the references: the four refused cases, the bridges, the synthetic calls, the callbacks, the C7 writer),
the numbered exits of stage 4, and the refresh of the 63 references. The profile of `binding_draft` (gdb sampling; gprof gives no samples on this MinGW) runs in the first gap.
