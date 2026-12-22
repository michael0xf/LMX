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

## After helper's first table (22 December)

Of the 198 records of the two oracle files 116 agreed with the Reader letter for letter, 22 were equal already, 34
wait for forms not written, 26 differed (`dev/k3-work/helper/ORACLE-TABLE-20261222.md`). The lead's decisions, and
what the file holds now:

- **The conditional's refusals** carry the Reader's own codes for the four cases (201 a question with no colon, 203
  an absent first arm, 204 an absent second arm, 205 a surplus colon) at the sign that lacks its part: the question
  mark, the colon without an arm, the surplus colon. 270-272, 276-279, 789, 793 are set so. In 278 the absent arm is
  the second, at the first colon after the question (mine: the lead said «an absent arm is refused»).
- **A colon after a closing bracket in a square is an atom** (grammar :1010 is the rule, :1006 the one exception,
  a name). The lead withdrew his ruling; 273 is set so.
- **245** of ORACLE-PATHS: `@(…)` is the head `@` with its body, no group kept (:987). Set so there.
- **415** is not decided and stays on the list.

### The omitted side: the sentence I found against the lead's decision 1

The lead decided the fourteen records with an omitted side are refusals: semantics :609 gives `nil` to an omitted
side «in an admitted registered form», that is to the side a prefix or suffix FORM does not have, and :3524 repeats
it. That reading of :609 is right and my use of :3524 was too wide. **But the author's text has the very case**
(`html/LMX_semantics.en.md` :630-637):

> In a separate graph fragment, S1 may store an incomplete expression:
> `S1: 3 +`
> `S2: 5`
> The graph itself is valid. When evaluating `1 + 2 + S1 S2 + 4`, the expression on the left requires a numeric
> value from S1, but its internal `+` has no right operand. The error belongs to that numeric use.

So a binary sign whose right operand is missing gives a VALID graph, and the error is the use's, not the Reader's.
The grammar says the same of when the contract is asked: «A graph can be edited, but an operation consumed as an
expression must satisfy its operand contract» (`html/LMX_grammar.en.md` :725): consumed, not read.

- By the sentence itself: 748-750 (`a`, then `+` with nothing after it), 402, 409 (`a :=`), and the two accepted
  records of the Reader's own reference, `blank_after_waiting_sign` and `marker_after_waiting_sign`, which are RIGHT.
- **D, mine:** the same holds for a missing LEFT operand (398, 399, 740, 742, 743, 795, 947, 949, 951, 952, 1099).
  The sentence speaks of the right one only; nothing sets the left apart.
- What the sentence does not say is how the graph shows the missing operand. The accepted records have the skipped
  position, and I kept it.

**The lead's answer, the same day: his decision 1 is withdrawn.** `S1: 3 +` is a valid graph and the error belongs
to the use. A missing LEFT operand is the same: the sentence gives the reason, :725 asks the contract of an
operation consumed, and `html/LMX_grammar.en.md` :146 lets the builder refuse «only what prevents it from grouping
expressions»; a sign spaced on both sides, or first in its region, groups well with one side absent. The fourteen
graphs stand, with `PositionalSkip atom ""` for the absent side, and the two accepted records too. What stays
refused is what the spacing forbids: `f(! x)` (no two-sided form), `a <b>` (glued). 278 is `204 1:20`.

## The records

### Portion 1: 50 records

