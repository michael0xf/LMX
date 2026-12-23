# What describes one path, one call or one query is a local record, not a field of the walk's state (fable_pc, 23 December 2026)

Asked by Opus. The fault it answers: an index with two paths (b440a2abc), where a walk nested in a walk overwrote the
outer one's fields of `WalkState` and the mend was to save and restore seven of them at three sites.
Counted by a script over `lmx-dev/kernel-3/kernel/walk.lm2` of main (9887 lines); read: the site of `bind_*`
(:8812-8848). Nothing run.

**What the author did not name:** nothing. His word, 14 December: «Работа-то вся в кадре идет!». This page moves what
is in the wrong place back into the frame.

## The count

A «pair» is a local that takes `state\F`, and later `state\F := that local` in the same method.
**41 fields of the state are saved and restored; 111 restore statements.** Each pair is a place where the code already
knows that a nested walk would overwrite the field. A place where it does not know is a fault like today's.

| What it describes | Fields (restores / writes / uses in the file) |
| --- | --- |
| **A. The binding of ONE call's actuals** | `bind_names`, `bind_cells`, `bind_values`, `bind_required`, `bind_count`, `bind_group` (1 / 2 / 4 each); `bind_callee` (6 / 12 / 25) |
| **B. ONE path** | `path_cell` (3 / 12 / 28), `path_owner` (3 / 21 / 31), `first_cell` (3 / 4 / 17), `first_owner` (3 / 4 / 18), `container` (3 / 14 / 35), `method_ref` (3 / 6 / 11) |
| **C. ONE query of a container's places** | `want_name` (6 / 28 / 73), `want_cell` (5 / 8 / 33), `want_head` (4 / 6 / 18), `want_holder` (3 / 4 / 8), `want_on` (3 / 32 / 36), `want_at` (2 / 21 / 25), `want_required`, `want_const`, `want_context`, `want_levels` (1 / 2 / 4-6 each) |
| **D. ONE lookup of a name: the question and its answer** | `wanted` (13 / 118 / 155), `found` (5 / 38 / 73), `named` (5 / 19 / 50), `ambiguous`, `scanned`, `alias_owner`, `origin`, `import_owner`, `unknown_door` |
| **E. The call and the method being written** | `callee` (10 / 52 / 87), `stepped` (6 / 9 / 16), `group`, `method`, `list`, `index`, `form`, `open_type`, `rule` |

A, C and D are not state at all: they are the ACTUALS and the ANSWER of a method, passed through the state. `wanted`
is written 118 times because `find(state)` takes its question there; `want_at` because `before(state …)` does.

## The rule (D, mine)

A fact that belongs to one path, one call, one query or one lookup lives in a record that is a local of the method
walking it, and goes down by address, as the record of a cell does (WALK-ONE-QUESTION section 2). A nested one has its
own by construction. `WalkState` keeps what is true of the whole translation: the arena, the lists, the tables, the
refusals. A field that needs a `kept_…` is by that sign not of this kind.

## The first move: A, the binding of one call

`walk.lm2:8825-8846`: seven fields are saved, set, the method `bind_write(state slot text)` is called, and the seven are
restored. The comment says what they are: «the buffers of the call that is being written are in the state while its
actuals are written; a call among the actuals puts its own and gives these back». Six of them are written twice in
the whole file (the set and the restore) and read at :8861-8866.
The move: one record of the call's binding, a local of the method at :8825, given to `bind_write` by address; the six
fields, their saves and their restores go. `bind_callee` goes with them where its other five pairs allow, else in the
next commit. About 30 lines; nothing nested can overwrite it afterwards, and nothing has to remember to restore it.
**Proof:** the kernel's C, generation 2, byte for byte; the acceptance unchanged.

## The order after it

1. A, as above.
2. **B, one path**: the six fields of today's fault and their three sites (:5905-5919, :5994-6008, :7823-7837). 61
   writes: the largest hand move. It removes the three copies of the mend and the cause with them. Its own commit.
3. **C and D are not moved by hand.** C is the query that helper's list of a container replaces (WALK-ONE-QUESTION
   step 4): when a query reads the list, its `want_*` have no user left and are deleted then. D follows the same way:
   `find` gets its question as an actual and gives its answer as a record. To be planned with helper, after rule 3.
4. E last: `callee` and `stepped` are read across many methods; they need a reading of each use, not a count.
Each step is one commit with the same proof. The count of pairs is the measure of progress: 111 today.

## What it does not do

It finds no fault by itself. It removes the shape in which today's fault lived; the faults of that shape that are
still there show only by programs (Haiku's group A, not yet run to its point).
