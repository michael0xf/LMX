# Where a local Array of fixed length lies (fable_pc, 26 December 2026; for Opus)

Asked by Opus, found by cloud-sonnet-1 (dev/k3-work/cloud-sonnet-1/TO-OPUS.md, 26 December 16:42): `b :[1000000]char`
in a method called 500 times peaks at 497 MB; his JSON writer took 1.1 GB instead of 62 MB because of
`esc :[16]char`. Everything that is not a quoted sentence is D (mine). I ran nothing. Read: html/LMX_semantics.en.md
:2037, :2926, :3101-3107, :4051; walk.lm2 :7500-7504 (`array_local`); platform.lm2 `thread_stack`; the author's words
of 20 December on returned local storage and the collector.

## What the book promises

- :2037 «Storage for any returned local value is provided automatically. This covers the address of a local
  variable and the address of a computed result.» The author, 20 December: the rule is his own; the language has a
  collector.
- :3101 «A value remains live while reachable from the Message root, active arguments, retained places, results,
  continuations or explicitly retained references.»
- :3103 «A reachable returned object survives lexical exit without a hidden copy or promotion; an unreachable object
  gains no indefinite lifetime from having a stable address.»
- :3105 «At the end of each turn … completed input and temporary roots are then released, followed by collection of
  the owner's arena. … An ordinary return, loop transfer, retry or caught failure does not trigger separate
  collection.»
- :4051 «Graph data remain in their storage, while working state has the lifetime of its activations.»

So the book promises two things and no third: what is REACHABLE after the method returns stays alive, with no
copy made at the return; and the arena is collected at the end of the turn, not at a return. Of a place that
nothing can reach after its activation it promises only that it lives as long as the activation.

## Way 1 is right, and no sentence of the author stands against it

A local Array whose address cannot outlive its activation may lie in the C frame: «working state has the lifetime
of its activations». Nobody can observe where it lay. What :3103 forbids is the other design — the frame first and
a copy into the arena when the value turns out to escape («without a hidden copy or promotion»). Way 1 makes no
copy: where a place lies is decided by the translator before any code runs. The rule of 20 December stays whole: a
local that is returned, or whose address is kept, lies in storage the collector owns, as today. And his word of
today on the speed of native L2 points the same way: the frame is the cheapest storage there is.

## Way 2 is not for compiled code

A collection inside a turn would need the roots of every activation on the C stack. Compiled code keeps addresses
in C locals and registers, which the collector does not see; it runs at `endturn` because nothing stands on the
stack then. A list of roots kept at every call is a price on every call, for all programs. And :3105 says it: a
return «does not trigger separate collection». So no collection at a call boundary.

## The design of way 1

Today (walk.lm2 :7500-7504): every local Array of the language is «a reference to a record of the arena», made by
calls of the group Arrays in the arena of the current Thread.

**Slice A, with no knowledge of callees.** A local Array is written as a C array of the frame when all of this
holds, each read off the method's own text in the one walk:
1. its extents are constants and its elements are of a scalar machine TYPE;
2. its size is not above a measure — one constant of the translator, taken from the Thread's stack (8 MiB,
   platform.lm2 `thread_stack`), to be set by a measurement, not guessed;
3. its name is used only: under an index; under `length`; as a whole value copied element by element (assigned
   from, assigned to, compared); as an argument of a `c.` function;
4. and never: under `@`; returned; the value of a pointer place or of a field; offered under `context:`; named in a
   body handed to a method; in a method that holds a `yield`.
Anything else keeps the arena, as today. No header is needed in the frame: such an Array is never seen as a record.

**Slice B, an argument of a method of LMX.** It needs one fact of the callee: «input k is not kept» — the address
it receives is not stored, not returned, not handed on to one that keeps it. The fact is gathered by the same walk
that gathers a method's needs, a least fixed point over the callees, and kept with the method's facts; no list of
names. With it an Array handed as `@b` to a `@[]T` input may stay in the frame, and it then carries a header.

**Later, only if measured:** a large Array that does not escape, released at the end of its activation.

## What stays as it is, and must be said to those who write programs

Storage that IS reachable when a method returns, or that passes through a call the translator cannot see through,
is collected at the end of the turn. A job over thousands of pages ends its turns; inside one endless turn such
storage grows. One sentence for the textbook where scripts are taught.

A `c.` function that keeps the address of a buffer is the program's error, as in C. It is no new danger: today the
same address dies at the end of the turn, since the collector does not see what C keeps.

## Checks

- Both roads give the same answers for every row; the interpreter's storage does not change.
- The 500 calls of cloud-sonnet-1's program: the peak does not grow with the count; his JSON writer with
  `esc :[16]char` back at about 62 MB.
