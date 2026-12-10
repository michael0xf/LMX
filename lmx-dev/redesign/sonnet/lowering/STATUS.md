# P5 lowering: status of the work (Sonnet; a development note, not a norm)

The design is `design/stage-3-translator/P5-LOWERING.md` (approved by Opus, 10 Dec 2026). This file says where the code stands and what comes
next, so that a new window can go on.

## Step P5a, first slice (done, 11 Dec 2026: 15 cases, `kernel lower: PASS`)

Files: `lmx-dev/kernel-draft/kernel/lower_text.lm2` (the text writer, module `LowerOut`, record `LowerText`), `kernel/lower.lm2` (`Lower`), the records `LowerText` and
`LowerJob` in `kernel/layout.lm2`, `tests/lower.lm2` (`LowerCheck`), the generator `lmx-dev/redesign/sonnet/lowering/lower_samples.py`
(writes `tests/lower-reference.txt`; every expected text is written by hand from the design, never taken from a run), the case `lower`
in `lmx-dev/bootstrap/check_kernel_draft.py` and `tests/acceptance.lm2`.

Run: `bash $S/s9/affected_wt.sh OUTDIR lower` (the scratch runner of the worktree: HEAD exported plus the changed files; translate, gcc, run).

Facts the slice showed (also in the design note, section 6): assignments end with a comma (a group the printers take for a statement); the lines of
a block under `if: cond` are an anonymous group after the condition, read as a block of the same indent; the DATA word is `f\name`; the deref of a place
is written `\ (f\p)`, and an assignment through it is refused by P2 (H5).

What `Lower\grouping_declarations_methods_to_int\unit(grouping declarations methods)` does today: the declarations text (`struct: Ctx`,
`struct: Frame_1` with a field for each place of the DATA of the group of the method) and the methods text (the group with the parameters
`@Ctx: e` and `@Frame_1: f`, the `return:` line, the method and its lines). Lines: declarations, assignments `:=`, `return`, `break`,
`continue`, `if` and `while` with their blocks (a stack of open lists, no recursion). Expressions: operands (a place of the DATA is `f\name`, a
local its name, a literal as toLmx writes it, a group that wraps one expression keeps its brackets), infix, prefix, suffix with brackets by
priority (strength: operand 1000, suffix/step 150, prefix 140, infix its priority). Everything else is refused by a rule that names the form:
`statement`, `expression_form`, `operand_form`, `operand_word`, `lexical_place`, `group_fields`, `place_form`, `place_type`, `method_name`,
`frame_head` (a call: P5b), `frame_list`, `return_values`, `condition`, `declaration_form`, `declaration_name`, `block_group`, `code_list`.

## Next

- P5a: `init_Frame_k` (zero all places, then the literal defaults), the owner plan for several owners, `cast`, `sizeof`, the doors
  (`length`, `parent`, `sys\changeParent`, `c.name`), the compound assignments, the subscript `a[i]`, `else` (after Haiku answers H1).
- P5b: the call (design 3.2): frame cell, actuals into temporaries in the written order, binding in the order of the places, the call,
  the cell given back; sibling calls with no actual; lexical owners. End-to-end probes L1 -> C -> gcc -> run (`pair\sum(1, pair\sum(10, 20))`
  = 31 and the others of design 6).
- Questions to Haiku (H1-H6 of the design, section 7) are asked; his answers decide `else`, a record local by value, the cast to a layout
  record, `lmx` as a spelled TYPE, the brackets after cast and deref, the order of the structs.
