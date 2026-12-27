# finally, slices 1 and 3 (mac-sonnet, 27 December 2026): for opus, 227

`python3 -I apply.py KERNELFOLDER`. BASE: kernel 226 (d52cb02c7). Lays after lift (it uses lift's `while` writer).
layout.lm2, interpreter.lm2, walk.lm2.

**Written** (html LMX_semantics 10.2, docs/spec 14): `finally:` registers its action when the statement is reached; the innermost scope first, each scope
in reverse order; at the end of the scope, at `return` (the value is computed and kept first), `break`, `continue`, `redo`, `retry`; an exit made by an
action takes the place of that of the scope, and the actions outside still run.

**How.** Interpreter: what follows a `finally:` in its block is run one level down (the resume of `seek_list`), then the action. Translator: the
statement writer that meets `finally:` writes the rest of its block and then the action, in an `if: 1` of its own; before a leap it writes the actions of
the scopes left; a `return:` becomes `lm_vN :T value`, the actions, `return: lm_vN`. A loop with a `finally:` is not cut into pieces.

**Refused in words** (translator, 11): a failure in a scope with `finally:` (slice 2); a stop that would pass an action (slice 4): a program that calls
`sys.endturn()` anywhere, a loop or a `retry` inside a scope, and a loop, a `retry` or an `until:` in a method that a scope calls, through calls, by
name; a leap to a label past a `finally:`; `finally:` in a method with `until:`, in the root of a file, more than 32 one inside another; `yield` in such a
scope. The library's border is `kernel_end`: a package is the program's. The interpreter runs failures through and refuses a stop and a `yield`.

**Fix of 27 December, 12:50** (opus's trial of 227): the border was `system_end`, so a program prepared with `packages: test` was taken for the
library's; and the question about loops asked the library's methods only, so a loop of a PROGRAM inside a scope was written and a stop would have passed
the action in silence. Now no check of `running` is written inside a scope (asked where the check is written). Lays over 226 with pkgloops and lift.
CHANGED row: finally_restart is a refusal (its `retry` asks `running` inside a scope) until slice 4; NEW: finally_refused_loop, finally_refused_called_loop.
Checked: the 8 rows and pkgloops's 2 prepared with `packages: test` as the table does, translated by the tool: 10 of 10; generations equal, interpreter
check failed 0, MAIN SAME.

**Rows** ACCEPTANCE-ROWS.tsv, tests in kernel-3/tests: finally_order 0; the rest are refusals. On the interpreter's road the refused rows answer instead (2, 123) or refuse the stop.

Checked over 226 with lift on the Mac: generations equal, interpreter check failed 0, main's own C the same to the byte (MAIN SAME); 113 rows, the
answers that differ from the table differ the same way on clean 226 (0 differences), the four refusals answer on the interpreter's road.

PLAN.md is the half page given before the code.
