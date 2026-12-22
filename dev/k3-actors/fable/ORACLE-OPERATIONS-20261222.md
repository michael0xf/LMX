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
7. **Records whose operators stand only inside a square are held back** until line 6 below is answered.
   A group nested in a square has its ordinary context (`docs/spec/TERNARY_AND_SLICES.en.md` :41), so `x[(a := b)]`
   holds the assignment as an operation.

## Lines for the lead (not guessed)

1. **The conditional's refusals: whose are they?** The sentence says such a text «fail[s] preparation before
   effects». I wrote them as the Reader's refusals, since the Reader builds the operation; the accepted
   `string_mark_unfinished_conditional_no_tree` (a mark with `a ?` is ignored as malformed) agrees. If the refusal is
   a later stage's, the graph is `?:` with skipped positions instead. The place is open in every such record.
2. **An omitted LEFT side** (`:= a`, `(:= a b)`, `- x`): I wrote a skipped position, by rule 4. For `- x` the other
   reading is a refusal like the accepted `f(! x)`; but `!` has no binary form and `-` has one.
3. **`+2` after a space** (`1 +2`): by rule 6 the prefix plus over a known number folds to the number `2`.
4. **A minus in a square.** The table of §5.7 says the general parser gives `values[-1:1:0]` as the atoms `-`, `1`,
   …; my sample 09 of P0-COLON-EXPECTED has `[::-1]` as `atom "::"`, `atom "-1"`. One of the two has to give.
5. Not written, for want of a sentence: 255 `x: c.p->q` (an arrow of C inside a door's path?), 415 `(a b c) : = f()`
   (the record's name says refused; a spaced colon after a group is an atom by :1006 and `=` then compares it with the
   call), 807 `x: a == b` («`==` itself is not an LMX operation, and the translator refuses it», semantics :517: the
   translator, so the parser reads something; what?).
6. **What does the Reader build inside a square?** The table of §5.7 (grammar :1042-1052) gives the general parser's
   reading as atoms, glued signs included (`A [/: 0=0] B`: «the atoms `0`, `=`, `0`»; `values[-1:1:0]`: «atoms `-`,
   `1`, `:`, …»), and leaves the meaning to «Semantic analysis (building the clean graph)». The accepted records of
   the Reader's own reference fold `-1` in a square (`p0_10_suffix_slice`, `colon_09_slice_double_colon_folded`), so
   the Reader does more there than that column says. Which is it for `a[i + 1]`, `values[a?b:c]`,
   `values[alt ? 1]`: atoms, or operations with the spacing rule? Held back for it: 274, 277, 278, 279, 791, 425.
7. **`a . + b`** (752): a dot standing alone is an atom (grammar :433), so by rule 1 the plus takes the dot as its
   left operand: `a`, then `+` of `.` and `b`. Right by the rules and odd; not written.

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
| 270 | `return: a ? b` | REFUSED 207 ?:? | a question with no colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (line 1 for the lead) |
| 271 | `return: a ? : b` | REFUSED 207 ?:? | an absent first arm. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (line 1 for the lead) |
| 272 | `return: a ? b :` | REFUSED 207 ?:? | an absent second arm. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (line 1 for the lead) |
| 276 | `r: flag ? values[2:6]` | REFUSED 207 ?:? | the colon inside the square belongs to the square (docs/spec/TERNARY_AND_SLICES.en.md :28, «Nested bounded forms … have their own level»), so the question has no partner. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (line 1 for the lead) |
| 341 | `a .+ b` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 342 | `a .** b` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 343 | `a .**= b` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 344 | `a .:: b` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 347 | `a .= b` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 348 | `a.=(b)` | REFUSED 207 ?:? | «a generic dotted `.=` form is not introduced» (docs/spec/TERNARY_AND_SLICES.en.md :41); «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 349 | `x: [a b].+` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 353 | `x: a.::` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 354 | `x: (a b).+` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 375 | `x: 1.+2` | REFUSED 207 1:6 | «the first number in `1.+2` is `1.`» (grammar :204); the plus after it is glued on both sides. «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
| 377 | `x: 2.=3` | REFUSED 207 1:6 | the number is `2.` (grammar :204); the sign after it is glued on both sides. «`a-b` and `x:=5` are errors» (grammar :741): a binary sign needs a separator on both sides (:730); the place is the sign, as in the accepted sign_* records |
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
| 751 | `a .+ b` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 753 | `a  .+  b` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 754 | `a .+b` | REFUSED 207 ?:? | «There are no general `.op`, `..op` or `...op` abbreviations» (docs/spec/OPERATOR_DEPTH.en.md :19); the place is open (READER-FORMS R1) |
| 788 | `x: a?b:c` | REFUSED 207 1:5 | «A separate colon divides the alternatives» (grammar :779), and the question is a sign between two operands (:730): glued, it is refused at the question mark (READER-FORMS R4) |
| 789 | `x: a ? b: c` | REFUSED 207 ?:? | «In `flag ? a: b` the form `a: b` is now a Frame headed by `a`. The question mark has no partner, so the conditional expression is incomplete» (grammar :781). «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (line 1 for the lead) |
| 790 | `x: a ?b :c` | REFUSED 207 1:6 | «A separate colon divides the alternatives» (grammar :779), and the question is a sign between two operands (:730): glued, it is refused at the question mark (READER-FORMS R4) |
| 792 | `f(a?b:c)` | REFUSED 207 1:4 | «A separate colon divides the alternatives» (grammar :779), and the question is a sign between two operands (:730): glued, it is refused at the question mark (READER-FORMS R4) |
| 793 | `x: a ? 1 : 2 : 3` | REFUSED 207 ?:? | a surplus colon. «Unmatched questions, absent arms and surplus delimiters fail preparation before effects» (docs/spec/TERNARY_AND_SLICES.en.md :43); the place is open (line 1 for the lead) |
| 794 | `1 +2` | graph | «`1 +2` contains a separate `1` and unary `+2`, not addition» (grammar :741): two fields, the second the prefix operation; the prefix plus over a known number is folded (docs/spec/CORE.md :355), line 3 for the lead |
| 795 | `- x` | graph | a minus with a space after it adjoins nothing, so it is the binary sign (grammar :730) with its left side omitted: «A missing side in operator notation receives `nil` afresh» (semantics :3524). D, line 2 for the lead |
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
