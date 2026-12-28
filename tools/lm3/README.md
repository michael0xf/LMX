# The LM3 runner (tools/lm3)

LM3 is the interpreted form of LMX: a script (an LM3 text) that the kernel's interpreter runs, not a compiled program. `lm3.lm2` is the
runner: a compiled program that reads a script, moves it into its own graph and runs its last method. Its doors are the C functions a script
may call. Written by helper, 25 December 2026. The checks of 25 and 26 December ran on the kernel commit named in `COMMIT` beside the
kernel tool (`05ae3c39d` on 25 December; `7c4fa9e4a` on 26 December, when the shared tool was rebuilt); each build's first line names it.

## Build

    sh tools/lm3/build.sh TOOL OUT                      the linux product (gcc -O1, see the compiler paragraph)
    LM3_TREE=1 sh tools/lm3/build.sh TOOL OUT           the runner and its json package from the working tree, not yet committed
    LM3_TARGET=win sh tools/lm3/build.sh TOOL OUT.exe   the win32 product, cross-compiled in WSL
    LM3_SOURCES=DIR sh tools/lm3/build.sh TOOL OUT      the kernel from a folder export, for a tool that has no COMMIT beside it
    LM3_PROGRAM=FILE LM3_ENTRY='Name\run' sh tools/lm3/build.sh TOOL OUT   a program of its own (for example tools/lm3/case/prepare.lm2), no runner

The compiler of the Linux product is the system's optimising compiler at `-O1` without `-Werror`: gcc, else clang; TinyCC where none is found
or where `CC=tcc` is said. `CC=gcc` or `CC=clang` names one and is refused where the machine has none. The win32 product stays on the win32
TinyCC. Measured at the same load, one after the other, both runners from main (26 December; `/tmp/timing-same/times.txt`; the speed team's
numbers are in `dev/k3-work/speed/cc/README.md`): the LM3 runner in the own judge of the 220 folder takes 30 s on TinyCC and 10 s on gcc -O1
(the shell judge 9 s and 10 s); the manifest judge's clean check 13.8 s and 4.1 s, its stale check 12.5 s and 4.6 s, its fix 45.5 s and 15.5 s.
The fix gives identical bytes on both. Times taken at other loads do not compare with these.

`TOOL` is the kernel tool binary (WSL path, for example `/home/mtk/k3-tool/lmx`). The kernel tree, `tools/lmx_dev`, the vendored C libraries, the
crypto package and the cJSON package are those of the commit written in `COMMIT` beside the tool, taken with `git archive`. The crypto package
has the SHA-256 lines from commit `7c4fa9e4a` on (`05ae3c39d` had none, and the build then took it from `LM3_REV`). The runner
(`tools/lm3/lm3.lm2`) is taken from `LM3_REV` (default `HEAD`), so a committed runner is the one built; `LM3_TREE=1` takes the runner and the cJSON
package from the working tree instead. The tool is shared and can be rebuilt by another agent, so the build's first line names the commits it used. Where the root of `tools/lm3` has
no `.git` of its own (a trial export), every part is copied from that folder with `tar` instead; a runner build there needs `vendor/cjson` in the
folder (a program build does not), and the build's last line names the folder and the kernel text sha256: the sha256 of the list of the sha256 of
each file of `lmx-dev/kernel-3`, sorted by path.
Keep `TOOL.c`, `TOOL.lmx` and the build record `lmx.build` beside the executable (the build refuses without them). The short recipe
uses the kernel identified by the companion C file. On kernel 218 the long recipe produced an empty program call table, so even `puts` was refused.
The build exports the matching sources and JSON definitions to a temporary directory and removes it on exit; a win32 build puts a `uname` shim on
`PATH` first, so that the packages' rows (`prepare_case.sh` writes them) and the target row are the win ones (without it the linux rows went
into the win32 C). Run it in WSL through `tools/lmx_dev/room_wsl.sh` (it waits for free memory). The build writes two files: `OUT`, the product, and the text
of its program, `OUT.lmx` (for a win32 product `NAME.exe` the text is `NAME.lmx`: the product looks for its name without the extension). Keep them together. Then `sh tools/lm3/check.sh OUT` checks a constant result, a refusal, a missing script and a C call.

