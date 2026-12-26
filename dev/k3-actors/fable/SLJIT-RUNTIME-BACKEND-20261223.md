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
- **L1 is not changed** (turned on mac-opus's reading of the code, `dev/k3-work/texts/l1-and-c/README.md`; I had
  written that L1 must be «tightened»). What C supplies in silence, the second module supplies itself:
  - *the TYPE of an operation and its conversions:* the module types L1 by the same two methods the walk asks
    (`Static` `promoted` and `arithmetic`); L1 holds every declaration. The rule is not written twice and the C
    path stays byte for byte. The other way, every conversion written as a cast, would put about 1400 casts into
    the kernel's C for a reader that the C path does not have.
  - *the offset of a field:* a Structure of the graph needs none: its field is a call by index, with four actuals.
    A record of the kernel's layout is asked of C by name today and nobody holds its offsets; they can be counted
    from the sizes and alignments of TYPES by C's rule, and proved once against C. Needed only when code of the
    kernel, or a program that imports the layout, is compiled at run time: not before.
  - *the callee of a call out of the unit:* the walk holds the Structure and writes a name; the module needs the
    pair from one place (`named_path`).
- **For slice 1, a method over `int`, nothing of this is needed.**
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
- **Not given by SLJIT:** more than four machine arguments (in the kernel's C 304 of 2004 functions and 1199 of
  14 070 calls, up to 27); an aggregate by value (`decimal`); a function of variable arguments; `ldouble`.
  **A call OUT with any of these goes through the row's thunk** (the last section): its one signature is three
  pointers, which SLJIT can always call. Inside the unit the module passes arguments as it likes. Coming IN, native
  code enters new code only by the Thread's body, one signature.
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

## Where three paths have no one answer (mac-opus's reading; for the cases of slice 1)

`int` overflow, a shift by the width or more and division by zero are left open by C: an x86 traps on a division by
zero and an arm64 answers 0. The cases that compare C, the interpreter and SLJIT keep away from them until each is
decided. And two facts that are not SLJIT's but came out with it: plain `char` has the sign of the machine (signed
on x86 and Apple's arm64, unsigned on Linux ARM, so on Android), and `long` is 4 bytes on Windows; the kernel has
154 comparisons `<`, `>` of a `char`. Which of them may see a byte above 127 is a list to make.

## The table's size, measured, and what is cut (23 Dec; mac's measure, `dev/k3-work/mac/native-measure/`; not mine)

A constant table of {entry, thunk} for every method adds 192 688 bytes to any product on the Mac, 13.6 % of
1 421 728: 1967 rows, **830 distinct C signatures**; the thunks are about 161 KB of it, the rows about 31 KB.
- **The rows stay for every method (D).** «Rows only for what interpreted code can reach» has no fact to stand on:
  a command of an agent may name any method, and that door is in every application.
- **The thunks are cut:** 830 signatures are distinct mostly by the TYPE a pointer points to, and a thunk does not
  need that. One thunk for each MACHINE SHAPE of a signature: every pointer TYPE is one class, every other TYPE its
  own C name. The count of shapes is taken before anything is written; tens are expected. A call of a function
  through a pointer of another pointee TYPE rests on the platforms' ABIs and not on C99: said in the slice's text
  and proved by cases on each system.
- A row then holds the entry and the number of its shape.
- Later, where SLJIT is in the kernel, a thunk can be made at need and the constant ones leave. Not now.

## The classes of a thunk, WASM, and how a Structure finds its row (23 Dec; on Opus's letter; nothing run)

