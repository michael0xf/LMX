# A value found by name as an operand (mac-opus, 26 December 2026)

Slice C of [the design](../bare-value/DESIGN.md), over `../bare-value`. `LMX_semantics` 9.1.4.

- Beside a typed operand the field takes that TYPE, where it widens to it without loss; else the access fails and names the field and both TYPEs.
- Beside a literal the literal takes the TYPE of the field, which is known when the field is found; the comparison is made by the kernel and gives an `int`. An address may be compared with 0 by `=` and `!=`.
- Two such values in one operation: refused at translation, nothing states a TYPE.

Not in it: arithmetic with a literal (`doc\n + 1`), whose result would have a TYPE that the translator does not know; `nil`, which compiled code does not know by name anywhere; such a value as a condition alone.
