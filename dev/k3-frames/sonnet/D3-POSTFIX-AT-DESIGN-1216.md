# D3: the postfix `@` (the dereference) in Binding, Expression, Typing and the lowerer (design note, 16 December 2026, Sonnet; for the lead's and Haiku's reading before any code)

The census of `lower_draft` on the S7+S8 tree (`2a3ed814b`, 1283 of 1872 methods lowered, 589 refused) has one rule behind most of what is left: **the language writes a dereference as a postfix `@`**
(P3-BINDING.md: «Разыменование записывается постфиксным `@`, а взятие адреса — префиксным `@`. `@p@` означает `(@p)@`»; L1_spec 19), and **three places know only the prefix `@`**. The lead's split of
16 December: E7 and E17 mine, B1 Haiku's, and since they are ONE rule, one of us implements it. This note says what the rule is, where each of the three symptoms comes from, and a design in which the
three parts are one change. Nothing is coded. Everything below was read in the tree of main `4c5b3a0e0`; no part of it was run.

## 1. The numbers (census after S7+S8, 589 refused methods)

| rule | methods | the form it stops at (the census examples) | what is missing |
| --- | ---: | --- | --- |
| **B1** | 206 | a WORD with the `@` glued behind it: `original_axis@ := 17U`, `value@`, `out_count@ := bytes`, `result@ := 42` | Binding looks up the whole word `value@`, which names nothing (the same step it already takes for an index, `a[`, it does not take for a glued `@`) |
| **E7** | 174 | an operation after a GROUP and its `@`: `(cast: (@int) slots[0])@ != 5` (at `!=` 13, `=` 11, `:=` 14 of the 40 listed), `(fields\graph)@ != work`, `(roots\owner)@ = 0` | the sign `@` has only the prefix use in the table of signs, so after a value it is taken for a prefix operation that waits for its operand, and the next infix sign finds no left operand (E7: too few operands) |
| **E17** | 89 | a cast or a return whose last operand ends with `@`: `(cast: (@KernelArena) (roots\canonical)@)` (at `cast` 33 of the 40 listed), `return: (fields\count)@` (at `return` 7) | the same: `@` is a third root of the list of the cast, which wants two (the TYPE and the value), or a second root of the return, which wants one |
| | **469** | **= 79.6% of the 589 refused, 94% of the upstream front (497)** | |

The census of the sources (counted by a script over `kernel/*.lm2` and `tests/*.lm2`, strings and comments left out): **1543** postfix `@` after a group, `(x\y)@`; **798** after a word, `x@`; **0** doubled
(`x@@`), **0** before a step (`x@\y`). The prefix `@` before a group, ` @(`, stands 129 times and **never right after a value** (no occurrence of the pattern «value, space, `@(`»), so it cannot be taken for
a suffix of what stands before it.

## 2. What exists

