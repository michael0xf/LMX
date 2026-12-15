# Linux runtime contract probe

This is a small C **consumer of the generated LMX runtime APIs**. It checks the
new Linux clock, watchdog and manager thread handle implementation after a
runtime generation has produced its L1 modules and C headers. It contains no
replacement implementation and makes no changes to the frontend or runtime.

The probe is prepared for a subsequent generated closure. Its presence in the
repository is not a claim that it has been compiled or run. A successful run
produces `receipt.json` with `result: PASS`, the exact commands, input hashes,
compiler version log and execution logs.

## What it consumes

Pass the stage, native `l1trans` and `l2_libc.o` from **one matching generation**.
The runner requires these generated body modules under `STAGE/src/l2src`:

| Generated module | API under test |
| --- | --- |
| `lmx_platform.lm1` | Selected Linux OS implementation used by the portable wrappers |
| `lmx_clock.lm1` | Monotonic millisecond reading and elapsed reading |
| `lmx_process_deadline.lm1` | Arm, signal/disarm, join and release of the watchdog |
| `lmx_manager_running_lane.lm1` | Native worker start, running observation, join and thread identity |

`STAGE/headers` must already contain the matching generated headers and their
dependencies. The public includes are `l2src/lmx_clock.lm1.h`,
`l2src/lmx_process_deadline.lm1.h` and `l2src/lmx_manager_running.lm1.h`.

`api.lm1` is only an aggregate of these real generated modules. The supplied
backend emits `api.c`; the selected C compiler builds that file and the separate
`smoke.c` consumer, then links the generation's real `l2_libc.o`. There is no
translation of L2, regeneration of headers, saved C implementation, old POSIX
body fallback or silent repair of missing generated inputs.

Here `predef: "... .lm1"` includes the **body implementation**, not just its
prototypes. In the current L1 backend, `l1_emit_l1_body` processes `predef` first;
both `predef` and `import` use `l1_emit_import`/`l1_emit_imported`. A body `.lm1`
continues through `l1_emit_implicit_l1`, which emits its definitions. Only a
header `.h.lm1` takes the generated C `#include` branch. `import` instead places
the imported content at its written position. This is also why
`decl_driver_carrier` predefs runtime body modules, then imports `l2_driver.lm1`
after the globals the driver needs. Adding a second `import` for each body is
unnecessary; the backend tracks already imported units.

The ordinary `driver.o` has a host test `main` and requires the generated
application entry/builder hooks. This probe therefore uses the component
aggregate, without inventing application hooks just to satisfy that link.
It does **not** claim to test the complete driver, graph, scheduler or frontend.

## Commands

Run these from the repository root after generation has completed. Paths are
examples to replace with the actual recorded closure; the output directory must
be new. `--cc` names one executable, including a path containing spaces; it is
not a shell command or a list of flags. If omitted, selection is `LM_CC`, `CC`,
then `gcc`.

```sh
LMX_STAGE=/absolute/path/to/completed-stage
LMX_BACKEND=/absolute/path/to/generation/frontend/l1trans.exe
LMX_LIBC=/absolute/path/to/generation/frontend/l2_libc.o
LMX_OUT=/absolute/path/to/new-runtime-contract-output

python3 dev/linux_bootstrap/runtime_contract/run.py \
  --stage "$LMX_STAGE" \
  --backend "$LMX_BACKEND" \
  --libc-object "$LMX_LIBC" \
  --output "$LMX_OUT" \
  --check-inputs

python3 dev/linux_bootstrap/runtime_contract/run.py \
  --stage "$LMX_STAGE" \
  --backend "$LMX_BACKEND" \
  --libc-object "$LMX_LIBC" \
  --output "$LMX_OUT" \
  --cc gcc
```

The first command only checks presence, executable permission and readable
hashes. It runs **no subprocess**, does not create the output directory and does
not establish that the selected components share an ABI. Use the generation's
own receipt for that relationship.

To examine memory lifetime in the generated component, use one separate run
with compiler sanitizers and another new output directory:

```sh
python3 dev/linux_bootstrap/runtime_contract/run.py \
  --stage "$LMX_STAGE" \
  --backend "$LMX_BACKEND" \
  --libc-object "$LMX_LIBC" \
  --output /absolute/path/to/new-runtime-contract-asan-output \
  --cc gcc \
  --sanitizers address,undefined
```

This recompiles the **actual generated component** and the consumer with
AddressSanitizer/UndefinedBehaviorSanitizer. It does not pretend that a separate
copy of the implementation proves the generated code. The generation's
`l2_libc.o` is reused unchanged; that object is not newly instrumented by this
runner. Sanitizer availability is a property of the selected C toolchain.
There is no fallback if the requested instrumentation cannot be linked or run.

