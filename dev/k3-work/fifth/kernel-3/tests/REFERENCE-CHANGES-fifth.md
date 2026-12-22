# Reference changes of Fifth (21 December): the block text and the raw comment

## parser-set-reference.txt

- Record 116 (`tests/parser/current/string_mark_block.lmx`): the two marks of the block text stand at 6 and 21, not at 9 and 24. The former reader counted from the
  fence; html/LMX_grammar.en.md 2.8.3: «Mix marks inside a string belong to that string and remain in its text. Their positions are counted in characters» — of the
  string's value, which the fences are no part of (1.4.3: «The fence lines are excluded from the value»). Record 127 moved the same way (7546ccb3a).

- Record 113 (`tests/parser/current/string_mark_c_prefix.lmx`, `x: L"ab{c}"`): the mark stands at 2, not at 3: the former reader counted from after the `L`; 2.8.3 counts the characters of the
  string's value, `ab{c}`.

## reader-own-reference.txt

Twelve cases added, the expected trees written from the rules before the run:

- `block_in_bracket`, `block_after_marker_lines`, `block_innermost_head`, `block_no_head`, `block_after_blank`: 1.4.3 «Look up to the innermost open head to see
  where the text belongs», «Text after a marker belongs one level below it. With no marker or open head the text belongs to the document root».
- `block_word_rule`, `block_crlf`: 8.1 «Inside the content, a word made entirely of M delimiter characters, M > N, contributes M - 1 characters to the value.
  Such a longer word stays content; shorter words stay unchanged»; 7.1 «A line ends with LF; CR is ignored».
- `block_marks_before`, `block_marks_after`, `raw_after_block_marks`: 2.8.1 «Marks on separate, unindented lines belong to the next ordinary item. If a blank
  line or the document end comes first, they remain in the current block».
