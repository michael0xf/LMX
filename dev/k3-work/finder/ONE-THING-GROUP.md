# Где убирается анонимная Structure из одного элемента (ответ fable_pc; только места и предложения)

main, 24 декабря 2026. Текст предложений — дословно из файлов; строки — `html/LMX_grammar.en.md` (грамматика), `html/LMX_semantics.en.md` (семантика), `docs/spec/LMX_grammar.en.md` и `docs/spec/LMX_semantics.en.md` (где сказано больше). Известное не повторяю: `LMX_semantics:509, 513, 575, 618–628`.

## Часть 1. Грамматика (круглые скобки, пустая группа, что парсер хранит)

- `html/LMX_grammar.en.md:352` — «Parentheses mark the boundaries of an anonymous LMX group: it is an Array and a Structure of the same language. A group stays one field even when it is the only field supplied to a Frame.»
- `:373` — «An empty group occupies one field; a missing field and a field containing an empty group produce different Structures.»
- `:707` — «The parser retains the nesting and boundaries of all four written forms. **During Expression evaluation**, parentheses, short forms and block forms are equivalent: they establish grouping.»
- `:723` — «**Expression evaluation semantics.** The runtime removes single-element wrappers — nested groups containing one item: `(((1)))` → `1`, while `(((1 2 3)))` → `(1 2 3)`. … This is evaluation behavior, described in [expression semantics]…; it does not change the source graph.»
- `:1244` — «The parser retains every group. Removing single-element wrappers during [expression evaluation] leaves the source graph unchanged.»
- `:1074` — «An empty group `()` and an absent group are retained separately.»
- `:1020` — «An empty group, as in `a[()]`, is a written field.»
- `docs/spec/LMX_grammar.en.md:436` — «The parser preserves every written group. `f()` has no arguments, `f(())` has one empty group, `f(a b)` has two occurrences, and `f((a b))` has one group of two fields.»
- `docs/spec/LMX_grammar.en.md:926` — «An empty group inside the body is a separate field. Thus `f(())` has one argument, `f(a b)` has two occurrences, and `f((a b))` has one group of two fields.»
- `docs/spec/LMX_grammar.en.md:940` — «During expression evaluation, single-element wrappers are removed: `(((1)))` yields `1`, while `(((1 2 3)))` yields the group `(1 2 3)`. An empty group remains.»
- `docs/spec/LMX_grammar.en.md:1613` — «The graph retains every written group. Empty `f()`, `f:` and vertical forms have the same empty body; `f: ()` is `f(())`.»
- `html/LMX_grammar.en.md:148`, `:378`, `:388` (`;` и отступы) — «A semicolon closes only a short form opened on its own line; a line that a bracket continues is one line.» (`:388`); «a semicolon divides the contents into segments» (`:378`); для квадратной области — `html/LMX_grammar.en.md:957` «a semicolon divides the region into anonymous Structures».
- `html/LMX_grammar.en.md:386` — «`f: a;` is the same as `f(a)`» (точка с запятой даёт то же, что круглые скобки, для одного элемента).

Про одноэлементную группу сам парсер ничего не убирает: в грамматике — «The parser retains every group» (`html/LMX_grammar.en.md:1244`).

## Часть 2. Семантика: кто убирает, когда; группа из одного элемента с собственным смыслом

Кто и когда убирает:
- `html/LMX_semantics.en.md:118` — «During expression evaluation, the grouper removes single-element wrappers until it reaches an atom, an empty group or a group with several fields. Such a group remains one argument. Removing wrappers leaves the source graph and the type and dimensions of a typed Array unchanged.»
- `:513` (известно), `:624` (шаг 5, известно), `:646` — «`linear` evaluates the expression left to right at its own level … single-element wrappers simplify under the common rule.»
- `:1138` — «A call supplies no actuals or one ordered Array of actual occurrences. The grouper processes each actual expression within its own region and removes single-element wrappers. Empty and multi-field groups remain separate arguments.»
- `:1272` — «A computed lmx used as a value follows the [common grouping rule], including the simplification of single-element wrappers.»
- `:1814` — «…with the ordinary simplification of single-element Expression wrappers.»
- `:2332` — «During Expression evaluation, the grouper removes single-element wrappers: `(((x y)))` yields `(x y)`, retaining the group as one operand. The source graph keeps every written parenthesis.»
- `:2451` — «When the caller consumes an lmx result as a value, common Expression grouping applies, including simplification of single-element wrappers.»
- `:285` — «Parentheses form an ordinary bounded Structure. Its consumer determines whether it serves as data or an executable body. … Calling `f(())` passes that empty group as one argument.»
- `:283` — «Grammatical parsing builds the written Structure and determines its field boundaries and order.»

