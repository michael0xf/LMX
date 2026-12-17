# F3 diagnosis, 16 December 2026 (read from the sources; no machine used)

Stack: haiku-case, top F3 = 43ec42b67, merge base with main 63b1f0d26. Natives and census of F3 ran on 16 December
(natives: the runner's `ok` means only that the native ran to its end; the key lines decide). Census: 2337 lowered,
118 refused, against main 2330 and 117; one newly refused method, repaired none.

## 1. E7 at binding.lm2:184: `walk\case_head := @(walk\case_cell)`

- Rule (grammar, html/LMX_grammar.en.md:1105): "to address its place, use `@(S\p)`." Expression header
  (expression.lm2:11-12): "Where a sign cannot consume the available arguments, the grouping refuses (E7)".
- Expected: the line is accepted; it is the documented form with S = walk and p = case_cell.
- Observed: census, method `arena_roots_target_to_ref_walk` / `make`, rule E7, the `:=` line (newly refused).
- Accepted with the same shape elsewhere: thread.lm2:177 `(fields\mail_api)@ := @(ThreadMail\API)`.
- Mechanism (code): expression.lm2:955-968. A prefix sign is refused with E7 when
  `Operand\left_right_allowed_to_int\usage(left right allowed)` is 0 (operand.lm2, usage). A prefix sign is usable
  only when the operand after it has class value: `Expression\walk_from_to_int\ahead` (expression.lm2:335-349).
- Cause: not yet isolated. The two probes differ only in the path after `@`: a field reached through a local
  pointer (`walk\case_cell`) against a module path (`ThreadMail\API`). Either `ahead` gives that path another
  class, or the class of the local `walk` is not value. Needed: one probe method with both forms, and the class
  printed by `ahead` (a native run).
- Status: a documented form refused. Per Opus's rule this is a defect in Expression/Binding, not an expectation.
  No source restructuring to be done around it.

## 2. binding `case_branch_structures`

- Rule (semantics html/LMX_semantics.en.md:2121): "The `case` modifier applies only to its direct children:
  `double:` and `float:` here are ordinary branch Structures, not variable groups. Their nested `x :double` and
  `x :float` remain argument declarations."
- Expected (binding-reference.txt:2357): `declaration x :double -> variable input 0 0 0 0`, `x :float ... 0 0 1 0`,
  `y :int 2 ... 0 0 2 0`, `z :int 3 ... 0 0 3 0`, `w :int 4 ... 0 0 4 0`. The third number is the branch index.
- Observed: the runner prints `failed case: case_branch_structures` only. The observed declaration lines are not
  printed, so they are open until a detailed run.
- F3 change in the path: binding.lm2:183-184 (`case_cell` and `case_head := @(walk\case_cell)`, was `case_head := 0`);
  binding.lm2:660 (`arena_head_children\mark(walk\arena walk\case_head list)`) and binding.lm2:1979
  (`head_address\contains(walk\case_head slots[at])`) read the head as an identity.
- Cause: open. The identity test at 1979 now compares head addresses with an address inside the walk record. If the
  expectation is right (the rule above supports it), the change of the head is the suspect.
- Expectation: consistent with the rule; not changed.

## 3. typing `percent_call_common_type`

- Rule (spec, docs/spec/CORE.md:641): "supply its descriptor to the method's type input ... Supply each present
  operand in its own position".
- Expected (typing-reference.txt:10334): `list frame addPercent`: `200<int> => left`, `5<int> => right`.
- Observed (run_gF_typing.txt): `200<int> => T`, `5<int> => left`.
- Cause (code): the automatic TYPE `T` takes position 1 in the call's formals, so the positional actuals shift. The
  formals come from `Binding\walk_result_to_int\formals` (expression.lm2:575) and the positional matching in typing.lm2.
- Status: a violation of CORE §641 in typing or in the formals order; a defect, not an expectation error.

## 4. typing `named_actual_only_d`

- Rule: E24 (typing.lm2:891-893, "an omitted input gives no type; if no argument fills an input of the automatic
  TYPE the result names, the call is refused (E24)"); E7 is the grouping rule (expression header, above).
- Expected (typing-reference.txt:10416): `refused E24 1 1 2`.
- Observed (run_gF_typing.txt): `refused E7 1 1 2 1 1`.
- Cause: the grouping refuses before typing reaches E24 (expression.lm2:955-968). Which sign is refused is not
  printed; the refusal slot is in the output, the sign is not. Candidate: the infix `:=` of the named actual
  `(d := 3.5)`, whose left name is not class value.
- Status: open. The grouping must not refuse before E24 for this input if the rule above is right.

## 5. typing `named_actual_by_type`

- Expected (typing-reference.txt:10429): the named actual `Kind := int` is accepted: group
  `(:= Kind<?> int<TYPE int>)<int>`, frame `(Kind := int)<int> => Kind value int`.
- Expectation source: ruling C (commit 9ca01ddd7, "the automatic TYPE may be named by the call"). The ruling text
  (RULINGS-1216) is not in this repository by grep, so it cannot be quoted here. No expectation changes until it is.
- Observed (run_gF_typing.txt): `refused E10 1 2 2 1 0`.
- Mechanism (code): expression.lm2:595-606 (`give`): when `walk_name_total_to_size_t\input` finds no formal with
  the name, E10 is refused ("A name that is no input is E10"). The lookup (expression.lm2:505-519) compares
  `walk\formals[at]\name = name`.
- Cause: the formals of `Mixed\m` (from `Binding\walk_result_to_int\formals`) do not carry the automatic TYPE `Kind`
  under the name the actual uses, or the name objects differ. Open until the formals of this call are printed.

## 6. typing `named_actual_by_type_call`

- Expected (typing-reference.txt:10450): `(Kind := type(x))<lmx> => Kind value (type x)`.
- Observed: `failed case: named_actual_by_type_call` (no detail printed).
- Cause: presumed the same lookup as item 5 (the named automatic TYPE). Open.

## Summary

- No expectation has been changed. Items 1 and 3 are defects against the quoted rules; items 4-6 are the same
  family (the automatic TYPE as a named or positional input) and are open until a detailed run prints the observed
  lines and the refusal sign.
- For the F3' commit: the fixes belong in Expression, Binding and Typing, after the probes above. Giving the case cell
  its own storage is a separate ownership decision (Opus).

## Correction and update (16 December, after main moved to 8e4654584)

- Item 1: the sentence "accepted with the same shape elsewhere: thread.lm2:177" is withdrawn. thread.lm2:177 is one of
  the three E7 refusals in main's census: it was refused as well. The census row's last column is the word of the
  refusing sign, here `:=`, so the refusal sits on the assignment: its right operand is not classed value.
  Cause (Sonnet, unpublished commit 5cca94b89, k3-addr): Binding pushes an address Frame in operand position with
  `yields = 0`; `closed()` logs it as absent; the sign before it then lacks its right operand. The sites: thread.lm2:177,
  tests/mail.lm2:398, tests/places.lm2:25, and binding.lm2:184 (ours, the fourth). The fix is 5cca94b89; it is not
  repeated in F3'.
- Item 3: defect. The rule in `html/LMX_semantics.en.md:605` at c05541808 (the semantics §6.1): "The automatic input takes
  no position in an ordinary call." Also CORE.md:641: "Supply each present operand in its own position".
- Item 5: defect. The same line of the semantics, c05541808: "An omitted input gives no type: if no argument fills an
  input of the type `T`, the call names it, `T := type(x)`." So `Kind := int` is a legal named actual for the automatic
  input; give must count the automatic input as nameable, without giving it a position.
- Items 2, 4, 6: open, for the detailed run (refusal sign, printed formals, observed declaration lines).
