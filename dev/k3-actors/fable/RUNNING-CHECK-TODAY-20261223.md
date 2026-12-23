# П6, the check of `running`, read against today's kernel (fable_pc, 23 December 2026; for Opus)

The design stands: `design/plan-first-item/REVIEW-FIXES.md`, П6, variant Д (7 December). This page says only what
of it changes in kernel-3 and the order of the slices. Read: П6; html/LMX_semantics.en.md :1660-1668, :1707,
:2968-2980, :3826-3831; kernel-3 `layout.lm2:259`, `thread.lm2:22-34,426-459`, `walk.lm2:12163-12170`,
`l1_emit_stmt.lm2:849-873`; finder's `dev/k3-work/finder/RUNNING-CHECK.md`. **Nothing run.** D marks what is mine.

**A mechanism the author did not name:** none new. The exit at `running = 0` is the book's own `sys.endturn()`,
which kernel-3 does not have yet.

## His words

- 7 Dec: «проверку runnin транслятор может включать с некоторой частотой прямо в код, но не в каждый вызов, лучше
  найти такое место которое не слишком будет отражаться на проивзодительности»; «распределяйте равномерно, не
  каждого вызова чтобы не просела производительность».
- 23 Dec: «есть простые инженерные правила, тот же running вы же всавляете (надесь)с огладкой именно на то куда его
  надо вставить чтобы не просела производительность»; «проверку running -- ее надо вставлять оптимально, однозначно
  не на каждый чих»; and the measure: «в пределах 10%  от средней операции».
- The book, :2978: «This is lifecycle management, not a check on every native L2 operation.»
- 23 Dec, later (through mac-opus): «принцип не более 10% штрафа на runtime проверки даже на L2 нативном … (раньше
  было что вообще ничего не проверяется но это я сделал правило из-за того что вы проверяли слишком много, running
  следует тому же правилу 10%)». And of the ten per cent: «это средний предел , для типичной операции, то есть тут нет строгого
  правила, одно лишь понятно: проверки должны быть дешевы». So W and the weights are chosen for a cheap check, and
  the measure shows what they cost; it is no gate.

## What changes in П6, point by point

1. **Where (П6.1): unchanged.** The back edge of a loop and the entry of a method on a cycle of the call graph.
2. **Which loops pay nothing (said first, as he asks).** A counted loop, whose end is fixed before it and whose
   counter steps toward it: the span goes into its bound and a turn of the loop gets nothing (П6.3 has it). NOT «a
   loop whose body calls a method that has the check» (D): the budget is a local of the activation, a callee starts
   with a full one, so a short callee never reads the flag and the caller's loop would never be stopped.
3. **Thinned by work (П6.2-П6.3): unchanged.** The two-level loop, one budget for the loops of a method. W and
   the weights by haiku's measure, within his ten per cent.
4. **Recursion (П6.4): unchanged**; the budget of the cycle is a cell of the Thread's record, beside `running`.
5. **The read (П6.5): one detail.** Nothing is taken per activation. On the slow path, once in W of work, the code
   finds its Thread as compiled code does today (`c.lmx_thread_current`, thread.lm2:25) and loads the flag.