| Record | Source | Expected | The sentence |
| --- | --- | --- | --- |
| 162 | `Name :: A B` | graph | «Binary `::` and `->` require spaces. A nested group stays one right operand; the outer stream does not become extra arguments of that operation» (grammar :762); a binary sign takes one operand on each side; the neighbours stay fields of their own (grammar :419, `f(a b - c, d)` is three arguments) |
| 163 | `Name :: (A B)` | graph | «Binary `::` and `->` require spaces. A nested group stays one right operand; the outer stream does not become extra arguments of that operation» (grammar :762) |
| 164 | `Name :: (a :int; b :int; return: int)` | graph | «Binary `::` and `->` require spaces. A nested group stays one right operand; the outer stream does not become extra arguments of that operation» (grammar :762); in the group each semicolon closes a declaration (the accepted semi_two_declarations), so its three fields are the three declarations |
| 165 | `Name :: DataTemplate` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705) |
| 166 | `Name::A` | REFUSED 207 1:5 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 167 | `Name ::: A` | REFUSED 207 1:6 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records (the third colon is glued to `::`; no sign `:::` exists, :743 lists the compound signs) |
| 168 | `Name :: A ⏎ a := 5` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); two lines of one level are two fields |
| 242 | `x: 1 + @y` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); `@y` is the unary Structure (:152) |
| 246 | `():= 5` | REFUSED 207 1:3 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 262 | `x := 5` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705) (the accepted op_assign) |
| 316 | `y: f(a) + b` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705) |
| 332 | `y: a ? (b) : c` | graph | «In the graph it is one Structure with three operands» (grammar :779), headed `?:` (the accepted op_conditional); the same source as the accepted question_is_one_operation |
| 333 | `y: a ? (b c) : d` | graph | «In the graph it is one Structure with three operands» (grammar :779), headed `?:` (the accepted op_conditional); a group is one operand (grammar :743, «A group such as `(a b)` remains one operand») |
| 334 | `y: a ? ((b)) : c` | graph | «In the graph it is one Structure with three operands» (grammar :779), headed `?:` (the accepted op_conditional); the graph keeps every level of a nested group (grammar :721) |
| 394 | `(a b c) := f()` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); a group is one operand (grammar :743, «A group such as `(a b)` remains one operand») |
| 395 | `(a b c):=f()` | REFUSED 207 1:8 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 396 | `(a b) := (copy(Pair))` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); a group is one operand (grammar :743, «A group such as `(a b)` remains one operand») |
| 397 | `(a b c) := f(); g()` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); with no short form open a semicolon delimits anonymous Structures, at the document root too (grammar :404, the accepted `f(a; b)`) |
| 398 | `(:= a b)` | graph | an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side; a binary sign takes one operand on each side; the neighbours stay fields of their own (grammar :419, `f(a b - c, d)` is three arguments) |
| 399 | `:= a` | graph | an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side |
| 400 | `x: (a b c) := f()` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); a group is one operand (grammar :743, «A group such as `(a b)` remains one operand») |
| 401 | `y: ⏎     (a b) := f()` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); a group is one operand (grammar :743, «A group such as `(a b)` remains one operand») |
| 402 | `(a b c) :=` | graph | an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side |
| 403 | `a := b` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705) |
| 404 | `a:=b` | REFUSED 207 1:2 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 405 | `f(x := y)` | graph | «The sign `:=` forms an assignment expression» (grammar :408) |
| 406 | `(a := b)` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); the group keeps its boundary (the accepted op_group_keeps_its_boundary) |
| 407 | `x[(a := b)]` | graph | «A nested group has its ordinary context» (docs/spec/TERNARY_AND_SLICES.en.md :41): inside the group of the index the assignment is an operation |
| 408 | `a b := c` | graph | a binary sign takes one operand on each side; the neighbours stay fields of their own (grammar :419, `f(a b - c, d)` is three arguments) |
| 409 | `a :=` | graph | an omitted side is a skipped position: «A missing side in operator notation receives `nil` afresh» (semantics :3524), as the accepted blank_after_waiting_sign has it for the right side. D for the left side |
| 411 | `(a b c) :: f()` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); a group is one operand (grammar :743, «A group such as `(a b)` remains one operand») |
| 412 | `(Model):: p` | REFUSED 207 1:8 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 559 | `f(a := 1 b := 2)` | graph | «Both `f(a := 1 b := 2)` and `f(a := 1, b := 2)` pass values for `a` and `b`» (grammar :408) |
| 560 | `f(a := 1, b := 2)` | graph | as record 559; a comma ends the expression and a single field stays as it is (grammar :412) |
| 561 | `f(a := 1; b := 2)` | graph | a semicolon with no short form open delimits anonymous Structures (grammar :404, the accepted `f(a; b)`); each holds one assignment |
| 568 | `a % b` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705) |
| 569 | `x % (y + 1)` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); a group is one operand (grammar :743, «A group such as `(a b)` remains one operand») |
| 572 | `f(a := 1,b := 2)` | graph | as record 560: spaces around a comma change nothing |
| 573 | `f(a := 1 , b := 2)` | graph | as record 560: spaces around a comma change nothing |
| 574 | `f( a := 1, b := 2 )` | graph | as record 560: spaces around a comma change nothing |
| 575 | `f(a := 1 ; b := 2)` | graph | as record 561: spaces around a semicolon change nothing |
| 576 | `f(a := 1;b := 2)` | graph | as record 561: spaces around a semicolon change nothing |
| 577 | `Name ::  (a :int; b :int; return: int)` | graph | as record 164: more spaces are the same separator |
| 578 | `Name  ::  (a :int; b :int; return: int)` | graph | as record 164: more spaces are the same separator |
| 579 | `Name:: (a :int; b :int; return: int)` | REFUSED 207 1:5 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 592 | `a :=b` | REFUSED 207 1:3 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records; the sign has no prefix form (semantics :525), so it is no unary operation either |
| 593 | `a:= b` | REFUSED 207 1:2 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 594 | `a  :=  b` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); more spaces are the same separator |
| 595 | `( a b c ) := f()` | graph | as record 394 |
| 596 | `(a b c) :=f()` | REFUSED 207 1:9 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records; the sign has no prefix form (semantics :525), so it is no unary operation either |

### Portion 2: 50 records

