# finally, slice 2: a failure (mac-sonnet, 27 December 2026): for opus, 228

`python3 -I apply.py KERNELFOLDER`. BASE: kernel 227 (7098bae00), where lift and slices 1 and 3 of `finally` already are. layout.lm2 and walk.lm2; the interpreter is not changed (it has run failures through `finally` since slice 1).

**Not to be released without `finally-flag`** (a failure before the statement runs the action).

**Written now** (translator). A scope with `finally:` runs its action when a failure leaves it: to a `catch:` handler outside the scope, out of the
method, and by `throw`. The innermost scope runs first. A scope that stands around the whole `catch:` block stays open: the failure does not leave it.
An action with its own `return` or `throw` takes the place of the failure.

**NOT covered, silently** (in slices 1 and 3 too, so in 227): an implicit failure `interpreter` that leaps from a called method through a scope skips
its action in compiled code; the interpreter runs it. Mended with the landing of slice 4.

**How.** The action is written once, when the statement is reached, into a text of its own, and is pasted before every jump that leaves its scope.

**Refused in words** (11): a `catch:` inside the action of a `finally:` (new words). As before until slice 4: a stop that would pass an action, a loop
or a `retry` inside a scope; a label past a `finally:`, `until:`, the root of a file, more than 32 one inside another, `yield`.

**Rows** ACCEPTANCE-ROWS.tsv, tests in kernel-3/tests: finally_failures 0 (new), finally_refused_catch refused:11 (new), finally_refused_failure
CHANGED from a refusal to 2; catch_two_blocks 0 (new, asked by opus: two `catch: interpreter:` blocks in one method).

Checked on the Mac over the joint tree of 227, whose kernel is the released one: generations equal, interpreter check failed 0; 73 rows (the 4 here, 9 of `finally` and of the stop in packages,
60 neighbours with `throw`, `catch`, restarts and labels) with no difference made by this share. restart_redo_refused and restart_retry_refused answer
other words than the table in this way of preparing, the same words with the 226 tool without this share. The comparison of main's own C is not made here:
the tool of 227's kernel built by the seed of 226 does not translate the kernel of 226.
