# Z2: the two extra fixtures — old tree → new tree, BY RULE (not from a run)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
Rule anchors: STRINGS-2-PLAN П1/П2/П12 (S1: the atom = the whole literal as written; the
span = atom length both routes; R1: the new atom = fence + break + body + break + fence;
MIX offsets counted from the first `=`). Model verified numerically on the two class
fixtures: quotes_block_n3 atom = 3+1+23+3 = 30U, n4 = 4+1+26+4 = 35U (item4's emitted
lengths); the class body keeps its final break (the break before the closer's line start).

Each derivation was byte-checked against the CURRENT expectation file first: the old
value below reproduces the file exactly (python byte compare, 5 Dec).

## 1. tests/parser/current/blank_08a_blank_inside_block_text.lmx (expectations.json entry 145)

Source lines: `doc:` / `===` / `alpha` / (blank) / `    beta` / `===` / `end: doc` / `x: 1`.
Body = `alpha` NL NL `    beta` NL (16 bytes, final break kept); atom = 3+1+16+3 = 23 bytes.
No MIX constructs inside. The rest of the tree (frame doc, the `end` cutter trailer, frame x)
does not move — the atom line is the only change.

OLD stdout_exact (verbatim, current file):

    structure fields=2
      frame head="doc" body=structure fields=1
        atom "alpha

        beta"
        Tail cutter trailer spelling="end" fields=1
          atom "doc"
      frame head="x" body=structure fields=1
        atom "1"

NEW stdout_exact (the atom line replaced by the fenced whole; everything else byte-equal):

    structure fields=2
      frame head="doc" body=structure fields=1
        atom "===
    alpha

        beta
    ==="
        Tail cutter trailer spelling="end" fields=1
          atom "doc"
      frame head="x" body=structure fields=1
        atom "1"

(The atom text is `===` NL `alpha` NL NL `    beta` NL `===`; inside the print's quotes it
spans five display lines as shown. No trailing NL after the closer inside the atom.)

## 2. tests/parser/current/parts_constructs.lmx — the three `parts` rows (entries 426/427/428)

Only the `doc` frame's block-text atom is a text literal here: block 1 (`top:` … `doc:`) is
structural constructs, the `****…****` block is the inactive block, `%` lines are inactive.
The one atom changes, and its two MIX offsets shift by the length of the fence prefix
(`===` + NL = 4 bytes, counted from the first `=` per R1): 6 → 10, 21 → 25 — exactly the
derived numbers the suite observed. The PARTS summary lines (parts 25 / 207 / 12, need-more
equal to parts, readings 1 equal 1, moves 6/9/5) are input-delivery numbers — unchanged.

In EACH of the three files parts_constructs.parts-lines.out, .parts-bytes.out,
.parts-offsets.out, exactly three lines change:

OLD:

    atom "alpha {m: 1} beta
    {) {z}"
          MIX at 6 structure fields=1
          MIX at 21 structure fields=1

NEW:

    atom "===
    alpha {m: 1} beta
    {) {z}
    ==="
          MIX at 10 structure fields=1
          MIX at 25 structure fields=1

(Atom text = `===` NL `alpha {m: 1} beta` NL `{) {z}` NL `===` = 3+1+25+3 = 32 bytes; body
kept its final break. The MIX lines' indent in the files is 6 spaces before `MIX` and the
structure fields suffix is unchanged — shown here with the files' own indentation.)

Line endings (measured 5 Dec): the three .out files hold CRLF on all lines except the
final PARTS summary line (bare LF); the replacements keep each line's own ending — the
three changed lines are CRLF in and CRLF out, the PARTS line untouched. The JSON entry's
stdout_exact uses LF. blank_08a's old value was byte-verified against entry 145 (exact
match); the parts files' old atom line and MIX lines were byte-verified in all three
files (CRLF-aware compare).

## Status

Derivation only — NOT applied to expectations.json / the three .out files; awaiting the
check against the rule, then the commit and the str10 run verification.
