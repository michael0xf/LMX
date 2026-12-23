# Поиск имени типа в объявлении: слова автора, книга, код

Запрос fable_pc. Только чтение. Решения не принимаю; факты с путями и строками.

Вопрос: ищется ли имя, принесённое `import:` на более близком уровне, раньше Structure того же имени в корне?

**Короткий ответ: нет.** Ни слова автора, ни книга не говорят о приоритете `import:` над корнем. Книга говорит только, что вложенное объявление затеняет внешнее (`LMX_semantics.en.md:3635`). Код читает `import:` в ближнем уровне при скане этого уровня (`walk.lm2:7401-7410`), а при подъёме по уровням корень модуля не читается (`walk.lm2:250-253`, комментарий самого кода).

---

## A. Слова автора

Индексы: `dev/k3-work/finder/AUTHOR-WORDS.md` (строки 65, 76, 125, 136, 236), `dev/k3-work/mac-finder/AUTHOR-WORDS.md` (раздел 4, строки 56–57). Прочитаны по источникам.

| Дата | Файл:строка | Слова автора (дословно) | Что относится к поиску |
|---|---|---|---|
| 29.11 | `LMX_blog/2026-11-29-lexical-name-visibility.md:9` | «чистый граф позволяет непосредственные ссылки-атомы только по лексическому дереву назад и вверх.» | ссылка-атом ищет назад и вверх по лексическому дереву |
| 29.11 | `…-lexical-name-visibility.md:13` | «То есть ты понял что "выбрать себя" это не пропуск наружу а просто вариант. Можно выбрать какой угодно лексический предок и так же пройтись по дереву веред» | база явного пути — любой лексический предок |
| 06.12 | `LMX_blog/2026-12-06-no-locks-in-arenas.md:53` | «Зачем вам его искать с конца?» (о `parent` объявления) | не искать «с конца» по `parent` |
| 06.12 | `…-no-locks-in-arenas.md:57` | «Положите 0 самому independent , ok, но не ищите с конца!!! Транслятору и интерпретаиору это не нужно!!!» | то же |
| 06.12 | `…-no-locks-in-arenas.md:61` | «конца ничего не ищут. Ни подъёмом по parent, ни по parent = 0. … обходчик знает слова из истории своего обхода» | то же; автор добавил «Ищите как хотите» |
| 02.12 | `LMX_blog/2026-12-02-structures-are-data.md:52` | «То есть отсылка назад и вверх (область видимости) и логика переходов по узлам "\" это грамматика, но в грамматике не запрещены неизвестные атомы» | область видимости — отсылка назад и вверх |
| 23.11 | `LMX_blog/2026-11-23.md:146` | «поэтому когда кто-то заходит в "R0" у него нет никакого parent» | `parent` = 0 не только у R0 |
| 05.12 | `LMX_blog/2026-12-05-required-explicit-actual.md:7` | «там обновляется кадр просто поэтому неинициализированные переменные могут оказаться лексически связанными в кадре» | кадр связывает лексически |
| 16.12 | `LMX_blog/2026-12-16-elementary-structures-one-pass-reader.md:14` | «элементарный однопроходных парсер с видимостью назад и вверх» | требование автора к парсеру |

**`import:` в словах автора: не найдено.** Поиск по `import`, `include`, `layout`, `namespace`, `видим`, `scope`, `область видимости` по `LMX_blog/` и `LMX_blog/q/`: слов о приоритете `import:` нет. Слова о `include` и точке (`LMX_blog/2026-12-16-dot-only-without-include.md`) касаются записи пакета, не поиска имени по уровням.

**Журнал до 2 декабря** (`git show 3324c44b8^:LMX_blog/...`): по этим словам новых записей нет. Есть `q/fable-self-answers-20261110.md:3172`: «уровням от выбранного вхождения вверх» — относится к вызову L2, не к приоритету `import:`.

---

## B. Книга

`html/LMX_semantics.en.md`:

