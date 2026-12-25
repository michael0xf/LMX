# nil-omitted: `x = nil`, x an input of the method (e074)

`apply.py KERNELFOLDER` (walk.lm2), over 94b9d978d. A registered operator form alone gives `nil` for an omitted side (LMX_semantics, user operators); the translator writes no such form yet and no `nil` actual, so in every call it writes, `x = nil` is 0 and `x != nil` is 1. When either is written, this is the place that must ask the call.

Rows: `ACCEPTANCE-ROWS.tsv` here; and the row `nil_not_written` of the table changes from `refused:15 …` to `0`.

| case | translator | interpreter |
|---|---|---|
| nil_zero (0 is not nil) | 0 | refused: a name that no place of the method has is not interpreted yet |
| nil_explicit (open) | refused 15, name nil | not asked |
| nil_omitted_again (open) | refused 9, missing separator: the reader takes no `` `of`8 `` | not asked |
| e074 | 0 | refused: more arguments than the method has inputs |

macOS, over 94b9d978d, tools of the second step: the C of main is the same (the writer mark alone differs). Calls of one translation of main: 2369.6 million without the part, 2354.6 with it; the counter itself moves by 0.2 to 0.6 % from run to run (two runs of one tool: 2465.7 and 2461.8), so the part is below what one run can tell. Linux: not run.
