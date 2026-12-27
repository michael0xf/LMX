# sys.* operators and a written literal as the operand (reading only, checkout main at e9c68e2ae)

## 1. The operators (lmx-dev/kernel-3/kernel/sys.lm2)

The group `sys:` declares its formals once, at lines 167-169: `arena :@KernelArena`, `operand :@KernelLmx`, `return: @KernelLmx`. Methods without their own formals inherit them.

| operator | formal of `operand` | where | literal as operand |
|---|---|---|---|
| fromLmx | `:@KernelLmx` (group, 168) | 174-177 | not the array route (see 2); meets the route check at walk.lm2:28095-28097 |
| toLmx | `:@KernelLmx` (group) | 181-187 | a Structure goes in and the text comes out; a literal is not a meaningful operand |
| thread | `:@KernelLmx` (group) | 191-194 | same class as fromLmx |
| endturn | none (no operand) | 195-199 | not applicable |
| translate | `:@KernelLmx` (group) | 202-206 | same class as fromLmx |
| compile | `:@KernelLmx` (group) | 208-212 | same class as fromLmx |
| priority | `:[]char` (own, 219) | 217-242 | accepted by the array route: it is the char Array of the formal |
| capacity | `:@KernelLmx` (own, 246) | 244-253 | same class as fromLmx |
| resize | `:@KernelLmx` (own, 257) | 255-264 | same class as fromLmx; the second argument is the count |
| reserve | `:@KernelLmx` (own, 268) | 266-275 | same class as fromLmx; the second argument is the count |

The rows of "same class as fromLmx" are not confirmed by a run. Nothing was executed; the answer comes from the walk code.

## 2. The literal path (lmx-dev/kernel-3/kernel/walk.lm2)

- Routine `state_slot_literal_to_int`: line 30716. Its checks that refuse a literal (return -1): line 30759 (the field is not record or literal, and `sys.name` does not apply) and line 30763 (the element is not `character`).
- The check of an actual against an Array formal: lines 28046-28063. The branch that calls the literal routine is at 28049 (`wanted_array != 0 && array(wanted_array) != 0 && pointer(wanted_array) = 0`); the call is at 28057.
- **Where the literal passes by:** when the formal is not an Array, or is a pointer, the condition at 28049 is false. The whole branch (28050-28063) is skipped, so `state_slot_literal_to_int` is never called. The actual goes on to the formal model at 28078-28085 and then to `routed_into` at 28095. If no route exists, it is refused at 28097: "the conversion table has no route from the TYPE of the actual to the TYPE of the input". Whether a route for a char Array into `@KernelLmx` exists was not read in the conversion table; this is the open point.

## 3. Counts

Acceptance table `tools/lmx_dev/acceptance_cases.tsv` (2187 rows; test files found for all rows, in lmx-dev/kernel-3/tests or programs):

- rows with a written literal as the first operand of an LMX-valued operator: **0**;
- rows with a literal first operand of `priority`: **7** — lines 726 (sys_priority.lm2), 1461 (interpreted_priority), 1863 (rule_s0293_01a), 2090 (rule_s0732_01a), 2091 (rule_s0732_01a_interpreted), 2167 (s0293_01a), 2168 (s0293_01b);
- rows whose test file uses an LMX operator at all: 148 (in 147 files);
- rows whose note names an LMX operator: 42 (for example lines of pair, arrays_growth_*, translate_asked, refused_rows_a-d).

Book programs `dev/k3-work/astra-web/books/` (764 .lm2 files; the program table is `dev/k3-work/haiku/otherwise/CHECKS-224.tsv`, 764 program rows):

- programs with a written literal as the first operand of an LMX-valued operator: **0**;
- programs with `priority` and a quoted operand: **2** — s0726/01a.lm2:5 and s0726/01b.lm2:5;
- programs that call an LMX-valued operator with any argument: **16** — s2113/02a.lm2:5, s2113/02b.lm2:5, s2113/03a.lm2:5, s2113/03b.lm2:5, s2207/01a.lm2:6, s2207/01b.lm2:6, s2327/01a.lm2:5, s2327/01b.lm2:5, s2986/01a.lm2:8,14, s2986/01b.lm2:8,14, s3001/01a.lm2:5, s3001/01b.lm2:5, s3320/02a.lm2:5, s3320/02b.lm2:5, s3387/01a.lm2:8,15, s3387/01b.lm2:8,15 (the operands are variables `text`, `bytes`, and `@Document`/`@Order`; the literals are counts, for example `sys.reserve(a, 12)`).

The estimate of 41 was not reproduced. The nearest count is 42 (note-level rows, not literal operands). The rows that match the strict condition are 0 in the acceptance table and 0 in the books; the only literal operands are the 7 `priority` rows and the 2 book programs for `priority`.
