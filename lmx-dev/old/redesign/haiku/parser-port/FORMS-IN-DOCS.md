# H31: формы, комментарии, форматирование и имена в документах

Исполнитель: Haiku. Задание: Opus, H31, пункты 1–6; добавка Opus (а)–(в) о именах и комментариях; ответ автора по пункту 1, переданный Opus. Дата: 2026-12-07. Отчёт только для чтения: норма, код и ледгер не менялись.

**Область поиска:** `html/`, `docs/spec/`, `design/`, `LMX_blog/` (включая `q/`), `steps/`, `lmx-dev/redesign/`, `work_plan.md`. Не смотрел: `build2/`, `dev/` и `docs/core_catalog/bindings/` (там совпадения на `printf("%s")` и на «скорость» относятся к C-библиотекам, не к языку).

**Обозначения.** «(не в документах)» — слова, которые есть только в сообщениях Opus и не записаны в файле. Строки — `файл:строка` в рабочей копии на момент поиска. Цитаты дословные, на языке оригинала.

## 0. Сводка

- **1. Квадратные виды — структуры.** Да. Квадратная область — Structure: обычная с головой `[`, компактная операция с головой `[op`. Отдельной пометки или флага вида в документах нет: роль задаёт позиция. Заголовка «PREFIX, GROUP, INDEX» в документах нет; эти слова стоят в EBNF как аргументы `square_form(…)`.
- **2. Комментарий — Structure с головой `%…`.** В документах не записано. Норма: комментарий сохраняется в графе; `%` отключает элемент и сохраняет его в графе. Имени `%head` в документах нет (только `design/stage-2-parser/PORT.md:63, 74`, поправка автора через Opus).
- **3. Форматирование не сохраняется.** Да, в нескольких местах: слова автора в блоге, план работ, семантика. Противоречия есть (раздел 8).
- **4. Пропущенные позиции и отсутствующее поле среза.** Пропуск сохраняется как позиция без сдвига остальных аргументов. Отсутствующее поле — обычное отсутствующее поле без нового значения. Форма записи этого в графе нормативом не задана.
- **5. Метки Mix.** Метка — Structure документа `{…}`. Место метки названо то «attaches», то «anchors» (якоря). Нормативной формы записи метки нет.
- **(а) Имена не в графе, а в таблице «адрес → имя».** Да, по документам. Причины (скорость, запрет посимвольного сравнения) в документах не найдены: они есть только в словах автора, переданных Opus.
- **(б) `%` в таблице имён.** В документах не найдено.
- **(в) Комментарии вне графа.** Раздел 7: семь мест, из них одно — текущее решение дизайна текстового цикла, которое противоречит норме.

## 1. Квадратные виды (пункт 1)

### 1.1 Нормативные места

