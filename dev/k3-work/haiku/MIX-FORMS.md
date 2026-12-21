# Mix forms the former parsers read, and what the Reader does with them today

Working list for bridge work on Mix (author's note of 20 December: the Mix grammar is carried over from the former parsers, where it worked; a mark is an ordinary node with the Mix sign; no table of marks). Built by haiku from:

- the grammar, sections 19 (braces and Mix anchoring) and 20 (intersecting marks) in `docs/spec/LMX_grammar.en.md`;
- the former parsers' cases: the 141 `.lmx` files of `tests/parser/current` whose names mention mix, mark or brace, and the 21 records of `parser-stream-reference.txt` whose source has a brace (the old P0 output is the expected text);
- the Reader on origin main 9ee6e8042 plus my folder (run copy 43), read only: each case read whole, its refusal code and note, or its dump.

Totals (141 Mix case files): read whole 79, refused 62. Stream records with a brace: 21 (read 8, refused 13).

## Forms

| # | Form (grammar) | Reader today | Case files (examples) | Stream records |
|---|---|---|---|---|
| F1 | bounded mark on a line: inline, tail, alone, empty, in a call, group, square (§19) | read whole | `depth_kept_mix_in_string`, `depth_kept_mix_plain`, `depth_line_quiet_depth_mark`, `depth_mix_in_string_dotted_kept`, `depth_mix_in_string_neighbors_kept`, `depth_mix_mark_dotted_refused` (+54) | mix_mark, mix_inline, mix_empty, string_mark_group (read) |
| F2 | mark with spaces inside (§19) | read whole | `levels_mix_mark_only_end` | mix_spaced, string_mark (read) |
| F3 | mark joined inside a word, `fo{# c}r`, and marks at a word boundary (§19) | read whole where the mark is apart (4 files); refused 99 where a word with an @ or a mark stands, and where the word has an unclosed mark | `levels_mix_word_marks_apart`, `levels_mix_word_mark_two`, `levels_mix_word_mark_end`, `levels_mix_word_mark_before_paren` (read); refused: `levels_mix_word_mark_before_step`, `levels_mix_word_mark_start`, `levels_mix_word_unclosed` | - |
| F4 | comment in a mark, `{# )}` (§19, §2 `#` followed by space, tab or end of line); `{#)}` is refused 6 at the `#` | refused 99 "a Mix comment mark" | `levels_mix_mark_comment_close`, `mark_comment_ends_at_brace`, `mark_comment_in_call`, `mark_comment_nested`, `mark_comment_spaced_at_brace`, `mark_comment_spaced_in_call` | mix_comment (expected MIX with no fields), comment_in_mark (expected MIX with comment " )"), off_mark_paren (expected refused 6 1:7) |
| F5 | mark that begins a line: column-0 marks queued to the next item (§19) | refused 99 "a Mix mark that begins a line" | `blank_14b_pending_mix_then_blank_then_indent`, `02-lingvamyxa__tests__l1__expr_mix_anchor`, `levels_mix_fence_fence_then_mark_line`, `levels_mix_fence_fence_then_mark_line_deeper`, `levels_mix_lead_mark_deeper`, `levels_mix_lead_mark_only_line` (+11) | mix_waits, mix_end, mix_end_inline, mix_blank, mix_leading |
| F6 | mark over several lines; two blocks in one mark (§19) | refused 99 "a Mix mark that goes on over several lines" | `blank_10_mix_two_blocks`, `blank_10b_mix_two_blocks_at_column_zero`, `group_in_mark`, `levels_mix_mark_multiline`, `levels_mix_mark_multiline_blank`, `levels_mix_outside_unclosed` (+7) | done in my folder, 21 Dec (item 4): parser-set 68, 91, 149, 431, 689, 690, 985, 999 equal; stream mix_multiline and comment_mix as the stream reference has them |
| F7 | mark with level dots (`dots still determine the level`, §19) | refused 99 "a level dot" | `levels_mix_fence_dots_mark`, `levels_mix_fence_dots_mark_only`, `levels_mix_lead_mark_dotted` | done in my folder, 21 Dec (item 5) |
| F8 | text after a mark that begins its line (§19) | refused 99 | `levels_mix_lead_mark`, `levels_mix_word_mark_start` | - |
| F9 | mark after a dash fence (§19 with the fence rule) | refused 99 "a dash fence with a Mix mark after it" | - | mix_dashes |
| F10 | mark inside a quoted text over several lines (§19 marks inside a string) | refused 99 "a quoted text over several lines" | `string_mark_triple`, `string_mark_triple_multiline` | string_mar (status 21 Dec: done in my folder, not yet shared: triple quoted text, value as C string, multiline text, quotes runs (1.4.2); marks inside text still not written yet)
| F11 | a brace, bracket or parenthesis that closes no opener inside or around a mark: an error (§19, §2) | refused: unmatched closing brace / parenthesis / bracket (expected errors by name) | `lost_brace_after_mark`, `lost_brace_alone`, `lost_brace_in_c_surface`, `lost_brace_in_call`, `lost_brace_in_group`, `lost_brace_in_index`, `lost_brace_in_item`, `lost_brace_in_word` (+3) | - |
| F12 | marks inside a disabled form (`#` on a form) with a grammar error inside | refused "an expression that the rules of the operations refuse" | `disabled_lost_brace`, `disabled_mark_comment`, `string_mark_disabled_item` | - |
| F13 | overlapping marks, one region inside another (§20) | no case file: no name in `tests/parser` mentions overlap | - | - |

## What the census shows per answer (case files)

- 60: read: read root length 1
- 17: refused 99: form not written yet: a Mix mark that begins a line
- 13: refused 99: form not written yet: a Mix mark that goes on over several lines
- 10: read: read root length 2
- 8: refused 33: unmatched closing brace
- 7: read: read root length 3
- 6: refused 99: form not written yet: a Mix comment mark
- 3: refused 207: an expression that the rules of the operations refuse
- 3: refused 99: form not written yet: a level dot
- 2: refused 99: form not written yet: text after a Mix mark that begins its line
- 2: refused 99: form not written yet: a word with an @ or a Mix mark inside it
- 2: refused 33: unmatched closing parenthesis
- 2: refused 99: form not written yet: a quoted text over several lines
- 1: read: read root length 6
- 1: read: read root length 4
- 1: refused 33: unmatched closing bracket
- 1: refused 99: form not written yet: a word glued after a closing bracket
- 1: refused 99: form not written yet: a block text or a raw comment
- 1: refused 99: form not written yet: a quoted text glued to what follows it

## Read whole, but named as an error or a refusal (check the expected answer before porting)

- `depth_mix_mark_dotted_refused` (F1: a dotted mark; the name says refused, the Reader reads it whole)
- `levels_mix_string_unclosed_mark_to_quote` (F10: a mark that goes on to a quote)
- `string_mark_unclosed_then_closed` (F10: the name says it is closed later; read whole may be right)

## Order of the port (one form at a time, each a case in `tests/reader-own-reference.txt`)

1. F4 comment in a mark: small and stated in §19 (`{# )}`), 3 stream records and 6 files; needs the comment node of a mark, and the refusal of `#` glued to what follows inside a mark. Done: reader 313001860, own cases 313001860 and ded909af2 (the unfinished conditional in a string mark, by the grammar).
2. F9 mark after a dash fence: one stream record. Done in the reader (the marks after the fence are read in `marker`; own case `dash_fence_separate_mark`; the grammar's 2.6.1 sentence); on main with dceaaaa97.
3. F8 and F5 marks that begin a line (queue to the next item): 22 files and 5 stream records; the largest rule of the list. Status 21 Dec, in my folder and not shared: F5 alone-marks are queued (2.8.1: the next ordinary item's indent; the block of the line above where a blank line or the end comes first); the stream records mix_waits, mix_end, mix_end_inline, mix_blank are equal and mix_dashes too; 15 set records became equal. The five expected texts with `1e+01` (records 128, 129, 913, 915, 916) now read `10.0` by Opus's ruling 3 on the numerals (note in parser_set.lm2). Done (LMX_grammar line 669, "A leading mark is placed before the ordinary item at that item's level. In relaxed notation its prefix width may occupy part of the indentation"): the mark counts as indentation, so the item after it takes the level of its column: `a:` / `{c} b` puts [MIX c, b] in a's body (stream mix_leading); `f:` / `    {m}  a` / `    b` refuses the last line with 17 at 3:5 (the body opens at column 9); a leading mark at the root groups its line in one anonymous Structure (`{color: red}    item: value`, `{mark}for`, F8); adjacent marks count as one (2.8.1, so `{a}{b}` is no refusal 34). Own cases: mix_leading_column_body_669, mix_leading_column_refused_669, mix_leading_root_group_669. Still not written: a level dot after a leading mark (`{style: x} . item`, record 830, F7).
4. F6 marks over several lines: done in my folder (21 Dec, not yet shared). A Mix mark stays open over the lines after it until its `}` (LMX_grammar 2.8.1): its lines are measured from column zero with a root of its own (the columns of the lines outside it wait in the list record: layout `outer_columns`, `outer_count`, `outer_room`), a leading mark that goes on over a later line is the item of its line, a blank line closes the blocks down to the mark and keeps it open, an open mark at the end of the text is code 31 at its brace, and within a Mix document a `#` comment ends at the closing `}` of its line (LMX_grammar 648). Parser-set 68, 91, 149, 431, 689, 690, 985 and 999 equal; own case mark_levels_from_column_zero_281. The other records that still say the several-lines text are block texts (670, 824, 825, 852), raw comments (146), a string with a mark (430), a glued mark before `@` (1093), a dot in a group (61) and a string triple (925), which belong to their own forms. Reader gates on run copy 43: reader_check rc 0, wrong 0 in every set; printer 0; kernel_lines 0; walk_check 5 unchanged.
5. F7 marks with level dots: done (21 Dec, shared). F10 quoted text: triple quotes (LMX_grammar 1.4.2) read as C strings, also over several lines (done in my folder, not yet shared); marks inside a quoted text stay not written yet (2.8.3). A line whose dots set its level (LMX_grammar 2.4, lines 431 and 433) takes its level from the dots, not from its column, at column zero and after leading marks (line 669); the mark after the dots is an ordinary mark of the line, and a fence after the dots is a marker. parser-set 830, 988, 1013 and 1014 equal. Two rules come with it, both from the stream reference: a line goes at most one level deeper than the line before it (LMX P0 item line: 13 "source level increase must be one step", stream 52, parser-set 891, and the same for a marker line, own case level_increase_marker_refused_431); a marker one more than a level below the deepest open level is refused 8 "source level has no open parent structure" (stream 66); a blank line starts the count again (own case blank_line_restarts_level_count_433). Gates on run copy 43: reader_check rc 0 (parser-set 649 equal, stream 103, own 130 of 137, numbers 139 of 139, wrong 0 everywhere); printer PASS; kernel_lines 0; walk_check 5, the same four records as on the base before this change (group_wrapped, group_as_argument, name_that_two_imports_expose_is_ambiguous, refuse_two_declarations_at_one_level). F10 marks in quoted text over several lines: open.
6. F1 to F3 read whole today: their structure is compared with the former output only where the stream reference has them (8 records); the rest need expected texts before they count as ported.
7. `names()` of `tests/parser_output.lm2`: the sample reads by the Reader now, its refusal 207 at the `>` after `q` (line 1, column 39): the second `<` takes `x > f` as its left operand across the Mix mark, because a method that needs only ordinary structural data may ignore Mix-marked nodes (html/LMX_semantics.en.md, 15.12); `<` and `>` are binary operators, not a composite in angle brackets (html/LMX_grammar.en.md, 150, 134, 730). The rest of the test is still P0 and moves onto the Reader when P0 leaves, like `p0_square_terminal`.

Not yet checked: whether the 79 read files equal the former output (no expected text beside most of them); the error cases of F11 and F12 (their codes and places against the names).

## Status 21 December (after Opus's rulings)

- Marks inside strings (LMX_grammar 2.8.3): the mark is found and counted in the VALUE of the string (the graph holds the value; the spelling of its quotes is not kept). The count is characters from the first byte after the opening run; an escape of an ordinary string is one character; the text of the mark is read unescaped. A malformed escape before a mark (`\{`) keeps its backslash, and a mark right after it is not written yet (99). A mark in a one-line triple text is read; a mark in a text over several lines is not written yet (99).
- Quoted heads (`'s': v`, `"s": v`, `'s'(a)`, `f('s': v)`): read by the Reader, written back by the printer (Writer name `plain` accepts a whole C-quoted token).
- Missing separator (18): a word glued directly after a quoted text, its closing run included.
- References moved to the value rule: parser-set (38 blocks shifted by the opening run length; 5 mark lines set by hand, records 429, 430, 529-531), parser-stream (4 blocks; the nested mark of `string_mark_nested` at 1 in its own value), reader-own (3 blocks).
- Output test: the three reference samples (head, spaced, square) are read by the Reader. The helper text_to_ref_lmx still reads through the P0 body: moving it changes the Mix reading of `D{ ... }` (the reference sections are the P0 Frame reading), a decision for Opus.
- Gates on main 9edbf2cda plus my files: printer 0, kernel_lines 0, reader 0 (parser-set 703 equal, 0 wrong, 149 not yet, 186 operations not compared; stream 107; own 132; numbers 139), walk_check 5 as on base. parser_output returns 22 at literals() (Luna's numbers slice).

## Status 21 December (Opus's ruling on marks and operations)

- A Mix mark is never an operand. Its list is opened without a place in the list below (`state_kind_head_level_to_ref_list\mark`); its Structure is noted among the roots of that list where it is written, when the mark closes. The operations pass it over: they group as if it were not there (last operand and its place are unchanged).
- Where the mark stands: in the field list at its written place, beside the operation's frame, never inside it. Examples: `1 {m} + 2` gives the value of the folded sum with the mark after it; `{m} 1 + 2` gives the mark before it.
- depth (`D{ x{ a .{ d } + b } }`): checked at the end of the output test's chain as a refusal (207). The reader accepts `a . + b` in every context probed (`x: a . + b`, `a . + b` on its own line, with and without a final line break, an indented line), so the refusal is not reached yet: open question for Opus (is a lone `.` as the left operand of an infix sign refused by the rules?).
- Gates unchanged after the change: printer 0, kernel_lines 0, reader 0 (parser-set 703 equal, 0 wrong, 149 not yet, 186 operations not compared; stream 107; own 132; numbers 139), walk_check 5 as on base.
- depth (`D{ x{ a .{ d } + b } }`): accepted (Opus, 21 Dec). The Reader's graph: `a`, the frame `+(., b)`, and the mark `{ d }` beside it, in the field list of x at its written place. The check is the last one of the output test's chain.
- The printer's write-back of `a . + b` was refused 207 (`spacing4_dotsign_2`): the root wrote its two fields on two lines (`a` newline `. + b`), and a line that begins with a dot is a level (431, 433). The writer now writes a root field that begins with a lone dot after an atom or a literal before it, after a comma on the same line (`a, . + b`, which reads as the source does). The write-back is 0 on the gates.
