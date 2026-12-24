# The interpreter and a pointer place written as a path (fifth, 24 December; over 04dff8c86)
kernel/interpreter.lm2 (`state_name_to_ref_ref\written_above`): a name that no open frame has and no record in the graph gives, whose DECLARATION stands as
written at a level above (a method run in a copy, whose root code never ran), is executed as a declaration into the activation's frame when first named
(LMX_semantics 7.6.2), and stands at the METHOD's level, so a block that is left does not drop it. Used where the name is read and where it is first stored.
What pins what:
- `aimed` leaves `p :@int @(Shared\cell)` as written even with the builder's steps on; the interpreter in a made Thread had no place for it:
  copy_path_inside (target inside the copy: the copy's own), copy_path_outside (outside: not answered; refused by «a name that no place of the method has»).
- one place per activation, not per block: copy_path_block (first named in an `if:`, written there, read after). RED without the level line.
- unchanged in the main Thread: decl_path_root, decl_path_method, interp_cases, ctl_*, and the 84 named (interpreter*, post_*, thread*, mail, exchange,
  parser_*, callback, ownership, walk_check, physical).
Not mine and still refused by the translator: copy_path_stored (explicit store, coder's share), decl_zero_root (`graph_place_owner link`).
Not done: the head fill / one list of places with coder (compiled side).
