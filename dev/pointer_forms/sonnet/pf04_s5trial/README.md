# pf04 stage 5 trial = the pf11 candidate (side folder; not in src, not built)

Sonnet, 1 December 2026. pf11 = the stage 4 files (`../pf04_s4`) + this P0 change.

- `src/l2src/p0_parser.lm2`: the prefix branch of `lm_p0_lower_types_frame` is removed for every Frame: a colon Frame whose head is a
  written prefix TYPE (`@char`, `@@char`, `@(2)int`, `@Model`, `@Lib\T`) stays as written; the postfix spelling `T@..:` keeps
  its lowering (seed transition). `apply_stage5.py ROOT` reproduces the file from the base.
- The accessors' lowered-form branches stay in the candidate (Opus); the next commit removes them and closes stage 5.
- Only the translator front end lowers (`lm_compiler_snap_parse` -> `lm_p0_lower_types`); the graph tool lowers only on `lower-types`.
- The three value-position readers (`consumed_type_value`, `cproto_type_ft`, `value_type_operand`): no change here. A raw prefix
  colon Frame has `address_depth(head)` 0, so `consumed_type_value` answers 0 for it as it answered 0 for the lowered form (two
  fields, not one); `cproto_type_ft` reads predef documents written in the L1 form (head `@` alone), untouched by the removal;
  `value_type_operand` reads sizeof operands, which are no colon Frames. The pf11 controls will show if that reading is wrong.
