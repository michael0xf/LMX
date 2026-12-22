# Отказы грамматики: собственные случаи (helper, 22 декабря 2026)

Ожидание выведено из предложения (строка `html/LMX_grammar.en.md`), не из ответа читателя.
Отказ записан одним словом `REFUSED`: предложение даёт отказ, но не код и не место; проверка сравнивает слово.
Чтения (`1: x`, `-1: x`) — по разделу 5.5.1, строка 1006.

| случай | строка | предложение (дословно) | источник | ожидание | что это значит |
|---|---|---|---|---|---|
| zero_byte_in_name | 148 | A name cannot contain a zero byte. | `a<NUL>b` | `REFUSED` | a NUL byte inside a name: refused; the sentence gives no code or place |
| zero_byte_in_backtick_name | 166 | Backtick-quoted names may contain any characters except the zero byte (NUL), including in executable code. | ``a<NUL>b`` | `REFUSED` | a NUL byte inside a backquoted name: refused |
| unclosed_square_at_end | 575 | The parser requires the matching `)` or `]` to complete a round or square form. | `[a` | `REFUSED` | a square form left open at the end of the text: refused |
| mix_blank_line_unclosed_wrapper | 618 | Inside Mix, a blank line closes blocks to the local Mix root and resets its level to 0; the outer wrapper still needs its `}`. | `{a⏎⏎b` | `REFUSED` | a Mix wrapper left open after a blank line: refused (the outer wrapper needs its brace) |
| unclosed_bracket_in_disabled_structure | 632 | The translator skips such names, but indentation, brackets and literals must still be valid. | `#Draft (` | `REFUSED` | a bracket left open in a disabled Structure: refused (the brackets must still be valid) |
| spaced_binary_minus_refused | 741 | `a-b` and `x:=5` are errors. | `a-b` | `REFUSED` | a binary sign without spaces: refused |
| double_colon_without_spaces | 762 | Binary `::` and `->` require spaces. | `a::b` | `REFUSED` | binary :: without spaces: refused |
| arrow_without_spaces | 762 | Binary `::` and `->` require spaces. | `a->b` | `REFUSED` | binary -> without spaces: refused |
| number_is_never_a_head | 783 | a number is never a head (line 1006: a colon with no head on its left, after a number, is an atom) | `1: x` | `structure fields=3⏎  atom "1"⏎  atom ":"⏎  atom "x"` | NOT a refusal: the reading of 5.5.1 (:1006): 1, the atom :, x |
| signed_number_is_never_a_head | 1006 | A number, signed or not, is never a head. | `-1: x` | `structure fields=3⏎  atom "-1"⏎  atom ":"⏎  atom "x"` | NOT a refusal: the reading of 5.5.1 (:1006): -1, the atom :, x |
| type_split_head_square | 913 | Spaces in `[] @int` and `[n] @(N)T` split the head, so these forms are errors in a type description. | `x :[] @int 5` | `structure fields=2⏎  frame head="x" body=structure fields=3⏎    atom ":"⏎    Square structure fields=0⏎    frame head="@" body=structure fields=1⏎      atom "int"⏎  atom "5"` | NOT a refusal of the Reader (:834 and :1398): the space ends the type `[]`; `@int` is the value of the declaration `x` (:834: the value follows the type), `5` is the next field. The error «in a type description» is the translator's (a declaration with two values: refused_two_values, code 11). |
| type_split_head_square_n | 913 | Spaces in `[] @int` and `[n] @(N)T` split the head, so these forms are errors in a type description. | `x :[n] @(N)T 5` | `structure fields=2⏎  frame head="x" body=structure fields=3⏎    atom ":"⏎    Square structure fields=1⏎      atom "n"⏎    atom parts=3⏎      atom "@"⏎      structure fields=1⏎        atom "N"⏎      atom "T"⏎  atom "5"` | NOT a refusal of the Reader (:834 and :1398): the type `[n]`, the value `@(N)T`, then the field `5`. The translator refuses the second value. |
