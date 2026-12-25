# A wchar_t as an operand, in the interpreter (25 December 2026, over 211 with ../suffix-type and ../control-words)

`c + i`, `c * c`, `-c`, `c << 2` with `c :wchar_t` were refused, «an operation with no value», and `choose(type(c + i))` found no branch. The interpreter asks the counting of constants (Static), and that leaves a wchar_t open on purpose: a product may be made for a platform where it has another width. The interpreter runs on this machine, so it promotes such an operand first, by the translator's own rule (Walk promoted): int, or uint where int does not hold its values.

`apply.py KERNELFOLDER`, interpreter.lm2, four places. Test interpreter_wide_operands, fifteen cases. By the second count choose_operation gives the table's answer.

PROOF (RP18, macOS, 25 December, over 0e2ced3a1 by the short way, with ../suffix-type, ../control-words and ../address-row): generations equal; the C and text of main by the two tools the same; 121 cases asked, 121 passed.

A PLATFORM: where wchar_t has no sign and is as wide as int (Linux on ARM), C promotes it to uint. The test asks the compiled program which it is, by C's own rule, `(w * 0 - 1) > 0`, and wants the interpreter to say the same: int or uint, eighteen cases. The uint side can be seen only on such a platform and has NOT been run.
