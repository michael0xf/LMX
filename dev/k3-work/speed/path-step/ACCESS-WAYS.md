# Every way compiled code reaches a place outside its own Structure (by reading 232M; C from the generation-3 lmx.c of jm232; speed, 29 December)

| way | writer (kernel/walk.lm2 unless named) | one line of the C |
| --- | --- | --- |
| 1. Climb and cell number: up the parents, then cell N of each step | graph place writer about :42385-42470 (`owner_step "owner_above_to_ref"`, then `owner_index_to_ref` :42525) | `owner_index_to_ref_read(owner_index_to_ref_read(owner_above_to_ref_up(owner_above_to_ref_up(lm0_graph)), N), M)` (117 lines with `index_to_ref_read`, 84 with `above_to_ref_up`) |
| 2. The method's own graph pointer handed in (where all of 1 starts) | the call's mark `state_owner_mark_to_int written` (:42470-) and `named_path` (:37010) | `l_Door_item_to_int_turned(… lm0_graph …)` |
| 3. Hidden formals: the places of the owners, handed by the caller as pointers | header: kernel/unit.lm2 :2254, `state_holder_up_text_to_int hidden` (:21100); call: the loop over owners (:37440) | `…targe(KernelArena * arena, KernelLmx ** lm_family, size_t * lm_bytes, …)` |
| 4. A place of the graph held by a local at the head of the method (an owner the caller cannot give) | `graph_place` (:40018), the local `lm_hN` (:37736-37760) | `lm_h1 :@… ` then `(cast: (@T) Records\…(@lm_h1, address, sizeof(T)))` |
| 5. The active frame of an owner (the Thread's chain of held frames) | :19086-19110 (`lm_held :@ThreadFields`, `lm_top`) | `lm_held :@ThreadFields …; lm_top :@ …(lm_held)` |
| 6. A piece's context (a block handed to an operator) | the pieces' header `lm_piece (context :@; failure :@size_t)` (:15730 area) | `fnptr: lm_piece (context :@; failure :@size_t) int` |

Calls of methods of other modules by name are not places. Not looked at: the interpreter (no compiled code), SLJIT's own loads (`sys.translate`).

## How often each way stands in the C (static places, not runtime; the kernel's generation-3 lmx.c of jm232; `shares.py`)

| way | places in the C |
| --- | --- |
| 1. climb and cell number | 172 chains of climbs (428 `up()` calls; 150 `index_to_ref` reads, some of them walks down) |
| 3. hidden formals used (`lm_name[0]`, without the thunks' `lm_out`) | 580 |
| 4. a place held by a local at the head (`lm_hN`) | 2 |
| 5. an owner's active frame | 0 here |
| 6. a piece's context | 0 here |

(2, the graph pointer handed on, 196, is where way 1 starts, not an access.) So of the outer accesses about three quarters go through hidden formals and about a quarter climb by cell numbers. A program with pieces or held frames would differ; only the kernel's C was counted.

## The 172 climbs by what they are for (`climbs.py`, the same C)

| class | chains | examples |
| --- | --- | --- |
| the graph of the CALLEE, climbed for and handed as the first actual of its call (not a data access: the callee's code identity, a method group of another module) | 164 | `Stub_again_turn → Door_item_to_int_turned(climb…)`, `Thread_arena_lexical_result_letters → InterpreterPost…turned(climb…)` |
| a value of a place of the root read or compared (`(*(…int*)…)`) | 8 | `Tool_arena_launch_run` |
| a write of an outer place; entered from outside compiled code (thunk, letter) | 0 seen | |

So a climb is almost never a data read: it fetches the callee's own graph (its identity), which no hidden formal carries today (the caller is not inside the callee's module).

**Way 3 at the outermost caller**: the pointers come from the owner itself — its own locals, passed by address or as they are (e.g. `Types_arena_to_int_start` passes its own `arena, meta, …`); no climb and no lookup at the entry.

## What the methods that receive `lm0_graph` do with it (`graphuse.py`, the same C)

| class | methods |
| --- | --- |
| 1. nothing | 5 |
| 2. only hands a graph (its own or a climbed one) to a callee | 41 |
| 3. reads a place through it | 2 (`Tool_arena_launch_run`, `Tool_arena_recipe_sources_program_produc`) |
| 4. hands it to the kernel as a value | 0 |

48 methods receive it; after the closure over the handing (a method that hands to one that needs it needs it too) **3 of 48 need it**.

**What breaks if the first actual is passed only where needed** (by reading, not tried): (a) a call through a pointer with a signature: all methods behind one signature must take the same first actual, so «needs graph» is a property of the SIGNATURE (any implementor needs → all take); (b) the interpreter's thunks and the shape keys carry the word `G` for the graph: the thunk of a method without it must not pass it; (c) `sys.translate` (SLJIT) builds calls by the same key; (d) a method compiled with the kernel fixes its ABI at the kernel's build: a program calling it must read the mark from the stored kernel, not decide it again.
**Instructions saved per such call, an ESTIMATE**: three `up()` and three index reads, not inlined under TinyCC, about 40-70 instructions a call; not measured.

## Judge 1: programs (the same scripts; `programs.sh`; C of Mix by the 232H trial tool, of the Commander by 231)

| | kernel | Mix (whole C / program's own methods) | Commander (whole C) |
| --- | --- | --- | --- |
| methods receiving `lm0_graph` | 48 | 92 / 44 | 1 268 |
| need it after the closure | **3** | **24** / **21** | **1 145** |
| climb chains | 172 | 320 | 12 164 |
| of them for a callee's graph | 164 | 256 | 5 227 |
| reads or writes of an outer value | 8 | 18 (+38 taken into a local) | 5 475 (+1 462 as other actuals or locals) |

The mark removes nearly everything in the kernel, about three quarters of the methods in Mix, and about one method in ten in the Commander: its methods read the module's state at the root (`…[10][7]`, `…[855][1][13]`), which is data through the graph. Class «4, hands it as a value» in `graphuse.py` is in truth such reads passed as actuals. Static places in the text, not runtime.
