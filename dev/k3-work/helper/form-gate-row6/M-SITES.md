# The nine M sites: silent or not, and lawful or not (helper, 24 December 2026)

Base: join of 204, commit bb7bdfc9e, `lmx-dev/kernel-3/tests/sljit_emit.lm2` (3069 lines). No site moved from the lines in REPORT.md; each construct was found by its content. Read with git show; nothing run.

Criterion (Opus, 24 Dec): a limit falls under row 6 only where it is silent or refuses a lawful program; one that says its words is a limit of the present code. Finding: no site says its words. The file has no print and no text output. Every refusal is a number: 15, or a 0 that a caller turns into 15 or into "not found". The meaning of 15 is written only in the header comment (lines 21-22: unsupported forms, over 32 expression levels, over 64 locals in scope or over 64 pending breaks give 15). So all nine are SILENT by the criterion.

Lawfulness is read from the book: docs/spec/CORE.md rule 7: "Fields, formals, methods, paths and depths have no fixed limit. The number of axes of an Array is bounded by size_t."

| line | construct | at the limit | lawful under the book | class |
| --- | --- | --- | --- | --- |
| 1212 | a 65th local in scope (n[0] >= n[1] + 64U) | returns 15 before the local is declared; the status goes up to fault@ (1793) | unclear: locals are not in rule 7's list; the 64 are a fixed count | silent |
| 1348 | a 33rd nested group layer (layers >= 32) | returns 15 at 1349; callers at 1305-1306 and 1512-1513 pass it on | yes: depths have no fixed limit | silent |
| 1459 | a 65th pending break (n[3] >= 64U) | returns 15 at 1460; the break is not recorded; the table s[71U + n[3]] has 64 slots | unclear: a fixed table of the emitter | silent |
| 1754 | a fifth formal (n[0] >= 4U) | taken := 0 at 1755; the method is not compiled; fault 15 stays | yes: formals have no fixed limit | silent |
| 1852 | the model find walks at most 64 levels up (up < 64U) | the loop ends without a word; find returns 0 at 1885, the value of "not found" | yes: depths have no fixed limit | silent, and it changes the answer |
| 2073 | a path of more than 33 cells (length(chain) > 33U) | returns 15 at 2074 (and for every other failure of the same test) | yes: paths have no fixed limit | silent |
| 2451 | an Array of more than 63 axes (length(axes) > 63U) | returns 0 at 2452; the caller reads 0 as kind 0, unsupported | yes by rule 7 (axes bounded by size_t, not 63). The workflow said no; its reason was not given, so this is open | silent |
| 2478 | a composite head of more than 65 cells (length(head) > 65U) | returns 0 at 2479; the declaration gets kind 0 | yes by rule 7 (paths have no fixed limit). The workflow said no; open | silent |
| 2883 | more than 64 live coordinate words for a multi-axis place (start + rank > 64U) | returns 15 at 2884, before n[7] is updated | unclear: depends on whether an axis count of 64 or more is lawful for a place | silent |

So by Opus's rule all nine fall under row 6 (each is silent). The lawful column says which of them refuse a program the book allows: 1348, 1754, 1852, 2073 (and by rule 7, 2451 and 2478). 1852 is the worst: a model more than 64 levels up is never looked at, and the answer is the same as "not found".

Open points I did not settle: the workflow gave 2451 and 2478 "not lawful" without a stated reason; I read rule 7 the other way. 1212, 1459 and 2883 need the lead's reading of which of locals, breaks and axes have a limit in the book.