| Record | Source | Expected | The sentence |
| --- | --- | --- | --- |
| 270 | `return: a ? b` | REFUSED 201 1:11 | a question with no colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surplus colon); the place is the sign that lacks its part (the lead, 22 December) |
| 271 | `return: a ? : b` | REFUSED 203 1:13 | an absent first arm. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surplus colon); the place is the sign that lacks its part (the lead, 22 December) |
| 272 | `return: a ? b :` | REFUSED 204 1:15 | an absent second arm. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surplus colon); the place is the sign that lacks its part (the lead, 22 December) |
| 276 | `r: flag ? values[2:6]` | REFUSED 201 1:9 | the colon inside the square belongs to the square (docs/spec/TERNARY_AND_SLICES.en.md :28, «Nested bounded forms … have their own level»), so the question has no partner. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surplus colon); the place is the sign that lacks its part (the lead, 22 December) |
| 341 | `a .+ b` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 342 | `a .** b` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 343 | `a .**= b` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 344 | `a .:: b` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 347 | `a .= b` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 348 | `a.=(b)` | REFUSED ? ?:? | «a generic dotted `.=` form is not introduced» (docs/spec/TERNARY_AND_SLICES.en.md :41); «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 349 | `x: [a b].+` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 353 | `x: a.::` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 354 | `x: (a b).+` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 375 | `x: 1.+2` | REFUSED 207 1:6 | «the first number in `1.+2` is `1.`» (grammar :206); the plus after it is glued on both sides. «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 377 | `x: 2.=3` | REFUSED 207 1:6 | the number is `2.` (grammar :206); the sign after it is glued on both sides. «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 645 | `x: a + b` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705) |
| 646 | `x: a+b` | REFUSED 207 1:5 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 647 | `x: a+ b` | REFUSED 207 1:5 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records (glued on the left; a prefix sign would adjoin its operand, and a space follows) |
| 648 | `x: a +b` | graph | «`1 +2` contains a separate `1` and unary `+2`, not addition» (grammar :741): two fields, the second the prefix operation |
| 649 | `x: a  +  b` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); more spaces are the same separator |
| 650 | `x: a && b` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705) |
| 651 | `x: a&&b` | REFUSED 207 1:5 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 652 | `x: a&& b` | REFUSED 207 1:5 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 653 | `x: a &&b` | REFUSED 207 1:6 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records; the sign has no prefix form (semantics :525), so it is no unary operation either |
| 654 | `x: a * b` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705) |
| 655 | `x: a*b` | REFUSED 207 1:5 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 656 | `x: a *b` | REFUSED 207 1:6 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records; the sign has no prefix form (semantics :525), so it is no unary operation either |
| 751 | `a .+ b` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 753 | `a  .+  b` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 754 | `a .+b` | REFUSED ? ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the code and the place are open (READER-FORMS R1) |
| 788 | `x: a?b:c` | REFUSED 207 1:5 | «A separate colon divides the alternatives» (grammar :779), and the question is a sign between two operands (:730): glued, it is refused at the question mark (READER-FORMS R4) |
| 789 | `x: a ? b: c` | REFUSED 201 1:6 | «In `flag ? a: b` the form `a: b` is now a Frame headed by `a`. The question mark has no partner, so the conditional expression is incomplete» (grammar :781). «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surplus colon); the place is the sign that lacks its part (the lead, 22 December) |
| 790 | `x: a ?b :c` | REFUSED 207 1:6 | «A separate colon divides the alternatives» (grammar :779), and the question is a sign between two operands (:730): glued, it is refused at the question mark (READER-FORMS R4) |
| 792 | `f(a?b:c)` | REFUSED 207 1:4 | «A separate colon divides the alternatives» (grammar :779), and the question is a sign between two operands (:730): glued, it is refused at the question mark (READER-FORMS R4) |
| 793 | `x: a ? 1 : 2 : 3` | REFUSED 205 1:14 | a surplus colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43). The codes are the Reader's own for the four cases (201 a question with no colon, 203 an absent first arm, 204 an absent second arm, 205 a surplus colon); the place is the sign that lacks its part (the lead, 22 December) |
| 794 | `1 +2` | graph | «`1 +2` contains a separate `1` and unary `+2`, not addition» (grammar :741): two fields, the second the prefix operation; the prefix plus over a known number is folded (docs/spec/CORE.md :355) (confirmed by the lead) |
| 795 | `- x` | graph | a minus with a space after it adjoins nothing, so it is the binary sign (grammar :730) with its left side omitted: «A missing side in operator notation receives `nil` afresh» (semantics :3524). Confirmed by the lead for a sign that has a binary form |
| 796 | `-x` | graph | a prefix operation adjoins its operand (grammar :730), one operand (the accepted op_prefix_minus) |
| 797 | `!a` | graph | a prefix operation adjoins its operand (grammar :730) |
| 798 | `i--` | graph | «`counter++` has head `var++` and one field» (grammar :743): the postfix update takes the name of its form |
| 799 | `i --` | REFUSED 207 1:3 | a postfix sign touches its operand (grammar :1478-1480) and a prefix one adjoins the operand after it (:730); `--` has no binary form (semantics :524-525). Spaced from `i` with nothing after it, it is neither. The place is the sign |
| 800 | `a--b` | REFUSED 207 1:2 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records (whichever of `a--` and `--b` is meant, a word is glued on the other side) |
| 808 | `x: a==b` | REFUSED 207 1:5 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records (whatever `==` is read as, it is glued on both sides) |
| 926 | `n :int 0 ⏎ p@ := m` | graph | «attached postfix `x@` dereferences» (grammar :152), head `var@` (:743); the assignment takes it as its left operand (the accepted op_dereference_assign); two lines of one level are two fields; the declaration is finished (semantics :692 of docs/spec) |
| 927 | `n :int 0; p@ := m` | graph | as record 926; the semicolon closes the declaration (the accepted semi_two_declarations) |
| 930 | `a: ⏎     n :int 0 ⏎     p@ := m` | graph | as record 926, both lines in the body of `a` |
| 932 | `a: ⏎     n :int 0 ⏎ p@ := m` | graph | as record 926; the second line is at the level of `a` |
| 1095 | `n :int 0 ⏎ p@ := m` | graph | as record 926, the same source |
| 1096 | `n :int 0; p@ := m` | graph | as record 927, the same source |
| 1098 | `x := f(a) - y` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); the assignment is weaker than the subtraction (semantics :527, :534) and takes it as its right operand |

