# Отказы и запреты грамматики: `html/LMX_grammar.en.md`

Дата: 22 декабря 2026. Только чтение: ни одного прогона, ни одной сборки. Для строк «none» случаи напишет helper, по поручению Опуса.

## Как составлено

- Просмотрены все строки страницы. Отобраны предложения, которые говорят, что нечто является ошибкой, отказано, запрещено, обязательно или не допускается: слова `error`, `invalid`, `cannot`, `never`, `must`, `required`, `require`, `takes no`, `not those forms`, `refuses`, `not allowed` и близкие.
- Предложение дано дословно, как на странице (жирная разметка `**` убрана). Каждое проверено скриптом по строке страницы.
- Кратчайший источник — минимальный вариант в обозначениях эталонов (уровни записаны точками через пробел: `. . b`). Где держащая запись берёт источник больше, он показан в записи.
- Держащая запись — с её кодом и местом. `R:` — `tests/reader-own-reference.txt` (имя случая). `T:` — `tests/parser-stream-reference.txt` (имя случая). `S:` — `tests/parser-set-reference.txt` (номер записи; исходник — файл из её пути). `REFUSED код строка:колонка` — ожидаемый отказ. Эталоны читателя записывают обратный слэш в источнике двойным (`\`).
- Запись, которая только принимает источник (`structure fields=…`), держащей не считается; она указана как принятое чтение.
- «none» — ни точного, ни внутреннего совпадения с отказом по этому правилу нет.
- Предложения о смысле, для переводчика и графа, а не для читателя, вынесены в раздел B. Комментарии в эскизах кода вынесены в раздел C.

## A. Читатель: ошибки и отказы текста

| № | строка | предложение (дословно) | кратчайший источник | держащая запись (код, место) |
|---|---|---|---|---|
| A01 | 146 | An unquoted name may contain any characters except those the grammar uses for structure and expression signs. | `a+b` | S:646 `x: a+b` → REFUSED 207 1:5 (косвенно: знак `+` не входит в имя; в эталоне отказ выражения) |
| A02 | 148 | A name cannot contain a zero byte. | `a\0b` | none — принятое чтение: S:546 `x: """a\0b"""` — NUL внутри строки, не в имени |
| A03 | 152 | `@ x` and `x @` are not those forms. | `@ x` | none — принятое чтение: S:763 `x: @ x` → structure fields=1 (принято как структура; отказа нет) |
| A04 | 166 | Backtick-quoted names may contain any characters except the zero byte (NUL), including in executable code. | `` `a\0b` `` | none |
| A05 | 204 | A binary operation requires a separator on both sides (a space, or a line break that continues the expression; see 3.2): `1 + 2` is valid, whereas `1+2` violates the spelling rule even if its individual tokens are recognizable. | `1+2` | R:sign_both_glued_is_malformed `1+2` → REFUSED 207 1:2 an expression that the rules of  |
| A06 | 233 | An unescaped physical newline before the closing quote is an error. | `"a⏎"` | R:unspliced_line_end_in_a_quoted_text_is_refused `x: "ab⏎cd"` → REFUSED 19 1:7 an unescaped line break before th |
| A07 | 240 | A closing ordinary quote must be followed by a field boundary. | `"abc"@` | S:256 `x: "abc"@` → REFUSED 18 1:9 |
| A08 | 308 | A closing fence is required; fences do not nest. | `===⏎abc` | T:refused_block_open `===⏎text` → REFUSED 20 1:1 unterminated block string literal |
| A08a | 431 | A dedent returns to one of the established levels. | `a:⏎    b⏎  c` | T:refused_dedent `a:⏎    b⏎  c` → REFUSED 17 3:3 unindent does not match any outer indentation level (предложение говорит, куда может вернуться отступ; иной уровень отказывается кодом 17) |
| A09 | 455 | \| Increase by more than one \| Invalid jump \| | `a⏎. . b` | R:level_increase_one_step_431 `a⏎. . b` → REFUSED 13 2:5 source level increase must be one |
| A10 | 461 | The next indentation is relative to that level, so extra colons do not allow a nesting level to be skipped. | `a:⏎. . . b` | T:refused_increase `a:⏎. . . b` → REFUSED 13 2:7 source level increase must be one |
| A11 | 484 | A matching `)` or `]` closes its own region and any short forms open inside it; a different closing device cannot supply a missing bracket. | `(a]` | S:331 `y: x[(a]` → REFUSED 5 1:5 (код 5: незакрытая форма) |
| A12 | 499 | A closing bracket without an opener is an error. | `a)` | T:off_lost `#x: a ) b` → REFUSED 33 1:7 unmatched closing parenthesis (код 33; точного `a)` нет) |
| A13 | 499 | A bracket inside Mix cannot close an outer pair: `x: a {)} b` is invalid. | `x: a {)} b` | S:81 `x: a {)} b` → REFUSED 33 1:7 |
| A14 | 501 | Using that separated bracket as an index of `arr` is an error. | `arr [i]` | none — принятое чтение: S:770 `x: arr [i]` → structure fields=1 (принято как два поля; отказа нет) |
| A15 | 503 | Indexing across the space in `f(a) [i]` or `m[i] [j]` is an error. | `f(a) [i]` | none — записи с `f(a) [i]` нет |
| A16 | 531 | A marker cannot skip a level. | `a⏎. . .` | R:level_increase_marker_refused_431 `a⏎. . .⏎b` → REFUSED 13 2:6 source level increase must be one |
| A17 | 575 | The parser requires the matching `)` or `]` to complete a round or square form. | `[a` | none — записи с незакрытой `[` в конце документа нет; ближайший код 5 у T:group_blank относится к пустой строке |
| A18 | 618 | Complete block closure does not supply missing `)` or `]` characters: an unmatched bracket pair is an error at that boundary. | `(a⏎⏎b` | T:group_blank `f: (1⏎\s\s\s\s\s\s⏎    2)` → REFUSED 5 2:1 blank line inside an unclosed form (код 5: пустая строка внутри незакрытой формы) |
| A19 | 618 | Inside Mix, a blank line closes blocks to the local Mix root and resets its level to 0; the outer wrapper still needs its `}`. | `{a⏎⏎b` | none — записи Mix с пустой строкой и незакрытой `{` нет |
| A20 | 632 | The translator skips such names, but indentation, brackets and literals must still be valid. | `#Draft (` | none — записи незакрытой скобки внутри `#`-структуры нет |
| A21a | 634 | Neither `#abc` nor `#)` supplies a comment delimiter or a suitable Structure. Both are errors. | `#abc` | R:disabled_without_colon_refused `#abc` → REFUSED 6 1:1 unexpected character in field list |
| A21b | 634 | Neither `#abc` nor `#)` supplies a comment delimiter or a suitable Structure. Both are errors. | `#)` | R:disabled_hash_no_word_refused `#)` → REFUSED 6 1:1 unexpected character in field list |
| A22 | 646 | Only trailing spaces or tabs are allowed on those fences. | `*** x` | T:refused_raw_text `*** x⏎***` → REFUSED 27 1:1 raw comment fence line must conta |
| A23 | 646 | Fences do not nest; a closing fence is required. | `***⏎abc` | T:refused_raw_open `a⏎***⏎note` → REFUSED 24 2:1 unterminated raw comment block |
| A24 | 673 | A grammar error inside Mix outside a string makes the source invalid. | `{a)}` | S:81 `x: a {)} b` → REFUSED 33 1:7 (косвенно: ошибка внутри Mix) |
| A25 | 673 | A bracket inside Mix cannot close an outer bracket; internal line endings do not change outer nesting. | `x: a {)} b` | S:81 `x: a {)} b` → REFUSED 33 1:7 |
| A27a | 741 | `a-b` and `x:=5` are errors. | `a-b` | none — записи `a-b` нет (проверены точный и внутренний поиск) |
| A27b | 741 | `a-b` and `x:=5` are errors. | `x:=5` | R:sign_assign_glued_refused `x:=5` → REFUSED 207 1:2 an expression that the rules of  |
| A29a | 762 | Binary `::` and `->` require spaces. | `a::b` | none — записи `a::b` как отказа нет; S:273 — срезы `values[::2]`, принято |
| A29b | 762 | Binary `::` and `->` require spaces. | `a->b` | none — записи `a->b` нет |
| A31 | 783 | Inside square brackets the reading is the same: in `values[flag ? 1 : 2:6]` every colon is an atom, because a number is never a head; the semantic analysis pairs the first colon with `?` and reads the second as the slice separator. | `1: x` | none — записи с числом как головой двоеточия нет |
| A32a | 913 | Spaces in `[] @int` and `[n] @(N)T` split the head, so these forms are errors in a type description. | `[] @int` | none — записи `[] @int` нет |
| A32b | 913 | Spaces in `[] @int` and `[n] @(N)T` split the head, so these forms are errors in a type description. | `[n] @(N)T` | none — записи `[n] @(N)T` нет |
| A34 | 1006 | A number, signed or not, is never a head. | `-1: x` | none — записи `-1: x` нет |
| A35 | 1085 | So `a \ b` is three values, the middle one being the scope, and `a\ b` is an error. | `a\ b` | R:backslash_glued_before_refused `a\\ b` → REFUSED 207 1:2 an expression that the rules of ; S:760 `a\ b` → REFUSED 207 1:2 |
| A36 | 1116 | A quoted text takes no postfix `@`, because a closing ordinary quote must be followed by a field boundary. | `"abc"@` | S:256 `x: "abc"@` → REFUSED 18 1:9 |
| A37 | 1166 | Open brackets, quotes, and paired text or comment fences must still be closed. | `(a` | R:quoted_text_left_open_at_the_end_of_the_text `x: "ab` → REFUSED 19 1:7 an unescaped line break before th (для кавычек; для скобок в конце нет) |

