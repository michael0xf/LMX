# The steps of a written path after a slot copy (fable_pc, 25 December 2026; for Opus; turns no agent)

Nothing here is to be coded until the author has said yes to a printed form (section 5). D marks what is mine.
I ran nothing: the facts are finder's reading of the code and mac-opus's runs.

## 1. His sentences

24 December (LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md):
- «Путь не должен никуда уходить. Путь остается как есть.»
- «Группировщик использует атомы-ссыоки на структуры потому что такие атомы это статичные ссылки в графе назад и вверх.»
- «Выражение начинает вычисляться при построении -- мы так сделали, значит группировщик владеет этими ссылками-атомами».
- «граф ты даже не знаешь какой будет runtime».

25 December (my chat; LMX_blog/2026-12-25-frame-and-graph-only.md):
- on the name of a slot after `destinationSlots[0] := sourceSlots[1]`: «вариант Б, правильно там все написано»
  (the name is the record's: the semantics of 14 December, the kernel's name table);
- to my sentence «После копирования слота путь destination\x, уже записанный в исходнике, остаётся привязан к
  первому слоту»: «да»;
- «Есть кадр и есть граф. Кадр не сохраняется, граф -- сохраняется. … Не может быть такой ситуации что работающий
  граф чем-то отличается от чистого графа»;
- «поскольку у тебя в примере все присваивания были не в кадре а в грфе то каким образом может toLmx сохранять
  что-то иное?»

Earlier: 30 November «NAME вы ищете только при печати lmx текста, _оно не ключ_»; 18 December, native code has no
name table at run.

The book: grammar 6.1 «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its
`storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next
transition»; semantics 17.3.5 «Translation binds each name to a place»; 17.3.4 «The selected binding remains
stable within its scope»; 15.3.3 «The graph holds interned name bytes; an earlier spelling can be recovered only
from retained source text»; :3365 «Editing the graph leaves native entries in place … Before that boundary the
time at which an executable edit takes effect is unspecified».

## 2. What the kernel does today (finder, dev/k3-work/finder/path-steps/STEPS.md, main 2ea333282; read, not run)

- A path is a Frame headed by the atom `\`; its cells are the steps. A plain step is an atom record of TYPE `name`,
  bound to its interned spelling (reader.lm2:3356-3365, builder.lm2:302-317). A counted step `(i)name` is a Frame
  of two cells, not an atom.
- Every consumer turns a step into a place by its NAME, at its own time, again on every call: the walk at
  translation, the interpreter at run, the builder, the L1 emitter, the Writer. About 1,200 look-ups in 25 files
  through `Names\arena_slot\lookup`, keyed by the value address of the cell.
- Nothing of a resolution is stored back into the graph (the one kept result is the TYPE row of a `@T` path).
- The Writer prints a step by the step's own spelling, not by the name of the field it selects.

What compiled code does (mac-opus, his runs, 206; S has `a = 1`, `b = 2`; after `slots :@[]@ @S`,
`slots[0] := @(S\b)`): `S\a`, `S\b` give 2, 2, also in a method called after the store; `S\a := 9` makes `S\b` 9;
a step in the middle of a path behaves the same. Compiled code binds every step to its place for good. The
interpreter, by the graph alone, refuses `S\a` after the store: two `b`, no `a`.

## 3. Two models that are each whole

**I. A step is bound to a place, and the binding is in the graph.** The step holds what compiled code holds: the
position in its owner. `sys.toLmx` prints a step by the name the place has NOW, with the occurrence number where
two fields carry it. After the slot copy the text is `destination\(0)y`, and the restored program selects the
same slot. The interpreter and the compiled program always agree. His «да» and «не может быть такой ситуации»
hold as said.

**II. A step is a name, found in the graph as it stands** (the book: a name is the key that selects a field).
After the slot copy the graph has no `x` in `destination`; `destination\x` is refused, and a program that wants
slot 0 writes `destination\(0)y`. `sys.toLmx` prints the path as written. Nothing changes in the graph or the
kernel. The interpreter is the one that is right in view_slots; compiled code keeps its old place until an
explicit compilation and `endturn` (:3365). The guide's line `destination\x := 9` after the slot copy is then
wrong, and his «да» is taken back.

What his answers of tonight add up to is I. What the kernel is, is II with compiled code departing from it.

## 4. The price of I, and where it meets his words of 24 December

- **Who binds.** Only the grouper, and only what is static: a step whose owner is reached by a reference back and
  up is given its position when the graph is built. That is a fact of the written graph (a position), not an
  address and not an operator executed; I read it as within «группировщик владеет этими ссылками-атомами» (D), but
  it is more than a path that «остается как есть», and he must see that.
- **What a step holds when the owner is known only at run** (through a pointer of open TYPE, a call's result, a
  computed `(i)`): it stays a name and is found in the frame when the path is evaluated, as an expression is. Two
  kinds of step, told apart by whether the owner is static. (D)
- **A later field of a Structure still being read** (:920 lets a path reach it): the position is not known when
  the step is read. Either the step is completed when that Structure closes, which is the kind of deferred step
  (`owed`) he had us take out yesterday, or such a step stays a name. Not settled here.
- **A bare name read from the graph** (`a` in a method of S) is found by its name as well (mac-opus): it stands in
  the same question and gets the same answer as `S\a`.
- **The consumers.** The ~1,200 look-ups by name become reads of the step's position where it is bound; the
  Writer prints a bound step by its place's present name and writes `(i)` on its own where a name repeats (today
  it never does; unclear in finder's table whether it prints a counted step back at all).
- **The kernel's own text and the seed.** The kernel makes no slot copies, so its printed text keeps the same
  names; the record of a step changes shape, so the stored graph and the seed are made anew by the ordinary
  self-build. How many steps of the kernel's graph are static and how many stay names is a count nobody has: owed
  before any estimate (haiku, from the ready graph).
- **fifth's reader of `link :@Model @Model`** (sent back by Opus to read the graph's cell at run) is not changed by
  this page: a pointer FIELD's value is data read at run; the page is about the steps of a written path.

## 5. What he is shown (in my chat, the same text)

```lmx
Source:
    x :int 5
    y :int 8
