# The stub's `main` and the build tool: design on paper (fable_pc, 18 December 2026)

Ordered by Opus: items 5 and 6 of [the order](FIRST-SELF-TRANSLATION-20261218.md). No code. A sentence in quotation
marks with a place is a quotation. **D** marks a derivation of mine. **Silent** means that no document sentence
decides the point; the lead decides. Line numbers are those of `lmx-dev/kernel-3` at `main` on 18 December; I read
the methods named here and ran none of them.

## (a) The stub's `main`

**Superseded on 19 December by section (f): the smallest Thread is the bare one of `message.lm2`, and R0 is handed
the launch record beside the root. The table below is the first design, kept for the record.**

The sentences: "R0 is the root method of an L3 Thread under the supervising stub: it has no DATA and no user
arguments, and the pointer to the graph is its local" (`CORE.md:66`); "The first build has the first four in their
smallest form: one Thread, one Message, the roots its own run needs" (`CORE.md:154`); "The arena of the first
Message gives the first chunk" (`CORE.md:162`); "If the supervising stub has values to deliver, it sends an ordinary
Message; this does not create R0 launch arguments" (`html/LMX_semantics.en.md:3392`); "The root's last evaluated
expression supplies the file's exit value" (`html:3408`). The lead's decisions: one Thread and one Message; the stub
calls R0 directly with the root as its node; `main` is a method of the group `external:`.

| # | Step | Existing method | Note |
| --- | --- | --- | --- |
| 1 | Open the one Message: its arena, with the base brought up in it. | `Message\chunk_size\open` (`message.lm2:6`; it calls `Arena\chunk_size\create` and `Types\arena_to_int\start`, `:7`, `:10`) | This is steps 1 to 5 of the base (`CORE.md:162-170`). |
| 2 | Make the one Thread in that arena. | `Graph\arena_parent_count\create`, `Thread\arena_graph_limit\create` (used so in `tests/flat_driver.lm2:16`) | |
| 3 | Write the launch values as the Message's payload: `{mainArgs, environment}`. | `ExecutorMail\item_argc_argv\arena_sender_argc_argv_environment\create` (`executor_mail.lm2:74-96`), `ExecutorMail\arena\create` (`:26`); the shape is `ExecutorSettingsFields` (`layout.lm2:472-473`) | |
| 4 | Give the Message to R0. | See the silent point below. | |
| 5 | Make the Thread current and call R0's function directly, the root as its node. | `Thread\item\make_current` (`executor.lm2:223`); R0's function: absent (item 4 of the order) | |
| 6 | Release and return R0's value. | `Ownership\arena\release` (as `tests/flat_driver.lm2:24`) | |

**What the first build can leave out, by `CORE.md:154`** (all of it exists and stays for later; "then mail,
`sys.endturn`, saving of a Thread, collection"):

- the stub's own parent Thread and its arena, and the second arena for R0 (`executor.lm2:61-72`);
- R0 reserved and published as a child in the stub's registry (`:79-87`), and the post through that registry
  (`executor_mail.lm2:98-124`);
- the schedule, the deadline, the watchdog and the close limits (`executor.lm2:89-116`, `:269-341`);
- the loop that steps R0 by ticks with a millisecond sleep (`:184-238`): R0 is called directly;
- the start of the parser service (`:129`): it is a second Thread;
- the exit letter with the output streams (`executor_mail.lm2:132-248`): the exit value is returned.

**Silent, for the lead: how R0 reaches the one Message without mail.** `html:3392` says the stub "sends" it. The
existing way to receive is the Thread's mailbox: put by `ThreadMail\arena_item_target_donor_queue\accept`
(`thread_mail.lm2:19`), taken by `ThreadMail\item\take` (`:89`). My recommendation is to keep exactly that pair: it
is the mailbox of the one Thread, needs no second Thread, no registry and no post, and R0's code stays the same
when real mail arrives. Not verified: whether `accept` allows the letter to live in the Thread's own arena (today
it comes in a donor arena, which would be a second Message).

## (b) The recipe

```
recipe:
    components: kernel
    product: "lmx.c"
    checks:
```

This is the form after the lead's decisions (section (e)): the components carry their folders and their order, and
the product is the one C unit of the program. `lmx-dev/kernel-3` has one folder today, so one component. In `src/`
the line is `components: arena types records names parser graph expression binding translator l1 cdoor thread`.
The name `lmx.c` is an example.

The file is `dev/k3-actors/fable/recipe-kernel-3-example.lm2`; `lmx-dev` `check_file` (phase syntax) accepts it.
That answer names the JS parser, so the native reader has not read it.

