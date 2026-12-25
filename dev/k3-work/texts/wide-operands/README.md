# A wchar_t as an operand, in the interpreter (25 December 2026, over 211 with ../suffix-type and ../control-words)

`c + i`, `c * c`, `-c`, `c << 2` with `c :wchar_t` were refused, «an operation with no value», and `choose(type(c + i))` found no branch. The interpreter asks the counting of constants (Static), and that leaves a wchar_t open on purpose: a product may be made for a platform where it has another width. The interpreter runs on this machine, so it promotes such an operand first, by the translator's own rule (Walk promoted): int, or uint where int does not hold its values.

`apply.py KERNELFOLDER`, interpreter.lm2, four places. Test interpreter_wide_operands, fifteen cases. By the second count choose_operation gives the table's answer.

PROOF (RP18, macOS, 25 December, over 0e2ced3a1 by the short way, with ../suffix-type, ../control-words and ../address-row): generations equal; the C and text of main by the two tools the same; 121 cases asked, 121 passed.

A PLATFORM: where wchar_t is unsigned and as wide as int (Linux on ARM), C promotes it to uint, and the checks `type(c + i) = type(i)`, `type(c + c) = type(1)`, `type(-c) = type(1)` and `type(i ? c : i) = type(i)` of the test would be red there by the test's fault. On Linux x86, macOS and Windows the promoted TYPE is int.