| Место | Цитата |
| --- | --- |
| `html/LMX_grammar.en.md:281` | «A Structure has four written forms: parentheses, short form, block form and square brackets.» |
| `html/LMX_grammar.en.md:429` | «A square region can stand alone, precede a head or follow another item. Parsing preserves its position and attachment.» |
| `html/LMX_grammar.en.md:472` | «the head of `dataset: harvest` is `dataset`, and the head of `[]: matrix` is `[]`.» |
| `html/LMX_grammar.en.md:749` | «The remaining heads are `[]@int`, `@[]int` and `[][3]int` respectively. Prefix order is preserved.» |
| `html/LMX_grammar.en.md:775` | «The first body's two fields are the name `arr` and a square group.» |
| `html/LMX_grammar.en.md:795` | «Square regions before a base belong to a composite head.» |
| `html/LMX_grammar.en.md:864` | «A square region following an item forms an attached suffix.» (§5.5) |
| `html/LMX_grammar.en.md:908` | «The form `[op …]` begins with an operator symbol immediately after its opening bracket.» … «A space in `[ op]` leaves an ordinary square group.» (§5.7) |
| `html/LMX_grammar.en.md:8` | «The parser retains this form without marking it as a call or declaration.» |
| `docs/spec/LMX_grammar.en.md:500` | «Every structural `[`, including TYPE axes, symbolic heads, VALUE, DATA and field occurrences, enters the common square subparser.» |
| `docs/spec/LMX_grammar.en.md:986` | «The square-form component is a delegated part of this same automaton, not a second P0.» |
| `docs/spec/BRACKET_SUBPARSER.en.md:9` | «This is a subparser of the main parser activated from "["; the compact form "[op", without spaces, must be a trigger for calling it.» |
| `docs/spec/BRACKET_SUBPARSER.en.md:11` | «The component is inside **one main parser**.» |
| `docs/spec/BRACKET_SUBPARSER.en.md:13` | «The common P0 delegates every structural `[` to one square subparser.» |
| `docs/spec/BRACKET_SUBPARSER.en.md:34` | «The compact `[op …]` production takes recognition precedence.» … «A spaced `[ op]` uses the same entry and retains ordinary group grammar.» |
| `docs/spec/BRACKET_SUBPARSER.en.md:49` | (строка таблицы) «Square subparser … | Ordinary square-form graph, `nextPosition` after its closer and source span» |
| `docs/spec/BRACKET_SUBPARSER.en.md:87` | «`Index` and `Slice` here name ordinary graph descriptions passed to the existing consumers.» |
| `docs/spec/BRACKET_SUBPARSER.en.md:121` | «The grouper receives a prepared designator/configuration graph, not a bracket string.» |
| `docs/spec/TENSOR_EXPRESSIONS.md:401` (RU) | «Единый квадратный подпарсер сначала распознаёт полную компактную продукцию `[op …]`. Пробел в `[ * ]` сохраняет грамматику обычной Structure.» |
| `docs/spec/TENSOR_EXPRESSIONS.md:478` (RU) | «Конфигурация хранится отдельно от канонического имени.» |

EBNF (`docs/spec/LMX_grammar.en.md`, §32): `square_prefix ::= square_form(PREFIX)` (1268); `index_access_suffix ::= square_form(INDEX)` (1359); `square_body(PREFIX)` (1373), `square_body(GROUP) ::= [ field_list | vertical_field_list ]` (1376), `square_body(INDEX) ::= index_body` (1377); `compact_frame` (1409) и `square_form(GROUP)` (1411).

### 1.2 Что записано по норме

- **Квадратная область — Structure.** `html:281`, `html:429`; `BRACKET:49` («Ordinary square-form graph»).
- **Голова.** Обычная квадратная область — голова `[`: `html:472` (голова `[]: matrix` — `[]`). Пустая пара с внешним именем — голова `[]` (`BRACKET:30`, «Declaration head»). Компактная операция — голова, начинающаяся с токена сразу после `[` (`BRACKET:34`, `TENSOR:401`). Отдельного слова «голова `[*`» в документах нет.
- **Роль без пометки.** `html:8` («without marking it as a call or declaration»); `BRACKET:36` («The receiving syntax and structural role select the production without executing arguments.», продолжение строки 37: «They do not select a target method by trying alternative»).
- **Мини-подпарсер — часть общего парсера.** `BRACKET:9`, `BRACKET:11` («inside **one main parser**»), `BRACKET:13`. Срезы: `html:685` («The same rule applies inside square brackets: in `values[flag ? 1 : 2:6]`, the first colon completes the conditional part and the second separates slice fields.»).
- **Конфигурация компактной операции — отдельно от имени.** `TENSOR:478`; `BRACKET:121`.
- **Префикс, группа, индекс, самостоятельная область** — по позиции: `html:429` (самостоятельная, перед головой, после элемента); `html:749` (префиксы); `html:775` (группа в теле); `html:864` (индекс — прикреплённый суффикс); EBNF `docs/spec/LMX_grammar.en.md:1268, 1359, 1376`.

### 1.3 Пометка или флаг вида квадратной области: не найдено

