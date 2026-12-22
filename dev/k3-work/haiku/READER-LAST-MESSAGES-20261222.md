# Сообщения Reader «form not written yet»: что книга читает, что отказывает, что не имеет предложения

Дата: 22 декабря 2026. Только чтение, без прогонов: кратчайшие источники найдены по тексту ветки, не проверены инструментом (прогон — helper, по cases). Reader — `reader.lm2` из коммита fifth `263f43460` (3835 строк); номера строк — в нём. Книги — `html/LMX_grammar.en.md` и `html/LMX_semantics.en.md` в `main`; все номера строк книг сверены по тексту.

## 1. Что найдено о самих сообщениях

- В коде Reader 37 строк с сообщением «form not written yet: …» (без комментариев); различных текстов 28. В задаче было 27. Расхождение на один текст я не смог сопоставить и перечисляю все 28.
- В записях справочника `263f43460` (`tests/*reference*.txt`, `reader-own-reference.txt`, `parser-set-reference.txt`, `parser-stream-reference.txt`) ни один из 28 текстов не встречается, и ни одна запись не ожидает код 99 (`REFUSED 99`: 0 вхождений). В этом смысле записи справочника эти сообщения не достигают.
- На странице дня `ae42a2587` (main, GREEN) reader_check по записям set и stream дал 8 записей с кодом 99 в 4 формах: «a question mark or a colon glued…» 1, «a depth dot before what is no operation or call» 5, «a word with an @ or a Mix mark inside it» 1, «an @ glued on both sides» 1. Reader `ae42a2587` (`lmx-dev/kernel-3/kernel/reader.lm2`) имеет 29 текстов; отличие от fifth — «a depth dot before what is no operation or call». Версия fifth эти записи, по указанию Опуса, читает или отказывает; на странице это не видно, поэтому я это не утверждаю.

## 2. Сообщения (28 различных текстов)

Вердикт: «читает» — книга даёт чтение, Reader отвечает 99 (не записано); «отказ» — книга называет источник ошибкой, Reader отвечает 99 (расхождение); «нет предложения» — после поиска в обеих книгах; «не достижимо» — ветка по чтению не срабатывает.

