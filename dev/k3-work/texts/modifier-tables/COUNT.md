# How many rows the tables of the modifiers have (mac-opus and mac-haiku, 29 December 2026)

The program is `dev/k3-work/mac-haiku/modifier-count/count_modifiers.lm2` (mac-haiku). It walks the graph of a small program made on the kernel of
232 (232K and assign-array-field), the kernel's own graph with it, and visits every Structure once.

| Word | Structures named by the word | Their direct children | Cells named by the word |
| --- | ---: | ---: | ---: |
| `const` | 64 | 64 | 64 |
| `immutable` | 104 | 118 | 104 |
| `context` | 47 | 110 | 276 |
| `required` | 2 | 6 | 10 |
| `independent` | 0 | 0 | 0 |
| `case` | 0 | 0 | 0 |
| `uninit` | 0 | 0 | 0 |

Structures in all: 399 127. Of them 398 333 stand under an `immutable`; the climb by `parent` to the nearest one takes 7.7 steps on the
average (3 062 252 in all) and 29 at most.

Checked against the sources: the kernel has 64 lines `const:` and 103 lines `immutable:`.

What this says of the form:
- a table that marks the top only has about 118 rows for `immutable`; one that marked every Structure under it would have 398 333;
- a table that marks each direct child has 64 rows for `const`, 110 for `context`, 6 for `required`;
- the question «is it immutable» costs 7.7 lookups on the average in the kernel's graph, 29 at most.

Not seen by this walk: a Structure whose `parent` is 0, so a branch under `independent` made apart. mac-haiku counts those, and three large
programs, next.