6. **The exit at `running = 0` (П6.6): CHANGED (D).** П6 said «by the way of `throw`». Today that way is the formal
   `lm_f` of a group that declares failures, and a test after each call into it (walk.lm2:12163). To give it to every
   method with a loop and to every caller of one is a test after nearly every call: «на каждый чих» by the back door.
   **The exit is the book's system exit instead, 17.7:** «`sys.endturn()` exits to the current turn's ordinary
   boundary. It propagates through nested calls and runs their registered cleanups. An ordinary `catch` does not
   intercept this system exit. The call does not return to its site»; and 10.2 names «stopping and cancellation»
   among the exits that run cleanup. So the site does what `sys.endturn()` does; the turn's end then sees
   `running = 0` as it sees it today. Kernel-3 has no `sys.endturn` and no `finally`: both are owed anyway.
   How it leaves the nested calls is ours: one landing point at the entry of a turn and a leap to it, so that no
   call is followed by a test; registered cleanups, when `finally` is written, are run from the Thread's list before
   the leap. An unhandled implicit failure (the failed check of an Array's length) leaves by the same exit, in
   place of today's named refusal.
7. **Whom (П6.7): CHANGED.** Kernel-3 has no «machine modules»; the kernel is translated by the same translator, and
   an exemption by kind of module would be a rule for one case. The two places are in all translated code, the
   kernel's own loops too; the kernel translating itself is then the largest measure of the cost. What must not be
   stopped is told by a fact, not a list: the exit acts only while a turn's landing point is set, so the code
   between turns (the executor, the end of the turn, the stop itself) is not stopped again.
8. **The free places (П6.8): unchanged**, and they exist: the executor and the mail read the flag between letters.
9. **П6.9 is obsolete**: `Thread\poll\escape` and `abort` are not in kernel-3.

## The slices

1. `sys.endturn()`: the landing point at the entry of a turn and the leap to it. Cases: called three calls deep, the
   turn ends and the next statement is not reached; a `catch` around it is not entered.
2. The check on the back edge of a loop that is not counted: the two-level form, the budget, the slow path. Case: a
   loop that does not end is stopped once `running` is 0. The kernel's C changes here: generations equal.
3. Counted loops: the span in the bound.
4. The entry of a method on a cycle of the call graph; the unit has the calls already.
5. The unhandled implicit failure by the same exit.
Later, with their own slices: `finally` and its list; a `catch` of an implicit failure.

**Simple parts, to pass down at once (haiku, helper):** the measure for W and the weights (an empty loop, a body of
three operations, a body with a call; with and without; and the kernel translating itself before and after slice 2,
by speed's script); the cases of each slice; the paragraph of our CORE §7 brought in line with point 6 and 7.
Not simple: the landing point and the leap, the loop in the emitter, the weights in the walk.

## Two points turned before slice 2 (23 Dec, evening; on mac-opus's letter; nothing run)

**Point 7 is withdrawn: the check stands in the loops of the PROGRAM, not in the loops of the system.**
mac-opus's fact: a program in its turn calls kernel methods that change records which live on after the turn (the
chunks and the page index of the arena, the registry of children, the letters of a box, the table of names, a resize
of an Array between the new storage and the new length). Each has loops; the end of the turn collects, settles and
posts by those records; a leap out of such a loop leaves them half written. My lock counter covered two of them.
The rule, in general form (his wording, taken): **a stop is taken only where every record is whole, and that is
between the operations of the program, never inside an operation of the system.** An operation of the system is
finite by its contract (its loops go over things that are counted) and is one step for the program.
- It is the measure the author gave for checks: the JVM polls in the program's compiled code, not inside its own
  runtime.
- It is not an exemption by a list of modules: the translator emits the check into the unit it compiles for the
  program and not into the system's components, which the recipe tells apart already.
- **One obligation follows (D):** where an operation of the system calls the program's code (the interpreter running
  a program, a `test`, a callback), its own records are whole at that call and it holds no lock: a leap may pass it.
- The lock counter of slice 1 has no reader left: it goes, or stays only as the check of that obligation in a case.
- Lost: a service of the kernel is not stopped by the flag inside one operation. It is stopped between letters (the
  executor and the mail read the flag there), and a stuck one by the book's forced closure (15.9).
- The kernel's C and its time do not change; Opus's condition «within a few per cent» is met by construction.

**The form of the loop: one level** (mac-opus's proposal, taken; П6's two levels go). A local budget of the
activation, signed; at the head of the body `lm_work -= WEIGHT; if (lm_work < 0) lm_work = poll();`: one subtraction
and one branch on its sign for a turn; `poll()` is out of line, reads the flag, leaps when it is 0 and answers W.
`break` and `continue` keep their meaning; the loops of one method share the budget.
**A loop that pays nothing for a turn:** a counted loop whose number of turns is a small known constant is charged
once, before it starts (`lm_work -= turns * WEIGHT` with the same test); its body is untouched. Any other loop,
counted or not, pays the one subtraction and branch.

## By which fact a loop of the program is told from one of the system (23 Dec, evening; D, mine)

Asked by Opus and mac-opus: no list, no word in the source, and programs of several components and users' libraries
are program. mac-opus proposed «the component that holds the start (Stub)». It fails for one layout that exists: in
`src/` the kernel is laid out in 13 components under one recipe line (`tools/layout_src.sh:56`), and only one of
them holds the Stub; the arena's component would get the check.
**The fact: the recipe says it, in words it already has.** `components:` is what the product's system is made of;
the program is the program's file and the folders under `program:` (recipe.lm2:43-46, «the folders of the program
that are not the kernel»). The translator emits the check into the cells that came from the program's file and
folders, and into no other.
- It does not depend on how the kernel is laid out: one folder or thirteen, the C is the same.
- By the short way it is the same line from the other side: the tool's own items are the system.
- A user's library is a folder under `program:`. Who puts his code under `components:` says that it is the system
  under his program: finite operations, not left half-way.
- Owed with it: `program:` is read today only in a recipe without `components`; it is read beside `components` too,
  and the acceptance's `components: kernel test` becomes `components: kernel` with `program: test`.
- The interpreter is system: the translator puts no check into its loop. It reads the flag itself, between the
  operations of the program it runs, and returns the exit through its own calls.

**The buffers stay on the heap** (Opus closed fifth's slice: the peak rose from 271 to 371 MiB). One leap can still
pass a system frame: a native method of the program that the INTERPRETER called. So the obligation above, for the
interpreter: around a call of the program's native code it either holds nothing outside the arena, or sets a
landing point of its own and returns the exit itself.