- The sign table (`Expression binding_to_ref_walk`, expression.lm2 line 95) has one row for `@`: `Operand\uses\prefix`, priority 0, threshold 140, kind `address`. The rows of `++ --` are the model of a sign with
  two uses: `Operand\uses\prefix | Operand\uses\suffix 150 0 140 Expression\kinds\increment`. The comment above the row of `\` already says «the step of a path, and the dereference of what follows it, bind as
  the suffixes do, and tighter than every prefix».
- The use of a sign is decided by its neighbours, not by spaces (`Operand left_right_allowed_to_int usage`, operand.lm2): a value on the left and a value on the right with the infix use allowed is infix;
  a value on the left and the suffix use allowed is suffix; a value on the right is prefix. «Formatting is never kept» (the author), so adjacency cannot be used and is not.
- Typing types a suffix node as what its argument is (`Typing suffix`, typing.lm2 line 352: a copy of the TYPE of the left side, which is right for `++`), a prefix `@` as the pointer to it (`prefix`, kind
  `address`, `pointered`), a step as the target (`target`).
- The lowerer writes a suffix node as `(` argument `)` and the sign (lower.lm2 `form = Expression\forms\suffix`), which is the L1 text of a dereference, `(p)@`; a word is written by its spelling, so a glued
  `value@` of a local is written as it stands, and a place of the DATA is written by `Lower job_slot_result_holder_to_int place`.
- Binding resolves the word of an index, `a[`, by taking the `[` off before the lookup (`walk_slot_word_to_int resolve`, mode 2). Nothing does it for a trailing `@`.

## 3. The design: one rule, three small parts

**The rule.** A dereference is a postfix `@`. Where it is written after a group it is the atom `@`; where it is written after a word it is the last character of the word's atom. Either way it is the suffix
`@` of what stands before it, binds as a suffix (150), and its type is the target of the TYPE of its argument.

1. **Groups (E7 and E17): one row of the sign table.** `@` gets the suffix use besides the prefix one: `Operand\uses\prefix | Operand\uses\suffix`, priority 150, threshold 140, kind `address` kept
   (the consumers tell the two uses by the form of the node: prefix is the address, suffix is the dereference). The rule of `usage` then does what is needed with no new code: `(g)@ != 5` has a value on the
   left and an infix sign on the right, so `@` is a suffix; `@(g)` after an operator has no value on the left, so it is a prefix. The only reading that changes is a bare `@` that stands between two
   values, `a @ (b)` or `a @(b)`, which now reads as `(a@)` and `(b)`; there is none in the sources (checked above).
2. **Words (B1): the word the lookup sees is the stem.** In `walk_slot_word_to_int resolve`, where the `[` of an index is taken off, a trailing `@` is taken off too (one, the sources have no more), and the
   stem is looked up; the result is bound at the slot of the atom as for any word. The node stays ONE operand node, and what makes it a dereference is the spelling of its own slot, which Typing and the
   lowerer read.
3. **Typing: the dereference is `target`.** `Typing suffix` keeps copying the TYPE for `++ --` and takes the target for kind `address` (the pointee of a pointer); the operand of Typing takes the target
   once more where the spelling of the slot ends with `@` (the word case). A target that does not exist (the argument is no pointer) is the refusal the step already gives.
4. **The lowerer.** A suffix node is already written `(argument)@`. A word with a glued `@` is written as it stands where it is a local or a field; where it is a place of the DATA the access to the place
   is written by `place` and the `@` after it (the same append the plain operand will need in S8's index writer: one line each).

Why not split the word into two nodes in the grouper (an operand node and a suffix node over one slot)? It is the more uniform form, but the table of signs finds a sign by the text of the slot, which for
`value@` is no sign; it would need a field on the node and a change in every consumer that asks for the sign of a node; and no field makes more than two nodes now. The design above changes the table, one line
of the lookup, one case in Typing, and one append in the lowerer.

## 4. What the three symptoms become

- B1 (206): the word `value@` resolves to `value`; the operand is typed as the target of its TYPE.
- E7 (174): `(g)@ != 5` is a suffix node and an infix node over it; `(g)@ := v` is an assignment to the dereference of a place, which the lowerer already writes as `\(f\p) := 3` or `(cast: ...)@ := v`.
- E17 (89): the roots of the cast are `(TYPE)` and `(value)@`; the return has one root.

Each of these methods will then reach the next layer, which is unknown (the rules behind them), so the census after this change, not this table, says how many of the 469 lower.

## 5. Risks and the tests

- A bare `@` between two values changes its reading (§3.1): none in the sources, and the reference of `tests/expression.lm2` pins every grouping: its cases for `@` get the suffix twin.
- The threshold of the prefix `@` (140) against the suffix (150): `@p@` groups as `@(p@)`, the document says `(@p)@`; both are the same value for every pointer (the address of the pointee is the pointer, the
  dereference of the address of a pointer is the pointer), and nothing in the sources writes `@p@` in this order; the test pins the reading that the table gives.
- Cases: in `tests/expression.lm2` the groupings `(g)@ != 5`, `(g)@ := v`, `f((T) (g)@)`, `@(g)` and `a := @(g)`; in Typing the TYPE of `(p)@` and of `p@` for `p :@int`; in `lower-run-reference.txt`
  `deref_word_local` (a local `p :@int` and `p@`), `deref_group_place` (`(lm_s place)@`), `deref_assigned` (`p@ := 9` through the address of a local, as `indexed_input_written_through`), with values.

## 6. Who

The three parts are one change: a table row, one line in Binding, one case in Typing and one append in the lowerer, with their tests. Haiku's tree is open on `binding.lm2` and `expression.lm2` (f1 and the
registry), so nothing is coded before his publication. Proposal: the same agent does all four and one gate checks them, because the word case (B1) and the group case (E7, E17) share the Typing rule and the
test cases. I am free now and have read all four places; if Haiku has started on the Binding line, he takes parts 2 and 3, I take 1 and 4, and one commit is made of the two.
