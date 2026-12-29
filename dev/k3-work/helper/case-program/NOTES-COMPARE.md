# The case program against the old scripts: the comparison (helper, 26 December 2026)

## What was compared

Every fixture of `fixtures/` (45 cases: nine success controls OK01-OK09, 36 refusals R01-R33 with their variants) was run through the
case program `prepare.lm2`, with `case.lm2` beside it, as product `v2` (`/tmp/helper-case-program/bin/v2`, built by `build_program.sh`
at 06:27, after the last edit of both files at 06:24; not rebuilt here). The program got the words that the old command's arguments and
environment map to (the derivation below). Its standard output, standard error, code and the run folder's tree were compared byte by
byte with the fixture's `expected/` (what the old script printed and left, recorded by `run_fixtures.sh`). The tree is the whole run
folder, which holds the case folder. Where the old script reached `case_closure.py`, the program's standard output was also compared with
`case_closure.py` run on the same folder.

Files: `run_compare.sh` (the run: one line per case with its words and its closure reference), `check_compare.sh` (the facts quoted
below), `COMPARE.tsv` (one row per case), `COMPARE-COUNTS.txt` (the counts). The raw outputs of the runs are in
`/tmp/helper-case-program/cmp` (WSL): `<case>.in` (the words), `.out`, `.err`, `.code`, `.tree`, and `.py.out` / `.py.err` for the closure
reference. Nothing was changed in `fixtures/`, in any `expected/` file, in the three old scripts, in `tools/`, `build/` or `build2/`.
Nothing was committed or shared.

Checks before the run, all in WSL: the three old scripts match `old-scripts.sha256`; the 45 expected files match the hashes and exit codes
in `cases.tsv` (45 of 45).

## The derivation: old arguments to program words

The words are those that `tools/lm3/case/prepare_case_new.sh` sends to the program at its one call (line 81): seven words, then N pairs,
one a line. The program reads them in that order (`prepare.lm2` lines 26, 34 and 74).

1. folder: `folder=$(cd "$(dirname "$FILE")" && pwd)` (line 30): the absolute folder of the case file. Written `@RUN@/<dir>` below, where
   `@RUN@` is the run folder of the case, `/tmp/helper-case-program/run/<case>`.
2. first file: `name=$(basename "$FILE")` (line 63).
3. library: `-`, unless the folder is `.../libraries/<name>/tests` (line 67); then the absolute `.../libraries/<name>`, and `-` again when
   `<name>` is one of the case's packages (line 69).
4. rows: `-` without packages; with packages `sources.packages`, which is `<SOURCES>.packages` (lines 78-79).
5. machine: `packages_machine` (packages.sh lines 37-44): `linux` on this WSL.
6. libdir: `$LMX_LIBRARIES`, or `-` when unset (line 81).
7. N: the number of packages (the loop from line 45).
8. pairs: the package folder as the wrapper writes it, `from=${LMX_PACKAGES:-$KERNEL3/../libraries}/$package` (line 47; `libs/<pkg>` in
   these fixtures), then the package name (`pkgpairs`, line 81).