The fixed C flags include C99, `_POSIX_C_SOURCE=200809L`, `_DEFAULT_SOURCE`,
`-pthread`, `-fstrict-aliasing`, `-Wall`, `-Wextra` and the project's four error
checks for implicit functions, implicit `int`, incompatible pointer types and
discarded qualifiers. The normal mode uses `-O2`; instrumentation uses `-O1 -g`
and frame pointers. The receipt records the actual argument vectors.

## Checks and observations

| Check | Action and expected result |
| --- | --- |
| Steady clock | Seventeen LMX readings across sixteen one-millisecond pauses never decrease and show positive progress. `clock_since` does not lose the already observed elapsed interval. |
| Immediate disarm race | Thirty-two watchdogs have a deadline 30 seconds ahead and are disarmed immediately. A signal before the wait must remain remembered. |
| Disarm after allowing a wait | Another thirty-two rounds allow a two-millisecond pause before disarm. This gives the callback an opportunity to block before the completion signal. |
| Owned storage after join | Every disarm returns with both opaque slots, the wait and `armed` cleared. The caller reuses the same record only after that return. A second disarm of the cleared record succeeds. |
| Prompt join | The runner records the maximum disarm duration; any individual disarm taking two seconds fails. This is a generous hang check, not a performance benchmark. |
| One worker | A callback enters once and waits on a **test-owned** condition. While it is deliberately blocked, the generated `thread_running` API must report running. |
| Safe worker release | The test releases the callback, calls the generated join API once, then observes callback completion and a different worker thread ID. It never uses or joins the freed opaque handle afterward. |
| Real fatal expiry | In a separate process, an already expired nonzero deadline must end with `SIGABRT` and the watchdog's own diagnostic. Normal return, a different signal or timeout fails. Core dumps are disabled for this child. |

No test guesses that a fast worker must still be running immediately after
creation: the worker handshake establishes that observation. The delayed
watchdog cases do not claim that a scheduler must have entered a particular
internal instruction within two milliseconds. Immediate and delayed cases
exercise the lifecycle; the mutex/flag protocol is also subject to source
review. Sanitizers can detect memory errors on the interleavings actually run;
a passing finite run is not a proof covering every possible interleaving.

The regular process has a 15-second outer limit. The intentional expiry child
has a five-second outer limit. On timeout the runner kills its own process
group, records the timeout and fails; it does not leave a watchdog or compiler
child running. It does not stop unrelated processes.

## Existing witnesses retained

The current `selfbuild/tests/cdoor/clock_machine.lm2` already checks modular
deadline arithmetic, the half-range boundary and clock width relationships.
`selfbuild/tests/cdoor/deadline_machine.lm2` already checks invalid arm inputs,
cleared state, a one-minute bound and the exact finite cap `4294967294`.
Both are existing `runs ... 7 nf` rows of `selfbuild/tests/smoke.tsv`; use the
ordinary suite route with the matching frontend/runtime when it is available.
The C probe does not duplicate those arithmetic and cap assertions.

`selfbuild/tests/native_closure_values.lm2` contains the existing running-manager
integration witness: a real child/worker, its thread identity, a watchdog around
the operation, end/close and a cleared schedule lane. It also exercises broader
arena/graph and ownership behavior. Its syntax belongs to an earlier test
generation, so use it only with a compatible producer or as part of the normal
test migration. This small probe does not substitute a fake child/graph model
for that integration test and does not call a bare thread handle a scheduler
lane.

The normal recipe must still translate `lmx_clock`, `lmx_process_deadline` and
`lmx_schedule` through `--graph`. The component runner consumes their outputs
and records the generated-file markers; it is not evidence that those outputs
were produced by a particular frontend route. A separately identified initial
bootstrap hop and a completed ordinary generation remain different claims.

## Evidence

The output directory contains the aggregate, backend-generated C, object files,
executable, separate stdout/stderr logs for every command and `receipt.json`.
The receipt hashes the generated L1/header namespaces as an input **superset**,
the selected backend/libc and the harness sources. Header-open traces in the
compile logs show the C headers actually opened. It records hashes again at the
end and fails if an input changed during the check.

A normal completed run ends with:

```text
CLOCK steady samples=17 elapsed_ms=...
DEADLINE disarmed rounds=64 immediate=32 delayed=32 max_join_ms=...
WORKER joined callbacks=1 running_observed=1 completion_observed=1
RUNTIME_CONTRACT_PASS
```

The separate expiry log contains the runtime diagnostic, and its recorded exit
is `-6` on Linux (`SIGABRT`). A runner success also requires no AddressSanitizer
or UndefinedBehaviorSanitizer error report in either execution log.