**Run long checks from the Linux disk.** A check that reads many files (the document checks) runs on a tree in WSL's own file system, not
under `/mnt/c`: the whole document check took 2672 s under `/mnt/c` and 283-308 s on the Linux disk (speed, 26 December, a runner built by
gcc -O1, load about 14).

## The case program, called directly

A trial that needs the closure of a case and its package rows calls the case program (`tools/lm3/case/prepare.lm2`) itself, with no script
between. Build it once with the kernel tool, then start it with seven words and N pairs on standard input, one word a line:

    LM3_PROGRAM=tools/lm3/case/prepare.lm2 LM3_ENTRY='Prepare\run' sh tools/lm3/build.sh TOOL OUT
    printf '%s\n' FOLDER FIRST_FILE LIBRARY_OR_DASH ROWS_OR_DASH MACHINE LMX_LIBRARIES_OR_DASH N PACKAGE_FOLDER PACKAGE_NAME ... | OUT

The words are, in order: the case's folder; its first file's name; the library's folder or `-`; the rows file (`<SOURCES>.packages`) or `-`;
the machine row (`linux`, `mac`, `win` or `default`); the C libraries' folder (`LMX_LIBRARIES`) or `-`; N, the number of packages (0 when none);
then N pairs, each a package's folder and its name. The names of the closure come on standard output, sorted, one a line; a refusal of a
package stops the run with code 2 and its words on standard error. The refusals of the case itself (a missing folder, no entry, no root code, a target of another shape) are the shell's, with their words, in
`tools/lmx_dev/prepare_case.sh`, the one file of the preparation (26 December); the program gives its own words for the closure and the packages.

THE CLOSURE JUDGE (26 December): `tools/lm3/case/judge_closures.sh` takes the closure of the 1360 tests and programs of kernel-3 by the
program, one stream, and compares it by cmp with the kept list `tools/lm3/case/CLOSURES-20261226.tsv`; `--write` renews the list on purpose.
The former Python closure (`tools/lmx_dev/case_closure.py`, retired 26 December) and its comparison (`closure_row.sh`) are gone.
`LMX_CASE_CLOSURE` (the Astra provider, called `PROVIDER --case-closure FOLDER FIRST [LIBRARY]`) still gives the closure of a case without
packages; its argument order was checked against the old Python on four cases (26 December): all four the same.

## Start a script

The product reads standard input, one word per line: first the path of the script, then the script's own arguments in order.

    printf '%s\n%s\n' /path/script.lm3 ARG1 | OUT

The script reads its arguments with `c.scanf("%8192s" buf)`, one call per argument, in the same order. The arguments are not read from the
launch record: the record of the build (`Thread\item_to_ref_lmx\launch`) is not the program's list of arguments, so standard input is the protocol.

The product prints the script's value on one line when the run returns and the value is known; otherwise it prints the refusal sentence. Exit 0
when the run returns a known value, 1 otherwise. The script is the last method of the script's last group, as in `checks/answer.lm3`.
Exit 5 with a sentence: a line of the root stands after the last group; the runner starts the last method of the last group and runs no root line.
Comments and closing markers (`end: Name`) after the group are allowed.

## What a script can call

1. Its own groups and methods, literals, arithmetic, and `if:` / `while:` / `:=`.
2. Kernel methods by name, for example `Platform\path_out_count\read(path @count)` to read a file, and the folder methods `Platform\path\open_directory`, `Platform\directory_to_ref_char\next_name` and `Platform\directory\close`, which the own judge uses to list a folder.
3. The C functions listed in the doors of `lm3.lm2`, with the same classes of actuals and result. A row is the name of the function with those
   classes, so a script's call must be written in the form of its door. Any other C call is refused with the sentence `a call of a function of C
   that the program's own text does not call this way`.