**The classes (D).** Every pointer to data is one class; a pointer to a function is a class of its own; every other
TYPE keeps its own C NAME, not its width: the text is one for every machine, and `long` is not `longlong` on all of
them. A record by value is its own class.
**WASM, looked up:** an indirect call there is checked when it runs, and a mismatch traps; the check is of the
lowered signature, the number of values and each value's kind (i32, i64, f32, f64). On wasm32 a pointer, `int` and
`long` are all 32 bits. So one class for all pointers to data is safe there; what traps is another number of
arguments or another kind, and a thunk for each exact shape has neither. (Sources in my report to the author:
Emscripten's page on function pointers; the basic C ABI of the WebAssembly tool conventions.)

**How a Structure of the running graph finds its row (D): by its ADDRESS, in the arena's own native table, which the
book names** («An arena service table maps Structure addresses to those descriptors»). Not by a chain of indices:
a chain is a position, and an edit of the live graph moves positions, while addresses are stable (READ.ME, the
clarification of 15 November).
- The constant row carries ONE number beside the entry and the shape: the ordinal of its Structure in the order in
  which the product's graph is built from its text. That order is the order the translator wrote.
- At the start the builder counts the Structures it makes; where the count meets the next row's ordinal it puts
  «address → row» into the arena's table. About two thousand entries, once, before any edit can happen.
- No table of names, nothing added to the record of a Structure, no chain arrays in the binary.
- To be measured: what those entries cost a start, in time and bytes.

## The count by classes, and the decision (23 Dec; mac's count, not mine)

By the classes above: **275 shapes for 1966 methods**; rows, thunks and the table of shapes add 89 392 bytes to a
product on the Mac, 6.3 % of 1 421 616 (by exact TYPE it was 13.6 %). The arity, 0 to 27, is what keeps the shapes
apart. fifth's chain in the row would bring it to 16-19 %: the chain is not taken (the row is found by address).
**Taken as it is (D), with Opus.** I see no cheaper form of the same table that is one text for every machine:
- «every integer and pointer one machine word» would give about 33 shapes, and must NOT be taken: on Apple's arm64
  an argument on the stack takes its own size, not a word (from Apple's ABI document, by memory: to be read before
  anyone proposes it again); on a 32-bit machine a `longlong` is two words; on WASM an i32 against an i64 traps.
- merging integers by width gives 257 shapes and a C that differs by platform: no gain.
The constant thunks leave when SLJIT is in the kernel and can make one at need.

## The ordinal is withdrawn: a row is bound by a reference in the saved graph (23 Dec, late; on Opus's question)

Opus's question: a program reads `<name>.lmx` beside its binary, and the start refuses no changed byte. Where that
text is edited and a Structure is added or taken away, every later ordinal meets another Structure, and the
interpreter would call another method's code in silence.
**The text beside a binary is the saved live graph; editing it is the language's own way** (the introduction; Astra's
trial of 23 Dec changed a value in it and the same binary answered otherwise). So the binding must survive an edit,
and a count does not. A guard by the number of inputs would catch some shifts, not all.
**The rule (D), and it is what the documents already say:**
- the book, 17.x: «A native descriptor is an ordinary Structure describing machine variants/signatures, module and
  entry references … An arena service table maps Structure addresses to those descriptors … The table is LMX
  data»;
- READ.ME:125: «Native-дескрипторы и capacity — в таблицах арены; toLmx(Thread) сохраняет таблицы его арены».
So: **the arena's native table is part of the product's saved graph.** Each row there is ordinary LMX data: a
reference to the method's Structure, written as any reference is, and the number of its row in the binary's
constant table {entry, shape}. The start restores it as it restores everything, and the builder resolves the
reference as it resolves any other.
- An added Structure shifts nothing. A method that is removed or renamed leaves a reference that does not resolve:
  said by name, and that row is not used. A method added in the text has no row: it is interpreted.
- No ordinal, no counting, no guard of totals, no chain, no hash; nothing added to the record of a Structure; no
  names in a running program beyond what the start's reader has anyway.
- The price, to be measured: about two thousand lines more in the product's text, and their references resolved at
  a start.
- The constant C row is {the entry, the number of its shape}; its place in the table is its number.

## One table: the arena's native table as it stands (23 Dec, late; Opus's decision, taken)

For an hour I accepted fifth's proposal of a dense sorted array beside the arena's table; fifth withdrew it and Opus
decided against it, rightly:
- **ONE table: the arena's native table that exists** (`Tables\arena_key\native_row`). Read in the code by fifth: a
  copy carries the row, a join appends the donor's chain, a collection drops the row of a dead key. An array beside
  it would have to learn all three anew.
