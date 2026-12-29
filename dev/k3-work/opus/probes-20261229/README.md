# Probes of 29 December 2026 (opus), run on 232K; the tables beside them are in the form of the acceptance

- `ty_*` (ty.tsv, 42 expected): the type input of a method: omitted, by name, by position; compiled and as a letter. Right: omitted on both roads, by name by the interpreter. Refused: by name in the translator (exit 15, «call_result named T»); by position in both (11, 126). Rule: docs/DECISIONS.md#type-input-is-ordinary.
- `im_*` (im.tsv): a pointer into an immutable value: reading (8) and writing (7 or a refusal). The interpreter writes silently (9), 231 as well; the translator refuses the address. Mended with the modifiers (mac-opus).
- `se_*` (se.tsv, 62 expected): six writings of the rows of `[2][3]int`; named Structures in the list are refused on 232K (plan 65, examples).
