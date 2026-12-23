# enter and leave of the locks in the kernel (helper, 23 December 2026: the two parts of the subagents, one page)

Premise checked by the parts: finder's table names one lock pair in a to l and one in m to z (post.lm2); the parts also read the four files of a grep of \enter(/\leave( and say which enters are locks and which are not. Side observation for the author: graph_put.lm2 origin sets put\above, put\apart and put\root before a refusal (see the a to l part's note).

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


# Enter/leave pairs in kernel files m to z (part M-Z)

Read only: no source changed, nothing committed, no translator or product run. Source: `lmx-dev/kernel-3/kernel/*.lm2` as it stands in the working tree. Requested by opus, 23 December 2026.

## How the files were chosen

- Finder's table `dev/k3-work/finder/OUTSIDE-ARENA-LOCK-PAIRS.tsv` holds one lock pair: `post.lm2`, `shut`, `box_to_int\enter(box)` at 116 and `box_to_int\leave(box)` at 147. It lists no other enter or leave line. OUTSIDE-THE-ARENA.md gives 31 enter and 36 leave lines; my scan finds the same totals for the whole kernel, the pair's lines included.
- So the files come from a grep of the kernel for `\enter(` and `\leave(` (the bare `enter(` and `leave(` give the same lines). Four m-z files contain such lines: `post.lm2`, `reader.lm2`, `stub.lm2`, `thread.lm2`. All four are covered here, not only the one the table names.
- Cross-check: arena.lm2 (3 enter lines), executor.lm2 (1 enter, 1 leave), graph_put.lm2 (4 enter) and graph_tool.lm2 (1 enter inside a string literal, line 1729) account for the rest of the kernel. m-z holds 22 enter and 35 leave lines.
- Correction to the finder's note on `post.lm2` `shut`: it says no call or loop lies between 116 and 147. That is wrong. The `while:` at 119 and the calls at 125 (`Ownership\arena\release(donor)`) and 132 (`Ownership\arena\release(private_arena)`) lie between them.
- A name alone does not decide what a call is. I read each callee:
  - `Post\box_to_int\enter` and `\leave` (post.lm2 182-223): a real lock, a re-entrant monitor per box with an owner thread and a depth count. `enter` returns invalid without taking the lock when `fields` or the thread id is 0. A caller that already owns the box adds one to the depth. Otherwise `enter` spins on an atomic flag and yields with `Platform\ms\milliseconds(0U)` after every 64 failed tries, so it blocks while another thread holds the box. `leave` returns invalid and changes nothing when the caller is not the owner or the depth is 0.
  - `...source_destination\enter` and `\leave` (post.lm2 698-722): a pair lock on two boxes, taken in address order (lower address first) and released second, then first.
  - `Thread\item_to_int\enter` and `\leave` (thread.lm2 431-460): a turn guard, not a mutual-exclusion lock. `enter` answers invalid when the Thread is already in its turn (437-438), answers stopped when it is done, not running, or successful (435-441), and otherwise takes the turn and makes the Thread current, saving the previous one (442-446). `leave` gives the turn back and restores the saved current Thread (451-457). It never waits.
  - `Thread\activation\enter` (thread.lm2 670-671): not a lock. It runs the callback packet. The activation context is released with its arena (comment at 630-632; `close_context` at 650).
  - `Reader\state_level_first_to_int\enter` (reader.lm2 1285-1296): not a lock. It opens an anonymous Structure one level deeper. The file has no leave for it. A level closes through `reach` (1263), `lower` (1279) or `marker` (1299).
- No `throw:` occurs in these four files, and grep finds no other exit call. Every exit below is a `return:`. Errors leave a method as status values.

Conventions: "between" means the lines after the enter and before the leave in the same method, in source order. A loop is a `while:` line and its body. A call is `name(` or `Group\name(`. The built-in `length(` counts as a call under the finder's rule and is marked as built-in.

## Methods

### Post\arena_box_to_int\closable
- File: post.lm2, lines 87-113.
- Lock: box monitor. Enter 91; leaves 95, 106, 110, 112.
- Exits: 89 return invalid (before the lock); 92 return invalid (enter refused, nothing held); 96, 107, 111 return invalid after leaves 95, 106, 110; 113 return ok after 112.
- More leaves than enters: one leave on each of the four exits after the lock.

