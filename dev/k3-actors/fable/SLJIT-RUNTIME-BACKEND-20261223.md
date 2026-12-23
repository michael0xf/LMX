# SLJIT: machine code from the graph inside a running application (fable_pc, 23 December 2026; for Opus)

It stands beside item 20, after the interpreter. Sources: finder, `dev/k3-work/finder/SLJIT-GROUND.md`; the book's
17.x (the build path and the runtime backend) and 15.15.3, read by me; the names and sizes of the kernel's modules.
**Nothing run, and I have not read the walk or the L1 emitters for this page:** what I say of them is from their
names, sizes and my earlier notes, and waits for their owners' word. D marks what is mine.

**A mechanism the author did not name:** none. SLJIT is his (23 Nov, 23 Dec); `sys.compile`, the native descriptor
and the boundary of a turn are the book's.

## His words

- 23 Nov (the removed journal): «рантайм "трансляцию и компиляцию" будет делать sljit то есть будет еще один модуль
  вместо транслятора»; «ядро будет собираться вместе с этими либами C:\\Nyasha_Planet\\LMX\\third_party\\»; «планы
  сборки на всех C99 платформах … и портирования на MIR WASM linear и RISC-V ISA -- остаются».
- 8 Dec: «компиляция это что типа sys\\compile … логично его тоже уже сразу делать , чтобы транслятор и sljit потом
  шли по одному пути».
- 18 Dec: «Нативный код знает только компиляцию на endtrurn».
- 20 Dec: «компилированные методы это просто проекция исполняемых частей графа»; the compiler «удаляет старую нативную
  реализаию целиком».
- 23 Dec: «у нас компиляция это часть ядра … sljt как раз рядом с MCP, поскольку TinyCC нам не доступен по лицензии».

## The book

- 17.x: «A runtime backend such as SLJIT follows the corresponding contract—graph preparation, interpreted tests,
  machine compilation and registration, then the boundary—without requiring C text or an external C compiler.»
- «A native descriptor is an ordinary Structure describing machine variants/signatures, module and entry references
  … An arena service table maps Structure addresses to those descriptors.»
- 15.15.3: «already selected CODE and active frames keep their targets … successful compilation followed by `endturn`
  guarantees its next entry … Old machine code remains valid through its frames and cleanup.»

## The library (finder)

SLJIT 0.95, `third_party/sljit.zip`, Simplified BSD: a binary that carries it must reproduce its notice. Targets:
x86 32/64, ARM 32/64, RISC-V 32/64, s390x, PowerPC, LoongArch, MIPS. **No WASM and no MIR:** on those the runtime
compiler is not SLJIT; a program there is interpreted until they have a module of their own.

## 1. Which layer takes it (D): L1, the same input as the C printers

Today: clean graph → the walk (13 660 lines, where every decision of meaning is made) → L1 → the printers
`l1_emit_*` (4 600 lines) → C text. His «ещё один модуль вместо транслятора» and «шли по одному пути» give the fork:
**the path is one as far as L1; then one of two last modules: the printers of C, or the emitter of SLJIT.** SLJIT
takes the graph of L1, not its text.
- Not from the walk: a second set of writers there would decide the meaning of every form twice.
- L1 is ours («семантику L1 вы выбираете сами»), made for the step to C. For the second module it must say itself
  what the C compiler supplied in silence: the size and offset of every field (the target profile the kernel
  already holds), every conversion written out, the callee of every call as a Structure with a descriptor.
  Where L1 leaves one of these to C today, L1 is tightened; the C printers lose nothing by it.
- Evaluation order is the emitter's own, as C's is (his rule: none beyond C).

## 2. What it compiles, and what it calls (D)

- **The unit is the one `sys.compile(@S)` has:** the code of S and the methods its calls reach. Inside the unit a
  call is direct, as in the emitted C. The old code of the unit goes whole at the boundary (his 20 Dec).
- **Out of the unit** it calls native methods that exist, by the entry in their descriptor. So the AOT build must
  leave descriptors for the methods that runtime code may call. How many exist today is a count to make.
- **It takes code with no direct `c.*`.** A C header is not known when the program runs, and a C compiler is not
  there to read it. A door is reached through an adapter that was compiled with the kernel. This is the line the
  book draws between L3 and L2; it is a fact of what is known at run time, not a rule of its own.
