# The case program with the refusals of the three scripts (helper, 26 December 2026)

Scope: `tools/lm3/case/prepare.lm2` (the case program) gives the words and the codes of the refusals of `tools/lmx_dev/prepare_case.sh`,
`packages.sh` and `case_closure.py` that its input (the protocol of `tools/lm3/README.md`, section "The case program, called directly") reaches.
The catalogue is `dev/k3-work/finder/REFUSALS-THREE-SCRIPTS-20261226.tsv` (33 rows, TSV lines 3 to 35). Nothing is committed or shared; the
three shell scripts, `tools/lmx_dev/*`, `tools/lm3/case/*`, `build/` and `build2/` are unchanged (sha256 of the three scripts as recorded in
`old-scripts.sha256`). The base of both copies is HEAD `f0d4428c8c`; HEAD is `3004ba8805` now, and `tools/lm3/case/prepare.lm2` and
`case.lm2` are the same at both commits (`git diff` empty), so the copies merge without conflict.

## Files in this folder

- `prepare.lm2` - the changed case program (copy of HEAD's file, with the refusals below).
- `case.lm2` - the module the program names (`Case`, `Files`, `Packages`, `Canon`). It must sit beside `prepare.lm2` for the build (the
  closure of the program's folder takes it). Changed copy of HEAD's file: the closure's refusals and the packages' words.
- `build_program.sh NAME` - builds the folder's program with the trial tool through `tools/lm3/build.sh` (product in
  `/tmp/helper-case-program/bin/NAME`, outside the repo).
- `run_protocol.sh NAME` - runs the product on the protocol for each fixture and for the new controls; compares stdout, stderr and code with
  the shell's recorded output (`fixtures/<name>/expected`). Its report: `/tmp/helper-case-program/prot/report.txt`.
- `judge_v2.sh`, `judge_rest.sh`, `judge_count.sh`, `judge_ls.sh` - the acceptance judge (`tools/lm3/case/judge_prepare.sh`, unchanged) run
  with the product as `LMX_PREPARE`, and its row counts.
- `probe_isdir.sh`, `probe_env.sh` - small probes (relative against absolute package folders; the tool's companion files).
- `fixtures/`, `build_fixtures.sh`, `run_fixtures.sh`, `cases.tsv`, `old-scripts.sha256` - from the earlier pass of this helper (45 fixtures:
  36 refusals, 9 successes; the shell's output recorded as `expected/`).
- Logs: `build-head-base.log` (HEAD copy, builds), `build-v1.log`, `build-v2.log`, `protocol-v1.log` (before the harness's working-directory
  fix), `protocol-v2.log`, `protocol-v2b.log` (final), `judge-v2.log` (interrupted at its room limit), `judge-rest.log` (the rest).

## Build

- Tool: `/tmp/k3-coder-fast-j221/generations/b/3/lmx` (kernel 221). It has no `COMMIT` beside it, so the sources are the export
  `LM3_SOURCES=/tmp/k3-tree-opus-j221` (`build_program.sh` sets it).
- Products: `head-base` (the copies as HEAD has them), `v1` (refusals of the packages, the file test, the duplicate test), `v2` (v1 plus the
  closure's folder and unreadable-file refusals). All three built: `tools/lm3/build.sh` exit 0, the tool exit 0, gcc -O1 exit 0.
- Kernel refusals met: none. Every form used compiled, including the forms new to this program: `c.fprintf(c.stderr ...)` with `%s`, `%d`
  (`(cast: (int) n)`) and `%.*s`; string literals as C-call arguments; `c.fopen(@path[0] "r")`, `c.fclose`, `wn :size_t c.fwrite(...)`
  compared with `!=`; `Files\is_dir(@path[0])` (a method call with an array address, as `sys.platform\path_out_count\read(@path[0] @rc)` already
  takes it); `keys[bkey + bj] = '/'`; nested `if:` / `else:` with `return: 2`.

## What the program gives (the refusals)

Words are on standard error and the code is 2 unless the row says otherwise. "SAME" means the protocol run gives the same code and stderr as
the shell's recorded output (`protocol-v2b.log`).

| TSV line | Script:line | Catalogue words or code | Where in the program | Status (run) |
| --- | --- | --- | --- | --- |
| 3 | prepare_case.sh:27 | `no such file or no kernel folder` | `prepare.lm2` lines 35-49: FILE (folder/first) is a file (`c.snprintf`, `Files\is_file`) | PARTIAL: the file half. R01 SAME. The kernel-folder half needs KERNEL3 (not in the input), so R01b (no kernel folder) is not refused by the program (by construction; not run). |
| 4 | prepare_case.sh:29 | exit 20, stdout: `no entry and no root code: ...` | none | NONE: needs the entry (no ENTRY word in the protocol); a root-code test alone would refuse cases that have an entry. |
| 5 | prepare_case.sh:40 | `the case names the package $package and there is no folder $from` | `prepare.lm2` line 80, before `Canon` and `Packages\write` (`Files\is_dir` on the folder as written) | EXACT. R03 SAME. |
| 6 | prepare_case.sh:61 | `two files of the case are named ${need##*/}` | `case.lm2` `Case\closure` (about lines 381-405), after the sort and before the printing: two names with one base name, the second in sorted order; nothing printed on stdout | EXACT. R04 SAME. Caveat: see differences 1 and 2. |
| 7 | prepare_case.sh:84 | `the case names sources and there is no $KERNEL3/recipe.lm2 ...` | none | NONE: needs KERNEL3 and `FILE.sources` (not in the input). |
| 8 | prepare_case.sh:109-110 | `the kernel recipe has a target line of another shape: ...` (awk, exit 3 becomes 2) | none | NONE: reads the kernel's `recipe.lm2` (KERNEL3, not in the input). |
| 9 | prepare_case.sh:54 (callee) | none (python traceback, exit 1; the shell gives 2) | `case.lm2` `Case\closure` (about lines 117-127): a name that is a folder, or cannot be opened, returns 2 with no words; also its memory and too-many-heads refusals | CODE: R07 exit SAME (2); the stderr is python's traceback in the shell, nothing in the program. |
| 10 | prepare_case.sh:26 | silent 2 (`. packages.sh` fails) | none | NONE: a shell step. |
| 11 | prepare_case.sh:32 | silent 2 (cd of the dirname of FILE fails) | none | NONE: the shell computes the folder before the program runs. R09 (see below) is not reproduced. |
| 12 | prepare_case.sh:35 | silent 2 (`mkdir -p SOURCES`) | none | NONE: a shell step. |
| 13 | prepare_case.sh:37 | silent 2 (`: > SOURCES.packages`) | none | NONE: a shell step. |
| 14 | prepare_case.sh:42 | silent 2 (mkdir or cp of a package module) | none | NONE: a shell step. |
| 15 | prepare_case.sh:44 | silent 2 (packages_write fails; its words first) | `prepare.lm2` lines 87-89: the code of `Packages\write` returned | PASS: the words are those of the package rows (rows 23 to 34 below). |
| 16 | prepare_case.sh:62 | silent 2 (cp of a test file) | none | NONE: a shell step. |
| 17 | prepare_case.sh:64 | silent 2 (cp -R of `NAME.inc`) | none | NONE: a shell step. |
| 18 | prepare_case.sh:79 | silent 2 (mkdir SOURCES/kernel) | none | NONE: a shell step. |
| 19 | prepare_case.sh:80 | silent 2 (cp of kernel modules) | none | NONE: a shell step. |
| 20 | prepare_case.sh:117 | silent 2 (writing recipe.lm2, incl. awk exit) | none | NONE: a shell step. |
| 21 | prepare_case.sh:123 | silent 2 (writing program.lm2, call line) | none | NONE: a shell step. |
| 22 | prepare_case.sh:125 | silent 2 (cp of FILE to program.lm2) | none | NONE: a shell step. |
| 23 | packages.sh:51 | `a package names $2 and LMX_LIBRARIES, the folder of the C libraries, is not set` | `case.lm2` `Packages\write`: the include rows (about line 686) and the source rows (about line 754) | EXACT. R21 SAME; N5 (sources variant) exit 2 with these words. |
| 24 | packages.sh:59 | `no folder $1` | `case.lm2` `Packages\write` (about line 471) takes the canonical folder | MODULE: not reachable from the program, because prepare.lm2 line 80 refuses first with row 5's words (as prepare_case.sh does). A direct call of the module gives the canonical name, not the argument as written. |
| 25 | packages.sh:68 | `$pw_def: a row it cannot read: $bad` (`$pw_def` = folder/NAME.defines) | `case.lm2` `Packages\write` (about line 562) | EXACT. R23 SAME. |
| 26 | packages.sh:74 | `$pw_def: $count rows $chosen.$kind, one at most` | `case.lm2` `Packages\write` (about lines 595, 617; `default` or the machine's word for `$chosen`) | EXACT. R24 SAME. |
| 27 | packages.sh:82 | `$pw_def: a library is a name, not a path: $lib` | `case.lm2` `Packages\write` (about line 636) | EXACT. R25 SAME. |
| 28 | packages.sh:99 | `$pw_def names the folder $place, which is not there` | `case.lm2` `Packages\write` (about line 694) | EXACT. R26 SAME. |
| 29 | packages.sh:107 | `$pw_src names the file $place, which is not there` | `case.lm2` `Packages\write` (about line 762) | EXACT. R27 SAME. |
| 30 | packages.sh:78 | silent 2 (printf >> the rows file fails: defines row) | `case.lm2` `Packages\write`, the end (about lines 778-785): open, write and close of the rows file, all rows at once | SILENT. R28 exit SAME (2), stderr empty; the shell prints dash's `printf: I/O error`. |
| 31 | packages.sh:84 | silent 2 (folder row) | same | SILENT. R29 exit SAME; stderr differs as R28. |
| 32 | packages.sh:87 | silent 2 (libraries row) | same | SILENT. R30 exit SAME; stderr differs as R28. |
| 33 | packages.sh:100 | silent 2 (include row) | same | SILENT. R31 exit SAME; stderr differs as R28. |
| 34 | packages.sh:108 | silent 2 (source row) | same | SILENT. R32 exit SAME; stderr differs as R28. |
| 35 | case_closure.py:62 | none; python traceback, exit 1 (closure() missing arguments) | `prepare.lm2` lines 26-27 and 34-35: fewer than the seven words is silent 2 | CODE: exit 2 (the wrapper maps every closure failure to 2 anyway). R33 (one word) gives 2 with no words. |

Count, by the first column (the TSV line): 17 rows have a path (3 partly, 5, 6, 9 code, 15, 23, 25 to 35); row 24 has its words in the module
but no reachable path; 15 rows have no path (4, 7, 8, 10 to 14, 16 to 22). 17 + 1 + 15 = 33.

## Test results (`protocol-v2b.log`, product v2)

- R01, R03, R04, R21, R23 to R27: exit and stderr equal to the shell's recorded output.
- R07: exit 2 equal; the shell's python traceback is not copied (stderr differs by design).
- R28 to R32: exit 2 equal; the shell's own dash words (`printf: I/O error`) are not copied (stderr differs by design).
- R33 (one protocol word): exit 2, stdout and stderr empty (python gives 1 with a traceback; the wrapper maps both to 2).
- OK05 (closure of a folder with two files): stdout equal to case_closure.py's names; exit 0.
- OK03 (one package with defines, libraries, an include and a source): exit 0; the rows file is byte-identical to the shell's (169 bytes,
  the same sha256 as `expected/tree.txt`).
- N1 (the first file is empty): exit 0, stdout `empty.lm2` (as case_closure.py prints).
- N3 (the first file is a folder): exit 2 with the row 3 words.
- N4 (an empty library `.def` beside the package): rows `folder` then `libraries`. The shell was not run for this tree; packages.sh's `-f`
  test is true for an empty file, so the shell writes the same two rows (read from the source, not run).
- N5 (a source word that is not `./` with LMX_LIBRARIES unset): exit 2 with the row 23 words.
- OK06 (the same tree as R04, closure only): exit 2 with the row 6 words. This is the prepare step's refusal (see difference 1), not a
  closure result.

Acceptance judge (`tools/lm3/case/judge_prepare.sh`, unchanged: the old preparation, prepare_case.sh, against prepare_case_new.sh with product v2
as `LMX_PREPARE`, over every row of the kernel-221 acceptance table, `/tmp/k3-tree-opus-j221/tools/lmx_dev/acceptance_cases.tsv`, 1217 data
rows): IDENTICAL 1217, DIFFERENT 0. Exit codes 0 on both sides in every row; sources (`diff -r`), rows files (`cmp`) and messages equal in
every row. The run was split because one run passed the room's 1500 s limit: rows 1-786 in `judge-v2.log` (interrupted, its rows table kept),
rows 787-1217 in `judge-rest.log` (431 rows, `rows-helper-v2-rest.tsv`). The rows table of the first run has 786 identical rows (the
judge's per-row verdict). This table has 1217 rows; the 1145 of the earlier judgement was taken on another table (not checked here).

## Differences and limits (each is deliberate unless stated)

1. The duplicate test (row 6) sits in the closure module. `case_closure.py` lists both names and exits 0; the program refuses, because the
   program is the preparation's step and prepare_case.sh refuses that tree. Callers in the repo go through the program (`judge_prepare.sh`,
   `prepare_case_new.sh`), so none sees the closure's list for that tree. A caller of `Case\closure` alone would see the difference.
2. prepare_case.sh skips the program file itself from the duplicate test when there is no entry. The program has no ENTRY word, so it tests
   the program file too: a library file with the program's own name would be refused by the program but not by the shell (edge case).
3. packages.sh appends the rows of a package as it goes; the program buffers them and writes once at the end. On a refusal the program leaves
   no rows of that package; the shell leaves the rows it had written. `prepare_case_new.sh` runs prepare_case.sh on every refusal, and that
   truncates `SOURCES.packages` first, so the wrapper's result is the same. A direct caller of the program sees the difference.
4. Words that the shell takes from its own tools (dash's `printf: I/O error`, `tr`'s and python's messages) are not copied. The silent
   refusals stay silent, as the catalogue says.
5. The program's own words that have no catalogue row are kept: `packages: the count of packages is not a number: %s`,
   `packages: the case has packages and no rows file (-)`, the memory and too-long refusals, `packages: %s has rows, and the case gives no rows
   file (-)`, `case: the text is too large` and `case: too many heads` (both now on stderr; they were on stdout).
6. One divergence without a row: an unreadable `NAME.defines` or `NAME.sources`. packages.sh continues (tr's own error, exit 0) and the
   program refuses with `packages: %s.defines cannot be read` (exit 2). Program-only words, no row.
7. R09 (TSV line 11, prepare_case.sh:32): not reproduced as a refusal. Once `-f` has passed on the same path, `cd` of its dirname cannot
   fail except for a name that starts with a dash; then the shell prints its own option errors and runs on with an empty name and exit 0. The
   program receives the folder already made by the shell, so it cannot see this case. Recorded in the earlier fixture as a silent wrong result.
8. Row 24 (packages.sh:59) is in the module only. prepare.lm2 refuses before it with row 5's words, the same order as prepare_case.sh.
9. Protocol: words are read with `%s`, so a path with a space splits (the program takes folders with no spaces only). This was already so.
10. The README section "The case program, called directly" says the refusals of the case itself are not in the program yet; that is now out
    of date for rows 3, 5, 6 and 23 to 34. The README was not edited here.

## Still missing

- Rows 4, 7 and 8 (and rows 10 to 14 and 16 to 22, which are shell steps): the protocol has no ENTRY, KERNEL3, SOURCES or recipe word. Giving them a path
  needs a protocol change (for example optional trailing words after the N pairs). That is an owner decision; nothing was added.
- Row 24 has no path through the program (the module's words exist, the call order hides them).
- R09 is not a refusal of the shell and cannot be one of the program.
- The wrapper `tools/lm3/case/prepare_case_new.sh` still gives every refusal from prepare_case.sh (its old way). Using the program's words
  there is the owner's decision; this folder does not change it.
