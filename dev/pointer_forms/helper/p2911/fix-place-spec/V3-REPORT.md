# fix-place-spec v3 — delivery report (helper, 4 December 2026)

Patch: `dev/pointer_forms/helper/p2911/fix-place-spec/place-spec.patch` — 26 files with hunks
(vs HEAD `de971b4a8`), git-style, all paths tracked, `git apply --check` clean.
Side copies: 31 files under `fix-place-spec/` (5 byte-identical to HEAD carry no hunks:
lmx_call, lmx_implements, l2_frontend_lower, lmx_walk_values, lmx_language_words).
Working tree: patched; side == working byte-for-byte, 31/31. check_dedent: 0 on all 31.
l2_check: NOT RUN — compiler window closed («The lead must grant a permit from CLI after
freeing the pipeline»); unavailable, not a pass. The verification is the linux-s5-05 build.

## C2 answer (the joint asked before сдача)

`l2_cpt<i>` in the generated L1 is declared in **l2_frontend_core.lm2:14744**:
`[]: size_t l2_cpt%d %d` (size `2 + 2*split_m`); entries written at **:14766** (slots 0/1:
m, SIZE_MAX) and **:14778** (the (id, type) pairs); in library mode the alias
`define: l2_cpt%d l2_u%08X%08X_cpt%d` at **:14742**. The consumers:
`l2_frontend_emit.lm2:7919` (the emitted `lmx_source_places_set(l2_program_arena, l2_rw<i>, l2_cpt<i>)`),
`:10074` (PLACE walk stores), `:18574` (`lmx_implements_places(..., l2_cpt<i>, l2_cpl)`),
and now `l2_frontend_emit.lm2` in `lm_compiler_emit_native_install` (split branch,
`l2_cpt%d` as the ninth argument of the install call). The declaration precedes the
installation in the emitted unit (the data row of the unit is written before the builder's
install section), so no forward reference is created.

## The v3 surface (the ABI bridge)

1. `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2` — `lmx_native_install` BACK to
   8 parameters (the descriptor call passes 0); NEW `lmx_native_install_spec` (9 parameters,
   the same body, the descriptor call passes place_spec); `lmx_graph_native_descriptor`
   stays 9-parameter; `lmx_graph_variant_place_spec` stays (C1: the writer and the reader
   live in this module).
2. `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2` —
   `lm_compiler_emit_native_install`: split unit → `lmx_native_install_spec(..., l2_cpt<i>)`;
   non-split → the old text `lmx_native_install(..., 0, 0)` (8 arguments), tail `", 0, 0)"`.
3. `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2` — the tail of
   `lm_graph_emit_native_install` back to `", 0)"` (8 arguments).
4. `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` — `lmx_graph_system_member`
   call back to 8 arguments (`..., symbol, 0, 0)`); the reader is not in run (only in graph).
5. `dev/pointer_forms/sonnet/s5/tools/build.lm2` — calloc 172; `graph_names[171] :=
   "lmx_native_install_spec"`; the machine-module registration count 171 → 172; and
   `l1_binds_native` (:446) now accepts BOTH `lmx_native_install(l2_program_arena, l2_entry_leaf, `
   and `lmx_native_install_spec(l2_program_arena, l2_entry_leaf, ` — otherwise the witness
   reports "binds no native word" for every split unit, because their section now says
   install_spec.
6. `dev/linux_bootstrap/sonnet/astra_port/tools/build.lm2` — the same four edits mirrored
   (the shadow carries v2.2's [170]/171/strstr; without the mirror the Linux delivery
   refuses `lmx_native_install_spec` as an unknown extern).
7. `l2_driver.lm2` — selfbuild/src/l2src + tree1c carrier, 8 call sites each: 9 → 8 arguments.
8. Dyn tests, 9 → 8 arguments (65 call sites total):
   selfbuild/tests/dyn: exact_scalar_storage(2), execution_gc_roots(1), graph_place_owner(1),
   graph_structure_result(1), native_descriptor_storage(10);
   dev/leaf_writer/opus/l1/tree1c/tests/dyn: the same five carriers (15);
   dev/pointer_forms/sonnet/s5/tests/dyn: frame_description_gc(1), graph_call_frames(1),
   graph_call_values(3), graph_fn_data_typed(8), graph_mutation(4), graph_scalar_working(2).
   The DIRECT `lmx_graph_native_descriptor(...)` calls (9 arguments) stay everywhere
   (the descriptor keeps its ninth parameter).
9. Stand `selfbuild/tests/dyn/graph_place_spec.lm2` (+ the tree1c carrier): K1's two
   installs → `lmx_native_install_spec(..., @ spec_a[0])` / `(..., @ spec_b[0])`; K2's
   install → `lmx_native_install(..., 0, 0)` (8 arguments). The rest of coder's stand text
   (ps_world, ps_spec, the checks) unchanged.

## Sweeps

- Arg-count sweep over selfbuild/src, selfbuild/tests/dyn, tree1c src+tests/dyn,
  sonnet/helper/haiku s5, astra_port: zero 9-argument `lmx_native_install(` calls remain;
  the only 9-parameter definition is `lmx_native_install_spec`.
- check_dedent.py: deep dedents 0 on all 31 side files.
- git apply --check: clean on HEAD de971b4a8 (all 26 hunk files apply with exact context).

## The expected K1/K2 on the built kernel

K1: variant A (spec `int`:INT) launches, returns 0; variant B (spec `int`:INT + `call`:INT)
refuses — the data holds `call` as a Structure — the launch status ≥ LMX_WALK_THROWN.
K2: the row holds spec B; the chosen variant carries no spec — no requirements are read,
the launch returns 0. The check fn returns 7.
