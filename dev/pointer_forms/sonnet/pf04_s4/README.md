# pf04 stage 4, readers (side folder; not in src, not translated)

Sonnet, 1 December 2026. Base: the pointer_forms src/tools/s5 files at HEAD 5019e7e6f. `apply_stage4.py ROOT` reproduces
these files from that base (the three-way merge into src is the same edit on the then-current files).

- `l2_frontend_helpers.lm2`: `lm_compiler_decl_prefix_contract` (a colon Frame, no assignment, whose head is more than a run
  of `@` and that the consumer reads), and `decl_type_is`, `decl_depth`, `decl_is_array`, `decl_is_reference` answer from
  the TYPE for such a Frame.
- `l2_frontend_resolve.lm2`: the new branch of `lm_compiler_declaration` for such a Frame (name = first field, candidates
  after it, contract = the consumer's).
- `tools/build.lm2`, `s5/tools/build.lm2`: the helpers name `lm_compiler_decl_prefix_contract` (289).

P0 is not touched (design PF04-STAGE4.md): until stage 5 no such Frame reaches them under the lowering, so the stage changes
no output; controls: `controls/run_formals.py`. Open: the further readers of helper's list (STAGE4-FORMAL-READS.tsv).
