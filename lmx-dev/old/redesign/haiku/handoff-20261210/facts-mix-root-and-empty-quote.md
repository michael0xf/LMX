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

## Repeat against the draft on 11 December 2026

On Windows LLP64, the draft at `e6b4cdb27` produced a separate empty-string atom followed by `LM_TEST_DEFINE_LATE_NONE` and `17` on the complete old source for row 438. The SHA-256 of `trans_l4_define_source_rows.lm2` is `47d9d513eabdd434d8c2a631c799cd99be7ff3fb0dad64ae088a4ff44538721e`. The previously observed consumption of following lines did not reproduce. Diagnostic output is in `build/parser-diagnostic-9f9e4c79cc534723a7bcf7489c76c5f5/printed-tree.log`.

The current port read one mark in the full source for row 404 and two for row 450. Each mark directly contains the anonymous segment for its `return` and value, formed by the terminating `;`. The diagnostic used the full old fixtures and the current parser. Its output is in `build/parser-diagnostic-a601e25ae7a544ad84211b5bbba8d5bd/printed-tree.log`.

`parser_set` now checks the same Mix root with no space, a space and a tab after `{`, and checks a mark inside a quoted string. In all four cases `p; q` contributes two anonymous segments under the mark. This follows the semicolon rule and the separate-document rule. Windows translation, compilation and execution returned `0/0/0`, `stale=false`, in `verification-20261211-142131-83f6c64a7c08`. [Semicolons](../../../../html/LMX_grammar.en.md#separators) · [Mix](../../../../html/LMX_grammar.en.md#mix)

The WSL Linux LP64 repeat at `d0e7fb4da7fd820767403979fd1790ef4102202f` passed `parser_set` with the pinned Jammy TinyCC. Translation, compilation and execution returned `0/0/0`, `stale=false`. The input SHA-256 stayed `be1f4de12435448817c46744b937b0100700e7ab476348184d5076beb9fa5895`. The run took 90.01 seconds. Its 179 complete samples at 0.5-second intervals observed a tree PSS peak of 609,852,416 bytes. The report is `/opt/apps/LMX/build/kernel-draft/verification-20261211-143326-bcc378032e4f/report.json`.