The door groups cover streams (`files`), byte buffers and their zeroing (`memory`), string operations and output (`text`), SHA-256 and conversion
to hex (`hash`), cJSON (`json`), and the POSIX path tests (`paths`: `realpath` and `access`, under `os: default` and `mac`; under `os: win` the
group is empty, see Windows below). Each group is a method. The entry takes the method addresses to keep their C rows, and `start` checks the
path doors of its platform through `keep`.

A door whose last actual is an Array `[]lmx` (the group `formats`) declares that the actual before the Array is a `printf` format: a script may then call
that function with any format and arguments. Each conversion takes its argument as a place of its C TYPE; `%n`, a numbered conversion, a zero byte by `%c`,
and a count of arguments other than the format's are refused by words.

## How a door is added

Write the call in the group it belongs to, with the same argument and
result classes as the script. If the group is new, take its method address
in `start`. Run `build.sh`, then `check.sh`. A door that a script
needs but the product does not have is refused, so a refusal names the door's missing form, not a wrong result.

## The two written forms

- `@x[0]`: an Array given to a C call is written as the address of its first element, for example `c.snprintf(@buf[0] 16U "n=%d" 7)`. The
  tool refuses the bare name (`an Array is no pointer to its element`).
- `:@` for a result whose C TYPE the script does not name: a cJSON function returns `cJSON *`, so `root :@ c.cJSON_Parse(text)`. The declared
  class `:@char` tells the compiler the result is `char *` (for example `cJSON_GetStringValue`); TinyCC refuses a `cJSON *` assigned to it.

## Call forms on kernel 218

The result context can change the row. For instance `if: c.memcmp(p q n) = 0` and `if: c.memcmp(p q n) != 0` need separate
rows even when `n` is the same `size_t`. A constant such as `32U` has a different class from a `size_t` variable. The product
now includes both comparison forms and both lengths for `malloc`. [The door check](checks/door.lm3) also exercises a method
returning `@char` and a call to `malloc` in a cast. [DocText](docs/text.lm3) uses the pointer result to return a file buffer.

These small scripts still reproduce interpreter refusals. Pass the absolute script path as the first word on standard input.

| Script | Diagnostic |
| --- | --- |
| [Bare return](checks/refusal.lm3) | `a return: of this form is not interpreted yet` |
| [Cast to a C type](checks/ctype.lm3) | `a cast to this TYPE is not interpreted yet` |

## Document checks

    PRODUCT=/absolute/path/to/OUT python3 -B tools/lm3/run_docs.py
    PRODUCT=/absolute/path/to/OUT python3 -B tools/lm3/judge_docs.py /tmp/lm3-docs-results

The first command checks this checkout. Keep using [the reference](../check_docs.py) in the regular gate while the interpreted
version is slower. Both commands require Python 3 and Git in Linux or WSL.

[run_docs.py](run_docs.py) invokes the same two book builders as the reference. `build_semantics.build(check=True)` verifies
the semantic chapters and snapshots. `build_docs.render` supplies the expected grammar pages. The launcher enumerates the
authored Markdown files and any original parser input directories, and saves the raw output of `git ls-files --eol -z`.
It concatenates the [groups](docs/) and [entry](check_docs.lm3) into one temporary script. The entry receives the scratch
directory and chapter count, with the checkout as its working directory.

- [Grammar](docs/grammar.lm3) compares both pages, checks the section sequence, IDs, preface and fields, hashes the recorded
  source when it is local, and compares line ranges with the examples.
- [Semantics](docs/semantics.lm3) checks the author's opening in each language and counts paragraphs.
- [Imports](docs/imports.lm3) checks byte counts, hashes, revision records and any available originals. It matches original
  parser inputs by stage and path.
- [Links](docs/links.lm3) skips inline and fenced code, resolves targets and checks anchors, viewer documents and source lines.
- [Line endings](check_docs_eol.lm3) checks the index and working copy first, then the control bytes in tracked text files.
  Git records and the Markdown file list use NUL separators so that spaces and tabs in paths survive the handoff.

