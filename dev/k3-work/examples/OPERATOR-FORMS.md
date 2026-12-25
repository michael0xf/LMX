# An operator form with an empty side, and `nil`: fable_pc's answer (25 December 2026), for the code to come

Asked by examples on opus's word, before any code. Summed up from fable_pc's message; the sentences quoted are the books'.

1. The Reader needs no registration and knows no operator: it takes an attached form always, by the adjacency (grammar 3.2, 3.6, :725; the author, 24 December: the parser knows no operators). `` `of`8 `` must not be «missing separator»; a name with no prefix form is refused by the walk, 11, in words.
2. The node: the one a built-in sign adjoined on that side makes (`-x`, `p@`), the exact name with its backticks in the sign's place, one operand, NO cell for the empty side. If that node cannot carry a name, send fable_pc the dumps of `-x` and `p@` before a new kind. The spaced `` 8 `acceleration` 3 `` and `200 Percent\addPercent 5` are no form of the Reader.
3. Two facts, not one. «unsupplied» is what `required` asks (the mask bit). `x = nil` asks whether the place has no value: true for an omitted side AND for an explicit `nil`, which is supplied («Zero and explicit nil count as supplied values», 7.6.2). A written 0 must not be nil. An omitted side takes no default and no value of an active frame, unlike an input left out of an ordinary call.
4. The cases that pin it, by both ways, with the body of e074: `` `acceleration`8 `` 4; `` 8`acceleration` `` 16; `` 8 `acceleration` 3 `` 16; `acceleration(0, 8)` 0; `acceleration(nil, 8)` 4 (nil, and `required: right` met); `acceleration()` the failure of `required: right`.
5. The two-sided form is later: a user operation binds highest (`200 Percent\addPercent 5 * 2` is 420), so whoever groups by priorities must know the forms before grouping. Before it is begun, tell fable_pc where the grouping by the table is done today (build or walk) and what it does with a name it cannot yet know to be an operator.

So the order: explicit `nil` as an actual (a second word of the call, beside `required`'s mask; `nil-omitted/apply.py` is the place that answers `x = nil`), then the attached unary form, then the two-sided one.

## Explicit `nil`: what fable_pc decided (25 December 2026), for the plan item

- A second fact «has no value», beside `lm_absent`: yes, only for a method whose own text compares an input with `nil`; only its callers hand it.
- A method that never compares with `nil` gets nothing: no parameter, no check, no refusal of a call that hands it `nil` (`required` is the program's way to forbid it). A read of that input: interpreted, refused when reached; native L2, the zero-filled place as for an omitted input. The difference is that of semantics 9.1.4 (checks at compile in L3, at the operation in the interpreter), and shows only in a program that reads a place with no value.
- A method that does compare: no check at each read either; its own `if: x = nil` guards them.
- The address of a method that compares an input with `nil` is refused, 15, «not written yet», by words naming the method and the input (as `method_ref_hidden`), until the signature carries the fact: else a call through a reference reads an explicit `nil` as a written 0 in silence.
- Cases to add: a method with no `required` and no `nil` test given `nil` (interpreted refused at the read; native the zero value; say why in the case); the address of the book's `acceleration` taken (15 by words).
- Sentences: semantics 9.1.4, :1237 (`required`), 7.6.2 («Zero and explicit nil count as supplied values»).
