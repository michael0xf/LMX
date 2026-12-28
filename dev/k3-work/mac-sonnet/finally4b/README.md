# finally, slice 4b and 4c: a stop (mac-sonnet, 28 December 2026): for opus

`python3 -I apply.py KERNELFOLDER`. BASE: kernel 227 with mac-opus's stack and `finally2`, `finally-flag`, `finally4a`, `finally4a-records`.
layout.lm2, message.lm2, thread.lm2, walk.lm2, interpreter.lm2, tests/interpreter_check.lm2.

**Written now** (LMX_semantics 14). `sys.endturn()` and the stop of a Thread run the actions of the scopes they leave, innermost first, compiled and
interpreted; while they run the stop is not asked again, so a loop of an action runs to its end. An exit that an action makes itself takes the place
of the stop, and the Thread is asked again at its next check. The refusals of a stop, and of loops and `retry` in a scope, are gone.

**How.** The guard of a scope (4a) is linked as the Thread's landing too; `end` and `raise` tell which leap came (`leap_stop`). On a stop the action
runs under a hold (`held_guard`), and the stop leaps on. The hold is given up before every exit the action makes. The interpreter runs the action
with `holding` set. `Thread\turn_to_int` joins the modules a program may call.

**Rows** ACCEPTANCE-ROWS.tsv: finally_stop 12, finally_stop_far 12, finally_stop_flag 5, finally_stop_exit 5 (new); finally_restart 1,
finally_refused_loop 3, finally_refused_called_loop 3 (CHANGED from refusals). DROP finally_refused_stop and finally_refused_stop_far: their programs
end their turn and wait, as any program that calls `sys.endturn()` in its root does (227 too), so they have no exit. Two cases in
tests/interpreter_check.lm2 for the interpreter.

**Not asked:** the interpreter's hold against the Thread's flag (a document of the check has no way to set it).

**Refused still:** `yield` in a scope, `catch:` inside an action, a label past a `finally:`, `until:`, the root of a file.