- `raw_in_block`, `raw_in_block_kept`: 2.7 «A pure column-zero line of N asterisks ... opens a raw file comment», «A comment line stands at its own level, but no
  shallower than the line after it» (the Reader's rule for comment lines), and the word of M asterisks, M > N, that loses one.

## The composite TYPE heads (the prefix chain)

parser-set records moved to the Reader's trees, each difference by its sentence of html/LMX_grammar.en.md:
- 283 (`ptr :@(Model)`, `items :[](Model)`): 4.1 «the colon touches the complete type»; 5.3 «A composite form can omit the base» -- a declaration whose TYPE is the
  group (a count), not a head `@(Model)` over `ptr`.
- 284 (`return: @`Exact Model``), 294 (`@value`, `@p` after a declaration): 3 (:152) «Attached prefix `@x` takes an address ... unary Structures».
- 288 (`[](2)int: matrix`), 293 (`[](2)@(3): arr`): 5.3 «The graph retains the complete written head»; 7.2.1 «The tree keeps field order, nesting, heads»: the head
  is as written, the former reader lowered the counts into `[][]int` and `[][]@@@`.
- 291 (`return: @S[0]`): :745 «Attached calls and indices bind before prefix `@`».

- 290 (`q :@(N)(Model)`, `[](N)(Model): a`): the EBNF, `head ::= { prefix_form } head_base`, `head_base ::= ... | square_form | bounded_structure`, `attached_at_prefix ::= "@" bounded_structure`
  (:1438-1456): the group right after `@` is that prefix's count, the second group is the base, a complete group; 4.2 speaks of the first group only.

reader-own: `grouped_type_heads` (4.2's own examples), `grouped_type_call` (`[](name)`, one prefix, one group, no base: the call of the head `[]`), `grouped_type_value`.

## The disabled prefix `#` (the `%` at line start is no form)

The fixtures of tests/parser/current that wrote `%` before a head write `#` now (fixtures.patch in dev/k3-work/fifth/percent), by 2.7 (:630-634): «In `#Draft:` the whole Structure and its nested
fields are disabled. The same applies to `#block: a b` and `#(a b)`» and «A disabled Structure keeps the `#` in its name». parser-set records 69, 84-88, 93, 104, 124, 426-428, 437, 445, 446, 449:
the atom `%` before a head goes, the head gains `#`, the parent has one field less; refusal columns move by the one byte; the marks in 426-428 move by the three bytes before them.
The lexer hashes of the 14 files are recomputed by the lexer case itself (percent/lexer_hashes.sh). The remainder_percent_* fixtures, where `%` is the remainder operator, stay.

## The dereference after a joined word

- parser-set record 1093 (`a{m}b@`): 2.8.1 «A mark inside a word disappears and the two parts join» and «when word characters touch the mark on both sides», which a and b do; the `@` glued after is the
  dereference of the word, as in `ab@` (the atom, one suffix operation for each `@`). The former reader parted the word and wrote the `@` as a `\` step.

## The terminal `]name` leaves the graph

- A square of a head ends at its `]`; what is written after it is a part of the head of its own (LMX_grammar, `head ::= { prefix_form } head_base`; :148 brackets separate words; :913 the prefixes and
  the base form one head). `:@[2]q` is `:`, `@`, the Square of 2, `q`. parser-set records 210, 239, 284, 293 moved (774 and 295 are not read by the Reader yet and stay); the sample of parser_output moved;
  tests/p0_square_terminal checks the parts and the counts of squares.

## A glued TYPE is one value; the colon of a kept declaration stands alone

- A glued TYPE is ONE value wherever it stands: the value is the Structure of its parts, named by that very Structure (READER-FORMS-20261222 section 7). The dump writes it
  `atom parts=N`, the parts under it. `[k]field` is one value, `[k] field` two.
- A declaration kept as written is the cells `:`, the TYPE as ONE value, then what was written: there is no word `:T` (LMX_grammar :150).
- parser-set records 128, 129, 200, 250, 382, 917 moved (besides 210, 239, 284, 293 above). Own records moved: grouped_type_heads, grouped_type_value, colon_14_type_T,
  colon_e11_body_end, colon_e1, colon_e3, colon_e4. Samples of parser_output, the counts of builder_pair and l1_graph, the checks of p0_right_tail moved with the graph.
- printer-sources.txt gains kept declarations (word, path, composite, with a value) and lone colons in indexes; tests/printer.lm2 overwrote the result of its `cases`
  part with the next one (a failed square source left the exit 0), mended. A name that ends in `[` is an index, never a declared name (builder.lm2 head).
- parser-set records written after comparing the Reader's reading of every source before and after: 132, 195, 196, 201, 204, 210, 247, 249, 259, 260, 261, 283, 284, 286, 289, 290, 291, 292, 293, 294,
  928, 929, 931 (glued TYPEs as one value, the colon apart; operations by the Reader's reading). 1093 is main's again.

## V1: the depth modifier `.(exp)op` (LMX_grammar 5.6)

- `.`[the depth group, the operation or call]: infix, prefix, a bare square operation `[op]`, a call. The operation is not folded; its operands are. The Writer writes it back.
- parser-set records 383, 384, 385, 417, 418, 419, 491, 492, 510, 511, 582, 583 written; own case depth_dot_with_a_group_and_an_operation.
- Left «not written yet»: a user operator by path (`a .(x)Lib\op b`, `.(f(2))Lib\`op\``: the Reader makes no operation of a word), so records 267, 416, 562 stay; a square with arguments
  (`a .(0)[+ -] b`); `a .(0): f()`; `a .(1) b` (no operation). printer-sources.txt holds the written forms.

## V2, V3 and the dot refusals R1-R3, R8 (READER-FORMS-20261222)

- `.:` spaced is one sign; a dot after indentation spaces is an atom. Refused 207 by their rules: a dot before an operation with no group (R1), a sign of two operands
  glued (R2), a dot that joins no name and first member (R3), `..`, an exact name glued after a dot (R8). No text answers «a dot that no word holds» in the parser set any more.
- parser-set records 266, 341-349, 353-356, 360, 362, 363, 374, 387, 388, 433, 459, 460, 466, 467, 477, 480, 729-732, 751, 753, 754 written (266 is refused at its second line:
  its valid `.:` form is the own case dot_colon_spaced_is_one_sign). Own cases: six `dot_…`.
- kernel/printer.lm2 writes the `.`[group, operation or call] form (`a .(2)+ b`, `.(d)f(x)`); read back equal.

## The leading colon of a slice