Поиск по `(square|bracket|\[).{0,80}(kind|flag|tag|mark|role)` и в обратном порядке, по `html/LMX_grammar.en.md`, `docs/spec/LMX_grammar.en.md`, `docs/spec/BRACKET_SUBPARSER.en.md`, `docs/spec/TENSOR_EXPRESSIONS.md`, `docs/spec/OPERATION_FORMS.md`, совпадений о квадратных областях не дал. Единственный «флаг» нормы — «Mix flags» (`docs/spec/LMX_grammar.en.md:984`): это Mix, а не квадратные области.

Вид, который приходит извне, а не хранится: `BRACKET:26–32` (таблица «Enclosing form → Square production»); `BRACKET:81` («Pass its current position to the common parser with the INDEX-field receiving context»). Контекст передаётся, в граф не записывается.

**Места, которые говорят иначе.** Норма не говорит иначе. Против ответа автора стоит проектное описание: `lmx-dev/redesign/haiku/parser-port/REPRESENTATION.md:123` (CONFLICT C1): «The design's control table requires `A[*]B`, `A [*] B` and `A [ * ] B` to give the same operation-setting record.» По ответу автора `A [ * ] B` — голова `[` (обычная Structure), а `A[*] B` — голова `[*`; записи различаются. Сама норма (`TENSOR:401`) согласна с ответом автора.

### 1.4 Что не найдено

- Заголовка «PREFIX, GROUP, INDEX» или раздела «7.2» с таким названием нет. В `html/LMX_grammar.en.md` §7.2 — «Common nesting rules» (строка 993). Слова PREFIX / GROUP / INDEX стоят только в EBNF как аргументы `square_form(…)` (`docs/spec/LMX_grammar.en.md:1268, 1359, 1373–1377, 1409–1411`).
- Слов «голова `[*`» и «миниподпарсер» в документах нет.
- Ответ автора о голове `[` и `[*` (через Opus): «голова есть? Есть. Выражение есть ? Есть. … "[*" и тп это голова, "[" это голова, запускается миниподпарсер …» — (не в документах).

## 2. Комментарии (пункт 2 и добавка (б))

### 2.1 Норма

- `html/LMX_grammar.en.md:531` — «### 2.7 Comments and disabled source».
- `html:533` — «`#` starts a comment through the physical line end or current document end, whichever comes first. … Comments remain in the retained graph for source printing.»
- `html:540` — «`%` after indentation disables an item and its vertical body while retaining them in the graph. Space after `%` is optional.»
- `html:550` — «The `%` applies to `Draft` together with its two nested lines.»
- `html:554` — «Within a Mix document, the closing `}` ends a line comment.»
- EBNF: `html:1207` — `comment_body ::= "#" ignored_until_newline_or_document_end`; `html:1209` — `disabled_body ::= "%" enabled_line_body`.
- `docs/spec/LMX_grammar.ru.md:307` — «Прочитанный комментарий сохраняется в чистом графе и доступен при [выводе в LMX]. Текст комментария не исполняется. `%` в начале элемента после зоны отступа отключает элемент и всё его вертикальное тело.»
- `docs/spec/LMX_grammar.ru.md:309` — «Текст комментария сохраняется в графе.»

### 2.2 Расхождение внутри нормы о теле `%`

- `html:540`: «disables an item and its vertical body while retaining them in the graph».
- `docs/spec/LMX_grammar.ru.md:307`: «P0 сохраняет неактивный заполнитель, а не обычное поддерево тела.»

Первый текст говорит, что тело сохраняется в графе; второй — что вместо тела сохраняется заполнитель. `lmx-dev/redesign/haiku/parser-port/REPRESENTATION.md:104` повторяет первый. Нужно решение.

### 2.3 `%head` и имя комментария без головы

