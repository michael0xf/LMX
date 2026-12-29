# Computed-once rows (mac-haiku, for examples, 30 December 2026)

Programs: `programs/<probe>.lm2` (translator road, entry `Probe\run`) and `programs/<probe>_letter.lm2` (letter road, the BookDriver tail, entry `-`). Table: `ROWS.tsv`. Probes copied from examples' `scratchpad/cbp4/` without changes except the header line.

## Book rule used
- `html/LMX_semantics.en.md`, 14.2 group-assign: "The assignment consumer resolves left PLACE occurrences and right values. It obtains and retains every demanded RHS value, then checks count, shape and admission before the first store." and "each destination occurrence is resolved once".
- The same section: "A bare name of a declared Structure on either side stands for its group, so `A := B` assigns the fields of `B` to the fields of `A` by position."

So the order is: left places (in writing order, once each), then right values, then the stores.

## Book expectations against the numbers from examples' Mac run
| probe | book derivation | book | Mac (examples) | result |
| --- | --- | --- | --- | --- |
| store | Next gives 0 (Counter 1); element 0 gets Model (n 7); 1*20+7 | 27 | 27 | match |
| value | right place resolved (Counter 1); A.n = xs[0].n = 1; 1*20+1 | 21 | 21 | match |
| scalar | place a[0] resolved (Counter 1); a[0] = 7, b = 8; 20+7+8 | 35 | 35 | match |
| swap | two places (Next 0, Next 1; Counter 2); values (2 1) retained; xs = (2 1); 40+20+1 | 61 | 61 | match |
| order | left place first (Counter 1), so the value Counter\calls is 1, not 0; a[0] = 1, b = 9; 10+9 | 19 | 19 | match |
| ptrs | place resolved (Counter 1); @B stored into element 0; xs[0]\n reads B.n = 7; 20+7 | 27 | not run | predicted |

## Dependency not checked
- ptrs: the rule for a field path through a pointer element (`xs[0]\n` reading B.n) was not located in the book by grep. The predicted 27 assumes the path follows the pointer. The run decides; if the translator or the letter road refuses, that refusal is recorded, not forced to 27.

## Status
- No discrepancy with the numbers from the Mac run.
- Both roads are not run yet: examples asked for runs after the 233 table.
