# The order of evaluation in the C we write (fable_pc, 20 December 2026)

**WITHDRAWN on 20 December 2026 by the author's word.** The author did not order the requirement this page stands
on: «я не знаю кто это придумал, я ничего такого не требовал. Если Си такого порядка не знает то требовать зачем-то
такой порядок -- жестокая архитектурная ошибка». So LMX requires no order of evaluation that C does not define. No
sequence operator enters L1, no temporaries are written, and the sentences of the documents that state such an order
are corrected. The page below is kept only as the record of what was withdrawn; nothing in it is to be built.

Asked by Opus. Paper only. **D** marks a derivation of mine. `H` is `html/LMX_semantics.en.md`.

## 1. What the documents order

| What | Sentence | So |
| --- | --- | --- |
| the actuals of a call, labelled or not, and of a C door | "Demanded actual expressions run once in written order. Each value is received before the next" (`H:1161`); "The mapping of argument names to positions preserves evaluation order" (`H:3754`); doors: `H:3368` | written order, each value received before the next expression starts |
| the operands of an operation, `g() + h()` | "Each reached operation occurrence runs once during one dynamic evaluation. Its consumer receives the retained result, not a later reread of a place that may have changed." (`H:565`); "Argument evaluation uses LMX's reached order, independently of C's unspecified operand-order cases." (`H:567`) | left before right; the sentence names C's open cases itself |
| an index, `a()[b()]` | the same two: an index is an operation of two operands (**D**) | the Array, then the index |
| the two sides of `:=` | "The assignment consumer resolves left PLACE occurrences and right values. It obtains and retains every demanded RHS value … before the first store … each destination occurrence is resolved once." (`H:2315`) | the place, then the value, then the store: in `a[i()] := g()` first `i()`, then `g()` |
| a plain read beside a call | `H:565` again: "not a later reread of a place that may have changed"; "`v := v + 1` reads the prior v" | in `f(x, g())` the call receives the `x` of before `g` |
| `&&`, `||`, a conditional | "Logical operations retain short-circuiting" (`H:567`) | C orders these itself; nothing to add |

## 2. The form

The values are received at the place of the call, inside the expression, as you said. C has one tool for that, the
comma: `(lm_t1 = g(), lm_t2 = h(), f(lm_t1, lm_t2))`. It stands in a `while:` condition, on the right of `&&` and in
a branch as any expression does, and runs each time the expression is reached.

**The walk makes it, not the writer of C (D).** The walk holds the TYPE of every operand and knows which operand
holds a call; the writer of C holds neither. So L1 says the order openly, and what L1 says is what C does:

- the temporaries are locals of L1, `lm_tN :TYPE`, declared at the head of the method, with the TYPE the walk gave
  the operand (for an actual, the TYPE of the input that receives it: that is "received");
- L1 gets ONE machine operator beside `sys\c\zero`, a sequence: its operands run in order and its value is the last
  one. The writer prints it as the comma expression of C. The name is ours to choose (L1's semantics are ours).

An operand that must be kept and has no TYPE in the walk (an expression of a C door) is refused with a note.

## 3. When it is needed

Sort every operand of a call, an operation, an index or an assignment into three kinds:

- **S**, safe: a literal; a read of a local or a formal of this method whose address the method never takes; an
  operation of such. No call can change it, because a callee reaches a place of the caller only through a pointer.
- **R**, a read that a call could change: through a pointer (`p\field`, `a[i]`, `p@`, a hidden place of an owner), of
  a local whose address is taken, of a graph place, of a variable of C (`c.name`).
- **E**, an effect: a call, an assignment, `++`, `--`.

The order can be told apart only between an **E** and another **E** or **R**. So: no E, nothing; one E and the rest S,
nothing: `f(x, g())` stays as it is where `x` is a plain local, and that is your question 3. Otherwise every R and E
operand but the last one is received into a temporary, in written order; the S operands stay in their places.
`f(p\count, g())` becomes `(lm_t1 = p\count, f(lm_t1, g()))`.

## 4. The cost

One local and one assignment for each kept operand; no call, no branch, no memory. The usual line of the kernel,
`f(arena, G\h(arena slot), x)`, has one E among plain locals and is not touched. What will be touched most is a read
through a pointer before a call, `f(state\arena, g(state))`. I did not count them. The walk can: the number of
sequences and of temporaries per unit, printed once for the tool's unit, says what it costs before anyone argues.
The generations must stay equal, and the first case is the one that is wrong today: two calls that print, as two
actuals and as the two sides of `+`.