- Its linear walk goes: the index of names by address serves it unchanged; no second kind of index.
- **The table does not hold its Structure alive**; my condition that it should is withdrawn. The book, :2239: «The
  body address identifies the Structure and retains its native descriptor»: the Structure keeps the descriptor.
  What I feared, an address given out again and found under an old row, cannot happen: the row of a dead key is
  dropped by the collection.
- A descriptor row and the body of a service are told apart by their record; the copier carries the whole
  descriptor.
- With the section above: the rows of this one table come from the product's saved text, each bound by a reference;
  the guard by totals falls away with the ordinal.

## Slice 0, first result (sonnet's probe, 23 Dec; not mine)

On arm64 macOS TinyCC 0.9.28rc does not build `sljitLir.c` as it is: `sljitExecAllocatorApple.c:90` uses
`__builtin_available`, which TinyCC does not have, because TinyCC does not define `MAC_OS_X_VERSION_MIN_REQUIRED`.
One `-D` is being tried; Linux and Windows are not in yet.
**The rule for what follows (D): the library's text is not patched.** It is given what it asks through its own
configuration (a definition on the command line); and where a platform needs more, the kernel supplies the memory
that may be executed through SLJIT's own setting for an allocator from outside: that memory is a door of the
platform in any case. A patched copy of a third party's source would have to be carried for ever.

**arm64 macOS is green (sonnet, 23 Dec; not mine):** with `-DMAC_OS_X_VERSION_MIN_REQUIRED=110000` (TinyCC does not
define the macro; 11.0 is the lowest macOS on arm64), no patch and no allocator of our own, TinyCC builds
`sljitLir.c`; SLJIT's own test passes whole and a function of sonnet's gives 36 of 36. The library adds about
228 KB to a binary; it needs the threads library at the link; an ad-hoc signature is enough. Linux x86-64 and
Windows are not in yet.

**Two facts from the library's own files (sonnet, read, not run):** the 228 KB is ONE target, the machine's own
(`sljitLir.c` includes only that architecture's file); and the threads library is needed for the lock of SLJIT's
allocator of executable memory, which its setting `SLJIT_SINGLE_THREADED` removes (`sljitConfig.h:59-62`).
**Which setting (D):** single-threaded, and it is the author's rule and not a saving. A lock inside the library is
a lock outside the mail («никаких локов кроме как в почте нигде в ядре нет»). The translator is a service Thread
(his 18 Dec: «парсер, построитель графа, транслятор -- ЭТО ТАКИЕ ЖЕ L3 THREAD модули»), so SLJIT is used inside
that one Thread only: a request to compile comes by a letter, and so does the release of old code at a boundary.
To be proved when slice 4 is written: no call into the library from any other Thread.

## When the saved rows become the arena's table (23 Dec, late; on mac-sonnet's letter by Opus's word)

mac-sonnet's measure (not mine): 1966 rows are 94 KB of the product's text; reading them adds 2.4 % to a start,
and with their paths resolved 3.6 %.
- **Turned, as asked:** the rows lie in the text as an ordinary Structure and are read with the whole text as data.
  The arena's native table is filled from them at the FIRST request for a native descriptor (the interpreter,
  `sys.native`, later SLJIT), not at the start. A program that interprets nothing makes no row of the table.
- **Not turned (D): the references are resolved when the text is read**, as every reference in a text is; not at
  the first request. Between the start and that request the program may edit its graph. A method replaced by a new
  Structure under the same name would then be found by the old row's path, and the OLD native code would be bound to
  the NEW method: the book's «Edits do not automatically clear native entries» is about the Structure that was
  compiled, never about another that took its name. Resolved at the reading, the row holds the address of the
  Structure that was compiled, and a replacement has no row, which is right.
- So a program that interprets nothing pays the reading and the resolving: 3.6 % today. The 1.2 % between the two
  figures is the price of resolving a name, which speed is mending for every reference; it is cut there, not by
  resolving later.

