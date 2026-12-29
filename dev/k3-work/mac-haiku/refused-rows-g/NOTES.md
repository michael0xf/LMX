# refused_rows_g: notes (partial, paused)

Status: NOT finished. The coordinator (mac-haiku) paused new window runs (release 233J). Files are written; no run has started since the pause.

## Done

- The ten `ask` sources of `lmx-dev/kernel-3/tests/refused_rows_g.lm2` are decoded: `\"` gives `"`, `\\` gives `\`, `\n` gives a newline, other pairs `\X` are kept. All ten have N = 11.
- Probes: `probes/<name>.lm2` (10 files), copied to `build/mac-haiku/plan70/gen233d/sources/tests/` (no name clash, nothing overwritten). Table: `PROBE-ROWS.tsv`.
- Run `build/mac-haiku/refused-rows-g/probe1` (window, `--jobs 2`, exit 0): 10 of 10 PASS by number (exit 11 each).
- Run `build/mac-haiku/refused-rows-g/probe2` (same, `LMX_KEEP=1`): 10 of 10 PASS by number.
- The full rule texts are NOT on disk. In `dev/k3-work/mac/mac_acceptance.sh` the function `result` calls `mac_trim` for a PASS row; `mac_trim` removes `tool.out` and `told` of that case whatever `LMX_KEEP` says. `probe1/<name>/` and `probe2/<name>/` keep only `result.tsv`.

## Table

| name | N | old words (from the test) | new words |
|---|---|---|---|
| array_other_axes | 11 | the Array does not take that shape: its written extents and the source's differ a | not received |
| array_shape_contradicts | 11 | the Array does not take that shape: its written extents and the source's differ a | not received |
| refused_array_declared_shorter | 11 | an Array of a written shape takes exactly the count of its extents wide | not received |
| refused_array_input_shorter | 11 | an Array of a written shape takes exactly the count of its extents a | not received |
| refused_unset_void | 11 | the local is read before anything gives it a value missing | not received |
| refused_unset_locals_65 | 11 | the local is read before anything gives it a value v64 | not received |
| refused_valueless_path | 11 | the place has no value to be read: it is declared without one (LMX_semantics :3522) a | not received |
| refused_valueless_path_declared | 11 | the place has no value to be read: it is declared without one (LMX_semantics :3522) a | not received |
| route_scalar_into_array | 11 | the conversion table has no route from the TYPE of the initial value to the declared TYPE y | not received |
| route_array_as_pointer | 11 | an Array is no pointer to its element: the address of the element is written, @x[0] x | not received |

## Still to do (needs the window)

1. Full rule text of each probe. Table `PROBE-ROWS-FULL.tsv`: the same rows with the words `zzqx-no-match-probe` after the number. Such a row is FAIL, and `result` calls `mac_trim` only for PASS, so `tool.out` stays in the case folder and the full text is read from there. Run it only when the coordinator allows.
2. Build `refused_rows_g.lm2`: only the ten `words` arguments change to the texts found; everything else byte for byte.
3. Copy it to `build/mac-haiku/plan70/gen233d/sources/tests/refused_rows_g.lm2` and run `FINAL-ROW.tsv` through the window into a new OUT. Expected: result 0 and no `the first row that differs` line.
4. Fill in the OUT of the final run and its result here.
