# How a compiled program of the first build holds its graph (fable_pc, 20 December 2026)

Asked by Opus. Paper only; I ran nothing. **D** marks a derivation of mine, **for the lead** a point to decide.
Sentences are from files I opened. `S` is `docs/spec/LMX_semantics.en.md`, `H` is `html/LMX_semantics.en.md`, `KI` is
`docs/spec/kernel-implementation.en.md`, `C` is `docs/spec/CORE.md`.

## 1. It is a condition of the first build

I tried four sentences that could let it wait. None does.

| Sentence | Why it does not carry |
| --- | --- |
| "The first build has the first four in their smallest form: one Thread, one Message, the roots its own run needs." (`C`, 0.4, row `thread`) | It frees the tool, whose methods name no graph place. The tests of gate 6 are programs of the first build too, and `tests/places.lm2:25, :29, :148` name one. |
| "An eligible machine L2 function may expose its direct C-compatible entry with explicit arguments, without an Lmx root, Message, prepared graph" (`KI:1176-1177`) | A function with explicit arguments, not a program with R0. Gate 3 names R0 (`C:252-254`). |
| "For `const: a :int 5` it can use `5` directly … No graph read is needed" (`H:1448`) | Only a `const`. The next paragraph: "An explicit graph read or write in the program becomes the corresponding memory operation." (`H:1450`; the same at `KI:149`). So the read is a form of compiled L2, not of the interpreter. |
| "machine compilation and registration join the operator together with the path that loads its result" (`C:279-280`) | What waits there is the install of new code into the running tool, not the graph of the product. |

So: gate 6 asks "frame versus graph" in generations 1 and 2 (`C:261-266`), and generation 2 cannot show it without a
graph. Gate 3 asks it "by facts"; an empty root is no fact of "the complete LMX graph" (`S:120`).

## 2. The smallest honest way

**What the documents fix.**

- The program is two parts: "A program consists of the complete LMX graph and a binary image of compiled methods." (`S:120`)
- The graph is not in the C: "Generated C contains methods and `include` directives; it has no static mirror of LMX
  data, global R0 pointer or artificial DATA=CODE structure." (`S:131`)
- "The program graph is built once from its source and then only walked. … It never contains code that creates,
  checks and links graph nodes one by one" (`C:810-812`, the author's words of 16 December).