### Post\arena_box_to_int\shut
- File: post.lm2, lines 114-148.
- Lock: box monitor. Enter 116 (result not checked); leaves 126, 133, 147.
- Exits: no return before 116. 127 return refused (after 126, inside the loop 119-131); 134 return refused (after 133); 148 return ok (after 147).
- More leaves than enters: one leave per exit after the lock. The enter can fail only when `fields` or the thread id is 0, and line 117 dereferences `fields` anyway.

### Post\arena_box_target_donor\accept
- File: post.lm2, lines 317-350.
- Lock: box monitor. Enter 325; leaves 330, 335, 349. The caller `send` (741) already holds this box there, so the enter only adds a level (191-193). The other callers, service.lm2:321 and thread_mail.lm2:16, are not checked here; for them the enter may be the first.
- Exits: 319 and 324 return before the lock (argument; target check); 326 return invalid (enter refused); 331 return invalid (after 330); 336 return result (after 335, `box_to_int\grow` refused at 333); 350 return ok (after 349).

### Post\arena_box_to_ref_lmx\take_receive
- File: post.lm2, lines 375-402.
- Lock: box monitor. Enter 376; leaves 381, 392, 400.
- Exits: 377 return 0 (enter refused); 382 return 0 (after 381, nothing to take); 393 return 0 (after 392, attach refused); 402 return target (after 400; `arena_target\received` at 401 runs after the release).

### Post\box_to_size_t\inbox
- File: post.lm2, lines 479-485.
- Lock: box monitor. Enter 480; leave 484.
- Exits: 481 return 0U (before the lock); 485 return count (after 484). Balanced.

### Post\arena_box_parent\inbox
- File: post.lm2, lines 501-522.
- Lock: box monitor. Enter 502; leaves 507, 511, 521.
- Exits: 503 return 0 (before the lock); 508 return 0 (after 507, ring check); 512 return 0 (after 511, `create_array` gave 0); 522 return copy (after 521).

### Post\cursor_to_ref_lmx\next
- File: post.lm2, lines 527-549.
- Lock: box monitor. Enter 532, in an OR chain, so it runs only when `open` and `box` are non-zero. Leaves 540, 548.
- Exits: 529 return 0 (cursor 0, before); 533 return 0 (no lock taken); 541 return 0 (after 540); 549 return result (after 548).

### Post\arena_cursor\take
- File: post.lm2, lines 555-574.
- Lock: box monitor. Enter 560, in an OR chain. Leaves 566, 570, 573.
- Exits: 557 return 0 (before); 561 return 0 (checks, or enter refused); 567 return 0 (after 566); 571 return 0 (after 570, `take_locked` gave 0); 574 return result (after 573).

### Post\arena_box_model_match_result\select_owned
- File: post.lm2, lines 631-667.
- Lock: box monitor. Enter 637; leaves 641, 645, 660, 663, 666.
- Exits: 633 and 636 return invalid (before the lock); 638 return invalid (enter refused); 642 and 646 return invalid (after 641 and 645); 661 return refused (after 660); 664 return ok (after 663, letter taken); 667 return empty (after 666, no letter matched).
- More leaves than enters: five exits after the one lock. The matcher `match(...)` at 657 runs under the guard. The contract at lines 18-19 says it must not re-enter the box or block.

### Post\source_arena_source_destination_arena_destination_index\source_destination\enter
- File: post.lm2, lines 698-711.
- Two box locks: enter 705 (first, the lower address) and enter 708 (second). Leave 710 (first) runs only when the second enter is refused.
- Exits: 700 return invalid (before any lock: source or destination 0, or equal); 707 return entered (first refused, nothing held); 711 return entered (both held on success; the first is already released at 710 on a refused second).
- Fewer leaves than enters: on success both locks pass to `source_destination\leave`, a different method.

### Post\source_arena_source_destination_arena_destination_index\source_destination\leave
- File: post.lm2, lines 712-722.
- No enter in this method. Leave 719 holds two calls: `box_to_int\leave(second)`, then `box_to_int\leave(first)`.
- Exits: 714 return invalid (guard, before any leave); 721 return result (a release refused); 722 return other.
- A leave without an enter in the same method. It is correct because callers take the pair with `enter` (705, 708, or 725). It would be a fault only if called without a successful enter; the guards at 699-700 and 713-714 match.

