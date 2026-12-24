# A call inside of a path, in the interpreter (24 December 2026)

Over ../heads and mac-haiku's `sizeof`: `apply.py KERNELFOLDER`, interpreter.lm2.

- `a\f(x)\field`, `f(x)\field`, `(a\f(x))\field`, read and written: the call gives a pointer to a record of `layout:` (`KernelLmx` with them), and the steps after it go on from there. A call that gives anything else is refused in words.
- The second half of a call, its method found, is a method of its own (`state_callee_actuals_labels_to_int handed`), used by a call and by a step of a path.
- A text with braces among the actuals, `same(text "struct X {")`: the reader's mark behind the text was taken for one more actual, «more arguments than the method has inputs» (l1_emit_decl, l1_emit_fn, l1_two_routes).

**Not done**: two calls in one path, `a\f(x)\g(y)`, where the first gives a Structure whose method is the second.
