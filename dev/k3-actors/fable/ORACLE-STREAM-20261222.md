# The oracle for the stream cases and three own cases (fable_pc, 22 December 2026)

Asked by helper on Opus's word: the 14 cases of `tests/parser-stream-reference.txt` that were «not compared» on main
ba073d43e, and the three cases of `tests/reader-own-reference.txt` whose expected text was `REFUSED 99`. The files
`ORACLE-STREAM-20261222.txt` and `ORACLE-OWN-20261222.txt` are in the format of those two references (`== title
source-bytes tree-bytes mode`, the source, the tree; a backslash of the source doubled, as there). **By hand, from
the source and the sentences; the Reader's output in helper's file was not read.** Built by
`dev/k3-actors/fable/oracle/build_stream.py`.

## The stream cases

| Case | Source | Expected | The sentence |
| --- | --- | --- | --- |
| stars | `a ⏎ ** x` | graph | a line of the same level that begins with a binary sign continues the expression of the line before it (grammar :424, :730): `**` over `a` and `x` |
| dot_numbers | `x .5 .5e3 ⏎ (b, .713e12) f(.5,-.5) ⏎ c: ⏎     .5 .5` | graph | «A dot followed by a digit begins a number even at the start of a line» (grammar :206); a free number keeps its spelling (semantics :199); `-.5` is the prefix minus over a known number, folded (CORE :355) and spelled from its value with a digit before the point, as the numerals of the set are (`tests/parser_set.lm2`, its head). D for that spelling |
| depth_parts | `(a, .(2)) f(.(2), b) (a, .(2) + c)` | REFUSED 34 1:5 | «`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation» (grammar :1027): after the first `.(2)` no operation follows. The code and the place (the dot) are those of the accepted depth_dot_* records |
| double_equals | `== x` | REFUSED 207 1:1 | «`==` itself is not an LMX operation» (semantics :517); refused at the sign (the lead's ruling for record 807) |
| group_comma | `f(a + 1, ⏎     b)` | graph | a comma ends the expression (grammar :412); the bracket goes on over its line |
| comma_expressions | `f(a, -b) ⏎ f(a + 1, b) ⏎ f(a b - c, d) ⏎ f(a b, c) ⏎ f(a -b)` | graph | the grammar's own table (:416-420): `f(a, -b)` and `f(a -b)` two arguments, the second the prefix minus; `f(a + 1, b)` two; `f(a b - c, d)` three; `f(a b, c)` three |
| comma_between | `f(a, b + c, d)` | graph | a comma ends the expression on each side (grammar :412) |
| comma_body | `f: ⏎     int: n 1 ⏎     x := y, ⏎     \\p := m ⏎     return: 0` | graph | four lines of a vertical body are four fields; the trailing comma ends its expression and adds nothing (grammar :410, :412); `\p` is the scope prefix (:1085; the accepted backslash_scope_prefix) and the left operand of `:=`; `int: n 1` is a finished declaration |
| comma_colon_frame | `f: ⏎     int: n 1 ⏎     \\p := m, ⏎     return: 0` | graph | as comma_body: the comma after `m` ends the assignment, and `return: 0` is the next field |
| comma_segments | `f(a - b, c d; e - f)` | graph | with no short form open a semicolon divides the body into anonymous Structures (grammar :378); in the first the comma ends `a - b`, and `c`, `d` are fields |
| comma_skipped | `f(a,, -b)` | graph | «Repeated separators such as `a,,c` … preserve a skipped position» (grammar :410); `-b` is the prefix minus |
| comma_trailing | `f(a - b,)` | graph | «One trailing separator is allowed» (grammar :410) |
| string_mark_faults | `x: "{(}{a ?}{z}" y` | graph | three marks in one string: `{(}` is malformed and ignored (the accepted string_mark_glued_to_what_is_no_word_is_malformed_and_ignored); `{a ?}` is an unfinished conditional and has no tree (the accepted string_mark_unfinished_conditional_no_tree); `{z}` is kept at its place, 8 |
| off_remainder | `x %(y + 1)` | REFUSED 207 1:3 | the sign has a separator on its left and none on its right, so it is no binary operation (grammar :730), and `%` has no prefix form (semantics :525): refused at the sign, as the accepted sign_binary_only_prefix_refused and record 656 `x: a *b` |

## The own cases

| Case | Source | Expected | The sentence |
| --- | --- | --- | --- |
| bracket_with_a_word_glued_after_it_is_not_written_yet | `(1)x` | graph | `(1)x` is the occurrence form of a name: «A frame reference, path step, call target or named actual uses `(i)name` when more than one declaration of that name is applicable» (html/LMX_semantics.en.md :849); «The whole `(number)field` head is retained» (grammar :1095). One composite name of two parts (READER-FORMS 7) |
| square_with_a_word_glued_after_it_is_not_written_yet | `a[1]b` | REFUSED 6 1:5 | between two fields stands a space, a comma, or a boundary «inside attached unary, call, type and path forms» (grammar :1398-1404, the EBNF's field_boundary); a word glued after the closing bracket of an index is none of those. The place is the glued word, 1:5, the character that begins no field where it stands. D for the code: 6, «unexpected character in field list», the code of the accepted disabled_without_colon_refused for the same kind of fault; no sentence names a code |
| path_with_a_group_and_a_word_glued_after_it_is_not_written_yet | `S\\(1)int\\x` | graph | «A repeated name is selected by a zero-based occurrence: `S\(number)field`» (grammar :1095): a path of three steps, the second one composite step (READER-FORMS V7) |
| disabled_group_with_a_colon_is_not_written_yet | `#(a b): c` | graph | «In `#Draft:` the whole Structure and its nested fields are disabled. The same applies to `#block: a b` and `#(a b)`» (grammar :630); «A disabled Structure keeps the `#` in its name» (:632). The Structure after the hash is `(a b): c`, whose complete head is the group (:497), so the name is `#(a b)` and the body holds `c` |
| disabled_group | `#(a b)` | graph | a disabled Structure with no name of its own is named «just `#`» (grammar :632): the group's cells under that name (tests/graph_dump.lm2 :201 prints it as a named Structure) |
| disabled_call_then_colon | `#f(a): x` | graph | the Structure after the hash is the call `f(a)`, named `#f` (grammar :632). A call is no head, so the colon after its bracket «with no head on its left» is an atom (:1006), and `x` the next field. D: no sentence makes a call a head before a colon |
| disabled_square | `#[a]` | graph | a square is the Structure named `[` (grammar 5.1), and disabled it keeps the hash in its name, `#[` (:632). D for the dump's line: I print it as a named Structure, as `a[` is printed; if the dump has a word of its own for a disabled square, that is the dump's |
