# Methods nobody calls: kernel 214 → kernel 216 (helper, 25 December 2026)

## Rule for the next removal (Opus's ask, five lines)

1. Remove a method only when no caller remains in the tool (as a call, as a quoted name, as `object\method(`) and none in kernel-3 tests, programs, lmx-dev/libraries and docs/runtime_server; finder's four-column table is the check.
2. A refusal names the form where the translator stopped, not always the missing method: find the guilty row by putting methods back (`apply_all.py`, skip arguments), never by the name alone.
3. Remove on a COPY of the tree (`apply20.py`, or `apply_all.py` with `remove_methods.py`), never on the shared checkout; equal generations alone do not prove a removal.
4. A candidate is judged on its own tree with its own tool: the sharp cases first, then the whole table (`acceptance_by_tool_wsl.sh` with no case list) through `room_wsl_q.sh`, only when Opus calls it.
5. The patch stays in your folder until Opus publishes the kernel commit; a helper never pushes a kernel tree.

## Judgement of the twenty candidates (25 December, 14:50)

- Base: kernel 216 without removals (Opus's `/tmp/k3-tree-opus-t240`). The twenty candidate removals (`apply20.py`) applied to a copy, `/tmp/k3-helper-217/cand20`: 13 files, 20 blocks.
- Generations of the copy: GENERATIONS EQUAL (product 3 equal to product 2; `b/3` and `b/4` identical).
- The twenty sharp cases (the 20 REFUSED lines of the t241 trial) on the copy with its own tool (`b/3`): 20 of 20 PASS; 0 refused, 0 not built by TinyCC. `deadline_expiry` expects the abort (exit 134) and passes.
- The whole table is not run: Opus's call, after the evening go.
- Status: the twenty remain a proposal for 217 until the whole table passes.

> **STATUS: WITHDRAWN. Do not lay any patch from this folder.** The 46 removals were checked only by generations,
> and equal generations show only that the TOOL does not call a method. The kernel's text goes into every PROGRAM,
> and the programs, tests and forms the translator writes for them call methods the tool never needs.
>
> Verified refusals in Opus's trial t241 (all 46 removals on 216): 22 cases hold `a form is not written yet` in their
> `tool.out`; the `tool.err` files are empty. Refused names that are removal rows, with their refusal lines: `watch` 9,
> `stages` 8, `allocation` 8, `fields` 4, `bind` 3, `exit` 1. Refusals whose names are not removal rows, not yet
> explained: `array_library_array <x>` and `an Array actual ...` (the removed method behind them is not identified),
> and `graph_place_read base|text|file` (4 lines; no removal row carries these names).
>
> A right list needs, for each method: (1) no caller in the tool; (2) no caller in lmx-dev/kernel-3/tests, programs,
> lmx-dev/libraries and docs/runtime_server; (3) its name not written as text in the translator; (4) a whole acceptance
> table green without it. Finder's four-column check (RIGHT-LIST-CHECK-20261225.tsv): 21 rows are clean on all four
> columns; `watch` is one of them and is refused by the trial, so 20 remain candidates: rows 13, 15, 17, 27, 29, 40, 41,
> 42, 52, 56, 57, 58, 59, 69, 80, 83, 95, 97, 98, 100. Condition (4) for the sharp twenty passes on their own tree (20 of 20, below); the whole table is not run yet.
> Until the whole table passes, the twenty are a proposal, not a removal.

Base: kernel 214, commit 94b9d978d. Source of the candidates: finder's sweep
(dev/k3-work/finder/UNCALLED-214-REFS-20261225.tsv, 96 rows: 77 NO-REF, 19 REF; the file column
comes from dev/k3-work/finder/UNCALLED-20261225.tsv, same row numbers).

## Result

| | rows |
| --- | --- |
| removed (kernel 216) | 46 |
| kept: the translator names a call to it | 31 |
| kept: a reference is found by the sweep (REF) | 19 |
| total | 96 |

Removed source: 24 files, 384 lines, 21 899 bytes (21.4 kB) of `.lm2`.
Generated C of the tool (generations/b/3/lmx.c): same size, 5 150 775 bytes. Only the stamp line
changes: `/* text <size> <hash> 713 <hash> */` (the size of the kernel text, 4 770 291 → 4 750 466).
The removed methods are not emitted into the tool's C.

Every row with its decision, and for each kept row the call that the translator named and the round
it was found in: MANIFEST.tsv (columns decision, reason, named_call, named_in_round).

## How the set was reached

The sweep (finder) looked for full paths `Module\group\method`, bare names inside the same group, and
addresses `@(...)`. A call by name on an object, `object\method(...)`, is not in that form, so the sweep
missed it. The generations check is the real test: the translator walks every method and names each
call to a removed one (`a form is not written yet: call_method <name>`, with the caller's place).

| round | removals | named by the translator, put back |
| --- | --- | --- |
| main-1 | 66 | create, scheduler_open, publish, fill, put ×2, next, waiting, owned |
| main-2 | 57 | fields, handlers, named, preserve, create, order, append_chains, matches |
| main-3 | 49 | append_reserves, publish, scan, expand, fence_line, among, series, append |
| main-4 | 41 | follow, append (retention) |
| main-5 | 39 | find |
| main-6 | 38 | none: GENERATIONS EQUAL |
| hand-1 | 11 rows with several headers | associations, scan |
| hand-2 | 9 | reserves |
| hand-3 | 8 | none: GENERATIONS EQUAL (the final set, with main-6: 46 removals) |

The eleven rows whose label heads several lines are removed by the name of their parent group
(`hand_rows.py`): 8 removed, 3 kept (associations, reserves, scan).

## Files in this folder

- `remove_methods.py`: removes one method block by its header line; refuses a label that heads two
  lines unless a parent group is given; keeps CRLF.
- `make_components.py`: builds `components/<file>/apply.py` and MANIFEST.tsv from the sweep, checking that
  each label heads one line on kernel 214.
- `components/*/apply.py`: the 34 components of the first build (66 removals).
- `apply_all.py <tree> [file|label ...]`: applies all components in one run; the arguments put methods back.
- `hand_rows.py`: the eleven rows with several headers, by parent group (8 are in the final set).
- `run_components.sh`: the component-by-component runner, stopped after the first hour (it would take ~3 h).
- `kernel-216-over-214.patch`: the final set as a patch over 214 (729 lines; `patch -p1 --dry-run` on a
  clean copy: ok). Over kernel 215 it is made when 215 is published, and checked with one generations run.
- `kernel-216-over-215.patch`: the same 46 removals over kernel 215 (fd4d6a9c3), 729 lines; `patch -p1 --dry-run`
  on a clean 215 copy: ok. Generations of the 215 copy: GENERATIONS EQUAL on the first run, no refusal; generated C
  5 198 412 bytes before and after, only the stamp line differs.
- Windows and macOS: the C is one for every platform; its branches (`_WIN32`, `__APPLE__`) are in the C itself
  (seed/linux/lmx.c). The Windows link check, `sh tools/lmx_dev/win32_check.sh <log> kernel=<C>`, compiled and linked
  the generated C of the 215 copy with the 46 removals: `win32: 1 programs compiled and linked, not a word`; the untouched
  215 gives the same line. The generated C holds 39 `_WIN32` and 7 `__APPLE__` lines. No cross compiler for macOS here:
  mac's translation of the 215 copy is the macOS proof (asked on 25 December). Also, no removed name is called inside an
  `os: win` or `os: mac` branch of any .lm2 of kernel 215 (41 distinct names, scanned by indentation).
- `MANIFEST.tsv`: the 96 rows.

## Not done

- Acceptance cases were not run: the check is the generations only, as asked. A method used only by a
  program or a test is not caught by it.
- Two kept rows have a caller that the translator did not show: `builder.lm2 put` (round main-1, the tenth
  refusal) and `types.lm2 matches` (round main-2). They stay kept; the caller is to be found.
- The patch over 215: waiting for the commit of kernel 215.
- The test-text changes of the catalogue tools (nine points, commit 1f37150b0) are a separate change, not
  part of kernel 216.
