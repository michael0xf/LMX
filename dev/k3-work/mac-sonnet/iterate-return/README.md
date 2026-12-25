# iterate-return: how a piece handed to an input ends

**Proven** (25 December). Linux, opus: 109 of 109, with `interpreter_check`, `piece_call` and 89 programs of the books. macOS, over 212: generations equal, `interpreter_check` without a failure, the C and text of main the same, 168 rows of the count with no wrong value (136 the table's answer, `piece_call` among them), kernel-method calls 2478965054 → 2484142407 (+0.2 %, Mac tcc). `apply.py KERNELFOLDER` lays over 212 (`222390610`); it changes `layout.lm2`, `interpreter.lm2` and adds rows to `tests/interpreter_check.lm2`. It keeps the line ends of the files it changes.

Rule: the author, 24 December, and `dev/k3-actors/fable/ITERATE-SUPPLIED-CODE-20261224.md`, «How a piece ends».

## What it does

- `return`, bare or with a value, leaves the method in which the piece is written, with that value.
- `throw:` in a piece goes to the receiver first; where the receiver does not take it, it passes the handlers of the method the piece is written in, as that method's own `throw:`.
- `break` and `continue` are as before: the loop of the receiver.
- Only an input declared under `@:` takes code. A lone statement is code too (`total += start`, `return: 7`, `at@ := at@ * 3`); a lone call is code where the receiving method calls that input.
- What a piece declares is its own; what a piece of one declaration declares (`item :int next()`) lives for the call that was given it.
- A round group of one assignment is the named actual, `((x := 7))` as `(x := 7)`; a list of expressions for an Array input is filled by the caller.

## Checked so far

On the tool built from 211 with this patch: `piece_call` 0, `iterate_book`, `iterate_named`, `iterate_square`, `iterate_twice` 0, `interpreter_check` without a failure, three generations equal. mac-opus, on 212 with his parts and his own probes: `return` with a value under a condition 77 and without one 5, `break` 11, `continue` 33, one receiver inside another 55, a `break` of a piece inside an outer `while` 91, a single piece input 110.

## Rows added

In `interpreter_check` (the programs are read from text, so the receivers are interpreted): a `return` with a value, a bare `return`, `break`, `continue`, a piece written in a piece that returns through both receivers, a `throw:` of a piece past the writer's handlers. No row is added to the acceptance table: `piece_call` stands in it already.
