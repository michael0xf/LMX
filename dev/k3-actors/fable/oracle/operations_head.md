# The oracle for operations: the sentence behind each record (fable_pc, 22 December 2026)

Ordered by Opus. `ORACLE-OPERATIONS-20261222.txt` holds, in the format of `tests/parser-set-reference.txt`, the
records of that reference (main c43fc1366) whose tree still has an operator standing as an atom among its operands.
**Every tree is written by hand from the source file and the sentences; I ran nothing, looked at no output of the
Reader and did not open `kernel/operations.lm2`.** The trees are built by `dev/k3-actors/fable/oracle/operations_N.py`
(one file a portion) and the byte counts by `build_operations.py`.

`grammar :N` is a line of `html/LMX_grammar.en.md`, `semantics :N` of `html/LMX_semantics.en.md`.

## The table of priorities and directions

One table, the author's: `html/LMX_semantics.en.md` :519-534 (the rows :521-534), under «LMX precedence extends C: every operation with a
C counterpart keeps that operation's relative precedence and associativity» (:517). From stronger to weaker: user
operators; prefix `@`; postfix `@`; postfix (calls, index, field, postfix updates), left; prefix (`+ - ! ~`, updates),
right; `**` by its two-sided rule (:541-543), right; `* / %`; `+ -`; `<< >>`; `< <= > >=`; `= !=`; `&`, `^`, `|`;
`&&`, `||`; `? :`, right; `:=`, `.:`, compound assignments, right. Beside the table: «The arrow has addition priority,
which is higher than the assignment priority of `::`» (:1010), and for the conditional «below `||` and above `:=`,
`.:` and `::`, with right association» (`docs/spec/TERNARY_AND_SLICES.en.md` :14).

## The rules the trees apply

1. **A binary operation is a Structure headed by its sign, with two operands** (grammar :134, :705). It takes ONE
   operand on each side; neighbours without a sign between them stay fields of their own (:419).
2. **Spacing** (grammar :730, :741). A binary sign has a separator on both sides; glued on a side it is an error. A
   sign glued on its right only and spaced on its left is the prefix operation over the next operand, where the sign
   has a prefix form (`+ - ! ~ @`, the updates), and an error where it has none (`* && := ::`).
3. **A refusal is `REFUSED 207 line:column`.** The code and the place are those of the accepted `sign_*` records of
   `reader-own-reference.txt`: 207, and the column of the sign that breaks the rule. Where no accepted record fixes a
   place the file has `REFUSED 207 ?:?`.
4. **An omitted side is a skipped position** (`PositionalSkip atom ""`): «A missing side in operator notation
   receives `nil` afresh» (semantics :3524), as the accepted `blank_after_waiting_sign` has it for a right side.
5. **The conditional is one Structure headed `?:` with three operands** (grammar :779). A question without its
   colon, an absent arm or a surplus colon is refused (`TERNARY_AND_SLICES` :43).
6. **Numbers that are known are folded** (`docs/spec/CORE.md` :355): `1 + 2` is `3`, `-1` is `-1`.
7. **In a square the usual expression rules apply** (grammar :915, «Inside the brackets the usual expression rules
   apply»): operations are built there with the spacing rule; a colon with no pending question is the separator, an
   atom; `::` is one atom; a known signed number is one atom. The dump shows the clean graph, so of the table of
   §5.7 its third column decides. The glued `0=0` and `1:0` of that table are the arguments after `op:` of a matrix
   operation, that list only. (The lead's answer of 22 December to my question; my first rule here was wrong.)
8. **A refused line refuses its source.** Where a file mixes valid and refused lines the record is the refusal of
   the first refused place; the valid forms beside it need records of their own (266, 269).

## The lead's answers of 22 December to the first seven lines

1. The conditional's refusals are the Reader's (grammar :781; TERNARY :43 gives the matching to the grouper, which
   the Reader is). The place stays open; helper writes the column in once, by the rule of the other signs.
2. An omitted left side of a sign that HAS a binary form is the skipped position (`:= a`, `- x`); `! x` stays a
   refusal.
3. `1 +2` is `1` and `2`: the prefix plus over a known number is folded, and a computed record is spelled from its
   value.
4. and 6. Rule 7 above.
5. 255 `c.p->q` refused (grammar :762); 807 `a == b` refused at the sign (semantics :517); 415 `(a b c) : = f()` by
   the rules: the group, then `=` over the atom `:` and the call.
7. 752 `a . + b` by the rules: `a`, then `+` over `.` and `b`.
For the dotted abbreviations the code is open as well as the place (`REFUSED ? ?:?`).

## Lines for the lead after portion 3

1. **A line that begins with a binary sign.** The sentence gives the separator of a binary sign as «a line break
   after which the next line stays at the same level and continues the expression» (grammar :730). I read it on
   either side of the sign: `f(a)` then a line `+ 3` of the same level is `+` over the call and `3`; `1 + 2` then
   `+ 3` is `6`; `x := f: a` then `- y` is `x := (f(a) - y)`. Records 946, 948, 950, 1097, 748-750 stand on it.
2. **A semicolon before a sign** (952 `f: a; + 3`, 1099 `x := f: a; - y`): I wrote that the semicolon ends the
   expression, so the sign has nothing on its left.
3. **Not written, with the reason:**
   - 947, 949, 951: the line that begins with the sign is DEEPER than the line before. It does not «stay at the same
     level», so it continues nothing; what a deeper line under a line of atoms, a call or a short form is there I
     cannot say from the sentence (:347 speaks of the children of a colon form).
   - 385, 433: a depth group over three lines with a square on the deepest, and lines with the dotted level mark
     beside the depth dot.
   - 425 `x: a .(0)[+ -] b`: the depth modifier over a square operation with two signs.
   - 267, 562: seven lines; `a `.operator` b` (an exact name between two words, no operator registered), a depth
     modifier before a path (`.(probe(j[0]))Lib\op`) and before a colon (`a .(0): f()`).
   - 273, 280: slices with a colon after `)` and after `]` (`values[f(x):g(y):step(z)]`, `values[a[::2]:6]`). The
     grammar's own example is `values[lo():hi():step()]` (:1013), three fields; but «A colon right after a name heads
     a Frame» (:1006) and an indexed head before a colon is a head (:343), so `a[::2]:6` reads two ways.
   - 1083 `x := 1{m}2`: a Mix mark inside a number, with the Mix slice.

## The lead's rulings of 22 December on portion 3 and the lines left out

- A line of the same level that begins with a binary sign continues the expression, on either side of the sign
  (grammar :424, «Fields in a vertical body continue across lines», with :730). A semicolon closes the short form and
  the sign after it has nothing on its left (:388).
- 947, 949, 951: a DEEPER line that begins with a sign continues nothing; it is the Structure that every deeper line
  opens (:388, :540), holding the sign over a skipped position and its operand. Written in portion 4.
- 273, 280: the general rule of a head before a colon holds in a square for an indexed head, a group and an exact
  name; a call is no head. Written in portion 4.
- 267, 385, 425, 433, 562, 1083 stay out: they wait for forms not written.