### Portion 3: 57 records

| Record | Source | Expected | The sentence |
| --- | --- | --- | --- |
| 33 | `( ⏎ . 2 + 2 ⏎ ) ⏎ ( ⏎ . f ⏎ ) ⏎ ( ⏎ ) ⏎ return: 0` | graph | three groups and a return; a line of the group's level gives its fields; `2 + 2` is folded (CORE :355) |
| 53 | `D: ( ⏎     Loop: ⏎         x :int 4 ⏎     until: ⏎         n > 3 ⏎     z :int 3 ⏎ )` | graph | a binary operation is a Structure headed by its sign with its two operands (grammar :134, :705); `until` stays at its written level (grammar :593); the group is the one field of `D` |
| 255 | `x: c.p->q` | REFUSED 207 1:7 | «Binary `::` and `->` require spaces» (grammar :762) |
| 266 | `(a b c) .: f() ⏎ (a b c).:f() ⏎ a.:f() ⏎ (a b).:(b a) ⏎ 2.=3` | REFUSED 207 2:8 | line 1 is valid (`.:` spaced, grammar :743, :1146); line 2 glues the sign. «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2). A source with a refused line is refused whole; the valid forms beside it need records of their own |
| 269 | `tight: a?b:c ⏎ spaced: a ? b : c ⏎ leftNested: a ? b ? c : d : e ⏎ rightNested: a ? b : c ? d : e ⏎ bounded: a?(f:x):(g:y) ⏎ compact: a ? f(b ? c : d) : g(e) ⏎ signature: a ? b::T : c ⏎ emptyGroups: a ? () : ()` | REFUSED 207 1:9 | the first line glues the conditional: «A separate colon divides the alternatives» (grammar :779). Refused at the question mark; the seven valid lines after it need records of their own |
| 274 | `r: values[::2]` | graph | in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph); in an index «`::` supplies two slice separators» (TERNARY :41) and is one atom (grammar :743, the accepted colon_09_slice_double_colon_folded). The reference has this tree already |
| 277 | `r: flag ? values[alt ? 1] : values[2]` | REFUSED 201 1:22 | in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): the question inside the square has no colon in its own region (TERNARY :28, «Nested bounded forms … have their own level»). «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the Reader's code of the case, at the sign that lacks its part (the lead, 22 December) |
| 278 | `r: values[flag ? 1 : : 6]` | REFUSED 204 1:20 | in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): the first colon pairs with the question, and the second arm is absent before the next colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the Reader's code of the case, at the sign that lacks its part (the lead, 22 December) |
| 279 | `r: values[flag ? 1 :: 2]` | REFUSED 201 1:16 | in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph): `::` is one sign there, the slice separators, and no single colon is left for the question. D. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the Reader's code of the case, at the sign that lacks its part (the lead, 22 December) |
| 282 | `r: (flag ? 1 ⏎     : 2 ⏎ )` | graph | a bounded form goes on over its lines (the accepted bracket_closes_on_deeper_line: the first deeper line gives fields of the group); the colon on it pairs with the question (grammar :779). D |
| 295 | `items :[5]T ⏎ r: T[5] ⏎ r: S\(5)name ⏎ T[5]: args ⏎ T[5] := value` | graph | five lines: a declaration kept as written with a glued TYPE as one value (READER-FORMS 7; no `T` is declared); an index; the occurrence selector as one step (grammar :1095, V7); an indexed head before a colon (:343, :345, V5); `:=` over the index and the word |
| 384 | `x: 1 .(3)+ 2 .(2)+ 3` | graph | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027); the modified sign keeps the row of its sign (semantics :536); not folded where a modifier stands (READER-FORMS V1); additions group from the left (semantics :527) |
| 387 | `a.: x` | REFUSED 207 1:2 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 388 | `a.:x` | REFUSED 207 1:2 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 415 | `(a b c) : = f()` | graph | a colon with a space before it has no head and is an atom (grammar :1006); `=` is the comparison of the atom and the call. The record's name says refused; no sentence does |
| 418 | `x: a .(1 + ⏎       1)+ b` | graph | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027); the modified sign keeps the row of its sign (semantics :536); not folded where a modifier stands (READER-FORMS V1); the depth expression `1 + 1` goes on over the line (the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730)) and is folded to 2. D |
| 419 | `x: a .(0)+ b ⏎     c` | graph | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027); the modified sign keeps the row of its sign (semantics :536); not folded where a modifier stands (READER-FORMS V1); the deeper line is a separate Structure field (grammar :347) |
| 454 | `x: `py.abs`(-7) ⏎ z: py(1)` | graph | an exact name keeps its backticks and heads the call (grammar :175, :741); `-7` is a known number (CORE :355) |
| 459 | `c.: x 1 ⏎ z: 2` | REFUSED 207 1:2 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 460 | `py.: x 1 ⏎ z: 2` | REFUSED 207 1:3 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 466 | `x: c. .abs(-7) ⏎ y: 2` | REFUSED ? ?:? | «One dot between an initial identifier and its first member» (grammar :1091): a dot with a space after it joins nothing, and a dot before a word that no name precedes is no member (READER-FORMS R3). The code and the place are open |
| 467 | `x: py. .abs(-7) ⏎ y: 2` | REFUSED ? ?:? | «One dot between an initial identifier and its first member» (grammar :1091): a dot with a space after it joins nothing, and a dot before a word that no name precedes is no member (READER-FORMS R3). The code and the place are open |
| 473 | `x: `py.abs`(-7) ⏎ z: py(1)` | graph | an exact name keeps its backticks and heads the call (grammar :175, :741); `-7` is a known number (CORE :355) |
| 477 | `py.: x 1 ⏎ z: 2` | REFUSED 207 1:3 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 480 | `x: py. .abs(-7) ⏎ y: 2` | REFUSED ? ?:? | «One dot between an initial identifier and its first member» (grammar :1091): a dot with a space after it joins nothing, and a dot before a word that no name precedes is no member (READER-FORMS R3). The code and the place are open |
| 491 | `f :int 0 ⏎ ( a ⏎                                                                                                                                                                                                                                                                                                             .(3)+ 2 ⏎ ) ⏎ return: f` | graph | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027); the modified sign keeps the row of its sign (semantics :536); not folded where a modifier stands (READER-FORMS V1); the deeper line gives fields of the group (the accepted bracket_closes_on_deeper_line) and continues its expression. D |
| 492 | `f :int 0 ⏎ ( a ⏎                                         .(3)+ 2 ⏎ ) ⏎ return: f` | graph | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027); the modified sign keeps the row of its sign (semantics :536); not folded where a modifier stands (READER-FORMS V1); the deeper line gives fields of the group (the accepted bracket_closes_on_deeper_line) and continues its expression. D |
| 510 | `f :int 0 ⏎ ( a ⏎                                                                                                                                                                                                                                                                                                             .(3)+ 2 ⏎ ) ⏎ return: f` | graph | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027); the modified sign keeps the row of its sign (semantics :536); not folded where a modifier stands (READER-FORMS V1); the deeper line gives fields of the group (the accepted bracket_closes_on_deeper_line) and continues its expression. D |
| 511 | `f :int 0 ⏎ ( a ⏎                                         .(3)+ 2 ⏎ ) ⏎ return: f` | graph | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027); the modified sign keeps the row of its sign (semantics :536); not folded where a modifier stands (READER-FORMS V1); the deeper line gives fields of the group (the accepted bracket_closes_on_deeper_line) and continues its expression. D |
| 582 | `x: 1.(3)+2.(2)+3` | graph | as record 384: «the first number in `1.(2)+3` is `1`» (grammar :206), so behind a depth group the glued sign is the author's own spelling |
| 583 | `x:  1 .(3)+ 2 .(2)+ 3` | graph | as record 384 |
| 729 | `a.: x` | REFUSED 207 1:2 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 730 | `a.:x` | REFUSED 207 1:2 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 731 | `a.:  x` | REFUSED 207 1:2 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 732 | `a.: x   ` | REFUSED 207 1:2 | «Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole» (grammar :743), and a binary sign glued to its operand is an error (:741); the place is the sign (READER-FORMS R2) |
| 740 | `x: ⏎     + a` | graph | an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left |
| 741 | `x: ⏎     +a` | graph | a prefix operation adjoins its operand (grammar :730) |
| 742 | `x: ⏎   + a` | graph | an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left |
| 743 | `x: ⏎ 	+ a` | graph | an omitted side of a sign that has a binary form is a skipped position (semantics :3524); the line is the first of the body, so nothing stands on the sign's left |
| 744 | `x: ⏎     a + ⏎     b` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730); trailing spaces change nothing |
| 745 | `x: ⏎     a+ ⏎     b` | REFUSED 207 2:6 | «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 746 | `x: ⏎     a +    ⏎     b` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730); trailing spaces change nothing |
| 747 | `x: ⏎   a + ⏎   b` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730); trailing spaces change nothing |
| 748 | `x: ⏎     a ⏎     +` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; nothing follows the sign, an omitted side of a sign that has a binary form is a skipped position (semantics :3524) |
| 749 | `x: ⏎     a ⏎     +   ` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; nothing follows the sign, an omitted side of a sign that has a binary form is a skipped position (semantics :3524) |
| 750 | `x: ⏎ 	a ⏎ 	+` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; nothing follows the sign, an omitted side of a sign that has a binary form is a skipped position (semantics :3524) |
| 752 | `a . + b` | graph | a dot standing alone is an atom (grammar :433); the plus takes one operand on each side (:419) |
| 791 | `x: values[a?b:c]` | REFUSED 207 1:12 | in a square «the usual expression rules apply» (grammar :915; the lead, 22 December: the dump shows the clean graph), the spacing rule with them: the question mark is glued |
| 807 | `x: a == b` | REFUSED 207 1:6 | «`==` itself is not an LMX operation, and the translator refuses it» (semantics :517); refused at the sign (the lead, 22 December) |
| 946 | `1 + 2 ⏎ + 3` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; `1 + 2 + 3` is known and folded (docs/spec/CORE.md :355) |
| 948 | `f(a) ⏎ + 3` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it |
| 950 | `f: a ⏎ + 3` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; the line break closes the short form, and the Frame `f` is the left operand |
| 952 | `f: a; + 3` | graph | a semicolon closes the short form and, as a delimiter, ends the expression (semantics :536, «commas and semicolons follow the grammar rules»); the sign after it has nothing on its left. D. an omitted side of a sign that has a binary form is a skipped position (semantics :3524) |
| 1018 | `x, n :int 0 ⏎ p@ := m` | graph | a comma ends the expression `x` (grammar :412); then the finished declaration, then `:=` over `var@(p)` and `m` |
| 1097 | `x := f: a ⏎ - y` | graph | the separator of a binary sign may be «a line break after which the next line stays at the same level and continues the expression» (grammar :730). D: this holds on either side of the sign, so a line of the same level that begins with a binary sign continues the expression of the line before it; the subtraction is stronger than the assignment (semantics :527, :534) |
| 1099 | `x := f: a; - y` | graph | as record 952: the semicolon ends the expression. D |
| 1100 | `n :int 0 ⏎ p@ := m, ⏎ q := 1` | graph | one trailing separator is allowed (grammar :410); three fields |

