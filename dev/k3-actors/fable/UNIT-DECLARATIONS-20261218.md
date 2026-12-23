# The declarations of the tool's one C unit (fable_pc, 18 December 2026)

**A record of 18-19 December 2026, not a contract** (head added on 23 December by texts, at Opus's word; the text below is unchanged). What of it is in the kernel now, by reading:
the records of a unit written as the root of its declarations — `kernel/unit_declarations.lm2` (item 2, section 5); the atomics as prototype records —
`kernel/atomic_doors.lm2` (6.1); a typedef from a signature — `fnptr:` in `kernel/walk.lm2` (6.3); `counts.lm2` and `lower_unit.lm2` are gone, and `arena.lm2` names no
callback (6.5, 7.5). Not as decided in 6.5: the registry `tls:` stands, with the current Thread and the lowest address of the stack (`kernel/thread_tls.lm2`). The paths `lmx-dev/bootstrap/…` are gone.

Ordered by Opus: item 2 of [the order](FIRST-SELF-TRANSLATION-20261218.md), on paper, so that it can be written
without a second reading. No code. I read the methods and the lines named here and ran nothing. **D** marks a
derivation of mine; **silent** means that no document sentence decides the point. The cells that waited for an
inventory are filled from section 7, which I made myself on 19 December at the lead's order.

Scope: the 64 kernel modules that today's chain program reaches ([COMPONENTS](COMPONENTS-20261218.md)). Lines are
those of `lmx-dev/kernel-3/kernel` at `main`.

## The rule

- "The facts of the C interface are records written in LMX, as a tree of typed records in the order of the C
  layout: records, constants, function-pointer types and prototypes. The receivers of the block `sys.c\…` print the
  C declarations from these records as they are written. Nobody writes a C declaration by hand, in L1 or in C."
  (`docs/spec/CORE.md:210-213`)
- "The tool reads the recipe; it does not carry texts of headers or of generated code inside itself."
  (`CORE.md:198`)
- "One translator invocation emits one `.c`. … `struct:`, `enum:`, `fnptr:`, and `type:` lower to C declarations."
  (`docs/spec/L1_spec_en.md`, §17)
- "`c.name` is an explicit foreign C symbol. `foreign: Name` requires a type definition in an included C header;
  `external` and `prototype` describe export and declaration, while `include` and `predef` select explicit
  dependencies." (`L1_spec_en.md:469`)
- "A `foreign` record names the header that defines the type: the receiver prints that `#include` and never a
  body; … a foreign scalar states its kind and size, which the receiver checks with a C99 compile-time assertion"
  (`L1_spec_en.md`, §21)

## The main finding: both halves exist, and nothing joins them in the new route

1. **From an L1 declarations root to C: complete.** `L1Unit\write` (`l1_unit.lm2:8-52`) prints the head by
   `L1EmitHeader\write` with `guard := 0`, then the tls and atomic providers, then the prototypes of the unit's own
   functions, then the functions.
2. **From the kernel's records to that L1 root: written, but inside the old unit plan.** `LowerPlan`
   (`lower_unit.lm2`) has three methods that do exactly this work and nothing of the old frame protocol:
   `…\includes` (`:355-396`), `…\registries` (`:397-425`) and `…\records` with `…\lines` (`:449-519`).
3. **The flat route uses neither half's input.** Its declarations root is the fixed text
   `include: "<stddef.h>"` (`tests/flat_unit_probe.lm2:57`).

So item 2 of the order is small: give the three methods of point 2 the roots of the unit's modules, and give their
text to `L1Unit\write` as its `declarations`. What they need from the old plan is listed in section 5.

## 1. What must stand before the functions, part by part

In the order in which the C text has to appear.

| # | Part | The record today | From the record to the L1 root | From the L1 root to C |
| --- | --- | --- | --- | --- |
| 1 | The includes of system headers | An `include: "<…>"` item at the top of a module: 57 lines in 42 reached modules, eight different headers (`<stddef.h>`, `<stdint.h>`, `<string.h>`, `<stdlib.h>`, `<stdio.h>`, `<float.h>`, `<limits.h>`, `<dirent.h>`; Haiku's census, section 3), and `<time.h>` in `layout.lm2:3`. Includes inside an `os:` block: section 7.2. | `LowerPlan\unit_arena_text_to_int\includes` (`lower_unit.lm2:355-396`): for every module that holds a method of the unit or a registry, its `include` items, each written once (`…\lines`, `:487-519`), and those of the branch of an `os:` block that the target selects, else `default`. | `L1EmitHeader parts\includes` (`l1_emit_header.lm2:241`), which calls the receiver `L1Receivers\include_text`. |
| 2 | Foreign types: the header and the check of a foreign scalar | `timespec` and `time_t` with `foreign: "<time.h>"` and `scalar: longlong` (`layout.lm2:7-13`) | `…\records` leaves a record that holds `foreign` to its include (`lower_unit.lm2:459-465`). | The receiver of `sys.c\layout:` (`layout.lm2:1137`): `L1Receivers\layout_unit_text` (`l1_receivers.lm2:302-348`) prints each foreign header once and the C99 assertions of a foreign scalar (`scalar_check\write`, `:186`). Who calls it for a unit I have not traced: the header writer itself prints nothing for a foreign item (`l1_emit_header.lm2:6`). |
| 3 | The layouts of the records | One registry: the group `layout:` of `layout.lm2:4-1136`, 115 records, every one a group of typed fields in the order of the C layout. All the record TYPEs I looked up are there (`KernelLmx`, `KernelArena`, `ThreadFields`, `P0Document`, `WalkState`, `LowerText`, `BindingWalk`, `L1CUses`, …). Which of them the reach names: section 7.2. No record TYPE is declared outside it. | `…\registries` (`:397-425`) finds a `layout` group at the root of a module and gives it to `…\records` (`:449-486`), which writes `struct: Name` and each field as `name :TYPE 0`. It writes the WHOLE registry, not the records that the methods touch. | `L1EmitHeader parts\forwards` (`:268`: a forward declaration of every struct) and `parts\definitions` (`:298`: the definitions), by `L1EmitDecl\struct_forward_text` and `struct_def_text`. |
| 4 | Type aliases, enumerations, function-pointer types | Signatures written `Name :: DATA` (for example `Calls\Host`, used as `entry :@Calls\Host`). The constant groups that methods read by path (`Executor\state\opened`): section 7.2; they need no C text. | For function-pointer types: «absent» as a general writer. The old plan writes its own `fnptr:` lines as literals for its frame protocol (`lower_unit.lm2:254`, `:642`), which go. | `parts\aliases` (`:255`), `parts\enums` (`:281`), `parts\definitions` (`:298`, the `fnptr:` items). |
| 5 | Prototypes of C doors | None is needed where a system header declares the symbol: 26 of the 38 doors of the reach (`c.malloc`, `c.fopen`, `c.memcpy`, …). | — | A `prototype:` item would be printed by `parts\prototypes` (`:354`); the kernel's sources hold none that I saw. |
| 6 | The doors that no system header declares | Atomics, 6 names used in `memory.lm2:141-162`: no record. The tls places, 3 names: the registry `tls:` under `sys.c\tls:` (`thread_tls.lm2:1-5`). The callback carrier, 2 names (`platform.lm2:117-120`): no record. `c.L1CUses`: the record `layout.lm2:504`, reached through the door. Where Python declares each today: section 7.2. | The `tls` registry is copied as written by `…\registries` (`:415-420`). | `L1Headers\arena_unit\tls` and `L1Receivers\tls_unit_text` (`l1_unit.lm2:30`, `:39`), with `tls_fields` (`l1_receivers.lm2:268`) and `tls_runtime` (`:289`); `L1Receivers\atomic_text\unit` (`:259-262`). Both are printed only when a function of the unit uses them (`c_uses`, `l1_unit.lm2:31-45`). |
| 7 | The prototypes of the unit's own functions | No record is needed: they follow from the methods. | — | `L1EmitFn\unit_text` with `prototypes := 1` (`l1_unit.lm2:26`): "one line each, static unless exported, so that every method is declared before its use" (`l1_unit.lm2:3-5`). |

## 2. The order C needs, and who gives it

C needs: the includes; a type before its use by value; a forward declaration before a pointer to a struct that is
defined later; a prototype before a call. The writers give all of it themselves, so **the records need not stand in
the order of C**:

1. `L1EmitHeader\write` (`l1_emit_header.lm2:33`) prints by KIND, whatever the order of the items: the preamble,
   the includes, the aliases, the forward declarations of ALL structs, the enumerations, then the function-pointer
   typedefs and the struct definitions, then the prototypes.
2. Among the definitions it orders by dependency: "each pass emits the ready ones in the order of the items, until
   a pass emits none; what is left then is a cycle of by-value dependencies, which is refused"
   (`l1_emit_header.lm2:296-297`). A pointer field needs only the forward declaration, which is already printed.
3. `L1Unit\join\text` (`l1_unit.lm2:83-114`) then puts: the head, the tls text, the atomic text, the prototypes
   of the unit's functions, a blank line, the functions.

What the records do give is the order INSIDE a record (the fields are printed as written, which is the C layout
that `CORE.md:210` asks for) and the order of the includes.

**One thing to check when it is written (D).** The registry holds records with fields BY VALUE of other records;
with 115 records the passes of point 2 are quadratic in the worst case. It is a cost to measure, not a rule.

## 3. What is written by hand today and has no record

Against "Nobody writes a C declaration by hand, in L1 or in C" and "it does not carry texts of headers or of
generated code inside itself".

| What | Where it is written by hand | In the tool's reach |
| --- | --- | --- |
| The atomic operations: the `LMX_ATOMIC_*` macros and the `__atomic_*` declarations | A C text held as one string literal in `L1Receivers\atomic_text\unit` (`l1_receivers.lm2:261-262`); also in Python (`lmx-dev/bootstrap/runtime.py:943-955`) | Yes: `memory.lm2` uses them. |
| The tls runtime: the tail of `LmThreadState`, the pthread key functions, `LMX_TLS_PLACE`, `LMX_TLS_RELEASE` | String literals in `L1Receivers\tls_runtime\write` (`l1_receivers.lm2:289-299`); `LMX_THREAD_LOCAL` in Python (`runtime.py:1022-1024`). The three places themselves ARE a record (`thread_tls.lm2`). | Yes: `thread.lm2:60`, `counts.lm2:20-22`. |
| `#define LMX_TLS_RELEASE() ((void)0)` for a unit without tls | A literal in `l1_unit.lm2:42` | Only with `process_entry`. |
| The callback carrier: `LmxCallback` and its functions | L1 text as literals in `lower_callback.lm2:34-54`; C in Python (`runtime.py:701-790`) | Two methods of `platform.lm2:117-120`; whether the tool's program calls them: not traced. The first build has one Thread, so probably not (D). |
| The check of the target's data model: sixteen compile-time assertions (`CHAR_BIT`, the widths of `int`, `long`, a pointer, `size_t`, …) | Python only: `lmx-dev/bootstrap/numeric.py:281` (`guard_c`). No LMX record and no LMX printer. | Printed into every native today. |
| The declarations root of the flat route | The fixed text `include: "<stddef.h>"` (`tests/flat_unit_probe.lm2:57`) | This is what item 2 replaces. |
| The old plan's own records: `struct: Ctx`, `fnptr: LmFCellRun …`, `fnptr: Bridge_n` | Literals in `lower_unit.lm2:254`, `:625`, `:642` | They belong to the frame protocol and go with it. |

**For the lead.**

- The atomic and tls texts are C written by hand inside the translator. Giving them records is its own piece of
  work; the first self-translation can run with them as they are, but the sentence is not met until they have
  records. **Silent:** no document says what the record of a macro or of a compiler builtin looks like.
- The data-model check has no sentence in the specifications that I found (a search of CORE, the L1 specification,
  the kernel contract and the coding instruction for "data model", "LP64" gave nothing). **Silent:** whether the
  unit of the new route carries it. The foreign-scalar assertion of §21 is the nearest rule, and it covers a
  foreign type only.

## 4. What to take from the whole kernel and what from the reach

The lead asked for the list of the reach, not of the whole kernel. Three of the parts do not let one choose:

- **The includes** are taken per module that holds a method of the unit (`…\above`, `lower_unit.lm2:309`), so
  they are already those of the reach.
- **The record layouts** come as one registry of 115 records. `…\records` prints all of them. Printing only the
  touched ones would need the closure of the TYPEs that the functions name, through fields by value and by
  pointer; no method does that today, and an unused struct definition costs nothing in C. **D:** print the whole
  registry in the first self-translation. The reach names 58 of the 115 (section 7.2).
- **The tls and atomic texts** are already printed only when used.

## 5. What the three methods of the old plan need

So that they can be called from the new route without the rest of `LowerPlan`:

| Method | Reads | Calls |
| --- | --- | --- |
| `…\includes` (`:355`) | `unit\roots` (the roots of the modules), `unit\target` (the name of the `os:` branch) | `LowerPlan\unit_lmx_to_int\above` (`:309`), `LowerPlan\arena_top_to_int\has_registry` (`:427`), `…\lines`, `Names\arena_slot\lookup`, `Printer\arena_name_word\equals` |
| `…\registries` (`:397`) | `unit\roots` | `…\records`, `Lower\arena_slot_to_lmx\item` |
| `…\records` (`:449`), `…\lines` (`:487`) | the registry given | `LowerPlan\arena_record_to_ref_lmx\name` (`:60`), `Printer\arena_place\field`, `Lower\arena_structure_slot_to_lmx\member`, `Lower\arena_slot_to_int\type_text`, `LowerOut\…` |

What I checked of them (read, not run):

- `…\above` (`:309-318`) reads only the unit's own list of methods, `unit\methods[at]\code\parent`, and climbs
  the parents: no log of Binding. In the new route the list is the methods the walk wrote.
- `Lower\arena_slot_to_lmx\item` (`lower.lm2:171-203`) and `Lower\arena_structure_slot_to_lmx\member`
  (`:204-`) name no method of Binding, Expression or Typing.
- `Lower\arena_slot_to_int\type_text` (`lower.lm2:317-`) calls ONE method of Binding,
  `Binding\arena_list_at_to_size_t\after` (`:329`), which by its name is a position in a list of cells. It is
  the one call to look at: if it reads the graph and not Binding's log, the three methods move as they are.

## 6. The lead's decisions (Opus, 18 December), and three checks he ordered

- The whole registry of layouts is printed.
- The unit carries no data-model check: no sentence asks for it.
- The literals of the atomics and of the tls runtime stay for the first self-translation; they must be gone before
  the ACCEPTANCE of the first build, by `CORE.md:210-213`.
- The atomics become three prototype records, three constants and ordinary doors (6.1). `volatile` is a difference
  of spelling only; it does not change the machine call.

### 6.1 The atomics as ordinary C doors: the record kinds cover them

CORE's kinds are "records, constants, function-pointer types and prototypes" (`CORE.md:210-211`).

What the hand-written text holds (`l1_receivers.lm2:262`), in the branch that every build of today takes
(`CFLAGS = "-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"`, `tools/lmx_dev/native_syntax.py:62`; the other branch
is "the GNU-family builtins, which tcc lacks", `:60`):

| The text | As a record | Kind |
| --- | --- | --- |
| `extern void __atomic_load(size_t, const volatile void *, void *, int);` | `prototype:` with `__atomic_load`: `size :size_t`, `place :@`, `result :@`, `order :int`, no `return:` | prototype |
| `extern void __atomic_store(size_t, volatile void *, void *, int);` | the same with `value :@` | prototype |
| `extern void __atomic_exchange(size_t, volatile void *, void *, void *, int);` | the same with `value :@`, `result :@` | prototype |
| `#define LMX_ATOMIC_RELAXED 0`, `…ACQUIRE 2`, `…RELEASE 3` | three constants of `int` | constant |
| `#define LMX_ATOMIC_LOAD(size, place, result, order) __atomic_load(size, place, result, order)` and its two neighbours | nothing: the macro only renames. `memory.lm2:141-170` already passes exactly these four or five arguments, so each call becomes `c.__atomic_load(sizeof(int) flag @loaded order)`. | — |

"An element of `prototype:` is a named Structure read like a method's DATA: its declaration fields are the
parameters in order and `return: T` is the result; without `return:` the result is `void`"
(`docs/spec/L1_spec_en.md`, §21); `L1EmitHeader parts\prototypes` prints it (`l1_emit_header.lm2:354`).

The coding instruction already names them as doors: "the doors `c.__atomic_*` with `c.__ATOMIC_*`"
(`docs/spec/L2_L3_CODING_INSTRUCTION.md:302`). The kernel's sources write `c.LMX_ATOMIC_*` instead, the names of
the hand-written macros.

**So yes: three prototypes and three constants, no new record form, and the receiver `atomic_text` goes.** Two
things to know before it is written:

1. **The qualifiers.** libatomic declares `const volatile void *` and `volatile void *`. A record gives `@`, which
   prints `void *`. The call is the same machine call. Whether a prototype record can state `volatile` at all I did
   not find; no kernel record uses it.
2. **It fixes the provider.** The road removes the second branch, the compiler's builtins, which take three
   arguments and no size. With TinyCC as the only compiler (`AGENT_RULES.md#tinycc-only`) that branch is unused.
   A builtin cannot be declared by a prototype, so a compiler without libatomic would need another road.

### 6.2 The tls runtime: doors cover its calls, but it is code and two process-wide objects

What the hand-written text holds (`l1_receivers.lm2:249-299`), in the pthread branch that every build takes:

| The text | What it is | Covered by |
| --- | --- | --- |
| `#include <pthread.h>`, `<stdio.h>`, `<stdlib.h>` | includes | `include:` items |
| `typedef struct LmThreadState { … }` with the three places | a record | Already a record: the registry `tls:` (`thread_tls.lm2:1-5`); it would stand in `layout:` as a record of three fields. |
| `pthread_key_create`, `pthread_once`, `pthread_getspecific`, `pthread_setspecific`, `malloc`, `free`, `fputs`, `exit` | calls of C functions | Ordinary doors, declared by the three headers. No prototype record is needed. |
| `lm_tls_fail`, `lm_tls_create_key`, `lm_tls_state` | three C FUNCTIONS with bodies | Not declarations at all: they become ordinary methods of the kernel, written in L2 with those doors. |
| `LMX_TLS_PLACE(name)` as `lm_tls_state()->name` | a rewriting of `c.lmx_thread_current` | An ordinary path: the three readers (`thread.lm2:60`, `counts.lm2:20-22`, and `Thread … make_current`) read the field of the record that the method returns. |
| `LMX_TLS_RELEASE()` | code | An ordinary method, called where the stub ends. |
| `static pthread_once_t lm_tls_once = PTHREAD_ONCE_INIT; static pthread_key_t lm_tls_key; static int lm_tls_key_status;` | three process-wide C OBJECTS | **Nothing.** |

**So the four kinds cover everything except the three objects.** A C variable is none of "records, constants,
function-pointer types and prototypes". The kernel already has a fifth kind for exactly this, the registry of
`sys.c\tls:`, which prints a variable per field; a plain process-wide variable has no such registry. And the key
is by its nature process-wide: it is what finds the current Thread, so it cannot live in a Thread's arena.

**Road a, a compiler thread-local, is closed** (the lead ran the test, 18 December): the pinned TinyCC 0.9.27
accepts neither `__thread` nor `_Thread_local` ("';' expected"). That is the reason for `LMX_USE_PTHREAD_TLS`.

**Road b, with the key** (the lead's shape): the stub creates the key once at start, before any other Thread
exists, so `pthread_once` and its object go; the status is the stub's check at that moment, so it goes too. One
object remains, the key, and a record kind for a process-wide C variable is still **silent**.

**Road c, no key at all: the method receives its Thread.** See 6.5.

### 6.3 Function-pointer types written `Name :: DATA`

"`Name :: DATA` creates a named signature requirement interpreted by the common requirement mechanism"
(`docs/spec/kernel-implementation.en.md:276`). CORE names "function-pointer types" among the records of the C
interface, and `L1EmitHeader parts\definitions` prints an `fnptr:` item as a typedef (`l1_emit_header.lm2:298`,
`L1EmitDecl\fnptr_def_text`). The step between, from a signature in the graph to an `fnptr:` item of the root,
has no general writer (section 1, row 4).

**The signatures of the kernel** (my search of `kernel/*.lm2`, 19 December): thirty, in ten files, all of one
form, `Name :: @(Group\data)`, a pointer to a method whose DATA is the named group. So the typedef of each
follows from one rule: its parameters are the inputs of that group in their order, and its result is the group's
`return:`.

| File | Signatures (the group of each) |
| --- | --- |
| `calls.lm2:3-4` | `Body` (`Calls\body_data`), `Host` (`Calls\host_data`) |
| `thread.lm2:3-5` | `Call` (`Thread\item_to_int`), `Current` (`Thread\ref_lmx`), `Enter` (`Thread\payload`) |
| `thread_mail.lm2:3-7` | `Accept`, `Take`, `Count`, `Close`, `ReceiveAdmit` |
| `post.lm2:17-23` | `Accept`, `Take`, `Count`, `Close`, `OwnedMatch` |
| `manager.lm2:3-8` | `Init`, `Pair`, `Take`, `Count`, `Step`, `Round` |
| `deliver.lm2:14-16` | `Send`, `Find`, `Turn` |
| `running_work.lm2:3-4` | `Call`, `Bridge` |
| `callback.lm2:7`, `process_deadline.lm2:5` | `Entry`, `Entry` |
| `actual_attempt.lm2:19-20` | `Produce`, `ReadPlace` |

Of these files the tool's program keeps `thread.lm2` and `thread_mail.lm2` (the mailbox of the one Thread); `calls`,
`manager`, `callback`, `process_deadline`, `running_work` and `actual_attempt` are not reached today, and `post` and
`deliver` leave with the parser service ([COMPONENTS](COMPONENTS-20261218.md)). So the general printer has at
most eight signatures to print in the first self-translation, those of `Thread` and `ThreadMail`. The trace is in
section 7.4; it changes this estimate.

### 6.4 Does the tool reach the callback carrier and the thread parts of `platform.lm2`?

What the source shows (`platform.lm2:112-238`):

- The callback carrier is used at two levels: `Platform\callback_release\release` and `…\done` (`:116-121`), and
  inside the `os:` block `carrier_callback\start` (`c.lmx_callback_arm`, `c.pthread_create`, `c.lmx_callback_posix`;
  `:219-232`), which starts an OS thread.
- The thread parts are the `os:` block's `id` (`c.pthread_self`), `read` (`c.clock_gettime`), `ms\milliseconds`
  (`c.nanosleep`, `c.sched_yield`).
- Corrected 19 December: I wrote here that the `os:` block holds no include. It does: `platform.lm2` has a second
  `os:` block at its top (`:5-13`) with the includes of each branch (section 7.2). They are records, not written
  by hand.

Which chain of calls reaches each: section 7.3. My expectation written here before the trace was half wrong: the
carrier IS reached without the mail, through the release of an arena.

### 6.5 Road c: does a method FIND its current Thread, or receive it?

**No sentence asks a method to find its Thread. Three sentences say it is given, and one cannot be met by a
search under the pthread key.**

- The activation is prepared WITH its Thread: "2. Prepare the invocation's separate CODE state and ordinary
  Thread/control context; retain the applicable active DATA-owner links." (`docs/spec/kernel-implementation.en.md:943`)
- A direct call may carry it: "A known native-to-native call may be emitted directly in C with actual values and
  necessary hidden place/context arguments." (`K:1151-1152`); "Known native-to-native calls remain direct machine
  calls with the required explicit and hidden parameters." (`CORE.md:790-792`)
- The start of a Thread hands it over: "Internal Thread launch parameters and the native method's local graph
  pointer are runtime concerns, not user arguments or hidden graph fields." (`K:933-935`); "R0's compiled form is
  an ordinary C method with a local pointer to the R0 graph." (`CORE.md:293-294`)
- **The one that excludes a search:** "The read is a direct relaxed load of `running` of the current Thread, not a
  call." (`CORE.md:783`). Under the key the current Thread is found by `pthread_getspecific`, which IS a call. So
  translated code can meet this sentence only if the Thread, or the address of its `running`, is already in the
  activation.
- The form `sys.c\tls:` is only LISTED, as one of five forms "with their bootstrap translation"
  (`docs/spec/L2_L3_CODING_INSTRUCTION.md:300-304`). Nothing requires the kernel to use it.

And the Thread is reachable from what a kernel method already receives: the roots of an arena hold it
(`layout.lm2:64`, the field `thread` of `KernelRootFields`; read so in `executor.lm2:41-47`). One arena belongs to
one Message and is "not accessed concurrently by several threads" (`K:257-258`). Most kernel methods take the arena
as their first formal.

**Who reads the three places today** (the whole kernel; the reach of each is in section 7.3):

| Place | Written | Read | For what |
| --- | --- | --- | --- |
| `lmx_thread_current` | `Thread\item\make_current` (`thread.lm2:65`) | Only `Thread\ref_lmx\current` (`thread.lm2:60`), which 24 call sites in 15 modules ask: `arena` 1, `thread` 2, `executor` 1, `sys` 2, `parser_service` 2, `deliver` 1, `callback` 3, `running_work` 2, `collection` 1, `lowered` 2, `actual_attempt` 1, `array_snapshot` 1, `translation_map` 1, `translation_packet` 1, `translation_service` 3 | In the tool's part of the kernel: `Arena\chunk_size\create` records the creator of an arena, to count live arenas (`arena.lm2:32-35`). |
| `lmx_counts` | `Counts\set\run` (`counts.lm2:12-14`), from `make_current` (`thread.lm2:71`) | `Counts\add\run`, `Counts\value\run` (`counts.lm2:20`, `:33`) | "what the checks count on this OS thread": allocations, growth, searches, name rows (`memory.lm2:108-133`). `Memory\observed\…` is called from `arena.lm2:98-99`, `:469`, `:491`, `arrays.lm2:258`, `:276`, `tables.lm2:102`, `conversion_index.lm2:47`, `:104`, `collection.lm2:445`. |
| `lmx_unattributed` | `Counts\add\run` (`counts.lm2:22`) | `Counts\value\run` (`:32`) | The count of observations made with no current Thread; a diagnostic. |

**What road c asks, as far as the source shows (D, not traced by a tool):**

1. The reads of the current Thread in the tool's part are few, and each stands in a method that has the arena or
   is called by one that has it. The creator of an arena is known to whoever creates it.
2. The counters are the hard part: `Memory`'s methods take no arena and no Thread ("counted and read by Memory
   without any knowledge of Thread", `counts.lm2:1`), and they serve the tests' counts, not the language. Either
   they receive the record of the counters, or the counting leaves the product and stays a matter of the tests.
   **Silent:** no document sentence I found asks for these counters at all.
3. With the two above done, no tls place is left, so neither the key nor a record kind for a C variable is needed.

It is a change of many call sites outside the tool's part too (the actors that leave the first build), so it
fits the lead's timing: after the first self-translation, before the acceptance.

**Decided (the lead, 18 December).** Road c is accepted: the Thread is given to a method, by its arena's roots or
as the hidden context argument, and never searched. The counters leave the product, since no document asks for
them; where a test of today needs such a count, the test gets it another way or goes, decided test by test. So
the `tls:` registry, the key and its runtime text, and `counts.lm2` are removed. The work is item 6a of
[the order](FIRST-SELF-TRANSLATION-20261218.md), with the call sites.

## 7. The inventory and the two traces (fable_pc, 19 December, at the lead's order)

**How it was made.** A call graph of my own, by text: every method of `kernel/` and `tests/` (3 036), every path in
a method's body that resolves to a method, absolute or relative, and the calls `sys.fromLmx(…)`. From
`FlatDriver\arena_to_int\unit` it reaches 1 236 kernel methods; Haiku's census, made from resolved names, has
1 246, and the counts by module are equal or within a few for every module. **The tool's reach** below is the same
graph with `sys\fromLmx` and `ParserService` cut, as the lead decided: 1 160 kernel methods (76 leave: `post` 17,
`ownership` 8, `runtime_records` 6, `memory` 6, `message` 5, `types` 5, …).

**What only a run can confirm.** The graph follows no call through a pointer, and a method that is named but
never executed counts as reached. Where a sentence below depends on a value at run time, it says so.

### 7.2 The inventory

1. **The record TYPEs.** Of the 115 records of `layout.lm2` the tool's reach names 58 (the most named: `KernelLmx`
   in 824 methods, `KernelArena` 787, `BindingWalk` 274, `L1CUses` 134, `WalkState` 88, `KernelTypeFields` 74).
   Eight more are named only through `sys.fromLmx` (`BuilderStep`, the four `Post…Fields`, `ScheduleFields`,
   `time_t`, `timespec`). 49 are named by no reached method (the `Executor…`, `P0…`, `Lower…`, `Reparent…`,
   `Service…`, `Translation…` records and the like). **No record TYPE is declared outside the registry:** every
   other pointer TYPE written in `kernel/` is a signature or an `API` table (7.4), or stands in a literal of the
   old lowering.
2. **The includes of an `os:` block.** `platform.lm2:5-13`: under `win:` `<windows.h>`, `<direct.h>`; under
   `default:` `<pthread.h>`, `<sched.h>`, `<time.h>`, `<unistd.h>`. `l1_platform.lm2:11-15`: `<windows.h>`,
   `<direct.h>`; `<unistd.h>`. No other module has one. `LowerPlan … includes` takes the branch the target names
   (`lower_unit.lm2:374-394`). So the headers of `pthread_self`, `sched_yield`, `nanosleep`, `clock_gettime` are
   records.
3. **The doors that no system header declares.**

   | Door | Its LMX source | Its Python source |
   | --- | --- | --- |
   | `LMX_ATOMIC_*` (6) | none; the literal of `l1_receivers.lm2:262` | `lmx-dev/bootstrap/runtime.py:943-955` |
   | `lmx_thread_current`, `lmx_counts`, `lmx_unattributed` | the registry `thread_tls.lm2:1-5` | `runtime.py:963` (`thread_local_declarations`), with the pthread text at `:975` |
   | `lmx_callback_done`, `lmx_callback_release` | none in the new route; as L1 text in a literal of the old lowering, `lower_callback.lm2:34-54` | `runtime.py:736`, `:778`: C functions with bodies |
   | `L1CUses` | the record `layout.lm2:504` | — |

4. **The constants.** `kernel/` has 69 groups that hold only typed literals. The tool's reach reads 23 of them at
   1 247 places (`Printer\field` 332, `Static\operators` 139, `Static\states` 107, `Expression\kinds` 85,
   `Binding\denotes` 80, `Operand\uses` 62, …). They need no C text: the kernel's own note says a path to "places
   of literal values only … is replaced by the literal (the group of constants)" (`record_words.lm2:8`). Whether
   the walk does so for each of the 23 is for Sonnet's run to show; I read the note, not the walk.

### 7.3 Trace A: the callback carrier, the thread parts and the tls places

| Door | Method | In the tool's reach | The chain |
| --- | --- | --- | --- |
| `lmx_callback_done` | `Platform\callback_release\done` (`platform.lm2:119`) | **Yes, without the mail** | `Arena\arena\release` → `attached_ready` (`arena.lm2:190-193`) |
| `lmx_callback_release` | `Platform\callback_release\release` (`:116`) | **Yes, without the mail** | `Arena\arena\release` → `release_attached` (`arena.lm2:194-202`) |
| `lmx_callback_arm`, `pthread_create` | `Platform\carrier_callback\start` (`:220`) | No | — |
| `pthread_self` | `Platform\id` (`:183`) | No | — |
| `clock_gettime` | `Platform\read` (`:188`) | No | — |
| `sched_yield`, `nanosleep` | `Platform\ms\milliseconds` (`:202`) | Only through what leaves | `sys\fromLmx` → `ParserService … awaited`; and in today's driver `Settle … one_level` (`tests/flat_driver.lm2:26`) |
| `lmx_thread_current` | `Thread\ref_lmx\current` (`thread.lm2:59`) | Yes | `Arena\chunk_size\create` (`arena.lm2:33`) |
| `lmx_counts`, `lmx_unattributed` | `Counts\add\run` (`counts.lm2:19`) | Yes | `Memory\count_size\allocate` → `Memory\observed\allocation` (`memory.lm2:94`, `:127`) |
| the atomics | `Memory\cell\acquire` (`memory.lm2:186`), `Memory\cell_value\release` (`:193`) | Yes | `Arena\arena\release` (`arena.lm2:176`); `Arena … allocate` (`arena.lm2:107`) |
| the atomics | the other seven methods of `memory.lm2:139-176` | Only through what leaves | the parser service; in today's driver `Settle` and `ThreadMail … close` |

**The callback carrier is the finding.** Releasing an arena asks `Platform\callback_release\done` and
`…\release` for the arena's packet, both under `if: arena\context != 0` (`arena.lm2:191`, `:199`). `arena\context`
is set in one place, `thread.lm2:673` (`sys.c\callback`), which the tool does not reach. So with one Thread the
two calls are never executed (a run confirms it), but the C of the unit still names two functions that must be
declared and LINKED. Their bodies exist today only in Python, or as a literal of the old lowering. This is one
more thing written by hand (section 3), and the one of them that a unit of the new route cannot leave out.

### 7.4 Trace B: the function-pointer types

**No method reached from the unit entry names any of the thirty signatures.** They are used in one place each: the
`API` table at the top of its module, a record of method pointers:

- `Thread\API` (`thread.lm2:6-10`): `enter`, `leave`, `running` of TYPE `@Call`; `current` of TYPE `@Current`;
- `ThreadMail\API` (`thread_mail.lm2:8-12`): `accept`, `take`, `count`, `close`;
- `Post\API` (`post.lm2:30-34`), `Deliver\API` (`deliver.lm2:17`), `Manager\API` (`manager.lm2:9`),
  `manager_running.lm2:3`.

A method takes the ADDRESS of such a table when a Thread is made: `(fields\mail_api)@ := @(ThreadMail\API)`
(`thread.lm2:178`, in `Thread\arena_graph_limit_view\create`), `(fields\api)@ := @API` (`thread.lm2:233`),
`Post\arena\create` (`post.lm2:66`), `Manager\arena_owner\create` (`manager.lm2:42`). The one call through such a
pointer in the kernel is `manager.lm2:198`.

Making the one Thread is not in the reach of the unit entry, but the stub's `main` does it. With
`Thread\arena_graph_limit\create` and the close of the mailbox added (today's `FlatDriver\run`, the parser
service cut), the reach grows by 268 kernel methods: `thread` 45, `post` 31, `collection` 29, `reparent` 17,
`service` 13, `graph_transfer` 13, `manager` 13, `retention` 11, `arena` 9, `thread_mail` 8, `ownership` 8,
`child` 8, `message` 7, … So what the stub really pulls in is far more than the six steps of the build-tool note
suggest, and it depends on which of `Settle` and `ThreadMail … close` the smallest stub keeps.

**Two consequences, for the lead.**

1. **What the general printer must print**, once a Thread is made: the typedefs of `Thread\Call` and
   `Thread\Current`, of the four of `ThreadMail` and the four of `Post`, and of `Manager`'s six if
   `Manager\arena_owner\create` stays reached. Each follows from one rule: `Name :: @(Group\data)` gives
   `typedef R (*Name)(the inputs of Group\data in order)`, `R` its `return:`.
2. **The `API` tables are places of the program's own graph that the tool's code names.** `@API` is "the address
   of a directly named Structure itself" (`html/LMX_semantics.en.md:2114`). After `RecordWords` these are the
   first such places found, and they stand on the stub's path. So either the program's graph is there at start
   (A3 of the first note), or these tables need another home; the author's words of 18 December say where a
   table lies: «Куда вы например таблицы положите? Они могут лежать только в графе в виде структур.»

### 7.5 The lead's decisions on the two findings (Opus, 19 December)

- **The `API` tables are not needed in the first build.** The smallest Thread is `Message\arena_graph\thread`
  (`message.lm2:67-70`), which leaves the mail, the schedule and the manager empty; the stub uses it
  ([BUILD-TOOL](BUILD-TOOL-20261218.md), section (f)). By my graph it reaches no `API` table and none of `Post`,
  `Manager`, `Settle`. So no function-pointer typedef is printed in the first self-translation, and the tool names
  no place of its own graph: D1 of [the first note](FIRST-SELF-TRANSLATION-20261218.md) stands.
- **An arena must not know a platform callback.** The release of the packet and of the context moves from
  `arena.lm2` to a method beside `open_context` in `thread.lm2`, and `Arena … release` refuses while a context is
  set. Then the unit of the first build names no `lmx_callback_*`. The callers that change are listed in
  [CONTEXT-RELEASE-CALLERS-20261219.md](CONTEXT-RELEASE-CALLERS-20261219.md).