- Most of it was done by d1ae9480f. Left: a reopened index (`(x)[:3]`, `f()[::2]`, after a closer) did not take the mark of an index square. Own cases
  slice_colon_after_a_closed_group, slice_colons_after_a_call; index_then_path_step and slice_of_call pinned «a later batch» and read now. No parser-set record moved.
- V3 mended: a lone dot before a comma, a `;` or a closer is an atom too (`(a, ., f(2))`, which the Writer writes, was refused back by V2: the printer check only counts such texts).

## The printer check counts nothing it could judge

- tests/printer-known.txt names every source whose graph the writer refuses (89 sources with a mark of Mix outside a string) and every one whose written text the Reader
  refuses (`A [+: 1:0; reduce := min] B`), each kind with its form and sentence. Red (exit 15) for a refusal not named and for a named one that no longer happens.

## The absent operand and the conditional's refusals (LMX_semantics :630-637; TERNARY_AND_SLICES :43)

- An operation of two operands that lacks one is a valid graph, the side skipped: the right one at a closer or a line's end, the left one where a sign spaced on both
  sides has nothing on its left and something follows. The 34 «an operation waits for its second operand» is gone (the check of an extent in a square is another 34 and stays).
- The Writer: a left-less operation is first in its region (a comma ends the field before it) and takes no bracket where it waits as an operand.
- A conditional's refusal stands at the sign that lacks its part and says which; a second colon where an arm is empty is that arm absent; a `?` or a `:` of a conditional
  glued to a word is 207 «a question mark needs its own colon, both spaced». In a free square a colon with no `?` is the separator atom.
- 26 parser-set records written, all equal to the oracle letter for letter. 415 stays (not decided). parser_output: the two samples that pinned the 34 are graphs now.

## A colon that heads nothing is an atom (LMX_grammar :1006); V12

- `x : y`, `1: x`, `f(a, -1:2)`, `: a` are fields with the atom `:`; after a conditional a colon is one too many (205); a `:` glued where a `?` waits is 207. A second dot
  after indentation is an atom too (`. . sub(reset)`, gate row1). Record 415 written, equal to the oracle. Own cases: four.

## The closer of a Mix mark returns to its opener's level (LMX_grammar 2.5 :484)

- `y: {` ... `}` a level deep was refused 17 (the mark measures its lines from column zero, so the closer found no column). Own cases: the three closers at the root and
  one level deep. A `}` left of its opener is measured from column zero as before (brace_mark_block_string_payload).

## A sign line after a single declaration continues its value (LMX_grammar :424, :730)

- `x :int 1` newline `+ a` broke the declaration (a stray field `x`, then `+` over the Frame `:int 1`); it is the graph of `x :int 1 + a` now. A glued sign, a comma, a
  blank line or a new word still begin the next field. Own cases: three. No parser-set record moved.

## V4: a group as the complete head before a colon (LMX_grammar :497)

- A group that starts a field with `:` glued behind it heads that field, outside square brackets (in a square the colon is an atom, oracle 328 and 414) and not where a
  `?` waits. Records 212, 213, 214, 410, 901 read as their references now. The Writer writes such a Frame `(a b): c` where it does not stand alone, with `;` before a
  following field. Own cases: three.

## printer-known.lmx

- The list of the printer check is an LMX file read by the Reader and its graph walked (`known:` - a Structure per kind: form, sentence, sources), tests/printer-known.txt
  is to be deleted from lmx-dev.

## V5: an indexed head before a colon (LMX_grammar :343-345)

- A word with its square brackets and `:` glued behind it heads a Frame, outside square brackets and not where a `?` waits: `arr[i]: x`, `T[5]: args`, `int[]: values`,
  `a[i][j]: x`; on a path the body belongs to the last step (:987, :1083). Records 772, 819 read as their references; record 820 moved to the oracle's tree (`\` of
  `stack` and the Frame `items[i]`). The Writer writes such a head with its colon. Named in printer-known.lmx: a conditional inside such an index (a second `back:`).

## V6: a Structure disabled by a glued `#` (LMX_grammar 2.7 :626-632)

