# К26 value-layer facts — the a1–a3c probes (helper, 5 Dec 2026)

The probes that tried to hold and print the fence4 VALUE `hello` (not its length) in the
compiled-image shape. Sources in `build2\coder-probes\win-battery-logs\d96\probes\`; the full
records in `battery-win-s515r2\item3-d96-hosted\README.md` (§ item6's executing shape). One line
per probe, the refusals verbatim:

- a1 — a `[5]char` field in the Observed record (`d96_observed_array.lm2`; the declaration
  alone as `d96_observed_array_decl_only.lm2`): refused at the graph build on BOTH hosts —
  `graph: build answered 2` (check exit 1); the `[5]char` field cannot sit in the Observed
  record at all.
- a2 — a `[]char` field in the Observed record, the admission form
  (`d96_observed_slice.lm2`): the graph build passes; the NATIVE emit refuses —
  `graph: emit answered 2` (emit-check exit 1); the FORCED run exits 1 with
  `lmx: R0 was stopped: its turn failed` and the GRAPH-AFTER Observed record UNCHANGED —
  `Observed: ([]char: s [])` (the assignment of `""""hello""""` does not land). Identical on
  Linux.
- a3 — five int places holding the decoded bytes (`d96_observed_ints.lm2`: the body
  `s: [5]char 0 0 0 0 0` / `s := """"hello""""` / five element reads into the Observed ints):
  emits in both modes on both hosts; every leg stops at the root door (`lmx: R0 was stopped:
  its turn failed`); the AFTER dump keeps all `c0..c4 0`.
- a3b — the series→array assignment isolated (`d96_observed_ints_assign_only.lm2`:
  `s: [5]char …` / `s := """"hello""""` / `shared\Observed\n := length(s)`): the forced run
  exits 1, R0 stopped — the assignment ALONE stops the forced interpreter.
- a3c — the element read isolated, ordinary quoted (`d96_observed_ints_elem_only.lm2`:
  `chars: [3]char …` / `chars := "abc"` / `n := length(chars)` / `a0 := chars[0]`): the
  Windows forced run exits 1, R0 stopped.
- control — the exact item6 source (`strings2-cases\str3c_fence4.lm3`, the length probe):
  forced runs clean on BOTH hosts (exit 0, `int: n 5`) — the length observation works where
  the value reads stop.

The К26 reading: the value layer (holding a decoded string value, reading its elements) has no
path on any route today; the length observation works. These probes are the boundary material
for the value-layer stage.
