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

## After `sys.endturn()` a short sleep, as in 230 (fable_pc and opus, 28 December; the author's words of 17 December)

«на endturn он засыпает но не на долго». After a turn ended by `sys.endturn()` - and after a letter's turn that stands before
the main algorithm (`arena\main_due`) - the Thread sleeps 1 ms at most, woken by the bell: on the lane, at the root
(`Stub\again\turn`) and in the executor's loop (`sys.endturn` says so in `arena\turn_ended` on every road). The period of
100 ms is only for a Thread with nothing due. So a program that works turn by turn goes as fast as in 230.

The step «at once» of 42a1338bd is withdrawn. Files: `apply.py`, then `short-sleep.py` (or `short-sleep-over-endturn.patch`
over a tree that has `apply.py`).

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
