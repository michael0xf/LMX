# Enter/leave pairs in kernel files a to l (part A-L)

Read only: no source changed, nothing committed, no translator run. Source: `lmx-dev/kernel-3/kernel/*.lm2`. Requested by opus, 23 December 2026.

## How the files were chosen

- Finder's table `dev/k3-work/finder/OUTSIDE-ARENA-LOCK-PAIRS.tsv` holds one lock pair: `post.lm2`, `shut`, `box_to_int\enter(box)` at 116 and `box_to_int\leave(box)` at 147. Its other rows are memory pairs. So the table names no file in a to l, and it does not list the other 65 lock lines (the kernel has 31 enter and 36 leave lines, as OUTSIDE-THE-ARENA.md says).
- I grepped the kernel for `\enter(` and `\leave(`; the bare `enter(` and `leave(` give the same lines. The four a-to-l files with such lines are `arena.lm2`, `executor.lm2`, `graph_put.lm2` and `graph_tool.lm2`.
- A name is not a lock. I read the definition of each callee. `enter` is also the page-index insert `Arena\pages_chunk\enter` (arena.lm2:383) and the Structure push `GraphPut\put_object\enter` (graph_put.lm2:247). The only lock in these files is the turn lock `Thread\item_to_int\enter` / `leave` (thread.lm2:431 and 447): `enter` refuses while the item is already in its turn (437-438), takes the turn (442-446) and makes the item current (445); `leave` gives the turn back (451-452) and restores the previous current Thread (455-456).
- LMX has a `throw:` statement that leaves a method (walk.lm2:13198). None of the four files contains one, so every exit below is a `return`.

## Methods

### Executor\opener_chunk_size_turn_limit_close_limit\open
- File: executor.lm2, lines 61-136.
- Lock pair: enter 81, leave 85, on `parent`.
- Exits: 14 `return` statements. Before the enter: 63, 65, 68, 74, 80. Enter refused: 83 (no leave, because the turn was not taken). After the leave: 88, 93, 97, 115, 119, 123, 134 (failure, after `Executor\item_to_int\close` at 133) and 135 (success).
- Between enter and leave on the success path: the call at 84 (`Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve`). No loop. The call at 82 runs only on the refused branch.
- The group name occurs only at its header (executor.lm2:26), so nothing in `kernel/` calls this method.

### Arena\arena_chunk\add
- File: arena.lm2, lines 398-406.
- Enter 405, in the `else:` branch of 402-404. No leave. No return: the method falls through at 406.

### Arena\arena_to_ref_KernelPages\index
- File: arena.lm2, lines 411-449.
- Enters 442 and 446, each inside a `while: chunk != 0` loop (441 and 445). No leave.
- Exits: return 0 at 428 (table allocation failed), return 0 at 436 (key or chunk array allocation failed), return pages at 448.

### GraphPut\put_number\enter
- File: graph_put.lm2, lines 100-108.
- Enter 104 (`GraphPut\put_object\enter`). No leave.
- Exits: return 1 at 103 (number not made), return 1 at 105 (enter refused), return 0 at 107. After a successful enter, `GraphPut\put\settle` runs at 106.

### GraphPut\put_count_name\open
- File: graph_put.lm2, lines 320-333.
- Enter 329. No leave. Exits: return 1 at 328 (cell write failed, before the enter), return 1 at 330 (enter refused), return 0 at 332. `put\settle` at 331.

### GraphPut\put_type_count_name\shaped
- File: graph_put.lm2, lines 351-364.
- Enter 360. No leave. Exits: return 1 at 359 (cell write failed) and 361 (enter refused), return 0 at 363. `put\settle` at 362.

### GraphPut\put_int_type_count_name\origin
- File: graph_put.lm2, lines 383-395.
- Enter 391. No leave. Exits: return 1 at 389 (cell write failed) and 392 (enter refused), return 0 at 394. `put\settle` at 393.

### GraphTool\state\fill
- File: graph_tool.lm2, lines 1721-1769.
- Line 1729 is not a call. It is a string literal, `"            GraphPut\\put_number\\enter(put "`, passed to `LowerOut\text_word_to_int\add` and written into the body of the generated program, inside the `while` at 1722. No leave.
- Exits: return 1 at 1767 (refused), return 0 at 1768.

## Tables per file

### executor.lm2

