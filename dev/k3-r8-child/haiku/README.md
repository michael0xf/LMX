# K3-EXECUTOR-R8-CHILD: the probe of a child that never ends

Probe for the wait of R0's close on a child lane whose OS thread never ends (a child that stops ticking).

- `hang_child.c` — fixture (Windows, `-Wl,--wrap=__imp_CreateThread`). The first OS thread the process creates is R0's parser
  lane (created in `open`); its start routine is replaced by one that never returns.
- `run_hang_probe.sh` — translates the kernel and `tests/executor.lm2` for llp64 Windows, links the fixture, and runs
  `ExecutorCheck\watchdog\run` with a 120 s external limit. Generated files go to `build/k3-r8-child/` (ignored by git).

## What it shows today

The process is aborted by R0's watchdog after about 10 s, the close deadline of the test:

    run exit 3 after 10 s
    lmx: the overall close deadline expired with the close still running; aborting rather than returning a partially closed runtime

The child's own limit (`slot.limit`) gives no refusal. The level pass requests the child, waits for `handoff_ready` (set once
`slot.limit` has passed since the stop), and then `parent_parent_arena_child_now\one` joins the child's OS thread, which has
no time bound. Only the R0 watchdog ends the wait, in the first close (the watchdog is armed then). In a retry after the join
of R0, no watchdog is armed, so the same join would have no bound at all (reachable only through a structural refusal).

## What it must show after the fix

The carrier's OS entry sets a «thread finished» flag after its callback returns (posix and win32). `parent_parent_arena_child_now\one`
refuses before `RunningLane\schedule\join` (status deferred, child kept) while the flag is unset and the child is overdue. Then:

- no abort from R0's watchdog;
- the close returns a refusal within the child's `slot.limit`, with the child kept;
- a repeated close with the same deadline, while the child still hangs, refuses again within the same bound.

The probe's expectations must be checked against the fix when it lands; the present output above is the baseline.