| № | сообщение (строки fifth reader.lm2) | условие ветки (по коду) | кратчайший источник (по чтению) | предложение книги (файл:строка) и что оно даёт | вердикт |
|---|---|---|---|---|---|
| 1 | a closer left of the line its bracket opened on (1334) | открыта скобка, не `}` (1328); строка начинается с закрывающей, её отступ ≤ отступа строки открытия (1332–1333) | `f(` и на следующей строке `)` в колонке 0 | G484 (2.5): «Only a line beginning with the matching closer may return to the opener's level.» — закрывающая на уровне открытия читается; «левее» не сказано | на уровне открытия — читает; строго левее — нет предложения; Reader 99 |
| 2 | a Mix mark that goes on over several lines (1390, 1404, 1857) | `fenced = -2` (1389, 1403); метка открыта, её комментарий не закрыт в строке (1856) | `y: {`, с отступной строкой под ним и `}` | G655 (2.8): «lines indented under `y: {` stand one level below the local root and form an anonymous Structure in the Mix» — книга даёт анонимную структуру в Mix | читает; Reader 99 |
| 3 | a run of = or * that begins an indented or dotted line (1412) | первые три символа — одинаковые `=` или `*` (1409) | `  ===` (с отступом) | G646 (2.7): «A pure column-zero line of N asterisks, where 3 ≤ N ≤ 80, opens a raw file comment» — только `*` в колонке 0; отступ и `=` не описаны | нет предложения для отступа и для `=`; Reader 99 |
| 4 | a mark with level dots and no item after them (1448) | точки уровня (`dotted ≠ 0`), точки доходят до конца строки (1443, 1447) | `{..` | G669 (2.8.1): «in dotted notation the dots still determine the level» — уровень есть, случая «точки без элемента» нет | нет предложения; Reader 99 |
| 5 | a sign of no width (1592; 2078) | после сканирования знака `past ≤ at` (1591; 2077) | по чтению не найден: сканер даёт знаку ширину ≥ 1 | G730 (3.2): «A unary operation always adjoins its operand» — пустой знак не описан | не достижимо по чтению; кандидат на снятие ветки (проверить `scan_registry_compact_atom_piece`) |
| 6 | a group after a counted group of a TYPE head (1745) | голова `[` или `@` вне квадратной операции; после счётной группы идёт `(` (1739, 1742, 1744) | `[](2)(3)` | G928 (5.3): «a parenthesized group can follow `[]` or `@`»; G939: «`[](2)@(3)` are already complete heads» — между группами стоит `@`; две группы подряд не описаны | нет предложения; Reader 99 (5.3 прочитан частично) |
| 7 | a hash glued to what follows (1797; 2599) | 1797: `#`, за ним `{` (1796); 2599: символ `#` в позиции токена (2598) | 1797: `#{a}`; 2599: `#abc` | G630 (2.7): «A space after `#` distinguishes a comment from a disabled Structure» — `#Draft:` и `#(a b)` отключены; G634: «Neither `#abc` nor `#)` supplies a comment delimiter or a suitable Structure. Both are errors.» | 1797: нет предложения для `#{`; 2599: отказ (G634: «Both are errors»); Reader 99 |
| 8 | a bracket glued to what is no word (1843) | `[` или `(` без пробела после символа вне списка (`, ; ( [ { } : @`), глубина 0 (1836) | `(a)[1]` | G501 (2.5): «The opening `[` of an index must immediately follow the expression being indexed.» — группа — выражение; `arr [index]` — отдельная структура | читает как индекс группы; Reader 99 |
| 9 | a question mark or a colon glued to what is next to it (2122) | `?` или `:` и склеенный сосед (2118–2119) | `(a):b` и `a?b` | для `(a):b`: G497 (2.5): «A nonempty bounded group can also be a complete head before a colon, as in `(Model): p`» — читает; для `a?b`: G204 (1.3): «A binary operation requires a separator on both sides … `1+2` violates the spelling rule»; G779 (3.5): «A separate colon divides the alternatives.» | `(a):b` — читает; `a?b` — отказ; Reader 99 в обоих |
| 10 | a declaration that no single name stands before (2211) | двоеточие в позиции 0, или без пробела перед ним, или нет предыдущего значения, или висит оператор (2210) | `:int 5` | G836 (4.1): «In the single form `name :TYPE value`, the colon touches the complete type. The field name precedes it» — имя перед двоеточием; явного отказа нет | нет предложения; Reader 99 |
| 11 | a declaration after a value that is no name (2213) | предыдущее значение не имя (2212) | `1 :int 5` | G836 (4.1): имя перед двоеточием (то же) | нет предложения (явного отказа нет); Reader 99 |
| 12 | a declaration whose TYPE goes on after its squares in another form (2222; 2233) | TYPE начинается с `[` или `@`; после квадратов идёт `( [ : { \ . @` (2217, 2220, 2221) — для 2222; для 2233: двоеточие и `[` (2232) | 2222: `x :[]int(1) 5`; 2233: `x :[][3]int 5` | 2222: G913 (5.2): «The prefixes and the base form a single head … `[]@int`, `[n]@(N)T`, `[n]@[m]T`» — `(1)` после базы не описан; 2233: G843 (4.1): `matrix :[][3]int` — книга даёт чтение | 2222 — нет предложения; 2233 — читает; Reader 99 |
| 13 | a declaration whose TYPE does not begin with a word (2235) | символ после двоеточия не начало слова (2234) | `x :(int) 5` | G850 (4.1): «A single declaration's complete requirement can come from a type variable or a computed expression» (примеры `x :T`, `y :type(sample)`); группа как TYPE не названа | нет прямого предложения (ближайшее G850); Reader 99 |
| 14 | a declaration whose TYPE is not a plain word (2243) | после слова TYPE стоит `( [ : {` (2242) | `y :f(2) 5` | G855 (4.1): `y :type(sample)` — вычисленное выражение задаёт требование | читает (вычисленный TYPE); Reader 99 |
| 15 | a declaration whose TYPE is a path with an @ or a Mix mark in a step (2252) | путь с `\` и ступенью, где `@` или метка (2247, 2251) | `x :S\p@ 5` | G1116 (6.1): «in a TYPE position `@` is always the type» — `@` здесь тип, не ступень; G667 (2.8.1): метка после `\` остаётся полем | читает (тип `@`; метка — поле); Reader 99 |
| 16 | a declaration whose TYPE is a path that goes on in another form (2255) | после пути `( [ : { \ . @` (2254) | `x :S\p[1] 5` | S2110 (semantics): «The `\` separator adjoins both parts of a path. Indexing `a[i]` selects an array element» + G501 | читает индекс ступени; Reader 99 |
| 17 | a declaration whose TYPE path is no single expression (2269; 2274) | корень пути не один выражение (2267); `path_expression = 0` (2273) | `x :S\ p 5` | G1085 (6.1): «`a\ b` is an error» | отказ; Reader 99 |
| 18 | an @ glued on both sides (2325) | `@` с обеих сторон без пробела (2321) | `a@b` | G204 (1.3): «A binary operation requires a separator on both sides … `1+2` violates the spelling rule» — отказ; G152 даёт префикс и постфикс по одной стороне, оба вместе не описаны | отказ; Reader 99 |
| 19 | a quoted text glued to what is before it (2453) | символ перед кавычкой не разделитель и не знак (2452) | `a"b"` | G240 (1.4.1): «A closing ordinary quote must be followed by a field boundary» — о границе после кавычки, не о склейке слева; в семантике по кавычкам и склейке ничего нет (поиск) | нет предложения (обе книги); Reader 99 |
| 20 | a quoted text glued after a dot (2455) | перед кавычкой точка (2454) | `a."b"` | G206 (1.3): «A dot followed by a digit begins a number … The pair `.(` begins a depth modifier» — точка перед кавычкой не описана; таблица `not-written.lm2` ссылается на docs/spec/OPERATOR_DEPTH.en.md:65 — вне двух книг | нет предложения в html; Reader 99 |
| 21 | a dot that no word holds (2595) | точка, не начинающая число (2524–2525) | `a.` | G1091 (6.1): «One dot between an initial identifier and its first member is accepted» — с членом; без члена не описано | нет предложения; Reader 99 |
| 22 | a percent sign (2597) | символ `%` в позиции токена (2596) | `1 % 2` | S526 (semantics, таблица операторов): `| Multiplicative | `*`, `/`, `%` | Left |` — бинарная мультипликативная операция, левая ассоциативность | читает `%` как операцию; Reader 99 |
| 23 | a word with an @ or a Mix mark inside it (2622; 3541) | `@` или метка внутри ядра слова (2621); в цикле склейки (3540) | метка: `fo{# c}r`; `@`: `a@b` внутри слова | метка: G665 (2.8.1): «A mark inside a word disappears and the two parts join. For example, `fo{# c}r` gives just the word `for`» — читает; `@` внутри слова: G152/G1116 — только отдельные стороны | метка — читает; `@` внутри слова — нет предложения; Reader 99 |
| 24 | a dereference glued before a bracket or a colon (2629; 2852; 3569) | после `@` (разыменование) сразу `( [ :` (2628; 2851; 3568) | `p@[1]` | G501 (2.5) индекс сразу за выражением + G1116 (6.1): «Postfix `@` adjoins its operand: a word (`p@`) …» — `p@` выражение; для `:` нет предложения | `p@[1]` — читает; `p@:` — нет предложения; Reader 99 |
| 25 | a TYPE path that is no single expression (3377) | корень пути не один выражение (3375), метод `path:` | `x :S\ p 5` (в TYPE) | G1085 (6.1): «`a\ b` is an error» | отказ; Reader 99 |
| 26 | a Mix mark inside a word that does not close (3549) | метка не закрыта в цикле склейки (3548) | `fo{# c` | G618 (2.6.4): «Complete block closure does not supply missing `)` or `]` characters …» — и «the outer wrapper still needs its `}`» — незакрытая метка ошибка | отказ; Reader 99 |
| 27 | a Mix mark inside a word that the reader cannot read (3562) | код чтения содержимого метки ≠ 0 (3561) | `fo{)}r` | G499 (2.5): «A bracket inside Mix cannot close an outer pair: `x: a {)} b` is invalid.» | отказ; Reader 99 |
| 28 | a number with a Mix mark inside it that is no number whole (3566) | число с меткой, счёт литерала 0 (3565) | `1{# c}2` | G665 (2.8.1): метка исчезает, части сливаются (`fo{# c}r` → `for`); G667: «This only happens when word characters touch the mark on both sides» — цифры слово → `12` | читает число `12`; Reader 99 |

## 3. Итоги по вердиктам

- **Книга читает, Reader отвечает 99 (не записано):** 1 (на уровне открытия), 2, 8, 9 (для `(a):b`), 14, 15, 16, 22, 23 (метка), 24 (для `p@[1]`), 28.
- **Книга отказывает, Reader отвечает 99 (расхождение):** 7 (для `#abc`), 9 (для `a?b`), 17, 18, 25, 26, 27.
- **Нет предложения (после поиска в обеих книгах):** 3, 4, 6, 10, 11, 12 (для 2222), 13, 19, 20, 21, 23 (для `@` внутри слова), 24 (для `p@:`), 1 (строго левее), 7 (для `#{`).
- **Не достижимо по чтению:** 5 (sign of no width). Ветка `past ≤ at` не срабатывает, пока сканер даёт знаку ширину ≥ 1. Это кандидат на снятие, но проверка — в `scan_registry_compact_atom_piece`, по чтению я её не прошёл до конца.

## 4. Проверки и оговорки

- Восемь предложений из `tests/not-written.lm2` (строки 10–17) проверены по книгам: G152, G206, G497, G501, G630, G665, G779 и заголовок 4.1 (G834) существуют и говорят то, что записано в таблице. Таблица ссылается на G152 для «@ glued on both sides»: G152 описывает каждую сторону отдельно, оба вместе — нет.
- Ссылка `READER-FORMS R8: docs/spec/OPERATOR_DEPTH.en.md:65` для сообщения 20 лежит вне двух книг. В html по этой форме ничего не найдено.
- Не читал полностью: 2.5 (482–507) — только строку 484; 5.5 (991–1003) — индекс; 6.2 (1122–1135) — двоеточия и объявления; 5.3 (926–948) — частично. Для них «нет предложения» означает «по поиску», а не по полному чтению.
- Кратчайшие источники найдены по тексту ветки; ни один не прогнан. Прогоны — helper, по cases.
- Счёт: 28 различных текстов в fifth reader (37 строк); Опус назвал 27. Расхождение на один текст не сопоставлено.

## 4. Пометки по проверке помощника (ядро `9eee5bcd9`, общий инструмент)

Источник ответов: `dev/k3-work/helper/READER-SOURCES-TABLE-20261222.md` (33 источника, `reader_check`). Пометка по строке: «reached: 99» — источник доходит до сообщения «form not written yet»; «read/refused elsewhere» — источник читается или отказывает другим кодом, сообщение 99 по нему не возникает. Строки без ответа помощника не помечены: для них нужен другой источник.

| № | сообщение (кратко) | пометка | основание (ответ помощника) |
|---|---|---|---|
| 4 | a mark with level dots and no item | read/refused elsewhere | `{..` даёт отказ 207, не 99 |
| 6 | a group after a counted group of a TYPE head | read/refused elsewhere | `[](2)(3)` читается |
| 7 | a hash glued to what follows | read/refused elsewhere | `#abc` даёт отказ 6, не 99 |
| 9 | a question mark or a colon glued | read/refused elsewhere | `a?b` даёт отказ 207, не 99 |
| 12 | a declaration whose TYPE goes on after its squares | read/refused elsewhere | `x :[][3]int 5` читается |
| 14 | a declaration whose TYPE is not a plain word | read/refused elsewhere | `y :f(2) 5` читается |
| 15 | a declaration whose TYPE is a path with @ | reached: 99 | `x :S\p@ 5`: книга читает (G1116), Reader отвечает 99 |
| 16 | a declaration whose TYPE path goes on in another form | read/refused elsewhere | `x :S\p[1] 5` читается |
| 17 | a declaration whose TYPE path is no single expression | reached: 99 | `x :S\ p 5`: книга отказывает (G1085), Reader отвечает 99 |
| 19 | a quoted text glued to what is before it | read/refused elsewhere | `a"b"` даёт отказ 18, не 99 |
| 20 | a quoted text glued after a dot | read/refused elsewhere | `a."b"` даёт отказ 18, не 99 |
| 21 | a dot that no word holds | read/refused elsewhere | `a.` читается |
| 22 | a percent sign | read/refused elsewhere | `1 % 2` даёт атом `1` (свёртка константы; `1 * 2` даёт 2), хвост не теряется, 99 нет |
| 24 | a dereference glued before a bracket or a colon | reached: 99 (для `p@[1]`); read (для `p@:`) | `p@[1]`: книга читает, Reader отвечает 99; `p@:` читается |
| 25 | a TYPE path that is no single expression (метод `path:`) | reached: 99 | то же, что строка 17 |
| 26 | a Mix mark inside a word that does not close | reached: 99 (другое сообщение) | `fo{# c`: книга отказывает (G618), Reader отвечает 99 другим текстом |
| 27 | a Mix mark inside a word the reader cannot read | reached: 99 (другое сообщение) | `fo{)}r`: книга отказывает (G499), Reader отвечает 99 другим текстом |

Не помечены (ответов помощника нет): 1, 2, 3, 5, 8, 10, 11, 13, 18, 23, 28. Строки 4, 7, 9, 19–22 отказом не доходят до 99: для них нужен другой источник, который достигает своего сообщения (помощник предложен на следующем шаге Опуса). Расхождения с книгой по строкам 15, 17, 24, 25, 26, 27 — для автора и для fifth, это не ошибка этой страницы.
