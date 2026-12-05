# Registry converter plan (design §Step 4) — today's header text → the registry unit

helper, 5 Dec 2026 — a plan for coder's review; NO code until the ok. Request ID:
CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## On what to write it

A machine module of the line (`l2trans --library --machine converter --header …` → the L1 →
l1trans → C → the binary; the same route as every tool unit). The rule says L2; the converter
is L2 code in the s5 layer (`dev/pointer_forms/sonnet/s5/src/l2src/registry_converter.lm2`),
translated and compiled once per host, then run over the header files. Alternative considered
and rejected: hand-writing the 49 units mechanically (the transformation is regular but 49
files × the error risk = worse than one small program); a python script (not L2 — against the
author's directive).

## Input / output

- Input: the today's header text — the `.h.lm1` snapshots (the exact bytes the seed bases hold
  and the builds re-emit; e.g. `seed/linux/base/src/l2src/lmx_arena_blocks.h.lm1`).
- Output: the registry unit `dev/pointer_forms/sonnet/s5/src/l2src/<stem>_abi.lm2` in the tree
  style (the form of coder's reference `step1/probe_units/lmx_arena_blocks_abi.lm2`): the
  header comments as L2 comments; `include:` lines as-is; the `define:` lines → the
  `define.value` table; the `fnptr:` lines → the `fnptr:` records (the formals as fields, the
  `return:` line); the `struct:` … `end:` blocks → the `layout:` records (the fields in the
  written order); the `prototype:` fn: lines → the bare `fn:` strings; the receiver calls
  `sys\c\define:` / `sys\c\fn:` / `sys\c\layout:` / `sys\c\prototype:` at the root in that
  order (the twin's section order).

## The parse

The five forms are line-oriented with fixed heads — a small line reader in the converter:
`include: "…"`; `define: NAME VALUE…` (the value = the rest of the line); `fnptr: NAME (…)
RET` (one line — parse the formals/return into the record's fields); `struct: NAME` … `end:
NAME` (the fields between = the lines `TYPE NAME` with the depth stars, the const prefix, the
array suffix — carried as written into the layout record's fields); `prototype:` …
`end: prototype` (the `fn:` lines carried as written). The comments (`# …`) carried as L2
comments before the records they precede. Nothing else in today's headers (verified on the
lmx_arena_blocks twin).

## The verification

Per converted unit: `l2trans --library --machine <stem>_abi --header <twin> <unit> convert
primitive` → the twin; `cmp <twin> <input .h.lm1>` — BYTE-EQUAL = the converter is correct
(the same test the candidate runs at scale). Before that: my unit text vs coder's reference
(`step1/probe_units/lmx_arena_blocks_abi.lm2`) — the semantic comparison (the records, the
fields, the defines, the fns equal); the text may differ in the table-column spelling — the
BYTE authority is the twin diff, not the unit text.

## The first batch

lmx_arena_blocks: the input = its `.h.lm1`; my unit vs coder's reference (the semantic
comparison); the twin diff = byte-equal; then the same route per header in the batch order of
l1-constants-plan (the defines first) — the batch candidates from l1-constants-plan.md §batches.