| enter line | leave line(s) | exits (return / throw / error and where) | between (call or loop, with the line) | note |
|---|---|---|---|---|
| 81 | 85 | Before the enter: return 0 at 63, 65, 68, 74, 80. Enter refused: return 0 at 83 (after the cleanup call at 82); no leave. After the leave: return 0 at 88, 93, 97, 115, 119, 123, 134; return item at 135. No throw. | call at 84 (`Child\...\reserve`); no loop | Balanced: every path that passed the enter reaches the leave at 85 with no return between. The leave's status at 85 is not checked; it can be invalid only if parent has no ThreadFields (thread.lm2:450), which the enter already ruled out (433-434). While the turn is held, a nested enter of the same item returns invalid (thread.lm2:437-438), so it fails rather than deadlocks. Parent is the current Thread from 445 until the leave restores the previous one (455-456). |

### arena.lm2

| enter line | leave line(s) | exits | between | note |
|---|---|---|---|---|
| 405 (`Arena\arena_chunk\add`) | none | none; falls through at 406 | n/a | Not a lock. `Arena\pages_chunk\enter` (383-392) writes the chunk's pages into the page index (keys, chunks, count at 389-391). The kernel's only `leave:` methods are post.lm2:211, post.lm2:712 and thread.lm2:447, so there is no matching leave. |
| 442 (`Arena\arena_to_ref_KernelPages\index`) | none | return 0 at 428 and 436; return pages at 448 | loop: `while: chunk != 0` at 441 | Not a lock: same callee. This is the rebuild of the index that `add` requests at 403 when the table would be over half full, filled from both chains. |
| 446 (same method) | none | same as 442 | loop: `while: chunk != 0` at 445 | Not a lock. |

### graph_put.lm2

| enter line | leave line(s) | exits | between | note |
|---|---|---|---|---|
| 104 (`GraphPut\put_number\enter`) | none | return 1 at 103 and 105; return 0 at 107 | n/a | Not a lock. `GraphPut\put_object\enter` (247-255) pushes the object as an open Structure on `put\stack` (251-253) and refuses when the stack is full (248-250). The success path then calls `put\settle` (106), which pops full Structures (74-83). The comment at 99 describes `put_number\enter` as opening the Structure; the comments at 334, 365 and 396 name it for the cells written later. |
| 329 (`GraphPut\put_count_name\open`) | none | return 1 at 328 and 330; return 0 at 332 | n/a | Not a lock: a push. The cell is written at 327, before the enter, so a refused enter returns 1 after that write. |
| 360 (`GraphPut\put_type_count_name\shaped`) | none | return 1 at 359 and 361; return 0 at 363 | n/a | Not a lock: a push. Same order as 329 (cell written at 358, before the enter). |
| 391 (`GraphPut\put_int_type_count_name\origin`) | none | return 1 at 389 and 392; return 0 at 394 | n/a | Not a lock: a push. The cell is written at 388. On the refused return at 392, `put\above` (384), `put\apart` (385) and `put\root` (390) are already set. The contract at graph_put.lm2:16 says a failing command "changes nothing else". Not a lock question; flagged for the owner of graph_put. |

### graph_tool.lm2

| enter line | leave line(s) | exits | between | note |
|---|---|---|---|---|
| 1729 (text in `GraphTool\state\fill`) | none | return 1 at 1767; return 0 at 1768 | loop: `while` at 1722 (the write is inside the `if` at 1728) | Not a call. The string is the text of a command for the generated program; the command it names is `GraphPut\put_number\enter` (graph_put.lm2:100), a Structure open, not a lock. |

## Count and mismatches

In these four files there are 9 enter lines (8 calls and 1 text inside a string) and 1 leave line. The one lock pair, executor.lm2 81-85, is balanced. Seven methods have enters and no leave (8 enter lines): `Arena\arena_chunk\add`, `Arena\arena_to_ref_KernelPages\index` (2 enters), `GraphPut\put_number\enter`, `GraphPut\put_count_name\open`, `GraphPut\put_type_count_name\shaped`, `GraphPut\put_int_type_count_name\origin` and `GraphTool\state\fill` (text). The reason is the same for all of them: the enter is a page insert or a Structure push, so no leave is expected. No method here has more leaves than enters, and there is no leave without its enter. Outside the set, callback.lm2 (also a to l) defines `packet\enter` (line 54) with no call site in `kernel/`; it saves and restores the current Thread around a callback and is not a lock.
