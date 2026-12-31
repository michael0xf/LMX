# BLOCKER: the linux-s5-12 tool's parser-suite and parser-bounds segfault (D-104 scan loop)

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13. Helper, 5 Dec 2026. Read-only runs, no build, no lock.

The `parser-suite` op of the linux-s5-12 stage tool (`opus-linux-s5-12-tool01/lmxtool-tool.exe`,
sha256 `30f517338d82635e…`) dies with SIGSEGV on the first case that has a case directory written.
`parser-bounds` dies the same way (it calls the same reader). Zero cases complete the run; with the
linux-str08 stage tool (`577f41a5d931d81b…`) the same command over the same snapshot and the same
s5-12 graph completes (556 cases). The s5-12 tool also crashes when it drives the str08 graph, so the
fault is in the tool, not in the graph.

## Reproduction (one case)

```
lmxtool-tool.exe 0 entry 0 -- parser-suite REPO GRAPH exp1.json OUT   # exp1.json = one row
```
rc 139, `Segmentation fault (core dumped)`. The case directory `OUT/0` is written first: `stdout`
holds the correct tree (`case0-stdout-expected-match.txt`), so the parse itself is fine. The crash
comes in the post-run reader. `report.tsv` stays empty (the row is buffered and lost).

## Where it crashes

SIGSEGV, `si_addr=0x20`, `SEGV_MAPERR` (`segv-backtrace.log`, LD_PRELOAD backtrace shim; no gdb on
this WSL). Resolved frames: `memcmp` (libc) called from `parser_output` ← `parser_case` ←
`parser_suite` ← `tool_main` … `main`. strace shows the last successful step is the read of
`OUT/0/stdout` (128 bytes), the crash immediately after.

## The defect

Generated C (`opus-linux-s5-12-tool01/lmxtool.c` line 43858), the D-104 by-length tail scan:

```c
l2_t19 = ((memcmp(((((void *)((* l2_t27))))), "l2_eternal_driver:", 18U) == 0)) != 0;
```

`l2_t27` is `&text[at + 1]`; `(* l2_t27)` is the BYTE at that address, and the cast turns that byte
value into the pointer handed to `memcmp` — for the first `\n` followed by `l` the pointer is `0x6c`,
and the libc compare faults at the near-NULL page (`0x20`). The twin defect is one line below, where
the same idiom casts the byte into the `tail` pointer (`tail := (cast: (@) (text[at]))`).

Authored source: `dev/leaf_writer/opus/l1/tree1c/tools/suite.lm2`, `parser_output`, lines 1676–1677:

```
if: (text[at] = 10) && (c.memcmp((cast: (@) (text[at + 1U])), "l2_eternal_driver:", 18U) = 0)
    tail := (cast: (@) (text[at]))
```

`text[at + 1U]` is a read of the char; the address form is `@ text[at + 1U]` (as the same file uses
in `file_read(path, @ raw_count)`). The str08 generation of the same function has no scan loop at all
(it used `c.strstr`), which is why the str08 tool runs the suite to completion.

Introduced by the D-104 change (the suite reads the tool's output by length) in the generation built
from HEAD 72f887cf2. Two consequences: every `parser-suite` case crashes the tool after its run, and
`parser-bounds` (the same `parser_output`, see `s512tool-parser-bounds-segv.log` in item3) dies on
its first case.

## What still answers (this request)

- The s5-12 GRAPH is fine: the direct `p0` runs match every expectation, including quotes_nul
  (see `quotes_nul_d104_emulation.txt`: raw stdout 119 bytes with 1 NUL, cut by length to 81,
  expectation 81 — exact).
- The str08-lineage tool drives the s5-12 graph through all 556 cases:
  `suite-via-str08tool-s512graph/report.tsv` — 556 cases, 10 red (the nine known + quotes_nul, the
  red only because that tool still cuts at NUL, the pre-D-104 reader).
