# Windows check of the acceptance without a kernel build on Windows (haiku, 23 December 2026, for opus)

Order of opus (work_plan item 22, all declared platforms; Windows nearest; Android last): the C of a program is one text for
every platform, so each case of the table is translated in WSL as today, its C is built by the win32 TinyCC in WSL (as
tools/lmx_dev/win32_check.sh does), and only the small .exe runs on Windows, its exit code against the row. No installation on
Windows. A minute's limit on each .exe. The whole table once a day at most.

## The pipeline of one case

1. In WSL, as the Linux acceptance does: `prepare_case.sh <kernel-3> <case folder> <program .lm2> <entry>`, then the tree's
   translator (product 2 of the tree, the tool of the commit) writes the product folder: `lmx.c` and `lmx.lmx`.
   A refusal here is the answer of the translator (`refused:NN`), the same as on Linux; no .exe is made.
2. In WSL, the C of the product is built by the pinned win32 TinyCC, with the flags of win32_check.sh:
   `x86_64-win32-tcc -B rt -I include-tcc -I rt/include -I rt/include/winapi -L rt -L rt/lib -o <name>.exe lmx.c`.
   The result is one .exe of about 1.1 MB (msvcrt only, no installer).
3. The program text is copied beside the .exe as `<name>.exe.lmx` (the Linux rule `<binary>.lmx`, with the .exe in the name:
   the naming is to be confirmed in the trial; the earlier probe ran with both `<name>.lmx` and `<name>.exe.lmx` present).
4. The case's test files are copied beside the .exe (platform_file reads `test_file` beside itself).
5. On Windows, win32_run.ps1 runs the .exe once, with the case folder as its current directory, in a job, with a limit of 60 s
   (Wait-Job -Timeout 60; Stop-Job past the limit); the exit code is read with `$LASTEXITCODE` inside the job (reading it from
   the Process object gave an empty value in the trial). One line is appended to the results file.
6. The exit is compared with the row: `0` and numbers as they are; `refused:NN` rows produce no .exe; `abort` rows need the
   Windows code of an abort (msvcrt `abort()` exits with 3; to be confirmed by the trial on skip_read, whose Linux exit is 134).

## Time

- Translation in WSL: about 10 to 40 s a case (the load of the machine decides).
- win32 build: 1 to 2 s. Copy: under 1 s.
- Windows run: about 2 s (the program reads its 3.2 MB text at its start) plus about 1 s of job start.
- The whole table (401 cases): about 2 hours serially; with four translations at a time about 35 minutes, in one quiet window,
  once a day at most (the WSL part is a whole run: one at a time, free memory at least 1500 MiB).

## What cannot run so (predicted, to be checked by the ten cases)

- The `abort` rows: SIGABRT does not exist on Windows; the expected exit is the Windows abort code, not 134.
- Cases of the kernel that depend on POSIX (signals, fork and exec, Unix sockets, the pthread TLS of the Linux build): the win32
  branches are compiled, not proven by a run; a case that needs them shows as FAIL or TIMEOUT, not as a Windows fault by itself.
- Timers and deadlines (watchdog cases): the Windows time calls may differ; a hang is cut at the minute.
- File cases: the current directory and the path separators. The case folder is the current directory on Windows, as on Linux;
  the LMX paths are written with `/`, which Windows accepts in the Win32 calls.
- The .exe's own text must sit beside it under the expected name; a missing text is a MISSING-TEXT result, not a pass.

## Where the files go

- Generated outputs (the .exe, the text copies, the result file) belong in `build/` (generated build output), in a folder of the
  driver's own, e.g. `build/win32_driver/<day>/`; never in the agent folder. For the trial they go to the session scratch folder.
- The driver and its script are in the agent folder until opus decides where the driver lives in the tools.

## The trial of ten (ten_cases.tsv)

test_in_data (3), walk_random_s1_negative_control (1), skip_read (abort), watchdog_past (abort), thread (0), thread_methods (0),
mail (0), executor_mail (0), platform_file (0, with test_file beside), enter_probe (0).

The trial runs after the j151 run of opus is over; the tool of the trial is the product 2 of the j151 tree (if the j151 run gives
one), otherwise the j150 product, named in the results.

## For opus: the proposal for the whole

1. One script per case in WSL (win32_case.sh) and one per platform run on Windows (win32_run.ps1), called from one driver
   (run_table.sh) that walks the table and writes one TSV line per case: case, status (PASS, FAIL, TIMEOUT, REFUSED-AS-LINUX,
   BUILD-FAIL, MISSING-TEXT), exit, expected, seconds.
2. The daily run: in one quiet window, the WSL part one case at a time or four at a time, the Windows part after each
   translation; the results file goes to the lock-free log; a FAIL on a case that passes on Linux is a finding for the walk.
3. The results are compared with the Linux acceptance of the same day, row by row.
