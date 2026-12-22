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
