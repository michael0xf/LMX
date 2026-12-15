# s5 interpreter/copy side — working notes (helper)

Base: d4d49bd40 (the L1.3 freeze HEAD). Working files:
`dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` (13020 lines) and
`lmx_graph_copy_owned.lm2` (4674 lines). The switch commit moves them into
`dev/leaf_writer/helper/l1_3/src/l2src/` together with Sonnet's graph side; opus builds pf06.
Norm: sonnet's `dev/pointer_forms/sonnet/s5/INTERFACE.md` (read fully; items 1-9).

## The work list (opus's order)
1. [x] base files copied from d4d49bd40
2. [x] absence slots[6] folds -> lmx_types_absent_of (6 sites, regex done)
3. [x] own_kind answers 5/6 for a pointer leaf via pointer_class (8->5, 9->6); known_place + place_name flow through own_kind
4. [~] removed-function sites: reference_value new body DONE (pointer_read + pointer_holding); its two dead call-site guards REMOVED; work_snapshot's uninit 8/9 arm REMOVED; data_cell's reference_cell line REMOVED. REMAINING: the reference_holding family ~:2100-2111, :2140-2148, reference_holding_typed ~:2359-2369, ~:2496-2498, ~:2516, admit_field payload ~:5392 (line numbers have moved; grep "reference_holding\|reference_payload\|uninit_reference" after each fix)
5. [x] reference_value stays, new body
6. [ ] typeof: == drops (left_form != 4 || right_form != 4); eval_value typeof -> lmx_graph_typeof; int w_typeof -> evaluate + ordinary admission refusal; address_type gone; typeof leaves the int-returning word lists (the length sites ~:1296, :9638, :12690-12756 in l1_3 numbering)
7. [ ] type_form 2/3: records (class COMPUTED/SQUARE) and the R1 application [computed record, "()", [name, values...]]; declaration_parts (leaf/model/candidate); normalize/use_type_entry read pieces
8. [ ] block_declaration/block_body take a declaration record: evaluate, admit by the head's TypeRef, write
9. [ ] dense literal construction: any profile row by the receiver's element description, leaf store rule 19; void Array; a ready value to [] keeps its actual type
10. [ ] lmx_types_admits for Array/pointer admissions
11. [ ] program-name base TypeRef at execution (what construct_field leaves: call/expression -> compose at execution; pieces_base/publish_typed/source_interface)
12. [x] copy_owned DONE by haiku (57603f50b): typed records keep TypeRef (lmx_arena_take_record; take_struct_role refuses), pointer leaves relocate the target (payload kind 2), the stride guard
13. [ ] nil comparison — AFTER the switch (separate item)

## Key contracts (sonnet's side, committed under dev/pointer_forms/sonnet/s5/src/l2src/)
- leaf description layout: 0 name, 1 size, 2 alignment, 3 canonical, 4 payload kind (0 nothing/1 bytes/2 address/3 flat Lmx); rows 5 row number, 6 profile row; absent rows 7 row description; pointer 5 depth, 6 element; absence-over-pointer 5 pointer; Array 5 element, 6 rank, 7+ extents; model 5 model; declaration 5 head TypeRef.
- lmx_types_payload_kind / lmx_types_absent_of / lmx_types_computed_type / lmx_types_declaration / lmx_types_level / lmx_types_is_description / lmx_types_admits
- lmx_graph_record / record_class (COMPUTED/DECLARATION/0) / leaf_kind / pointer_read (0; 1 absent; 4 other) / pointer_admit (0; 4; 2 model) / pointer_set / pointer_store / pointer_new / pointer_transport / leaf_write
- reference_kind(g, value) through the binding; pointer_class(g, value) the record: 5 pointer-to-primitive/Array/pointer, 6 model Structure/universal, 8/9 no value, 0 else
- assign_reference: 0 / 4 / 2 (model: admit then pointer_set); ref_int = address-of (new @int leaf); ref_lmx universal; pointer_holding(desc, target) without admission
- lmx_graph_pieces_base / pieces_compose / publish_typed(g, holder, index, model, address) / source_interface / typeof(g, value) / declaration_parts / construct_field (graph side)
- walker value of a pointer leaf (SETTLED): present 1, kind REFERENCE, ref = target (deref-through), type = transport by element row (GRAPH_INT_REF/GRAPH_LMX_REF; universal @ by target), source_type = the pointer description; absent: present 0, source_type = the absence description.
- my four names stay with new bodies: place_store_reference, store_reference, store_path_reference, reference_value.
- the emitted code compares place kinds with 5/6 -> own_kind/known_place answer 5/6 for pointer leaves.

## Checks per step
check_dedent.py + l2_check.sh against a scratch stage: copy stage-lw13n (or pf03) src to temp, overlay SONNET's s5 l2src files, translate sonnet's modules to .lm1 first, then mine (the memory note l2-check-scratch-stage-refresh).

## nil (d88c4b0b1; design/pointer-forms/NIL-ITEM.md section 2; AFTER the switch)
- = / != with `nil` on a side: select the other side's PLACE WITHOUT reading a value (a read of an absence refuses today), answer lmx_graph_is_nil; != negates; nil = nil -> equal.
- := of `nil` or `nil: T` (local, call-local, path write) -> refused as an ambiguous admission; the place keeps its value.
- required asks what the comparison with nil asks.
- composing a computed `nil: T`.
- Graph side done by sonnet: state\w_nil (language receiver word), lmx_graph_is_nil(g, value), publish_typed takes a nil value as none.

## Progress 2 (post-b3baa1b87)
- normalize_array_type -> pieces_compose over a class-COMPUTED record (computed counts answer 1: execution composes — item 11); use_type_entry removed.
- admit_field: leaf arm excludes pointer leaves (pointer_class test); pointer-leaf formal (own_kind 5/6) -> the model query; the graph-kind-4 gate replaced by the own-kind test. data_contract: kind 8 OR pointer-leaf formal -> contract 3 (the receiver contract).
- formal_model is SONNET's (lmx_graph.lm2 :3674) — her pointer-leaf support; my two call sites gated.
- REMAINING: 8 block_declaration records; 9 dense literals (cut to Sonnet per opus); 10 admits sites; 11 program-name composition at execution (incl. computed counts + run-time extents); pointer-formal model read depth; nil (after switch).
- Translation check chain (scratch stage-pf03 + sonnet s5 overlay + my files) running in background; per-module rc lines print on completion.

## Item 10 site map (lmx_types_admits)
a. admit_value's absence arm: the canonical compare (actual_description vs formal_description) -> lmx_types_admits(g\arena, formal_description, actual_description) = 0 -> 5. The void requirement (a `@`/`[]` without a base) must admit any element -- canonical equality refuses it.
b. admit_value's graph path: a POINTER actual (walk value REFERENCE, source_type = a pointer description) materializes an OLD-STYLE ref cell at the `materialize` branch (:5480-era). s5: the branch takes pointer_new(g, source_type, target, @cell) when payload_kind(source_type) = 2.
c. block_declaration_record + the pointer stores already route through sonnet's pointer_store/pointer_set (her admits inside) -- no change.
d. admit_field's leaf-formal canonical compare: int-canonical only (pointer leaves excluded) -- canonical equality stays.
