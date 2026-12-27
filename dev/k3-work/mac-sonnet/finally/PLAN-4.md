# finally, slice 4: stop and leaping failures (mac-sonnet, 27 December 2026)

The book (LMX_semantics 14): the action runs also at a stop, at cancellation and at diagnostic termination; an exit inside an action does not run it again.

Today in compiled code: a stop is a `longjmp` to the Thread's landing, an implicit failure `interpreter` a `longjmp` to the innermost guard. Both pass
a method's frame without its actions. A stop is refused in words; the leaping failure is not and skips the action silently.

**The landing of a scope** (opus's idea). At the entry of a scope with `finally:` one `jmp_buf` of the method is linked as the Thread's landing and as
its guard, the two before are kept. `if: c.setjmp = 0` holds the scope's statements. Else: put back the two, hold the stop, run the actions, release,
leap on the same way. Innermost first comes by itself. A method without `finally` pays nothing.

- Which leap: `raise_to_int` leaps with the value 2, `turn_to_int\end` with 1; the guards and the turn ask only `= 0`.
- Words of a failure: `raise_to_int` keeps `words` and `aborts` in ThreadFields before it leaps, so the scope can raise again; with no guard above it
  ends the program with the same words, after the actions (the book: diagnostic termination too).
- Ordinary leaves of the scope (`return`, `break`, `continue`, a failure jump) put the two links back before the actions.
- The stop while actions run: a counter in ThreadFields; `work_to_int\again` answers the full budget while it is not 0.
- Locals: C calls a local indeterminate after the leap if the scope changed it. The address of each local of the method is taken into a volatile
  pointer at the scope's entry, so the compiler keeps it in memory. On the Mac clang -O0, -O2, -O3 and tcc give the right values even without it; gcc
  is not here to be tried. `volatile` on the locals themselves would break `@x` passed on.
- Loops inside a scope may then be cut into pieces again; the refusals of stops and loops go.
- Interpreter: it refuses a stop in a scope; it has to run the cleanups on the way out of the turn.

Parts, each a share with rows on both roads: 4a leaping failures (guard only); 4b the stop, compiled; 4c the stop, interpreted.