### Post\source_arena_source_destination_arena_destination_index\send
- File: post.lm2, lines 724-769. Called at 777 by `source_arena_cursor_destination_arena_destination\send` (771-780).
- Pair: enter 725 (`source_destination\enter`, run only when `source_arena` and `destination_arena` are non-zero); leaves 730, 739, 743, 768, each `source_destination\leave`, which releases both boxes.
- Exits: 726 return invalid (before the pair, or enter refused); 731 return invalid (after 730); 740 return refused (after 739); 744 return accepted (after 743, `arena_box_target_donor\accept` at 741 refused); 769 return ok (after 768).
- More leaves than enters: one pair, four exits after it.

### Reader\state_run_level_first_to_int\stand
- File: reader.lm2, lines 557-567.
- Enter 560: level open, not a lock. No leave in the method.
- Exits: 559 return 1 (`place` refused, before the enter); 561 return 1 (enter refused); 567 return 0.

### Reader\state_run_limit_level_first_fenced_to_int\place
- File: reader.lm2, lines 1205-1235.
- Enter 1224, inside `while:` 1207 (one level open per comment line). Not a lock. No leave.
- Exits: 1214, 1218, 1222 return 1 (close, lower or reach refused, before the enter); 1225 return 1 (enter refused); 1230 and 1233 return 1; 1235 return 0.

### Reader\state_run_first_indent_stop_end_to_int\item
- File: reader.lm2, lines 1408-1546.
- Enters 1523 (separated-line branch) and 1526 (else branch). Not locks. No leave.
- Exits: 1411, 1425 return 1 (fence); 1413, 1427 return refusal (fence text); 1434 return fenced line; 1448, 1451 return 1; 1453 return 0; 1472, 1485 return 1; 1492 return refusal; 1504, 1506, 1509 return 1 (place, settle, marker refused); 1511 return 0; 1515, 1518 return 1 (lower, leading refused); 1524 return 1 (enter 1523 refused); 1527 return 1 (enter 1526 refused); 1532, 1535 return 1; 1546 return 0.

### Stub\begin\run
- File: stub.lm2, lines 150-206.
- Enter 201: `Thread\item_to_int\enter(thread)`, a turn guard. The method has no leave. On success it returns the Thread still entered (205); by design `Stub\finish\run` leaves it.
- Exits before the enter: 152 (arena 0); 157 (root 0, releases at 155-156); 167 (record or arguments 0, releases at 165-166); 177 (fields or slot 0, releases at 175-176); 188 (an argument failed inside the loop 182-190, releases at 186-187).
- Exits after the enter: 204 return 0 (enter refused, releases at 202-203); 205 return thread (Thread left entered).

### Stub\finish\run
- File: stub.lm2, lines 25-40.
- No enter here. Leave 30 (`Thread\item_to_int\leave(thread)`) is the first statement, before the arena release at 35.
- Exits: 33 return result (arena 0, after the leave); 40 return result.
- Pairs with the enter at 201 in another method. Fault risk: if `finish\run` runs after `begin\run` returned 0, the leave has no enter, and `begin\run` has already released the arena that holds the Thread (155-156, 165-166, 175-176, 186-187, 202-203), so line 31 reads a released arena. Nothing under lmx-dev/kernel-3 calls `begin\run` or `finish\run`, so the contract is not exercised in this tree.

### Thread\item_entry_now\turn
- File: thread.lm2, lines 687-700.
- Enter 691 (`return: item_to_int\enter(item)`, in the branch where the Thread has no arena). No leave: the enter's status goes back to the caller, and the turn stays open if it is ok.
- Activation enter 698: not a lock; it runs the packet.
- Exits: 691 (enter status); 693 return invalid (`open_context` refused); 700 return outcome.
- Callers: tests only (tests/mail.lm2:421; tests/running.lm2:56, 297, 308; tests/thread.lm2:220, 245, 251, 267). None in kernel/.

