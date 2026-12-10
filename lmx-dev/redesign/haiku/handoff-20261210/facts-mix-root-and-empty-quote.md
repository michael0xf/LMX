# Facts: the Mix root and the empty-quote row (parser port)

Rows of `lmx-dev/redesign/sonnet/parser-port/tests-port-plan-lm2.tsv`: 404 (prefix collision) and 450 (unit source rows) carry the Mix-root facts; 438 (define source rows) carries the empty-quote facts.

## Mix root (UNEXPLAINED; not fixed; parked by the lead)

- P0 adds one Structure around the body of a Mix mark only when the text after `{` starts with a space or a tab.
  - These differ: `x: "a { m } b"`, `x: "a { p; q } b"`, `x: "a {  p; q} b"`, `x: "a {<TAB>p; q} b"`, `x: { a }`, `x: { a; b }`.
  - These agree (the same marks without the space): `x: "a {m} b"`, `x: "a {m n} b"`, `x: "a {m {n} o} b"`, `x: a {m} b`, `x: a {m; n} b`, `x: {a; b}`, `x: "{a}"`.
- Parentheses agree with a space: `x: ( a; b )`, `x: ( a b )`.
- Top-level documents whose first line starts with a space agree with P0 (six probes: `  a: b`, `  a b` with `  c d`, `x:` with indented lines, and others). So the level code of the main document is not the cause.
- Rule (grammar 2.8): a mark body is a separate document. The lead's direction: start the body's document at column 0 at `{`, under the same level rules, with no new trigger. Not implemented.
- A dead end, for the record: a check in the field step of a mark context never fired, because the first field call of a mark context sees the cursor at the end of the body. Removed.

## Empty quote (row 438; UNEXPLAINED; a parser divergence)

- Source line 9 of `trans_l4_define_source_rows.lm2`: `            LM_TEST_DEFINE_EMPTY            ""`, followed by the line `             LM_TEST_DEFINE_LATE_NONE        17`.
- Former (P0): `atom """"`, then the next atom on its own line.
- New parser: one atom `""` whose text holds the following lines (printed with the two characters `\n`).
- Minimal sources with an empty quoted atom at a line end agree with P0 (e1 to e5: `a ""` then `b c`, indented variants, `x: ""` then `y: z`, `a "" x`). So the cause is in this test's context; not found.
- The 29 former `Tail cutter trailer` nodes map to 29 end Frames, as approved.
- The earlier note that both print this atom alike was wrong and is corrected in row 438 (commit `8292e675f`).
- Decision (lead, 10 Dec): a parser divergence, not printing. It stays UNEXPLAINED and goes to the parser work after the carrier and the literals.