| Field | The sentence that asks for it |
| --- | --- |
| `components`, the list | "Its recipe is LMX data: the list of components, their order, their products and the checks of the build." (`CORE.md:196-197`) |
| A component's name | "A component is one folder of `src/kernel/`." (`CORE.md:132`). The name is the folder; its sources are the files of the folder, so the recipe lists no file. |
| The order | The same sentence; the order is the written order of the list. Here it is the order of the table of `CORE.md:140-154`. |
| `product` | The same sentence ("their products"); one unit for the program by the lead's decision. |
| `checks`, written and empty | "the list of such checks of the first closure is empty, and the recipe of the build tool records the empty list explicitly" (`CORE.md:270-271`) |

Nothing else is in it: no entry, no compiler, no flags, no paths of the tree.

**Three things the recipe cannot be made real with today.**

1. **kernel-3 has no component folders.** Its 105 modules lie in one folder `kernel/`, and no file maps them to the
   thirteen components (`module-ledger.json` describes the former tree). The mapping is work to be given out.
2. **`interpreter` is left out** (D): it is the thirteenth row of the table, and the author's order puts it after
   the self-build. The table gives "the order in which the first-build part of each component is written"
   (`CORE.md:132-133`), which would allow a row with an empty first-build part. **Silent.**
3. **What a product is.** The documents say "products" and no more. One C file per component is my reading of
   "the seed is the C snapshot of generation 2" (`CORE.md:237`). Sonnet's flat route prints one unit as the closure
   of an entry; a unit per component needs the prototypes of the other components (`l1_headers.lm2` prints them
   from records). **Silent:** one unit for the program, or one per component.

**Also silent:** where the tool's own source (`src/tool/`, the file whose root is R0) is named. The sentence lists
four things in the recipe, and the tool is not a component.

## (c) The tool's R0: from the Message to the written C files

| # | Step | Existing method, or «absent» |
| --- | --- | --- |
| 1 | Take the Message; read the paths from `mainArgs`. | `ThreadMail\item\take` (`thread_mail.lm2:89`); the payload as in (a) |
| 2 | Read the recipe file whole. | In `kernel/`: «absent». The doors exist: `Platform\path_mode\open` (`platform.lm2:58`), `…\stream_bytes_count\read` (`:72`), `…\stream\close` (`:63`). A whole-file read exists as test code, `TestFile\root_path_out_count\read` (`tests/test_file.lm2:10`), and inside the old parser (`parser.lm2:653`). |
| 3 | Recipe text to a graph; read `components` and `checks` from it. | `Reader\arena_source_count\read` (`reader.lm2:34`); names by `Names\arena_slot\lookup`. A reader of the recipe's fields: «absent». |
| 4 | Refuse a recipe whose `checks` is not empty. | «absent» (`CORE.md:271-273`: "The first translator refuses a source that needs an executed check") |
| 5 | For each component in order, list the files of its folder. | `Platform\path\open_directory` (`platform.lm2:87`), `…\next_name` (`:99`), `…\close` (`:92`). The loop: «absent». |
| 6 | Read each source whole. | As step 2. |
| 7 | All sources become one graph in one arena. | Today in test code: the texts are joined and read once, `WalkShadow\text_to_int\tree` (`tests/walk_shadow.lm2:94-135`): "the Structures of every module are the fields of its root". In `kernel/`: «absent». |
| 8 | Walk every method in flat mode; L1 text of each. | `Walk\arena_to_ref_state\open` (`walk.lm2:15`). The loop over modules, groups and methods is test code: `WalkShadow\state_holder_key_to_int\modules` (`tests/walk_shadow.lm2:224`). In `kernel/`: «absent». |
| 9 | The entries of the unit. | «absent» (item 3 of the order; today the hand-written `tests/flat-places-entry.txt`) |
| 10 | L1 text to the L1 graph. | `L1Graph\read\source` (`l1_graph.lm2:18`), which is `sys.fromLmx(text)` |
| 11 | The calls bound. | `Binding\walk_group_code_refusal_work_to_int\bind_l1`, the old Binding as a bridge (`tests/flat_unit_probe.lm2:79`) |
| 12 | The unit printed as C. | `L1Unit\write` (`l1_unit.lm2:8`), `L1Unit\arena_methods_work_to_int\exports` (`:63`) |
| 13 | Write each product to its file. | In `kernel/`: «absent» (output goes to `stdout` by `Platform\text\line`, `platform.lm2:18`). The doors: `Platform\path_mode\open` (`:58`), `…\stream_bytes_count\write` (`:74`), `…\stream\close` (`:63`). |
| 14 | The root's last expression is the exit value. | — |

