# Отказы Reader в kernel-3: таблица строк, условия и закрепление

Задача от mac-opus (поиск, без правок). Источник: `lmx-dev/kernel-3/kernel/reader.lm2`. Отказ `Reader\state_code_at_message\refuse(...)` найден в **173** местах, из них **43** с условием «пара знаков» (да). Пять мест `Reader\state_ops_to_int\refused` (reader.lm2:348, 394, 669, 788, 904) дают коды 201–205; они вынесены отдельно ниже. В `operations.lm2` вызова `refuse(...)` нет: там только исходы-числа, которые читает Reader.

Колонки: **условие** — что должно стоять в тексте, чтобы попасть сюда (кратко, по коду строки и предыдущим проверкам). **пара знаков** — называет ли условие пару знаков (открывающий и закрывающий, `?` и `:`, `\` и `@`, `.` и слово и т.п.) или знак рядом с видом слова (кавычка, скобка, точка); «да»/«нет» — моё решение по тексту условия. **пример** — знаки в обратных кавычках из комментария к строке (если есть). **комментарий** — строки комментария автора в 12 строках выше отказа, которые ссылаются на книгу (LMX_grammar, «…», `grammar N`), дословно, с номером строки. **js-parser** — ветка с тем же смыслом в `lmx-dev/js-parser`: «близко» значит похожий отказ, но не та же ветка; «нет» значит, что в js-parser такой проверки нет (там нет уровней строк, длин fence, меток Mix и `#`-структур).

## Таблица: `refuse(state ...)` в reader.lm2

| строка | код | слова | условие | пара знаков | пример | комментарий автора (дословно, книга) | js-parser |
|---|---|---|---|---|---|---|---|
| 246 | 31 | unclosed Mix mark | в тексте открыт `{` (Mix mark) и его `}` нет до конца текста | да | — | 241: # A bracket is open where the form ends: a blank line (grammar 14: the block completes up to the root, and an unclosed bounded form is an error at that boundary: code 5 at the / 243: # stays open over the next lines until its `}` (LMX_grammar 2.8.1); where the text ends with it open, it is code 31 at its opening sign. | expression.mjs:65 (`missing`; близко) |
| 249 | 5 | blank line inside an unclosed form (the opening delimiter is at  | пустая строка внутри формы, открытой `(`, `[` или `{` | нет | — | 241: # A bracket is open where the form ends: a blank line (grammar 14: the block completes up to the root, and an unclosed bounded form is an error at that boundary: code 5 at the / 243: # stays open over the next lines until its `}` (LMX_grammar 2.8.1); where the text ends with it open, it is code 31 at its opening sign. | нет |
| 251 | 5 | unclosed index bracket form | внутри `[` не закрыт `]` до конца строки-отступа | да | — | 241: # A bracket is open where the form ends: a blank line (grammar 14: the block completes up to the root, and an unclosed bounded form is an error at that boundary: code 5 at the / 243: # stays open over the next lines until its `}` (LMX_grammar 2.8.1); where the text ends with it open, it is code 31 at its opening sign. | expression.mjs:65 (близко) |
| 252 | 5 | unclosed parenthesized form | внутри `(` не закрыт `)` | да | — | 241: # A bracket is open where the form ends: a blank line (grammar 14: the block completes up to the root, and an unclosed bounded form is an error at that boundary: code 5 at the / 243: # stays open over the next lines until its `}` (LMX_grammar 2.8.1); where the text ends with it open, it is code 31 at its opening sign. | expression.mjs:65 (близко) |
| 278 | 1 | out of memory while building the graph | память: Operations\list_item_to_int\note(below\ops (cast: (@) made)) != 0 | нет | — | — | нет |
| 280 | 1 | out of memory while building the graph | память: list\head != 0 && Names\arena_address_record\bind(state\arena made list\head) != 0 | нет | — | — | нет |
| 285 | 207 | an expression that the rules of the operations refuse | группа модификатора глубины не имеет операции после себя (отказ правил операций) | нет | — | — | нет |
| 297 | 1 | out of memory while building the graph | память: list\head != 0 && Names\arena_address_record\bind(state\arena made list\head) != 0 | нет | — | — | нет |
| 331 | 1 | out of memory while building the graph | память: made = 0 | нет | `(x)[0]` `f(a)[i]` `m[i][j]` `(cast: (@char) x\storage)[0]` | 325: # (grammar 2.5 :503, :745). The list is not closed: it is reopened as that index, its head `var[]` and its first position the item; the contents of the brackets follow | нет |
| 335 | 1 | out of memory while building the graph | память: list\head != 0 && Names\arena_address_record\bind(state\arena made list\head) != 0 | нет | `(x)[0]` `f(a)[i]` `m[i][j]` `(cast: (@char) x\storage)[0]` | 325: # (grammar 2.5 :503, :745). The list is not closed: it is reopened as that index, its head `var[]` and its first position the item; the contents of the brackets follow | нет |
| 338 | 1 | out of memory while building the graph | память: head = 0 | нет | `m[i][j]` `m[i]` `var[]` `var++` | — | нет |
| 343 | 1 | out of memory while building the graph | память: list\ops = 0 | нет | `close` ` of ` `, ` ` of ` | — | нет |
| 346 | 1 | out of memory while building the graph | память: outcome < 0 | нет | `made` | — | нет |
| 362 | 1 | out of memory while building the graph | память: made = 0 | нет | `(x)[:3]` | — | нет |
| 364 | 1 | out of memory while building the graph | память: list\head != 0 && Names\arena_address_record\bind(state\arena made list\head) != 0 | нет | `(x)[:3]` | — | нет |
| 368 | 1 | out of memory while building the graph | память: head = 0 \|\| list\ops = 0 | нет | — | — | нет |
| 392 | 1 | out of memory while building the graph | память: outcome < 0 | нет | — | 386: # The end of an expression at a boundary that keeps its list: a comma or a semicolon, a blank line, a fence (grammar 2.3, 14, 16). The operations that wait in the | нет |
| 410 | 1 | out of memory while building the graph | память: grown = 0 | нет | `position` | — | нет |
| 497 | 1 | out of memory while building the graph | память: value = 0 | нет | — | — | нет |
| 537 | 23 | block string fence length exceeds 80 characters | fence блочной строки `=` длиннее 80 знаков | нет | `run` | 529: # lines before it. A block text (LMX_grammar 1.4.3) is one field of the innermost open head (holder), or of the root: an atom with its value, and its marks as a string's | нет |
| 538 | 23 | raw comment fence length exceeds 80 characters | fence сырого комментария длиннее 80 знаков | нет | `run` | 529: # lines before it. A block text (LMX_grammar 1.4.3) is one field of the innermost open head (holder), or of the root: an atom with its value, and its marks as a string's | нет |
| 542 | 29 | block string fence line must contain only the equals fence and whitespace | строка с fence блочной строки содержит что-то кроме fence и пробелов | нет | — | — | нет |
| 543 | 27 | raw comment fence line must contain only the star fence and whitespace | строка с fence сырого комментария содержит что-то кроме fence и пробелов | нет | — | — | нет |
| 547 | 20 | unterminated block string literal | блочная строка открыта fence `=` и закрывающий fence не найден до конца текста | да | — | — | нет |
| 548 | 24 | unterminated raw comment block | сырой комментарий-блок открыт fence `*` и закрывающий fence не найден | да | — | — | нет |
| 610 | 1 | out of memory while building the graph | память: key = 0 | нет | `[*]` `[op]` | 601: # (grammar 3.2 and 5.7): two-sided when a left operand stands before it and it is spaced on both sides, prefix when nothing stands before it and it is glued to the / 607: # (grammar 3.2 and 5.7; the operation of a square is the operator op of the common namespace, TENSOR_EXPRESSIONS 5.0). The square's own list holds nothing | нет |
| 637 | 1 | out of memory while building the graph | память: word = 0 \|\| assign = 0 \|\| frame = 0 \|\| taken = 0 | нет | — | — | нет |
| 667 | 1 | out of memory while building the graph | память: outcome < 0 | нет | — | — | нет |
| 689 | 1 | out of memory while building the graph | память: hash = 0 \|\| flags = 0 \|\| out = 0 | нет | `lm_p0_group_segments` `grouped` | — | нет |
| 751 | 1 | out of memory while building the graph | память: block = 0 | нет | — | — | нет |
| 765 | 1 | out of memory while building the graph | память: Builder\arena_structure\settle(arena block) != 0 | нет | — | — | нет |
| 793 | 1 | out of memory while building the graph | память: Fold\list_to_int\run(ops) != 0 | нет | — | 785: # an operation that lacks an operand when its bracket or line closes keeps the empty position (LMX_semantics :630-637); what a conditional lacks is refused by close | нет |
| 800 | 1 | out of memory while building the graph | память: made = 0 | нет | — | — | нет |
| 815 | 1 | out of memory while building the graph | память: Builder\arena_structure\settle(arena made) != 0 | нет | `name :T value` | — | нет |
| 833 | 1 | out of memory while building the graph | память: made = 0 | нет | — | — | нет |
| 844 | 1 | out of memory while building the graph | память: made\ops = 0 | нет | — | — | нет |
| 902 | 1 | out of memory while building the graph | память: outcome < 0 | нет | — | — | нет |
| 919 | 1 | out of memory while building the graph | память: written = 0 \|\| mark = 0 \|\| Names\arena_address_record\bind(state\arena written mark) != 0 | нет | — | — | нет |
| 921 | 1 | out of memory while building the graph | память: Operations\list_item_to_int\note(list\ops (cast: (@) written)) != 0 | нет | — | — | нет |
| 978 | 1 | out of memory while building the graph | память: hash = 0 | нет | — | 967: # the blocks close down to the innermost Mix mark that is open, or to the root (LMX_grammar 2.8.1: a blank line closes blocks to the local Mix root) / 972: # the roots written since the last blank line end a fragment: a semicolon parts what stands between two blank lines alone (grammar 2.3: a segment spans nonblank lines); | нет |
| 1271 | 1 | out of memory while building the graph | память: grown = 0 | нет | — | — | нет |
| 1312 | 13 | source level jumps too deep | строка глубже открытой структуры больше чем на один шаг | нет | — | 1305: # A line one level deeper than the list on top opens an anonymous Structure; more than one level deeper is refused (grammar 2.4). | нет |
| 1325 | 8 | source level has no open parent structure | строка глубже верхнего уровня больше чем на один шаг и нет открытой родительской структуры | нет | — | 1318: # A marker at the level K (a fence of dashes; grammar 16) closes the lists deeper than K and stands in the body of the level one above it, with no Structure around it: / 1319: # the anonymous Structure it opens takes the lines at K + 1. One more than a level below the deepest open one is refused with code 8 (grammar 2.6.1; the refusal of LMX P0's pending delimiter, stream 66). | нет |
| 1378 | 13 | bounded form continuation must stay inside the form | знак закрытия формы (`)` или `]`) стоит в начале строки на отступе, не глубже открывшей строки | да | — | 1371: # a Mix mark measures its lines from column zero (LMX_grammar 2.8.1): no line of it is held to the column of the line it opened on | нет |
| 1384 | 13 | bounded form continuation must stay inside the form | строка с отступом меньше уровня открытой скобки внутри ограниченной формы | нет | — | — | нет |
| 1387 | 17 | unindent does not match any outer indentation level | отступ строки не совпадает ни с одним внешним уровнем | нет | — | — | нет |
| 1400 | 25 | dash delimiter fence length exceeds 80 characters | fence тире длиннее 80 знаков | нет | — | 1390: # whether the line is a fence of dashes, a marker (grammar 16): 3 to 80 dashes, then spaces and perhaps a comment (1); 0 where it is not one; -1 where it is refused: more than / 1391: # 80 dashes (code 25), text after the dashes (code 26: only the fence, spaces and a comment may stand on the line), or Mix markup after them, read after the fence (LMX_grammar 2.6.1) | нет |
| 1418 | 26 | dash delimiter line must contain only the dash fence, whitespace, or a line comment | строка тире-разделителя содержит что-то кроме тире, пробелов или строчного комментария (знак `{` после тире) | нет | — | 1406: # what follows the fence may be horizontal whitespace, a comment and separately attached Mix markup (the author's sentence, LMX_grammar 2.6.1: «It can be | нет |
| 1425 | 26 | dash delimiter line must contain only the dash fence, whitespace, or a line comment | строка тире-разделителя содержит текст после тире (внутри общего пути fence) | нет | — | — | нет |
| 1434 | 26 | dash delimiter line must contain only the dash fence, whitespace, or a line comment | строка тире-разделителя содержит текст после тире (проверка fence вернула -2) | нет | — | — | нет |
| 1448 | 26 | dash delimiter line must contain only the dash fence, whitespace, or a line comment | строка тире-разделителя содержит текст после тире (второй путь проверки) | нет | — | 1436: # change it; a line with nothing after its dots, or only a comment, is a marker line (grammar 16) / 1442: # the item after the dots stands at its own column (the dots set the level, not the column), and a fence may follow the dots (grammar 16) | нет |
| 1513 | 13 | source level increase must be one step | строка глубже предыдущей больше чем на один шаг | нет | — | — | нет |
| 1611 | 98 | a kernel error: the reader did not advance past this element | элемент вернулся, не продвинув позицию (ошибка ядра, охрана цикла) | нет | — | — | нет |
| 1642 | 6 | unexpected character in field list | в списке полей атом квадрата не продвинулся (знак не читается) | нет | `[*: 1:0]` | — | нет |
| 1646 | 1 | out of memory while building the graph | память: frame = 0 | нет | `[*: 1:0]` | — | нет |
| 1761 | 1 | out of memory while building the graph | память: state\open\ops = 0 | нет | — | — | нет |
| 1848 | 6 | unexpected character in field list | `#` стоит в самом конце текста | нет | ` glued stays in its name, ` ` or ` `#(a b)` `#f(a)` | 1843: # A disabled Structure (LMX_grammar 2.7 :626-632): the `#` glued stays in its name, `#skip:` or `#block: a b` with the fields as for any head, `#(a b)` or just `#`, | нет |
| 1865 | 6 | unexpected character in field list | после `#имя` нет ни `(`, ни `:` (`#` склеен со словом, за ним другой знак) | да | `#[](3)x: 1` | — | нет |
| 1878 | 6 | unexpected character in field list | после `#имя` нет `:`, или `:` склеен с `:` или `=` | да | `#(a b): c` | — | нет |
| 1881 | 1 | out of memory while building the graph | память: head = 0 | нет | — | — | нет |
| 1903 | 34 | a mark glued to what is no word | знак `{` (Mix mark) стоит сразу после `)` или `}` | да | `for{mark}` `a{m}(b)` `, ` ` or ` | 1894: # a Mix mark after a word, which the scanner did not cut into it (`for{mark}`), or a ( after a mark (`a{m}(b)`): the mark stays among the fields (LMX_grammar 2.8.1: «at a word boundary, after a space, before `(`, `[` or `:`, or after `.`, `\` or `@`, the mark remains among the fields») / 1898: # a Mix mark `{` glued to a closing bracket, `){0}`, stands in none of the positions of LMX_grammar 2.8.1 («at a word boundary, after a space, before `(`, `[` or `:`, or after `.`, `\` / 1899: # or `@`, the mark remains among the fields»; «a mark inside a word disappears»; a closing bracket is none of those): it is malformed, with a code of its own (34), which a string / 1900: # ignores (2.8.3) and a source outside a string refuses («a grammar error inside Mix outside a string makes the source invalid»). A mark glued to a word is a valid one (the | нет |
| 1904 | 18 | missing separator | после поля нет разделителя (слово склеено с предыдущим полем) | нет | `for{mark}` `a{m}(b)` `, ` ` or ` | 1894: # a Mix mark after a word, which the scanner did not cut into it (`for{mark}`), or a ( after a mark (`a{m}(b)`): the mark stays among the fields (LMX_grammar 2.8.1: «at a word boundary, after a space, before `(`, `[` or `:`, or after `.`, `\` or `@`, the mark remains among the fields») / 1898: # a Mix mark `{` glued to a closing bracket, `){0}`, stands in none of the positions of LMX_grammar 2.8.1 («at a word boundary, after a space, before `(`, `[` or `:`, or after `.`, `\` / 1899: # or `@`, the mark remains among the fields»; «a mark inside a word disappears»; a closing bracket is none of those): it is malformed, with a code of its own (34), which a string / 1900: # ignores (2.8.3) and a source outside a string refuses («a grammar error inside Mix outside a string makes the source invalid»). A mark glued to a word is a valid one (the | нет |
| 1924 | 1 | out of memory while building the graph | память: head = 0 | нет | `disabled` | — | нет |
| 1929 | 1 | out of memory while building the graph | память: head = 0 | нет | `disabled` | — | нет |
| 1942 | 1 | out of memory while building the graph | память: spelled = 0 | нет | `[*]` `[+: 1:]` `[-]` `::` | 1937: # only the bare `[op]` is written: the forms with arguments (`[op: args]`, `[op(args)]`) are not written yet, so they keep their refusal (LMX_grammar 5.7) | нет |
| 1952 | 1 | out of memory while building the graph | память: key = 0 | нет | — | — | нет |
| 1990 | 1 | out of memory while building the graph | память: own = 0 | нет | — | — | нет |
| 2027 | 5 | unclosed index bracket form | `]` закрывает внутреннюю форму, а внешняя `[` так и не закрыта | да | — | 2015: # the short forms and the anonymous Structures that stand open inside the bracket close with it, whichever line opened them (grammar: a short form still open inside | нет |
| 2030 | 33 | unmatched closing parenthesis | `)` без открывающей `(` | да | — | — | expression.mjs:60 (`unmatched closing`; близко) |
| 2032 | 33 | unmatched closing brace | `}` без открывающей `{` | да | — | — | expression.mjs:60 (близко) |
| 2033 | 33 | unmatched closing bracket | `]` без открывающей `[` | да | — | — | expression.mjs:60 (близко) |
| 2038 | 18 | missing separator | слово склеено сразу после `)` или `]` (нет границы поля) | да | `a[1]b` `f()g` `(number)name` `(p)@` | 2034: # a word glued after a ) or a ] stands at no field boundary (LMX_grammar, the EBNF's field_boundary): `a[1]b`, `f()g`. (The occurrence form `(number)name` is | нет |
| 2081 | 1 | out of memory while building the graph | память: skip = 0 | нет | — | — | нет |
| 2119 | 1 | out of memory while building the graph | память: skip = 0 | нет | — | — | нет |
| 2145 | 6 | unexpected character in field list | знак в списке полей не продвинулся (знак не читается) | нет | `:=` `**` `->` `<<=` | 2137: # A sign: the token that the old scanner reads (`:=`, `**`, `->`, `<<=` whole), and its use told by the characters around it (grammar 3.2: a unary operation adjoins its | нет |
| 2168 | 1 | out of memory while building the graph | память: outcome < 0 | нет | — | — | нет |
| 2175 | 1 | out of memory while building the graph | память: signed = 0 | нет | `\: 1` `+: 1` | 2170: # a sign or a name with a colon right after it heads a Frame (LMX_grammar :1056), `\: 1`, `+: 1` | нет |
| 2188 | 207 | a question mark needs its own colon, both spaced | вопросительный знак `?` без двоеточия через пробелы (пара `?` `:`) | да | — | 2182: # a call is no head: the colon glued behind its bracket has no head on its left and is an atom (LMX_grammar :1006) | expression.mjs:290 (близко) |
| 2221 | 207 | an expression that the rules of the operations refuse | второй `\` подряд (пустой шаг пути) | да | `x: \\\\y` | 2209: # infix needs a left operand (grammar 3.2): after an opening bracket, a separator, a colon or at the start there is none | нет |
| 2224 | 207 | an expression that the rules of the operations refuse | `\` перед `@` (`a\@b`) | да | `x: \\\\y` ` is no step: ` `, a ` ` with no step behind it, as ` | — | expression.mjs:98 (близко) |
| 2241 | 207 | an expression that the rules of the operations refuse | после `\` стоит `@`, которая ожидает операнд | да | `a \ b` `p := \` `parent(\)` `@\` | — | нет |
| 2250 | 207 | an expression that the rules of the operations refuse | знак не может стоять в этом месте по правилам операций | нет | — | — | нет |
| 2253 | 1 | out of memory while building the graph | память: name = 0 | нет | — | — | нет |
| 2263 | 1 | out of memory while building the graph | память: outcome < 0 | нет | — | — | нет |
| 2291 | 207 | an expression that the rules of the operations refuse | `\` сразу после группы или квадрата, не после слова | да | — | — | expression.mjs:98 (близко) |
| 2297 | 1 | out of memory while building the graph | память: alone = 0 \|\| parts = 0 | нет | — | — | нет |
| 2341 | 207 | an expression that the rules of the operations refuse | `\` сразу после цепочки групп, квадратов или меток | да | `:[]@char` `:[3]int` `:[](Model)` `:@(N)int` | 2333: # a TYPE that is a composite head (`:[]@char`, `:[3]int`, `:[](Model)`, `:@(N)int`, `:@[]int`, `:@@`Exact``; LMX_grammar 4.1: «the colon touches the complete type»): | нет |
| 2394 | 207 | an expression that the rules of the operations refuse | `\` сразу после шага, который не является группой или вызовом | да | — | — | expression.mjs:98 (близко) |
| 2408 | 1 | out of memory while building the graph | память: head = 0 | нет | `, are one expression each, ` `(cast: (@Calls\Host) x)` `, ` `:T` | — | нет |
| 2429 | 1 | out of memory while building the graph | память: marks = 0 | нет | `@: p Model` `@@: slots := x` | — | нет |
| 2440 | 18 | missing separator | слово сразу после `@` (метка без границы) | да | `\@x` | — | нет |
| 2469 | 1 | out of memory while building the graph | память: whole = 0 | нет | — | — | нет |
| 2473 | 30 | NUL byte outside raw text and comments | байт 0 в тексте вне сырого текста и комментария | нет | — | — | lexer.mjs:274 (`NUL outside a text literal`) |
| 2485 | 19 | an unescaped line break before the closing quote | перевод строки до закрывающей кавычки строкового атома | да | — | — | lexer.mjs:328 (`unescaped physical newline`) |
| 2507 | 18 | missing separator | слово сразу после закрытия тела | нет | — | — | нет |
| 2531 | 30 | NUL byte outside raw text and comments | байт 0 в тексте вне сырого текста и комментария | нет | — | 2524: # an exact name may run over several lines (LMX_grammar, Exact names: line breaks inside the backquotes belong to the name), and one that never closes is an error | lexer.mjs:274 |
| 2540 | 4 | an exact name is not closed | точное имя в обратных кавычках не закрыто | да | — | — | lexer.mjs:294 (`unterminated exact identifier`) |
| 2569 | 18 | missing separator | слово сразу после знака, который не является разделителем | да | — | — | нет |
| 2571 | 18 | missing separator | слово сразу после `.` | да | — | — | нет |
| 2577 | 23 | a quoted text of more than 80 quotes | кавычка длиннее 80 знаков подряд | нет | — | 2572: # a quoted text of three or more quotes (LMX_grammar 1.4.2) closes with the same run, and a line break belongs to the text: where it closes on this line it is one | нет |
| 2580 | 4 | unterminated multiline quoted text | многострочная кавычка не закрыта до конца текста | да | — | 2572: # a quoted text of three or more quotes (LMX_grammar 1.4.2) closes with the same run, and a line break belongs to the text: where it closes on this line it is one | lexer.mjs:341 (близко) |
| 2622 | 30 | NUL byte outside raw text and comments | байт 0 в тексте вне сырого текста и комментария | нет | — | — | lexer.mjs:274 |
| 2663 | 34 | a depth dot with its group and no operation after it | точка-глубина с группой, после которой нет операции (стоит закрывающий знак) | да | — | — | нет |
| 2669 | 34 | a depth dot with its group and no operation after it | точка-глубина с группой; слово после неё не вызов | да | — | 2664: # the depth modifier: its group is read as a group that waits for the operation behind it, a sign, a square operation or a call (LMX_grammar 5.6). | нет |
| 2685 | 207 | a dot before an operation needs its group: .(depth)op | точка перед `:` и ещё одним `:` (знак `.:`) | да | `.:` | 2678: # `.:` is one sign, the slice assignment (LMX_grammar :743), spaced from both its operands as every sign of two is. A dot before an operation needs its group and a | нет |
| 2686 | 207 | a sign of two operands is separated from both | знак двух операндов с пробелами с обеих сторон | нет | `.:` | 2678: # `.:` is one sign, the slice assignment (LMX_grammar :743), spaced from both its operands as every sign of two is. A dot before an operation needs its group and a | нет |
| 2688 | 207 | no sign is spelled .. | знак `..` (две точки) | да | `.:` | 2678: # `.:` is one sign, the slice assignment (LMX_grammar :743), spaced from both its operands as every sign of two is. A dot before an operation needs its group and a | нет |
| 2690 | 207 | an exact name stands glued after a dot | точное имя в обратных кавычках склеено после точки | да | `.:` | 2678: # `.:` is one sign, the slice assignment (LMX_grammar :743), spaced from both its operands as every sign of two is. A dot before an operation needs its group and a | нет |
| 2696 | 207 | a dot before an operation needs its group: .(depth)op | точка, за которой слово и `\` | да | — | — | lexer.mjs:409 (близко) |
| 2697 | 207 | a dot joins a name and its first member only | точка соединяет имя только с первым членом (за ней слово и `\`) | да | — | — | lexer.mjs:409 (близко) |
| 2699 | 207 | a dot before an operation needs its group: .(depth)op | точка перед знаком, который не `#` | да | — | — | lexer.mjs:409 (близко) |
| 2715 | 207 | a dot joins a name and its first member only | точка склеена после знака, который не `(`, `[` или `{` | да | — | 2705: # (LMX_grammar :433: a dot after indentation spaces is an ordinary `.` atom; the dots that set levels stand at the start of their line) | lexer.mjs:409 (близко) |
| 2717 | 30 | NUL byte outside raw text and comments | байт 0 в тексте вне сырого текста и комментария | нет | — | 2705: # (LMX_grammar :433: a dot after indentation spaces is an ordinary `.` atom; the dots that set levels stand at the start of their line) | lexer.mjs:274 |
| 2718 | 6 | unexpected character in field list | неожиданный знак в списке полей | нет | — | — | нет |
| 2736 | 18 | missing separator | метка `@` склеена со словом | да | `x@y` | 2726: # Mix marks inside the word, which the scanner has found and cut out of its span (LMX_grammar 2.8.1, «A mark inside a word disappears and the two parts join»): the word without them | нет |
| 2738 | 18 | missing separator | после метки `@` в ряду нет разделителя | нет | `x@y` | 2726: # Mix marks inside the word, which the scanner has found and cut out of its span (LMX_grammar 2.8.1, «A mark inside a word disappears and the two parts join»): the word without them | нет |
| 2830 | 1 | out of memory while building the graph | память: grown = 0 | нет | — | — | нет |
| 2869 | 200 | state 200 + outcome where words) | двоеточие без `?` перед ним (исход 5) | да | — | — | нет |
| 2910 | 1 | out of memory while building the graph | память: spelled = 0 | нет | `spelled` | 2904: # what stands glued behind the operand [at, past), a word or a quoted text alike, named `spelled` (LMX_grammar :1442-1446, a quoted text is a head_base): a ( a | нет |
| 2915 | 18 | missing separator | после кавычки стоит кавычка или слово сразу (без разделителя) | да | `spelled` | 2904: # what stands glued behind the operand [at, past), a word or a quoted text alike, named `spelled` (LMX_grammar :1442-1446, a quoted text is a head_base): a ( a | нет |
| 2918 | 18 | missing separator | после кавычки стоит `@`, `+` или `-` (постфиксный знак) | да | — | 2916: # «A quoted text takes no postfix `@`, because a closing ordinary quote must be followed by a field boundary» (LMX_grammar :1116): no suffix sign behind it | нет |
| 2931 | 1 | out of memory while building the graph | память: named = 0 | нет | — | — | нет |
| 2936 | 1 | out of memory while building the graph | память: head = 0 | нет | — | — | нет |
| 2982 | 1 | out of memory while building the graph | память: value = 0 | нет | `run` `at` `after` | 2973: # The value of a quoted text of `run` quotes at `at` to `after` (LMX_grammar 1.4.2) as the C string it stands for: the text between the runs, where an interior run longer than | нет |
| 3023 | 1 | out of memory while building the graph | память: buffer = 0 | нет | `size` `value` | — | нет |
| 3334 | 1 | out of memory while building the graph | память: word = 0 \|\| Names\arena_address_record\bind(state\arena made word) != 0 | нет | `0.50` `0.50` `1e2` `1e2` | 3326: # (html/LMX_semantics.en.md:199), so `0.50` stays `0.50` and `1e2` stays `1e2`; a computed result takes | нет |
| 3339 | 1 | out of memory while building the graph | память: numeric = 0 | нет | `2 + 2` | — | нет |
| 3344 | 1 | out of memory while building the graph | память: literal = 0 | нет | — | — | нет |
| 3347 | 1 | out of memory while building the graph | память: Names\arena_address_record\bind(state\arena literal numeric) != 0 | нет | — | — | нет |
| 3352 | 1 | out of memory while building the graph | память: literal = 0 | нет | — | — | нет |
| 3361 | 1 | out of memory while building the graph | память: spelling = 0 \|\| record = 0 \|\| Names\arena_address_record\bind(state\arena record spelling) != 0 | нет | — | — | нет |
| 3394 | 1 | out of memory while building the graph | память: head = 0 \|\| square_name = 0 | нет | — | — | нет |
| 3492 | 1 | out of memory while building the graph | память: bracket = 0 | нет | `[contents]` | — | нет |
| 3499 | 1 | out of memory while building the graph | память: document = 0 | нет | `[contents]` | — | нет |
| 3502 | document\code | state document\code at + 1U document\message) | ошибка вложенного чтения квадрата (код взят из вложенного документа) | нет | — | — | нет |
| 3518 | 1 | out of memory while building the graph | память: made = 0 \|\| Names\arena_address_record\bind(arena made square_name) != 0 | нет | — | — | нет |
| 3540 | 1 | out of memory while building the graph | память: Builder\arena_structure_slot\literal(arena made inside) != 0 | нет | — | — | нет |
| 3549 | 1 | out of memory while building the graph | память: document = 0 | нет | `@(N)Lib\T` | — | нет |
| 3553 | 207 | an expression that the rules of the operations refuse | документ квадрата не даёт ровно одного корня (проверка результата чтения) | нет | `@(N)Lib\T` | — | нет |
| 3570 | 1 | out of memory while building the graph | память: body = 0 | нет | — | — | нет |
| 3575 | 1 | out of memory while building the graph | память: document = 0 | нет | — | — | нет |
| 3578 | document\code | state document\code at + 1U document\message) | ошибка вложенного чтения скобок (код взят из вложенного документа) | нет | — | — | нет |
| 3598 | 1 | out of memory while building the graph | память: signs = 0 | нет | `value` `[1 -]` `at` | — | нет |
| 3603 | 34 | an operation in a square leaves an operand empty | операция в квадрате оставляет операнд пустым | нет | `value` `[1 -]` `at` | — | нет |
| 3629 | 1 | out of memory while building the graph | память: document = 0 | нет | — | — | нет |
| 3634 | 1 | out of memory while building the graph | память: code = 1 | нет | — | — | нет |
| 3642 | 1 | out of memory while building the graph | память: spelled = 0 | нет | `x: "text{)}text{mix}"` | 3635: # «A malformed candidate inside a string is ignored as a mark without invalidating the string» (LMX_grammar 2.8.3, with the example `x: "text{)}text{mix}"`). | нет |
| 3655 | 1 | out of memory while building the graph | память: name = 0 \|\| Names\arena_address_record\bind(state\arena tree name) != 0 | нет | — | — | нет |
| 3657 | 1 | out of memory while building the graph | память: Operations\list_item_to_int\note(state\open\ops (cast: (@) tree)) != 0 | нет | — | — | нет |
| 3709 | 1 | out of memory while building the graph | память: buffer = 0 | нет | `at` `past` `fo{# c}r` `for` | 3700: # The word from `at` to `past` that has Mix marks inside it (LMX_grammar 2.8.1: «A mark inside a word disappears and the two parts join. For example, `fo{# c}r` gives just the word / 3701: # `for`. The graph has no separate field for this mark. Adjacent marks count as one.» «This only happens when word characters touch the mark on both sides.»): the scanner has / 3702: # already ended the span of the word after the last mark, where such a byte follows it. Each mark is read as a document of its own («Each `{...}` form is parsed as a separate | нет |
| 3717 | 18 | missing separator | знак `@` в тексте до конца ядра слова | нет | `a{m}b@` `ab@` | — | нет |
| 3725 | 31 | unclosed Mix mark | `{` Mix mark не закрыт до конца текста | да | — | — | expression.mjs:65 (близко) |
| 3732 | 1 | out of memory while building the graph | память: document = 0 | нет | — | — | нет |
| 3737 | 1 | out of memory while building the graph | память: code = 1 | нет | — | — | нет |
| 3740 | code | unmatched closing parenthesis or an unreadable Mix mark | непарная `)` или нечитаемая метка Mix (код из вложенного документа) | да | — | — | нет |
| 3769 | 1 | out of memory while building the graph | память: head = 0 | нет | — | — | нет |
| 3797 | 1 | out of memory while building the graph | память: value = 0 | нет | `\{` | 3789: # the marks of the VALUE of the string (LMX_grammar 2.8.3; the graph holds the value): an ordinary string's value is its text with the C99 escapes | нет |
| 3804 | 1 | out of memory while building the graph | память: bad_mask = 0 | нет | `\{` | 3799: # a malformed escape that stands before a brace (`\{`) keeps its backslash in the value, and the brace after it is no mark of the string (LMX_grammar 2.8.3: | нет |
| 3853 | 207 | an expression that the rules of the operations refuse | значение или голова равны 0 (ошибка памяти в виде отказа операций) | нет | — | 3841: # a ( glued behind it calls what it points to (LMX_semantics :1823 «a callable pointer can be called»), a [ indexes it | нет |
| 3860 | 1 | out of memory while building the graph | память: Operations\list_item_to_int\value(list\ops value) != 0 | нет | — | — | нет |
| 3870 | 1 | out of memory while building the graph | память: name = 0 | нет | — | — | нет |
| 3877 | 1 | out of memory while building the graph | память: outcome < 0 | нет | — | — | нет |
| 3887 | 1 | out of memory while building the graph | память: name = 0 | нет | `at` `past` | — | нет |
| 3894 | 1 | out of memory while building the graph | память: outcome < 0 | нет | `at` `past` | — | нет |
| 3942 | 1 | out of memory while building the graph | память: step = 0 \|\| head = 0 | нет | `past` | 3934: # a counted step of a path with its call or its colon at `past`: the composite step holds the group and then the Frame of the word (LMX_grammar :1095, the head / 3935: # is retained «with the number expression and name or call inside»). The step takes the operand's place at once and the Frame closes into its second cell, as a | нет |
| 3950 | 1 | out of memory while building the graph | память: Names\arena_address_record\bind(state\arena step step) != 0 | нет | — | — | нет |
| 3963 | 1 | out of memory while building the graph | память: spelled = 0 | нет | — | — | нет |
| 3968 | 1 | out of memory while building the graph | память: head = 0 | нет | — | — | нет |
| 3991 | 1 | out of memory while building the graph | память: Names\arena_address_record\bind(state\arena made made) != 0 | нет | — | 3985: # section 7; LMX_grammar :913 «The prefixes and the base form a single head», 4.2 the group «is retained with that prefix») | нет |
| 4007 | 1 | out of memory while building the graph | память: spelled = 0 | нет | — | — | нет |
| 4012 | 1 | out of memory while building the graph | память: head = 0 | нет | — | — | нет |
| 4031 | 207 | a question mark needs its own colon, both spaced | вопросительный знак ждёт своё двоеточие, а двоеточие склеено (`?` и `:` через пробел) | да | — | 4022: # a number is never a head (LMX_grammar :1006): the number is a field and the colon after it is the next one | expression.mjs:290 (близко) |
| 4051 | 1 | out of memory while building the graph | память: typed = 0 \|\| (spelling != 0 && Names\arena_address_record\bind(state\arena typed spelling) != 0) | нет | — | — | нет |

