# Repairs 3 to 5 (H chain): part of this chain, written after repairs 2 and 6 (Opus, 17 December)

Base: 3c8b59780 (repair 1b). Rules: fable_pc letters FABLE-HANDOFF-RULES-1217 and -2-1217; the rule sentences are docs/spec/CORE.md#child-end-control-cells (lines 701-722) and html §15.5.1.

Repairs 2 and 6 are written and uncommitted (orphan.lm2 maintain and reclaim, settle.lm2 closing_children, executor test exits 256-262); their fail-before and pass-after runs are pending the S67 window.

## Repair 3: the stopped turn gives back once (thread.lm2 lines 728-730)
- Remove `retire` and `relinquish` from the stopped path. The stopped turn settles its own level and answers `stopped`; the manager (manager.lm2 about 168) or the lane (running_lane.lm2 69-70) gives back, once, as its last act.
- Test without a race: request the stop of an inline child; `Thread\item_ticks_now\step` on it answers `stopped`, `handoff_ready` 0, entry `stepped`; one manager round: `handoff_ready` 1, entry `retired`.
- Static check (later): who may call `relinquish`: manager step, lane start, lane end, give_back, executor close.

## Repair 4: a child whose lane has ended is taken over (one method, called from two places)
- Method for one child: entry `lane`, lane ended, not ready: `RunningLane\schedule\join`, then entry `stepped`. Answers deferred while the packet is not done; leave the entry `lane` and retry later. The parent writes the entry (its own data), not the cell.
- Call it from `Settle children` (settle.lm2) before the skip test, and from the executor stage `retired` before `give_back`. The stub R0 has no parent, so `children` never reaches it.
- Executor, R0 on its own lane: stage `stop` returns 1 while `Thread\item_to_int\lane_ended(thread) = 0` (the watchdog stays armed; the next attempt goes on). Replace `retire` + `relinquish` in `retired` by `give_back(thread)`.
- Test: a child on its own lane with limit 20 and a body that goes on; after the lane ended, one parent step makes the entry `stepped`; the close ends. (RunningManager would start a new lane with the same overdue schedule: renew the wait first.)

## Repair 5: a moved child keeps its state (service.lm2 line 225, orphan.lm2 adopt)
- The new entry carries the previous state, read before `parent_child\remove` (which deletes the old row). `retired` too. Without a former parent: `lane` if the schedule holds a lane, else `stepped`.
- `adopt` (orphan.lm2:91 `Schedule\item_now\wait`): skip when the carried state is `lane` (the living lane ticks that schedule on its own thread).
- Carry the facts of the old row too: `ended`, `body`, `success`, `overdue`.
- Test: `RunningWork\arena_entry_argument\prepare` without `launch` gives a lane not yet ended. Put it into the schedule with `member(child Service\member\lane)`, adopt the child, step the owner past the limit: entry `lane`, `handoff_ready` 0, owner still holds the child; `launch` the lane and wait for `ended`: `handoff_ready` 1, written by the lane; a later owner step reclaims the child.

## Status: no code for 3 to 5 is in any commit yet; each repair is written with its race-free test (fable_pc cleared them).
