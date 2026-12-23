# Tests for failures with values and for a failing call inside an expression (for mac-haiku; texts, 23 December 2026)

The design is `4-THROWS-CATCH.md`, the form of the files is that of `4-THROWS-CATCH-TESTS.md`. The code is written by texts at the same time, so today every program here is refused with 15 («throws payload», «throws expression»).
`S` is `html/LMX_semantics.en.md`, 10.3. The value of a program is worked out from the rule and never fitted to what a tool gives.

**Where:** `dev/k3-work/mac-haiku/kernel-3/tests/`; rows in `dev/k3-work/mac-haiku/ACCEPTANCE-ROWS-throws-values.tsv`; the interpreted rows in `dev/k3-work/mac-haiku/INTERPRETER-ROWS-throws-values.txt`.

The places of the values are the declarations in the DATA of the `catch` container, beside the handlers, filled in their order: «The selected catch container receives the payload in its DATA with the same argument mapping and checks used by an ordinary call» (S 10.3.2).

## A. Values

| File | What it holds | Expected, and why |
| --- | --- | --- |
| `throws_value.lm2` | `GreetingFailures`, `Greeting`, `Hello` of S 10.3.3 (block 98; `dev/k3-work/examples` has it as e098), with `return: first * 10 + second` | 12; each handler once, each call twice |
| `throws_value_taken.lm2` | the same with `first := -3`, `observed` kept in a place of the group | `observed` is -3; the second block is not reached |
| `throws_value_two.lm2` | a failure with two values of different TYPEs (`int` and `size_t`), given as expressions, `throw: Bad(value * 2 count + 1U)` | each value in its own place, in the order of the declarations |
| `throws_value_before_exit.lm2` | the value is computed from a local that the method changed just before the `throw` | the value at the `throw`: the arguments «are evaluated before the current activation is exited» |
| `throws_value_depth.lm2` | the value goes through a method that only declares the name (`throws: copy(@(Below\below\throws))`) | the outermost `catch` gets the value of the lowest `throw` |
| `throws_value_rethrow.lm2` | a handler that writes `throw: Bad(badValue + 1)`; its method declares the name; the caller catches it | the caller's place holds the value plus 1; the inner handler ran once |
| `throws_value_shared.lm2` | one `catch` with one place and two handlers, `First` and `Second`; `throw: First(5)`, `throw: Second(7)`; and a third, `Third()`, without a value | the handler that was thrown to sees its value; `Third` does not read the place |
| `refused_throws_value_many.lm2` | more values than the `catch` has places | `refused:11` |

## B. A failing call inside an expression

| File | What it holds | Expected, and why |
| --- | --- | --- |
| `throws_in_sum.lm2` | `x := read() + 1` under a `catch`, once failing and once not | not failing: the value plus 1. Failing: `x` keeps what it held (S: «The call does not return its ordinary result») |
| `throws_in_argument.lm2` | `x := twice(read())` | failing: `twice` is not called (count its calls) |
| `throws_in_two.lm2` | `x := first() + second()`, both can fail, with different names | the handler of the one that failed |
| `throws_in_condition.lm2` | `if: read() > 2` | failing: neither branch is run |

A call on the right of `&&` or `||`, in an arm of a `?:` inside a larger expression, and in the condition of a `while:` stays refused with 15 for now: one file, `refused_throws_while.lm2`, for `while: read() > 0`.

## Done looks like

- Every program is accepted by the parser (`check_file`, phase syntax), and today's tool refuses each at the form it is about and at nothing before it.
- A control for each program that runs, as before: without `throws`, `throw`, `catch`, with an ordinary `if:`.
- A sentence of the book that gives another value than this page is a find: write it to texts.