### Portion 4: 5 records

| Record | Source | Expected | The sentence |
| --- | --- | --- | --- |
| 273 | `omitted: values[::2] ⏎ negative: values[5:1:-1] ⏎ emptyGroups: values[():()] ⏎ bound: values[flag ? 1 : 2:6] ⏎ grouped: values[(flag ? 1 : 2):6] ⏎ stop: values[1:flag ? 5 : 6] ⏎ nested: values[a[::2]:6] ⏎ signature: values[(a :: T):] ⏎ outer: flag ? values[1:3] : values[2:6] ⏎ calls: values[f(x):g(y):step(z)] ⏎ protected: values[`a::b`:"c:d"] ⏎ index: values[-1] ⏎ zeroStep: values[::0]` | graph | thirteen lines. In a square the usual expression rules apply (grammar :915). «In a slice, one or two colons separate start, stop and step» (:1010) is the rule there, with one exception: «A colon right after a name heads a Frame; a colon with no head on its left, after a number, after another colon or at the start of the region, is an atom» (:1006). So after a closing bracket the colon is an atom (`():()`, `(flag ? 1 : 2):6`, `a[::2]:6`, `(a :: T):`, `f(x):g(y)`), and after an exact name it heads a Frame. The conditional is one Structure and its colon is paired first (:1022). The lead's ruling of 22 December, which withdrew his first one that I had written here |
| 280 | `omitted: values[1: ⏎ ] ⏎ split: values[ ⏎     1: ⏎     2 ⏎ ] ⏎ conditional: values[ ⏎     flag ? 1 ⏎     : 2 : 6 ⏎ ]` | graph | a square goes on over its lines (grammar :424, «Fields in a vertical body continue across lines»); a colon after a number is an atom (:1006); the line that begins with the colon continues the conditional of the line before it (:730), and the second colon is the separator |
| 947 | `1 + 2 ⏎     + 3` | graph | `1 + 2` is known and folded (docs/spec/CORE.md :355). a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (semantics :3524) |
| 949 | `f(a) ⏎     + 3` | graph | a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (semantics :3524) |
| 951 | `f: a ⏎     + 3` | graph | a deeper line stays at no same level, so it continues nothing (grammar :730); it is the Structure that every deeper line opens: «the Structure opened by a deeper line starts with that line's first field» (:388; :540, `a` followed by an anonymous Structure). In it the sign has nothing on its left (semantics :3524); under a colon form it is a separate field of the body, after `a` (:347) |