Words that the wrapper does not send, and why each case reaches the program or not (line 81 is the program's call):
- Before line 81 the wrapper refuses by itself: line 25 (no file, or no `KERNEL3/kernel`), line 26 (no entry and no root code: exit 20),
  line 34 (`mkdir -p SOURCES`), line 41 (`: > SOURCES.packages`), the package folder test (the old way, lines 48-53), the package module
  copy (line 56), packages.sh's own sourcing (`. packages.sh`, line 22), and the stub of `LMX_CASE_CLOSURE` with no packages
  (lines 71-73: the stub is called instead of the program).
- Direct calls have no wrapper and no closure in the wrapper: OK05, OK06, R33 and R33b call `case_closure.py` with the arguments as given;
  OK07 and R22 call `packages_write` (packages.sh) through `driver.sh`.
- Where the wrapper calls the program and the program refuses, the wrapper runs the old way and its words and code are the answer (lines
  83-90). So the program's refusal words are not what a user sees through the wrapper; they matter for a direct caller.

Stand-ins and empty words (each is a derivation choice, named here so that it can be checked):
- OK07 and R22: `packages_write <folder> <name> <rows>` has no case, and the program needs a case folder and an existing first file
  (`prepare.lm2` lines 36-49). OK07 takes the package folder as the case folder with its own `pkgA.lm2` (the only `.lm2` there, so its closure is
  `pkgA.lm2`); R22 takes `kernel3` with the kit's `recipe.lm2`. Their closure reference is not compared (the old call has no closure).
- R09: `dirname` and `basename` of `-x/prog.lm2` print their own option errors and give an empty folder and an empty name. The folder
  is then the run folder (`cd ""` succeeds, as the shell's recorded output shows), and the name is an empty line (`EMPTY` below). The
  protocol reads its words with `%s`, which skips empty lines.
- R33: `case_closure.py case` gives one argument, so the program gets one word. R33b: no argument, so the program gets no word (an empty input).

## Per-case derivation and reach

Column "reach" says whether the wrapper calls the program with these words (yes), refuses before it (no), or the old command is a direct
call (direct). "Python" is the closure reference (`case_closure.py` with the old script's arguments); none = not compared.

| Case | Old command (arguments, environment) | Words for the program | Python reference | Reach |
| --- | --- | --- | --- | --- |
| OK01-prepare-entry-long | `prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` | `@RUN@/case prog.lm2 - - linux - 0` | `case_closure.py @RUN@/case prog.lm2` | yes |
| OK02-prepare-root-code-no-entry | `prepare_case.sh kernel3 sources case/prog.lm2 -` | `@RUN@/case prog.lm2 - - linux - 0` | same | yes |
| OK03-prepare-packages-ok | `LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs LMX_LIBRARIES=vendor prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` | `@RUN@/case prog.lm2 - sources.packages linux vendor 1 libs/pkgA pkgA` | same as OK01 | yes |
| OK04-prepare-csources-targets | `prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` (prog.sources present) | `@RUN@/case prog.lm2 - - linux - 0` | same | yes |
| OK05-case-closure-two-args | `python3 -B case_closure.py case prog.lm2` | `case prog.lm2 - - linux - 0` | the old command | direct |
| OK06-case-closure-three-args | `python3 -B case_closure.py libraries/mylib/tests prog.lm2 libraries/mylib` | `libraries/mylib/tests prog.lm2 libraries/mylib - linux - 0` | the old command | direct |
| OK07-packages-write-ok | `driver.sh packages.sh packages_write libs/pkgA pkgA rows.tsv` (stand-in above) | `libs/pkgA pkgA.lm2 - rows.tsv linux - 1 libs/pkgA pkgA` | none | direct |
| OK08-prepare-inc-folder-copied | `prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` (prog.inc present) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| OK09-prepare-short-way | `LMX_CASE_WAY=short prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` | `@RUN@/case prog.lm2 - - linux - 0` (the way is not a word) | same as OK01 | yes |
| R01-prepare-no-file | `prepare_case.sh kernel3 sources case/missing.lm2 'Alpha\run'` | `@RUN@/case missing.lm2 - - linux - 0` | none | no (line 25) |
| R01b-prepare-no-kernel-folder | `prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` (kernel3 without kernel/) | `@RUN@/case prog.lm2 - - linux - 0` | none | no (line 25) |
| R02-prepare-no-entry-no-root | `prepare_case.sh kernel3 sources case/noroot.lm2 -` | `@RUN@/case noroot.lm2 - - linux - 0` | none | no (line 26) |
| R03-prepare-package-folder-missing | `LMX_CASE_PACKAGES=nosuch LMX_PACKAGES=libs prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/nosuch nosuch` | none | no (old way) |
| R04-prepare-two-files-same-name | `prepare_case.sh kernel3 sources libraries/mylib/tests/prog.lm2 'Case\run'` | `@RUN@/libraries/mylib/tests prog.lm2 @RUN@/libraries/mylib - linux - 0` | `case_closure.py @RUN@/libraries/mylib/tests prog.lm2 @RUN@/libraries/mylib` | yes |
| R05-prepare-sources-no-recipe | `prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` (prog.sources, no recipe.lm2) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R06-prepare-recipe-target-shape | `prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` (target line `win-x86:` in the recipe) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R07-prepare-closure-python-fails | `prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` (broken.lm2 is a folder) | `@RUN@/case prog.lm2 - - linux - 0` | `case_closure.py @RUN@/case prog.lm2` (exit 1) | yes |
| R07b-prepare-closure-tool-fails | `LMX_CASE_CLOSURE=./closure-stub.sh prepare_case.sh ...` | `@RUN@/case prog.lm2 - - linux - 0` | none (the old script calls the stub, not python) | no (line 71) |
| R08-prepare-packages-sh-unsourceable | `LMX_DEV_TOOLS=nodev prepare_case.sh ...` | `@RUN@/case prog.lm2 - - linux - 0` | none | no (sourcing) |
| R09-prepare-dash-named-file-not-refused | `prepare_case.sh kernel3 sources -x/prog.lm2 'Alpha\run'` | `@RUN@ EMPTY - - linux - 0` | `case_closure.py @RUN@ EMPTY` | yes |
| R10-prepare-sources-is-file | `prepare_case.sh kernel3 sources case/prog.lm2 'Alpha\run'` (sources is a file) | `@RUN@/case prog.lm2 - - linux - 0` | none | no (line 34) |
| R11-prepare-sources-packages-is-dir | `prepare_case.sh ...` (sources.packages is a folder) | `@RUN@/case prog.lm2 - - linux - 0` | none | no (line 41) |
| R12-prepare-package-module-mkdir-fails | `LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs prepare_case.sh ...` (sources/pkgA is a file) | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgA pkgA` | none | no (line 56) |
| R13-prepare-second-package-fails | `LMX_CASE_PACKAGES='pkgA pkgB' LMX_PACKAGES=libs prepare_case.sh ...` | `@RUN@/case prog.lm2 - sources.packages linux - 2 libs/pkgA pkgA libs/pkgB pkgB` | none | yes |
| R14-prepare-test-cp-fails | `prepare_case.sh ...` (dangling link sources/test/prog.lm2) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R15-prepare-inc-folder-cp-fails | `prepare_case.sh ...` (a file named prog.inc in sources/test) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R16-prepare-kernel-mkdir-fails | `prepare_case.sh ...` (sources/kernel is a file) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R17-prepare-kernel-cp-no-modules | `prepare_case.sh ...` (kernel3/kernel has no .lm2) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R18-prepare-recipe-write-fails | `prepare_case.sh ...` (sources/recipe.lm2 is a folder) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R19-prepare-program-write-fails | `prepare_case.sh ...` (sources/program.lm2 is a folder) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R20-prepare-program-cp-fails | `prepare_case.sh kernel3 sources case/prog.lm2 -` (dangling link sources/program.lm2) | `@RUN@/case prog.lm2 - - linux - 0` | same as OK01 | yes |
| R21-packages-place-no-LMX_LIBRARIES | `LMX_CASE_PACKAGES=pkgA LMX_PACKAGES=libs prepare_case.sh ...` (include `vendorhdr`, LMX_LIBRARIES unset) | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgA pkgA` | none | yes |
| R22-packages-write-no-folder | `driver.sh packages.sh packages_write nosuchdir pkgA rows.tsv` (stand-in above) | `kernel3 recipe.lm2 - rows.tsv linux - 1 nosuchdir pkgA` | none | direct |
| R23-packages-defines-bad-row | `LMX_CASE_PACKAGES=pkgR1 LMX_PACKAGES=libs prepare_case.sh ...` | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR1 pkgR1` | none | yes |
| R24-packages-defines-two-rows | same with `pkgR2` | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR2 pkgR2` | none | yes |
| R25-packages-library-is-path | same with `pkgR3` | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR3 pkgR3` | none | yes |
| R26-packages-include-folder-missing | same with `pkgR5` | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR5 pkgR5` | none | yes |
| R27-packages-source-file-missing | same with `pkgR6` | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgR6 pkgR6` | none | yes |
| R28-packages-defines-printf-fails | same with `pkgW` (sources.packages is a link to /dev/full) | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgW pkgW` | none | yes |
| R29-packages-folder-printf-fails | same with `pkgF` (/dev/full) | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgF pkgF` | none | yes |
| R30-packages-libraries-printf-fails | same with `pkgL` (/dev/full) | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgL pkgL` | none | yes |
| R31-packages-include-printf-fails | same with `pkgI` (/dev/full) | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgI pkgI` | none | yes |
| R32-packages-source-printf-fails | same with `pkgS` (/dev/full) | `@RUN@/case prog.lm2 - sources.packages linux - 1 libs/pkgS pkgS` | none | yes |
| R33-case-closure-one-arg | `python3 -B case_closure.py case` | `case` (one word) | the old command (exit 1) | direct |
| R33b-case-closure-no-arg | `python3 -B case_closure.py` | no word (empty input) | the old command (exit 1) | direct |

## Results

Identical means that stdout, stderr, exit code and the run folder's tree are all the same as the old script's.

- Identical: 2 of 45 (R01, the refusal of a missing file; OK05, the closure of a folder through the python call). The success controls: 1
  of 9 (OK05). The other eight success controls differ (see the findings).
- stdout differs in 24 cases, stderr in 26, exit code in 20, tree in 34. The counts are in `COMPARE-COUNTS.txt`.
- The program's closure list equals `case_closure.py`'s list in every case where both print one: OK01-OK04, OK05, OK08, OK09, R05, R06,
  R14-R20 (16 cases). OK06 and R04 are the exceptions: the program refuses a closure that case_closure.py lists in full (finding 3).

The first difference per case is in `COMPARE.tsv` (column `first_difference`). Its order is stdout, stderr, exit, tree.

## Findings

1. The program writes nothing the old script does not write. Across all 45 trees the program's listing has no entry the old script's
   lacks. Every tree difference is an entry only the old script made: the SOURCES folder, the truncated `sources.packages`, the module
   copies (`sources/<package>`, `sources/test`, `sources/kernel`), `recipe.lm2` and `program.lm2`. These are the shell steps that the
   protocol does not carry (catalogue rows 4, 7-8 and 10-22). Where the program and the old script both write the rows file, the bytes
   are the same: OK03 `sources.packages` (169 bytes), OK07 `rows.tsv` (165 bytes), R13 `sources.packages` (16 bytes, the rows of pkgA
   written before pkgB refused).
2. Standard output of the prepare cases: the program prints the closure, one name a line, which the wrapper reads as `needed`;
   `prepare_case.sh` prints nothing (its closure is captured internally). This accounts for the stdout difference of OK01-OK04, OK07-OK09,
   R05, R06 and R14-R20. In R01b, R02, R07b, R08, R10, R11 and R12 the old script refuses before, or at, its closure call, and the
   program still prints the closure: those are the shell steps of finding 4, not a wrong closure.
3. OK06 (and R04): the program refuses a closure with two names of one base name (`x.lm2` from the case and `../x.lm2` from the library),
   exit 2 with `two files of the case are named x.lm2`. `case_closure.py` lists both and exits 0 (OK06). The old `prepare_case.sh`
   refuses the same tree in its loop after the closure, with the same words (R04: identical stdout, stderr and exit), so for the wrapper
   the result is the same; for a caller of the closure alone it is a difference (catalogue row 6, difference 1).
4. Exit codes that differ because a shell step is outside the protocol: R01b (no `KERNEL3/kernel`: exit 0 vs 2), R02 (no entry and no root
   code: exit 0 vs 20), R05, R06 (recipe), R08 (packages.sh cannot be sourced), R10, R11, R12 (mkdir and copies), R14-R20 (copies, mkdir,
   writes, links), R07b (the stub). The program cannot know these; the wrapper must (catalogue rows 3-4, 7-8, 10-22).
5. R09: the old script exits 0 (it runs on with an empty name; `dirname` and `basename` complain on stderr). The wrapper does not refuse
   the file either: it sends an empty name, and the program then exits 2 silently by accident. The empty line is skipped by `%s`, so the
   program reads the next word as the first file, and the words shift until the count of packages is missing. Neither refuses a file whose
   name begins with a dash (catalogue row 11 says the same). An owner decision: refuse it in the wrapper, or give the protocol a
   placeholder for an empty word.
6. R22 (and the words of the packages): the program's words for a missing package folder are prepare_case.sh's, `the case names the
   package pkgA and there is no folder nosuchdir` (prepare.lm2 line 80); `packages.sh:59` says `no folder nosuchdir`, which the module
   can say but the program does not reach (catalogue row 24). Exit 2 in both. Through the wrapper the old way answers anyway.
7. Silent refusals: R28-R32 (the rows file is `/dev/full`): the program exits 2 with no words; the old script prints dash's `printf: I/O
   error`. R33 and R33b: the program exits 2 with no words; `case_closure.py` exits 1 with a traceback (the wrapper always sends seven
   words, so this cannot happen through it). R07: exit 2 in both, the traceback is python's.
8. The module copies, the recipe and the program file of a case are not in the program, so the prepare step still needs the shell (as the
   earlier notes say). The program's rows file and closure are the parts that match.

## Not done and limits

- No expected file, old script or `tools/` file was changed; `run_fixtures.sh` was not run again (it would rewrite `expected/`).
- The program was not rebuilt; `v2` is the product of the current `prepare.lm2` and `case.lm2`. `tools/lm3/build.sh` changed on disk during
  the earlier work; the product was not built again here.
- The two direct packages_write rows (OK07, R22) and R09's empty name are derivations with stand-ins or an empty word (see above).
- The closure reference is `case_closure.py` run on the same folder after the program ran. The program's stdout is compared with it only
  where the old script reached python's closure.
- The raw outputs are in `/tmp/helper-case-program/cmp` (WSL). They are not committed; re-running `run_compare.sh` regenerates them.