## Отказы через `Reader\state_ops_to_int\refused` (код 200 + исход)

| строка вызова | код | слова | условие | пара знаков | js-parser |
|---|---|---|---|---|---|
| 348 (вызов) | 200+исход | — | исход Operations из `Reader\state_ops_to_int\refused` (reader.lm2:2852–2869) | — | — |
| 394 (вызов) | 200+исход | — | исход Operations из `Reader\state_ops_to_int\refused` (reader.lm2:2852–2869) | — | — |
| 669 (вызов) | 200+исход | — | исход Operations из `Reader\state_ops_to_int\refused` (reader.lm2:2852–2869) | — | — |
| 788 (вызов) | 200+исход | — | исход Operations из `Reader\state_ops_to_int\refused` (reader.lm2:2852–2869) | — | — |
| 904 (вызов) | 200+исход | — | исход Operations из `Reader\state_ops_to_int\refused` (reader.lm2:2852–2869) | — | — |
| reader.lm2:2852–2869 | 201 | a question mark without its colon | передан исход 1 из Operations: вопросительный знак без своего двоеточия | да | expression.mjs:290 (близко) |
| reader.lm2:2852–2869 | 202 | a question mark with no condition before it | передан исход 2: вопросительный знак без условия перед ним | да | expression.mjs:290 (близко) |
| reader.lm2:2852–2869 | 203 | the first branch of a conditional is absent | передан исход 3: первая ветка условного выражения отсутствует | да | expression.mjs:290 (близко) |
| reader.lm2:2852–2869 | 204 | the second branch of a conditional is absent | передан исход 4: вторая ветка условного выражения отсутствует | да | expression.mjs:290 (близко) |
| reader.lm2:2852–2869 | 205 | a colon with no question mark before it | передан исход 5: двоеточие без вопросительного знака перед ним | да | expression.mjs:290 (близко) |