The launcher converts the runner's last line into process status. Success prints the summary on stdout and returns 0.
A failed check prints the diagnostic on stderr and returns 1. A runner refusal returns 2. The check targets the repository's
UTF-8 text and regular files. Directory checks use `opendir` and assume the tree contains no special devices or FIFOs.

[judge_docs.py](judge_docs.py) builds a small bilingual book in a disposable Git repository and makes a fresh copy for each
case. It runs the original Python entry with `sys.tracebacklimit = 0` to suppress interpreter stack frames. It compares stdout
and stderr byte for byte and checks both exit codes against the expected outcome. The results folder keeps both commands'
`.out`, `.err`, `.code` and elapsed `.sec` for each case. A discrepancy makes the judge fail.

## Protection

The runner moves the script into the program's own graph: it is for scripts of one's own, written by the team and run on this machine. It is
NOT for texts from the network or from another agent: the interpreter gives a text from outside its parent and no place in the graph
(interpreter.lm2, frame_top_to_int), and this runner does not do that.

## The example: docs_spec_manifest.lm3

`docs_spec_manifest.lm3` is `tools/docs_spec_manifest.py` written as a script. Its arguments are the root and the mode (`check` or `fix`):

    PRODUCT=OUT sh tools/lm3/judge.sh /tmp/judge-out

`judge.sh` runs the tool and the script on the same trees (a clean tree and a stale one) and compares the line, the value and, after a fix,
the manifest byte for byte. Its summary is in its output folder.

## The acceptance judge: own_judge.lm3

`own_judge.lm3` is `tools/lmx_dev/own_judge.sh` written as a script. Its arguments are the folder of an acceptance run and the case table,
in this order, after the script's own path:

    printf '%s\n%s\n%s\n' /absolute/tools/lm3/own_judge.lm3 /absolute/ACCEPTANCE_OUT /absolute/acceptance_cases.tsv | PRODUCT

It prints the problem lines and the summary line that the shell judge prints. Its value is the exit code of the shell judge: 0 or 1, and 2
where `results.tsv` or the folder cannot be read or an argument is missing. The runner prints the value as its last line.

    sh tools/lm3/own_judge_check.sh PRODUCT ACCEPTANCE_OUT CASES OUTDIR

runs both judges on the same inputs. It compares the summary line exactly, the problem lines as a sorted set (the shell takes the products in
the order of its glob, the script in the order in which the kernel lists the folder), and the shell's exit code with the script's value.

The folder is listed by the kernel's own methods `Platform\path\open_directory`, `Platform\directory_to_ref_char\next_name` and
`Platform\directory\close`. The kernel writes them for each system (FindFirstFileA on Windows, `opendir` and `readdir` elsewhere) and uses them
itself in `catalogue.lm2` and `tool.lm2`. The judge therefore reads no offset or layout of a `struct dirent`.

Results with the product built by `build.sh` from kernel 218 (commit 05ae3c39d):

- acceptance of kernel 218 (916 case folders): the summary line is the same in both, `own 655, whole 260, own not PASS 0; asked by a row 14,
  wrong 0`; no problem lines; exit 0 in both (the shell judge 156 s, the script 62 s on a busy machine).
- [checks/own-judge-red](checks/own-judge-red/): a small folder made red by hand (a FAIL, a product without a row, an empty verdict, a row that
  is a prefix of another, a whole product asked as own, a missing `lmx.c` asked as own, words missing from `run.err`): the summary is the same
  (`own 9, whole 2, own not PASS 4; asked by a row 9, wrong 3`), the 7 problem lines are the same set, and the exit code is 1 in both.
- `judge.sh` of the manifest answers as before: values 0 and 1, and the fixed manifest is byte-identical.

### Where the script differs from own_judge.sh

Edge cases were run against the shell with the same harness:

- A folder with no product directory: the shell's unmatched glob gives one phantom product named `*` (`OWN NOT PASS: *`) and exit 1; the
  script reports no product and exit 0. This is a bug of the shell; the harness reports it as a FAIL.