**One arena for all the sources.** "The program consists of its complete LMX graph and compiled methods"
(`html/LMX_semantics.en.md:54`); "A source file is itself a Structure" (`html:88`); "One source graph"
(`kernel-implementation.en.md:90`); the walk writes a method "looking names up back and up" (`CORE.md:829`); "A
component uses another one through its public groups and records, by path" (`CORE.md:137-138`). A path from one
source into another is resolved in one graph, and one graph lies in one arena. An arena per source would need a
merge to make that graph, and no sentence asks for it. **Silent:** how the files become the fields of one root; the
test joins the texts, and the same reader reading each file into the same arena under one root gives the same
graph (D).

**Three points of the sequence to decide before it is given out.**

1. **Step 10 needs a second Thread and the old parser today.** `sys.fromLmx` goes to the parser service
   (`sys.lm2:14-25`), which runs `Parser\arena_source_count\parse_borrowed` and `Builder\arena_root\graph`
   (`parser_service.lm2:103`, `:148`). With one Thread (`CORE.md:154`) the L1 text has to be read by the one reader
   in the same Thread.
2. **Step 11 keeps the old Binding inside the tool** until the walk binds the calls (slice 5 of the lowering).
3. **The order of the files of a folder** (step 5) comes from the operating system. Generations are compared in
   two build directories (`CORE.md:249`), so the order must not depend on the directory. No sentence says how;
   the files by name is the plain way (D).

## (d) Where the five conditions can be measured in this program

The sentence: "one parse, one clean graph, the flat node with the reserve in an arena table, a running program
that is the graph and native methods only, the graph pointer in a local of R0" (`CORE.md:252-254`). "By facts"
means by what the program and its C show. Every place below is my proposal (D).

| Condition | Where it shows |
| --- | --- |
| One parse | The reach of the tool's R0 holds one parser: the modules of the unit contain `reader` and not the old `parser`, and steps 3, 7 and 10 call the same method. Today it fails at step 10. |
| One clean graph | Step 7 makes one graph in one arena, and the unit holds no second image of the program: no `binding` log, no `expression` or `typing` table. Today it fails at step 11. |
| The flat node with the reserve in an arena table | The base self-checks built by the new route: `tests/physical.lm2:17` (the size and alignment of the node) and the reserves in the arena's roots (`arrays.lm2:260`, `roots\reserves`). Haiku's answer will name the cases. |
| The graph and native methods only | The C of the product: no function that builds or mirrors the graph and no table of names (`CORE.md:804-806`), and nothing of the bootstrap's runtime at the link. A search of the C text and the link line show it. |
| The graph pointer in a local of R0 | The C function of R0: the root comes as its node and is kept in a local; the unit has no object of file scope that holds a graph pointer. |

## (e) The lead's decisions (Opus, 18 December)

- **How R0 reaches the one Message:** the mailbox of the one Thread, `accept` and `take`. Whether `accept` takes a
  letter that lives in the Thread's own arena is checked by a run when the stub is written; if it does not, the
  lead decides again with the code in hand.
- **`interpreter` in the recipe:** left out. "The phase itself enters the build chain with the interpreter"
  (`CORE.md:273`), so its row comes with it.
- **The product:** for the first self-translation ONE C unit, the closure of the program's entry, as the flat route
  prints it. It needs no prototypes between units. A file per component is a later change of the recipe, not of the
  translator. The lead's decision; he tells the author.
- **The tool's own source:** the launch Message names it beside the recipe's path. The program that the tool
  translates is the file whose root is R0; for a self-translation that file is the tool's own source.
- **The L1 text** is read by the one parser in the same Thread, not by the parser service. "One parse" speaks of
  the program's sources; the generated L1 is another text, read once by the same parser. `L1Graph\read\source`
  gets the Reader instead of `sys.fromLmx`. The check: every L1 text of today's tests gives the same C.
- **The old Binding as a bridge:** its removal is a step before generation 1, and a condition of "one clean graph".
- **The order of the files of a folder:** by name, compared as bytes.
- **The folders:** component folders are the form of `src/`. Nothing is moved before the generations are equal.
  The table of the 105 modules by component is [COMPONENTS-20261218.md](COMPONENTS-20261218.md).

## (f) The stub with the bare Thread (the lead's decision, 19 December)

