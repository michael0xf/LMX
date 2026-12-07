# Формы первой сборки: слова с закреплённым смыслом и определения форм

- Request ID: FABLE-HAIKU-FORMS-20261206-03 (от fable_pc). Только чтение; ничего не собиралось и не запускалось.
- Состояние документов: HEAD `main` = `119c1bad4` (полный `119c1bad4312c8ea4123a738e7bee7eafa4bf5f1`); тексты читались из git на этом коммите.
- Источники поиска: `html/LMX_grammar.en.md`, `html/LMX_semantics.en.md`, `html/LMX_semantics_guide.en.md`, `html/operators.en.md`, `docs/spec/kernel-implementation.en.md`, `docs/short/*.md`.
- Список форм (F2) взят из раздела 0.9 `docs/spec/L2_L3_CODING_INSTRUCTION.md`, на который ссылается запрос; сам раздел не использовался как источник определений.
- Цитата — предложение строки, в которой найдено слово, дословно; переносы строк не используются; «…» обозначает сокращение длинного предложения.
- Номер строки — строка в HEAD, где стоит цитата.
- Сервис lmx-dev `get_spec_rule` для этого отчёта не вызывался: все определения взяты из текста документов по поиску строк.

## F1. Слова с закреплённым смыслом

### Управляющие слова

