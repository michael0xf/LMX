# A waiting actor looks again once in its period, 100 ms by default (mac, 28 December 2026)

Order: the author's, by opus (first 10 ms, then 100 ms, then «это настройка каждого актора»). Over the frozen 231
(`dev/k3-work/opus/base231`, both patches and the table): `wait-period-over-231.patch`, or `python3 -I apply.py KERNELFOLDER`.

## What changes

- `ScheduleFields\period`, beside `limit`, 100 at the making of a schedule. No constant in the loops: each asks
  `Schedule\item_arena_now_to_uint\pause(schedule arena now)` - the period, shortened by the limit of the turn or by the time
  of an answer that the arena awaits.
- The loops that used it: the lane of a Thread (`running_lane.lm2`), the root after `sys.endturn` and while its turn is lent
  (`stub.lm2`), the executor's loop (`executor.lm2`, which now waits on the bell instead of sleeping and takes queued letters
  without a pause, as a lane does), the wait for the parser's reply, the standing Thread under the debugger (was 10 ms).
- A request to stop (`item_now_deadline\request`) rings the bell of the one stopped. A letter and a turn given back rang it
  already. A lent turn is asked by the lender itself or by what holds it, before its turn ends: nobody asleep waits for it.

## The first check: is a limit counted in steps

No limit of the kernel is: the turn limit, the limit of a child and of an orphan, the closing deadline, the parser's limit and
the time of an awaited answer compare the clock with a stamp.

## The mend: a Thread that has work waits not (fable_pc and opus, 28 December; `endturn-over-slice.patch` over 16ca8a830)

The period is for a Thread with nothing to do. After a turn ended by `sys.endturn()` - and after a letter's turn that stands
before the main algorithm (`arena\main_due`) - the next step follows at once, on the lane, at the root (`Stub\again\turn`,
called only after `sys.endturn()`) and in the executor's loop (`sys.endturn` now says so in `arena\turn_ended` on every road).
It sleeps, woken by the bell, while it awaits an answer (`Exchange\arena_waits_to_int\awaited`), has a door (a document rings
no bell: it waits up to a period), or its turn is lent.

Said plainly: a Thread that computes by `sys.endturn()` while it awaits an answer goes one turn a period until the answer comes;
one that only counts turns while it waits for something that is no awaited answer and no letter spins.

Turns a second at the root (10 000 turns): base231 643; with 16ca8a830 9 (100 turns); mended 395 654. 200 letters there and back
under the same load: base231, 16ca8a830 and the mend all about 5 s.

## What is not changed

- `settle.lm2:78` and `interpreter.lm2:13050` keep 1 ms: they wait at the end of a run for lanes to end, which ring no bell.
- A parent notices an ended child, and a limit of a child or an orphan, at its own next look: at most one period late. The child's
  own lane ends at its own limit on time (its wait is shortened).

## The setting

**A program cannot set an actor's limit today at all**: `sys.thread` takes the group alone, every made Thread has the limit
`(ulong) -1`, the root 3 600 000 ms. So the period can be set by no program yet, and the row «an actor with its own period»
waits for that form. No form was invented.

## Judges, on macOS (M1)

`measure.py BASE_FOLDER NEW_FOLDER` over the products of `tests/`; generations equal for base231 and for the change.

| | base231 | with the change |
| --- | ---: | ---: |
| context switches a second, idle, 1 made Thread | 1368 | 22 |
| context switches a second, idle, 10 made Threads | 8078 | 151 |
| 200 letters there and back (median of 5) | 2.647 s | 2.685 s |
| from the last statement to the end of the process, one child (median of 15; most) | 6.6 ms; 7.8 | 7.3 ms; 10.3 |

The switches include the wakes by the bell; counted by `top` over 8 s.

The rows of threads, letters, `endturn`, limits and timeouts of the table of 231 (601): 598 PASS; `pair`, `parser_random`,
`parser_set` fail the same way on clean 231 (exits 1, 5, 7).