- `:242` — «When executed, `independent` cuts the constructed value’s outer lexical link.»
- `:847` — «A declaration introduces a name; a use does not. DATA declarations become visible in order at their lexical level.»
- `:849` — «A nested declaration can shadow an outer one.»
- `:856` — «A direct reference atom can resolve backward and upward through the visible lexical tree, including self and ancestors.»
- `:856` (та же строка) — «An unresolved word does not retroactively become a reference because a matching declaration later appears.»
- `:867` — «A free name may select an already reached place in an active lexical DATA or CODE owner.»
- `:357` — «For instance, `import(@A @B)` reads constant declarations at the root of `A` and then of `B`, including those under modifiers.»
- `:359` — «When a name repeats, select the occurrence explicitly.» и «A reference to an ambiguous name requires an occurrence prefix.»
- `:2123` — «In CODE, once another declaration appears at the same level, selecting that name requires `(i)`. A nested declaration retains its ordinary lexical scope.»
- `:2184` — «A leading `\` selects the lexical scope above the running method: `\field`.»
- `:2186` — «a name not declared there may refer to a lexically bound place in an outer frame.»
- `:2190` — «Ordinary `parent(S)` reads S's structural parent. It is not a path pseudo-field and does not replace the lexical root `\`.»
- `:3635` — «A lexical level may contain same-name declarations. An ambiguous reference uses `(i)name`. … An inner declaration creates an own place and shadows the outer one.»
- `:3631` — заголовок раздела «Declaration scope»; `:3472` — «Free names follow lexical links at any depth».
- `:2798`, `:2823` — примеры `import: @Library` и `import: @Library @Other` в тексте книги без правила приоритета.

`html/LMX_grammar.en.md`:

- `:1087` — «Import a package with `import: math.*`.»
- `:1091` — «The known-package inventory does not restrict lexical parsing; name resolution determines whether the name exists.»
- `:1093` — «`include` inserts the named file into the current source.»

Слова `layout` в смысле поиска имени книга не даёт; `layout` в книге — раскладка значения (`:2409`) и пакет `sys.c\layout` (`LMX_semantics.en.md:3766`).

**Ответ на вопрос по книге: нет предложения** о том, что имя из `import:` ближе стоит раньше корневой Structure. Ближайшее — `:3635` (вложенное объявление затеняет внешнее), но `import:` там не назван.

---

## C. Код (только факты)

**(1) `builder.lm2`, шаг `owed`** (`arena_structure_at_to_int\owed`, строка 108).
- `builder.lm2:106` — комментарий: «a declaration `name :@Model 0` whose Model is a Structure of this graph, found by the lexical levels of the declaration, becomes the record `{@Model 0}`».
- `builder.lm2:127-128` — `level :@KernelLmx structure`; `while: level != 0 && target = 0`.
- `builder.lm2:129` — скан `held :@@ (cast: (@@) level\storage)`: сравнивает `Names\arena_slot\lookup(arena held + seen) = word` и тип `structure`.
- `builder.lm2:137` — `if: matches > 1U` → `return: 0` (неоднозначно, отказ).
- `builder.lm2:139` — `level := level\parent`.
- **Уровни**: лексические родители от Structure, которой принадлежит объявление, до `parent = 0`. **Cell `import:` не читает**: в блоке нет `import_cells`, ни вызова `import_here`/`import_cell`.

**(2) `walk.lm2`, разрешение имени при скане уровня.**
- `walk.lm2:7375-7387` — `import_left :size_t index\import_count`, `from_import := index\import_cells[import_left - 1U]`: индекс уровня содержит и ячейки `import`.
- `walk.lm2:7401-7402` — `first := Walk\state_holder_at_to_int\cell(state holder name position)`; `if: first = 0 && Walk\state_holder_import_to_int\import_here(...)`: `import` читается, только если в этой позиции нет ячейки с именем.
- `walk.lm2:7405-7412` — `if: first = 0 && imports != 0` → перебор всех `import` уровня; два разных Structure одного имени — неоднозначность (комментарий: «A reference to an ambiguous name requires an occurrence prefix», `:359`).
- `walk.lm2:245-253` — подъём по уровням: «the climb of a name does not read the cells of the root (it found nothing there in 300 200 searches of the whole tree, and it was 87 per cent of the cells read)».
- Ответ на вопрос (2): TYPE-имя декларации разрешается тем же сканом уровней; `import:` читается при скане своего уровня.

**(3) Представление `import: @layout`.**
- `walk.lm2:11` — `import: @layout` в заголовке модуля.
- `walk.lm2:2803-2805` — при построении индекса: поле, у которого имя длины 6 и слово `import` (`Printer\arena_name_word\equals(arena named "import")`), заносится в `index\import_cells`.
- `walk.lm2:7493` — `import_cell` (до 7518): `import_label` имеет длину 6, `Printer\arena_place\field(arena slots + at) = Printer\field\frame`, слово `import`; значение — `imported :@KernelLmx (cast: (@KernelLmx) (slots + at)@)`, операнды в `imported\storage`.
- `walk.lm2:7518` — `import_here`: то же проверяет позиция в контейнере.
- Итог: `import: @layout` — это Frame-ячейка с именем `import` в слоте хранилища Structure модуля (тот же уровень, где стоит `import:`); её операнды — ссылки на Structure (`@layout`).
- `layout.lm2:675-676` — `os_cells :@size_t, import_cells :@size_t` и `os_count, import_count` — поля состояния индекса, не граф модуля.
- В самом `layout.lm2` `import` — строка 7 в каждом модуле ядра (`import: @layout`), например `arena.lm2:7`, `builder.lm2:10`.

---

## Одна строка для fable_pc

Нет: ни слова автора, ни книга не говорят, что имя из `import:` на ближнем уровне находится раньше Structure того же имени в корне (ближайшее: `LMX_semantics.en.md:3635` — вложенное объявление затеняет внешнее; код читает `import:` при скане своего уровня, `walk.lm2:7401-7410`, корень при подъёме не читает, `walk.lm2:250-253`).
