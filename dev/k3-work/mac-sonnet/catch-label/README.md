# catch-label (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 214; changes `walk.lm2` only. BASE: the main it was proven over.

Where a method's statements before its closing `catch:` leave on every way (`return`, `throw:`, a block, an `if:` closed by `else:`)
and every handler leaves, the translator writes neither the jump past the handlers nor the label after them. It cannot tell in other
shapes and then writes as before.

Row: `ACCEPTANCE-ROWS.tsv`, test `kernel-3/tests/catch_returns.lm2` (both ways asked, two shapes).

Proven on macOS, together with `../second-count-3`: generations equal, interpreter_check 0 failed, MAIN SAME, `catch_returns` 0,
113 of 113 refused_* and interpreter_* rows, the own count without a wrong value.

Not checked: that `lmx-dev/libraries/wwm` and `docs/com.mtk.map` build once their closing `return: 0` lines are taken out. The lines
are still there; take them out after this is in.
