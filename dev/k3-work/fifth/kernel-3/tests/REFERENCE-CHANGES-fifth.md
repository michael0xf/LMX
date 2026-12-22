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

Not moved, refused: 290's `q :@(N)(Model)` -- 4.2 «An attached round group can follow an `@` or `[]` prefix»: the second group follows no prefix; 5.3 gives no
group as a base.

reader-own: `grouped_type_heads` (4.2's own examples), `grouped_type_call` (`[](name)`, one prefix, one group, no base: the call of the head `[]`), `grouped_type_value`.
