# What must exist for the first self-translation (fable_pc, 18 December 2026)

**Status: draft 4** (the lead's decisions, Sonnet's answers and the two points of section 3b are in; and Haiku's facts are in). Ordered by Opus. The blocks the walk does not write yet are outside this list. Every item names
the document sentence that requires it and the place in `lmx-dev/kernel-3` that does it today, or «absent». Cells
marked *pending* waited for two short answers, which are now in: Sonnet (what the bootstrap's output holds beyond the method functions,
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
| A1 | The first program: the translator of `src/`, as a program with R0. The documents name it the build tool. | "`src/tool/` holds the build tool. Its recipe is LMX data: the list of components, their order, their products and the checks of the build. The tool reads the recipe; it does not carry texts of headers or of generated code inside itself." (`CORE.md:196-198`) | One program runs the chain from source files to C text today, and it is test code: `tests/flat_driver.lm2` (`FlatDriver\run`, line 11; it prints to `stdout`). No `tool` folder and no recipe exist. | A2, C1–C5 |
| A2 | R0 under the stub, with the graph pointer in a local. | "R0 is the root method of an L3 Thread under the supervising stub: it has no DATA and no user arguments, and the pointer to the graph is its local." (`CORE.md:66`). It is also an acceptance condition: "a running program that is the graph and native methods only, the graph pointer in a local of R0" (`CORE.md:252-254`). | The stub: `executor.lm2` (424 lines). The entry of R0 in the new route: absent (the lead: the case `x check` of `PlacesCheck` waits for it). | A3, B1, B2 |
| A3 | The program's graph read from its own text at start; the entries bound to its Structures. | Section 6a of the actor map (`ACTOR-MAP-20261218.md`), with its sentences: `CORE.md:291-294`, `html/LMX_semantics.en.md:2827`, `:2831`. | Reading: the parser service started by the stub (`executor.lm2:129`, `parser_service.lm2`). Reading the PROGRAM'S OWN text at start and binding the entries of its binary to that graph: absent (Sonnet: "no kernel-3 module restores the kernel's own graph"). | C1, B3 |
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
| B4 | The TYPE descriptors that the translated program itself needs while it runs. | "Before a graph enters compilation, the descriptions referenced by its finished records must be available." (`html/LMX_semantics.en.md:221`) | Made at the start of every canonical arena (`types.lm2:306-375`). The TYPE statics that the bootstrap prints into its C: not read by Sonnet, so not known. | B1 |

### C. The chain from text to C

| # | What must exist | Sentence | In kernel-3 today | Depends on |
| --- | --- | --- | --- | --- |
| C1 | The parser and the graph builder read every form the kernel's sources use. | "The parser is one pass […] The graph builder makes the clean graph from that material" (`CORE.md` §8, `#one-pass-reader`) | `reader.lm2`, `operations.lm2`, `fold.lm2`, `builder.lm2`. The forms still refused: the lead's count, not mine. | B1, B3 |
| C2 | One walk writes each method; L1, then C. | "One walk over the finished graph then writes a method" (`CORE.md:829`); "For a processor, the translation stages are L3 → L2 → L1 → C99 → L0." (`html/LMX_semantics.en.md:76`) | `walk.lm2`; the writers `l1_*.lm2`. Outside this list, as ordered. | C1 |
| C3 | The unit: one C function per method, and nothing that builds or mirrors the graph. | "The generated C holds one function per method […] It never contains code that creates, checks and links graph nodes one by one, and no static mirror of the graph" (`CORE.md:804-806`) | Reused unchanged by the flat route (Sonnet, measured): `L1Unit … write` (`l1_unit.lm2`: head, prototypes, functions, tls registry, atomics) and `L1EmitFn … unit_text` (one C function per CODE method, DATA as parameters). Reused through them, not tested by the flat driver with record layouts: `l1_emit_header.lm2`, `l1_headers.lm2`. Not used and not wanted: `LowerPlan` (`lower_unit.lm2`), the old writer of registries, graph inits and the tree restore. **No writer:** the entries of a unit and `main`/R0 (today a hand-written `external:` group, `tests/flat-places-entry.txt`, and a `main` appended by a shell script), and the root of the declarations (today the fixed line `include: "<stddef.h>"`). | C2 |
| C4 | The C declarations printed by receivers from records written in LMX. | "The facts of the C interface are records written in LMX […] The receivers of the block `sys.c\…` print the C declarations from these records as they are written. Nobody writes a C declaration by hand, in L1 or in C." (`CORE.md:210-213`) | `l1_receivers.lm2`, `cdoor_records.lm2`, `layout.lm2`, `thread_tls.lm2` (`sys.c\tls`). | C3 |
| C5 | Files in, C text out. | A1's sentence ("its products"); G2 ("translates the sources of `src/`") | The doors are in `platform.lm2:59-75` (`c.fopen`, `c.fclose`, `c.fread`, `c.fwrite`) and `:19-42` (`c.puts`, `c.fputs`, `c.exit`). In the reach of today's driver: 38 C names, the file doors among them (`c.fopen` `platform.lm2:59`, `c.fread` `:73`, `c.fclose` `:64`); nothing in `kernel/` writes a product to a file. | A4 |
| C6 | The recipe names the list of executed checks, and for the first build that list is empty. | "the list of such checks of the first closure is empty, and the recipe of the build tool records the empty list explicitly. The first translator refuses a source that needs an executed check; it never skips the check and never hands it to the former runtime." (`CORE.md:270-273`) | absent | A1 |

### D. What the first self-translation does not need

| What | Why not yet | Sentence |
| --- | --- | --- |
| The interpreter, and `test` | Its phase "enters the build chain with the interpreter"; the first closure has no `test`. The author: «интерпертатор будет первой задачей после самосборки». | `CORE.md:267-273`; `CORE.md` `#kernel-actors` |
| Mail beyond the one letter of A4, scheduling, `sys.endturn`, saving of a Thread, collection | "then mail, `sys.endturn`, saving of a Thread, collection" come after the first four of the Thread component. | `CORE.md:154` |
| The native table and the general entry by a node | Sonnet: the registration and the entry descriptors are "used only to reach a method by a descriptor (calls through a pointer, mail, the interpreter bridge); the flat route has no such need yet". R0 needs them neither (section 3b). | `CORE.md:203-206` |
| The name service, the printer and the translator as separate Threads | The lead's order: the actor work follows the first native of the new lowering. See the silent point S1. | `ACTOR-MAP-20261218.md`, section 7 |
| `toLmx`, the Mix anchors, SLJIT, the callback carrier | No sentence ties them to the first build. | — |

## 3. The five questions, answered

1. **Which program is the first.** The translator of the kernel's sources, as a program with R0: by the documents,
   the build tool that reads its recipe (A1, A2). Its graph would be read from its own text at start (A3), and it needs
   that graph only where its methods name places of it (D1); none does, so in the first build the stub reads no
   program text and the Thread gets one empty root (the lead, 20 December). The smallest set of modules is the reach of its entry;
   by Haiku's part C the parser with the builder reaches 579 methods and the lowering 607, the name table 29 to 59.
   The one program that runs the chain today, `FlatDriver\arena_to_int\unit` of `tests/flat_driver.lm2`, reaches
   1 275 methods in 69 modules, 64 of them of `kernel/` (Haiku's census,
   `dev/k3-actors/haiku/CENSUS-FLAT-CHAIN-20261218.md`). The modules by component:
   [COMPONENTS-20261218.md](COMPONENTS-20261218.md).
2. **What the entry receives and gives back.** It receives the launch values as an ordinary Message (A4) and reads
   its recipe: the components, their order, their products, the checks (A1). It gives back the C text of each
   component as a file, and diagnostics. `sys.translate` has the same contract inside a program: "Produce L1 text
   and diagnostics, returned as an ordinary Structure with `l1` and `errors`" (`html/LMX_semantics.en.md:3753`).
   The doors: 38 C names in that reach and 57 `include` lines in 42 modules (the census, section 3); the file and
   stream doors are those of `platform.lm2`.
3. **What of the bootstrap's output has no writer in the new route.** See section 3a. By G3 and G5 every piece
   that a kernel program uses while it runs must come from the kernel's own sources by the general path; a piece
   that nothing uses simply goes.
4. **What the first self-translation really needs.** Sections A, B and C. Section D lists what belongs to the
   interpreter or to later, each with its sentence.
5. **How the equality of the generations is checked.** See section 4.

## 3a. The bootstrap's output beyond the method functions (Sonnet's answer, 18 December)

All of these are C text written by Python. "Measured" and "not verified" are Sonnet's words; I have re-read none
of the lines.

| Piece (where the bootstrap prints it) | Used by a kernel program while it runs | The same work in the kernel's LMX | In the new route |
| --- | --- | --- | --- |
| `lm_build_graph` (`graph.py:1542`), with `lm_structure`, `lm_record`, `lm_backing` and the chunk allocator (`runtime.py:150-211`) | Runs at the start of every native and builds the whole program's own graph (measured: 45.1 of 63.9 MB). Read afterwards, as far as found, only by the paths of five blocks that name `RecordWords\absent`, `…\length_word`, `…\type_word` (`binding.lm2:4340`, `expression.lm2:~814`, `typing.lm2:207, 318, 322, 882`); not verified. | For the text a program reads: `types.lm2`, `names.lm2`, `graph.lm2`, the parser and the builder. For the program's OWN graph: none. | Goes (C1 of the actor map). The five blocks were the only places of the kernel's own graph that its code named, and they are moved (Sonnet's count, as the lead relayed it on 18 December); a program that names its own graph gets it by A3. |
| `lm_names`, `lm_intern` (`runtime.py:255`), `lm_name_at` (`:522`) | Used by the graph build above. Whether a kernel method calls `lm_intern` at run time: not verified. | `names.lm2` (`Names … intern`, `… lookup`), used at run time for the text being read. | Goes with the graph build. |
| The context: `lm_context_init` (`runtime.py:551`), `Ctx *lm_e`, frame records, `LmEntry_…` wrappers | Every method of the old path receives it. | — | Does not exist: the functions of the flat route take their DATA as parameters and call one another directly (measured, S162–S183). |
| `lm_register_methods` (`compiler.py:949`) and the entry descriptors | Only to reach a method by a descriptor: a call through a pointer, mail, the bridge to the interpreter. | `tables.lm2`, `calls.lm2` hold the native table of an arena. | No need yet. The entries a unit exports are the methods of its `external:` group (`l1_unit.lm2:~44`). |
| `lm_R0` (`compiler.py:1455`) and `main` (`:1488`) | The entry of the process. | The stub's methods exist (`executor.lm2:58`, `:215`, `:341`); no unit-level `main`. | **No writer** (A2, S2). |
| The atomic text | Where a unit uses atomics. | Written in LMX: `L1Receivers … atomic_text` (`l1_unit.lm2:~45`). | Has its writer. |
| The callback pieces | Where `sys.c\callback` is used. | `lower_callback.lm2`, on the old path only. | Not needed by the first self-translation (section D). |
| The TYPE statics (`lm_t_<n>`, `compiler.py:331-356`) | Yes, but only by the bootstrap's own runtime model (section 3b). | The descriptors are made at the start of every canonical arena (`types.lm2:306-375`) and are data of that arena. | Go: the unit prints no TYPE static (section 3b). |

## 3b. Two points read for the lead (18 December)

### The TYPE statics of the bootstrap's C

**What they are** (read in `lmx-dev/bootstrap/compiler.py`; `graph.py` and the whole of `runtime.py` not read line by
line). `static_type` (`compiler.py:331-336`) gives each TYPE that the translated program names a C static
`lm_t_<n>`; `lm_types_init` (`:355-356`) fills them once at start by `lm_type(e, "int", size, alignment)`,
`lm_type_target` and `lm_array_type`, which make descriptions in the bootstrap's own context `LmContext`
(`runtime.py:465-547`). They are read at run time in four places, all of the bootstrap's own model of values:

1. the build of the program's own graph (`graph.py:1001-1151`: the records and Arrays of that graph);
2. the construction of a record model (`compiler.py:1127-1157`, `instances`: `lm_structure(e, type, …)`,
   `lm_record(e, type, …)`);
3. an LMX Array made inside a method (`compiler.py:2222`, `:2233`: `lm_array(e, type, …)`), for example a local
   Array with an initializer;
4. the type of an absent value (`compiler.py:1147-1150`).

They are not the kernel's TYPE descriptors. Those are records that the kernel's own code makes in its arenas at
the start of a canonical arena (`types.lm2:306-375`) and finds through the arena.

**Does a program of the new route need a TypeRef at run time?** By the documents a TypeRef stands only before the
value of a record in an arena:

- "In `{type value}`, `type` holds a **TypeRef** to the complete type description" and "Runtime values are
  allocated in storage regions called **arenas**" (`html/LMX_semantics.en.md:101`).
- "A native local has no TypeRef before it. Its type follows from the contract of the call and of the place."
  (`CORE.md:209`); "An activation's native locals need not carry arena value-record headers." (`CORE.md` §8).
- "`type(x)` возвращает объявленный тип из записи `{type value}`" (redesign 01 §8): it reads a record.
- "An explicit graph read or write in L2 becomes a memory access by address." (`CORE.md:358`): no TypeRef is read
  to do it.

So a native method needs a TypeRef only where it WRITES a record into an arena, and then it takes the descriptor
from that arena's base (B1), as the kernel's code does today (`Types … int(arena)` and the like). Nothing of that
is a C static.

**Recommendation.** The unit of the new route prints no TYPE static. Of the four uses, 1 and 4 go with the graph
build; 2 has no place in a unit of methods. Use 3 is the one to look at: the kernel's sources declare a few local
Arrays with initializers (my count by grep: 34 declarations in 17 files, for example `spellings :[]@char ["+" "*"
…]` at `l1_emit_expr.lm2:172` and `names :[]@char ["auto" …]` at `l1_text.lm2:24`). As native locals they carry no
TypeRef, so each is C storage of its element type. What the flat route writes for them today I have not read; it
is a question for whoever writes the blocks, and it belongs to the walk's unwritten forms, not to this list.

### D3: may the stub call R0 directly in the first build?

**Yes. D3 is withdrawn.** No sentence requires that R0 be found by the address of its Structure.

- What the documents require of the start: "Program startup always starts R0 as an ordinary L3 Thread beneath the
  stub parent and executes its CODE from the beginning. R0 has no DATA or user actuals"
  (`kernel-implementation.en.md:930-931`); "R0's compiled form is an ordinary C method with a local pointer to the
  R0 graph." (`CORE.md:293-294`); "Internal Thread launch parameters and the native method's local graph pointer
  are runtime concerns, not user arguments or hidden graph fields." (`kernel-implementation.en.md:933-935`).
- What they say of a call whose target is known: "a known native-to-native call is a direct C call with the actual
  values and the hidden place arguments its contract needs" (`CORE.md:204-205`); "Prepared native dispatch does not
  repeat source-name lookup merely to make a known direct call." (`CORE.md:311-312`).
- The table is for the other case: "An arena service table maps Structure addresses to those descriptors.
  `sys.native(@S)` reads that mapping" (`html/LMX_semantics.en.md:3790`), and "A dynamic call in a native Thread
  uses a registered variant of its target." (`html:3792`).

In the first build the stub and its program are translated together, so R0 is known to the stub: a known call.
The search by address is the generic way of `executor.lm2` (`:160`, `:170`, the body taken from the Thread), which
serves a body not known at translation: a child made at run time, a letter. Those come with "then mail"
(`CORE.md:154`), after the first build.

**Recommendation.** The stub's `main` makes the one Message and the one Thread, makes the Thread current, and calls
the function of R0 directly, giving it the root as its node; R0 keeps that pointer in a local, as the acceptance
condition asks (`CORE.md:252-254`). No native table, no registration and no entry by a descriptor are printed for
the first build.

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

**The test natives for E4 and E6 today** (Haiku's census, section 4; I confirmed the call-semantics rows by reading
`tests/places.lm2`).

| Check | Where |
| --- | --- |
| E4, layout and alignment of a value record | `tests/physical.lm2:9-30` |
| E4, `uninit` of a scalar and of a pointer as a TypeRef alone | **no case** |
| E4, records of different types in one chunk | `tests/physical.lm2`, from line 64 |
| E4, stable addresses when the arena grows | **no case** (the nearest checks placement, not growth) |
| E4, rows of the name table | `tests/names_index.lm2:42-92` |
| E4, the reserve of a dynamic Array | `tests/arrays.lm2:104-121` |
| E6, a sibling reading a current value through an omitted formal | `tests/places.lm2`: `a\fill` and `x\check` call `read()` with no actual (lines 9-13, 21-31; run 85-88) |
| E6, a sibling overwriting its own formal | `tests/places.lm2`: `read(7)`, `write(9)`; `n\check(n := 1)` (run 93) |
| E6, recursion using its own input after return | `tests/places.lm2`: `n\shared(5)` (lines 57-61; run 95-96) |
| E6, a helper writing a free outer name | `tests/places.lm2`: `edit\set` (lines 37-41; run 98-99) |

The instance descriptor of an Array declared without an initializer, one TypeRef for equal requirements, an
uninitialized source filled in the active frame and independent calls were not in my question to Haiku; nobody has
looked for their cases yet. Two cases of E4 are missing and have to be written before the gate can be taken.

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
    C-compatible entry of a machine L2 method (`kernel-implementation.en.md:1179`). The C name is not silent (the lead, 18 December): "`external`
    and `prototype` describe export and declaration" (`docs/spec/L1_spec_en.md:469`), and the writer exports a member
    of a top-level group named `external` under its written name (`l1_emit_fn.lm2:274-276`). So the stub's method is
    `main` inside `external:`.
- **S3. Where the recipe and the sources are named. Decided by the lead:** their paths come in the Message from
  the stub (`html/LMX_semantics.en.md:3392`); the existing post of `argc` and `argv` is that way.
- **S4. Generation 1 and the bootstrap's runtime. The lead's reading** (marked as his): `CORE.md:234` forbids
  LINKING a former runtime or the bootstrap into generation 1. The helper C text that the bootstrap prints into its
  own output is that throwaway translator's output, and the sentence does not name it. Generations 2 and 3 hold
  only what the kernel's own writers print. So S4 does not hold up generation 1; but every helper that a kernel
  program USES stays on this list as a missing writer of the new route (section 2, and question 3).
- **D2 is accepted:** the gate compares the C text; the binaries are compared as well, as toolchain evidence, not
  as a gate of the language.

## 6. The order: the missing items by dependency (preliminary; Haiku's sizes are still owed)

Each item needs the ones above it. "Size" is what is known today: the lines of the kernel-3 sources that the item
touches or reuses (Haiku's table of modules), or «new» where nothing exists. The walk's unwritten blocks stand
outside the list, as ordered; they run beside items 2 to 4.

| # | Item | Why it comes here | Size known today |
| --- | --- | --- | --- |
| 1 | **Withdrawn (18 December): the item is empty.** I had listed the eight L1 writers as keeping a buffer in module-level places. They do not: `out`, `used`, `room` and the other fields are the DATA of the method group (`L1CName`, `L1EmitDecl`, `L1EmitExpr`, `L1EmitFn`, `L1EmitHeader`, `L1EmitStmt`, `L1Receivers`; `L1Text` has no DATA at its top), and the helpers of the group write them as free outer names. | "Each invocation owns its formals, CODE locals, control and result … A free lexical name with no declaration in the callee's DATA or CODE denotes its active outer owner's place." (`CORE.md:13`). So two calls at once share nothing, and no place outlives its call; the text a writer returns is its result, a heap pointer that the caller frees. | Checked by a textual count of mine over `kernel/` and `tests/`, with three places read by eye: (a) no path from another file names a DATA field of the eight groups; (b) the calls from outside the owner into a nested group go to `L1Text\words`, `\ctype`, `\struct_tag`, `\paths` (25 kernel sites; `L1Text` has no DATA to name), `L1EmitDecl\code_child\check` (2), `L1Receivers\atomic_text\unit` (1) and, from tests only, the `rule` texts of `L1EmitExpr` and `L1EmitStmt`; none of these nested groups names a place of its owner. So a call from outside the owner (Sonnet's `flat_owner`) needs no owner place in these modules: the hidden owner argument has nothing to carry. Where such a method did name an outer place, the rule would give it a place of its own from the declaration's source ("In the absence of an active owner the usual value source rules apply", `html/LMX_semantics.en.md:3451`), still shared with nobody. The five `RecordWords` readers were the only real graph places, and they are moved (Sonnet's count). |
| 2 | The root of the declarations of a unit: the includes, layouts and prototypes printed from the records of the unit's own modules (C4). | Today it is one fixed line. Every later item prints a real unit. | Reuses `l1_unit` 117, `l1_emit_header` 371, `l1_headers` 952, `l1_receivers` 348, `layout` 1 117 lines; not yet run by the flat driver with record layouts or a tls registry. |
| 3 | The entries of a unit, generated: which methods a unit exports. | Today the `external:` group is written by hand (`tests/flat-places-entry.txt`). | `l1_unit.lm2:~44` (`exports`) exists; the generation of the group: new. |
| 4 | The start of R0 with the bare Thread (the lead, 19 December): the Message opened, one empty root Structure made in it (the stub reads no program text; the lead, 20 December), `Message\arena_graph\thread(arena graph)`, R0's function called DIRECTLY by the stub with the Thread as its one runtime parameter (nothing is made current, item 6a; the launch record is the field `launch` of the Thread). No mailbox, no schedule, no manager, no native table. | "one Thread, one Message, the roots its own run needs" (`CORE.md:154`); R0 is known to the stub at translation, so it is a known call. | `message.lm2:67-70` and `:86-137` exist; R0's function that takes the root: new. By my call graph the stub's steps add 25 kernel methods to the reach of the translation ([design](BUILD-TOOL-20261218.md), section (f)). |
| 5 | The stub's `main` with `argc` and `argv`: open, post the launch values, run R0, close, return the exit value (S2). | It calls item 4. | `executor` 424 and `executor_mail` 291 lines exist as methods; the `main` method: new; its C name comes from the group `external:` (`docs/spec/L1_spec_en.md:469`, `l1_emit_fn.lm2:274-276`). |
| 6 | The build tool with its recipe (A1, C5, C6): take the paths from the Message, read each source, parse and build its graph, walk it, write L1 and C, write the file; the recipe as LMX data with the empty list of executed checks. | It is the program that items 1 to 5 exist for. | New. The doors are in `platform` 238 lines. Today's stand-in, the flat driver, reaches 1 275 methods in 69 modules; its loops are test code (`tests/walk_shadow.lm2`, 25 methods). The design: [BUILD-TOOL-20261218.md](BUILD-TOOL-20261218.md). |
| 6a | The hand-written C leaves the translator, after the first self-translation and before the acceptance (the lead's decisions of 18 December; [the note](UNIT-DECLARATIONS-20261218.md), sections 6.1 and 6.5). **(1) The atomics** become ordinary doors `c.__atomic_load`, `c.__atomic_store`, `c.__atomic_exchange` with three `prototype:` records and three constants of the order; the receiver `L1Receivers\atomic_text` goes. **(2) The current Thread is given to a method**, by its arena's roots or as the hidden context argument, and never searched; the `tls:` registry, the pthread key with its runtime text, and the counters go. Where a test of today needs such a count, it gets it another way or goes, decided test by test. | "Nobody writes a C declaration by hand, in L1 or in C" (`CORE.md:212`); "The read is a direct relaxed load of `running` of the current Thread, not a call" (`CORE.md:783`), which a search by `pthread_getspecific` cannot meet. The pinned TinyCC 0.9.27 has no `__thread` (the lead's test). | (1) The six doors of `memory.lm2:141-170`; the text `l1_receivers.lm2:259-262`. (2) The 24 call sites of `Thread\ref_lmx\current()`: `arena.lm2:33`; `thread.lm2:472`, `:483`; `executor.lm2:221`; `sys.lm2:15`, `:22`; `parser_service.lm2:59`, `:153`; `deliver.lm2:257`; `callback.lm2:17`, `:59`, `:78`; `running_work.lm2:69`, `:132`; `collection.lm2:93`; `lowered.lm2:14`, `:73`; `actual_attempt.lm2:36`; `array_snapshot.lm2:44`; `translation_map.lm2:14`; `translation_packet.lm2:120`; `translation_service.lm2:75`, `:118`, `:180`. Its writer `Thread\item\make_current` (`thread.lm2:61-71`). The counters: `counts.lm2` (38 lines), `memory.lm2:108-133`, and the ten call sites of `Memory\observed\…` (`arena.lm2:98-99`, `:469`, `:491`; `arrays.lm2:258`, `:276`; `tables.lm2:102`; `conversion_index.lm2:47`, `:104`; `collection.lm2:445`). The texts `l1_receivers.lm2:249-299` and `thread_tls.lm2`. Only `arena.lm2:33` and the two of `thread.lm2` are in the part of the kernel that the tool keeps; the reach of each is Haiku's trace. |
| 7 | The gates E1 to E8: the test natives of E4 and E6 built by the new route; generation 1 translates to generation 2, generation 2 to generation 3; the C texts compared, in two build directories, on WSL. | Needs the tool. | `tests/physical.lm2`, `names_index.lm2`, `arrays.lm2`, `places.lm2` exist; two cases of E4 are missing (section 4). Before generation 1 the old Binding leaves the tool: a condition of "one clean graph" (the lead, 18 December). |
| 8 | The seed (the C of generation 2) restored on a clean clone; the sources to `src/`; the bootstrap goes. | Last by G4. | — |
