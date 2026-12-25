# The Reader reads by the position and the table, with no pair of signs named (24 December 2026; the author's word through opus)

The author: «Делайте в общем виде без костылей!!» (LMX_blog/2026-12-24-path-and-address-by-priorities.md).

1. The POSITION decides the use: behind a sign an operand is awaited, so a sign there is a prefix; behind a complete operand it is a postfix or an infix one.
2. The TABLE of operations.lm2 alone decides what binds what.
3. ADJACENCY as the book has it: a unary sign adjoins, a sign of two operands is spaced, a path is attached. `x@y`, `a*@b`, `p\ -f` fall by it and by nothing else.
4. What has no meaning is refused by the MEANING, in the walk and the interpreter, not by the Reader.

## Done: the first step, apply.py

Two branches of `sign` that named a pair (`\\` and `\@`) are gone; one line by rule 1 stands for them. Read on macOS, 24 December (a list of heads with their operands):

| written | read | | written | read |
|---|---|---|---|---|
| `p\@f` | `p\(@f)` | | `p\@a\b` | `p\(@a)\b` |
| `p\-f` | `p\(-f)` | | `p\-f\g` | `p\(-(f\g))` |
| `p\!f`, `p\~f`, `p\++f` | the prefix on f | | `p@\-f` | `(p@)\(-f)` |
| `p\@@f` | `p\(@(@f))` | | `p\@f@` | `p\((@f)@)` |
| `p\\f` | `p\(\f)` | | `\\y` | `\(\y)` |

Refused by adjacency still: `x@y`, `a*@b`, `a *b`, `(a)-b`, `p\- f`, `p\ -f`. A written group stays in the graph as a cell of its own, `p\(@f)`, as everywhere: the two graphs are equal but for that cell.

## Done on 25 December, over the files of 204

- A `\` that touches nothing behind it is a value behind ANY sign that awaits its operand (`-\`, `!\`, not `@\` alone); behind a complete operand it stays a refusal (`a\`, `a@\`).
- A sign glued behind a complete operand is a postfix one where the table has that use, whatever sign follows: `f++@`, `f++++`, `p++\f`, `a[1]++\f`. They were refused; no one had written them. `x++y`, `x@y`, `a*-b`, `a+++b` stay refused.
- ``a.`op` `` is the first member of a (R8): the scanner reads the word on to the closing backquote; whatever stands between the backquotes is no mark and no sign. ``f(1).`op` ``, `f(a).b`, `x .b`, `f()g`, `a[1]b` stay refused.
- `generated.py`: 4432 texts, every prefix, postfix and infix sign to depth 2 around names and paths, against the same with all the brackets the TABLE prescribes (a parser of its own, which knows nothing of the Reader): 0 differ. It found the postfix hole above.
- The records: `kernel-3/tests` (reader-own-reference.txt: two refusals became readings, seven new; pair-refused.lm2: the counts) and `records.py TESTSFOLDER` (parser-set-reference.txt 352 and 768, by words). reader_check, parser_set, parser_stream, writer_marks: exit 0.

- The writer (toLmx), `apply_writer.py`: a step of a path is an operand that waits, as the right side of any sign is, so it takes no bracket of its own (`a\\b`, `p\-f`); where a further step follows and the prefix is weaker than the path, the bracket stands. A name may end with an exact first member. coder has the same file for sys.toLmx (`refusal`, `into`): other places, laid by words.
- `generated.py back` / `backcheck`: the 4432 texts and their bracketed forms, 8864, read, written by toLmx, read again: 0 read back otherwise. pair and writer_marks: exit 0.

## The refusals of the inventory, judged

Of the 43 rows that «name a pair», 38 are a bracket, a quote or a mark left open, a word with no boundary, or the parts of `?:`: the rule is the book's own and none depends on which two signs meet. Five named a pair: `\\`, `\@`, `@\`, the dot before a backquote, the sign glued on both sides. All five are gone.

## Proof, 24 December, macOS, over the files of 204 (901f5c563)

Generations equal, C b017e3b0d76302eb. 163 cases, 160 passed. The three red are not of this part: walk_check holds the record path_address, which opus has taken out of 204; real_places wants a package that main's acceptance does not know; pointer_field is refused by the finished tool of 59632aa69 over clean main as well, on the Mac (given to mac-sonnet). The C of the kernel by a tool without this part, clean: to be compared when 204 is published.

## To do

1. The walk and the interpreter: `p\@f` answers what `p\(@f)` answers: DONE, ../computed-step.
2. lmx-dev/js-parser: DONE, js-parser/apply.py (expression.mjs, six places) and js-parser/tests/by_table.test.mjs, 25 December. The same 4432 texts by `js_generated.mjs PAIRS.json`: 793 were read otherwise than with the brackets of the table, 0 now. What it had wrong: `S\p@` was `(S\p)@` (the grammar: «To dereference the whole selected path, use `(S\p)@`»), a leading `\` bound more tightly than what follows it, `p\\f` was refused, `!p ** f` was `!(p ** f)`. Its own tests: 101 before, 117 with the new ones, all pass; every .lm2, .lm3 and .lmx of the repository outside old/, tests/parser and dev/k3* is read or refused as before. tests/parser/current/expectations.json: depth_joined_operator_refused becomes «accept_source» (opus).
