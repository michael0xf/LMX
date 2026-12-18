Superseded: CORE §7 (1e7c75f80) supersedes these notes; kept here as history only.

# Design: waits, stops, starts and ends through mail (16 December 2026)

Status: design only. Section 5 added after opus's point on sleeps (16 December). No code is changed by this note. Point 1 was resolved by opus (16 December). Point 2 is decided by opus from fable_pc's note (dev/k3-message/fable/CHILD-END-1216.md on main). Point 3 is agreed.
Basis: origin/main 70d734746; inventory of the sites: dev/k3-message/haiku/WAIT-INVENTORY-20261216.md.

## 1. The rules, quoted

CORE section 7 (docs/spec/CORE.md, anchors `mail-only-synchronization` and `running-check`):

- "`LmxMsg` is the closed record `{running, success, handoff_ready, graph}`."
- "Successful finalization publishes prepared mail and child reservations; failure discards unpublished work without rolling back earlier explicit graph changes. Stop requests, success, cleanup, waiting, delivery, and entry counts remain distinct under the Thread/Message API."
- "`post`, `send`, and `receive` share one transport. An inbox item carries its target and donor arena together. Taking it attaches the donor under the existing ownership contract; refusal preserves the pair."
- "**Mail is the only synchronization.** No lock exists anywhere in the kernel except in the mail. Kernel code does not use C multithreading: it is written directly with Message, the layer over the chosen C implementations. Threads share data only for reading: several Threads may read the same arrays, and none writes them."
- "The read is a direct relaxed load of `running` of the current Thread, not a call. When the flag is 0 the method leaves by its failure path, so registered `finally` actions run; the check is not a turn boundary."

Thread/Message API (html/LMX_semantics.en.md, section 15.11):

- 15.11.1: "Wait state belongs to the sender, separately from the recipient API and inbox. Every wait refers to its original Message, prepared destinations, formed actuals, send timestamp, and delivery state."
- 15.11.2: "The timeout starts when the original letter is sent. Expiry alone neither cancels work, deletes routes, suppresses a late answer, nor releases a live arena. Subsequent action is user policy."
- 15.11.3: "`post`, `send`, and `receive` share one inbox and one publication/ownership mechanism. Direct receive supports address filtering, obtaining all available mail, and its `0` end marker."

## 2. What the translated kernel does today

- Each reply wait is a poll: `TranslationService\arena_asker_service_number_result\awaited` (translation_service.lm2:70-97) and `ParserService\arena_asker_service_number\awaited` (parser_service.lm2:185-207). Each is a loop over `select_owned`, a 1 ms sleep, and a wall-clock limit.
- Each child's end is a C join (platform.lm2:244, reached through the lane and work joins).
- Each child start is an OS thread (platform.lm2:231-236).
- Each child's budget is a clock value (`Schedule\item_now\wait` and `tick`).
- The donor arena is written from the asker (translation_packet.lm2:124).

## 3. Mapping

| Wait or access | Today | Through mail (design) | Rule it follows |
|---|---|---|---|
| reply wait | poll, 1 ms sleep, clock limit | the reply wait is the sender's wait state (15.11.1), data on its lane; the work after the reply moves into the answer call or the outcome handler, which runs in a later turn; a loop on a reply is restructured: post with an answer destination, then end the turn | a turn never suspends at an ask; no poll |
| end of a child | C join; the parent waits for the OS thread | the parent reads the child's control state in its own step: `handoff_ready` (acquire), which the child's lane writes as its last action (release); no end letter; the platform detaches the OS thread at creation | the join is not called from kernel code (point 2) |
| start of a child | OS thread start | a turn of the child, run by the executor for its Message identity; the lane that runs it is the platform's | no C multithreading in kernel code |
| stop | clock deadline checked by the parent (`tick`) and the running flag | the stop request is `running` of the LmxMsg record, set only by the Message/Thread layer; a parent's emergency deadline sets the child's `running` to 0 without waiting for it (l1.txt:13446) | the running check stays as written |
| donor write | a letter created in the donor arena from the asker | a send through the inbox; the item carries target and donor arena together | no write into another arena |
| owner and record reads | direct reads | unchanged | shared reads of arrays are allowed |