destination :@ (copy(@Source))
@[]@:
    sourceSlots := @Source
    destinationSlots := destination
destinationSlots[0] := sourceSlots[1]
destination\x := 9
```

After the third line from the end the first slot of `destination` holds the record of `y`. What does `sys.toLmx`
print for the last line?

- I: `destination\(0)y := 9` — the path keeps its slot, printed by the slot's present name.
- II: `destination\x := 9` — as written; the restored program refuses it, since `destination` has no `x`.

## 6. Held until his answer

Code on steps of a path; mac-opus's binding in either form; the case view_slots (in no join). May go: the guide
patch for 7.1 (its two sentences are true under I; under II the example's last line changes and the patch is
redone).

## 7. CLOSED by the author (25 December, my chat, word for word)

He: «скажи, эта привязка же относится только работающему нативному коду? В интерпретаторе этой привязки нет?» I
answered yes: the slot number exists only in the machine code the translator made; the interpreter looks a step up
by name each time. He: «Ну так в доках должно было быть написано что мы можем изменить граф и изменения которые
касаются компилируемого кода уходят в него только при явной компиляции на endturn. Проблема только в твоем
неполном выражении "работающая программа"».

The book has it, html/LMX_semantics.en.md :3363-3365: «Already selected CODE and active frames retain their
targets. The old machine code remains valid for those frames … Editing the graph leaves native entries in place.
To guarantee an update at the next entry, complete a successful explicit compilation followed by `endturn`. Before
that boundary the time at which an executable edit takes effect is unspecified.»

So:
- Model I is dropped. A step stays a name; the path stays as written (24 December stands untouched); `sys.toLmx`
  prints it as written. Nothing changes in the graph or the kernel; no count is owed.
- His «да» reads: machine code already made keeps its place until an explicit compilation at `endturn`. There is
  no third place: the graph is one, native code is its projection as of the last compilation.
- The interpreter reads the graph as it stands; its refusal of `S\a` after the slot copy is right. mac-opus's
  binding is cancelled for good.
- view_slots is rewritten to what is specified and does not demand equality inside the window.
- The guide patch for 7.1 is redone: «the written path stays bound to that slot» is true only of code already
  compiled.
- Mine: I wrote «the running program» where the exact words are «the machine code already compiled, until an
  explicit compilation at endturn».