Итого в A: 38 строк; держит отказ 23; none 15.

## B. Смысл: переводчик и граф (не читатель)

| № | строка | предложение (дословно) | кратчайший источник | держащая запись (код, место) |
|---|---|---|---|---|
| B01 | 146 | The graph builder likewise refuses only what prevents it from grouping expressions and writing finished primitive values. | — | none — смысл построителя, источника нет |
| B02 | 210 | Compilation reports an error when a number is required. | `[08]int` | none — записи `[08]int` нет |
| B03 | 210 | The same applies to values outside the range of every numeric type. | `99999999999999999999999999999999999999` | none — записи с числом вне диапазона нет |
| B04 | 725 | A required operand does not come from an arbitrary neighbouring Structure. | — | none — смысл, источника нет |
| B05 | 858 | In `@(expression)`, the prefix requests the address of the whole expression's result; that result must denote an addressable place. | `@(1 + 2)` | none — записи `@(1 + 2)` нет |
| B06 | 1120 | A computation in a path preserves these boundaries and must yield a pointer when its result continues navigation. | `f(x)\a` | none — записи `f(x)\a` нет |
| B07 | 1134 | A supplied argument skips its default; an unfilled required place is an error. | `f()` | none — отказа при вызове в эталонах читателя нет · принятое чтение: R:empty_call_frame `f()` → structure fields=1 (принято как структура; отказ будет при вызове, эталонов читателя для него нет) |
| B08 | 1134 | Repeated declarations are allowed: from the point where a same-level duplicate appears, access requires an occurrence number. | — | none — смысл, источника нет |

