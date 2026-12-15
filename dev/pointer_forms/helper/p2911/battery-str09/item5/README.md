# battery-str09, item 5 — the twelve S14 controls + the coder additions

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Probes: `../../strings2-cases/str2_*` (generator
`gen_battery_str09_probes.py`; byte-exact LF files; str2_zero_byte*.lmx hold a
literal code 0 byte and need `-text` when committed). Twelve per
STRINGS-2-PLAN.md S14 + the coder additions (fence trailing spaces/tabs; empty
body `===\n===`; an LF file whose first empty body line is CRLF; single CRs as
breaks; a CRLF block with bare-LF breaks adjacent to the fences) + two
contrast extras (str2_backslash_ord, str2_zero_byte_length). Every probe
parsed on the s5-14 graph identically except the deliberate str2_unterminated
(parse error 4 at 1:8) — checked before the candidate runs.

Runs: one `graph-check` per probe on the str09 stage (three routes per call),
`/home/mtk/bat9/item5/runs/`; `summary.tsv` (one row per probe, fields read
from the runs' own files); key logs under `logs/`.

## Result (AS-IS)

- str2_unterminated: `build answered 2` with `1:8: unterminated python-like
  string literal` in all three routes — the pinned refusal, no effects.
- str2_name_contract (O4): `build answered 2` with NO diagnostic text (direct
  rerun confirms) — the raw-series-named part is refused at build. Recorded.
- Every c.puts-based probe: interp `graph: run answered 3`; native and forced
  emit+compile (single-line values) and the run stops `R0 was stopped: its
  turn failed`. THE PLAIN CONTROL DOES THE SAME: `entry_puts_hello.lm2`
  through the identical invocation (`route-controls/entry_puts_hello-native/`)
  answers 3 / stops R0 — the refusals are the routes' root/door properties,
  not strings-2 answers. A kernel-only root program (`length` probe,
  `route-controls/kernel-only-root/`) runs CLEAN (42 checks, 0 roots,
  exit 0) — pinpointing the interpreted root's C door as the blocker.
- The multi-line block probes (all six block-shaped ones): the native AND
  forced routes stop at `l1trans parse error 19: unescaped newline in string
  literal` — no image, no run (the item 4 finding; the emitted word rows in
  `summary.tsv` carry the atoms with the fences and correct lengths).
- **D-96: `hello` is NOT observed on any route reachable here.** The emit-5
  refusal of the fence4 FIXTURE is its `return: 0` shape, not the strings:
  `route-controls/fence4_plain_return*` (identical program with plain
  `return`) emits, compiles and links, while `fence4_valued_return*` answers
  `graph: emit answered 5`; s5-14 answers the same 5 on the same fixture
  (see item 6 logs). D-96 stays open pending a route that reaches the print
  (the Windows harness pass).
