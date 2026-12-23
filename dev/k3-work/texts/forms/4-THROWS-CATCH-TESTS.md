# Tests for `throws:`, `throw:`, `catch:` without values (for mac-haiku; texts, 23 December 2026)

The design is `4-THROWS-CATCH.md` beside this page; read it first. The kernel code is written by texts at the same time, so today every program here is RED. `S` is `html/LMX_semantics.en.md`, section 10.3.

**Where:** `dev/k3-work/mac-haiku/kernel-3/tests/`, one file each, in the form of `lmx-dev/kernel-3/tests/choose_type.lm2` (positive: `return: 0` where all holds, another number for each value that does not)
and `refused_choose_no_case.lm2` (a refusal). The rows for `tools/lmx_dev/acceptance_cases.tsv` go into `dev/k3-work/mac-haiku/ACCEPTANCE-ROWS-throws.tsv`.
No failure carries a value here: `throw: Name()` only. The value of a program is worked out from the rule and never fitted to what a tool gives.

## Programs that run (exit 0)

| File | What it holds | Expected, and why |
| --- | --- | --- |
| `throws_propagate.lm2` | `Unselected` and `LazyConditional` of S 10.1 word for word, called under a `catch: NotChosen:`; and `Chosen`, the same with the condition 0 | 42 and the handler not run (the book). With 0: the handler runs exactly once, and the call gives no value (S: «The call does not return its ordinary result») |
| `throws_depth.lm2` | three methods, each declares the name by `throws: copy(@(Below\below\throws))`; the lowest throws; the outermost caller catches. Two names, `First` and `Second`, in a DIFFERENT order in the lists of the levels | the handler of the name that was thrown runs, not the one of the same number |
| `catch_before_call.lm2` | S: «A handler before a call continues into the following region, so that call can be reached again»: a method that throws while its input is 0; the handler sets the input to 1. Count the calls in a place of the group | the call is made twice, the handler runs once, the value of the second call |
| `catch_after_call.lm2` | the `catch` stands after the call in the same block; a statement between them | the statement between is passed over when the call fails, and is run when it does not; the code after the `catch` runs in both |
| `catch_nested_blocks.lm2` | the call stands in an `if:` inside a `while:`; the `catch` in the block around them; and two sibling blocks `---` with a handler of the same name each | S: «covers calls in its nested statement bodies»; each block its own handler |
| `catch_break.lm2` | a handler with `break` in a `while:`, one with `continue`, one with `return: 7` | S 10.3.3: «preserving the surrounding `return`, `break`, and `continue` targets» |
| `catch_rethrow.lm2` | a handler that writes `throw:` of its own name; its method declares the name; the caller catches it | the outer handler runs once, the inner one is not entered again (S: «instead of re-entering that handler») |

## Programs refused

| File | What | Row |
| --- | --- | --- |
| `refused_throws_unhandled.lm2` | the caller neither catches nor declares the name | `refused:11` |
| `refused_throw_undeclared.lm2` | `throw:` of a name not in the method's `throws` | `refused:11` |
| `refused_catch_twice.lm2` | two handlers of one name at one block level, in two `catch` containers | `refused:11` |
| `refused_throws_expression.lm2` | the call inside a larger expression, `1 + f()` | `refused:15` |

## And interpreted

Each of the seven programs once more as a text for `InterpreterCheck\text_expected_rule_to_int\program`, as the rows of `choose` in `tests/interpreter_check.lm2:153` have it: write the rows into
`dev/k3-work/mac-haiku/INTERPRETER-ROWS-throws.txt`, not into the test itself.

## Done looks like

- Every program is accepted by the parser (`check_file`, phase syntax).
- Today's tool refuses each positive program at `throws`, `throw` or `catch`, and at nothing before it: give the line of the refusal for each.
- A control for each positive program: the same methods with the `throws`, `throw` and `catch` lines taken out and an ordinary `if:` in their place runs and gives the value of the ordinary way.
- A sentence of the book that gives another value than this page is a find: write it to texts, change nothing silently.
