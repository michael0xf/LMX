# Path `Shared\link\v` in kernel code (fifth's question, facts only)

Case: dev/k3-work/fifth/through/tests/through_kernel.lm2 (`Shared\link\v`, `link :@Model @Model`).
Worktree join206: HEAD 7961971ff; walk.lm2 is modified there, so WT numbers differ from HEAD.
Numbers below: HEAD = `git show 7961971ff:lmx-dev/kernel-3/kernel/walk.lm2`. Files not modified in join206 (unit.lm2, l1_emit_expr.lm2, l1_emit_stmt.lm2) are the same in both.

## Where the C arrow is written (no graph check here)
- l1_emit_expr.lm2:940 — a step `\` after an operand: `->` inside a call, ` -> ` elsewhere.
- l1_emit_expr.lm2:1075 — a path job (mode 5) between operands: `->`.
- l1_emit_stmt.lm2:295 — a path step in a statement (previous = 1): `->`.
These print the first name as written (`Shared`), without asking whether it is a graph Structure. So `Shared->link->v` comes from here when the walk does not refuse the path first.

## Where the walk decides graph path vs C records
- walk.lm2 HEAD :18526 (WT :19092): `if state\flat != 0 && length(holder) > 2U && Walk\state_through_to_int\pointer(state holder) != 0`.
  - the through-pointer check: HEAD :2199 `state_through_to_int`, `pointer:` :2204 — first word `Shared` (`state_through_to_ref_lmx\first`), its Structure by `state_name_to_ref_lmx\structure`, then the member `link`: a record cell whose type is a pointer (`Walk\arena_type_to_int\pointer`) and `state_to_int\find(state) = 0` gives 1 (the return is inside that function, HEAD about :2199–:2260; I did not pin the exact line).
  - if 1: `state_through_text_to_int\written` (HEAD :2099) gives 0 (written as graph reads), -1 (not such a path), else
  - the refusal note "a path through a pointer field of the graph" (HEAD :18526 block; WT :19094–:19095).
- walk.lm2 HEAD :18532 area (WT :19098): `state_begun_path_text_to_int` — only for a path that begins with an expression in brackets.

## What differs for kernel code
- `state\flat` is set to 1 only at unit.lm2:42 (`ready:` of the unit that writes C; kernel code and its tests go this way). In a program `state\flat` stays 0, so the `state\flat != 0` checks above are skipped and the path is not written as C here.
- So in kernel code the walk does check the through-pointer case (HEAD :18526), and the peer's result (`Shared->link->v`, "'Shared' undeclared") means the check returned -1 or 0 for this file. Which one depends on `state_name_to_ref_lmx\structure` finding `Shared` and on `state_to_int\find`; I did not run the case, so this is not settled.
- Program side: I did not read the interpreter's path step (interpreter*.lm2); the claim "a program reads the graph" was not checked here.

## Not verified
- No run of through_kernel.lm2 (finder does not run builds).
- Exact return line of the pointer test inside state_through_to_int.
