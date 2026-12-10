# P5 lowering: status of the work (Sonnet; a development note, not a norm)

The design is `design/stage-3-translator/P5-LOWERING.md` (approved by Opus, 10 Dec 2026). This file says where the code stands and what comes
next, so that a new window can go on.

## Steps P5a and P5b so far (34 cases, `kernel lower: PASS`; 12 end-to-end probes; census 1769 of 1972 methods)

Files: `lmx-dev/kernel-draft/kernel/lower_text.lm2` (the text writer, module `LowerOut`, record `LowerText`), `kernel/lower.lm2` (`Lower`), the records `LowerText` and
`LowerJob` in `kernel/layout.lm2`, `tests/lower.lm2` (`LowerCheck`), the generator `lmx-dev/redesign/sonnet/lowering/lower_samples.py`
(writes `tests/lower-reference.txt`; every expected text is written by hand from the design, never taken from a run), the case `lower`
in `lmx-dev/bootstrap/check_kernel_draft.py` and `tests/acceptance.lm2`.

Run: `bash $S/s9/affected_wt.sh OUTDIR lower` (the scratch runner of the worktree: HEAD exported plus the changed files; translate, gcc, run).

Facts the slice showed (also in the design note, section 6): assignments end with a comma (a group the printers take for a statement); the lines of
a block under `if: cond` are an anonymous group after the condition, read as a block of the same indent; the DATA word is `f\name`; the deref of a place
is written `\ (f\p)`, and an assignment through it is refused by P2 (H5).

The unit (11 Dec 2026, second increment): `LowerPlan\to_ref_unit\new(roots)` makes a unit (record `LowerUnit`); for each method the walk of Binding
bound and Expression grouped and typed, `Lower\unit_grouping_to_int\method(unit grouping)` lowers it into the unit; `LowerPlan\unit_arena_to_int\finish(unit arena)`
writes the two texts, `unit\declarations` and `unit\methods_text`. What the unit holds: the owners (a group whose methods were lowered: its DATA, the positions of
its places, the number of its frame, the header of its group, the fields of its frame record, the lines of its defaults), the methods (the Structure and where
its block stands in the bodies text) and the bodies text. The declarations text: `include: "<string.h>"` (for the memset of the init functions), `struct: Ctx`
(`@@: cells 0`), and `struct: Frame_n` for each group with places, a field `T: name 0` for each place. The methods text: first `init_Frame_n` for each frame (zero
bytes by `c.memset`, then the literal each place was written with), then the groups above the methods in the order of the program, each once: its name, its
header (`@Ctx: e`, `@Frame_n: f` where it has places, `return: T`), the blocks of its methods and the groups below. Lines of a method: declarations, assignments `:=` (a
comma at the end), `return`, `break`, `continue`, `if` and `while` with their blocks (a stack of open lists, no recursion). Expressions: operands (a place of the DATA
is `f\name`, a local its name, a literal as toLmx writes it, a group that wraps one expression keeps its brackets), infix, prefix, suffix with brackets by priority
(strength: operand 1000, suffix/step 150, prefix 140, infix its priority). Everything else is refused by a rule that names the form: `statement`,
`expression_form`, `operand_form`, `operand_word`, `lexical_place`, `group_fields`, `place_form`, `place_type`, `method_name`, `frame_head` (a call: P5b),
`frame_list`, `return_values`, `condition`, `declaration_form`, `declaration_name`, `block_group`, `code_list`, `deref_head` (an assignment through a dereferenced
place: P2 does not print it yet, H5; it is refused and not written through a temporary).

Check: `tests/lower.lm2` drives a whole unit (the entries are the methods run of the root groups; each method of the work list is bound by its own walk, grouped,
typed and lowered), compares both texts byte for byte, reads them with L1Graph, binds them among the roots (methods and declarations) and prints the unit with
L1Unit (calls := the walk, work := the list). A case named refuse_* expects the refusal and its rule.

