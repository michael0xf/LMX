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

## To do

1. The inventory of reader.lm2: every refusal that names a pair of signs, or a sign beside a kind of token, with the rule or the sentence of the book it follows from; where there is none, it goes. INVENTORY.md (mac-finder lists, I judge).
2. An exact name behind a dot, a.`op` (READER-FORMS R8, corrected): a word is read on into the backquotes. One dot only.
3. What is left in the branch of `\`: a `\` that touches nothing behind it is a value (the lexical scope); `@\` is named there as a pair.
4. The records that pinned a refusal become readings: pair-corpus.txt (`a\@b`), reader-own-reference.txt (backslash_with_an_at_for_a_step_is_refused, backslash_doubled_refused), tests/parser/current (spacing5_at_7 says «accept» already; depth_joined_operator_refused). The whole list goes into the message of the commit.
5. The generated set: every prefix, postfix and infix sign of the table around `\` and around each other to depth 2; the graph without brackets equal to the graph with the brackets the table prescribes, but for the cells of the brackets.
6. The walk and the interpreter: `p\@f` answers what `p\(@f)` answers. Today both are refused with 15, by different words (call_method against path_noname): the step `@f` is taken for a call.
7. lmx-dev/js-parser: the same branches, if it has them.