### Thread\item_entry_now\within
- File: thread.lm2, lines 701-731.
- Enter 709 (turn); leave 724.
- Exits: 707 return invalid (before the enter); 721 return entered (enter refused, nothing taken); 727 and 730 return invalid (after 724); 731 return ok (after 724).
- Balanced: every path past the enter reaches 724. On the success path, the only call between 709 and 724 is `item_entry\dispatch(` at 722 (it runs the Thread's body), and there is no loop. Lines 711-721 are the enter-refused branch.

### Thread\item_ticks_now\step
- File: thread.lm2, lines 741-761.
- Enter 748, only in the branch where the Thread has no arena. No leave in this method. The activation enter at 759 is not a lock; make_current at 758 and 760 bracket it.
- Exits: 744 return invalid (before); 750 return answer (the enter's status; the turn stays open if it is ok); 752 return invalid (`open_context` refused); 761 return outcome.
- Risk: the enter takes the turn only when the Thread is running and not successful (thread.lm2 439-446). The comment at 746 says an arena-less Thread is done. The code does not check this, and I did not verify it against where the arena is released.
- Callers: executor.lm2:195, manager.lm2:151, running_lane.lm2:67.

## Tables per file

### post.lm2

| enter line | leave line(s) | exits (return / throw / error and where) | between (call or loop, with the line) | note |
|---|---|---|---|---|
| 91 (closable) | 95, 106, 110, 112 | Before the enter: 89 return invalid. Enter refused: 92 return invalid (no leave). After 95: 96 return invalid. After 106, inside the loop: 107 return invalid. After 110: 111 return invalid. After 112: 113 return ok. No throw. | 95: built-in `length(` 94 only. 106: loop `while:` 99-108; calls `length(` 100 and `Ownership\arena\releasable(` 105. 110: loop 99-108; calls 100, 105, and `releasable(` 109. 112: loop 99-108; calls 100, 105, 109. | Enter checked. One leave on each exit after the lock. |
| 116 (shut) | 126, 133, 147 | No exit before 116. After 126, inside the loop 119-131: 127 return refused. After 133: 134 return refused. After 147: 148 return ok. | 126: loop `while:` 119-131; calls `length(` 120 and `Ownership\arena\release(donor)` 125. 133: loop 119-131; calls 120, 125, built-in `length(` 130, `Ownership\arena\release(private_arena)` 132. 147: loop 119-131; calls 120, 125, 130, 132. | Enter result not checked. It refuses only for fields 0 or thread id 0, and line 117 reads `fields` anyway. The finder table's "no" for 116-147 is wrong. |
| 325 (accept) | 330, 335, 349 | Before the lock: 319 return invalid (argument 0); 324 return refused (target check). Enter refused: 326 return invalid. After 330: 331 return invalid. After 335: 336 return result (grow refused). After 349: 350 return ok. | 330: call `box_to_ref_PostFields\fields(` 327; built-in `length(` 329. 335: calls 327, built-in `length(` 332, `box_to_int\grow(` 333. 349: calls 327, 333 (only when the inbox is full), built-in `length(` 329, 332, 338. No loop. | Called from `send` (741), which already holds this box, so the depth goes up and back (lines 191-193). Callers service.lm2:321 and thread_mail.lm2:16 are not checked here. |
| 376 (take_receive) | 381, 392, 400 | Enter refused: 377 return 0 (no lock). After 381: 382 return 0. After 392: 393 return 0 (attach refused). After 400: 402 return target; `arena_target\received` (401) runs after the release. | 381: call `box_to_ref_PostFields\fields(` 378; built-in `length(` 380. 392: calls 378 and `Ownership\destination_source_handed_count_to_int\attach(` 391 (donor branch). 400: calls 378, 391, and `Ownership\arena\release(donor)` 394 (donor branch). No loop. | Balanced on every path. |
| 480 (box_to_size_t\inbox) | 484 | Enter refused: 481 return 0U (no lock). After 484: 485 return count. | 484: call `box_to_ref_PostFields\fields(` 482. No loop. | Balanced. |
| 502 (arena_box_parent\inbox) | 507, 511, 521 | Enter refused: 503 return 0. After 507: 508 return 0. After 511: 512 return 0 (`create_array` gave 0). After 521: 522 return copy. | 507: call `box_to_ref_PostFields\fields(` 504; built-in `length(` 506. 511: calls 504 and `RuntimeRecords\arena_parent_count\create_array(` 509. 521: calls 504, 509; loop `while:` 515-520 (built-in `length(` 516 only). | One leave on each exit after the lock. |
| 532 (cursor_to_ref_lmx\next) | 540, 548 | Before: 529 return 0 (cursor 0). Not run (open or box 0) or refused: 533 return 0. After 540: 541 return 0. After 548: 549 return result. | 540: call `box_to_ref_PostFields\fields(` 534; built-in `length(` 538; no loop. 548: call 534; built-in `length(` 538 and 542; no loop. | Enter runs only when `open` and `box` are non-zero (OR chain, short-circuit). |
| 560 (arena_cursor\take) | 566, 570, 573 | Before: 557 return 0. Not run or refused: 561 return 0. After 566: 567 return 0. After 570: 571 return 0 (`take_locked` gave 0). After 573: 574 return result. | 566: call `box_to_ref_PostFields\fields(` 562; built-in `length(` 564. 570: calls 562 and `Post\arena_fields_index_to_ref_lmx\take_locked(` 568; its loop 598-608 and its attach and release calls sit inside the callee. 573: calls 562, 568 (as for 570). No loop in `take` itself. | The caller owns the box guard for `take_locked` (comment at 581). |
| 637 (select_owned) | 641, 645, 660, 663, 666 | Before the lock: 633 and 636 return invalid. Refused: 638 return invalid. After 641: 642 return invalid. After 645: 646 return invalid. After 660: 661 return refused. After 663: 664 return ok. After 666: 667 return empty. | 641: call `box_to_ref_PostFields\fields(` 639. 645: call 639; built-in `length(` 644. 660 and 663: loop `while:` 649-665 with calls `match(` 657 (the predicate), `take_locked(` 658, built-in `length(` 650. 666: loop 649-665 (same calls). | Five leaves for one enter. The predicate runs under the guard; the contract at lines 18-19 says no re-entry and no blocking. |
| 705 (source_destination\enter, first) | 710 (only if 708 is refused); on success 719 in `source_destination\leave` | Own exits of the enter method: 700 return invalid (before any lock); 707 return entered (first refused, nothing held); 711 return entered. | 705 to 710: call `box_to_int\enter(second)` at 708 (the second lock). | On success the first lock is released at 719, in the other method. |
| 708 (source_destination\enter, second) | 710 (refused); on success 719 | After a refusal: 710 leave(first), then 711 return entered (refused status). On success: 711 return ok with both held. | 708 to 710: only the `if:` at 709; no call, no loop. | The second lock is released on success at 719. |
| 725 (send, through source_destination\enter) | 730, 739, 743, 768 (each `source_destination\leave`, both boxes) | Before the pair: 726 return invalid (enter refused, or an arena 0). After 730: 731 return invalid. After 739: 740 return refused. After 743: 744 return accepted (accept refused). After 768: 769 return ok. | 730: call `box_to_ref_PostFields\fields(` 727; built-in `length(` 729. 739: calls 727, built-in `length(` 729, 733; no loop. 743: calls 727, `arena_box_target_donor\accept(` 741 (its own enter and leave, entered again), built-in `length(` 729, 733; no loop. 768: calls 727, 741; loop `while:` 746-756. | One pair, four leaves, one per exit. |
| none in this method | 719 (in `source_destination\leave`; two calls: second, then first) | Before: 714 return invalid (guard). After 719: 721 return result (a release refused); 722 return other. | none: 719 follows the guard at once | Leave without an enter in the same method. Correct, because callers take the pair with `enter` (705, 708 or 725). |

### reader.lm2

| enter line | leave line(s) | exits (return / throw / error and where) | between (call or loop, with the line) | note |
|---|---|---|---|---|
| 560 (state_run_level_first_to_int\stand) | none | 559 return 1 (`place` refused, before the enter); 561 return 1 (enter refused); 567 return 0. No throw. | n/a: there is no leave | Level open, not a lock. The level closes later through reach, lower or marker. |
| 1224 (state_run_limit_level_first_fenced_to_int\place) | none | 1214, 1218, 1222 return 1 (close, lower or reach refused, before the enter); 1225 return 1 (enter refused); 1230 and 1233 return 1; 1235 return 0. | n/a: there is no leave | Level open inside `while:` 1207, once per comment line. Not a lock. |
| 1523 (state_run_first_indent_stop_end_to_int\item) | none | 1524 return 1 (enter refused). Other exits of `item` are listed in its section. | n/a: there is no leave | Separated-line branch (1512-1524). Not a lock. |
| 1526 (same method) | none | 1527 return 1 (enter refused). | n/a: there is no leave | Else branch (1525-1527). Not a lock. |

### stub.lm2

| enter line | leave line(s) | exits (return / throw / error and where) | between (call or loop, with the line) | note |
|---|---|---|---|---|
| 201 (Stub\begin\run) | 30 (Stub\finish\run, another method) | begin\run: 152, 157, 167, 177, 188 return 0 before the enter (157, 167, 177, 188 after releases); 204 return 0 (enter refused, with releases); 205 return thread, Thread left entered. finish\run: 33 and 40 return result. No throw. | none in code. By design the program's R0 runs between them with the Thread current (comment lines 10-13). No caller of either method under lmx-dev/kernel-3. | Turn guard (`Thread\item_to_int`). Pair across methods, by design. Fault if finish runs after a refused begin (see the section). |

### thread.lm2

| enter line | leave line(s) | exits (return / throw / error and where) | between (call or loop, with the line) | note |
|---|---|---|---|---|
| 691 (item_entry_now\turn, arena-0 branch) | none in this method (the enter's status is returned) | 691 return enter status; 693 return invalid (`open_context` refused); 700 return outcome. No throw. | none: the enter is the return | The turn stays open if the status is ok. Callers: tests only. |
| 698 (turn, activation) | none (not a lock) | 700 return outcome | n/a | `Thread\activation\enter` runs the callback packet (`Callback\packet\run`). |
| 709 (item_entry_now\within) | 724 | Before: 707 return invalid. Refused: 721 return entered. After 724: 727 return invalid (boundary or body status); 730 return invalid (`give_back_stopped` refused); 731 return ok. | 709 to 724: call `item_entry\dispatch(` 722 (runs the Thread's body); no loop. Lines 711-721 are the refused branch, not on the success path. | Balanced. |
| 724 (within; leave of 709) | matches 709 | see 709 | see 709 | Leave of the pair at 709. |
| 748 (item_ticks_now\step, arena-0 branch) | none in this method | 744 return invalid (before); 750 return answer (the enter's status); 752 return invalid and 761 return outcome (arena path) | none before the return; `Schedule\item_now\tick(` 749 runs after the enter | The turn stays open if the enter is ok. Risk in the section. |
| 759 (step, activation) | none (not a lock) | 752 return invalid (before); 761 return outcome | n/a; make_current at 758 and 760 bracket it (context switch) | Not a lock. |

## Counts and methods where leaves and enters differ

Counts in m-z: 22 enter lines and 35 leave lines (36 leave calls, because post.lm2:719 holds two). Of the 22 enters, 16 are lock or turn-guard calls (11 `box_to_int` and 1 `source_destination` in post.lm2; 1 in stub.lm2; 3 `Thread\item_to_int` in thread.lm2), and 6 are not locks (4 reader level opens, 2 activation runs in thread.lm2). The 35 leaves are all releases: 33 in post.lm2 (29 `box_to_int` lines, 4 `source_destination`), 1 in stub.lm2, 1 in thread.lm2. reader.lm2 has no leave.

Methods where leaves and enters differ:
- post.lm2 `closable` (1 enter, 4 leaves), `shut` (1, 3), `accept` (1, 3), `take_receive` (1, 3), `arena_box_parent\inbox` (1, 3), `cursor_to_ref_lmx\next` (1, 2), `arena_cursor\take` (1, 3), `select_owned` (1, 5), and `send` (1 pair, 4). Several exits follow one lock, and each exit leaves once. No fault.
- post.lm2 `source_destination\enter`: 2 enters, 1 leave. On success both locks pass to `source_destination\leave` in another method. The leave at 710 covers only a refused second lock. No fault.
- post.lm2 `source_destination\leave`: 0 enters, 2 leaves. It releases the pair taken by `enter`. No fault on a normal path.
- stub.lm2 `Stub\begin\run`: 1 enter, 0 leaves, by design (the leave is in `Stub\finish\run`). stub.lm2 `Stub\finish\run`: 0 enters, 1 leave. Fault risk: if `finish\run` runs after a refused `begin\run`, the leave has no enter and the arena was already released. Not exercised in this tree.
- thread.lm2 `item_entry_now\turn` (1 enter, 0 leaves) and `item_ticks_now\step` (1 enter, 0 leaves): the turn is not released in the method. This is correct only if an arena-less Thread always answers stopped. Not verified.
- reader.lm2 (4 enters, 0 leaves): level opens, not locks.
- Equal counts: `box_to_size_t\inbox` (1 and 1) and `item_entry_now\within` (1 and 1).

Apart from the two cross-method pairs above (`source_destination`, and `Stub\begin\run` with `Stub\finish\run`), every leave in these files follows an enter on the same path. Not in scope: `Memory\flag\acquire` (settle.lm2:17) and `Memory\flag_value_to_int\exchange` (post.lm2:199) are atomic flag operations, not enter/leave pairs. The Thread turn pair also appears at executor.lm2:81 and 85; the a-to-l part covers it.