Итого в B: 8 строк; держит отказ 0.

## C. Комментарии в эскизах кода

Предложения взяты из текста комментариев в строке кода; где фраза продолжается на следующей строке, показан её первый кусок.

| № | строка | предложение (дословно) | кратчайший источник | держащая запись (код, место) |
|---|---|---|---|---|
| C01 | 1338 | Adjacent ordinary string literals require a separator and remain | `"a""b"` | none — принятое чтение: R:quoted_triple_inner_run_142 `x: """a""b"""` → structure fields=1 (принято как структура; отказа нет) |
| C02 | 1362 | retain lexical shielding and reject unmatched | `(a[)]` | none — записи `(a[)]` нет |
| C03 | 1371 | valid only if source_level > 0; | `.` | none — записи одной точки на уровне 0 нет |
| C04 | 1405 | a binary operator requires surrounding separators | `a+b` | S:646 `x: a+b` → REFUSED 207 1:5 (как A01) |
| C05 | 1558 | newline, the next physical line must remain inside that bounded form: | `(a⏎b)` | none — записи `(a` перевод строки `b)` нет |
| C06 | 1601 | number is never a head. What the square Structure means, a head | `1: x` | none — см. A31: записи с числом как головой нет |

Итого в C: 6 строк; держит отказ 1.

## Не включено (граничные случаи)

- Строка 134: «it is not itself one expression» — описание, не отказ.
- Строка 694: «is ignored as a mark without invalidating the string» — правило, что строка остаётся верной.
- Строка 700: «keeps the ordinary error rules above» — отсылка к правилам выше, своего источника нет (см. A19, A24).
- Строки 779, 1035, 1074, 1091: описания смысла и разрешения (`permits`, `is allowed`).
- Строки 807, 1375, 1447: разрешения и определения в BNF (`permitted`, `does not forbid`).
- Строка 1331: определение `bare_identifier` через «forbidden set» в BNF.
- Строка 1116, второе предложение: «A separate `@` anywhere else is the type `@`» — определение.
