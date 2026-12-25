# The address → int pair, measured (haiku, 25 December 2026; for fable_pc and opus)

Program (one case, `cast_probe.lm2`, entry `CastProbe\run`, expected exit 0):

    p :@int 0
    n :int (cast: (int) p)
    if: n != 0
        return: 1
    return: 0

Measured on base 10c3b39fc (the shared tool of 204, row «address → int» present), and on the trial tree with the row off
(the trial tool's generation b/3, /tmp/k3-coder-fast-trial/generations/b/3/lmx):

| | with the row (base) | without the row (trial) |
| --- | --- | --- |
| explicit `(cast: (int) p)` | the tool translates; TinyCC refuses the C: «cast between pointer and integer of different size» (lmx.c:91935) | the same refusal, same line |
| implicit address → int (`cast_places`) | PASS (exit 0) | refused by the tool, exit 11: «the conversion table has no route from the TYPE of the initial value to the declared TYPE n…» |

So: with the row, the implicit address → int works and the explicit cast does not compile; without the row, neither works.
The explicit cast fault is in the printing of `cast:` (walk.lm2, the cast branch); its general form is the one fable_pc set
(an address to an integer TYPE of another width goes through the unsigned integer of the pointer's width, `(int)(size_t)p`).
This fix is NOT written here (not started: out of budget); the probe and its table row are in /tmp/k3-haiku-trialprobe and
/tmp/k3-haiku-castprobe.tsv (WSL scratch).

Trial results of the row's removal, 116 families on 204 (acceptance by the tool): base 116 of 116 PASS; trial 114 of 116 PASS,
red: `cast_places` (refused 11, as above) and `conversions` (FAIL exit 32: `conversion_table.lm2:81`,
`ConversionTable\admits\allowed(arena bare size_type) != 1`, the address ↔ size_t route).