- A product `lmx.c` that exists but cannot be read: the shell counts it as own, because it tests existence; the script's read gives no text,
  so the product is skipped, and when asked it is reported as `CLASS WRONG ... is none`.
- A folder name that looks numeric (`01`) with a row named `1`: awk compares them as numbers, so the shell finds the row; the script compares
  bytes and reports `OWN NOT PASS: 01`.

Not reproduced, by construction:

- Arguments are read with `%s`, so a path with a space splits: the folder and the table must have no spaces.
- A missing `results.tsv` or argument: the shell writes its message to stderr, the script to stdout (exit 2 in both).
- The script has limits the shell does not: a table line of 65000 bytes or more, a name of 512 bytes or more, or a words text of 65000 bytes
  or more gives exit 2.
- The table is an argument; the shell defaults to the table beside the script.
- A name or a verdict with a backslash: awk's `-v` expands escapes, the script does not.

Equal in the edge cases: an empty `results.tsv`, and a words text of 600 bytes.

### Windows

A win32 product is built in WSL with `LM3_TREE=1 LM3_TARGET=win sh tools/lm3/build.sh TOOL build/lm3-win/lmx.exe` and runs under Git Bash. Checked on
26 December 2026 with the product `build/lm3-win/lmx.exe` (the runner of the working tree over HEAD):

- `printf 'tools/lm3/checks/answer.lm3\n' | build/lm3-win/lmx.exe` prints `7` and exits 0.
- `sh tools/lm3/check.sh build/lm3-win/lmx.exe`: the four checks pass.
- `sh tools/lm3/own_judge_check.sh build/lm3-win/lmx.exe tools/lm3/checks/own-judge-red tools/lm3/checks/own-judge-red/cases.tsv build/lm3-win/judge-red`:
  the summary line, the seven problem lines and the exit code agree with the shell judge. The folder methods of `Platform` work on Windows
  (the judge lists the folders).

Not on Windows yet:

- `realpath` and `access` are POSIX and have no `Platform` method, so the win32 product has an empty `paths` group. The document checks
  (`check_docs.lm3`, `docs/grammar.lm3`, `docs/imports.lm3`, `docs/links.lm3`) call them and are refused on Windows. They need `Platform` methods
  for an existence test and a canonical path; these are a kernel change and are not added here.
- The manifest judge (`judge.sh`) and the document judges were not run on Windows.
- The two probes in `checks/platform/` show the path doors on each system. `printf 'tools/lm3/checks/platform/probe-access.lm3\n' | PRODUCT` prints
  `0` and exits 0 on linux, where `access` runs. On win32 the same script exits 1 with `a call of C did not run`: the kernel refuses a C call that
  the product does not have (`native_rows.lm2`), so the win32 branch is the one selected and no value is made up. `probe-realpath.lm3` is the same for `realpath`.

A win32 product writes CRLF line ends (the C runtime's text mode). `check.sh` and `own_judge_check.sh` remove the CR before they compare, and
they pass Windows paths (`cygpath -m`) to the product under Git Bash. Its program text is `NAME.lmx` for `NAME.exe`.

## Line endings and control bytes

`check_docs_eol.sh` runs the LM3 port of `check_eol` and `check_ctrl` from
[check_docs.py](../check_docs.py). Git supplies the NUL-terminated listing.
On success the checker prints the number of tracked paths and exits 0.
A rejected tree prints the Python diagnostic and exits 1.

From the repository root:

~~~sh
sh tools/lm3/check_docs_eol.sh "$PRODUCT" .
python3 -B tools/lm3/judge_check_docs_eol.py "$PRODUCT"
~~~

The judge compares output bytes and exit status on five temporary trees.
The cases cover index and working-tree endings, binary classification,
allowed control bytes, the first offending byte per line, truncation at
12 findings, UTF-8 paths and a removed working copy. It prints the time
of each Python and LM3 check. The full [document check](#document-checks) uses the same
[LM3 group](check_docs_eol.lm3) for the Git and byte checks.
