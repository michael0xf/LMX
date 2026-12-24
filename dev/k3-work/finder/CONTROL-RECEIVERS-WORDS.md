# Управляющие ресиверы: слова автора и то, как записано в книгах

Запрос: fable_pc. Авторская реплика из чата (сегодня): «управляющие ресиверы очевидно не ведут себя как пользовательские структуры, видимо это плохо записали».
Агент: finder. Только чтение. Основание: `main` на момент поиска (25c11e069 и позже). Журнал, удалённый 2 декабря, смотрен в `3324c44b8^`.

Пометки: **[автор, `>`]** — цитата в блочной кавычке `>` в файле; **[автор, в тексте «дословно»]** — файл сам называет фразу дословной, но она набрана в тексте агента; **[ответ автора, `text`]** — блок ```text, который файл называет ответом автора; **[сводка агента]** — пересказ агента без кавычек автора.

## 0. Точная фраза из чата

Точной фразы «управляющие ресиверы очевидно не ведут себя как пользовательские структуры» в `LMX_blog/`, в `LMX_blog/q/` и в удалённом журнале **нет**. Ближайшие по смыслу — части 1.1–1.3.

Поиск (шаблоны): `управляющ`, `ресивер`, `receiver`, `control`, `ведут себя`, `ведёт себя`, `не ведут`, `отличаются`, `пользовательск`, `обычн`, `именованн`, `аргумент`, `очевидно`, `плохо записал`, `видимо` — рядом с ресивер/управля/if/while/else/until; по `LMX_blog/**` и `git grep` в `3324c44b8^ -- LMX_blog`.

## 1. Слова автора

### 1.1 Фраза «ведут себя так же» (2026-12-09)

`LMX_blog/2026-12-09-no-g-subparser-receivers.md:5` — **[автор, `>`]**:
> Посмотрите старую терминологию: "ресиверы " выглядят как пользовательские структуры и ведут себя так же!! Транслятор просто передает аргументы !стандратным образом! во все эти "int if " и тд.

Там же, строка 7 **[автор, `>`]**: «Убирайте полностью весь этот подпарсер G».

### 1.2 Фраза «отличаются тем, что ... вызываются по своим правилам» (2026-12-09)

`LMX_blog/2026-12-09-no-g-subparser-receivers.md:13` — **[автор, в тексте «дословно»]** (файл: «И уточнение (дословно)»):
> точней сказать так: все эти библиотечные sys\ Clock\ ведут себя совершенно стандартно -- точно так же как польззовательские структуры. Ресиверы отличаются тем что прямо в кадре вызываются по своим правилам, а "sys\" тут уже не меняет никаких парвил

`:15` — **[автор, в тексте «дословно»]**:
> "по своим правилам" это не значит что у них аргументы по каким=то особым правилам а просто значит что "int" в роли data к примеру это не структура а объявление -- то есть эти правила "свои" это роли в трансляторе а не правила парсинга

### 1.3 Фраза «if и for просто получают аргументы» (2026-12-09)

`:17` — **[автор, в тексте «дословно»]**:
> c if пример плохой потому что опять наталкивает на особый разбор. if получает аргументы просто -- там как раз для транслятора нет никакой особой роли. Вот модификаторы транслятор обрабатывает по особомму так как ему нужно найти корень

`:19` — **[автор, в тексте «дословно»]**:
> то есть все особые роли _сводятся только к тому что ресивер в роли data выполняется_ -- на этом все особые роли ресиверов заканчиваются

> «"if" "for" -- просто получают аргументы, внешне ничем от пользовательских вызовов не отличаются».

### 1.4 `else` и `until` (2026-12-09 и 2026-12-07)

`2026-12-09-no-g-subparser-receivers.md:21` — **[автор, в тексте «дословно»]**:
> не было в языке правила что else чего-то берет, он всегда был просто аргументом, просто когда уточнили способ именования аргументов, то на основании старых форм "else:" агенты придумали правило из других языков. Не убирайте а сделайте "Одно общее правило присоединения предыдущего блока, по слову автора об `until`" но оно все равно не будет общим потому что "else" вызывает сам if типа как "throws" вызывает catch.

`:23` — **[автор, в тексте «дословно»]**:
> не меняйте текущее поведение (то есть оставляете что придумали агенты), это три семантических случая и да, это "исключения" ровно потому что это базовые семантические конструкции

`LMX_blog/2026-12-07-until-like-end.md:11–21` — **[автор, `>`]**, например `:16`: «until будет себя вести как end -- то есть в парсере не trailer но семантически никто не мешает прицепить к нему предыдущий блок».

### 1.5 Ответ автора на три противоречия (2026-12-24)

`LMX_blog/2026-12-24-round-group-opens-square-is-one-argument.md:35` — **[сводка агента]**: «Ответ автора на три противоречия, которые назвал fable_pc…»

`:38` — **[ответ автора, `text`]** (блок ```text, сразу после пометки «Ответ автора»):
> Противоречие 1: "Либо управляющие слова отличаются от обычного метода с входом-телом" -- да, ресиверы ядра у нас давно по факту отличаются. Те же модификаторы или к примеру "int: body := 5, var: =3" не ищет же именованные аргументы типа body, это придется признать.

`:39` — **[ответ автора, `text`]**:
> Надо прямо в html и в доках различить кастомный пример и реализацию в ядре если такая реализация ушла в ядро. Библиотечные методы в <package>.* надо оставить по общим правилам

`:45` — **[ответ автора, `text`]**: «Противоречие 2: убираем эту форму» (форма `callable[a b]`).

Фразу «ресиверы ядра у нас давно по факту отличаются» автор сказал сегодня (2026-12-24) в ответ на противоречие fable_pc. Это ближе всего к сегодняшней реплике из чата, но в файле она не совпадает слово в слово.

### 1.6 Журнал 2026-11-18 (удалён 2 декабря; `git show 3324c44b8^:LMX_blog/2026-11-18.md`)

Строки с `>` — авторские:
- `:67` **[автор, `>`]**: «последние три ведут себя одинаково и с парсером это не связано -- это только общий с ресиверами механизм передачи аргументов в роли code».
- `:92` **[автор, `>`]**: «когда ресиверы объявлений и модификаторы исполняются в data то аргументы у них тоже в роли code. форма ": merge" вне таких ресиверов но в data у нас исключение…»
- `:108` **[автор, `>`]**: «Спорный случай -- модификаторы с аргументами-структурами в data. Значит для модификаторов делаем другое правило…»
- `:174` **[автор, `>`]**: «все эти ресиверы принимают аргументы в роли code!!!»
- `:243` **[автор, `>`]** (раздел «15. Ресивер повторяет поведение `fn` и `sub`», строка 238): «мы считаем что ресивер повторяет поведение функций и процедур».

Противоположная сторона в той же книге: `:243` (ресивер повторяет `fn` и `sub`) и `:67` (общий механизм с ресиверами) — это то же, что «как пользовательские структуры».

### 1.7 Агентские пересказы (не цитаты)

- `LMX_blog/q/one-structure-in-arguments-cases-answered-20261118.md` (удалён 2 декабря, `3324c44b8^`), `:186` — **[сводка агента]**: «Решение о `call` и `fncall` (случай С2) автор пересмотрел: это ресиверы с аргументами как `code`…». Строка `:34` **[автор, `>`-цитата внутри]**: «когда ресиверы объявлений и модификаторы исполняются в data то аргументы у них тоже в роли code».
- `LMX_blog/2026-11-10.md` (удалён) `:24`: «Присвоения перечислением аргументов ресивера под эти правила, очевидно, не подпадают…» — **[сводка агента]**, слово «очевидно» агента, не автора.
- `LMX_blog/q/fable-self-answers-20261110.md` (удалён) — **[сводка агента]**, сотни строк о ресиверах; авторские цитаты в них отмечены «Автор:».

## 2. Книги

### 2.1 Записано как «свой контракт» / «не как обычный вызов»

- `html/LMX_semantics.en.md:1618` (§10.1 «Branches and loops»): «Range shorthands and other control families keep their own explicit contracts. An anonymous `until` body runs in the current activation. A named Structure with an `until` postcondition describes a callable whose body is that loop…»
- `html/LMX_semantics.en.md:1606`: «A control method decides which parts of its argument Structure to execute and when. In DATA, a written `if`, `for`, or similar form is a stored Structure.»
- `html/LMX_semantics.en.md:278` и `docs/spec/LMX_semantics.en.md:416`: «Modifiers and control forms retain their written nesting, so paths through `context:` or `if:` include those Structures.» (структура, не вызов)
- `docs/spec/LMX_semantics.en.md:2607` (§13 «Branches and loops»): «The condition of `if`, `while` and `until` is the first complete expression of their arguments; the rest is the body.» (аргументы, роль тела)
- `docs/spec/LMX_semantics.en.md:2611`: «`until` checks after the body…».
- `docs/spec/LMX_semantics.en.md:1896` (раздел «Kernel receivers and methods written in LMX», **агентская** запись, цитирует автора по-русски и переводит): «Drawn: the control forms (`if`, `while`, `for`, `each`), the modifiers and a group headed by a TYPE, `int: body := 5, var := 3`, take the lines under them as written and look for no named actual.» — это **противоположно** `html/LMX_semantics.en.md:577` (см. 2.2).
- `html/LMX_semantics.en.md:1610` (строка `if` таблицы): «The condition is the first complete expression of the arguments, as for `while` and `until`…»

### 2.2 Записано как «общее правило вызова» или «именованный контракт»

- `html/LMX_semantics.en.md:1618` (вторая фраза того же абзаца): «The same headed form in CODE calls its head and supplies actual arguments under the common call rules.» — здесь обычный вызов для `until`.
- `docs/spec/LMX_semantics.en.md:2613`: «Execution requires an ordinary [structural call](#call-receivers), such as `S()` or `S(args)`. Arguments follow the [common call rules]…» — для именованной Structure с `until`.
- `html/LMX_semantics.en.md:577` (§6.1.3 «Assignment within an actual expression», заголовок — строка 569): «`while(c := getchar() != EOF)` has a Boolean RHS and also encounters the method's named-argument contract; it is not the same expression.» — **ровно та фраза, которую сейчас правят**. Главная пара — `docs/spec/LMX_semantics.en.md:1203`: «`while(c := getchar() != EOF)` is not equivalent: that RHS computes a Boolean…» (без упоминания именованного контракта).
- `docs/spec/LMX_semantics.en.md:1197`, `:1334`, `:1876`: «A standalone argument-position `v := expression` is a named actual.» (общее правило для аргументов; `while` не назван).

### 2.3 Прочее, что касается ресиверов ядра

- `html/LMX_semantics.en.md:2690` — заголовок «15.2. Adapters and common call rules» (общий раздел).
- `html/LMX_semantics.en.md:3769`: «Positional actuals and explicit outer names map to receiving places by the common call rules.» (общее правило, без управляющих форм).
- `docs/spec/LMX_grammar.en.md:1332`: «Generic methods obtain the type argument automatically under the common call rules.» (не про управляющие формы).

## 3. `else` и `until` в книгах

Грамматика (`html/LMX_grammar.en.md`, в `docs/spec/LMX_grammar.en.md` — те же места со сдвигом):
- `:15` (`docs/spec/:49`): «Indentation also places `return`, `end` and `until`. For instance, `return` describes a method result in DATA and returns it in CODE.»
- `:17` (`docs/spec/:51`): «In this method-body fragment, `if`, `else` and the last `return` are siblings:» — пример с `if:`/`else:`.
- `:28` (`docs/spec/:62`): «After either branch, `return: 0` returns from the enclosing method. It is at the same level as `if` and `else`…»
- `:542`: «An ordinary item such as `else:` or…» (разделитель закрытия, без связи с предыдущим блоком в этой строке).
- `:591` (в `docs/spec/LMX_grammar.en.md` такой фразы поиск не нашёл): «A `return` written after a call, `if` or `else` at the same body level executes in the method containing them…»
- `:593` (`docs/spec/:916`): «`until: condition` also remains at its written level. When processing a loop, this field supplies its postcondition; see [control flow]…» (в spec: «`until: condition` is an ordinary form whose postcondition-loop meaning is supplied by its consuming semantic contract.»)
- `:1730` и `docs/spec/:2098`: «Written end/return/until remain ordinary fields at their source levels.»
- `docs/spec/LMX_grammar.en.md:683`: «Written return/end/until occurrences remain ordinary fields at their own source levels. Their semantic roles follow the c[ontract]…»

Семантика (`html/LMX_semantics.en.md`):
- `:1300`: «Follow indentation… The words `return`, `end` and `until` do not alter indentation.»
- `:1302`: «Here `if`, `else` and `return` are at the same level.»
- `:1611` (таблица §10.1): `else` | «Belongs to the immediately preceding sibling `if` and executes when its condition was false. An intervening statement breaks the pair.»
- `:1614` (та же таблица): `A body closed by until` | «Execute the body, then repeat while the postcondition is false. It executes at least once.»
- `:1613`: `while` | «Check before each iteration; the body may execute zero times.»
- `:1645`: «After `continue` … `for` runs its step, `each` requests the next element, and `while` and `until` test their conditions.»
- `:1618`: «An anonymous `until` body runs in the current activation.» (см. 2.1)

Спецификация (`docs/spec/LMX_semantics.en.md`):
- `:1847`: «The source parser builds nesting from indentation and explicit structural boundaries…»
- `:1849`: «In CODE, a return at the same body level as `if` and `else` is the next statement of the enclosing method.»
- `:2611`: «`until` checks after the body: the body runs at least once and repeats while the condition is false.»
- `:2613`: «An anonymous body with `until` runs the loop in the current activation.» (см. 2.2)

Авторские слова о `else` и `until` (см. 1.4): `2026-12-09` `:21` и `:23`; `2026-12-07` `:11–21` (про `until` и `end`).

Что говорит автор о `else` в одной фразе (1.4, `:21`): «else вызывает сам if типа как "throws" вызывает catch». Книга (`html/LMX_semantics.en.md:1611`) этого не записывает: там `else` «belongs to the immediately preceding sibling `if`». Это расхождение фиксирую, не оценивая.

## 4. Что не проверено

- Русские редакции книг (`html/*.ru.md`, `docs/spec/*.ru.md`) не просмотрены построчно; совпадение строк только по английским.
- Журнал `3324c44b8^` просмотрен по шаблонам, не целиком; авторские `>`-строки взяты по вхождениям шаблонов.
- Фраза из сегодняшнего чата в репозитории не найдена; возможно, будет записана позже.
