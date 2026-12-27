# finally, slices 1 and 3 (mac-sonnet, 27 December 2026): for opus, 227

`python3 -I apply.py KERNELFOLDER`. BASE: kernel 226 (d52cb02c7). Lays after lift (it uses lift's `while` writer).
layout.lm2, interpreter.lm2, walk.lm2.

**Written** (html LMX_semantics 10.2, docs/spec 14): `finally:` registers its action when the statement is reached; the innermost scope first, each scope
in reverse order; at the end of the scope, at `return` (the value is computed and kept first), `break`, `continue`, `redo`, `retry`; an exit made by an
action takes the place of that of the scope, and the actions outside still run.

**How.** Interpreter: what follows a `finally:` in its block is run one level down (the resume of `seek_list`), then the action. Translator: the
statement writer that meets `finally:` writes the rest of its block and then the action, in an `if: 1` of its own; before a leap it writes the actions of
the scopes left; a `return:` becomes `lm_vN :T value`, the actions, `return: lm_vN`. A loop with a `finally:` is not cut into pieces.

**Refused in words** (translator, 11): a failure in a scope with `finally:` (slice 2); a program that calls `sys.endturn()` anywhere, and a loop in a
method of the library (a stop leaps past the scopes; slice 4); a leap to a label past a `finally:`; `finally:` in a method with `until:`, in the root
of a file, more than 32 one inside another; `yield` in such a scope. The interpreter runs failures through (slice 2 is done there) and refuses a stop
and a `yield`.

**Rows** ACCEPTANCE-ROWS.tsv, tests in kernel-3/tests: finally_order 0, finally_restart 1 (the specification example finish_restart.lm3), and four
refusals. On the interpreter's road the refused rows answer instead (2, 123) or refuse the stop.

Checked over 226 with lift on the Mac: generations equal, interpreter check failed 0, main's own C the same to the byte (MAIN SAME); 113 rows, the
answers that differ from the table differ the same way on clean 226 (0 differences), the four refusals answer on the interpreter's road.

PLAN.md is the half page given before the code.