**Single-threaded is green on arm64 macOS (mac-haiku's run, reported by sonnet, 23 Dec; not mine):** with
`-DSLJIT_SINGLE_THREADED=1` it builds, SLJIT's own test passes and sonnet's function gives 36 of 36; the calls of a
mutex are gone from the object (only the write-protect call for executable memory stays); the object is 349 915
bytes against 350 779. Correction of an earlier line: the threads library is NOT needed at the link on this Mac in
either build. Linux and Windows are not in yet.

**arm64 macOS, by the library's own build (mac-haiku, reported by sonnet; not mine):** SLJIT's test built by its
official makefile passes in both builds, with the lock and without. By the sources: executable memory is one map
with the mark for such memory, switched by the write-protect call, with the cache flushed by the system's call
(that branch depends on our definition too); no C11 atomics on this path; the allocator's mutex is the only lock.
**Not checked:** the hardened runtime, with and without the entitlement that allows making code; atomics in
generated code; several threads.
**A rule the first of these asks for (D):** where the system refuses memory that may be executed (a hardened
application without that entitlement; a platform that forbids it), `sys.compile` in the running application says so
in its answer, and the program goes on interpreted. It is never a stop of the program: making code at run time is
a speed, and the interpreter is the meaning.

**The refusal of executable memory is caught by a code (mac-haiku, reported by sonnet; arm64 macOS, an ad-hoc
signature with the hardened runtime; not mine):** with the entitlement that allows making code the probe runs, 36
of 36. Without it nothing crashes: the library's generation of code answers null with its error 3 (the allocation
of executable memory failed, `sljitLir.h:110`); beneath it the map with the mark for such memory fails with
errno 22, checked by a program of its own. So the rule above has its fact: the kernel reads that code and the
program goes on interpreted. A Developer ID signature was not tried.

## The size and offsets of a C-like record, for the interpreter and for SLJIT (23 Dec, late; on mac-sonnet's question)

The fact (mac-sonnet): the interpreter needs `sizeof(S)` of a C-like Structure in 62 of the acceptance's 195
refusals; the kernel does not count a layout; the descriptor of such a TYPE carries `sizeof(KernelLmx)` as a stub,
and the true size is known to the C compiler alone.
**Taken: only C counts (his way b), in this form (D):**
- The translator writes into the product's C a constant table whose entries are C's own expressions, the `sizeof`
  of each such record and the `offsetof` of each of its fields. C evaluates them, on each machine for that machine.
  No second rule of layout is written in the kernel.
- The rows are bound to the records of the graph as the native rows are: by a reference in the product's saved
  text, with the number of the row.
- **They fill the TYPE's own description, in place of the stub.** A size that is wrong stands in the graph today.
  With the true one there, the interpreter reads a size and an offset where it reads them for every other TYPE, and
  SLJIT will read the same. No second path in the interpreter.
- A C-like Structure that was not in the product when it was compiled has no row. A use of it that needs its size
  is refused by name. Counting a layout by C's rule inside the kernel is not written now; if it ever is, it is
  proved against C on every platform first.

## The rows are bound by the path of their method, at the start (23 Dec, late; on mac-sonnet's fact; turned)

**The fact (mac-sonnet, by a program; not mine):** a reference in the saved text is NOT resolved when it is read.
`@A\b` in DATA is read into a Frame of a path and `sys.toLmx` writes it back as the same text: the clean graph
keeps what was written (the author: «граф хранит все как есть»). And the Writer writes a graph as a tree: a cell
that holds another's Structure comes out as a COPY; it prints no references. So «a row holds a reference that the
reading resolves», which I wrote above, cannot be had from either side. I withdraw it.
**Taken (his variant; no change of the language):**
- The translator writes in each ROW the path of its method, `Module\group\method`, beside the entry and the shape:
  in the constant C table itself. No second table in the saved text, no ordinal, nothing to keep in step.
- **The start binds them: after the graph is built and before the program's first turn** it walks the rows, finds
  each Structure by its path and puts the row into the arena's native table. Not at the first request: only at
  that moment is the graph certainly the one the native code is the projection of; later a path may lead to a
  Structure that an edit has replaced (the book :3176: «Edits do not automatically clear native entries»: an entry
  belongs to the Structure as it was). And every start is to begin with interpretation (the author, 18 December),
  so the table is wanted at every start.
- A row whose path finds nothing binds nothing; that method is interpreted. Never an error of the start, never
  bound to a neighbour.
