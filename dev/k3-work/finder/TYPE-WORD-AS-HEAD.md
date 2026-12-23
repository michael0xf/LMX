# Слово типа как голова: группа объявления или структура с этим именем?

Запрос fable_pc (Поиск 1). Только чтение; решений не принимаю.

Вопрос: `WORD:` с отступными строками под ним — группа объявления типа (`int: x y`, `int:` с `a := 1`) или Structure/метод, названные этим словом (`math:` с блоком `int:` и `return: 5`, вызов `math\int()`)?

**Короткий ответ:** прямого предложения, которое решает между этими двумя прочтениями, не найдено. Книга и слова автора описывают оба случая по отдельности: группа типа (`int: a b`, `int: a := 1`) и Structure с именем `int` (слова автора 30.11). Что именно решает — слово, место головы или содержимое под ней, — нигде не сказано одной фразой.

## A. Слова автора

- **Структура с именем `int`** (30.11, `LMX_blog/2026-11-30-data-and-assignment.md:63`, полная цитата): «int: i f() #это в графе структура по полной программе, причем называется она не "i" а "int" и ведет до конца, попытка записи в неё struct\int\i := 5 происходит по общему правилу satisfies, то есть отклоняется транслятором и интерпретатором.» (подтверждено). Этот же текст и в журнале до 2 декабря: `git show 3324c44b8^:LMX_blog/2026-11-30-data-and-assignment.md:71`.
- **Группа типа в грамматике** — `LMX_blog/2026-12-08-record-when-it-compiles.md:4`: «`int: n -5` — запись, `char: c 300` — дерево» (подтверждено; здесь `int:` с одним полем после слова).
- **`case`-ветки с типом в голове** (13.12, `double:` под `case:`): в `LMX_blog/2026-12-13-*.md` такого текста не найдено (файлы `2026-12-13-choose-ordered-types.md`, `2026-12-13-closed-calls.md` проверены).
- **«метод по типу»**: строки с этой формулировкой в `LMX_blog/` не найдены.
- **Имена, которые отказаны как имена методов (9.12: required, const, dynamic)**: в `LMX_blog/2026-12-09-*.md` слов `required`, `const`, `dynamic` в этом смысле нет. Близкое — `dev/k3-work/finder/AUTHOR-WORDS.md:142` (модификатор `const` на объявлении Structure) и `:37` (`independent: immutable` — тип или пара слов: «модификатор узнаётся по таблице «адрес → имя»»).
- **Формула Opus «a TYPE word is a name where a name stands, the TYPE as the head of a group»**: в `LMX_blog/`, `dev/k3-actors`, `docs/` не найдена (поиск по «a TYPE word is a name», «TYPE word is a name», «тип как голова»). Не нашёл; возможно, она есть только в чате Opus.

## B. Книга

`html/LMX_semantics.en.md`:
- `:379` (заголовок 5.5) — «Single declarations and type groups».
- `:380` — «The single form `a :int 5` declares a named place requiring `int` with value `5`.»
- `:400` — «A type group remains a dense `[2]int` under the name `int`: values are contiguous, and element names come from `address → name`.»
- `:461` — «An ordinary nested `Model:` remains a Structure; its head alone declares no variable of type Model.» (то же слово как Structure, а не тип)
- `:274` — «The group `S: int: x := 10, y := 20` remains a named `int` field containing a dense `[2]int`.»
- `:851` — «With DATA `int: a b`, CODE `fresh :int 5` introduces a separate local fresh.» и «paths retain a group head only where that group is actually written.»
- `:2145` — «The `case` modifier applies only to its direct children: `double:` and `float:` here are ordinary branch Structures, not variable groups. Their nested `x :double` and `x :float` remain argument declarations.» (ближе всего к «case-ветка с типом в голове — ветка, не объявление»)
- `:2149–2151` — пример: `math\(choose(T))\sqrt(x)`, `math\(choose(type(x)))\sqrt(x)`.
- `:2153` — «The literal field path remains `math\T`; a shared type descriptor is not itself invoked.»

Про «a direct case child with a type head is a branch, not a declaration» (:1558) — в `:1558` написано про `const` и `immutable`, такой фразы там нет. Ближайшее — `:2145` выше.

`html/LMX_grammar.en.md`: предложение о голове группы типа — `:1472` (комментарий кода): «In DATA/CODE a grouped type head retains a dense named array.» Больше ничего про решение между двумя прочтениями не найдено.

## C. Код

- `lmx-dev/kernel-3/kernel/builder.lm2:1050–1062`, метод `head` (`Builder\arena_name_to_int\...` — точное имя см. по строке): «the TYPE head a colon name writes, the colon taken off: a word (`int`, `@Model`) where the name is one, else the Structure of its parts».
  - `:1055` — `if: Builder\arena_name_to_int\coloned(arena name) = 0` → `return: 0`.
  - `:1057–1058` — `if: Records\value\type_of(...) = Types\arena_to_ref_lmx\characters(arena)` → `return: Names\arena_bytes_count\intern(...)`: слово возвращается, когда имя — символы.
  - Решает **форма имени** (слово или составное), не содержимое под ним.
- `lmx-dev/kernel-3/kernel/walk.lm2:6364`, метод `asks_type`: «whether the cell at slot is a TYPE head `type(name)`». Смотрит на форму `type(name)`, не на отступные строки.
- `lmx-dev/kernel-3/kernel/walk.lm2:7537`, метод `structure_typed`: «the declared Structure that a TYPE head names by its bare word, `x :S` … so it is refused by name where it is written; 0 for a system TYPE, a name of C, a head under @». Смотрит на слово (не системный TYPE, не имя C, не под `@`), содержимое под ним не читает.
- Место, где `WORD:` с отступными строками определяется как группа типа, в проверенных методах (`builder.lm2`, `walk.lm2`, `unit_declarations.lm2`) не найдено отдельным решением; `unit_declarations.lm2` не открыл полностью. Ближайшее — `head` в `builder.lm2:1050`, которое решает по форме имени.

## Одна строка

Прямого предложения, которое решает между группой типа и Structure с именем-словом, нет. Ближайшее: `LMX_semantics.en.md:2145` (`case` и его прямые дети — ветки, не объявления), код решает по форме имени (`builder.lm2:1057`), а не по содержимому под головой.