- `if` — условие вычисляется один раз, тело выполняется при истине. `html/LMX_semantics.en.md:1472` (раздел: 10.1. Branches and loops): «| `if` | Evaluate the condition once; execute the body when true.»
- `else` — пара непосредственно предыдущего `if`. `html/LMX_semantics.en.md:1473` (раздел: 10.1. Branches and loops): «| `else` | Belongs to the immediately preceding sibling `if` and executes when its condition was false.»
- `match` — выбор ветви по шаблону. `html/LMX_semantics.en.md:1474` (раздел: 10.1. Branches and loops): «| `match` | Select a branch under the expressed pattern contract.»
- `while` — проверка перед каждым проходом. `html/LMX_semantics.en.md:1475` (раздел: 10.1. Branches and loops): «| `while` | Check before each iteration; the body may execute zero times.»
- `until` — тело, закрытое `until`: выполняется, затем повтор при ложном постусловии. `html/LMX_semantics.en.md:1476` (раздел: 10.1. Branches and loops): «| A body closed by `until` | Execute the body, then repeat while the postcondition is false.»
- `continue` — переход к следующему шагу цикла. `html/LMX_semantics.en.md:1486` (раздел: 10.1. Branches and loops): «| `continue` | Check the condition.»
- `redo` — повтор тела без проверки. `html/LMX_semantics.en.md:1487` (раздел: 10.1. Branches and loops): «| `redo` | Repeat the body without checking.»
- `break` — выход из цикла. `html/LMX_semantics.en.md:1488` (раздел: 10.1. Branches and loops): «| `break` | Exit.»
- `return` — результат активации, `return: value` в CODE. `html/LMX_semantics.en.md:1165` (раздел: 8.1. The result belongs to DATA's contract): «Each activation obtains its own result when `return: value` executes in CODE.»
- `yield` — выдача элемента итератора. `html/LMX_semantics.en.md:1482` (раздел: 10.1. Branches and loops): «An iterator produces an element with `yield` and completes through declared `throw: Stop`.»
- `throw` — объявленное завершение или отказ. `html/LMX_semantics.en.md:1482` (раздел: 10.1. Branches and loops): «An iterator produces an element with `yield` and completes through declared `throw: Stop`.»
- `catch` — имя, выбирающее обработчик отказа. `html/LMX_semantics.en.md:276` (раздел: 5.1. Form first, meaning second): «For example, the left side of `SumSignature :: description` names the new signature, while a name in `catch` selects the failure to handle.»
- `retry` — перезапуск ограниченной области. `html/LMX_semantics.en.md:1630` (раздел: 10.4. Restarting and suspending work): «Unlabelled `retry` restarts the nearest active such region; `retry: label` selects a named one.»
- `finally` — регистрация очистки области. `html/LMX_semantics.en.md:1516` (раздел: 10.2. Leaving a scope and running cleanup): «`finally` registers an action in the current scope.»
- `copy` — композиция: копия из одного явного источника. `html/LMX_semantics.en.md:2079` (раздел: 14.3. Composing Structures: `copy` and `merge`): «`copy` takes one structural source, `merge` at least two, and `import` at least one.»
- `merge` — композиция: глубокая копия из двух и более источников. `html/LMX_semantics.en.md:2079` (раздел: 14.3. Composing Structures: `copy` and `merge`): «`copy` takes one structural source, `merge` at least two, and `import` at least one.»
- `import` — композиция из явных источников. `html/LMX_semantics.en.md:2079` (раздел: 14.3. Composing Structures: `copy` and `merge`): «`copy` takes one structural source, `merge` at least two, and `import` at least one.»
- `test` — проверка содержимого поля и поведения метода при satisfies. `html/LMX_semantics.en.md:1217` (раздел: 9.1.1. Where requirements come from): «A specified `test` checks field contents and method behavior.»
- `nil` — явное отсутствие значения заданного типа. `html/LMX_semantics.en.md:365` (раздел: 5.5. Declaring a typed place): «`nil: int` explicitly denotes that absence; `nil` can be used where its type is known.»

### Модификаторы и роли получателей

- `const` — фиксирует связывание. `html/LMX_semantics.en.md:268` (раздел: 5. How a method gives a form meaning): «`const` fixes a binding, `immutable` protects a value, and `independent` cuts an outer lexical parent when constructing the value.»
- `immutable` — защищает значение. `html/LMX_semantics.en.md:268` (раздел: 5. How a method gives a form meaning): «`const` fixes a binding, `immutable` protects a value, and `independent` cuts an outer lexical parent when constructing the value.»
- `independent` — отрезает внешнего лексического родителя при построении значения. `html/LMX_semantics.en.md:268` (раздел: 5. How a method gives a form meaning): «`const` fixes a binding, `immutable` protects a value, and `independent` cuts an outer lexical parent when constructing the value.»
- `required` — вход обязан получить явный фактический аргумент. `html/LMX_semantics.en.md:268` (раздел: 5. How a method gives a form meaning): «`required` demands the corresponding input's explicit actual on every call; receiving `dynamic` permits an input from caller context.»
- `dynamic` — вход может браться из контекста вызывающего. `html/LMX_semantics.en.md:268` (раздел: 5. How a method gives a form meaning): «`required` demands the corresponding input's explicit actual on every call; receiving `dynamic` permits an input from caller context.»
- `модификаторы (список)` — перечень модификаторов. `html/LMX_semantics.en.md:838` (раздел: 7.2.3. Declarations under modifiers and explicit paths): «A modifier such as `const`, `dynamic`, `required`, `immutable` or `independent` preserves the root declaration meaning of the item it modifies, while its own written node remains in the graph.»

### Путевые и структурные слова

- `node` — лексическое окружение исполняемого метода, контекстное имя. `html/LMX_semantics.en.md:1924` (раздел: 13.2. `node` and the active namespace): «During execution, `node` denotes the lexical space above the current method.»
- `node (таблица)` — контекстное имя. `html/LMX_semantics.en.md:1930` (раздел: 13.2. `node` and the active namespace): «| `node` | Contextual name for the executing method’s lexical environment.»
- `node\field` — явный путь графа. `html/LMX_semantics.en.md:1926` (раздел: 13.2. `node` and the active namespace): «`node\field` is an explicit graph path.»
- `data` — обычное пользовательское имя. `html/LMX_semantics.en.md:403` (раздел: 5.5.2. `data` is an ordinary name): «A user variable or Structure may be named `data`.»
- `data (таблица)` — не ссылка на DATA. `html/LMX_semantics.en.md:1931` (раздел: 13.2. `node` and the active namespace): «The ordinary user name `data` has no special reference meaning.»
- `code` — имя параметра метода вызова, не поле Lmx. `html/LMX_semantics.en.md:1932` (раздел: 13.2. `node` and the active namespace): «| `code` | A parameter name of the call method for the selected executable Structure, not an Lmx header field.»
- `parent` — фактическая структурная связь; читается обычным методом. `html/LMX_semantics.en.md:1933` (раздел: 13.2. `node` and the active namespace): «| `parent` | An actual structural link, read by the ordinary method; paths still select written user fields.»
- `parent (заголовок)` — основной заголовок экземпляра. `html/LMX_semantics.en.md:1941` (раздел: 13.3. Instance queries): «A Structure, including an Array, has the primary header `parent/length/storage`.»
- `parent(S)` — запрос лексического родителя. `html/LMX_semantics.en.md:1945` (раздел: 13.3. Instance queries): «| `parent(S)` | S's lexical parent, or 0.»
- `length` — число непосредственных полей или элементов. `html/LMX_semantics.en.md:1946` (раздел: 13.3. Instance queries): «| `length(S)` | Immediate field or element count.»
- `length (глобально)` — глобально доступно. `html/LMX_semantics.en.md:3447` (раздел: 17.4. Inspecting and preparing a graph): «`length` is globally available, and `parent` is ordinary structural navigation.»
- `storage` — указатель на хранилище элементов. `html/LMX_semantics.en.md:1947` (раздел: 13.3. Instance queries): «| `sys\storage(S)` | Element-storage pointer.»
- `DATA и CODE` — роли структур, не зарезервированные имена. `html/LMX_semantics.en.md:286` (раздел: 5.2. DATA describes; CODE acts): «DATA and CODE are roles of Structures, not permanent Structure kinds or reserved user names.»

### Системные группы

- `sys` — обычная группа; её члены не зарезервированы. `html/LMX_semantics.en.md:3447` (раздел: 17.4. Inspecting and preparing a graph): «System operations live under the ordinary group `sys\`; their member names are not globally reserved words.»
- `c` — префикс внешней головы. `html/LMX_grammar.en.md:996` (раздел: 7.3 Compact heads with dots): «In heads beginning with `c.` or `py.`, internal dots remain within one token.»
- `c (L2)` — `c.*` — прямой интерфейс уровня L2. `html/LMX_semantics.en.md:74` (раздел: 1.1. Checked and machine operations): «L2 additionally provides direct machine interfaces, written as `c.*` under `L2:`.»

### Типовые слова

- `int` — типовое слово головы декларации. `html/LMX_grammar.en.md:267` (раздел: 2.1 Compact, short and vertical forms): «The head is retained in full. For example, `int: i 5` has head `int` and two fields; `@Model: ptr @myModel` has the complete head `@Model`. The fields after the head and colon are called its **tail**. In `@: ptr Model: Other`, the first Frame's head is only `@`, and its tail contains a second Frame, `Model: Other`. The colon's position determines this boundary.»
- `char, size_t` — имена примитивных типов. `html/LMX_semantics.en.md:3080` (раздел: 16.1.1. L2 values and C expressions): «Primitive type names `int`, `char` and `size_t` are used without the `c.` prefix.»
- `size_t (индекс)` — тип индекса пути. `html/LMX_semantics.en.md:1899` (раздел: 13.1. Following a path): «The index can be any expression returning `size_t`, and is evaluated once.»
- `double` — примитивный тип. `html/LMX_semantics.en.md:153` (раздел: 2.5. Floating-point values): «`double` is the primitive profile-precision floating-point type.»
- `lmx` — тип-ссылка на Array, представляющий структуру. `html/LMX_semantics.en.md:1647` (раздел: 11.1. The `lmx` link): «The type `lmx` is a link to the Array that represents an LMX Structure.»

### Какие слова документы называют глобально зарезервированными

- Документы не называют ни одно слово глобально зарезервированным. Поиск по «reserved», «global», «keyword» дал только следующие формулировки.
- `length`: «`length` is globally available, and `parent` is ordinary structural navigation.» — `html/LMX_semantics.en.md:3447`. в поиске этот пункт — единственный, где слово названо доступным глобально.
- члены `sys\`: «System operations live under the ordinary group `sys\`; their member names are not globally reserved words.» — `html/LMX_semantics.en.md:3447`. Документы называют члены группы `sys\` «not globally reserved words» и саму группу «ordinary group».
- структурная грамматика: «The structural grammar has no reserved names: `node` is parsed in the same way as `field`.» — `html/LMX_grammar.en.md:134`.
- лексические классы: «// These lexical classes do not reserve names or decide method roles.» — `html/LMX_grammar.en.md:1142`.
- DATA и CODE: «DATA and CODE are roles of Structures, not permanent Structure kinds or reserved user names.» — `html/LMX_semantics.en.md:286`.
- `data`: «A user variable or Structure may be named `data`.» — `html/LMX_semantics.en.md:403`; обычное имя.
- `node`: «During execution, `node` denotes the lexical space above the current method.» — `html/LMX_semantics.en.md:1924`; контекстное имя, а не обычное.
- Управляющие слова (`if`, `while`, `return` и др.), модификаторы и слова типов документы описывают таблицами и правилами, но не называют их зарезервированными; такой формулировки в поиске не найдено.

## F2. Формы первой сборки (раздел 0.9)

### 1. Один верхний пакет-Structure на файл, `include:` над ним

- file-root Structure — `html/LMX_semantics.en.md:82` (раздел: 1.2. Interpretation and compilation): «A source file is itself a Structure.»
- корневые Structure, разделённые пустыми строками — `html/LMX_grammar.en.md:1037` (раздел: 7.4 Literals and the outer Structure): «The [factory example](LMX_semantics_guide.en.md#factory-result) also shows block ownership: `Product`, `Factory` and `Demo` remain three root Structures separated by blank lines.»
- Примечание: include: не найден (см. ниже).

### 2. Группа с DATA-объявлениями и дочерними методами

- группа в DATA — `html/LMX_semantics.en.md:376` (раздел: 5.5.1. Named Structures and typed variables): «In DATA, `Name: tail` describes an ordinary Structure with its written contents.»
- DATA-объявления — `html/LMX_semantics.en.md:756` (раздел: 7.1. What is visible at a call; якорь declaration-visibility): «DATA declarations become visible in order at their lexical level.»

### 3. `return` в DATA и `return:` в коде

- return в DATA — `html/LMX_semantics.en.md:1165` (раздел: 8.1. The result belongs to DATA's contract): «`return: int` in DATA describes the requirement for an int result.»
- return: в CODE — `html/LMX_semantics.en.md:1165` (раздел: 8.1. The result belongs to DATA's contract): «Each activation obtains its own result when `return: value` executes in CODE.»

### 4. Декларации примитивов

- int: i 5 — `html/LMX_grammar.en.md:267` (раздел: 2.1 Compact, short and vertical forms): «For example, `int: i 5` has head `int` and two fields; `@Model: ptr @myModel` has the complete head `@Model`.»
- int: x (requirement) — `html/LMX_semantics.en.md:119` (раздел: 2.2. Empty and absent values; якорь uninit-zero-payload): «For example, `int: x` retains the `int` requirement, but its graph record contains only a TypeRef to the canonical description of an absent `int` value and **zero value bytes**.»

### 5. `@T: p value`

- @int: p value — `html/LMX_grammar.en.md:724` (раздел: 4.1 The head before the colon): «The second has head `@int` and body fields `p` and `@value`.»
- @int: p (таблица) — `html/LMX_semantics.en.md:357` (раздел: 5.5. Declaring a typed place): «| `@int: p` | An uninitialized pointer-to-int place |»

### 6. `[]T: a` и `[N]T: a` с квадратным инициализатором

- []int: [1 2 3] — `html/LMX_semantics.en.md:369` (раздел: 5.5. Declaring a typed place): «For example, `[]int: [1 2 3]` constructs an anonymous Array; `[]Model: [@Model @Model]` retains the accepted reference identities.»
- [n]T: args — `html/LMX_semantics.en.md:371` (раздел: 5.5. Declaring a typed place): «`[n]T: args` is a sized declaration, whereas `T[n]: args` calls the target found by indexing T.»

### 7. Именованная запись и `Model: name`

- Name: tail — `html/LMX_semantics.en.md:376` (раздел: 5.5.1. Named Structures and typed variables): «In DATA, `Name: tail` describes an ordinary Structure with its written contents.»

### 8. `:=`

- присваивание — `html/LMX_semantics.en.md:2012` (раздел: 14.1. Assignment: what is actually written): «`left := right` requires an already resolved assignable place.»
- короткая правая форма — `html/LMX_grammar.en.md:319` (раздел: 2.3 Fields, segments and missing positions): «A form using `:=` opens a short right-side form.»

### 9. Операторы C и их приоритеты

- LMX precedence extends C — `html/LMX_semantics.en.md:442` (раздел: 6.1. Expression grouping and demand): «LMX precedence extends C: every operation with a C counterpart keeps that operation's relative precedence and associativity.»
- приоритет ** — `html/LMX_semantics.en.md:463` (раздел: 6.1.1. Power's two-sided rule): «`**` has priority 131 on the common scale, with a right-hand minimum of 131.»

### 10. `=` для равенства

- таблица приоритетов: Equality — `html/LMX_semantics.en.md:452` (раздел: 6.1. Expression grouping and demand): «| Equality | `=`, `!=` | Left |»
- `=` в массивах — `html/LMX_semantics.en.md:615` (раздел: 6.4. Array operations): «`a * b + e`, comparison `=`, and assignment `:=` follow their Array contracts.»

### 11. `@x`

- @x — `html/LMX_semantics.en.md:1720` (раздел: 11.4. References, copying and local places): «`@x` addresses the same place that bare `x` reads or writes.»

### 12. `\p`

- префиксный разыменованный \ — `html/LMX_semantics_guide.en.md:1208` (раздел: 7.3 Working with returned values and methods): «The call binds more tightly than prefix dereference: trampoline first obtains its result, then the leading backslash reads the returned typed record.»
- L1: @x, \p, p\field — `docs/short/SEMANTICS.md:306` (раздел: Выражения Си в LMX): «В L1 `@x`, `\p` и `p\field` понижаются в `&x`, `*p` и `p->field` соответственно. Для выбора поля L1 требует указатель и путь `p\field`. У L1 нет точечного доступа к полю структуры по значению (valued). Вся запись `c.box.field` относится к явной записи Си.»

### 13. `p\field`

- явный путь графа — `html/LMX_semantics.en.md:1926` (раздел: 13.2. `node` and the active namespace): «`node\field` is an explicit graph path.»
- L1: указатель и путь p\field — `docs/short/SEMANTICS.md:306` (раздел: Выражения Си в LMX): «В L1 `@x`, `\p` и `p\field` понижаются в `&x`, `*p` и `p->field` соответственно. Для выбора поля L1 требует указатель и путь `p\field`. У L1 нет точечного доступа к полю структуры по значению (valued). Вся запись `c.box.field` относится к явной записи Си.»

### 14. `a[i]`

- индексы матрицы — `html/LMX_semantics.en.md:1832` (раздел: 12.1.5. Indexing and addresses): «Adjacent `matrix[i][j]` indices use one flat Array and known strides.»
- a\[i] и a[i][j] — `html/LMX_semantics.en.md:1897` (раздел: 13.1. Following a path): «`a[i][j]` indexes dimensions of one rectangular Array; `struct[i]\[j]` follows objects in the graph.»

### 15. `if:`, `else:`, `while:`

- if — `html/LMX_semantics.en.md:1472` (раздел: 10.1. Branches and loops): «| `if` | Evaluate the condition once; execute the body when true.»
- else — `html/LMX_semantics.en.md:1473` (раздел: 10.1. Branches and loops): «| `else` | Belongs to the immediately preceding sibling `if` and executes when its condition was false.»
- while — `html/LMX_semantics.en.md:1475` (раздел: 10.1. Branches and loops): «| `while` | Check before each iteration; the body may execute zero times.»
- одна структурная форма — `html/LMX_grammar.en.md:265` (раздел: 2.1 Compact, short and vertical forms): «`if:`, `int:`, `[]:` and `outerLoop:` use the same structural rule regardless of the head spelling.»

### 16. Резцы `---` и `end: head`

- ограда из тире — `html/LMX_grammar.en.md:420` (раздел: 2.6.1 Level markers and fences): «A fence of 3–80 dashes after the leading zone serves the same purpose.»
- trailer end: head — `html/LMX_grammar.en.md:440` (раздел: 2.6.2 Closing by head): «The trailer `end: head` closes the open Structure headed by `head`.»
- раздел trailers — `html/LMX_grammar.en.md:400` (раздел: 2.6 Trailers: completing Structures): «A **trailer** completes an open Structure and is retained separately from its body fields.»

### 17. Правило спуска на два и более уровней

- спуск больше чем на один — `html/LMX_grammar.en.md:350` (раздел: 2.4 One tree, two vertical notations): «| Decrease by more than one | Requires an admitted completion marker |»
- рост больше чем на один — `html/LMX_grammar.en.md:349` (раздел: 2.4 One tree, two vertical notations): «| Increase by more than one | Invalid jump |»
- спуск на один уровень — `html/LMX_grammar.en.md:353` (раздел: 2.4 One tree, two vertical notations): «A one-level decrease closes the preceding block without a separate closing word.»

### 18. Вызов по пути с позиционными фактическими (разделитель `;`) и именованными `имя := значение`

- ; и := — `html/LMX_grammar.en.md:319` (раздел: 2.3 Fields, segments and missing positions): «In `f(a := 1, b := 2)`, the semicolon closes it before `b := 2`; a comma would leave it open.»
- вызов с именованными — `html/LMX_semantics.en.md:931` (раздел: 7.4. Named positional signatures; якорь signature-description-consumption): «`sumPtr(a := 2, b := 3)` calls SumContext\sum and yields 5.»

### 19. Разделители: `,` и `;` (оба)

- запятая — `html/LMX_grammar.en.md:265` (раздел: 2.1 Compact, short and vertical forms): «Commas can separate them explicitly: `f(a, b, c)`.»
- запятая и точка с запятой — `html/LMX_grammar.en.md:300` (раздел: 2.3 Fields, segments and missing positions): «A comma separates fields within the current form. If a short Frame is open at the current depth, a semicolon closes it. In a bounded or vertical body with no open short form, a semicolon divides the contents into segments, each of which becomes an anonymous Structure.»

### 20. Дверь C: `c.name(args)` и `c.sizeof`

- вызов c.name — `html/LMX_semantics.en.md:3076` (раздел: 16.1.1. L2 values and C expressions): «Function and macro calls through `c.name` receive already evaluated L2 values.»
- c.sizeof — `html/LMX_semantics.en.md:3078` (раздел: 16.1.1. L2 values and C expressions): «Literal `c.sizeof` has the role of a C operator.»

### 21. `cast:` как Frame

- Определяющее место **не найдено** в разрешённых документах; см. раздел «Формы без определения».

### 22. Типизированная ссылка `@Signature: name target`

- @PrioritySignature — требование к указателю — `html/LMX_semantics.en.md:2532` (раздел: 15.3.2. Exposing constant declarations with `import`; якорь import-model-signature): «Here `PrioritiesTemplate` is the minimal structural model, `PrioritySignature` is the call signature, and `@PrioritySignature` is the requirement for pointer `selected`.»
- пример @SumSignature — `html/LMX_semantics.en.md:928` (раздел: 7.4. Named positional signatures; якорь signature-description-consumption): «@SumSignature: sumPtr @SumContext\sum»

### 23. `Name :: DATA`

- сигнатура с :: — `html/LMX_grammar.en.md:464` (раздел: 2.6.2 Closing by head): «`Name :: description` contains no Frame headed by `Name`, so this notation alone opens no `end: Name` target.»
- имя новой сигнатуры — `html/LMX_semantics.en.md:276` (раздел: 5.1. Form first, meaning second): «For example, the left side of `SumSignature :: description` names the new signature, while a name in `catch` selects the failure to handle.»

## Формы без определения

- `include:` — в поиске по всем разрешённым документам (`html/LMX_grammar.en.md`, `html/LMX_semantics.en.md`, `html/LMX_semantics_guide.en.md`, `html/operators.en.md`, `docs/spec/kernel-implementation.en.md`, `docs/short/*.md`) не найдено ни одного определения; найдено лишь «`-include darwin_pthread_shim.h`» в `docs/short/macos-self-build.md:99` — флаг компилятора, не форма LMX.
- `cast:` — в тех же документах определения не найдено; слово `cast` встречается только в обычном тексте, например `html/LMX_semantics.en.md:369`.

## Проверка

- Все цитаты найдены в HEAD подстрокой внутри строки; номер строки взят из HEAD.

## G. Определения `include:` и `cast:`

- Request ID: FABLE-HAIKU-FORMS-20261206-04 (от fable_pc). Только чтение. Ревизия: HEAD `main` = `cedf9d5cf`.
- Поиск G1 и G2 — по документам из запроса; G3 — по html. `get_spec_rule` не вызывался.
- Номер строки — строка в HEAD. Цитаты — дословно, сокращения обозначены «…».

### G1. `include:`

- Определение формы и аргументов: `docs/spec/L2_spec_en.md:1040` (раздел: 20. External types and ABI, строка 1036; якорь `lowlevel-abi`, строка 1035): «The action of `include:` and `predef:` needs one argument, the name of a dependency, so several arguments may be written and each is taken in turn, in the written order, as with the receivers of [qualification](LMX_semantics.en.md#qualification).»
- Смысл в L2: `docs/spec/L2_spec_en.md:1040`: «`include` and `os` select explicit dependencies and a platform branch, not runtime module discovery.»
- Смысл в L1: `docs/spec/L1_spec_en.md:530` (раздел: 21. Casts and C ABI, строка 528; якорь `lowlevel-abi`, строка 527): «`foreign: Name` requires a type definition in an included C header; `external` and `prototype` describe export and declaration, while `include` and `predef` select explicit dependencies.»
- Где пишется L2: `html/LMX_semantics.en.md:70`: «L2 source is placed under `L2:`.»
- Пример в html: `html/operators/math.en.md:33` — `include:` стоит под `L2:` (строка 32) и над `mathExample:` (строка 35): «include: "<math.h>"»
- Тестовый файл: `tests/l2/current/cdoor/c_call_one_actual.lm2:1`: «include: "<stdlib.h>"»; `include: "<string.h>"` — строка 2; `Check:` — строка 4.
- Где строки `include:` стоят относительно верхней Structure файла: ни одно из перечисленных мест этого не говорит. Документы задают смысл (`include` выбирает явные зависимости) и аргумент (одно имя зависимости). Пример html и тестовый файл показывают порядок, но правила не формулируют.
- Упоминание в части 2 `work_plan.md` (не определение): `work_plan.md:3724`–3725: «записи через него нет. Типизированный массив не строится. Из операций L2 интерпретатор не исполняет ни одной; `include:` и `predef:` он пропускает.»
- Упоминание в `READ.ME` (не определение): `READ.ME:590`: «пропускает операнд `include`/`predef`; запись в имя функции снова отказывает. Код и разбор причин — sonnet,»
- `tests/l2/current/README.md`, `docs/spec/CORE.md`, `docs/spec/INTERPRETER_AND_NATIVE.md`, `docs/core_catalog/*.md`: формы `include:` нет; в каталоге встречаются только пути и флаги сборки `--include`.

### G2. `cast:`

- Определение в L2: `docs/spec/L2_spec_en.md:1040` (раздел: 20. External types and ABI, строка 1036; якорь `lowlevel-abi`, строка 1035): «`cast: (T) value` is a machine cast, not a checked L3 conversion or proof of range, alignment, or lifetime.»
- Определение в L1: `docs/spec/L1_spec_en.md:530` (раздел: 21. Casts and C ABI, строка 528; якорь `lowlevel-abi`, строка 527): «`cast: (T) expression` emits an explicit C cast, not an L3 checked conversion.»
- Форма аргументов по L2 и L1: тип в круглых скобках, затем значение — `cast: (T) value` и `cast: (T) expression`.
- Правило в части 2 `work_plan.md` (якорь `cast-form-bugfix-20261204`, строка 441; заголовок «Багфикс — `cast`…», строка 442): `work_plan.md:446`: «**Правило.** `cast` — обычный ресивер с двумя аргументами, TYPE и значением: `cast: T value`. Роль аргумента выбирает потребитель и записанная граница, не голова Frame: `@type` пишется «…»»
- Расхождение формы аргументов (зафиксировано, не оценено): по `docs/spec/L2_spec_en.md:1040` и `docs/spec/L1_spec_en.md:530` тип стоит в круглых скобках, по `work_plan.md:446` — `cast: T value` без скобок; в журнале сказано, что скобки вокруг аргументов «бессмысленные».
- Журнал (якорь `cast-and-trailers`, строка 108): `LMX_blog/2026-12-04-structural-close-and-expression.md:117`: «О скобках в форме `cast` (сеанс coder):»
- Журнал, цитата: `LMX_blog/2026-12-04-structural-close-and-expression.md:119`: «> в cast: (arg1) (arg2) бессмысленные скобки вокруг аргуменов и если там отдельная ветка парсера то этой жесткий баг который вноси в план как багфикс»
- Часть 2 `work_plan.md` приписывает ту же фразу автору: `work_plan.md:444`: «Автор, 4 декабря 2026 ([журнал](LMX_blog/2026-12-04-structural-close-and-expression.md#cast-and-trailers)): «в cast: (arg1) (arg2) бессмысленные скобки вокруг аргуменов и если там отдельная ветка парсера то этой жесткий баг который вноси в план как багфикс».». Журнал в строке 117 приписывает её сеансу coder — это расхождение атрибуции, не оценка.
- Упоминания в docs (не определения):
  - `docs/spec/OPERATION_FORMS.md:197`: «| `L1/L2/L3`, `include`, `predef`, `os`, `cast`, `c.sizeof`, `c.name`, `synchronized` | Конкретные DATA/TYPE/NAME/BODY-роли и границы профилей.»
  - `docs/spec/TYPE_DECLARATION_FORMS.md:8` (отрицание для квадратного инициализатора; предложение продолжается на строке 9): «No cast, auxiliary constructor, spelling-specific parser, or trial»
  - `docs/spec/EXPRESSION_ALGORITHM.md:156`: слово `cast` в прозе, не форма: «…» переменной-указателя `@p` по-прежнему обозначает адрес её ячейки. Здесь нет нового `PASS_ARGS_AS_IS`, флага раскрытия, W/E-прочтений, неявного arbitrary pointer→lmx cast или выбора перегрузки по альтернативам.»

### G3. Упоминания в html

- `include:` — да: `html/operators/basic.en.md:107` (таблица, раздел «9. The L2 machine interface», строка 98): «| `include`, `predef` | Include explicitly listed dependencies in the written order.»; и пример с двоеточием `html/operators/math.en.md:33`.
- `cast:` — да: `html/operators/basic.en.md:106` (та же таблица): «| `cast: (T) value` | Perform a machine cast to T.». В русском двойнике `html/operators/basic.ru.md:106` та же строка.

### Поправка к разделу F

- В разделе F поиск по html ограничен `html/operators.en.md`; файлы `html/operators/*.en.md` в нём не смотрелись. Поэтому утверждение F «определения не найдено» для `cast:` неверно: определение с формой `cast: (T) value` есть в `html/operators/basic.en.md:106`. Для `include:` в html есть строка таблицы (`html/operators/basic.en.md:107`) и пример `html/operators/math.en.md:33`; в F они не учтены.

