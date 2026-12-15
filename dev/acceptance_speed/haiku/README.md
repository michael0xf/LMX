# Step 5 of the acceptance-speed project: compile flags and sanitizers

## Compare two acceptance runs

Run `.venv/lmx-dev/bin/python -B dev/acceptance_speed/haiku/compare_reports.py BASE NEW` with two report files or run directories. The elapsed time spans the whole checker run, including shared batch analysis and translation. Per-case translation, compilation and execution seconds are summed separately. Those sums can overlap with multiple workers.

For changes that must preserve generated output, such as switching the batch from one translator process to several, add `--same-outputs`. Each case must then have matching SHA-256 values for both the generated C and its closure manifest. For optimizations that intentionally change C, compare the verdicts, exit codes, case order, target and sanitizer coverage. A stale or cancelled run cannot establish equivalence.

## Measure compiler flags and sanitizers

Haiku, 10 December 2026, for the step 5 measurement in [PROJECT.md](../../../design/acceptance-speed/PROJECT.md)
(flags: `-O0` and `-O1`; ASan with UBSan, ASan only, none).

`measure_step5.py` takes the translated C of cases from one checker run folder and measures:

- **compile** of each case's C, for the six combinations of `-O0`/`-O1` and `{ASan+UBSan, ASan only, none}`:
  wall time, user and system CPU time, peak RSS (`/usr/bin/time -v`), exit code, sizes of the C and the executable;
- **run** of each executable, for `binding_draft` and `expression_draft` only, under each of the six combinations,
  with the checker's environment and the expected exit code of the case. A wrong exit, a signal or a timeout is
  marked in the `verdict` column.

Cases: `base`, `binding_draft`, `expression_draft`, `lower` (the default). One measurement at a time, no parallel
work. The result is one CSV row per measurement.

## Where it runs

WSL Ubuntu only, after the baseline run has finished (it needs `/usr/bin/time` and a GCC with the ASan and UBSan
runtimes). Install the time tool once:

```
sudo apt install time
```

## Command

From the repository root in WSL (after `git pull --ff-only`), with the run folder of a checker run as the argument:

```
.venv/lmx-dev/bin/python -B dev/acceptance_speed/haiku/measure_step5.py build/kernel-draft/verification-YYYYMMDD-HHMMSS-XXXXXXXXXXXX
```

Options:

- `--cases base,lower` — a subset of the four cases;
- `--cc gcc` — the compiler (default `gcc`);
- `--timeout 3600` — seconds per run of one executable;
- `--min-free-mb 4096` — the script stops, without killing anything, before a measurement when `MemAvailable` is
  below this;
- `--out DIR` — the output folder (default `RUN/step5`); a `step5.csv` already there is refused, not appended to;
- `--dry-run` — prints the plan and checks that each `translated.c` is the one the checker verified; runs nothing.

## What it reads and writes

- Reads `RUN/report.json` and `RUN/<case>/translated.c`. The C is used only if its SHA-256 equals the one the
  checker recorded (`artifacts.c.sha256`), so a changed copy is refused.
- The run environment is the checker's: `LMX_KERNEL_TEST_CASE`, `LMX_KERNEL_TEST_MODULES` (the checker's own
  `draft_modules()` on this checkout) and `LMX_KERNEL_TEST_ROOT`, which is **this checkout's root**, not the Windows
  path stored in the report. The sanitizer options are the checker's (`detect_leaks` for its leak-checked cases,
  `allocator_may_return_null` for its refused-allocation cases, `halt_on_error` for UBSan).
- Writes everything to `RUN/step5/`: `step5.csv`, and per measurement a folder `RUN/step5/<case>/<O0|O1>-<sanitizers>/`
  with `compile.log`, `time-compile.txt`, the executable, and for the runs `run.out`, `run.err`, `time-run.txt`.
  Nothing is written under `dev/`.

## CSV columns

`run, case, phase (compile|run), optimisation, sanitizers, started_utc, wall_s, user_s, sys_s, max_rss_kb,
exit_code, signal, expected_exit, verdict, timed_out, c_bytes, exe_bytes, directory`.

`verdict`: `ok`, `compile-failed`, `not-run` (the compile of that combination produced no executable),
`wrong-exit` (run exit differs from `expected_exit`, or a signal), `timeout`.

## Tests

`test_measure_step5.py` checks the logic without a compiler (time parsing, the six combinations, the environment,
the C check, the verdicts):

```
.venv/lmx-dev/bin/python -B -m unittest discover -s dev/acceptance_speed/haiku -p 'test_measure_step5.py' -v
```

These tests and `--dry-run` were run on Windows; the measurements themselves run on WSL.
