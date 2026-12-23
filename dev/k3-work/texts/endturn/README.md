# sys.endturn(), slice 1 of the stop of a running program (texts, 23 December 2026)

Design: dev/k3-actors/fable/RUNNING-CHECK-TODAY-20261223.md. The leap itself is proven on Linux, macOS and Windows (setjmp_v3, 42).
Not built yet: this is the first form.

- `apply.py <kernel to read> <folder to write>` lays the change over a kernel: one field `landing` in the record of the Thread, the landing
  point around the dispatch of a turn (thread.lm2) and around the root's code in the written `main` (unit.lm2, stub.lm2), the word in sys.lm2.
- `tests/`: endturn_deep (0), endturn_past_catch (0), endturn_not_reached (9).
- Decided with opus: R0 has a landing point too; a call where no turn runs ends the program by name; the counter of locks comes with slice 2;
  the interpreter returns the exit through its calls and does not leap (mac-sonnet's file, after this).
- To say to opus: a program that ends by sys.endturn in R0 answers 0.