### Portion 5: 18 records

| Record | Source | Expected | The sentence |
| --- | --- | --- | --- |
| 496 | `z: 0 ⏎ x: f(a ⏎     b)` | graph | the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line) |
| 497 | `z: 0 ⏎ x: f(a ⏎     b)` | graph | the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line) |
| 498 | `z: 0 ⏎ x: f(a ⏎     b)` | graph | the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line) |
| 499 | `z: 0 ⏎ x: f(a ⏎         g(b ⏎             c) ⏎     ) ⏎ y: 1` | graph | the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line); `g(` is opened on its own line, so the line deeper than it gives the fields of `g`; the bracket alone on a line closes `f` |
| 500 | `z: 0 ⏎ x: f(a ⏎         g(b ⏎             c) ⏎     ) ⏎ y: 1` | graph | the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line); `g(` is opened on its own line, so the line deeper than it gives the fields of `g`; the bracket alone on a line closes `f` |
| 501 | `z: 0 ⏎ x: f(a ⏎         g(b ⏎             c) ⏎     ) ⏎ y: 1` | graph | the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line); `g(` is opened on its own line, so the line deeper than it gives the fields of `g`; the bracket alone on a line closes `f` |
| 502 | `z: 0 ⏎ x: f(a ⏎         g(b ⏎             c) ⏎     ) ⏎ y: 1` | graph | the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line); `g(` is opened on its own line, so the line deeper than it gives the fields of `g`; the bracket alone on a line closes `f` |
| 503 | `z: 0 ⏎ x: f(a ⏎         g(b ⏎             c) ⏎     ) ⏎ y: 1` | graph | the Reader reads a source whole, so the record of a split is the graph of the whole source (tests/parser_set.lm2, its head); a bounded form goes on over its lines: «the next physical line must remain inside that bounded form: it must be at the corresponding deeper … level» (grammar, the EBNF's note at :1556-1560); the line one level deeper than the line that opened the bracket gives fields of that bracket (the accepted bracket_closes_on_deeper_line); `g(` is opened on its own line, so the line deeper than it gives the fields of `g`; the bracket alone on a line closes `f` |
| 721 | `x: .(a)  ` | REFUSED 34 1:4 | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027): no operation follows. The code and the place are those of the accepted depth_dot_alone_has_no_operation, the same text without the spaces at its end; spaces at the end of a line are no field |
| 722 | `x: .(a)	` | REFUSED 34 1:4 | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027): no operation follows. The code and the place are those of the accepted depth_dot_alone_has_no_operation, the same text without the spaces at its end; spaces at the end of a line are no field |
| 1024 | `f: a b ⏎         ; ;` | graph | «On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep); the first semicolon ends the segment above it, the second leaves a skipped position, and nothing follows |
| 1026 | `f: a b ⏎         ;; c` | graph | «On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep); the first semicolon ends the segment above it, the second leaves a skipped position, and `c` is the first field of the Structure the deeper line opens, itself a segment |
| 1040 | `f: a ⏎         ; ;` | graph | «On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep); the first semicolon ends the segment above it, the second leaves a skipped position, and nothing follows |
| 1042 | `f: a ⏎         ;; c` | graph | «On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep); the first semicolon ends the segment above it, the second leaves a skipped position, and `c` is the first field of the Structure the deeper line opens, itself a segment |
| 1056 | `g: f: a ⏎         ; ;` | graph | «On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep); the first semicolon ends the segment above it, the second leaves a skipped position, and nothing follows; the segment holds the short form `f: a` |
| 1058 | `g: f: a ⏎         ;; c` | graph | «On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep); the first semicolon ends the segment above it, the second leaves a skipped position, and `c` is the first field of the Structure the deeper line opens, itself a segment; the first segment holds the short form `f: a` |
| 1072 | `x: 5 ⏎         ; ;` | graph | «On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep); the first semicolon ends the segment above it, the second leaves a skipped position, and nothing follows |
| 1073 | `x: 5 ⏎     ;; c` | graph | «On the lines below, the body of a Frame is vertical, and a semicolon divides it into segments. A separator that begins a line follows the last field above it; the Structure opened by a deeper line starts with that line's first field» (grammar :388); repeated separators «preserve a skipped position» and one trailing separator is allowed (:410). How deep the line is indented changes nothing (the accepted semi_line_skip_then_field_value_deep); the first semicolon ends the segment above it, the second leaves a skipped position, and `c` is the first field of the Structure the deeper line opens, itself a segment |