- `%head` и `%голова` как имя в документах не найдены. Поиск `%head|"%[a-zA-Z]|`%[a-zA-Z]|%голов` по `html/`, `docs/`, `design/`, `LMX_blog/`, `steps/`, `lmx-dev/redesign/` дал только C-строки `printf("%s…")` и две записи в `design/stage-2-parser/PORT.md`: `:63` (поправка автора) и `:74` — «**Комментарий** — Structure с LMX-именем «%голова» (поправка автора)».
- Имя комментария без головы в документах не найдено. Ответа нет.
- Слова автора «заводи имена "%head" и всё» — (не в документах), переданы Opus.

### 2.4 «Как есть»

- В документах: `html:533` («Comments remain in the retained graph for source printing.»); `docs/spec/LMX_grammar.ru.md:309` («Текст комментария сохраняется в графе.»); D-99 (`steps/defects.md:665–666`): «Прочитанный комментарий сохраняется в чистом графе и доступен при [выводе в LMX]».
- «как есть» в документах относится к строкам (`design/stage-2-parser/PORT.md:99`: «внутри строк все "как есть"»). К комментариям — не найдено. Слова автора «Комментарии хранятся в графе "как есть"» — (не в документах), переданы Opus.

## 3. Форматирование не сохраняется (пункт 3)

Слова автора в архивных записях блога (это ответы автора по записям, не редакция нормы):

- `LMX_blog/2026-11-29-lexical-name-visibility.md:23`: «> Форматирование исходного текста не сохраняется однако смысл сохраняется ПОЛНОСТЬЮ»
- `LMX_blog/2026-11-30-data-and-assignment.md:137`: «> хранить информацию о том как написали объявление типа _не надо_, мы не сохраняем форматирование.»
- `LMX_blog/2026-12-06-square-brackets-one-parse.md:26`: «> … смысл графа мы не меняем упрощением, только оригинальное форматирование можем терять операцией toLmx»
- `LMX_blog/2026-12-06-square-brackets-one-parse.md:49`: «исходное форматирование. Никаких «рабочих графов» — дублей графа — в новом коде.»

Нормативные и плановые тексты:

- `work_plan.md:1292`: «вывести исходник с тем же смыслом и стандартным форматированием.»; `:1294`: «Остальной текст может отличаться только форматированием.»; `:1298`: «Позиции в тексте определяются стандартным форматированием.»
- `html/LMX_semantics.en.md:255`: «A blank physical line closes all open blocks and resets the level to 0, as `---` does at level 0. It is therefore not inserted as formatting inside a continuing block.»
- `html/LMX_semantics.en.md:422`: «Delimiters define the written structure rather than configuring an operation: commas and semicolons follow the grammar rules.»
- `html/LMX_semantics.en.md:2542` (§15.3.3): «Formatting spaces and line breaks may differ, but literal/comment contents and mark attachments keep their meaning.»

Проектные тексты (Opus):

- `design/stage-2-parser/PORT.md:75–76`: «**Оформление не хранится.** `---`, пустые строки, отступы, запятые и пробелы, строчное и блочное тело — способы описать структуру; граф хранит только получившуюся структуру.»
- `design/stage-2-parser/PORT.md:64–66` (поправка автора): «То есть "---" и тп это не "граница" а способы описания структур и они дословно (форматирование) не сохраняются, сохраняется только смысл -- и это тоже десять раз проговаривали и записывали.»
- `design/text-cycle/DESIGN-TEXT-CYCLE.md:16`: «Пробелы и переносы, служащие только форматированию, могут отличаться.»
- `design/leaf-writer/DESIGN-LEAF-WRITER.md:133`: «форма показателя — форматирование, не хранятся (применение Fable, не слова автора).»

«Стандартное, самое красивое оформление» — `design/stage-2-parser/PORT.md:46`, `:63–64`; `work_plan.md:1292`.

## 4. Пропущенные позиции и отсутствующее поле среза (пункт 4)

- `html/LMX_grammar.en.md:353` (раздел «2.3 Fields, segments and missing positions», строка 330): «Repeated separators such as `a,,c`, `a;;c`, `a,;c` and `a;,c` preserve a skipped position; a leading separator can skip the first. Positions are retained: a later field does not move into the skipped position.»
- `docs/spec/LMX_grammar.en.md:392` (§11): «Repeated separators `a,,c`, `a;;c`, `a,;c`, `a;,c` denote a positional skip where the context admits empty positions; … P0 preserves the skip without shifting the other arguments. … `()` is a present empty Structure, not a skip.»
- `docs/spec/BRACKET_SUBPARSER.en.md:58`: «An omitted field remains an ordinary absent field. This does not introduce a new LMX value, sentinel integer, required boolean field, or a request for dynamic autofill.» … «must not be confused with an omitted slice field or absent axis list.»
- `BRACKET:82`: «If the parser returns at an immediate boundary without a region, retain an absent field.»
- `BRACKET:87`: «`a[::]` keeps three omitted fields; `a[()]` keeps one present expression.»

По норме граф держит позицию пропуска (без значения) и отсутствующее поле (не значение). Форма записи нормативом не задана: `lmx-dev/redesign/haiku/parser-port/REPRESENTATION.md:57` («silent on the record shape of a skipped position (the norm says only that it is retained)»), `:121` («silent on the record for an absent slice field as against an empty one»).

## 5. Метки Mix (пункт 5)

- `html/LMX_grammar.en.md:72`: «**Mix** is overlapping markup attached to the same source.»
- `html:106`: «`{end: blue}` ends only the `blue` range; the other ranges remain open.»
- `html:563`: «Each `{...}` form is parsed as a separate document. In `{end: blue}`, the parser retains a Frame headed by `end` with the field `blue`.»
- `html:580`: «`{color: red}` opens a mark with head `color` and value `red`.»
- `html:594`: «Mix marks inside a string belong to that string and remain in its text.»
- `html:602`: «Its marks do not join the outer active chain.»
- `html/LMX_semantics.en.md:2760` (§15.12): «One source traversal builds ordinary Structures and attaches marks.»
- `html/LMX_semantics.en.md:2762`: «`{…}` contains the Structure describing a mark.»
- `docs/spec/LMX_semantics.en.md:2971` (§29, та же мысль): «One source traversal builds ordinary Structures and anchors Mix marks.» — разница с `html:2760`: «attaches» против «anchors».
- `html/LMX_semantics.en.md:2542`: «Mix marks are placed at their defined source anchors.»
- `docs/spec/LMX_grammar.en.md:984`: «Output O retains Structures, Frames, atoms, Mix flags, and spans;»
- `docs/spec/LMX_grammar.en.md:806`: заголовок «## 19. Braces and Mix anchoring».
- `design/text-cycle/DESIGN-TEXT-CYCLE.md:18`: «Метки `{#MIX}` на этом этапе пропускаются; повтор с метками — после приёмки MIX.»
- `design/stage-2-parser/PORT.md:96`: «**Комментарии и метки Mix** — по документам (H31); решение о таблицах и якорях отменено поправкой автора.»

Вывод по пункту 5: метка — Structure `{…}` документа (`html:563`, `html/LMX_semantics.en.md:2762`). Место метки в нормативе названо «anchors» в трёх текстах и «attaches» в одном. Форма записи метки нормативом не задана (`REPRESENTATION.md:114`: «silent on the record shape of a mark»). Решение о якорях отменено (`PORT.md:96`), но нормативные тексты ещё говорят о них — раздел 8.

## 6. Имена в таблице «адрес → имя», не в графе (добавка (а))

- `docs/spec/CORE.md:59` (§0.2, пункт 5): «**Names are canonical strings.** A name lives in the table `{address → name}`; the address is the address of the slot.»
- `docs/spec/CORE.md:145` (§0.4): «| `names` | Canonical identifier strings, the table `{slot address → name}`, the table `{Structure address → slot address}`. |»
- `docs/spec/L1_spec_en.md:141`: «It allocates no `leaf` wrapper for an already typed primitive cell and stores no names in graph records.»
- `docs/spec/kernel-implementation.en.md:878`: «Each arena has rows `{address, name}`.»
- `docs/spec/kernel-implementation.en.md:888`: «A node's name is not used during execution: the table `{address → name}` serves printing the graph as text…»
- `LMX_blog/2026-11-30-data-and-assignment.md:25`: «По адресу слота таблица имён даёт ссылку на общее написание для вывода графа в текст.»
- `LMX_blog/2026-11-30-data-and-assignment.md:101` (слова автора): «address->name разумеется переиспользует один и тот же одинаковый name всегда»
- `design/stage-2-parser/PORT.md:40`: «Написанные имена записываются в таблицу «адрес → имя»: это запись, а не разрешение.»
- `design/stage-2-parser/PORT.md:92`: «**Имена** — одна интернированная строка на одинаковое имя; ключ — адрес слота в storage (слова автора 30 ноября, семантика :381).»

Старое слово автора (30 ноября) «ВСЕ вообще имена и числа уходят в таблицу address->name» (`LMX_blog/2026-11-30-data-and-assignment.md:97`) в части чисел заменено проектом: `PORT.md:88–91` (`{typeDecimal value}`).

**Причина (скорость, нет посимвольного сравнения): в документах не найдена.** Поиск по `для скорости|соблазн|посимвольн|скорост[ьи]|for speed|character-by-character|compare.{0,20}character` по `html/`, `docs/`, `design/`, `LMX_blog/`, `steps/`, `lmx-dev/redesign/`, `work_plan.md`, `AGENT_RULES.md` дал только нерелевантные совпадения: «разбор посимвольно» (`design/l1-to-l2/DESIGN-L1-TO-L2.md:242`, о прототипе); «соблазна делать valued» (`LMX_blog/2026-12-03-expression-grouping.md:68`, о L1). Слова автора о скорости и о запрете посимвольного сравнения — (не в документах), переданы Opus.

Вопрос к Opus: `html/LMX_grammar.en.md:130` — «The head is stored separately from the body fields.» Это про голову Frame в исходном разборе (P0). Нужно решить, относится ли «имя не хранится в графе» к голове Frame в P0 или только к чистому графу.

## 7. Комментарии вне графа и имена в графе (добавка (в))

| № | Место | Что сказано | Статус |
| --- | --- | --- | --- |
| 1 | `design/text-cycle/DESIGN-TEXT-CYCLE.md:50–54` (Решения 1) | «Носитель комментария — запись об источнике при ячейке графа» … «построитель переносит их в таблицу «адрес → имя» тем же путём, каким несёт разделители полей» | **Противоречит** норме (`CORE.md:145`: таблица — только имена) и слову автора «в графе как есть» (не в документах). Не отменено |
| 2 | `lmx-dev/redesign/haiku/parser-port/REPRESENTATION.md:107–108` (§3.8) | то же решение; «CONFLICT (C3)» | Мой отчёт по проекту; фиксирует конфликт с нормой |
| 3 | `design/stage-2-parser/PORT.md:67` | «о таблице комментариев … этим отменены» | **Отменено** поправкой автора |
| 4 | `steps/defects.md:675–676` (D-99) | «запись комментариев в P0 и перенос её в записи об источнике при ячейках графа. D-99 открыт.» | **Не отменено**: записи, не Structure |
| 5 | `design/stage-2-parser/PORT.md:74` | «Комментарий — Structure с LMX-именем «%голова»» | Новое решение (поправка автора), в документах ещё не записано |
| 6 | `lmx-dev/redesign/haiku/parser-port/GRAPH.md:79, 104` | корневая таблица `comments` прежнего документа P0: «root tables `names`, `slot_names`, `declarations`, `native`, `comments`, …»; «`comment` returns `roots\comments` by lookup» | Текущая раскладка прежнего кода, вне графа |
| 7 | `docs/spec/L1_spec_en.md:141` | «The name table and comments serve text output of the current graph, not execution.» | Место хранения не названо (неясно) |

Дополнительно, не относится к пункту 2 напрямую: `design/astra/from_fable_to_astra_about_kernel_redesign.md:135` (Fable, не автор) — «`Tables\association\lookup(arena 16U key)`, где 16 — native, 18 — комментарии» (вид ключа в таблице арены); `LMX_blog/q/coder-self-answers-20261205.md:554` (ответ кодера, не автор) — «Комментарии нынешних заголовков переезжают в единицу-реестр комментариями L2 при таблицах».

Имена внутри графа: `html/LMX_grammar.en.md:130` («The head is stored separately from the body fields.») — это голова Frame в P0; см. раздел 6.

## 8. Места, противоречащие пунктам 1–3 (пункт 6)

| № | Место | Что сказано | Против пункта | Статус |
| --- | --- | --- | --- | --- |
| 1 | `html/LMX_grammar.en.md:40` | «A fence of 3–80 dashes explicitly sets a structural boundary.» | 3 (`---` не «граница») | Не отменено |
| 2 | `html/LMX_grammar.en.md:1004` | «This representation can be used to reconstruct the source form.» | 3 (форма с форматированием не восстанавливается) | Нужно решение, что такое «source form» |
| 3 | `html/LMX_grammar.en.md:1016` | «In both cases, the graph can reconstruct the entire written form.» | 3 | Не отменено |
| 4 | `html/LMX_grammar.en.md:1439`, `:1462`, `:1498` | «A Frame separately retains its head, body and the boundary at which the body ended. `FrameBoundary` identifies that boundary: a semicolon, a matching bracket, a level decrease, a marker, a blank line or the end of input.» | 3 (граница как сохранённая часть разбора) | Не отменено |
| 5 | `html/LMX_semantics.en.md:2542` | «Mix marks are placed at their defined source anchors.»; «Blank lines appear only at intended complete document-root boundaries.» | 3 (пустые строки как границы печати), 5 (якоря) | Не отменено |
| 6 | `html/LMX_semantics.en.md:2760` и `docs/spec/LMX_semantics.en.md:2971` | «attaches marks» против «anchors Mix marks» | 5 (две версии одного абзаца) | Не сверено |
| 7 | `LMX_blog/2026-11-29-lexical-name-visibility.md:25` | «P0 накладывает разметку `{#MIX}` по якорям при наличии меток.» | 5 | Решение `PORT.md:96` отменяет якоря |
| 8 | `docs/spec/LMX_grammar.en.md:806` | «## 19. Braces and Mix anchoring» | 5 | Не отменено |
| 9 | `docs/spec/LMX_grammar.ru.md:307` против `html/LMX_grammar.en.md:540` | «P0 сохраняет неактивный заполнитель, а не обычное поддерево тела» против «while retaining them in the graph» | 2 (внутри нормы) | Нужно решение |
| 10 | `design/text-cycle/DESIGN-TEXT-CYCLE.md:58, 60` | «Стандартное форматирование: отступ четыре пробела на уровень» и далее «Остальное печатается как написано:» | 3 (печать «как написано» отменена `PORT.md:67`) | **Противоречит**; не отменено в дизайне |
| 11 | `design/text-cycle/DESIGN-TEXT-CYCLE.md:50–54` | комментарии в таблице «адрес → имя» | 2, (а), (в) | См. раздел 7, №1 |
| 12 | `design/text-cycle/DESIGN-TEXT-CYCLE.md:29–31` | «Печатники теряют … границы `---`» | 3 (как о границе) | Формулировка |
| 13 | `design/text-cycle/DESIGN-TEXT-CYCLE.md:18, 74` | метки `{#MIX}` пропускаются; «метки Mix не входят» в равенство | 5 (объём, не норма; `REPRESENTATION.md:115`) | Выбор дизайна |
| 14 | `design/stage-2-parser/PORT.md:86` и `:113` | «по грамматике 2.6.4 она равна границе `---` на уровне 0»; «граница `---`» | 3 (формулировка) | Не отменено (проект Opus) |
| 15 | `lmx-dev/redesign/haiku/parser-port/REPRESENTATION.md:60, 63, 66` | «is an explicit structural boundary»; «A fence keeps its structural action»; «compares "separator marks" in its dump» | 3 (метки разделителей в графе) | C4 (`:157`) |
| 16 | `lmx-dev/redesign/haiku/parser-port/REPRESENTATION.md:123` | `A[*]B`, `A [*] B` и `A [ * ] B` — одна запись | 1 (ответ автора: `[` и `[*` — разные головы) | C1 (`:123`) |
| 17 | `steps/defects.md:675–676` | записи комментариев «при ячейках графа» | 2 (`%head` — Structure) | D-99 открыт |
| 18 | `docs/spec/LMX_grammar.en.md:984` | «Mix flags» | 5 (флаг против места-якоря) | Нужен ответ по пункту 5 |
| 19 | `docs/spec/CORE.md:146` | «It keeps every Frame and group as written» | 3 (слово «as written» можно понять как сохранение форматирования) | Формулировка, низкий приоритет |
| 20 | `LMX_blog/2026-11-30-data-and-assignment.md:97` | «ВСЕ вообще имена и числа уходят в таблицу address->name» | (а) в части чисел | Заменено `PORT.md:88–91` |

**Проверка сообщения Opus.** Он пишет, что в `PORT.md` сказано «`---` is kept in the graph and comments go to a table». В рабочей копии `design/stage-2-parser/PORT.md` такой фразы я не нашёл: строка `:67` отменяет и то и другое, а `---` в `:86` и `:113` назван «границей». Если в другой редакции фраза есть, укажите редакцию (возможно, незакоммиченная правка). Проверка рабочей копии: раздел 10.

## 9. Не найдено

- Причина «для скорости» и «не сравнивать посимвольно» — в документах нет (раздел 6).
- `%head` / `%голова` как имя — в документах нет; есть только `PORT.md:63, 74`.
- Имя комментария без головы — в документах нет.
- «Комментарии хранятся в графе "как есть"» — в документах нет; есть «сохраняются в графе» (`html:533`, `docs/spec/LMX_grammar.ru.md:309`).
- Заголовок «7.2 PREFIX, GROUP, INDEX» — нет; слова только в EBNF.
- Пометка или флаг вида квадратной области — нет (раздел 1.3).
- Форма записи пропущенной позиции и отсутствующего поля среза в графе — нормативом не задана (`REPRESENTATION.md:57, 121`).
- Форма записи метки Mix — нормативом не задана (`REPRESENTATION.md:114`).

## 10. Метод и ограничения

- Поиск: ripgrep по `html/`, `docs/spec/`, `design/`, `LMX_blog/` (вкл. `q/`), `steps/`, `lmx-dev/redesign/`, `work_plan.md`. Шаблоны: `toLmx`; `BRACKET_SUBPARSER|TENSOR_EXPRESSIONS|PREFIX, GROUP, INDEX`; `Mix[^\n]{0,40}(mark|метк)`; `(?i)comment|%[A-Za-z]|disabled|\bhead\b`; `комментар|%[A-Za-zА-Яа-я]|отключ|как есть|голов`; `(?i)name(s)? (is )?(not )?stored|table of names|…|адрес[а-я]* ?(→|->) ?имя`; `(?i)comment.{0,60}(table|outside)|…`; `%head|"%[a-zA-Z]|…`; `форматир|formatting|…|красив|beautiful|запятые|commas`; `(?i)(square|bracket|\[).{0,80}(kind|flag|tag|mark|role)…`; `head \`\[|\`\[\*|\[op|a:b:c|…`; `^#{1,4} ` по `docs/spec/LMX_grammar.en.md`.
- Глоб по всему `html/**` и `docs/**` прерывался по времени; совпадения в `docs/core_catalog/bindings/help/` (C-библиотеки) исключены как не относящиеся к языку.
- Список не претендует на полноту: он покрывает места, найденные перечисленными шаблонами.
- Проверка рабочей копии: `design/stage-2-parser/PORT.md` и другие цитаты — из рабочей копии на момент поиска; возможны незакоммиченные правки других агентов.
- Слова автора из `LMX_blog/` — архивные записи; сообщения Opus — не документы; оба источника в отчёте различены.
