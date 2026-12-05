# battery-str07, item 9 — the block text on the L1 route, N = 3

helper, 4 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## Programs

Four full `.lm3` programs in the data-description shape the stage suite itself builds (`doc:` at column 0, the
`===` opener at column 0, LF endings; written to `/home/mtk/bat/item9/`, copies here):

```
doc:
===
<BODY LINE>
===
```

with the body line `====` (item9_a), `===== tail` (item9_b), `=== tail` (item9_c) and the clean body `===`
(item9_d — the immediate closer, the value empty).

## Run

`lmxtool 0 entry 0 -- graph-check REPO STAGE BASE FRONTEND RUNTIME-DIR GRAPH-EXE OUT SOURCE EXPECTED 0 1 0`
(the rows_set.py shape, cwd = the stage; EXPECTED nonexistent — as in item 7, no `.expected` is authored for
these probes, so every GRAPH-CHECK verdict line reads FAIL on the comparison with the missing file; the builds
and runs themselves are recorded below). Tools: lmxtool-tool01, graph02, feh01, rt02 of linux-str07; light
single runs, no lock.

## The AFTER value lines, verbatim

| program | body | plan expectation | interp AFTER | emitted L1 (native `p.lm1`) | native run AFTER | forced run AFTER |
| --- | --- | --- | --- | --- | --- | --- |
| item9_a | `====` | `===` | `doc: ====` | `lmx_graph_word(l2_g, "====", 4U)` | `doc: ====` | `doc: ====` |
| item9_b | `===== tail` | `=== tail` | `doc: ===== tail` | `lmx_graph_word(l2_g, "===== tail", 10U)` | `doc: ===== tail` | `doc: ===== tail` |
| item9_c | `=== tail` | `=== tail` (M=N unchanged) | `doc: === tail` | `lmx_graph_word(l2_g, "=== tail", 8U)` | `doc: === tail` | `doc: === tail` |
| item9_d | `===` (closer) | clean → clean | `doc: ` (empty) | `lmx_graph_word(l2_g, "", 0U)` | empty | empty |

## Result (AS-IS)

- item9_c and item9_d match the expectation (M = N unchanged; the clean body closes the block cleanly and the
  value is empty).
- item9_a and item9_b DO NOT show the M > N → M − 1 shortening on ANY route reached here: the P0 tree keeps the
  raw body (by design, item 8's criterion), the L2 graph prints `doc: ====` / `doc: ===== tail` raw, the L1
  emit writes the raw word with its raw length (`"====", 4U`; `"===== tail", 10U`), and the emitted builder's
  run prints the same raw value. The general rule for the block text (`=` form) of plan item 2 («проверить
  общее сокращение длинных слов-ограничителей в блочном тексте») is NOT OBSERVED on the str07 graph route for a
  data-frame field. Recorded AS-IS for the lead.
- The data-only program answers `run answered 3` on the interp route (no entry to call) and the emitted builder
  stops R0 (its turn failed) — the same background behavior as the item 7 fixtures; the value lines above are
  from the graph prints and the emitted builder text, not from the run answer.
