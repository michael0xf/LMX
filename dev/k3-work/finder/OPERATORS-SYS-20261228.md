# sys.operators, operatorPriority, user operators (finder, for coder, 28 December 2026)

Read-only. Quotes are short; the full sentences are in the cited lines.

## 1. Grammar and semantics

| rule | where | quote |
|---|---|---|
| The operator form is registered explicitly; DATA supplies the arguments | html/LMX_grammar.en.md:788 | "the binary form `Percent\addPercent` is explicitly registered in `sys.operators`. Registration supplies the form; ordinary DATA supplies its arguments" |
| The common type `T` is supplied automatically in operator notation and in an ordinary call | html/LMX_grammar.en.md:805 | "The common type `T` is supplied automatically in operator notation and in an ordinary `Percent\addPercent(200 5)` call." |
| Registration sets the sides and priority; a DATA field `operatorPriority` does not | html/LMX_grammar.en.md:805; html/LMX_semantics.en.md:621; html/LMX_semantics_guide.en.md:340 | "Registration sets the sides and priority; a field named `operatorPriority` does not." / "An `operatorPriority` field in DATA does not make a method an operator." |
| User operations have the highest precedence class | html/LMX_grammar.en.md:805; html/LMX_semantics.en.md:551 and :621; html/LMX_semantics_guide.en.md:340 | "The user operation has the highest precedence: `200 Percent\addPercent 5` first yields `210`, and multiplication then gives **420**." / "User operations occupy the highest expression-precedence group; address, dereference, call and path attachment retain their structural rules." |
| The record of `sys.operators`: `operation :@` (the method's address), `template :lmx` (the form Structure) | html/LMX_semantics.en.md:623; html/LMX_semantics_guide.en.md:342 | "A storage record in `sys.operators` contains `operation :@`, the ordinary method's address, and `template :lmx`, a reference to its form Structure." |
| Template fields `left :int`, `right :int`: 0/1 prefix, 1/0 suffix, 1/1 two-sided, 0/0 not an operator | html/LMX_semantics.en.md:623; html/LMX_semantics_guide.en.md:342-344 (table) | "Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator." |
| Several registrations per method are allowed; automatic type and depth arguments are not operand sides | html/LMX_semantics.en.md:623 | "One method may have several registrations. Automatic type and depth arguments are not operand sides." |
| The operators are registered and compiled before the graph that uses them is built | html/LMX_semantics.en.md:621 | "The operators of an expression are registered and compiled before the graph that uses them is built: the builder finds them in the operator table." |
| Grouping to the right operand explicitly | html/LMX_grammar.en.md:805 (end of the sentence) | "To apply ten percent, group the right operand explicitly: `200 Percent\addPercent (5 * 2)`." |
| The method and its operator form use one implementation | html/LMX_grammar.en.md:788 | "A method and its operator form use one implementation." |

The grammar's `Percent` example is the same as the book programs s0618/01a and 01b (see 2).

## 2. Book programs that use a user operator

| program | line | expected (CHECKS-225-all, expected_221) | note |
|---|---|---|---|
| dev/k3-work/astra-web/books/s0618/01a.lm2 | `return: 80 Percent\addPercent 5` | 84 | the infix form; 84 = 80 + 80*5/100 |
| dev/k3-work/astra-web/books/s0618/01b.lm2 | `return: Percent\addPercent(80 5)` | 84 | the same method in the call form |
| dev/k3-work/astra-web/books/s0618/04a.lm2 | `` return: `acceleration`0 `` | 7 | a backtick exact name (unary attached, form of `acceleration`) |
| dev/k3-work/astra-web/books/s0618/04b.lm2 | `` return: `acceleration`0 `` | refused: required for the omitted left operand | |
| dev/k3-work/astra-web/books/s0618/05a.lm2 | `` return: `acceleration`8 `` | 4 | |
| dev/k3-work/astra-web/books/s0618/05b.lm2 | `return: 8`acceleration`` | 16 | |
| dev/k3-work/astra-web/books/s0618/02a.lm2 | `Select\get(T := type(x), n := x)` | 6 | not an operator; the call form of a selector with a TYPE input |
| dev/k3-work/astra-web/books/s0618/02b.lm2 | `Select\get(n := x)` | refused: no source for the input T | |
| dev/k3-work/astra-web/books/s0618/03a.lm2, 03b.lm2 | `Select\testType(i d)` / `(d d)` | 0 / 1 | |
| dev/k3-work/astra-web/books/s0618/06a/06b, 07a/07b | `(cast: (int) (2 * n))`, `(2 * answer)` | 11, 10 / 10, 11 | casts, not user operators |
| dev/k3-work/astra-web/books/STATEMENTS.tsv | rows s0618 | — | the statement table lists the program rows |
| lmx-dev/kernel-3/programs/root_unresolved_dot_known.lm2:5 | `at :size_t length(sys.operators)` | — | a program that reads the length of the operator table (not a book) |

Book programs under lmx-dev/kernel-3/programs/book: no `sys.operators` (grep returned none).

## 3. What the kernel already has

- lmx-dev/kernel-3/kernel: no line contains `sys.operators` or `operatorPriority` as code (grep over kernel/*.lm2 returned none).
- kernel/operations.lm2:722: the comment on the table of signs: "a word that is no sign: a user operator, or a value" (the table of signs gives a head's row, 0 where none).
- kernel/walk.lm2:7814: a comment on `nil` for a side not given by a user operator: "what reads it is not written yet".
- tests/nil_omitted_again.lm2:4, tests/nil_zero.lm2:4: the rule that only a registered form omits a side; these tests cover `nil` sides.
- kernel/fold.lm2:5: a comment that user operations are not folded.

Not checked: the translator's code that reads the operator table (the builder, the walk) for `sys.operators` by name; the grep of kernel found no such name, so the reading may go through `sys.operators` as a value (`Records`, `Names`) and was not traced.
