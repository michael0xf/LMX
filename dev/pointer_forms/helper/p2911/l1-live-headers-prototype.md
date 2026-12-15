# §4 PROTOTYPE — the header-to-L2 experiment (helper, 5 Dec 2026)

Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. Read-only + /tmp scratch; the stage
linux-s5-15 untouched. Separate file from l1-live-headers-shape.md (the parallel-write rule).

## The candidate and what it turned out to be

- `parser_scan_port_l2.h.lm1` (15 lines) — coder's first candidate — is NOT hand-written: the
  build emits it (`decl_parser_scan_port_l2`, tools/build.lm2 :4871, called at :2213); the
  seed/base copy = the build's output snapshot; no line source predefs it. Already L2-driven —
  nothing to migrate.
- `lmx_process_deadline.h.lm1` (43 lines, the seed base) = a TRUE hand-written header:
  `predef: "l2src/lmx.h.lm1"` + the ruling comments + a C-record declaration
  (`struct: LmxProcessDeadline` — four fields: two void pointers, unsigned, int) + a
  `prototype:` block (two fn declarations). Consumed by its OWN unit
  (lmx_process_deadline.lm2 :1 predefs it) and lmx_platform.lm2 :2. The unit DUPLICATES the two
  wrapper signatures (its own fns) and calls the platform externs via `c.` (resolved at C level
  through the platform's GENERATED header — the platform has no hand-written header).

## The experiment (stage linux-s5-15, feh01 6ace9408, cwd = stage src, /tmp outputs)

The unit's wrappers are already L2 — the question was the RECORD: can the unit declare it so
`--header` emits an equivalent header?

| variant | record form | result |
| --- | --- | --- |
| v1 | the L1 form verbatim: `struct: LmxProcessDeadline` / `@: void event` … / `end: LmxProcessDeadline` | refused `:7:1: end target does not match close target` (frame=struct) |
| v2 | the same with a bare `end:` | refused `:7:1`, frame=struct |
| v3 | the L2 pointer field form `@void: event` / `@void: thread` … | refused `:3:1` (frame=struct) — the `struct:` OPENER is not an L2 unit-level declaration at all |

All three refused at the struct frame; the fn wrappers and the c. extern calls parsed fine.

## The finding

`struct:` has NO unit-level declaration form in L2 today: the C-record declaration (a fixed C
layout — void*/unsigned/int fields — an ABI artifact, not an L2 graph Structure) is NOT
expressible. The header class cannot migrate mechanically:
- the wrapper prototypes migrate trivially (the unit's own fns; `--header` emits them);
- the record needs either a NEW L2 form for C-layout declarations in machine modules (a
  grammar/frontend item — design/l1-to-l2 territory), or the header stays L1 under the
  transitional norm (L1_spec_en.md :8/:13).
The extern C functions need no hand declaration: the C-level resolution goes through the
PLATFORM's generated header (the c. call compiles against the platform unit's emitted decls).

The prototype answer to «механическая ли это работа»: NO for the record-carrying headers (the
kernel ABI class), YES for the prototype-only headers (the wrapper class — parser_scan_port_l2
proves the emitter pattern already works in L2 via build.lm2).
