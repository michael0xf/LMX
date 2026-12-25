# A wchar_t as an operand, in the interpreter (25 December 2026, over 211 with ../suffix-type and ../control-words)

`c + i`, `c * c`, `-c`, `c << 2` with `c :wchar_t` were refused, «an operation with no value», and `choose(type(c + i))` found no branch. The interpreter asks the counting of constants (Static), and that leaves a wchar_t open on purpose: a product may be made for a platform where it has another width. The interpreter runs on this machine, so it promotes such an operand first, by the translator's own rule (Walk promoted): int, or uint where int does not hold its values.

`apply.py KERNELFOLDER`, interpreter.lm2, four places. Test interpreter_wide_operands, fifteen cases. By the second count choose_operation gives the table's answer.

PROOF (RP18, with ../address-row): in the queue, not ended.
