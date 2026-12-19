# The callers that release an arena which may hold an activation context (fable_pc, 19 December 2026)

Ordered by Opus, for `helper`, so that the change is mechanical. I read every site named here; nothing was run.
Lines are those of `lmx-dev/kernel-3/kernel` at `main`.

## The change (the lead's decision)

An arena must not know a platform callback. The activation context of a Thread is made by the Thread
(`Thread\arena_item\open_context`, `thread.lm2:665-675`), so the Thread gives it back:

1. A new method beside `open_context` in `thread.lm2` (here called **close_context**) does what
   `Arena\arena\release_attached` does for the context today (`arena.lm2:199-205`): if `arena\context` is 0 it
   returns 0; if the packet has not run (`Platform\callback_release\done` is 0) it refuses, returning 1, and
   changes nothing; else it releases the packet (`Platform\callback_release\release`), frees the context and sets
   `arena\context := 0`.
2. `Arena\arena\release` (`arena.lm2:163-189`) refuses, returning 1 and changing nothing, while `arena\context`
   is not 0. `attached_ready` (`:190-193`) goes. `release_attached` (`:194-`) keeps `unindex()` and the scratch,
   and loses the three lines of the context. Then `arena.lm2` names no `Platform\callback_release`.
3. Every caller below calls **close_context first, then the release**, and treats a refusal of close_context as it
   treats a refusal of the release today.

## Where a context comes from

Only `open_context`, called at the first turn or step of a Thread: `thread.lm2:702` (`Thread\item_entry_now\turn`)
and `:761` (the step by ticks). So an arena may hold a context only if it is the arena of a Thread that has run a
turn or a step. A scratch arena, a donor arena of a letter, the private arena of a mailbox, the canonical arena
and an arena that failed to open never hold one.

## The kernel callers that change: seven sites

| # | Site | The arena | The order now |
| --- | --- | --- | --- |
| 1 | `child.lm2:200-203`, `Child\parent_arena_child_arena_message\hand` | the child's arena, handed to its parent | The preflight `attachable` (`:191-199`) already refuses while the packet has not run, through `Ownership … preflight`. In `hand`: **close_context(child_arena)**, then `Ownership … splice`, then `Arena\arena\release(child_arena)`. |
| 2 | `ownership.lm2:52`, `Ownership\destination_source_to_int\preflight` | the source arena of a splice | The check `source\context != 0 && Platform\callback_release\done(…) = 0` stays a check, but it should ask the Thread's side (a "context ready" answer of close_context's module) so that `ownership.lm2` names no callback either. |
| 3 | `ownership.lm2:68`, `…\splice` | the same source | It calls `Arena\arena\release_attached(source)`; that call stays (index and scratch). The context is already closed by the caller of the splice (site 1). |
| 4 | `orphan.lm2:138-150`, `Orphan\owner_now\owner_child` | the orphaned child's arena | **close_context(arena)** before the first change of the block (before `ThreadMail … close` at `:141-143`), because the statements after it have no rollback; then the release at `:149`. Today the result of that release is not read, so a refusal passes silently; with the new order it cannot refuse. |
| 5 | `settle.lm2:136-141`, `Settle\parent_parent_arena_child_now\one` | the child's arena, on the success path | **close_context(child_arena)** before `Thread\parent_child\keep` at `:136` (the first change), then as now; the release at `:141`. The other path goes through site 1. |
| 6 | `running_work.lm2:86-90`, `RunningWork\item\join` | the settled child's arena | **close_context(settled_arena)** before `ThreadMail … close` at `:87`, then `Ownership\arena\release(settled_arena)` at `:89`. |
| 7 | `executor.lm2:420`, `Executor\item_to_int\close` | the stub's own Thread arena, which `Thread\item_ticks_now\step` steps at `:192` | **close_context(parent_arena)** before `(parent_roots\opened)@ := 0` at `:417-418`, then the two releases. R0's own arena is released by `Settle … one` at `:410`, which is site 5. |

One more, to decide when it is read with the code in hand: `translation_service.lm2:168`
(`TranslationService … abandon`) releases the service Thread's own arena after its mailbox is closed. If the service
has run a turn by then, it is an eighth site with the order of site 6. I did not trace whether `abandon` can come
after a turn.

## The kernel callers that do NOT change: 40 sites

They release an arena that no Thread has run in. By kind:

- **Scratch arenas:** `child.lm2:18`, `:27`; `collection.lm2:336`; `graph_transfer.lm2:452`; `parser.lm2:22`, `:76`;
  `reparent.lm2:461`; `retention.lm2:246`, `:280`; `translation_map.lm2:58`; `translation_worker.lm2:26`.
- **Donor arenas of a letter:** `executor_mail.lm2:109`, `:113`, `:120`, `:165`, `:168`; `parser_service.lm2:89`,
  `:175`; `post.lm2:135`, `:402`, `:607`; `service.lm2:301`; `translation_packet.lm2:15`;
  `translation_service.lm2:212`.
- **The private arena of a mailbox:** `post.lm2:88`, `:92`, `:142`.
- **An arena that failed to open, before any turn:** `message.lm2:11`, `:15`, `:19`, `:32`; `executor.lm2:54`, `:55`,
  `:56` (the cleanup of a failed `open`); `parser_service.lm2:39`, `:43`.
- **The canonical arena:** `executor.lm2:421`.
- **A reserved child that never ran:** `child.lm2:177` (`Child\parent\discard` drops prepared rows).
- **A Message arena made for a publication:** `reparent.lm2:434`.
- **The wrapper itself:** `ownership.lm2:159` (`Ownership\arena\release` calls `Arena\arena\release`).

For `child.lm2:177` and the failed opens the reason is that no turn has run; I read that from the code around
each site, and a run of the gate confirms it: a release that meets a context now returns 1.

## The tests

The gate is the old natives that run Threads. Two things change in `tests/`:

1. `tests/callback.lm2:157-236` tests the refusal directly: it calls `Thread\arena_item\open_context`, arms the
   packet with `c.lmx_callback_arm` and expects `Arena\arena\release_attached` to refuse (`:175-195`), and the same
   through a splice (`:219-236`). It moves to close_context: the armed packet refuses close_context, and the release
   refuses while the context is set.
2. Every test that drives a turn or a step of a Thread and then releases that Thread's arena itself needs
   close_context before its release. My rough search found six such files (`callback.lm2`, `executor_mail.lm2`,
   `mail.lm2`, `running.lm2`, `thread.lm2`, `translation_service_start.lm2`, 65 release sites in them, of 307 in
   83 files); the search is by the names of the turn methods and will have missed some. The gate finds the rest
   by itself: such a release now returns 1 where it returned 0.

## What the first build gets from it

After the change `arena.lm2` names no `lmx_callback_*`, so the unit of the tool, which makes its one Thread
without a turn or a step and never opens a context, names none either.