## Закрепление строк «да»

Закрепление найдено по тексту сообщения, а не по строке кода: тесты не ссылаются на номер строки reader.lm2. Поэтому колонка «где» даёт совпадения по слову.

| сообщение | код | pair-refused.lm2 | reader-own-reference.txt (имена записей) | parser-stream-reference.txt (строки) | tests/parser/current/expectations.json (path, exit, outcome) |
|---|---|---|---|---|---|
| unclosed Mix mark | 31 | да (1) | нет | нет | нет |
| unclosed index bracket form | 5 | да (1) | нет | нет | нет |
| unclosed parenthesized form | 5 | да (1) | нет | нет | `tests/parser/current/parts_split_dotted_prefix.lmx` (exit 0, PENDING_KERNEL3) |
| unterminated block string literal | 20 | да (1) | нет | да, строка 497 (всего 1) | нет |
| unterminated raw comment block | 24 | да (1) | нет | да, строка 486 (всего 1) | нет |
| bounded form continuation must stay inside the form | 13 | да (1) | нет | да, строка 817 (всего 1) | нет |
| unexpected character in field list | 6 | да (2) | `disabled_without_colon_refused`, `disabled_hash_no_word_refused`, `mix_comment_hash_glued_refused` | да, строка 971 (всего 4) | нет |
| a mark glued to what is no word | 34 | да (1) | `mark_glued_to_a_group_outside_a_string_is_malformed` | нет | нет |
| unmatched closing parenthesis | 33 | да (1) | нет | да, строка 1082 (всего 1) | нет |
| unmatched closing brace | 33 | да (1) | нет | нет | нет |
| unmatched closing bracket | 33 | да (1) | нет | нет | `tests/parser/current/call_line_bracket_no_close_refused.lmx` (exit 1, PENDING_KERNEL3); `tests/parser/current/call_line_group_bad_paren_refused.lmx` (exit 1, PENDING_KERNEL3); `tests/parser/current/call_line_inner_bad_bracket_refused.lmx` (exit 1, PENDING_KERNEL3); `tests/parser/current/call_line_inner_unclosed_bracket_refused.lmx` (exit 1, PENDING_KERNEL3) |
| missing separator | 18 | да (6) | `square_with_a_word_glued_after_it_is_refused`, `quoted_text_takes_no_suffix_grammar_1116`, `word_glued_before_a_quoted_text_has_no_boundary`, `two_quoted_texts_with_no_boundary`, `quoted_text_takes_no_increment_grammar_1116`, `raw_quoted_text_takes_no_suffix_grammar_1116` … ещё 3 | нет | `tests/parser/current/depth_joined_operator_refused.lmx` (exit 1, PENDING_KERNEL3) |
| a question mark needs its own colon, both spaced | 207 | да (1) | `question_glued_needs_its_own_colon`, `colon_of_a_conditional_is_not_glued` | нет | нет |
| an expression that the rules of the operations refuse | 207 | да (3) | `backslash_glued_before_refused`, `backslash_glued_before_field_refused`, `backslash_end_of_line_refused`, `backslash_doubled_refused`, `sign_both_glued_is_malformed`, `sign_glued_both_sides_less` … ещё 6 | нет | нет |
| an unescaped line break before the closing quote | 19 | да (1) | `unspliced_line_end_in_a_quoted_text_is_refused`, `escaped_quote_does_not_close_before_the_line_end`, `quoted_text_left_open_at_the_end_of_the_text` | нет | нет |
| an exact name is not closed | 4 | нет | `exact_name_never_closed` | нет | нет |
| unterminated multiline quoted text | 4 | да (1) | `multiline_of_a_carriage_return_alone_is_six_quotes` | нет | нет |
| a depth dot with its group and no operation after it | 34 | да (2) | `depth_dot_after_a_word_with_a_space_has_no_operation`, `depth_dot_with_a_group_that_is_unmatched_is_malformed_first`, `depth_dot_glued_after_c_has_no_operation`, `depth_dot_glued_after_py_has_no_operation`, `depth_dot_alone_has_no_operation`, `depth_dot_alone_with_spaces_in_the_group_has_no_operation` … ещё 4 | нет | нет |
| a dot before an operation needs its group: .(depth)op | 207 | да (1) | `dot_before_an_operation_needs_its_group` | нет | нет |
| no sign is spelled .. | 207 | да (1) | `dot_twice_is_no_sign` | нет | нет |
| an exact name stands glued after a dot | 207 | нет | нет | нет | нет |
| a dot joins a name and its first member only | 207 | да (1) | `dot_joins_a_name_and_its_first_member_only`, `dot_glued_behind_a_group_is_refused` | нет | нет |
| unmatched closing parenthesis or an unreadable Mix mark (код из вложенного документа) | из вложенного | нет | нет | нет | нет |
| a colon with no question mark before it | 205 | да (1) | нет | нет | нет |
| a question mark without its colon | 201 | да (2) | `conditional_without_colon_points_at_the_question` | нет | нет |
| a question mark with no condition before it | 202 | нет | нет | нет | нет |
| the first branch of a conditional is absent | 203 | да (1) | нет | нет | нет |
| the second branch of a conditional is absent | 204 | да (1) | `conditional_second_branch_absent_points_at_the_colon` | нет | нет |