- The book's sentence that this is, 15.3.4: «Saved native descriptors bind to ready binary modules and named
  entries for a compatible machine interface; old machine addresses are not copied.» The walk by names is the
  kernel's start; native code still looks nothing up by a name (:590).
- The cost is the one measured and taken: about 3.6 % of a start for 1966 rows.
**A fault of its own, for Opus, not for this slice:** the Writer's copy. The book, 15.3.3: «The text preserves
enough information to reconstruct the graph: field order, empty positions, shared references, cycles …».

## Astra's draft `docs/runtime_server/sljit` against this page (24 Dec; laid on main by the author's word, 6277946b4; read, nothing run by me)

**What the draft is.** One method of a running program, `int: a b`, `return: int`, a body of one `return`. `shape\inspect`
admits exactly that shape; `prepare\compile` takes the two formal names from the arena's names and gives the LIVE
body to the existing emitter (`tests/sljit_emit.lm2`, `SljitEmit\block\written`); a `Slot` for an entry holds
`active`, `body`, `pending`, `nextBody`, `held`; `boundary\publish` swaps at the boundary of turns and frees the old
code; `call\invoke` answers 0 on a miss; `boundary\close` frees. Her run (Linux x86-64, GCC): 81 pairs with the
interpreter, the built program and SLJIT equal; 25 becomes 12 after the publication; refusals; a method received as
text at run compiled too.
**Taken as it is:**
1. **The life of native code for one entry**, as four acts: prepared during a turn (a failure leaves the current and
   the earlier prepared code as they were); published at the boundary, the address and the body together, the old
   code freed; a miss handed to the interpreter; closed. It is the author's «Нативный код знает только компиляцию
   на endtrurn» and «удаляет старую нативную реализаию целиком», written as a contract.
2. **Identity by the address of the body, never by a name that happens to agree** (`owner\body != method` is a miss).
   It is :2239, «The body address identifies the Structure and retains its native descriptor».
3. **Her own limit, in her words:** the direct use of the live body holds for this leaf only; «для остальных форм
   нужен результат общего прохода ядра до развилки на принтер C и SLJIT. Дублировать семантические решения прохода
   в этом модуле нельзя». That is section 1 of this page.
4. **The check** (three paths equal, the replacement, the refusals, the release, a method received at run) as the
   cases of slices 1 and 4, once it runs with our tool and TinyCC.
**Where it differs from this page's order, and what holds:**
- **The `Slot` beside the native row is two places for one address.** This page decided ONE table, the arena's native
  table, a row kept by its Structure. In the kernel `active` is the row's entry, `body` is the row's own key and
  needs no field, and `pending` with `nextBody` is what `sys.compile` has prepared for that row until the boundary.
  No second record for an entry.
- **`held`.** The publication is the kernel's at `endturn`, which does not return, so no frame of the Thread's own
  calls stands across it and nothing is to be counted there. What CAN hold old code across a boundary is an
  activation suspended by `yield` (:1789); the release of old code is tied to those (her «придётся связать с
  размоткой кадров»). Slice 4's question, not a field a caller keeps by hand.
- **The input.** The draft goes from the live graph round L1; the kernel has one input, L1 as a graph. She also
  names a fact that matters more than the draft: today's test reaches SLJIT through `sys.translate` and a SECOND
  READING OF THE L1 TEXT. In a running application that is not a path at all.
- **The miss.** «On 0 the dispatcher may run the source by the interpreter» is the interpreter's own question in an
  interpreted Thread (15.5.1: it «calls the native implementation of a method where one exists»). In a native
  Thread there is no second path («there is no other path to retry»).
- **Her scratch of 203 numbered cells** follows the head of `sljit_emit.lm2`; when the emitter leaves the tests for
  the kernel, its state is a Structure with named places (row 6 of the form gate would find the 203).
