# Plan 29.11, step 1: the second declaration of a variable on one level (side copy, not in s5 until a build names it)

Sonnet, 2 December 2026. Design: `design/revision-20261201/STEP1-REDECLARATION.md`. The builder (`step1/src/l2src/l2_graph_build.lm2`) and the frontend
graph route (`step1/src/l2src/l2_frontend_graph.lm2`) translate with the frontend of `l14d` (`l29_check`, 2 December); nothing here has run yet: the runtime
and the hosted frontend exist only after a build. The changes of self-tests and controls and the texts found by the scan: [SELFTEST-CHANGES.md](SELFTEST-CHANGES.md).
From 2 December the same files are in `dev/pointer_forms/sonnet/s5` (candidate of the step).

## Where the check stands

- `step1/src/l2src/l2_graph_build.lm2` is the s5 copy of the builder plus `lm_graph_declared_variable`, `lm_graph_level_of`,
  `lm_graph_check_levels`, called by `lm_graph_build_file` after P0 and before any construction. A pass over the PARSE TREE, not over the built
  graph: the line and column of the second declaration are known there, and the built records of a sequence are not one per written field.
  - A level is a Structure of the document: the root, the body of a Frame (DATA, CODE, a block of `if` or `while`, the arguments).
    The direct fields of one level are compared; the fields of nested levels start again, so a nested declaration shadows the outer one and a
    declaration in a loop body is one source declaration.
  - A declaration is a Frame `T: name ...` of a colon head that is a TYPE: a row of the catalog or of the `c.X` spellings
    (`lmx_graph_row_description`), a prefix TYPE (`@T`, `[]T`, `[N]T`, `@(N)T`, `@`), `dynamic`, `lmx`. A definition of a Structure (`Name:` with
    a body), `fn:`, `sub:`, an assignment and every other statement declare no variable; same-named definitions stay legal. The old
    three-argument local `[]: T name N` keeps its reading (its name is not the first argument). The name is the first argument, a literal value, a
    computed one or none.
  - The branches of an `os:` Frame are not entered (`lm_graph_platform_switch`): an unselected branch is never read (the author, 2026-10-23), and the
    builder does not know the target; a duplicate in the selected branch is the translation's to say.
  - The refusal is the answer 2 of the build and the message `graph: FILE:LINE:COL: a second declaration of the variable 'x' on one level`.
    No part of the program is built or printed. The route interp, native and forced builds one graph, so all refuse alike.
- `dev/pointer_forms/sonnet/controls`: the rows `R1`..`R7` of `make_controls.py` (13 programs): the refusals at the root, in DATA, in CODE, in the
  block of an `if`, with different types, without a value and computed against literal; the accepting rows the refusals need (one at the root,
  the shadowing of a DATA field by CODE, the shadowing in a nested block, a declaration in a loop, two Structures of one name).

## The frontend (`l2trans`) CHECK -- the place proposed before the code

`l2_frontend_graph.lm2`, `lm_compiler_graph_collect` (line ~362) already refuses `the name %s is declared twice` for the own places of a function: a
name that is a formal or a place already collected. It flattens the bodies of `if` and `else` into the function's one list of places, so it refuses a
declaration of a nested block that shadows an outer one, and a local with the name of a formal. To meet the new rule:

1. a body of `if`/`else` (and `while`) opens a new level: its own window of the list, compared with the places of that level only; there is no
   flattening of nested bodies into the function's list;
2. the formals are the method's DATA places and CODE is a nested level of DATA (`D = parent(C)`, book `#retained-data-frame`; LMX_semantics.en.md:850
   "Root DATA inputs are available to the selected CODE; ... True nested declarations shadow outer places"): a CODE local named like a formal SHADOWS
   it. The refusal of a local with a formal's name goes out of `lm_compiler_graph_collect`; only two declarations in ONE Structure are refused
   (Opus, 2 December 2026, the answer to the question of this README). The graph builder pass above already agrees: formals live in the
   arguments Structure, a different level from the body.

The check of the frontend is a second, independent place of the same rule (the translator reads source, the interpreter reads the graph built
from it); the message of the translator keeps its own text.

## Self-tests

`tests/dyn` programs written in strings are not found by a search of the sources. The first build with the check lists those that fail with this
refusal (`cf_seq_actual` of `graph_call_frames` is known: a second `int: cf_actual_value` is rewritten to an assignment `cf_actual_value := bump()`, its
expectation unchanged); Opus records the decision per row.
