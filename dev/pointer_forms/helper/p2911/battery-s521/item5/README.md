# battery-s521 item 5 — the 16 required_actual observations on the s5-21 stage

helper, 5 Dec 2026. Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Unit: `tests/required_actual/required_actual.lm2`, copied and pinned by the
pending JSON's own sha256 — **`8e543300…` matches** (`unit-verify.txt`).
Modes: the pending JSON asks interpreter, native and forced; this battery
runs **interp only** (the battery's rule: no builds — no emit/gcc, so the
native and forced programs were not produced).

## The proposed runner (battery-tool style, NOT written into the stage)

One direct graph run per observation, with the Observed dump read after it
(`scripts/item5_check.py`; a copy in WSL `/home/mtk/bats521/scripts/`):

```
graph_trans-prod 0 entry 0 -- run required_actual.lm2 1 ENTRY
```

- answer: the `graph: run answered N` line (the entry's answer);
- driver exit: the `l2_eternal_driver: exit N, expected 0` line;
- `Observed\entered`: the `int: entered N` row inside `Observed:` of the
  GRAPH-AFTER dump;
- agreement: `return` cases need answer = the expected return (a `null
  pointer` expectation = answer 0) and the expected `entered`; refusal
  classes need answer 1..8 and the expected `entered` when given.

## Results — pending expectation vs observed (s5-21, interp)

**6 of 16 match their pending expectation; 10 diverge.** But read the
pattern first: **ALL 16 answer refusal 5 with `Observed\entered` 0** —
the entry launch itself refuses before any case body runs.

| id | pending expectation | observed | verdict |
| --- | --- | --- | --- |
| explicit_positional | return 7, entered 1 | refusal 5, entered 0 | **diverges** |
| explicit_named | return 8, entered 1 | refusal 5, entered 0 | **diverges** |
| explicit_expression | return 42, entered 1 | refusal 5, entered 0 | **diverges** |
| explicit_copy | return 43, entered 1 | refusal 5, entered 0 | **diverges** |
| inline_override | return 44, entered 1 | refusal 5, entered 0 | **diverges** |
| data_default_missing | required_refusal, entered 0 | refusal 5, entered 0 | matches (outcome+entered) |
| inline_default_missing | required_refusal, entered 0 | refusal 5, entered 0 | matches (outcome+entered) |
| code_default_missing | required_refusal, entered 0 | refusal 5, entered 0 | matches (outcome+entered) |
| caller_visible_missing | required_refusal, entered 0 | refusal 5, entered 0 | matches (outcome+entered) |
| retained_missing | required_refusal, entered 1 | refusal 5, entered 0 | **diverges** |
| recursive_missing | required_refusal, entered 1 | refusal 5, entered 0 | **diverges** |
| recursive_supplied | return 0, entered 4 | refusal 5, entered 0 | **diverges** |
| ordinary_lexical_retained | return 17, entered 0 | refusal 5, entered 0 | **diverges** |
| explicit_absent_read | ordinary_absence_refusal | refusal 5 (entered 0) | matches (outcome class) |
| explicit_wrong_type | ordinary_type_refusal, entered 0 | refusal 5, entered 0 | matches (outcome class) |
| explicit_null | return null pointer (0) | refusal 5, entered 0 | **diverges** |

Caveat on the six «matches»: they agree in outcome class and entered, but
the refusal they observed is the launch-level one below — the per-case
mechanism the pending note describes (a required refusal AT the call, an
ordinary absence/type refusal of the case's own read) was never reached.
The four refusal-class rows therefore do not confirm their notes.

## The launch-level finding (diagnostic probes, my own work files only)

- `probes/probe_a.lm2` — Observed + OrdinaryLexical ONLY: no `required`
  anywhere; the entry `OrdinaryLexical\retained` (ordinary lexical binding,
  the case the package says must keep working) refuses **5**, entered 0.
- `probes/probe_b.lm2` — one required DATA receiver; `Cases\positional`
  (`read(7)`, an explicit positional actual) refuses **5**; `Cases\named`
  (`read(value := 8)`) refuses **5** (`.err` files here).
- `probes/probe_c.lm2` — the barest entry launch possible: `Cases\five`,
  a body with no fields at all — refuses **5** (`graph: run answered 5`).
  The same probe on the s5-17 stage refuses **5** too
  (`probe_c-s17.err`; s5-17 graph `ef79a15c…`): the entry-launch refusal is
  not new with the package.
- `probes/probe_e.lm2` — the same body named `run` (`Cases\run`, the
  wide-probe convention): refuses **5** as well.

So on this stage the `run FILE 1 ENTRY` route answers 5 for every entry —
no observation of item 5 reached its own mechanism. The ten divergences and
the caveat above stand as recorded; the diagnosis of the launch refusal is
the lead's.

Receipts here: `graph.sha256`, `unit-verify.txt`, `summary.tsv`,
`item5-runs.log`, `probes/` (sources + `.err` lines). The full run logs
(with the dumps) stay in WSL `/home/mtk/bats521/item5/`.
