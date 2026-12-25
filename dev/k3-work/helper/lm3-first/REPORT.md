# LM3 trial: docs_spec_manifest (status: NOT RUN)

Author: helper. Reference: `reference_python.py` (a copy of `tools/docs_spec_manifest.py`, unchanged). Book and kernel read at
commit a2e50250ec. Nothing in `tools/` was changed.

## Result in one line

The trial did not run: there is no known command for running an `.lm3` program, and the script needs doors that the book does
not describe (sha256, file read and write, folder listing, argument form, JSON parse, string find and replace, integer text,
platform file access). So there is no LM3 output, and the byte-for-byte comparison is not shown.

## Why it cannot run now

1. The run command. The book names `.lm3` only as a source profile (`html/LMX_semantics.en.md:84`). The kernel tests are `.lm2`
   (`lmx-dev/kernel-3/tests/interpreter_*.lm2`), and their runners are not in `lmx-dev/kernel-3/tests/`. Finder found no run line;
   examples (Mac) knows no working `.lm3` program and no door for files. Opus is the one to ask about the status of LM3.
2. The doors. Each missing one is listed in the table below, with the reason it is missing.

## The list

Columns: the need (what `reference_python.py` does), whether the book has it (path:line), how it would be written, what is
missing, and the shortest program that would show the gap. None of the programs was run.

| # | Need | In the book or kernel? | How it would be written | Missing | Shortest program (not run) |
|---|---|---|---|---|---|
| 1 | The program's entry and its arguments: `sys.argv[1]`, optional `fix` | Entry: `html/LMX_semantics.en.md:96`, `:3584` (R0 is the entry method). Arguments: a record in `lmx-dev/kernel-3/kernel/stub.lm2:~330` | `R0` as the entry method | Reading an argument: no form in the book | `R0`, `run:` reads argument 1 and returns it |
| 2 | Path join and the file's presence (`m.parent / e["path"]`, `is_file()`) | Literals: `html/LMX_grammar.en.md:212-286`. No path door found | — | Path join, presence test | — |
| 3 | Read a file's bytes | No file door in the book; the only output door is `door.tell` (`lmx-dev/libraries/door/README.md:46`) | — | File read: door absent | — |
| 4 | Decode the manifest as UTF-8 text | No form | — | Text decoding: absent | — |
| 5 | Parse the manifest JSON (`files` list, `path`, `sha256`, `bytes` or `size`) | `lmx-dev/libraries/door/json/values.lm2` encodes LMX fields to cJSON; it does not parse. Field access by name: `door.field\read` (`lmx-dev/libraries/door/README.md:20-25`) | field access only | JSON parse: absent | — |
| 6 | sha256 of a file's bytes (`hashlib.sha256`) | `lmx-dev/libraries/crypto/crypto.lm2:10` (`sodium:`), `:17-19` (`sodium_init` only) | `sodium:` door call | sha256 / hash: not in the door. Door absent | `R0` calls `sodium` for sha256 and returns its result |
| 7 | Compare the hash and the byte count with the stored ones | Equality and inequality: kernel uses `!=` (`stub.lm2`, `if: canonical != 0`) | `if:` | — present | — |
| 8 | Loop over the 2362 entries | `while:` used throughout `lmx-dev/kernel-3/kernel/*.lm2` (no book line taken) | `while:` | — present (by the kernel) | — |
| 9 | Branch on stale or not, and on `fix` | `if`, `else`, `return` at one level: `html/LMX_semantics.en.md:1388` | `if:` / `else:` | — present | — |
| 10 | The `fix` step: find the hash, find the `{` before and the `}` after, replace the hash and the count, count occurrences | No high-level string operations. Low-level only: `Memory\text\measure`, `Memory\left_right_count\compare` (kernel) | — | Find, count, replace, slice: absent | — |
| 11 | Integer as decimal text (`"bytes": 24261`) | Not found | — | Integer to text: absent | — |
| 12 | Write the manifest back (`fix`) | No file door | — | File write: absent | — |
| 13 | Print one line to standard output | `door.tell` (`lmx-dev/libraries/door/README.md:46`); whether it reaches standard output is not verified | — | Uncertain | — |
| 14 | Exit code 1 when stale, 0 otherwise | `return: int` (`lmx-dev/libraries/door/README.md:46-50`); whether it becomes the process exit code is not verified | — | Uncertain | — |
| 15 | Choose files by platform (the script uses `pathlib`, so it is platform-neutral) | Not in the book; only `platforms` of the program (`stub.lm2:316-318`) | — | Platform file access: absent | — |

Absent doors, in short: sha256, file read, file write, folder listing (not needed by this script, which reads the manifest's own
list), argument reading, JSON parse, string find and replace, integer text, platform file access. Each is a kernel item of its
own; the script itself is the cheap part.

## Time

Python reference (WSL python3 3.10, 2364 files, 78 MB, a manifest of 2362 entries), kept under `baseline/`:

- start of the interpreter alone: 19 to 78 ms when the machine is quiet; 370 ms at load 22
- a whole run on the clean tree: 431 to 518 ms (one outlier at 4316 ms under load)
- so the script's own work is about 0.4 s

LM3: not measured, because it does not run.

## Equal output, byte for byte

Python output on the three states, kept in `baseline/`:

- clean: `spec manifest stale: 0 []`, exit 0 (`python-clean.out`)
- stale (one line appended to `ARRAY_EXPRESSIONS.en.md`): `spec manifest stale: 1 ['ARRAY_EXPRESSIONS.en.md']`, exit 1 (`python-stale.out`)
- after `fix`: `spec manifest stale: 1 [...]`, exit 0 (`python-fix.out`); the manifest's real change is two lines of one entry,
  `bytes` 24261 to 24291 and the `sha256` of `ARRAY_EXPRESSIONS.en.md`; `fix.diff` shows them with their context
- after `fix`, checked again: `spec manifest stale: 0 []`, exit 0 (`python-after-fix.out`)

LM3 output on these states: none.

## What is needed to go on

1. The command that runs an `.lm3` program, or agreement on which mode of the LMX tool runs it.
2. The doors, in an order chosen by the team: sha256 (`crypto.sodium`), file read and write, argument form, JSON parse,
   string find and replace, integer text, platform file access.
3. Then the program: `docs_spec_manifest.skeleton.lm3.txt` in this folder gives the step order with the form or the gap of each
   step. It is a plain text skeleton, not an `.lm3` file, so the repository checks do not read it as a program.
