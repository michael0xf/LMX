# SLJIT census (haiku's request; finder reads, changes nothing)

Base: main at the checkout's `git pull --ff-only` (68c9b4e14 when read). Read only.

## Files
- `sljit_15_16_sites.tsv` — 159 places in lmx-dev/kernel-3/tests/sljit_emit.lm2 that write `return: 15` (150), `return: 16` (6), `fault@ := 15` (1), `fault@ := 16` (2). Columns: line; text; the nearest enclosing methods (the headings above, not control words, up to three); the enclosing control form (`if`, else, while…); its condition; the comment just above; what the place gives; the next line.
- `sljit_fault_leave_calls.tsv` — the 8 calls `SljitEmit\fault\leave(s, N)` (N = -8 ×2, -1, -2, -3, -5, -9, -10). None writes 15 or 16; the value stored is N (guard codes, sljit_emit.lm2:632–640).
- `sljit_field_kinds.tsv` — the printer's cell kinds (printer.lm2:11–28) and where each is used.
- `sljit_body_formals_return.tsv` — the kind of the bits body, the formals and `return`.
- `file_and_environment.tsv` — how the kernel reads a file by path and an environment variable.
- `NOT-FOUND.txt` — what was looked for and not found.

## Counts
- By value: return 15 = 150; return 16 = 6; fault@ 15 = 1; fault@ 16 = 2; total 159.
- By form: the form is the enclosing control word, so 156 are under `if` and 3 are not under any control word (`(нет управляющей формы)`). This is weak: the refused form is better read from the method and the condition. Top methods (by site count): SljitEmit > expression > written 26; SljitEmit > statement > written 13; SljitStructures > path > address 12; SljitEmit > address > found 11; SljitEmit > binary > emit 11; SljitEmit > local > declared 8; SljitEmit > update > written 8; SljitArrays > receive > emit 8; SljitEmit > conditional > emit 6; SljitEmit > offset > emit 6.
- Top conditions: `n[4] != 1U` 5; `c.sljit_emit_icall(...)` 5; `typed@ = 0` 4; `depth >= 32` 3; empty 3; others 2 each or fewer.

## Caveats
- The "refused form" is read from the code around each place (method name, condition, comment), not from the spec. No program was run.
- The kind of the body (`bits`) is Frame (13): the basis is printer.lm2:24 and builder.lm2:287, which tests a Frame with a head word; I did not read the branch of `arena_place\field` that returns 13 for an indented block.