- **It is entered** as the book says: the prepared code is the Thread's next entry after `endturn`; code already
  selected keeps its target.

## 3. What of the C ABI it needs

- **In:** code that exists calls a compiled method as a C function. SLJIT's own entry gives the platform's C ABI
  for up to four machine arguments (word, 32-bit, pointer, double) and one such result.
- **Out:** the same, for a call of a native method.
- **Not given by SLJIT, so not in the first slices:** more than four machine arguments (hidden ones counted: the
  place of a failure); an aggregate by value (`decimal`, 16 bytes); a C function of variable arguments; `ldouble`.
  Each is «not written yet» for this module by name, and stays behind a native method until its slice.
- **The leap of `sys.endturn`** passes its frames with nothing asked: `longjmp` needs no tables.
- **Memory that may be executed** is the platform's rule (write or execute, not both; a mark for such memory on
  arm64 macOS): SLJIT's allocator has it. A platform that forbids making code interprets.
- **The check of `running`** is the same two lines in the loops of the program.

## 4. The slices

0. **A probe, before any design is fixed:** SLJIT 0.95 built by TinyCC and its own test run, on the three systems.
   If TinyCC cannot build it, that is known first (it is built with the kernel: his «вместе с этими либами»).
1. **A method over int:** inputs and a result of `int`, straight-line arithmetic, `return`. `sys.compile(@S)` in a
   running program gives its machine code from L1; a test calls it through its descriptor; the value equals the C
   path's and the interpreter's. One platform first (x86-64 Linux), then arm64 macOS, then Windows.
2. Locals, branches, loops with the two lines of `running`; calls inside the unit.
3. Calls out by descriptors; pointers; fields of records by the target profile.
4. The entry at `endturn`; the old code released at the boundary.
5. Arrays, failures, `double`; then more than four arguments.

**Simple parts, to pass down (haiku, mac-haiku, finder):** the probe of slice 0; the list of the forms that the C
printers print, with counts (it is the size of the second module); the count of native descriptors the build leaves
today; the cases of slice 1 on three paths (C, the interpreter, SLJIT) with one expected value.
Not simple: tightening L1; the emitter; descriptors for calls out.

## Not decided here

Whether the walk hands L1 as a graph without its text (the two routes of L1 reading: Opus's). Registers against the
stack for locals: the emitter's. The adapters' drafts under docs/core_catalog/bindings (`base_sljit`, 1 694 lines):
read when slice 1 starts.

## The descriptors: one table for the interpreter and for SLJIT (23 Dec, on fifth's question; nothing run)

The fact (finder, `dev/k3-work/finder/NATIVE-ENTRY-FOR-INTERPRETER.md`): the build leaves NO native entry for the
methods of the graph. Rows exist only at run time, for the bodies of services, and their call has no actuals. So
the interpreter has nothing to call and walks INTO kernel methods until it meets a C door: 9 of fifth's 11 refused
programs stop so (`c.lmx_thread_current` 8, `c.lmx_stack_low` 1).
His words, 18 Dec: «все равно интерпретатору придется потом реализовывать нативные вызовы … тем более он сам native»;
«нативная часть не должна как-то подстраиваться поод какие-то будущие расширения».
**Meant (D): the book's native descriptor, left by the build, the same rows for both consumers.**
- **Who makes them:** the writer of a unit, where it prints a method's C function: there the C signature is known.
  A constant table beside the functions: no code runs for it at a start, no method changes, and native code calls
  native code directly as today. That is how the native part does not adapt.
- **Which methods:** every method printed as a function of its own, the kernel's and the program's; and a row for
  each C door that the PROGRAM's code uses (interpreted L2 meets those; doors inside kernel methods are never met,
  since those methods are called and not walked). The size is measured before it is built.
- **What a row holds:** the real entry (SLJIT calls it by the platform's ABI) and a thunk of ONE uniform signature
  for the interpreter (the places of the actuals, the place of the result, the place of a failure). A thunk for
  each distinct C signature, not for each method.
- **Two doors the interpreter answers itself, now and after:** `c.lmx_thread_current` and `c.lmx_stack_low` ask
  about the execution, and the execution of interpreted code is the interpreter's: the Thread whose turn it runs,
  and its own depth. This is not a way to serve doors in general.
