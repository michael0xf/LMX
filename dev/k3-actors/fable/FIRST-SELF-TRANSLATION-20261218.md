# What must exist for the first self-translation (fable_pc, 18 December 2026)

**Status: draft 2** (the lead's decisions on the silent points are in; the code cells and the order are still owed). Ordered by Opus. The blocks the walk does not write yet are outside this list. Every item names
the document sentence that requires it and the place in `lmx-dev/kernel-3` that does it today, or «absent». Cells
marked *pending* wait for two short answers: Sonnet (what the bootstrap's output holds beyond the method functions,
and what writes the unit) and Haiku (the program that runs the chain today, its reach and its C doors).

**Marks.** A sentence in quotation marks with a place is a quotation. **D** marks a derivation of mine. **Silent**
means that no document sentence decides the point; the lead decides or asks the author. No code and no new
mechanism is proposed here.

## 1. What the documents call the self-build

| | Sentence | Place |
| --- | --- | --- |
| G1 | "1 \| The temporary bootstrap translator of `lmx-dev/bootstrap/` \| A throwaway kernel that can translate `src/`." "2 \| Generation 1 \| The first kernel built by the new kernel." "3 \| Generation 2 \| The proof of the fixed point." | `CORE.md:220-223` |
| G2 | "generation 1 translates the sources of `src/` into generation 2, generation 2 translates them into generation 3, and the two are equal byte for byte, with actual source, toolchain and artifact evidence" | `CORE.md:874-876` |
| G3 | "no former runtime or Python bootstrap is linked into generation 1 or used to build generations 2 and 3" | `CORE.md:234-235` |
| G4 | "The seed is the C snapshot of generation 2. Before anything is removed, the seed is restored on a clean clone that has neither `build/` nor the bootstrap translator nor a product of the former line, and the self-build of `src/` is repeated from it." | `CORE.md:237-239` |
| G5 | The author, 18 December, as Opus relayed it: «А все служебные методы очевидно присутствуют и в LMX в самособирающейся версии. Вы парсер-то написали? Если вы написали парсер на LMX то убирайте уже затравку.» and «все служебное генерится и компилируется общим путем» | `ONE-PASS-DESIGN-1216.md` 13.10 |
| G6 | The author, 17 December: «Самосборщик обходит это теми же станадртными средствами -- используя готовые бинарники для самосборки, а инзначальный бинарник ядра на новой платформе собирается из отпечатка генерируемого Си» | `LMX_blog/2026-12-17-graph-and-expressions-without-translation.md` |

G3 matters for everything below: the C that the Python bootstrap adds to a native today (its runtime) may not be in
generation 1 either. So whatever of it a kernel program really uses must have its writer in the kernel's own
sources, translated by the general path (G5).

## 2. The list

### A. The program and its start

| # | What must exist | Sentence | In kernel-3 today | Depends on |
| --- | --- | --- | --- | --- |
| A1 | The first program: the translator of `src/`, as a program with R0. The documents name it the build tool. | "`src/tool/` holds the build tool. Its recipe is LMX data: the list of components, their order, their products and the checks of the build. The tool reads the recipe; it does not carry texts of headers or of generated code inside itself." (`CORE.md:196-198`) | *pending* (Haiku: which test or driver runs the chain from a source file to C text today). No `tool` folder and no recipe exist. | A2, C1–C5 |
| A2 | R0 under the stub, with the graph pointer in a local. | "R0 is the root method of an L3 Thread under the supervising stub: it has no DATA and no user arguments, and the pointer to the graph is its local." (`CORE.md:66`). It is also an acceptance condition: "a running program that is the graph and native methods only, the graph pointer in a local of R0" (`CORE.md:252-254`). | The stub: `executor.lm2` (424 lines). The entry of R0 in the new route: absent (the lead: the case `x check` of `PlacesCheck` waits for it). | A3, B1, B2 |
| A3 | The program's graph read from its own text at start; the entries bound to its Structures. | Section 6a of the actor map (`ACTOR-MAP-20261218.md`), with its sentences: `CORE.md:291-294`, `html/LMX_semantics.en.md:2827`, `:2831`. | Reading: the parser service started by the stub (`executor.lm2:129`, `parser_service.lm2`). Binding the entries of a binary to the Structures of a graph read at start: *pending* (Sonnet). | C1, B3 |
| A4 | The launch values reach R0 as an ordinary Message. | "If the supervising stub has values to deliver, it sends an ordinary Message; this does not create R0 launch arguments." (`html/LMX_semantics.en.md:3392`) | `executor_mail.lm2:63-111` (`ExecutorMail … post` of `argc`, `argv`). | B2 |

**D1.** A translator made only of machine L2 methods with explicit arguments needs no graph of its own at all
("without an Lmx root, Message, prepared graph", `kernel-implementation.en.md:1179`), so A3 is needed only as far as
the translator's own methods name places of its graph. But A2 is required whatever the methods need, because the
acceptance of the first build names R0 (`CORE.md:252-254`).

### B. The base at run time

| # | What must exist | Sentence | In kernel-3 today | Depends on |
| --- | --- | --- | --- | --- |
| B1 | The arena of the first Message and the primary descriptions, brought up in the fixed order. | "1. The arena of the first Message gives the first chunk. 2. The primary descriptions are placed at stable addresses before any other record […] 5. Only then the first ordinary record is issued." (`CORE.md:162-170`) | `message.lm2` (`Message … open`), `arena.lm2`, `types.lm2:291` (`start`), `:306-375` (`system`, the 33 descriptors), `records.lm2`. | — |
| B2 | One Thread, one Message, the roots of its own run; nothing more of the Thread component. | "The first build has the first four in their smallest form: one Thread, one Message, the roots its own run needs." (`CORE.md:154`); "mail, scheduling, saving of a Thread and collection extend them and replace nothing" (`CORE.md:66`) | `thread.lm2`, `message.lm2`, `execution_roots.lm2`. | B1 |
| B3 | The name table for what the translator itself reads and prints. | "`names` \| Canonical identifier strings and the table `{value address → name}`." (`CORE.md:145`); the walk writes a method "looking names up back and up" (`CORE.md:829`) | `names.lm2` (581 lines; its own reach is 29 to 59 methods, Haiku's part C). | B1 |
| B4 | The TYPE descriptors that the translated program itself needs while it runs. | "Before a graph enters compilation, the descriptions referenced by its finished records must be available." (`html/LMX_semantics.en.md:221`) | Made at the start of every canonical arena (`types.lm2:306-375`). What the bootstrap adds as C statics: *pending* (Sonnet). | B1 |

### C. The chain from text to C

| # | What must exist | Sentence | In kernel-3 today | Depends on |
| --- | --- | --- | --- | --- |
| C1 | The parser and the graph builder read every form the kernel's sources use. | "The parser is one pass […] The graph builder makes the clean graph from that material" (`CORE.md` §8, `#one-pass-reader`) | `reader.lm2`, `operations.lm2`, `fold.lm2`, `builder.lm2`. The forms still refused: the lead's count, not mine. | B1, B3 |
| C2 | One walk writes each method; L1, then C. | "One walk over the finished graph then writes a method" (`CORE.md:829`); "For a processor, the translation stages are L3 → L2 → L1 → C99 → L0." (`html/LMX_semantics.en.md:76`) | `walk.lm2`; the writers `l1_*.lm2`. Outside this list, as ordered. | C1 |
| C3 | The unit: one C function per method, and nothing that builds or mirrors the graph. | "The generated C holds one function per method […] It never contains code that creates, checks and links graph nodes one by one, and no static mirror of the graph" (`CORE.md:804-806`) | *pending* (Sonnet: which of `l1_unit`, `l1_emit_header`, `l1_headers`, `lower_unit` the new route reuses, and what has no writer). | C2 |
| C4 | The C declarations printed by receivers from records written in LMX. | "The facts of the C interface are records written in LMX […] The receivers of the block `sys.c\…` print the C declarations from these records as they are written. Nobody writes a C declaration by hand, in L1 or in C." (`CORE.md:210-213`) | `l1_receivers.lm2`, `cdoor_records.lm2`, `layout.lm2`, `thread_tls.lm2` (`sys.c\tls`). | C3 |
| C5 | Files in, C text out. | A1's sentence ("its products"); G2 ("translates the sources of `src/`") | The doors are in `platform.lm2:59-75` (`c.fopen`, `c.fclose`, `c.fread`, `c.fwrite`) and `:19-42` (`c.puts`, `c.fputs`, `c.exit`). The doors inside the translator's reach: *pending* (Haiku). | A4 |
| C6 | The recipe names the list of executed checks, and for the first build that list is empty. | "the list of such checks of the first closure is empty, and the recipe of the build tool records the empty list explicitly. The first translator refuses a source that needs an executed check; it never skips the check and never hands it to the former runtime." (`CORE.md:270-273`) | absent | A1 |

### D. What the first self-translation does not need

| What | Why not yet | Sentence |
| --- | --- | --- |
| The interpreter, and `test` | Its phase "enters the build chain with the interpreter"; the first closure has no `test`. The author: «интерпертатор будет первой задачей после самосборки». | `CORE.md:267-273`; `CORE.md` `#kernel-actors` |
| Mail beyond the one letter of A4, scheduling, `sys.endturn`, saving of a Thread, collection | "then mail, `sys.endturn`, saving of a Thread, collection" come after the first four of the Thread component. | `CORE.md:154` |
| The native table and the general entry by a node | Needed for a call that is not a known native-to-native call. Whether the kernel's own sources make such a call (a method called through a pointer): *pending* (Sonnet). If they do, this row moves to section C. | `CORE.md:203-206` |
| The name service, the printer and the translator as separate Threads | The lead's order: the actor work follows the first native of the new lowering. See the silent point S1. | `ACTOR-MAP-20261218.md`, section 7 |
| `toLmx`, the Mix anchors, SLJIT, the callback carrier | No sentence ties them to the first build. | — |

## 3. The five questions, answered

1. **Which program is the first.** The translator of the kernel's sources, as a program with R0: by the documents,
   the build tool that reads its recipe (A1, A2). Its graph is read from its own text at start (A3), and it needs
   that graph only where its methods name places of it (D1). The smallest set of modules is the reach of its entry;
   by Haiku's part C the parser with the builder reaches 579 methods and the lowering 607, the name table 29 to 59.
   The exact set for the one program: *pending* (Haiku).
2. **What the entry receives and gives back.** It receives the launch values as an ordinary Message (A4) and reads
   its recipe: the components, their order, their products, the checks (A1). It gives back the C text of each
   component as a file, and diagnostics. `sys.translate` has the same contract inside a program: "Produce L1 text
   and diagnostics, returned as an ordinary Structure with `l1` and `errors`" (`html/LMX_semantics.en.md:3753`).
   The doors: file and stream doors of `platform.lm2`; the rest *pending* (Haiku).
3. **What of the bootstrap's output has no writer in the new route.** *Pending* (Sonnet). By G3 and G5 every piece
   that a kernel program uses while it runs must come from the kernel's own sources by the general path; a piece
   that nothing uses simply goes.
4. **What the first self-translation really needs.** Sections A, B and C. Section D lists what belongs to the
   interpreter or to later, each with its sentence.
5. **How the equality of the generations is checked.** See section 4.

## 4. The check of the generations, by the documents

| # | Gate | Sentence |
| --- | --- | --- |
| E1 | Generation 2 and generation 3 are equal byte for byte, on WSL Ubuntu, in two different build directories. | `CORE.md:249-251` |
| E2 | The form gate is zero for every file of `src/`. | `CORE.md:247-248` |
| E3 | The five conditions hold by facts: one parse, one clean graph, the flat node with the reserve in an arena table, a running program that is the graph and native methods only, the graph pointer in a local of R0. | `CORE.md:252-254` |
| E4 | The base self-checks pass: the layout and alignment of a value record, `uninit` as a TypeRef alone, the instance descriptor of an Array declared without an initializer, records of different types in one chunk, stable addresses when the arena grows, one TypeRef for equal requirements, rows of the name table, the reserve of a dynamic Array. | `CORE.md:255-258` |
| E5 | The tests are written in the current forms only, and every expected result is derived from a rule, never fitted to a run. | `CORE.md:259-260` |
| E6 | Call semantics are checked in generations 1 AND 2, "Matching generations alone cannot identify a binding error": a sibling reading a current value through an omitted formal, an uninitialized source filled in the active frame, a sibling overwriting its own formal, a helper writing a free outer name, independent calls, recursion using its own input after return. | `CORE.md:261-266` |
| E7 | No check of a build is passed over; the empty list is recorded in the recipe (C6). | `CORE.md:267-273` |
| E8 | The seed, the C snapshot of generation 2, restores on a clean clone (G4). After it the sources go to `src/` and are committed with the seed. | `CORE.md:237-240`, `:274`; `AGENT_RULES.md#full-builds-on-wsl` |

Which test native answers E4 and E6 today: *pending* (Haiku).

**D2 (what "equal byte for byte" compares).** The documents say "generations", and call the seed "the C snapshot of
generation 2". So the C text of generation 2 against the C text of generation 3 is the comparison the documents
name. Whether the binaries are compared too is **silent**; with one pinned TinyCC equal C gives equal objects, so
comparing them costs nothing and proves the toolchain evidence that G2 asks for.

## 5. The silent points, and the lead's decisions on them (Opus, 18 December)

- **S1. One Thread or actors in the first self-translation. Decided by the lead:** ONE Thread with one Message, by
  `CORE.md:154`: "The first build has the first four in their smallest form: one Thread, one Message, the roots its
  own run needs." The author's order of 18 December shapes the code now, not the number of Threads of that first
  run: no module-level state; every tool takes all it needs as arguments and writes only its own arena, so that each
  can become a Thread without a change of its body. The split into Threads follows the equality of generations 2
  and 3, and the equality is then taken again. The lead tells the author, who may change it.
- **S2. The C `main` of a program belongs to the stub** (loading and exit). No document names it; this is a
  derivation, accepted by the lead.
  - Today no LMX source holds it. The Python bootstrap prints it: `lmx-dev/bootstrap/compiler.py:1492-1494`
    (`int main(void) {` … `int result = lm_R0();`), and `:1470` (`static int lm_R0(void)`), which calls the
    bootstrap's own `lm_context_init`, `lm_build_graph`, `lm_register_methods` and then the entry of the case.
  - The stub's work exists as methods that test code drives: `Executor … open` (`executor.lm2:58`), `… run`
    (`:215`), `… close` (`:341`), and the post of the launch values (`executor_mail.lm2:98-111`).
  - What the new route must print: ONE C function `main` with `argc` and `argv`, generated by the general path from
    a method of the stub in the kernel's sources, whose body is those four steps in that order (open, post the
    launch values, run R0, close) and which returns the root's exit value ("The root's last evaluated expression
    supplies the file's exit value", `html/LMX_semantics.en.md`, `#root-reference-boundary`). It is a direct
    C-compatible entry of a machine L2 method (`kernel-implementation.en.md:1179`). How a method is given the C
    name `main` is not said by any document: **silent**.
- **S3. Where the recipe and the sources are named. Decided by the lead:** their paths come in the Message from
  the stub (`html/LMX_semantics.en.md:3392`); the existing post of `argc` and `argv` is that way.
- **S4. Generation 1 and the bootstrap's runtime. The lead's reading** (marked as his): `CORE.md:234` forbids
  LINKING a former runtime or the bootstrap into generation 1. The helper C text that the bootstrap prints into its
  own output is that throwaway translator's output, and the sentence does not name it. Generations 2 and 3 hold
  only what the kernel's own writers print. So S4 does not hold up generation 1; but every helper that a kernel
  program USES stays on this list as a missing writer of the new route (section 2, and question 3).
- **D2 is accepted:** the gate compares the C text; the binaries are compared as well, as toolchain evidence, not
  as a gate of the language.

## 6. The order (owed)

The missing items sorted by dependency, each with its size in methods or lines, follow when Sonnet's and Haiku's
answers are in.
