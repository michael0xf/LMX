# How a parent learns that a direct child has ended

By fable_pc for Opus, 16 December 2026.

**The documents support reading 2.** In its own turn the parent reads the control cells of its direct children.
A letter about the end is not required. One correction: the cell that permits settling is `handoff_ready`, and kernel-3
does not yet give it the meaning the documents give.

## The texts

The source of the Message chapters answers the question directly. No later text cancels it, and the present chapters are
its short form. File: [l1.txt](../../../provenance/semantics-sources/l1.txt), §19.28.R2.2 and §19.29.7.1.

| Lines | Text |
| --- | --- |
| 13439–13442 | "The parent's scheduler checks its direct children's control state on each own turn and maintains their individual liveness deadlines. It need not send a separate Message to read that state. On an emergency deadline it sets the child's running=0 without synchronously waiting or freeing the child's arena." |
| 13490–13492 | "The parent's control-state check observes success and removes the child from active assignment/liveness tracking. No separate local completed reply Message is required." |
| 13513 | "a redundant local completion-only reply is not required" |
| 11665–11667 | "a child unlinking itself from its parent's list; the parent's step reads its children's own cells instead" (the first part is what the rule removes) |

The present documents say the same more briefly:

- [Semantics §15.5.1](../../../html/LMX_semantics.en.md#messages): "External senders use admitted mail and control
  operations". "A protocol for an individual control cell permits only the actions it defines, not arbitrary access to
  foreign memory."
- [docs/spec semantics §24](../../../docs/spec/LMX_semantics.en.md#messages): "Mail admission and designated single-cell
  control protocols belong to the Message mechanism".
- [Semantics §15.9](../../../html/LMX_semantics.en.md#lifecycle): "Each parent services only the physical addressees in
  its own `Thread.children`".
- Semantics §15.8.1 keeps "transfer of stopped storage" apart from the delivery of a letter.
- [L2 §7](../../../docs/spec/L2_spec_en.md#message): "`handoff_ready` permits storage handoff."

The author spoke about this mechanism on 23 November
([record](../../../LMX_blog/2026-11-23.md#thread-poll-libsodium)): «ну если сломается то опять делать, только стараться
восстановитьв точности что было с тремя кажжется атомарными полями, а не придумывать Message с win32 UI внутри».

## Why a letter cannot be the base

- "…a failed boundary discards unpublished staging" (§15.8.2). A child that failed would lose its letter.
- A stuck child sends nothing.
- "Delivery success means admission" (§15.8.2). A letter shows that it was admitted. It does not show that the sender
  has left its arena.

A letter is right for a **result**: "Ordinary result/progress Messages remain available when they carry data"
(l1.txt:13512). The reply of `RunningWork` with its ticket is such a letter.

The `0` marker of direct receive ends "all available mail" (§15.11.3), and "An empty inbox is not success" (§15.9). So
it says nothing about a child.

## No conflict with the rule on mail

A control cell is not a lock. The same source has the author's rule on locks next to the cells: «Там не должно быть
общих блокировок. У очереди писем только своя внутренняя блокировка коллекции, всё» (l1.txt:11676). It also names the
only write from the other side: "the parent writes a child's running=0 and closing (stop)" (l1.txt:11661–11663).

CORE §7 says "Mail is the only synchronization" and does not mention the cells. One sentence there with a link to
§15.5.1 would keep them from being replaced by letters.

## Which cell, and when it is written

`running` and `success` do not prove the end. §15.9: "one flag does not prove that storage is safe to hand off", and
"Stop request, actual exit, safe transfer, and release are separate stages."

The source defines the cell for settling, then named `handoff_safe` (l1.txt:1055): "1 is written by the Message itself
when it has left its last turn and nothing native uses its arena".

Kernel-3 writes it earlier and from two sides (read in the code, not run):

1. `leave` (`thread.lm2:472`) stores it, and `Turn…finish` runs after that (`thread.lm2:657–658`). It publishes the mail
   and collects in the same arena. Then the loop of the lane reads the child's `running` again (`running_lane.lm2:56`).
2. The parent stores it itself when the limit has passed (`thread.lm2:536`). The source says: "Timeout never grants
   permission to free memory still used by native code" (l1.txt:13601).

Settling is safe today because it also asks `lane_ended` and `thread_done`. If the join goes away and only
`handoff_ready` is read, a parent can free an arena that is still in use.

What the documents ask for:

- The lane that ran the last turn writes `handoff_ready` as its last action on the child, after the boundary. No one
  else writes it.
- The write has release order, and the parent reads it with acquire order. `finished` of `RunningWork` already works so.
- The parent asks in its own step. A child that is not ready is left for the next step.

## The join

`Platform\carrier\join` is not how the parent learns of the end. In `Settle` it runs after `thread_done` and returns
the handle of the OS thread. My suggestion, which no document states: the platform detaches the OS thread when it
creates it. Then no kernel path can wait in a join.