**What it needs from the kernel first, in order:**
1. Supplied bodies and share 1 (Opus's condition), then the share «a reference to a method holds the address of its
   Structure, and a call takes the entry from the Structure's row» (COMPILED-CODE-AND-THE-GRAPH, today). Without it
   compiled callers hold the old C address and a publication does not reach them; her `invoke` reaches only a
   caller that goes through the Slot.
2. The walk hands L1 as a graph to the last module, with no text between (this page's «Not decided here»; Opus's).
3. `sys.compile` in the kernel and the publication at `endturn`, with the release of old code (slice 4).
4. The draft's check run with our tool and TinyCC on the three systems (her run is GCC on one); the rule for
   memory that may be executed stands as written above.
The slices keep their order. The draft is slices 1 and 4 for a leaf, shown together; nothing of it is to be
copied into the kernel beside the row.

## sonnet's first slice, read (24 Dec, late; dev/k3-work/sonnet/SLJIT-FIRST.md, 04ab1e6ef; nothing run)

Agrees with this page: the first thing replaced is the C function of one method of a program, from the same L1,
entered by the arena's native row; the kernel stays C. **The census first, yes:** the emitter over the L1 of every
method of the acceptance programs and of the kernel, «written» or the first form not written, counts by form; it
changes no kernel file. Three conditions: (1) the census is a measure and says so where it reaches the emitter by
L1 read as text a second time; (2) the proof by the acceptance table run twice must show the mechanism was used: a
count of entries into SLJIT-written code per case, and 0 is «not proved», since a direct C caller never reaches the
new code before the share of references; (3) the list of «not compared» is by the book, not by C: integer division
by zero is checked at the operation by the book, so the three paths must agree there; only what the book leaves
undefined is listed, each with its sentence.

## sonnet's proposal to compile hot methods of an interpreted script (26 Dec; dev/k3-work/sonnet/LM3-COMPILE-20261226.md, 3093235350; asked by Opus; D, mine; nothing run)

The proposal: a whole method, at a call, once its loops have cost more interpreted than a translation (a counter by
the method's node, about 30 000); the entry kept as a row of the arena's table `native`, which the interpreter
already calls; forgotten at the end of a turn in which a cell of its code was written, on collection, revert, join;
what the emitter refuses stays interpreted.
**Taken:** the rows (no new path, no second table); the unit (a whole method with what it calls); a refusal
remembered; what the emitter refuses stays interpreted; no wrong answer published.
**Not taken: the trigger and the time.**
- The book leaves the time of an edit open only around a compilation the program ORDERED: :3345 «Editing the graph
  leaves native entries in place. To guarantee an update at the next entry, complete a successful explicit
  compilation followed by `endturn`. Before that boundary the time at which an executable edit takes effect is
  unspecified.» With a counter the programmer cannot know whether a method is compiled, so a call after an edit in
  the same turn would see the edit or not by how hot the method was: two roads, two answers.
- «Forgotten at the end of a turn in which a cell was written» is against the same sentence (an edit clears
  nothing; ruled for Astra on 24 December).
- The counter is a mechanism neither the author nor the book names: 18 December, «Нативный код знает только
  компиляцию на endturn»; the book says «explicit» at every mention (:3345, :3996, :4014) and of the neighbour
  :3992 «It does not become a hidden consequence of calling or editing a Structure».
**Instead, inside what exists:** the runner of a script orders `sys.compile` of the script's unit before its first
turn, then the boundary (:3996 «In an interpreted Thread the interpreter executes the body or calls that variant»);
whether to order it is written in the runner's own text; a script run often is built as a product. speed's answer
on that page: the time of check_docs.lm3 is not in the interpreter's steps yet. If a measured number still asks for
an automatic trigger after that, it is a question for the author, with the numbers.
**A compiled unit is closed downward:** the guide :1744, «The interpreter can call native methods … Native code
cannot call back into the interpreter». So «a callee that stays interpreted (machine code calling back)» is out; a
method with a refused callee stays interpreted itself, or the unit is refused by words. **By the same sentence I
withdraw the «interpreter's bridge» of my ruling on the call through a field** (CALL-THROUGH-A-FIELD-20261225.md):
compiled code that meets a node answers by words, as mac-opus wrote it.
The judge for the road: the table by the interpreter with every program compiled where the emitter takes it, and
without; alike. The 0.4 to 2.5 s of a translation is the next slow place for speed's circle.
