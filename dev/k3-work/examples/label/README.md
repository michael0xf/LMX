# label: `label := name :TYPE value` among arguments (LMX_semantics 7.7; examples, 25 December 2026; over 05ae3c39d2)

The book's table of 7.7 (:1253, :1256): `step := item :int producer()` is the outer label with the complete declaration. The rule is the single declaration (grammar :836, :1154): `name :TYPE value` is one operand. Before, the reader took `step := item` and left `:`, `int` and the value as separate cells.

- `apply.py KERNELFOLDER`: `reader.lm2` (in brackets, or on the line that opened the list, the colon behind the right side of `:=` begins the declaration), `builder.lm2` (the pair behind the label is settled with that name and becomes the label's value) and `writer.lm2` (a record or a declaration on the right of `:=` is written, so the text of the graph reads back).
- The second patch `apply_line.py` (opus): one reading everywhere; a line of a body and a vertical list read it as brackets do. No line of the kernel, the tests, the libraries or the books was read otherwise (all such forms stand in brackets; mac-finder counted). On a line of its own the assignment of a declaration has no meaning yet: both roads refuse it by words. Rows: `ACCEPTANCE-ROWS.tsv`; 56 rows pass with the self-built tool, generations equal.

Checked on macOS with `deferred/apply.py`: astra `s1242/02b` gives 0 on both roads; the C of the unpatched kernel differs only by the mark; generations 2 and 3 equal; 52 rows of the reader, the writer and the calls pass. Linux not run.

Not this: `s1242/04a`, `04b` — the same call through a reference with a signature (form 4).