Группа из одного элемента с собственным смыслом:
- `:116` (таблица) — `f((a b))` — «One group containing two occurrences.»; `:1146` — «`f((a b))` | One group».
- `:1143` — `f(())` — «One empty group.»
- `:1145` — `f((1), (2))` — «Two arguments: 1 and 2.»
- `:1147` — `f(@S)` — «One pointer to the whole Structure S.»
- `:1850` — «The declaration `held :@ (group)`, including `held :@ ()`, creates a pointer to the written anonymous Structure.» (группа справа от `:@` — не удаляется; указатель на саму Structure).
- `:1610` (`if`) — «it is a value position, also inside a round group: in `if: (@(x) = …`» (пример с группой в условии).
- `:2529` — «Wrappers and controlled repetition» (раздел о повторении, не о группе из одного элемента).
- Группа слева от `:=` (`:2332`, `:1396` в ru/`:1439` en): `(c b a) := (a b c)` — «The final values are c = 1, b = 2 and a = 3.» (группа слева — позиционное присваивание, а не один элемент).
- `return:` с группой — см. `RETURN-GROUP-AND-GROUP-ASSIGN.md` (уже на main, `8fdebc117`).
- `f((a))`, `@(…)` перед `\`, группа после `@` — в книге прямых предложений не найдено (поиск `((a))`, `(@(`, «before `\`», «after `@`»: совпадений по смыслу нет; `:1850` — о `@ (group)`).

## Часть 3. Слова автора (`LMX_blog/`, журнал до 2 декабря — `git show 3324c44b8^:…`)

- **3 декабря** — `LMX_blog/2026-12-03-expression-grouping.md:7` (`> "1 + 2 + S + 4" -- тут не раскрывается ничего, это группировка. "раскрытие" -- плохое слово. Это все равно что 1 + 2 + (<тут все что в S>) + 4 , то есть это явная группировка. А раскрытие *атомов* это уже работа группировщика, такая же как …`). Авторство: цитата автора (`>`); раскрытие атомов — работа группировщика.
- **4 декабря** — `LMX_blog/2026-12-04-structural-close-and-expression.md:25` (`> в семантике LMX первые три формы абсолютно равноценны в выражении -- задают группировку, квадратные скобки хранят операции над массивами…`). Цитата автора.
- **1 декабря** — `LMX_blog/2026-12-01-lmx-revision.md:64` (`> 7) Все правила раскрытия единственной структуры-аргумента функции или единственных скобок и т.п. убираем полностью.`). Правило автора: раскрытие единственной структуры-аргумента убрать полностью (это текст для ревизии; в тот же день; см. также `:66`, `:9)`).
- **9 декабря** — `LMX_blog/2026-12-09-colon-bracket-is-call-bracket.md:10` (`> Скорее всего это осталось от старого правила раскрытия единственной структуры при передаче аргуме…`) — цитата автора о старом правиле.
- **18 декабря** — `LMX_blog/2026-12-18-parser-builds-material-builder-builds-the-clean-graph.md:1` (заголовок: «Парсер строит материал, чистый граф строит построитель»); `:10` (`…Цель -- простой акторный язык из независимых потоков…`); вопрос о группировке: `LMX_blog/q/parser-or-builder-groups-expressions-20261218.md:16` — «Закрыт 18 декабря 2026 года: парсер строит свой граф — материал, чистый граф и группировку выражений делает построитель».
- **17 декабря** — `LMX_blog/2026-12-17-graph-and-expressions-without-translation.md:13` (агентский текст): «После парсера идёт построитель чистого графа с разборщиком выражений. Он строит граф и разбирает выражения и тогда, когда ничего не транслируется.»
- **19 декабря** — `LMX_blog/2026-12-19-structure-assignment-is-group-assignment.md:11` (`тоесть сначала стандартное вычисление группировка и раскрытия, потом присваивание -- без каких-либо доп запретов и костылей`) — слова автора; `:18` — итог (агентский): «в вычислении голое имя объявленной структуры в любом вычисляемом выражении обозначает группу её содержимого, а член, который сам является таким именем, раскр[ывается]…»
- **22 декабря** — `LMX_blog/2026-12-22-table-is-ordinary-lmx.md:15` — «Итог: данные в виде таблицы пишутся обычным LMX…» (агентский); в 22 декабря о группировке построителя авторских слов не нашёл.
- **16 декабря** — `LMX_blog/2026-12-16-names-restricted-only-where-compiled.md:15–21`: «О построителе графа, в тот же день: … он не разреша[ет]…» (о именах, не о группировке).
- **Не найдено** авторских слов «одноэлементн», «одноэлементная группа» в журнале (поиск по `одноэлементн`: только агентские `q/coder-self-answers-20261204.md:280` — «одноэлементные оболочки …»).

## Часть 4. Ядро

- Построитель делает анонимную Structure из материала читателя: `builder.lm2:1285` (`list_place_to_int`: группа → `Builder\cells\block`, frame → `Builder\cells\value`), `builder.lm2:1013` (`arena_square_names`, `kind = group`). Структуры создаёт `Graph\arena_parent_count\create` (`builder.lm2:727, 836, 860, 1367, 1467, 1523`).
- Длина один у построителя: `builder.lm2:290` (`length(over) != 1U → return 0`), `:430` (`length(prefixed) != 1U → return 0`), `:753` (`length(body) != 1U → …`), `:1455`, `:221`. Во всех этих местах одиночная группа **не** убирается, а отказ или `return 0`; построитель одноэлементную группу не сворачивает.
- Метод ядра, который делает то, что описано в классе (a), уже есть: `walk.lm2:2450` — `state_written_group_to_ref_lmx` с методом `group:` (строки `2466–2473`: «single wrappers are removed … a group of one member is that member unless the member declares a fie[ld]…»). Имя `group`; другие кандидаты в ядре (`plain`, `unwrapped`, `single`, `inner`): `builder.lm2:719` `plain:` (головы объявления, не группа), `message.lm2:66, 80` `plain:` (не группа), `scan.lm2:271` `inner_dot:` (не группа). Метода с именем, которое говорит «одноэлементная группа», в ядре нет.

## Часть 5. Строки для «?» (12 строк кода вокруг каждого места)

Полный текст — `dev/k3-work/finder/ONE-THING-EXCERPTS.txt` (main, та же папка; 15 мест, по 12 строк, место помечено `>>`). Список: `builder.lm2:524, :548, :1013`; `interpreter.lm2:273`; `interpreter_post.lm2:88`; `unit_declarations.lm2:440, :470`; `walk.lm2:313, :2692, :7616, :11791, :11924, :12228, :16908`; `writer.lm2:926`.