- Still the arena, still alive: `return: buf` of `buf :[8]char`; `p :@[]char @b`; an Array handed to a method of
  LMX (until slice B); an Array above the measure.
- Deep recursion with a frame Array just under the measure: a row at the limit of the stack.
- The kernel itself has such locals: its C changes in those methods only, the generations stay equal; the time of
  its own translation and its peak beside the last.

## Answered by the author (26 December, my chat)

To my summary of this page — an Array whose address cannot outlive its call lies in the C frame; no collection
inside a turn for compiled code; his rule of 20 December untouched; slice A by the method's own text, slice B by the
fact «this input is not kept»; long jobs end their turns — he answered: «правильно». Sent to Opus, who looks for
the hand; slice A first.

## The graph, and an Array the method only reads (the author, 26 December, later; D below is mine; read, nothing run)

His words, my chat and Opus's: «Ну одобрил-то я одобрил массивы в кадре, но в графе-то что лежит? Сложно положить, что
написали? У нас правило было, что исходник уходит в граф, пусть и с предвычислениями»; «Они не связаны с кадром
после компиляции, если в них не пишут, но отсутствовать массивы не могут в графе».

**The graph is not touched by anything on this page.** A local Array stands in the graph as written, with the
build's precomputations: the declaration cell with the head of its TYPE and, where it has a value, the square whose
cells are the elements. The translator reads it there today (walk.lm2 :7519-7527 «a declaration cell: its value is
the square among its children, whose cells are the elements»). Where the INSTANCE of a call lies — the arena, the C
frame — is a matter of the frame alone; `sys.toLmx` prints the method as written, the interpreter reads it there,
and the next compilation takes it from there.

**A third kind, before slices A and B: an Array the method only reads is no place of the frame at all.** Conditions,
read off the method's own text in the one walk:
1. the initializer is finished at the build: every element a finished record of a scalar machine TYPE;
2. the name is used only to be read: under an index as a value, under `length`, as a whole value copied FROM or
   compared, as an argument of a `c.` function whose parameter is declared `const`;
3. and never: an element or the whole assigned, under `@`, returned, handed to a method of LMX (until slice B's
   fact has its twin «input k is not written»), offered under `context:`, named in a handed body.
Then compiled code makes no instance: the elements are a constant of the compiled method, as a string literal
already is and as the `5` of `x + 5` is. A constant index is folded by the C compiler. No frame, no arena, no cost
at the call.

**Why a constant of the code and not a read of the graph's record at run (D).**
- The machine code is shared by Threads and each Thread has its own graph; the code has no address of «its»
  record without a hidden input in the method and in every caller.
- A string literal is the nearest thing the kernel already has, and it is written so.
- A store into that record of the graph is an edit of the method's text. By the author's rule of 25 December
  («изменения, которые касаются компилируемого кода, уходят в него только при явной компиляции на endturn») and the
  book :1514 («It does not track graph changes») it reaches compiled code at the next compilation — exactly as an
  edit of any other literal of the method does. With the constant in the code nothing can be seen earlier, in the
  middle of a call or after it. So no analysis of «is there a store in the method's reach» is needed, and no copy
  «to be safe».
- The interpreter reads the graph at every declaration, as it reads every literal: a local takes its value when it
  is declared. After such an edit the two roads differ until `sys.compile` and `endturn`: the difference the book
  already states for every edit of a compiled method's text, not a new one.
- The price: the elements stand twice, in the graph and in the constant data of the code; only for such Arrays.

**Order.** This kind first (the smallest change, and it is the author's own point), then slice A, then B.
Checks added: the method printed by `sys.toLmx` before and after is the same text; a program that reads a table of
this kind in a loop of calls — the arena does not grow at all; an element written through an explicit path into the
method's text: the interpreter shows the new value at the next declaration, compiled code after `sys.compile` and
`endturn` (a row that states both, so that neither is taken for a fault).

**The price accepted by the author (26 December, my chat, word for word, slips corrected):** to «the elements of such
Arrays stand twice, in the graph and in the data of the code» — «это мелочи, потому что нативный код должен
работать быстро, в современных приложениях вовсе не код занимает гигабайты. Если кому-то придёт в голову класть
целые документы в массив в метод таким образом, значит, это его выбор». So no measure of size is put on this kind.

**And the constant in the code confirmed (the author, 26 December, my chat):** to «an edit of that Array in the graph
reaches compiled code after recompilation» — «в том и смысл компиляции на endturn — мы обновляем нативный код».
