# K3-EXECUTOR-R8-CHILD: the probe of a child that never ends

Probe for the wait of R0's close on a child lane whose OS thread never ends (a child that stops ticking).

- `hang_child.c` — fixture (Windows, `-Wl,--wrap=__imp_CreateThread`). The first OS thread the process creates is R0's parser
  lane (created in `open`); its start routine is replaced by one that never returns.
- `run_hang_probe.sh` — translates the kernel and `tests/executor.lm2` for llp64 Windows, links the fixture, and runs
  `ExecutorCheck\watchdog\run` with a 120 s external limit. Generated files go to `build/k3-r8-child/` (ignored by git).

## What it shows today (case iii, the probe as committed)

The child's own limit is 100 s (`turn_limit` of the watchdog test), longer than the close deadline of 10 s. The process is aborted by
R0's watchdog after about 10 s, the close deadline of the test. This abort is CORRECT by the rules: the child's limit has not passed
when the deadline does, so no child refusal can come first, and R0's absolute deadline bounds the whole close.

    run exit 3 after 10 s
    lmx: the overall close deadline expired with the close still running; aborting rather than returning a partially closed runtime

## The rules this probe checks

- The executor watches only R0. R0's absolute deadline, set at the first arm, bounds the whole close across all retries.
- A child's wait is bounded by the child's own limit (`slot.limit`, measured from the child's stop). `Settle` `one_level` checks it on
  every pass of its loop and gives `overdue` once the child's lane has not ended and the limit has passed.
- A stage that refuses after the arm (overdue, or any other status) leaves the watchdog ARMED (state `refused_armed`) with the same
  deadline. The next close resumes the remaining stages without re-arming. The disarm happens only after the stages complete.

## Cases to run after the fix

- (i) `run_overdue_probe.sh finish`: the lane ends at 3 s, the child limit is 1 s, the deadline 10 s. Expected: close refusals with
  `overdue` from about 1 s, then a retry completes; exit 0; the output lists the refusals, then "close completed after an overdue refusal".
- (ii) `run_overdue_probe.sh hang`: the lane never ends. Expected: refusals with `overdue` from about 1 s, retries every 100 ms, then the
  R0 watchdog aborts at the 10 s deadline (exit 3). Closing R0 by timeout is the exit task.
- (iii) `run_hang_probe.sh`: the committed probe (child limit 100 s > deadline 10 s). Expected: the abort at 10 s, as above.

The probes are run on Windows GCC llp64 with `-Wl,--wrap=__imp_CreateThread`. The WSL acceptance and the final SHA are M's (Opus).