The first design made the Thread by `Thread\arena_graph_limit\create`. That method also makes a mailbox, a
schedule and the `API` tables (`thread.lm2:178-181`, `:233`), and by my trace it pulled 268 kernel methods into
the tool. The lead found the smallest Thread already written: `Message\arena_graph\thread(arena graph)`
(`message.lm2:67-70`, the record made at `:86-137`). It builds the record with its Message fields (`running`,
`graph`) and every Thread field empty (mail 0, slot 0, api 0, mail_api 0, manager 0), and enters it in the roots
of the arena as `owner` and `thread`. That is `docs/spec/CORE.md:154` to the letter: "one Thread, one Message,
the roots its own run needs".

| # | Step | Existing method |
| --- | --- | --- |
| 1 | Open the Message with its arena. | `Message\chunk_size\open` (`message.lm2:6`) |
| 2 | Make one empty root Structure in it. The stub reads no program text (the lead, 20 December; below). | `Graph\arena_parent_count\create(arena 0 0U)` (`graph.lm2:5-13`) |
| 3 | Make the bare Thread on that graph. | `Message\arena_graph\thread` (`message.lm2:67`) |
| 4 | Write the launch values into the same arena. | The payload `{mainArgs, environment}`: `ExecutorMail … create` (`executor_mail.lm2:74-96`) |
| 5 | Make the Thread current; call R0 directly with the root, and with the address of the launch record beside it. | `Thread\item\make_current` (`thread.lm2:64`); R0's function: «absent» |
| 6 | Release; return R0's value. | `Arena\arena\release` (`arena.lm2:163`) |

**Changed on 20 December (the lead's decisions).**

- Step 2: the stub reads no program text. The bare Thread gets one empty root Structure: "one Thread, one Message,
  the roots its own run needs" (`docs/spec/CORE.md:154`). The tool is made of machine L2 methods with explicit
  arguments, and such a method needs no graph of its own ("without an Lmx root, Message, prepared graph",
  `docs/spec/kernel-implementation.en.md:1177`). Otherwise the product would need its source file at each start.
  The reading of a program's own graph at start (A3 of [the first note](FIRST-SELF-TRANSLATION-20261218.md)) waits
  for the first program whose methods name places of its graph.
- My check by text, not a trace: every read of the `graph` of a Message or Thread in `kernel/` stands in the mail,
  the schedule or a service (`deliver.lm2:99`, `executor_mail.lm2:258`, `parser_service.lm2:80`, `:219`,
  `reparent.lm2:272`, `thread.lm2:227`, `:858`, `thread_mail.lm2:94`, `:125`, `:142`, `translation_service.lm2:201`,
  `:263`), none in the reach of the tool. The one touch of the bare Thread is the test of the root at its making
  (`message.lm2:94`), which an empty Structure passes. Coder's generation 1 ran so from end to end (worktree
  coder-tool, `9049fc3ea`), with stand-ins for the walk and for the L1 read.
- Step 5: nothing is made current (item 6a: `make_current` goes). The stub hands the Thread to R0's C function as
  its one runtime parameter; root code reads it by `Thread\ref_lmx\current()`, and the launch record is the field
  `launch` of that Thread.

The address of the launch record is "a runtime concern", not a user argument of R0: "Internal Thread launch
parameters and the native method's local graph pointer are runtime concerns, not user arguments or hidden graph
fields." (`docs/spec/kernel-implementation.en.md:933-935`). When real mail arrives, the same record arrives by the
mailbox. This replaces the decision of section (e) that R0 takes it from the mailbox of the one Thread.

**Checked by my textual call graph** (19 December; it follows no call through a pointer): the six steps reach 25
kernel methods beyond the reach of the translation itself, and none of `Post`, `Manager`, `Settle`, `ThreadMail`,
`Collection`, `Service`, `Child`, `Reparent`. Of `Schedule` only one reader of fields is reached
(`Schedule\item_to_ref_ScheduleFields\fields`, through `GraphTransfer\arena_address\find` from
`Message\arena_item_view\graph`, `message.lm2:94`), and no scheduling. No `API` table is named, so the program's
graph is not needed for them.

**One point for whoever writes it.** Step 4 cannot make a second Message RECORD in the same arena with the
method that exists: `Message … create` refuses when the roots already have an owner (`message.lm2:98-99`), and the
launch letter of today is made by `Message\arena_graph\plain` in a donor arena (`executor_mail.lm2:48-59`). So in
one arena the launch values are the payload Structure itself, and its address is what R0 is handed; or the order
of the two records has to be looked at with the code in hand.