**Не закреплено ни в одном файле из списка:** `an exact name stands glued after a dot` (код 207; строка 2690). Ни одного совпадения в файлах, даже в reader-own-reference.txt.

**Примечание по expectations.json:** путь файла — `tests/parser/current/expectations.json` (в корне репозитория), не `lmx-dev/kernel-3/tests/parser/current/`. Все записи со статусом `PENDING_KERNEL3`: это ожидания, которые ещё не проверены kernel-3. В expectations.json встречаются слова `unterminated` (8 записей: `quotes_unclosed_*`, `parts_unterminated_*`, `invalid_*_unclosed_*`, `p0_tree_contract/invalid_triple_unclosed`), но точных сообщений строк таблицы там нет. Поэтому эти записи я в закрепление не включаю, а перечисляю только как ближайшие по смыслу.

## js-parser: что совпадает

Все совпадения — приблизительные. js-parser — это подмножество для начальной загрузки (bootstrap): у него нет уровней строк, длин fence для блоков, меток Mix и `#`-структур, поэтому большинство строк таблицы в нём отсутствуют. Ветки, которые похожи по смыслу: `expression.mjs:60` (закрывающий знак без открывающего), `expression.mjs:65` (нет закрывающего), `expression.mjs:98` (`\` должна прилегать к шагу), `expression.mjs:290` (условное выражение нужно `:`), `lexer.mjs:274` (байт 0 вне текста), `lexer.mjs:294` (не закрыто точное имя), `lexer.mjs:328` (перевод строки в обычном тексте), `lexer.mjs:341` (обычный текст не закрыт), `lexer.mjs:409` (точка перед знаком, не именем).

