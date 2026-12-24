# The dense int block in a Structure (haiku, 24 December 2026, for coder)

Six programs, one case each. Each returns 0 when its case holds. `rows.tsv` has their lines in the form of the acceptance table
(`case, test file, entry, expected exit, note`). The block is `int: a := 7, b := 8` inside the group `H` (the pattern of
`lmx-dev/kernel-3/tests/block_defaults.lm2`); each entry is `<Group>\run`.

Sources of the forms: LMX_semantics :274 (`S: int: x := 10, y := 20` gives the paths `S\int\x` and `S\int\y`), :2117 (`a[i]` selects an
element), 13.3 (`length(S)` is the immediate field or element count), and `array_assign.lm2` (`b[0] := 6`).

## Result on the shared translator (commit 0437c5044), Linux, TinyCC

| program | translator | result |
| --- | --- | --- |
| int_block_read_name | ok | exit 0 (expected 0) |
| int_block_read_bare | ok | exit 0 |
| int_block_write_name | ok | exit 0 |
| int_block_read_index | refused, exit 15: `a form is not written yet: path_other int` in `IntBlockReadIndex\run` | not run |
| int_block_write_name_read_index | refused, exit 15: `a form is not written yet: path_other int` in `IntBlockWriteName\run` | not run |
| int_block_length | ok, but the C does not build: `lmx.c:79893: error: lvalue expected`, at `(… ->length) != 2` | not run |

So: the read by name, the bare name in a method and the write by name work. The index on the named dense block (`H\int[0]`, `H\int[1]`)
is not written yet by the translator (the form `path_other int`). `length(H\int)` gives a C line that is not an lvalue. Both are for the
translator's side; the programs stay as they are, expected 0.
