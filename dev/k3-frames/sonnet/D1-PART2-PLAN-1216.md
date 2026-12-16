# D1 part 2: connecting the shape writers to the lowerer (Sonnet, 16 December 2026)

Status: a plan for Opus. Nothing of it is written yet. It is made from the code on main `d14c349b7` (D1 part 1 included), from Terra's design (`K3-D1-DESIGN.md`)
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

**S1, complete direct calls.** A call whose actuals give every place of the target owner once (and a target with a known shape) is lowered as:
the caller writes `prepare` at the call opening (a record `v<k>` of the shape, zeroed, its pointer `s<k>`), evaluates the actuals into `t<k>_<w>` in the order written
(as today), assigns `s<k>\formal_<i> := t<k>_<w>`, calls `Target\method(e, s<k>)`, keeps the value of the call in `r<k>`. The callee is `e :@Ctx`, `s :@S_<name>`, `return: T`;
every place of its own DATA is `s\formal_<i>` (the index is the position in the places of the owner, which is the index of the contract); the unit declares the shapes
(`unit_arena_text_to_int_shapes write`) instead of `struct: Frame_N` for the owners that use them; the exported entry (`unit_arena_lmx_char_to_int entry`) builds a zeroed
record of the shape of the exported method's owner where it has places. Any other call to such an owner (unsupplied place, named place twice, lexical place, call through a reference,
a typed or dynamic target, a synthetic call, a callback) keeps an EXACT refusal with its own text (`kernel3_incomplete_call_pending` for the first, the old text for the others).
No Prepare/Entry group yet: with no deferred place and nothing to publish, a direct call is the call of the method.
Cases turned green (expected values): `sum_literals` 3, `sum_nested_actual` 31, `sum_through_doubled` 11, `recursion_on_the_shared_place` **120** (its stored 1 is the value of
the shared record; by the call rule of Terra's design each call has its own `n`, which gives 5*4*3*2*1; the expectation is changed in the same commit with that sentence), and
two new cases of the design: P01 `fact(5)` 120 with the caller's `n` kept after the return, P03 `bump(5)` leaves the caller's place alone (106). 4 of the 18 failing names go; 2 new pass.

**S2, lexical places and publication.** `lm_x<N>` and `e\cells` are replaced by the publication of the active activation of an owner in the context chain at ENTRY and its
restoration at every exit (`LmPrepare_<cname>\run` / `LmEntry_<cname>\run`, one pair per target, used by the direct call and the typed descriptor alike, Terra's
section "Контракт выдачи L1"); `FrameMeta` links the previous activation, the record and the Storage of the method. Cases: `lexical_place_without_a_frame`
(its refusal today is C8 of the L1 header, independent), P04 (the helper writes the free place of the active lexical owner: 21).

**S3, unsupplied places: inheritance, F cells, demand.** An unsupplied place takes the state of the SAME place of the active activation of the same owner (ready value or the
shared F), else its declared value in the graph, else it is absent (a refusal only at demand); the first read evaluates the F once, a write before a read disconnects the place,
an address of an unready place is a demand, branches and loops keep ready / waits for F / maybe ready with the same F (`LmFCellHead` states of part 1); early demand from the
Binding rows (Terra's analysis `grouping_data_call_to_int early` in the WIP). Cases: `or_stops_at_a_true_left` and its three siblings, `lexical_place_with_the_frame` 7,
`fill_shares_the_frame` (stored 17, the call rule gives **11**), `recursion_with_a_copy` (its read of `n` of `check` without a source needs your ruling, see 3.3), P02.

**S4, the other paths:** a call through a reference (`bridge`, `Bridge_N`, `lm_values :Frame_N`), `LowerSynth`, `LowerCallback`, typed descriptors with the call-stack storage
(Terra's TYPED-STORAGE decision), C7's one-cell statement writer (already written, `k3-c7`), the nine C6 and three C7 cases that meet a call.

## 3. What I need from you before S0

1. The order S0, S1, S2, S3, S4, with Prepare/Entry first appearing in S2 (S1 calls the method directly). If you want the pair already in S1, the call line is `LmEntry_<cname>\run(e s<k>)`
   and the group is printed once per target; the cost is one more generated group per method and the collision check of the C names (Terra's controls) in S1.
2. The changed expectations of the reference: `recursion_on_the_shared_place` 1 → 120 (S1), `fill_shares_the_frame` 17 → 11 (S3). Both follow the author's rule that an ordinary call fills only its own frame.
3. A ruling for a read of an unsupplied place that has no source (`int: n` called without `n`, as `check` in `recursion_with_a_copy` and `calls` in the `or_*` cases): the stored expectations
   read it as 0 (zero bytes of the old frame), Terra's design says an absent place is a refusal at demand and that old zero bytes do not prove a value. Which is it for a place of a system TYPE?
4. Where the new probes live: new cases in `tests/lower-run-reference.txt` (the file is tiled by sizes and has 22 cases; three copies), or a separate `tests/lower_run_d1.lm2` entry that I add to the batch.

## 4. Gates and what I expect to see

S0: binding/typing/static/s3a_machine/expression/data_contract unchanged (byte-equal to the published run), lower 3, lower_run 18 with the nine C6 names showing the frame refusal.
S1: lower_run 14 (the 18 minus four) plus the two new cases PASS; the lower entry still exit 3. Each slice also needs a static check (names, copies, manifests, call graph) and the translation
of `lower`, `lower_run`, `lower_case` in the batch, which is where a nested-run flow cycle showed up last time (the printer, `891178ffe`).
