# A path to a field that `copy` or `merge` gives in DATA (mac-opus, 26 December 2026)

For kernel 226, over `../aim-callable`; `layout.lm2`, `walk.lm2`, `interpreter.lm2`. The first cause of [PATH-FORMS](../PATH-FORMS.md).

`Copied: copy(@Original)`, then `Copied\x` from outside. The graph lies as written, so the Structure holds the call and no field `x`; a bare name inside it was found already, a path from outside was refused on both roads. The path asks the same question now: which source gives the name.

- A copy shares the records of its source (`LMX_semantics` 14.3.1): a read and a store go to the shared record.
- A merge gives the field of its last source that has it. Its values are its own and the graph does not hold them, so its path is read and is no place: a store, a compound assignment and an address are refused at translation, a store by the interpreter too.
- Two calls that give one name: refused, as a name declared twice.

Proved over `../aim-callable`: generations equal, the C of the kernel before the part is the same but for its signature line, cost 1.00 and 1.00, 86 rows of 87 (the one is a `two:` row that the judge here cannot ask).

Not in it: a name that a source of the copy gets by a `copy` of its own; the address of a merged field in the interpreter is not refused yet.
