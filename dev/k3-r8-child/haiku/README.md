# K3-EXECUTOR-R8-CHILD and K3-ITEM3-NATIVE: the probes of a child that does not end, and of the native door

## The rule the probes check

- The executor watches only R0. R0's absolute deadline, set at the first arm, bounds the whole close across all retries.
- A child sets its own time for its parent: a wait on a child is bounded by the child's own limit (`slot.limit`, counted from the
  child's stop). The level pass checks it on every pass of its loop and gives `overdue` once the child's lane has not ended and its
  limit has passed. The close returns `overdue` as itself; the watchdog stays armed (state `refused_armed`), and the next close
  resumes the remaining stages without re-arming.
- A child with an unbounded limit is never overdue. The parser service lane is created with the limit `(ulong)-1`
  (`parser_service.lm2`, `arena_thread start`): it is long-lived by design, so its wait is bounded only by R0's absolute deadline,
  and the watchdog ends it. This is a legitimate choice of that child; the parser service is unchanged.

## The probes

- `overdue_child_probe.lm2`, runner `run_overdue_child_probe.sh finish|hang`: a child lane with a FINITE limit of 1000 (the child
  is started the way the parser service starts its lane, with the limit 1000 instead of `(ulong)-1`). The fixture
  `child_finish_second.c` (finish) or `child_hang_second.c` (hang) wraps the SECOND OS thread the process creates; the executor's
  own parser lane (the first thread) is left alone.
  - (i) finish: the child ends at about 3 s. Result (Windows GCC llp64): refusals with `overdue` from about 1 s, a retry after the
    child ends succeeds; exit 0 after 4 s.
  - (ii) hang: the child never ends. Result: refusals with `overdue` while the caller waits 100 ms between attempts, then the
    abort at R0's deadline; exit 3 after 10 s, message "the overall close deadline expired with the close still running".
- `run_hang_probe.sh` (case iii, committed earlier): the parser lane is replaced by a thread that never ends. Its child limit is
  unbounded, so it is never overdue. Result: the abort at R0's deadline, exit 3 after 10 s. This abort is CORRECT by the rule:
  the child sets no time of its own, and the deadline bounds the close.
- Earlier attempts, kept for the record: `overdue_probe.lm2` with `hang_child_finish.c` replaced the parser lane (unbounded
  limit), so it could not show an overdue refusal; it is superseded by `overdue_child_probe.lm2`.

## The native door and the carrier (probes a to d)

- (a) the door from a C caller with its own context: a carrier thread enters the packet through `lm_callback_run` with the
  packet's own context. `RunningCheck` (tests/running.lm2) runs it natively: the result 23 is read back, and the caller's Thread
  is current again after the join (PASS).
- (b) the entry runs with an empty TLS: `RunningCheck\argument\run` asserts that no Thread is current at the carrier entry (return
  99 on failure). PASS natively.
- (c) the join: a join gives the result; a repeated join gives 0 and leaves the result unchanged (`RunningCheck`, return 98). PASS.
- (d) the splice and release refusals: `CallbackCheck\splice_refusal` (the destination_source preflight refuses while the source's
  sync packet has not run; both chains keep their heads) and `CallbackCheck\release_refusal` (an armed packet keeps its context and
  returns the status). `CallbackCheck\check\run` prints "kernel callback: PASS". PASS natively.

## Build and run

The probes are run on Windows GCC llp64. Generated files go to `build/k3-r8-child/` (ignored by git). The WSL acceptance and the
final SHA are M's (Opus).