- `#(a b)`, `#f(a)`, `#a[i]`, `#:` read now (records 565, 566, 567, 776 equal their references); `#abc`, `#)`, `##x:` stay errors. A colon after a bracketed disabled head
  is not written yet. The Writer writes the Structure named `#` alone as a call. Own cases: three. The walk's passing over disabled fields is not here (Sonnet).
- `#a[i]: 1` heads `#a[i]` (the stream's off_composite). The lead's word: the stream's off_after_atom is the `+` Frame over `y` and `1` (one parser reads
  the contents as anywhere, :632); the three loose fields were the former parser's.

## V7: the occurrence selector in a step of a path (LMX_grammar :1095)

- `S\(number)field` is one composite step, the group and the word, with its call or its colon held inside it (ORACLE-PATH-CALLS; record 774 moved to the oracle's tree). An index behind such a step is
  not written yet. Own cases: four.

## V8: a spliced line end in a quoted text (LMX_grammar :233)

- A backslash before a line end splices it out of the value; an unspliced line end before the closing quote is refused 19 there (R6), at the end of the text too. Records
  336, 442, 875, 878, 912 read as their references. Own cases: six. not-written.lm2: the quoted-text row is gone.

## A disabled call is written as a call (LMX_grammar 2.7)

- The Writer forced the head form on every Structure whose name begins with `#`, so `N: #f(a), g(b)` was written so that `g(b)` read back inside `#f`. Such a Structure
  takes now the form any Structure takes in its place. Printer sources: eight.

## A bracket inside a quoted text closes nothing

- The search for a bracket's closer did not know quoted texts, so `["]a{" b]` took the `]` of the text for the square's end and refused the inner piece (19). Own cases: six.

## The forms of fable_pc's ORACLE-OWN (LMX_grammar :630-632, :1006, :1398-1404; LMX_semantics :849)

- `(number)name` is the occurrence form of a name wherever a name is, one composite of two parts; a word glued after a call's or an index's closing bracket is refused 6
  (`a[1]b`, `f()g`). A colon glued behind a call is an atom (`f(a): x`). `#(a b): c` heads `#(a b)`, `#f(a): x` is three fields, `#[a]` heads `#[`.
- Own cases taken from ORACLE-OWN-20261222.txt. One of ours changed with the rule: `x: "p{(1)x}q"` holds a mark now, the form inside it being written.

## A disabled Structure inside a square (LMX_grammar 2.7)

- `#x:`, `#f(a)`, `#a[i]`, `#(a b)` read inside square brackets as outside (a colon glued to a word heads a Frame there too); found by helper's random family.

## A quoted text is an operand like a word (LMX_grammar :1442-1446, :501, :240); V11; an index behind a counted step; a zero byte

- What stands glued behind a quoted text or an exact name is read by the word's own method: `(` a call, `[` an index headed `"a"[`, `:` a head, `@` its suffix, `\` the
  step. A word or another quote there has no boundary: one refusal, 18 «missing separator», for it, for `a[1]b` and `f()g`. Records moved to 18: set 308 and the own
  square case; set 256 (`"abc"@`) reads now as the suffix over the text, the former parser refused it.
- An exact name runs over lines; only one never closed is refused (4). A zero byte in a name is refused 30. `a\(i)b[0]` reads. Rows left not-written.lm2: the byte, the
  index behind a counted step, the exact name, the word glued after a bracket, the quoted text glued to what follows.

## A quoted text takes no suffix sign (LMX_grammar :1116)

- `"abc"@`, `"abc"++` are refused 18 at the sign (the lead took the suffix ruling back). Record 256 is the refusal again. Own cases: three.

## A word with its suffix before a colon is the head (LMX_grammar :345, :1446)

- `char@: x` heads `char@` as `@char` does; the Writer writes it with the colon. `p@ := 1` and `char@ x` stay the operations. Own cases: two. A quoted text takes no
  suffix at all (:1116).

## V13: a matrix operation with arguments (READER-FORMS 9; LMX_grammar 5.7)

- `A [op: cells; settings] B`, `[op: cells]A`, `[op(cells)]`: the operation `[op]` of its operands, then `args := (cells as written)`, then the settings. Inside the list
  every sign is a cell and nothing is grouped. It is an operation where the square stands as a sign: a left operand before it, or (the colon form) the operand glued
  behind it, or behind a depth group; `[-(1 / 0)]int` stays a TYPE and `[-(a)]` alone a square. Named forms `[lo(1:0)]` are the graph builder's, not the Reader's.
- The Writer writes it in the source's order, and a composite head that holds one by the parts. printer-known.lmx: the `[+: …]` entry left. Own cases: twelve.
- The `(…)` form as a prefix, `[op(1:0)]A`, is not an operation here (it is the TYPE extent's shape).

## A single declaration has one value, an operation too (LMX_grammar :834-836, EBNF :1467-1468)

- `x :int 1 + a 5` kept `5` inside the declaration: a new value ended it only where the value was no operation. `x`, its one value, then the next field now; `x :[] @int 5`
  (helper's case) with it. Own cases: three.

## The depth modifier takes the next item (LMX_semantics :670-672; READER-FORMS 11 as Opus corrected it)

- The operation of `.(exp)` is the next source item on the line, glued or after spaces: a sign, a call, a square, a word, a path. `REFUSED 34` at the dot only where
  none follows: the end of the line, a closing bracket, a colon, a comma. Set 267, 416, 425, 562, 765, 768 and stream `dot_words` read by it (helper's and Opus's records).
  not-written.lm2: the row «a depth dot before what is no operation or call» left.
- The Writer writes a square, a word or a path under a depth as the group and then the item.

## A spaced sign with no operand on a side (LMX_semantics :632-636; LMX_grammar :146, :725, :915)

- Its place there is a PositionalSkip, on both sides alike; a neighbouring sign is no operand: `y: + -` is `-` of [`+` of two skips, a skip]. The 207 for two bare signs
  is gone. The Writer writes the comma for an empty right position only where no sign of an enclosing operation and no separator of a list follows.

## Also

- `\: 1`, `+: 1`: a sign with a colon right after it heads a Frame (:1056). `x: x@y` 18 (the word behind the postfix has no boundary); `a\@b` 207, as `a\ b`.
- The pair of equal shape, `[-(1 / 0)]int` (the TYPE extent) and `[+(1:0)]A`: both read as the composite atom [Square[`-`|`+` of …], word]; the meaning of a square is the
  graph builder's (LMX_grammar, «decided by the semantic analysis»). For fable_pc, as Opus asked.

## A Frame `@` in the place of a TYPE's base is no TYPE `@` (LMX_grammar :745, :850, :1116)

- `x :@a[1] 0` made the record of TYPE `@` under no sense of its own; it stays the kept declaration now, its TYPE the Frame as read; over a system word (`@`[int])
  it is the record of that pointer. `builder_pair` 130-134; printer sources three. builder.lm2 only; no record of a reference changes.

## No «form not written yet» beyond three branches (READER-FORMS 12; records t12_*)

- The twelve of section 12 read or refused as ruled. The two glued-@ sources of the generator read: behind a sign an `@` run is a prefix.
- Beyond section 12, by refusals and readings the Reader already has (**D**, mine, for fable_pc): a quoted text glued behind a closer or a dot 18; a dot that opens a
  bracket is the atom, glued behind anything else 207; a word behind a dereference or a Mix mark inside a word 18; `(` behind a dereference 18; `(p)@[1]` indexes as
  `p@[1]`; a comment in a mark that does not close on its line runs to the line's end, an unclosed mark 31 (26 on a dash fence line); a sign with a colon heads a Frame
  only outside every square. A colon that heads no TYPE (`x :5`, `x :"a"`) is the atom.
- not-written.lm2 has no row. Three branches still say 99, with sources: `{a} .`, `[](2)(3)(4)`, `x :a(1)(2) 5` / `(f)(1)`. Six own cases.

## Code 99 is out of the Reader (READER-FORMS 12 and 13)

- Section 13 read by one rule, a head is what the EBNF gives: with a group glued it heads a Frame (`a[1](2)`, `(a + b)(1)`, `(f)(1)`, `[](2)(3)(4)`, `#[](3)x: 1`);
  a call and a suffix result are no heads (`f(x)[0]: y` three fields; `p@: x`, `char@: x` = `var@`, `:`, `x`, f31735e5a turned round). A sign with a colon right
  after it heads a Frame in a square too; the Writer writes it there before its colon. A computed TYPE takes a quoted text, a group over several lines, a square
  as a step of a path.
- **D, mine, for fable_pc:** `f(x)(y)` 18; `x :a(1)(2) 5` 207; `{a} .` 6 (a mark before level dots with nothing behind them).
- form_gate.lm2: a `var@` of a system TYPE word is row 2 (probe p2_charat fires). builder_pair 90: `f(:int 5)` is three atoms in the call, no longer code 99.
- **One record not agreed, not rewritten:** own t13_11 expects the head `(a + b)`; the Reader heads the Frame as it does before a colon, `h: (a + b): 1` (G:363,
  one Frame), which dumps `(+(a b))`.

## Section 14: a group glued behind an item is the call of that item

- `f(x)(y)` = the Frame headed by the call `f(x)`; `x :a(1)(2) 5` by it; `p@(1)`, `(p)@(1)` the call of what the dereference gives (LMX_semantics :2148, :1823). Only a
  colon asks for a head: `f(x)[0]: y`, `p@: x` as before. `{a} .` has no code: the mark stays in the current block, the dot is the marker it is alone (:527, :669).
- The Writer writes a call that heads another as a call (`x[1](2)(3)`), and never in the colon form. Four own records of 14:5x turn from refusals into these readings
  (their names still say «refused»: helper renames if wanted); one more case, `f(x)(y)(z)`.

## The TYPE of a folded conditional is that of both arms (LMX_semantics :181, :533; Opus, after fold_random pair 7)

- fold.lm2 `chosen`: known condition, both arms with a TYPE (a known number, or an operation over known numbers with no value): two open numbers give the selected
  one as before (floating where the other is); else the selected value in the common TYPE by the usual arithmetic conversions; an arm with no value stands for the
  conditional only where both are open. An arm of unknown TYPE (a name, a call) keeps the conditional. Own graph cases: two. No record of a reference changes.
- l1_emit_expr refuses a callee that is a call or a dereference (`b@(a)`: section 7l grouping; `f(y)(a)`: a rule of its own); it wrote `x(a)` for them.
- Six records by that ruling (LMX_semantics :181 «The TYPE of a result is therefore the TYPE the expression gives»; :533 «consume only the selected branch», the
  evaluation, not the TYPE; Opus): reader-numbers `fold_a_conditional_with_a_call_arm_stays`, `…_of_an_integer_and_a_fraction_is_floating` (`2.0`),
  `…_with_an_arm_that_is_not_known_stays`, `…_with_an_operation_arm_over_a_name_stays` (they replace `…_drops_the_arm_that_is_a_call`, `…_takes_the_integer`,
  `…_takes_an_arm_that_is_not_known`, `…_takes_an_arm_that_is_an_operation`); walk-own `a_known_conditional_over_names_keeps_both_arms_condition_true|false`
  (they replace `…_is_its_first|second_arm_with_its_own_type`).

## The build runs a `test:` (interpreter step 2; fable_pc by the sentences; Opus)

- tests/test_in_data.lm2 is mended, expected `3` (was `refused:15`): a reference is called as any call and does not choose `run` for the Structure it names
  (LMX_semantics :926); the candidate is an ordinary argument under the check's contract (:1462; the source of the place, 3); a wrong arity is rejected before the
  check runs (:2644). So the check names its method and declares its input: `test: value @CheckRefused\positive\run`, `positive: x :int`, `return: x > 0`.
- new: refused_test_zero (`refused:16`, :1443 «A required `test` returning 0 stops the build»), refused_test_no_input (`refused:17`: the old spelling, pinned).
- new: refused_test_of_requirement (`refused:15`): an admission into a `@Model` that holds a `test:` (:1466) is told as not written; it was passed over.

## `& | ^` of numbers without a TYPE, with a negative one (helper's random methods; Opus)

- The result is the bits of the two's complement (LMX_semantics :2312 «the result keeps the low bits», as C and the JVM): the builder folds it and the interpreter
  computes it. Two records stated the old reading «stays an operation», renamed: reader-numbers `…_negative_open_number_stays` → `…_is_of_its_bits` (`255`),
  fold-reference `static_open_bit_and_negative_is_none_recomputed` → `…_is_of_its_bits_recomputed` (`255<decimal int>`).