So your way is the documents' way: the graph is a text beside the binary, built at start by the one Reader and
Builder. One thing must be corrected in the documents: `KI:141` ("Generated loader | Allocate records and restore the
same links/names through common constructors"), `KI:151-152` ("A generated initialization method constructs or
restores the graph") and `C:94-96`, `C:147` still describe a loader that the translator generates. The words of
16 December are later and exclude it. No question to the author: the later rule decides; the four lines are edited.

**The open points.**

1. *Where the text lies, and what restores it.* **Corrected on 20 December by the author's word:** «в introduction
   в html заявлено что граф сериализется и восстанавливается, toLmx fromLmx описаны в документации подробно». I had
   written a form of my own here (the bytes of the sources joined into one file, not printed by the Printer). The
   documents already have the pair, and the start of a program is its second half:
   - "`sys.fromLmx(text)` constructs a pure graph from LMX text. Ordinary source files, in-memory Message text and
     `toLmx` output use the same grammar rules." (`H:2843`)
   - "Restoring a graph after a restart on the same platform does not require retranslating the entire program.
     Saved native descriptors bind to ready binary modules and named entries for a compatible machine interface; old
     machine addresses are not copied." (`H:2847`)
   - "Saving a Thread also includes its arena's legitimate tables, including call/native descriptors. … `sys.fromLmx`
     uses the common parser/builder, canonical strings, and link restoration. Module/entry identifiers and source
     paths persist rather than old-process machine addresses." (`KI:1191-1196`)

   So the text beside the binary is LMX text that `sys.fromLmx` reads: the program's source, or what `sys.toLmx`
   saved of its Thread, which is the same grammar. The start is `sys.fromLmx`, by the common parser and builder; the
   compiled methods are bound to their Structures by the saved descriptors, by module and entry name, never by an
   address. Both operators stand in `kernel/sys.lm2:16-25` (I first wrote that they do not; my search had cut its
   own output, and the lead corrected me); the Reader and the Builder are the «common parser/builder» under them.
2. *That it is the text that was translated.* The length and hash that I put into `main` are **withdrawn**: no
   document has them, and they were my addition. What the documents give is the rule of the binding: "Native entries
   bind only to a matching TypeRef-width/alignment ABI" (`KI:1199`).
3. *How a method reaches the root.* R0 receives the Thread, and the root is the Thread's graph: today the empty
   Structure of `kernel/stub.lm2:28-29`, then the built one. Another method reaches it through the Thread, by the one
   spelling `Thread\ref_lmx\current()`, which later becomes the hidden context parameter
   ([CURRENT-THREAD](CURRENT-THREAD-20261220.md)). No global root (`S:131`). A graph place is written as the root and
   one load of `storage[k]` per step of the path; `k` is known at translation. A read loads the record's value by its
   TYPE, `@(path)` is the address of the record, a write stores.
4. *Every program.* **Corrected by the author on 20 December.** I had written that a program which names no graph
   place does not read its text, and I had proposed to him to leave the whole matter to the interpreter. His words:
   «манипуляции с графом это основа языка и они не должны завиисеть от наличия интерпретатора (причем здесь
   интерпретатор?). По архитектуре все эти откомпилированные методы это просто проекция исполняемых частей графа»
   and «Парсер должен один раз строить чистый граф перед запуском нативного кода». So there is one rule and no
   condition: the parser builds the clean graph once, before the native code starts, in every program, the tool
   included. The walk does not decide whether `main` reads the text. The tool's own C changes by that start, and the
   generations are compared again.
5. *The cost.* The start of a program reads its whole source once; with the kernel as its source that is seconds
   today (the measure of the L1 reading, 19–20 December: one Reader, 5.9 s for a text of 1.24 MB). That is the
   Reader's speed, to be repaired there (`C:813-815`), not designed around. The seed of the kernel is then two files
   for a target, the C and the text of the graph ([BOOTSTRAP-LEAVES](BOOTSTRAP-LEAVES-20261220.md), section 1).

**Two consequences that the test will meet (D, for the lead).**

- *The fill of an omitted input.* `H:1448` lets the translator take the number only for a `const`. The author,
  15 December: «Конечные примитивы кладутся один раз при построении графа и при вызовах заполняется только кадр»,
  «граф меняется только явно в коде». So after `PlacesCheck\x\x := 5` the call `x\read()` returns 5.
  **Confirmed by the author on 20 December, against a proposal of mine** (that compiled code hold the declared value
  until the next explicit compilation): «оба этих твоих предложения разрушают архитектуру, в примерах в docs уже полно
  кода который использует граф для публикации, _компиляция не имеет никакого отношения к публикации в граф_. Граф тут
  вместе с Messages заменяет ООП … каким образом изменения в объекты могут попадать толкьо с какой-то компиляцией, где
  тогда по-твоему эти изменения должны храниться и откуда компилятор будет их брать???? Компилятор берет только чистый
  граф и ничего ни про какие кадры не знает -- он удаляет старую нативную реализаию целиком». So the fill of an
  omitted input reads the place of the graph at the call, always; only a `const` gives its number (`H:1448`). My
  allowance «the walk may keep the number where the unit neither writes the place nor takes its address» is
  withdrawn: code that is loaded later may write the place, and the unit cannot know it.
- *A call through the address of a method.* `places.lm2:161-162`: `chosen :@S @(PlacesCheck\pair\sum)`, then
  `chosen(1, …)`. With a graph that address is a graph address, and the call finds its function by the table
  "`{Structure address → native implementation descriptor}`" (`KI:1142-1144`), which is the other half of condition 4
  of the final check. The smallest form: the stub enters one row for each method whose address the unit takes. The
  list grows with those methods, not with the graph. I did not read what the walk writes for `:161` today.

## 3. Who, and the test

- Sonnet: the graph place in the walk (`kernel/walk.lm2:3357-3369`, the note `flat_graph_place`), the fill of an
  omitted input, the call through an address.
- Coder: the tool writes the `.lmx` file; the stub reads, compares and gives the root to the Thread; `main`.
- The test: `tests/places.lm2` as it stands, by generations 1 and 2, and one new group with a write: the path reads 3;
  `PlacesCheck\x\x := 5`; the path reads 5; `x\read()` returns 5; after `x\write(9)` the path still reads 5. Every
  number follows from the two sentences of 15 December. And one refusal: the `.lmx` file changed by one byte, the
  program does not start.
- The generations: the `.lmx` files of generations 2 and 3 are compared byte for byte, as the C texts are.

## 4. What the start's own code reads (asked by the lead, 20 December)

The Reader, the Builder and the start are compiled methods, and they run before the program's graph exists. What
do their calls read, if an omitted input reads its place of the graph?

- Not a graph that stands before the first reading: the C99 snapshot «самостоятельно разворачивает остальное
  окружение» (`html/introduction.ru.md`), and the graph is built from its source with no static mirror (`C:810-812`).
- Code with no graph is described: "An eligible machine L2 function may expose its direct C-compatible entry with
  explicit arguments, without an Lmx root, Message, prepared graph" (`KI:1176-1177`). And a value that needs no read:
  "For `const: a :int 5` it can use `5` directly … No graph read is needed" (`H:1448`).

So on the road from the start to the built graph every value is an actual the call supplies, a local, a value of an
active frame of the same declaration, or a `const`. **D**, what it asks:

1. The kernel's groups of numbers that are read by path (`Post\status\ok`, `Printer\field\frame`) are declared
   `const:` in the sources. Today the walk gives their numbers by an inference, «a group that holds places of
   literal values only» (`kernel/lower.lm2:105-124`, asked at `walk.lm2:3301`); that inference goes. One line is
   left: a `const` is its number, any other place of the graph is read.
2. A method that the start reaches before `sys.fromLmx` has returned and that would read a place of the graph is
   refused by the walk with a note. The same compiled method serves before and after, so it lives by that rule
   always.
3. After `sys.fromLmx` returns, the program's methods read the graph, and so does every kernel method the start
   does not reach.

Sonnet counts the reads on the start road; the count says how much of point 2 is work.