Calls (`kernel/lower_call.lm2`, module `LowerCall`): a statement that holds a call of a method is written as lines before its own line: the walk of the
statement marks the nodes that hold a call (`flags`), collects the units of the evaluation in order (`units`: 4 * node + 0 a part with no call, + 1 the frame of
a call, + 2 the rest of a call), keeps a value that reads memory before a later call begins (`lm_s<k>`), and writes the calls (`lm_f<k>`, `lm_m<k>`, `lm_t<k>_<i>`,
`lm_r<k>`); the node stands in its line as the name (`subs`). The frames the function creates are declared at its top (`prefix`). `while` with a call in its
condition tests inside the loop (`while: 1`, `if: ! (cond)`, `break`). Frames that are no call of a method: `cast`, `sizeof`, doors, `length`, `parent`. Steps are
written glued.

Cases named `text_*` compare text only: they wait for the printers (now only `text_length_step`: H4, the record `lmx`). The driver names the declarations root to
the walk that binds the L1 text (`walk\declarations := declarations`), so that a `struct: Frame_n` item names a record TYPE there (P3-BINDING 11). To read what the grouping
of a form is: `tests/lower_dump.lm2` with `lower_dump.py` (a probe, never committed, registered locally by `scratchpad/dump_registration.py on`).

## End-to-end probes (11 Dec 2026)

Case `lower_run` (`tests/lower_run.lm2`, probes in `lower_run.py` -> `tests/lower-run-reference.txt`): each probe is an L2 program that runs; the case lowers it as a unit, adds
the entry the driver will write (an exported `lmx_probe` in L1: the cells of the context, the context, the frame of the group of the entry method, the call, the memory given
back) and prints the unit as C after a `=== c` line. `run_probes.py LOWER_RUN_OUT WORKDIR` compiles each with gcc (`-std=c99 -Wall -Wextra`), runs it and compares what it
returns with the value the norm gives (worked out by hand in `lower_run.py`). Run by hand: `bash $S/s9/affected_wt.sh OUT lower_run`, then `python run_probes.py OUT/lower_run.out WORK`.
Result: 6/6 agree with the norm: `pair\sum(1 2)` = 3; `pair\sum(1 pair\sum(10 20))` = 31; `pair\sum(5 doubled\sum(1 2))` = 11; `a\fill()` = 17 (siblings share the frame, `read(7)` writes the
place); `n\check()` = 1201 (recursion with a copy; the place ends as 1); `n\shared(5)` = 1 (recursion on the shared place). The only gcc warning left is an unused
parameter `e` of a method that calls nothing. Not yet probed (of places.lm2): `x\check()` = 399 (pointers to places, the path `PlacesCheck\x\x`, a group in a group that names a
place of the group above), the typed reference `chosen`.

## Census (11 Dec 2026, `lower_draft`)

`bash $S/s9/affected_wt.sh OUT lower_draft`: 1769 of 1972 methods lowered; refused: `deref_head` 168 (H5, Haiku), `statement` 12, `saved_type` 10 (the address of a method as a value: typed references, P5d),
`frame_operand` 4 (a call through a variable: `chosen`, `callee`), `subscript_parts` 4 (a slice), `place_type` 3, `call_in_head` 1, `frame_head` 1. The refusals hide what stands behind them; the
count of lowered methods is what to watch.

## Next

- P5a: `init_Frame_k` (zero all places, then the literal defaults), the owner plan for several owners, `cast`, `sizeof`, the doors
  (`length`, `parent`, `sys\changeParent`, `c.name`), the compound assignments, the subscript `a[i]`, `else` (after Haiku answers H1).
- P5b: the call (design 3.2): frame cell, actuals into temporaries in the written order, binding in the order of the places, the call,
  the cell given back; sibling calls with no actual; lexical owners. End-to-end probes L1 -> C -> gcc -> run (`pair\sum(1, pair\sum(10, 20))`
  = 31 and the others of design 6).
- Questions to Haiku (H1-H6 of the design, section 7) are asked; his answers decide `else`, a record local by value, the cast to a layout
  record, `lmx` as a spelled TYPE, the brackets after cast and deref, the order of the structs.