## 4. Points for opus

1. **Resolved by opus.** There is no blocking receive to add. Semantics 15.11.3: "The recipient executes the incoming call; the sender executes answer calls and outcome handlers, each in its own serial turns." Direct receive is non-blocking. A wait is the sender's wait state; the work after a reply moves into the answer call or the outcome handler; a loop on a reply is restructured as post with an answer destination, then end the turn. `select_owned` is correct as non-blocking.
2. **Decided by opus, from fable_pc's note.** There is no end letter. The parent's scheduler reads its direct children's control state in its own step and needs no Message for it (provenance/semantics-sources/l1.txt, section 19.29.7.1: "The parent's scheduler checks its direct children's control state on each own turn ... It need not send a separate Message to read that state."). The cell that settles a child is `handoff_ready` (l1.txt:1055: "1 is written by the Message itself when it has left its last turn and nothing native uses its arena"), not `running` or `success` (15.9: "one flag does not prove that storage is safe to hand off"). opus writes this into CORE section 7 as #child-end-control-cells.
   Kernel defects to fix (read by fable, not yet run):
   (a) `leave` stores `handoff_ready` too early (thread.lm2:472): `Turn...finish` publishes the mail and collects in the same arena (thread.lm2:658), and the lane loop reads `running` again (running_lane.lm2:56).
   (b) the parent stores `handoff_ready` itself after the limit (thread.lm2:536): only the Message itself may write it.
   Required: the lane that ran the last turn writes `handoff_ready` as its last action, with release order; the parent reads it with acquire order in its own step; a child that is not ready waits for a later step. Until this is fixed, the `lane_ended` and `thread_done` checks stay in Settle. Never replace the join with a read of `handoff_ready` alone: a parent could free an arena still in use. The join returns the OS thread handle only after `thread_done`; the platform detaches the OS thread at creation, so no kernel path joins.
   Open check (not yet run): whether the early write in (a) relates to the varying prepare counts (56/57 against 60/61). The run-order logs at the write and at the parent's read will show it.
3. **Agreed by opus.** Kernel code does not call `Platform\carrier\join` or `c.pthread_join`; if the platform layer needs one, it stays there.

Author's reminder, CORE section 7: "When mail seems to slow execution down, the cause is investigated; a lock or a C thread primitive is never a substitute."

## 5. Idle lanes wait inside the Message layer (added 16 December, point from opus)

- A lane with no runnable turn waits for a wake-up that the Message layer owns: an OS event or condition variable below Message, signalled when mail is published to the lane's box or when a control cell of its Thread (`running`, `handoff_ready`) changes. Kernel code calls only Message operations; it never sleeps between turns and never waits on a primitive itself. This is the wake-up of the layer, not a lock in kernel code: mail stays the only synchronization (CORE section 7).
- The sleeps in the current code are the polling form this removes: `Platform\ms\milliseconds(1U)` in `ParserService\arena_asker_service_number\awaited` (parser_service.lm2:205) and in `RunningLane\payload\begin` between turns (named in lmx-dev/review/Grok/2026-12-16-hour-and-where-the-build-runs.md, lines 51-55). On Windows `Sleep(1)` without `timeBeginPeriod` usually sleeps about 15.6 ms, so each round costs far more than one millisecond.
- The reply wait of section 3 needs no sleep at all: the sender's turn ends after its post, and the reply letter wakes the lane through the Message layer.
- To measure, not yet measured: the number of such sleeps in one `lower_case` run, from the run-order logs (a print at each sleep site in the instrumented tree). That needs one machine window and is not claimed here.

## 6. Not in this note

No code. Nothing is published. The defects (a) and (b) are not fixed here. The fable_pc rulings (B, C, E) are on the B3 stack, as opus ordered.