### Portion 6: 21 records

| Record | Source | Expected | The sentence |
| --- | --- | --- | --- |
| 234 | `x: a[i][j]` | graph | «Successive suffixes index each result in turn» (grammar :992): the second index is the operation `var[]` over the first indexed item and its own expression (the accepted index_chained_word, `m[i][j]`) |
| 328 | `y: x[(a):b]` | graph | in a slice a colon separates (grammar :1010); only a colon right after a NAME heads a Frame (:1006), so after the closing bracket of the group it is an atom (the lead's ruling of 22 December) |
| 414 | `x[(a := b): c]` | graph | as record 328; the group has its ordinary context and holds the assignment as an operation (docs/spec/TERNARY_AND_SLICES.en.md :41) |
| 429 | `x: `a.b` ⏎ y: "M🙂{a}" ⏎ c: "a\"b{d}e" ⏎ d: `a``b` ⏎ e: 'q' ⏎ f: L"g" ⏎ g: """py ( ) [ ] string""" ⏎ longText: "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa(z)" ⏎ name: `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb` ⏎ h: (a ⏎    b)` | graph | ten short forms. The head of `longText: …` is the whole word (grammar :146, «The parser preserves it whole»): the reference's `long` is no head of this source. An exact name keeps its backticks (:175); a string is one value with its marks kept inside it (2.8.3; the layout of `MIX at N` is that of the accepted string_mark_* records); the triple-quoted string is printed by its value. D for the print of `g` |
| 430 | `x: `a.b` ⏎ y: "M🙂{a}" ⏎ c: "a\"b{d}e" ⏎ d: `a``b` ⏎ e: 'q' ⏎ f: L"g" ⏎ g: """py ( ) [ ] string""" ⏎ longText: "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa(z)" ⏎ name: `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb` ⏎ h: (a ⏎    b)` | graph | ten short forms. The head of `longText: …` is the whole word (grammar :146, «The parser preserves it whole»): the reference's `long` is no head of this source. An exact name keeps its backticks (:175); a string is one value with its marks kept inside it (2.8.3; the layout of `MIX at N` is that of the accepted string_mark_* records); the triple-quoted string is printed by its value. D for the print of `g` |
| 857 | `%outer: ⏎ ================================================================================= ⏎ ================================================================================= ⏎ end: outer` | REFUSED 207 1:1 | the sources are of the former spelling of a disabled form; «`%`» is the remainder sign today (semantics :527) and disabling is `#` (grammar :630; the author, 21 December: these fixtures are outdated). A binary sign with no separator on its right is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused. The record no longer tests what its name says |
| 858 | `%outer: ⏎ =====# comment ⏎ ===== ⏎ end: outer` | REFUSED 207 1:1 | the sources are of the former spelling of a disabled form; «`%`» is the remainder sign today (semantics :527) and disabling is `#` (grammar :630; the author, 21 December: these fixtures are outdated). A binary sign with no separator on its right is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused. The record no longer tests what its name says |
| 859 | `%block: ⏎ . item ⏎ --------------------------------------------------------------------------------- ⏎ end: block` | REFUSED 207 1:1 | the sources are of the former spelling of a disabled form; «`%`» is the remainder sign today (semantics :527) and disabling is `#` (grammar :630; the author, 21 December: these fixtures are outdated). A binary sign with no separator on its right is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused. The record no longer tests what its name says |
| 860 | `%outer: ⏎ ********************************************************************************* ⏎ ********************************************************************************* ⏎ end: outer` | REFUSED 207 1:1 | the sources are of the former spelling of a disabled form; «`%`» is the remainder sign today (semantics :527) and disabling is `#` (grammar :630; the author, 21 December: these fixtures are outdated). A binary sign with no separator on its right is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused. The record no longer tests what its name says |
| 861 | `%outer: ⏎ *****# comment ⏎ ***** ⏎ end: outer` | REFUSED 207 1:1 | the sources are of the former spelling of a disabled form; «`%`» is the remainder sign today (semantics :527) and disabling is `#` (grammar :630; the author, 21 December: these fixtures are outdated). A binary sign with no separator on its right is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused. The record no longer tests what its name says |
| 862 | `%call: f(` | REFUSED 207 1:1 | the sources are of the former spelling of a disabled form; «`%`» is the remainder sign today (semantics :527) and disabling is `#` (grammar :630; the author, 21 December: these fixtures are outdated). A binary sign with no separator on its right is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused. The record no longer tests what its name says |
| 863 | `%print: "hello` | REFUSED 207 1:1 | the sources are of the former spelling of a disabled form; «`%`» is the remainder sign today (semantics :527) and disabling is `#` (grammar :630; the author, 21 December: these fixtures are outdated). A binary sign with no separator on its right is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused. The record no longer tests what its name says |
| 877 | `calc: ⏎     value: (1 + ⏎         2) ⏎ end: calc` | graph | a bounded form goes on over its lines and the line break is a separator of the sign (grammar :730); `1 + 2` is known and folded (docs/spec/CORE.md :355); the group keeps its boundary (grammar :721); `end` is an ordinary field (:510) |
| 880 | `print: a+b c ⏎ print: a + b c ⏎ print: (a + b)` | REFUSED 207 1:9 | «`a-b` and `x:=5` are errors» (grammar :741); the place is the sign, as in the accepted sign_* records. A refused line refuses its source; the two valid lines after it need a record of their own |
| 881 | `label0: (1+2) arg0(1,2) arg1 ⏎ . ⏎ . label1: value ⏎ .` | REFUSED 207 1:11 | «`a-b` and `x:=5` are errors» (grammar :741); the place is the sign, as in the accepted sign_* records. A refused line refuses its source |
| 899 | `calc: ⏎     v (1 ⏎         + ⏎         1) ⏎     * 3 ⏎ end: calc` | graph | `v` and a group are two fields; in the group `1`, a line `+` and `1` are one addition, 2; the line `* 3` at the level of `v` begins with a binary sign and continues the expression before it (grammar :424, :730), its left operand the group; both operands are known, so the product is folded: «In `f() + (2 + 2)` the remaining addition uses the call result and `4`» (docs/spec/CORE.md :355). D for the fold through the group |
| 900 | `call( ⏎ . int: a b ⏎ . ret: int ⏎ ) ⏎  ⏎ value (1 ⏎ . + ⏎ . 1)` | graph | the lines with the level mark give the fields of the bracket opened above them; `int: a b` is a declaration of two names by its TYPE and `ret: int` a short form; a blank line ends the fragment and adds nothing; `value` and the group are two fields, and the group holds `1 + 1` folded |
| 973 | `a\b{m}c` | graph | a Mix mark inside a word is cut out of the word and anchored to a position inside the atom (the author, 20 December; READER-FORMS V9); the base graph is that of the word without it. I wrote no line for the mark: the dump's line for a mark inside a WORD is the test's own and the reference has none. D; a path is one Structure headed `\` (grammar :1083) |
| 1083 | `x := 1{m}2` | graph | a Mix mark inside a word is cut out of the word and anchored to a position inside the atom (the author, 20 December; READER-FORMS V9); the base graph is that of the word without it. I wrote no line for the mark: the dump's line for a mark inside a WORD is the test's own and the reference has none. D; the assignment is an operation |
| 1087 | `Pl{x}atform\na{y}me\environment` | graph | a Mix mark inside a word is cut out of the word and anchored to a position inside the atom (the author, 20 December; READER-FORMS V9); the base graph is that of the word without it. I wrote no line for the mark: the dump's line for a mark inside a WORD is the test's own and the reference has none. D; a path of three steps (the accepted op_path_three) |
| 1089 | `@fo{m}r: x` | graph | a Mix mark inside a word is cut out of the word (READER-FORMS V9), so the text is `@for: x`. «Attached calls and indices bind before prefix `@`» (grammar :745), and a short form is a call written otherwise (:987): `@` over the Frame `for` with `x`. A head `@T` is a TYPE head only where T is a TYPE, and nothing in this source makes `for` one. Corrected after helper's run of 22 December: I had the fused head `@for`, against my own section 8 of READER-FORMS; the Reader is right |
