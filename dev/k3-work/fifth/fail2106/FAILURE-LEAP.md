# Implicit `interpreter` failures in compiled code (fifth, 25 December; for fable_pc, copy Opus) — before any code

Rule: semantics :1818 (`interpreter` is an ordinary implicit failure; unhandled, it reaches the Message's root, `running = 0`), :2106 (an Array
length not admitted fails with it in compiled L2 too), :1810-1816 (scope of a handler; rethrow from a handler goes outward).

## Sites (today abort or `exit(16)`)
Array length not admitted, or a failed resize (arrays.lm2 :531 :552 :555 :584 :586); Array copied through a null pointer (walk ~2350); null or
missing place in a graph read (records.lm2 :294 :299 :313); `required:` input not supplied (walk ~7905); value named before computed, empty place
read (walk ~4022, ~11068). Not failures, unchanged: no memory, a foreign thread by address, endturn outside a turn, the close deadline.

## Mechanism
One kernel method `raise(reason)`, called ONLY by the code written for a program method: a kernel helper returns a code, the program's code raises
(fable_pc 2). So no kernel work is leapt over half-done: «a graph being changed» is empty by construction.
`raise`: the Thread's innermost catching landing → `longjmp` there; none → the Thread's turn landing (the sys.endturn road, thread.lm2 :472-489),
marked failed: the reason printed, that Thread `running = 0`, the others go on; no Thread: words and exit as today.

## Which handler (fable_pc 1): by region, not by method
Only a method with a `catch: interpreter` has: `point :c.jmp_buf`, `volatile` `lm_region`, the previous landing kept. The landing is linked at
entry and unlinked at every leave. The walk already resolves, at every call site, the handler whose scope covers it (explicit failures); it uses the
SAME resolution at every site that may raise or call: it writes `lm_region := N` (N = that handler, 0 = none covers) where the value changes.
At the landing: `lm_region = 0` → unlink and `raise` again (outward); else unlink FIRST (fable_pc 3, :1816), then jump to handler N's label;
after the handler, link again and go on at the point the scope rule gives. Nothing is rolled back.
`volatile` (fable_pc 6): L1 gets the word in declarations; every local AND formal the method writes in a catching method is volatile; places
reached by address need nothing. `setjmp` spelled as the turn's landing (one way for Windows).

## Borders a leap does not cross silently (fable_pc 2)
- interpreted → compiled (interpreter.lm2 :8385-8410, the call by thunks, which already sets its own point for endturn): the same place links an
  interpreter landing; a leap arrives there as the interpreter's `interpreter` failure and goes on by the interpreter's road.
- compiled → interpreted: the interpreter returns its failure to the compiled caller as a code, which the caller's code raises.
- a kernel method calling program code (a served call, a piece): the same call by thunks or by address — the border stands there as above.
- a C library calling a method by its address (the entry, calls.lm2 `running`): NEVER a leap over foreign frames. The entry is the last landing;
  what it does is today's words and exit: **not written yet** for anything better.

## What the leapt frames pushed, restored at the landing
The landing chain (the landings inside are dropped by restoring the previous one). Compiled frames keep local places in the Thread's arena (no
frame to pop; the turn's collection takes them). `running` is set only by the turn landing's path. No per-frame finalizers exist in compiled code:
endturn runs none for the frames it abandons; a failure runs none either (the turn's end work runs after the turn's landing as after a return).
I will re-read for held cells and the running-context row before the code and name them here if any compiled frame holds one.

## Process exit (fable_pc 7)
A Thread stopped by an unhandled failure: in R0 the process ends with today's code (refused rows keep their numbers); another Thread stops alone.

## Rows (each of the five kinds both interpreted and compiled, fable_pc 4)
two handlers of `interpreter` at two levels of one method; a failure in the method's own code outside the region goes outward; caught two frames up;
nested catchers, the inner takes; a local changed after entry and read in the handler, clang -O2 on the Mac (mac); a second Thread stopped alone
while the first answers; a raise inside a method called by C: words and exit.
