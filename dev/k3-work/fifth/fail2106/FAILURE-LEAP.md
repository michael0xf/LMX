# Implicit `interpreter` failures in compiled code (fifth, 25 December) — approved by fable_pc, form (G)

Rule: semantics :1818 (`interpreter` is an ordinary implicit failure; unhandled, it reaches the Message's root, `running = 0`), :2106 (an Array
length not admitted fails with it in compiled L2 too), :1810-1816 (scope of a handler; rethrow from a handler goes outward).

## Sites
Array length not admitted, or a failed resize (arrays.lm2); Array copied through a null pointer (walk); null or missing place in a graph read
(records.lm2); `required:` input not supplied (walk); value named before computed, empty place read (walk). Not failures, unchanged: no memory,
a foreign thread by address, endturn outside a turn, the close deadline.

## State
Part (a), in main: a check in the method's OWN code that its own `catch` covers jumps to the handler's label (no setjmp).
Part (b), built in dev/k3-work/fifth/leap (25 December, evening): guards, `raise` for the failures the compiled code finds (array lengths, null Array
copy, `required:`, value named before computed, empty place), the borders of the call by thunk and of the call by address. The array helpers take
`raises`: 1 from a program's method, 0 from the kernel's own code (abort as before). Whole table on 218 + (a) + (b): 1027 rows, 1025 PASS; the two
are `array_dynamic_refused` (42 by (a): the program's own handler, as :2106 says; 218's row still says abort) and `doc_examples` (the run's tree has
no docs/). Not written yet: the refusals of graph reads (records.lm2) in a method below; a covered call through an address or of a generic method; a
Thread stopped alone; the interpreter's border. Until then a failure under the interpreter's thunk, or unhandled in a Thread not R0's, ends the
process with the words, as before the change.

## Mechanism (b)
One kernel method `raise(reason)`: the Thread's innermost landing → `longjmp` there; none → the Thread's turn landing (the sys.endturn road),
marked failed: the reason printed, that Thread `running = 0`, the others go on; no Thread: words and exit as today.

**`setjmp` stands in a guard, never in the catching method.** For each call that stands in a region a `catch: interpreter` covers, the walk writes a
small function: link the landing, `setjmp`, call, unlink; it answers «raised», and the method jumps to the handler covering THAT call site (known
when the method is written). C99 7.13.2.1 speaks only of the locals of the function that calls `setjmp`; the guard changes none. So: no `volatile`
(a `volatile` local whose address is handed on would be read through a plain lvalue, 6.7.3), no casts, no change to L1, no region marks; a failure
thrown again from a handler goes outward by itself (no landing of this method is linked while a handler runs). A call inside an expression is taken
out first, as calls with declared failures already are.
Code of the method itself: inside a covered region — no leap at all, a written jump; outside every region — `raise`.
**Not written yet** (words): a covered call in the CONDITION of a loop.

## Every landing is one shape: a guard around a call
- the guard of a covered call;
- interpreted → compiled (interpreter.lm2, the call by thunks): a landing; the failure goes on by the interpreter's road;
- a kernel method that calls program code (a served call, a piece): THAT call is a landing; the kernel caller receives a code, finishes its own work
  by its own road and passes the failure on by returns — a kernel frame is never leapt over in the middle of its work. For the turn machinery
  serving a call: the Thread stops by the turn's own path;
- a C library calling a method by its address (calls.lm2 `running`): the entry is the last landing; what it does is today's words and exit —
  anything better is **not written yet**. Never a leap over foreign frames.
The Thread's turn landing is only the outermost such border.

## Who may call `raise` (fable_pc, the corrected condition)
A kernel method may `raise` only when both hold: it is its FIRST act (no store, allocation, link or call before it) and its caller is code written
for a program method. Where a helper serves both a program and the kernel, a DOOR is split off for the program's code: check, raise, then the work;
a kernel caller reaches the work without the door and keeps today's words (:1823). No compare on the good path anywhere. A door inside a covered
region is a covered call like any other and goes through a guard.

## What the leapt frames pushed
Frames leapt over are those of program methods and of doors that did nothing yet. The landing chain: a guard restores the previous landing. Compiled
frames keep local places in the Thread's arena (no frame to pop; the turn's collection takes them). `running` is set only by the turn landing's
path. Compiled code has no per-frame finalizers: endturn runs none for the frames it abandons, and a failure runs none. Held cells and the
running-context row: read before the code and named here, or «none».

## Price
Only where `catch: interpreter` is written. Measured on Linux, TinyCC (1e8 covered calls in a loop, 3 runs): 6.8-8.8 s against 0.25 s without the
catch, about 75 ns a call against 2.5 (fable_pc's free half: the call site finds the Thread's record once and hands it to the guard; before it,
on a busier machine: 17.4 s against 0.43). No system call (strace): `setjmp` is `_setjmp`. A thread-local C variable for the chain is not added
(fable_pc: not worth it at three places in all tests and books). Code without a catch pays nothing. The Mac: not measured (mac, after 219).

## Process exit
A Thread stopped by an unhandled failure: in R0 the process ends with today's code (refused rows keep their numbers); another Thread stops alone.

## Rows (each of the five kinds both interpreted and compiled)
two handlers of `interpreter` at two levels of one method; a failure in the method's own code outside the region goes outward; caught two frames up;
nested catchers, the inner takes; a local changed after entry and read in the handler, clang -O2 on the Mac; a hidden place handed by address,
changed in the callee and read in the handler; the loop-condition words; a door raising with no catch (the Thread stops) and with one; a second
Thread stopped alone while the first answers; a raise inside a method called by C: words and exit; a program method called by a served mail call
fails unhandled — that Thread stops, the server's state is whole, the other Thread goes on; a handler whose own body holds a covered call that fails.

## Proof
Generations equal; the whole table with no row changing its answer but the new ones.
