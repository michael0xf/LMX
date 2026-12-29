# POINTER-READ-WITHOUT-AT-20261228 — часть А (слова книг, решений, журнала, provenance, страниц fable)

Вопрос: `p := u` при `p :[2]int`, `u :@[]int`. Что сказано о чтении значения через указатель (суффикс `@`), о принимающем месте, об «адрес это адрес» и о маршруте преобразования.

## Главное (дословно)

- **docs/DECISIONS.md:812** (решение «Адрес массива пишется явно: `@b`», с 25.12.2026): «Имя массива не является его адресом. Входу-указателю передают `@b`; без `@` массив копируется во вход-массив, а входу-указателю в нём отказано на обеих дорогах. Слова автора: «адрес это адрес».» — здесь речь о входах (inputs), не о присваивании `p := u`.
- **html/LMX_semantics.ru.md:2128–2132** (12.1.3 «Массив без указанного типа элементов и присваивание»): «`u := b` копирует три элемента. Тип `u` остаётся `[]int`.» и «`b := u` не ошибка: длина 3 совпала с `[3]int`. … При другой длине присваивание завершается неявным отказом…» — о присваивании массива без `@`, в тексте про указатель не упомянуто.
- **dev/k3-actors/fable/ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md:275** («…the caller writes `@A` («адрес это адрес», the author, 25 December)»); **dev/k3-actors/fable/decisions/ITEMS-25-26-DEC.md:68**; **dev/k3-actors/fable/WALK-NOTES-20261222.md:3642** (правило автора от 25 декабря, ссылка на semantics 12.1.3).
- Про маршрут преобразования указатель → цель: в книгах в найденных строках слова «маршрут»/«route» о указателе не найдены (см. таблицу; совпадения со словом «маршрут» касаются других тем).

## Все найденные строки

Всего строк: **364**. По файлам: provenance/semantics-sources/l1.txt=59, provenance/semantics-sources/older.txt=57, html/LMX_semantics.ru.md=43, html/LMX_semantics.en.md=35, dev/k3-actors/fable/WALK-NOTES-20261222.md=34, dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md=13, html/LMX_semantics_guide.en.md=12, dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md=12, html/LMX_semantics_guide.ru.md=9, dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md=8, html/LMX_grammar.en.md=6, html/LMX_grammar.ru.md=5, docs/DECISIONS.md=5, dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md=4, dev/k3-actors/fable/DEBUG-STAND-AND-STEP-20261227.md=4, dev/k3-actors/fable/FIRST-BUILD-20261222.md=4, dev/k3-actors/fable/READER-FORMS-20261222.md=4, dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md=3, dev/k3-actors/fable/BUILD-TOOL-20261218.md=3, dev/k3-actors/fable/STRUCTURE-AND-MODEL-20261225.md=3, LMX_blog/2026-12-26-step-by-name-by-the-address-of-the-name.md=2, dev/k3-actors/fable/ACTOR-MAP-20261218.md=2, dev/k3-actors/fable/C-VARIADIC-ADAPTER-20261227.md=2, dev/k3-actors/fable/COPIED-METHOD-ROW-20261227.md=2, dev/k3-actors/fable/DECIMAL-IS-A-SYSTEM-TYPE-20261223.md=2, dev/k3-actors/fable/FILE-TO-COMPONENT-20261221.md=2, dev/k3-actors/fable/GENERATIONS-20261219.md=2, dev/k3-actors/fable/INCLUDE-IS-A-PACKAGE-20261224.md=2, dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md=2, dev/k3-actors/fable/ORACLE-PATHS-20261222.md=2, dev/k3-actors/fable/POST-AND-THREAD-READING-20261223.md=2, dev/k3-actors/fable/THE-START-20261224.md=2, dev/k3-actors/fable/AFTER-REMOVAL-20261222.md=1, dev/k3-actors/fable/ARENA-RECORDS-BY-KIND-20261228.md=1, dev/k3-actors/fable/ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md=1, dev/k3-actors/fable/DECISIONS-FORM-20261226.md=1, dev/k3-actors/fable/EXPECTED-E4-E6-20261218.md=1, dev/k3-actors/fable/FORMER-TREES-20261221.md=1, dev/k3-actors/fable/FXKERNEL-CONTRACT-PARTIAL-20261225.md=1, dev/k3-actors/fable/ITERATE-SUPPLIED-CODE-20261224.md=1, dev/k3-actors/fable/ORACLE-OPERATIONS-20261222.md=1, dev/k3-actors/fable/P0-COLON-EXPECTED-20261222.md=1, dev/k3-actors/fable/PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md=1, dev/k3-actors/fable/SHARED-REFERENCES-IN-SAVED-TEXT-20261223.md=1, dev/k3-actors/fable/SILENT-LOSSES-20261220.md=1, dev/k3-actors/fable/SLJIT-RUNTIME-BACKEND-20261223.md=1, dev/k3-actors/fable/START-OF-THE-TOOL-20261223.md=1, dev/k3-actors/fable/THREAD-OF-A-PROGRAM-20261223.md=1, dev/k3-actors/fable/TYPE-NAME-ONE-LOOKUP-20261223.md=1

| файл | строка | дата | фраза |
|---|---|---|---|
| html/LMX_semantics.ru.md | 298 | — | Одиночное `S: x :int 10` сохраняет именованную запись `{int 10}` непосредственно под S; путь к значению — `S\x`. Имя `x` находится в таблице `address → name` арены. В `storage` S находится указатель на значение; промежуточного поля `int` нет. |
| html/LMX_semantics.ru.md | 552 | — | \| Адрес места \| Префиксное `@` \| Перед разыменованием \| |
| html/LMX_semantics.ru.md | 553 | — | \| Разыменование \| Постфиксное `@` \| Перед переходом `\` \| |
| html/LMX_semantics.ru.md | 621 | — | Пользовательская операция регистрируется в `sys.operators`. Регистрация задаёт унарную или двустороннюю форму; для унарной формы — сторону примыкания. Транслятор использует зарегистрированные описания. Операторы выражений регистрируются и компилируются раньше, чем строится граф, который ими пользует |
| html/LMX_semantics.ru.md | 759 | — | При чтении среза (VALUE) выбранные элементы копируются в новый массив. Самостоятельный View — обычный Массив, системный parent которого задаёт источник и контекст доступа. Карты осей и численные настройки представлены обычными Структурами и ссылками на методы. |
| html/LMX_semantics.ru.md | 959 | — | Каждая обычная форма использует фактического родителя C. Здесь A и C — имена известных Structures, а @ передаёт их целиком. Уже содержащая адрес переменная-указатель передаётся своим значением, без дополнительного @. |
| html/LMX_semantics.ru.md | 1182 | — | Для описания входа достаточно его требования T: значение этого входа может ещё отсутствовать. Результатом построения служит канонический TypeRef сигнатуры — ссылка на её полное описание. Тип void обозначает отсутствие результата. Он отличается от универсального указательного типа `@`, отсутствующего |
| html/LMX_semantics.ru.md | 1547 | — | Значение, прочитанное через шаг по имени, который находит поле при исполнении, имеет тип, который задаёт его место в выражении: принимающее место или второй операнд. Запись поля хранит адрес своего типа, и при поиске он один раз сравнивается с заданным. Если тип тот же, дальше идёт обычное чтение. Е |
| html/LMX_semantics.ru.md | 1597 | — | Запись по явному пути изменяет выбранную цель. Присваивание указателю меняет сам указатель. Присваивание массиву копирует элементы в его хранилище. Входы и локальные переменные принадлежат вызову. Прямая связь с местом вызывающего пишет туда же. |
| html/LMX_semantics.ru.md | 1602 | — | Формал-Array получает копию элементов, формал-указатель сохраняет общую цель — alias. `copy` копирует адреса; `merge` делает глубокую копию графа с сохранением внутренних связей. `immutable` запрещает изменение значения. |
| html/LMX_semantics.ru.md | 1947 | — | Префиксное `@` берёт адрес выбранного места переменной любого указательного типа, включая `lmx`. У непосредственно названной структуры `@Struct` даёт адрес самой структуры. Примыкающее постфиксное `@` разыменовывает; поэтому `@ptr@` даёт значение ptr, а `@int_value@` — значение int_value. Приоритеты |
| html/LMX_semantics.ru.md | 1967 | — | Значение переменной и адрес её места различаются. Прямо переданный указатель сохраняет своё значение; `@ptr` передаёт адрес места, а `@ptr@` возвращает хранящийся в нём указатель. Присваивание `p := ptr` потребляет правую часть по обычному договору; дополнительный `@` не используется для неявной зам |
| html/LMX_semantics.ru.md | 1994 | — | \| Указатель на массив и значение массива \| Скопировать элементы в существующее хранилище целевого массива. \| |
| html/LMX_semantics.ru.md | 1995 | — | \| Место массива и значение массива \| Скопировать элементы в существующее хранилище, сохранив дескриптор, parent, TypeRef, длину и указатель storage. \| |
| html/LMX_semantics.ru.md | 1999 | — | Для `p :@int` присваивание `p := 16384` проверяет адрес 16384; оно не записывает целое число в ячейку, на которую указывает p. Неудача проверки адреса не меняет трактовку операции. Адрес 0 допускается как null тем же механизмом, поэтому `p := 0` не требует особого правила присваивания. Чтобы записат |
| html/LMX_semantics.ru.md | 2003 | — | Объявление `held :@ (group)`, в том числе `held :@ ()`, создаёт указатель на написанную безымянную структуру. Чтобы затем перенаправить другой указатель на вновь построенную группу, можно сначала записать `replacement :@ (copy(@Source))`, а затем `p := replacement`. Во второй строке справа уже наход |
| html/LMX_semantics.ru.md | 2012 | — | #### Пример. Копирование элементов и передача указателя |
| html/LMX_semantics.ru.md | 2036 | — | `p :@ @method` объявляет указатель на известную Structure method, не вызывая её. `p := @otherMethod` меняет цель при совместимом типе; `p := 0` устанавливает null. Переменная-указатель с нужным адресом передаётся своим значением. Дополнительный `@` перед ней берёт адрес её собственной ячейки. |
| html/LMX_semantics.ru.md | 2038 | — | Сохранённый вызываемый указатель `b` явно вызывается как `b(args)` или `b: args`. Чтобы сначала разыменовать переменную и вызвать полученную цель, записывают `(b@)(args)`; чтобы прочитать результат вызова — `b(args)@`. Уровни указателя не снимаются только ради подходящего типа аргумента. Голое упоми |
| html/LMX_semantics.ru.md | 2144 | — | Для сохранения тождества существующего массива передайте совместимый указатель, например `@b` во вход `@[]int`. Конструирование собственного массива вызова отличается от присваивания уже созданному массиву. Последнее копирует элементы с проверкой формы. |
| html/LMX_semantics.ru.md | 2186 | — | Указатель L3 на элемент Массива хранит ссылку на дескриптор и явный индекс, а не адрес в storage. Поэтому после перемещения хранилища он использует текущий дескриптор и не требует исправления указателя. Примитивные указатели L3 также имеют собственные типы; глубина указателей произвольная и конечная |
| html/LMX_semantics.ru.md | 2287 | — | Разыменование записывается постфиксным `@`: `ptr@`. Префиксное `@` берёт адрес места переменной, а у непосредственно названной структуры — адрес самой структуры. Взятие адреса связывается сильнее разыменования, разыменование — сильнее перехода `\`. Поэтому `@ptr@` возвращает исходное значение указат |
| html/LMX_semantics.ru.md | 2374 | — | \| `sys.storage(S)` \| Указатель на хранилище элементов. \| `sys.storage(D)` \| |
| html/LMX_semantics.ru.md | 2415 | — | Что именует `ptr` в записи `ptr :@Struct @Struct`? Имя `ptr` связано с адресом значения указательной переменной. Имя `Struct` связано с адресом тела цели. Адреса различны. Два указателя с разными именами могут вести к одной цели. У именованного указательного элемента плотного массива имя также привя |
| html/LMX_semantics.ru.md | 2698 | — | \| `record` \| Сохранить подготовленную запись значения обычным вызовом `record(value)`, без разыменования полезной нагрузки. \| |
| html/LMX_semantics.ru.md | 3093 | — | Глобального планировщика языка, общего изменяемого реестра Message и глобальной управляющей блокировки нет. Маршрутизатор — ещё один Message со своим состоянием. R0 использует тот же механизм Thread без дополнительных встроенных возможностей или особого Массива детей. |
| html/LMX_semantics.ru.md | 3196 | — | Явный декодер сначала строит граф Message. Затем предоставленные ссылки или запрос от предоставленного корня выбирают назначение, маршрут и принимающее выражение. Текст и Table несут данные; они не устанавливают скрытое окружение и не дают доверия. |
| html/LMX_semantics.ru.md | 3200 | — | Полномочия, маршрут, время жизни и разрешённые эффекты задаются явными данными. **Свидетельство** содержит подтверждение конкретных фактов о значениях по заданной политике; например, факт может быть подтверждён криптографически. Принимающее выражение проверяет нужные ему свойства. Повторное использо |
| html/LMX_semantics.ru.md | 3224 | — | Каждый ask вызывает выбранный объект один раз. Его единственный исходный результат направляется каждому явно подготовленному назначению answer; каждый получатель затем выполняет собственный обычный вызов. Строки ask и answer не образуют позиционные пары. Несколько ask остаются независимыми исполнени |
| html/LMX_semantics.ru.md | 3230 | — | До отправки проверяются аргументы, сигнатуры, маршруты результата в answer и объявленные выходы. `satisfies` включает имеющийся `test` и использует conversion table actor. Ответ следует подготовленному маршруту. Преобразование, зависящее от значения, выполняется при получении этого значения. Несовме |
| html/LMX_semantics.ru.md | 3237 | — | \| Источник успешно вернул результат \| Исходный запрос определяет подготовленные маршруты answer. \| |
| html/LMX_semantics.ru.md | 3242 | — | Тайм-аут отсчитывается от отправки исходного письма. Само истечение не отменяет работу, не удаляет маршруты, не подавляет поздний ответ и не освобождает живую арену. Дальнейшее действие задаёт пользовательская политика. Вызов, намеренно не возвращающий результата, не считается неответившим только из |
| html/LMX_semantics.ru.md | 3305 | — | Службы сортировки могут находиться в узлах WorldWideMix, соответствующих размещению и маршрутам. Они накапливают, группируют и распределяют письма, если это оправдано задержками носителя. Ёмкость, переполнение и прямая отправка задаются профилем транспорта. Они не заменяют локальный FIFO и не станов |
| html/LMX_semantics.ru.md | 3440 | — | Если по одному соединению поступает несколько [HTTP-запросов](reading/http.ru.md#reading-content), служба определяет адресата каждого из них отдельно. У запроса, который [приходит по частям](operators/net-http.ru.md#scenario-http-request-in-pieces), маршрут один. |
| html/LMX_semantics.ru.md | 3442 | — | Цель HTTP объединяет нормализованную конечную точку, например `https://archive.example.org`, и маршрут, например `/inbox/save`. Явная локальная Table разрешает маршрут. Он не является сырым дескриптором Thread и не даёт полномочий выполнить операцию. |
| html/LMX_semantics.ru.md | 3454 | — | route: "/reports/process" |
| html/LMX_semantics.ru.md | 3471 | — | route: |
| html/LMX_semantics.ru.md | 3478 | — | end: route |
| html/LMX_semantics.ru.md | 3481 | — | Правило маршрутизации — данные профиля. Принимающее выражение интерпретирует условие и строит доставляемый Message. Само хранение правила не выполняет вложенный send. |
| html/LMX_semantics.ru.md | 3657 | — | Значение корня — это выходное значение файла. Его даёт `return: value` в коде корня. Если корень закончился без него, берётся значение последнего оператора, выполненного корнем, когда этот оператор — выражение, значение которого никто не взял: присваивание, объявление, условие `if:`, шаг цикла, полу |
| html/LMX_semantics.ru.md | 3706 | — | Конструирование собственного массива вызова создаёт его экземпляр. При последующем присваивании существующему массиву проверяются форма и тип, сохраняются значения источника, затем элементы копируются в имеющееся хранилище. При передаче указателя собственная переменная может ссылаться на общую цель. |
| html/LMX_semantics.ru.md | 3723 | — | Примитивный аргумент передаёт своё значение. Поле DATA типа Array создаётся по собственным правилам; последующий аргумент-массив копирует элементы в уже существующее хранилище этого поля. Для передачи ссылки служит совместимый указательный формал. Значения с квалификатором неизменяемости сохраняют п |
| html/LMX_semantics.ru.md | 3984 | — | Различие видно и на вычисляемом вызываемом месте. При `fptr :@ getFuncPtr()` достигнутый `fptr("hello world")` сначала получает вызываемое значение от `getFuncPtr()`, затем вызывает его. `fptr := 0` меняет место пространства имён. Исходное объявление является Structure без готовой нагрузки значения, |
| html/LMX_semantics.en.md | 247 | — | To convert a primitive, a method uses a permitted route from its actor’s conversion table. Without such a route, the conversion is rejected. An argument is converted to the input type before the body executes; the result is converted separately to the receiving place’s type. A cached route must reta |
| html/LMX_semantics.en.md | 552 | — | \| Place address \| Prefix `@` \| Before dereferencing \| |
| html/LMX_semantics.en.md | 553 | — | \| Dereferencing \| Postfix `@` \| Before path `\` \| |
| html/LMX_semantics.en.md | 621 | — | A user operation is registered in `sys.operators`. Registration describes a unary or two-sided form, including the attachment side for a unary form. The translator uses the registered descriptions. The operators of an expression are registered and compiled before the graph that uses them is built: t |
| html/LMX_semantics.en.md | 895 | — | Calling selects an ordinary Structure and executes its body. The selected Structure is CODE; its actual parent supplies DATA. This single relationship determines the input declarations and the result description. Neither a name, a pointer nor an alternate route through the graph substitutes a differ |
| html/LMX_semantics.en.md | 1547 | — | A value read through a step by name that finds its field at runtime has the type that its position in the expression states: the receiving place or the other operand. The field's record holds the address of its type, and that address is compared with the stated type once, when the field is found. Wh |
| html/LMX_semantics.en.md | 1597 | — | An explicit path writes to the selected target. Pointer assignment changes the pointer itself. Array assignment copies elements into existing storage. Inputs and locals belong to their call. A direct binding to a caller place writes that place. |
| html/LMX_semantics.en.md | 1602 | — | An Array formal receives copied elements; a pointer formal retains a shared target, an alias. `copy` copies addresses; `merge` deep-copies the graph while preserving internal relationships. `immutable` prevents changes to the value. |
| html/LMX_semantics.en.md | 1947 | — | Prefix `@` takes the selected place address of a variable of any pointer type, including `lmx`. For a directly named Structure, `@Struct` gives the Structure’s address. Adjacent postfix `@` dereferences, so `@ptr@` gives ptr’s value and `@int_value@` gives int_value’s value. Address taking binds bef |
| html/LMX_semantics.en.md | 1981 | — | Typed pointers to structural data support their target's operations: an Array pointer can be indexed and a callable pointer can be called. Assignment follows the separate [pointer-assignment rule](#pointer-assignment), including the actual type of its right side. Access through the pointer preserves |
| html/LMX_semantics.en.md | 1994 | — | \| Pointer to Array and Array value \| Copy elements into the target Array's existing storage. \| |
| html/LMX_semantics.en.md | 1999 | — | For `p :@int`, the assignment `p := 16384` checks address 16384; it does not store the integer into the pointed-to cell. A failed address check does not change that interpretation. Address zero is admitted as null through the same mechanism, so `p := 0` needs no special assignment rule. To write the |
| html/LMX_semantics.en.md | 2003 | — | The declaration `held :@ (group)`, including `held :@ ()`, creates a pointer to the written anonymous Structure. To redirect another pointer to a newly constructed group, first write `replacement :@ (copy(@Source))`, then `p := replacement`. The second line has an ordinary pointer value on the right |
| html/LMX_semantics.en.md | 2038 | — | A stored callable pointer `b` is called explicitly as `b(args)` or `b: args`. `(b@)(args)` dereferences first and then calls the obtained target; `b(args)@` reads the call’s result. Pointer levels are not removed merely to fit an argument type. A bare reference does not itself perform a call. |
| html/LMX_semantics.en.md | 2186 | — | An L3 pointer to an Array element stores the descriptor reference and an explicit index, rather than a storage address. It therefore follows relocated backing through the current descriptor without pointer repair. L3 primitive pointers likewise have their own types; pointer depth is arbitrary and fi |
| html/LMX_semantics.en.md | 2287 | — | Dereferencing uses postfix `@`: `ptr@`. Prefix `@` takes the address of a variable's place, or the address of a directly named Structure itself. Address taking binds more strongly than dereferencing, which binds more strongly than the `\` transition. Thus `@ptr@` returns the original pointer value,  |
| html/LMX_semantics.en.md | 2415 | — | What does `ptr` name in `ptr :@Struct @Struct`? The name `ptr` belongs to the address of the pointer variable’s value. The name `Struct` belongs to the address of the target body. These addresses differ. Two pointers with different names may point to the same target. A named pointer element of a den |
| html/LMX_semantics.en.md | 2532 | — | Composition obtains fields from explicit sources. [`copy`](LMX_semantics_guide.en.md#field-streams) takes one structural source, [`merge`](LMX_semantics_guide.en.md#copy-relations) at least two, and [`import`](#import-receiver) at least one. Pass a named Structure whole as a pointer: `copy(@Source)` |
| html/LMX_semantics.en.md | 2616 | — | Source ownership, protected-branch access, and lifetime remain applicable. Arbitrary raw pointer arrays are not assumed to be valid LMX graphs. The copying map does not capture caller frames, bind arguments, create defaults from a checked template, or alter dynamic-input priority. |
| html/LMX_semantics.en.md | 2698 | — | \| `record` \| Retain a prepared value record through the ordinary call `record(value)`, without dereferencing its payload. \| |
| html/LMX_semantics.en.md | 3092 | — | There is no global language scheduler, shared mutable Message registry, or global management lock. A router is another Message with its own state. R0 participates through the same Thread mechanism and has no extra built-in powers or special child Array. |
| html/LMX_semantics.en.md | 3195 | — | An explicit decoder first constructs a Message graph. Supplied references, or a query from a supplied root, then select destination, route, and receiving expression. Text and Tables carry data; neither installs a hidden environment nor grants trust. |
| html/LMX_semantics.en.md | 3199 | — | Authority, route, lifetime and permitted effects are supplied as explicit data. **Evidence** records confirmation of specific facts about values under a stated policy; for example, a fact may be confirmed cryptographically. The receiving expression checks the properties it needs. Evidence may be reu |
| html/LMX_semantics.en.md | 3223 | — | Each ask executes its selected callable once. Its one source result is sent to every explicitly prepared answer destination; each recipient then performs its own ordinary call. Ask and answer rows are not paired by position. Several asks remain independent executions and replies even when their resu |
| html/LMX_semantics.en.md | 3229 | — | Before sending, arguments, signatures, result routes to answer and declared exits are checked. `satisfies` includes any `test` and uses the actor's conversion table. A reply follows the prepared route. A value-dependent conversion runs when that value is obtained. Incompatibility found before a call |
| html/LMX_semantics.en.md | 3236 | — | \| Successful source result \| Its original request determines the prepared answer routes. \| |
| html/LMX_semantics.en.md | 3241 | — | The timeout starts when the original letter is sent. Expiry alone neither cancels work, deletes routes, suppresses a late answer, nor releases a live arena. Subsequent action is user policy. A deliberate no-result call is not unanswered merely because no reply exists. Delivery-state inspection uses  |
| html/LMX_semantics.en.md | 3304 | — | Sorting services can live at WorldWideMix nodes corresponding to placement and routes. They can accumulate, batch, and distribute letters when carrier latency warrants it. Their capacity, overflow, and direct-send policies belong to the transport profile. They do not replace local FIFO or become man |
| html/LMX_semantics.en.md | 3439 | — | The service identifies the recipient of each [HTTP request](reading/http.en.md#reading-content) separately, even when several requests share a connection. A request that [arrives in pieces](operators/net-http.en.md#scenario-http-request-in-pieces) has a single route. |
| html/LMX_semantics.en.md | 3441 | — | An HTTP target combines a normalized endpoint, such as `https://archive.example.org`, with a route such as `/inbox/save`. An explicit local Table resolves the route. The route is neither a raw Thread handle nor authority to perform an operation. |
| html/LMX_semantics.en.md | 3453 | — | route: "/reports/process" |
| html/LMX_semantics.en.md | 3470 | — | route: |
| html/LMX_semantics.en.md | 3477 | — | end: route |
| html/LMX_semantics.en.md | 3504 | — | Whole-device encryption may protect a powered-off device, but its global secret combines device recovery and access to many different data classes. Object-specific realms allow separate recovery and disclosure policies. Losing a protected realm credential can make its data unrecoverable when its pol |
| html/LMX_semantics.en.md | 3656 | — | The root's value is the file's exit value. A `return: value` in the root's code gives it. Where the root ends without one, it is the value of the last statement the root executed, where that statement is an expression whose value nobody took: an assignment, a declaration, the condition of an `if:`,  |
| html/LMX_grammar.ru.md | 754 | — | Составные знаки `:=`, `**`, `<=`, `&&`, `.:`, `::` и `->` распознаются целиком. Голова полученной операции хранит её имя, тело — один или два операнда. Например, `counter++` имеет голову `var++` и поле `counter`. Знак, у которого есть префиксная и постфиксная форма с одним операндом, берёт головой и |
| html/LMX_grammar.ru.md | 1147 | — | `@p` берёт адрес места переменной, `p@` разыменовывает. `@p@` возвращает прежнее значение `p`. Чтобы разыменовать выбранное поле целиком, пишут `(S\p)@`; чтобы взять адрес выбранного места — `@(S\p)`. Постфиксное `@` примыкает к операнду, как любая унарная операция: к слову (`p@`), к группе или вызо |
| html/LMX_grammar.ru.md | 1519 | — | including postfix "@" dereference ? |
| html/LMX_grammar.ru.md | 1602 | — | access_suffix       ::= index_access_suffix \| path_step \| dereference_suffix |
| html/LMX_grammar.ru.md | 1605 | — | dereference_suffix  ::= "@" |
| html/LMX_grammar.en.md | 152 | — | Attached prefix `@x` takes an address; attached postfix `x@` dereferences. Both are unary Structures. `@ x` and `x @` are not those forms. In TYPE, `@int` describes a typed pointer. The built-in `type@` retains its whole-chain type-query contract in `type@(p)`. |
| html/LMX_grammar.en.md | 754 | — | Compound signs `:=`, `**`, `<=`, `&&`, `.:`, `::` and `->` are recognized whole. The operation head retains its name and its body retains one or two operands. Thus `counter++` has head `var++` and one field `counter`. A sign that has a prefix and a postfix form with one operand takes the name of its |
| html/LMX_grammar.en.md | 1147 | — | `@p` addresses the variable place; `p@` dereferences. `@p@` restores the value of `p`. To dereference the whole selected path, use `(S\p)@`; to address its place, use `@(S\p)`. Postfix `@` adjoins its operand like every unary operation: a word (`p@`), a group or a call (`(S\p)@`, `f(x)@`), an elemen |
| html/LMX_grammar.en.md | 1521 | — | including postfix "@" dereference ? |
| html/LMX_grammar.en.md | 1607 | — | access_suffix       ::= index_access_suffix \| path_step \| dereference_suffix |
| html/LMX_grammar.en.md | 1610 | — | dereference_suffix  ::= "@" |
| html/LMX_semantics_guide.ru.md | 102 | — | Любая структура LMX представлена массивом; тип `lmx` означает указатель на любую структуру. Его значение равно адресу этой структуры. Пусть Model обозначает существующую структуру: |
| html/LMX_semantics_guide.ru.md | 344 | — | Пользовательская операция регистрируется в `sys.operators`. Регистрация задаёт унарную или двустороннюю форму; для унарной формы — сторону примыкания. Транслятор использует зарегистрированные описания. Поле `operatorPriority` в DATA не делает метод оператором. Пользовательские операции относятся к с |
| html/LMX_semantics_guide.ru.md | 698 | — | Правило владения сохраняется в рекурсии. Массив вызова создаётся в собственном месте. Присваивание уже созданному массиву копирует элементы после проверки формы. Указатель может сохранять общую цель. |
| html/LMX_semantics_guide.ru.md | 774 | — | **Проверка массива.** Требованию `[]int` отвечает в том числе массив `[2][3]int`. При передаче такого массива как одномерного `length(a)` вернёт `6`. Проверка сохраняет исходный тип. При [присваивании массива](LMX_semantics.ru.md#array-copy-reference-example) копируются элементы с учётом формы и хра |
| html/LMX_semantics_guide.ru.md | 1101 | — | Правая часть получается один раз. Если `satisfies` отверг адрес, присваивание завершается отказом; записать значение по этому адресу оно не пытается. Для записи скалярной цели следует явно выбрать разыменованное место. Правая часть-массив через указатель на Array, напротив, копирует элементы в храни |
| html/LMX_semantics_guide.ru.md | 1109 | — | Типизированные пути и разыменования также выбирают места указателей и указателей на функции. |
| html/LMX_semantics_guide.ru.md | 1113 | — | Запись `s\p\q := 0` присваивает само поле q. Для записи через хранимый указатель выбирают разыменованное место: `(s\p\q)@ := 0`. [Путь и место](LMX_grammar.ru.md#field-paths-and-updates). |
| html/LMX_semantics_guide.ru.md | 1634 | — | Сначала trampoline получает результат, затем примыкающее постфиксное `@` читает возвращённую типизированную запись. Начальный `\` задаёт лексический переход и не служит разыменованием. |
| html/LMX_semantics_guide.ru.md | 1659 | — | При передаче массивов сохраняется различие из [§6.2](#sized-array-declarations): `[]@int` задаёт элементы-указатели, а `@[]int` — указатель на массив. В первом случае элементы сами являются адресами, во втором адрес передаёт весь существующий массив. |
| html/LMX_semantics_guide.en.md | 26 | — | An integer such as 5 is a primitive value. A Structure groups fields in a definite order. An [**Array**](reading/arrays-lists.en.md#reading-content) stores elements under one type requirement, such as integers or pointers. A reference points to an existing value without copying its contents. |
| html/LMX_semantics_guide.en.md | 100 | — | ### 1.3 Structures, pointers to them and element storage |
| html/LMX_semantics_guide.en.md | 344 | — | A user operation is registered in `sys.operators`. Registration describes a unary or two-sided form, including the attachment side for a unary form. The translator uses the registered descriptions. An `operatorPriority` field in DATA does not make a method an operator. User operations occupy the hig |
| html/LMX_semantics_guide.en.md | 1101 | — | The right side is obtained once. If `satisfies` rejects the address, assignment fails; it does not attempt to write a value through that address. To write a scalar target, explicitly select its dereferenced place. An Array right side through a pointer-to-Array instead copies elements into that exist |
| html/LMX_semantics_guide.en.md | 1103 | — | Variables follow one address-taking rule: `@ptr`, where `ptr :lmx @Struct`, and `@p` denote their respective variable places. `@Struct` denotes a directly named Structure itself. Postfix `@` dereferences: `@ptr@` returns ptr’s value and `@p@` returns p’s value. An already prepared pointer is passed  |
| html/LMX_semantics_guide.en.md | 1109 | — | Typed paths and dereferences can also select pointer and function-pointer places. |
| html/LMX_semantics_guide.en.md | 1111 | — | Compare `(s\p[1])@` and `((s\p)@)[1]`. The first selects element 1 and then dereferences it; the second dereferences the selected field p and then indexes the result. Parentheses preserve the order, and each needed result is obtained once. |
| html/LMX_semantics_guide.en.md | 1113 | — | A write through a pointer selects its dereferenced place: `(s\p\q)@ := 0`. `s\p\q := 0` assigns field q itself. [Paths](LMX_grammar.en.md#field-paths-and-updates). |
| html/LMX_semantics_guide.en.md | 1143 | — | An anonymous form creates an Array value; a named form also gives it a variable name. References to Model retain the same target. `[]@int` means an array of pointers to int, `@[]int` a pointer to an int array, `[][]int` an array with two axes, and `@@int` two pointer levels. In the following table,  |
| html/LMX_semantics_guide.en.md | 1634 | — | Trampoline first obtains its result, then the attached postfix `@` reads the returned typed record. A leading `\` selects lexical scope and does not dereference. |
| html/LMX_semantics_guide.en.md | 1659 | — | Array transport retains the distinction from [§6.2](#sized-array-declarations): `[]@int` specifies pointer elements, whereas `@[]int` specifies a pointer to an Array. In the first case, the elements themselves are addresses; in the second, one address supplies the whole existing Array. |
| html/LMX_semantics_guide.en.md | 1733 | — | - When the specified interval from dispatch elapses, the wait expires and `unanswered` handles the event. With a [timeout](reading/events-async.en.md#reading-example-events-async-timeout) of 500 ms a reply can still arrive after 512 ms. Expiry alone leaves the delivery route intact. |
| docs/DECISIONS.md | 248 | — | ### Явный путь пишет в выбранную цель: присваивание указателя меняет сам указатель, присваивание Array копирует элементы в имеющееся хранилище |
| docs/DECISIONS.md | 729 | — | **Правило.** Тип поля — адрес его описания; при поиске поля он один раз сравнивается с типом, которого требует место. Если типы разные, значение идёт по маршруту таблицы преобразований того актора, который исполняет код; таблица динамическая, у каждого актора своя. Нет маршрута — отказ с именем поля |
| docs/DECISIONS.md | 796 | — | <a id="attached-at-address-and-dereference"></a> |
| docs/DECISIONS.md | 812 | — | **Правило.** Имя массива не является его адресом. Входу-указателю передают `@b`; без `@` массив копируется во вход-массив, а входу-указателю в нём отказано на обеих дорогах. Слова автора: «адрес это адрес». |
| docs/DECISIONS.md | 1032 | — | **Правило.** `return: value` в корне даёт выходное значение. Без него считается последний выполненный оператор корня, если это выражение, чьё значение никто не взял, и у значения есть маршрут в `int`; иначе выходное значение равно 0. Присваивание, объявление, условие и переход без значения его не да |
| LMX_blog/2026-12-26-step-by-name-by-the-address-of-the-name.md | 48 | 2026-12-26 | Поэтому, если тип поля не совпал с заданным, маршрут преобразования выбирается при поиске, из таблицы того актора, который исполняет код, и действует, пока таблица не изменилась. Нет маршрута — отказ, в котором названы поле и оба типа. Преобразование «без потери» требуется только ко второму операнду |
| LMX_blog/2026-12-26-step-by-name-by-the-address-of-the-name.md | 60 | 2026-12-26 | Поиск поля выбирает по типу способ чтения и отказывает, только если значения получить нельзя: нет поля или нет маршрута. Значение он не проверяет. |
| provenance/semantics-sources/l1.txt | 10 | — | not a selected route. |
| provenance/semantics-sources/l1.txt | 384 | — | descriptors, models, operation tables, routes, messages, handlers, build |
| provenance/semantics-sources/l1.txt | 396 | — | that application endpoint with a REST route; an omitted endpoint means the |
| provenance/semantics-sources/l1.txt | 397 | — | current application. HTTP is the transport envelope. Routes are explicit |
| provenance/semantics-sources/l1.txt | 847 | — | C-machine compilation route is L2 -> L1 -> C99; direct L2 -> C99 generation |
| provenance/semantics-sources/l1.txt | 848 | — | is not permitted by this route. It must not inherit the old hosted |
| provenance/semantics-sources/l1.txt | 855 | — | an alternative low-level L2 route. See `include_languages/vm_porting_plan_en.txt` |
| provenance/semantics-sources/l1.txt | 1174 | — | child/payload pointers and node links remapped through a source-to-copy map |
| provenance/semantics-sources/l1.txt | 1330 | — | describes the call without exposing its implementation or the whole route to |
| provenance/semantics-sources/l1.txt | 1863 | — | pointers/node addresses and omitting ancestor copying is not merge. |
| provenance/semantics-sources/l1.txt | 3427 | — | route( i = 1, print(choose, hello), print(choose, world) ) |
| provenance/semantics-sources/l1.txt | 3441 | — | The names `selector`, `onTrue` and `onFalse` are not created by the parser alone. They are assigned by receiver-signature normalization for the active `route` receiver. The internal layout of the expression Structure is outside this structural-core document. |
| provenance/semantics-sources/l1.txt | 4893 | — | the entry's data pointer addresses the actual element backing. A Structure child |
| provenance/semantics-sources/l1.txt | 5030 | — | diagnostic`, `c99.ub.policy[c99.null-dereference] = diagnostic` or |
| provenance/semantics-sources/l1.txt | 7301 | — | possible future expression. An unknown route with an admitted signature is not |
| provenance/semantics-sources/l1.txt | 7568 | — | leafs   child pointer to an Array record describing `count` elements |
| provenance/semantics-sources/l1.txt | 7806 | — | cache, not a pointer-to-pointer layer, and not the element backing. A |
| provenance/semantics-sources/l1.txt | 8053 | — | returns. A caller cannot dereference the returned address. The same rule |
| provenance/semantics-sources/l1.txt | 8061 | — | Prefix `\p` on an already typed parameter address is ordinary C dereference; |
| provenance/semantics-sources/l1.txt | 8064 | — | it is not a universal prerequisite for dereferencing a typed raw pointer. |
| provenance/semantics-sources/l1.txt | 8292 | — | its data pointer addresses the language array's element backing (6.5). An Lmx |
| provenance/semantics-sources/l1.txt | 8356 | — | Structural traversal / dereference-like access uses backslash syntax: |
| provenance/semantics-sources/l1.txt | 8434 | — | textual route needs names. Full paths are never cached in Lmx nodes. |
| provenance/semantics-sources/l1.txt | 8446 | — | resolver from its supplied branch/root. The two routes must not be conflated. |
| provenance/semantics-sources/l1.txt | 10780 | — | explicit route, policy, evidence and provider Lmx values; |
| provenance/semantics-sources/l1.txt | 10789 | — | route and target selection |
| provenance/semantics-sources/l1.txt | 10790 | — | Follow a direct route/target link or perform explicit-root structural |
| provenance/semantics-sources/l1.txt | 10850 | — | -> explicit route/target selection |
| provenance/semantics-sources/l1.txt | 11081 | — | operation, route or authority decision was admitted. Its dependencies are |
| provenance/semantics-sources/l1.txt | 11263 | — | route: |
| provenance/semantics-sources/l1.txt | 11270 | — | end: route |
| provenance/semantics-sources/l1.txt | 11454 | — | An envelope can separate its service endpoint from its receiving route: |
| provenance/semantics-sources/l1.txt | 11457 | — | route    = "/inbox/save" |
| provenance/semantics-sources/l1.txt | 11461 | — | endpoint; neither an endpoint nor a route grants authority: |
| provenance/semantics-sources/l1.txt | 11464 | — | route: "/inbox/save" |
| provenance/semantics-sources/l1.txt | 11472 | — | route: "/reports/process" |
| provenance/semantics-sources/l1.txt | 11561 | — | A Message is a root and its reachable Lmx graph. Envelope fields, routes, |
| provenance/semantics-sources/l1.txt | 11599 | — | router is itself a Message, not a substitute for parent-owned scheduling. |
| provenance/semantics-sources/l1.txt | 11888 | — | -> explicit route/target link or explicit-root lookup |
| provenance/semantics-sources/l1.txt | 11912 | — | Inbox, outbox, route and generator data may be graph nodes or infrastructure |
| provenance/semantics-sources/l1.txt | 11951 | — | Its child/payload pointers and node links are rewritten through the copy map; |
| provenance/semantics-sources/l1.txt | 12420 | — | a FIFO inbox, locally by route or remotely by HTTP POST (`application/lmx`). |
| provenance/semantics-sources/l1.txt | 12579 | — | notifications require explicit ownership and communication routes. Their exact |
| provenance/semantics-sources/l1.txt | 12877 | — | reservation or second admission route is required for this concurrent writing. |
| provenance/semantics-sources/l1.txt | 13057 | — | refusing an unknown address with a status rather than dereferencing it, |
| provenance/semantics-sources/l1.txt | 13061 | — | No route is computed and nothing is checked before a send: the sender |
| provenance/semantics-sources/l1.txt | 14181 | — | -> route table lookup |
| provenance/semantics-sources/l1.txt | 14188 | — | The route map is an ordinary explicitly configured value, commonly a Table. |
| provenance/semantics-sources/l1.txt | 14192 | — | MessageAddress.route`. A remote sender posts the complete LMX Message document |
| provenance/semantics-sources/l1.txt | 14193 | — | as the request body. The receiving application resolves only the route part in |
| provenance/semantics-sources/l1.txt | 14194 | — | its local route table. An HTTP route never names an OS worker or exposes a raw |
| provenance/semantics-sources/l1.txt | 14694 | — | L2 -> Translator-L2 -> L1 -> Translator-L1 -> C99 -> target toolchain route. |
| provenance/semantics-sources/l1.txt | 14784 | — | `^`  is not pointer dereference and is not a field-follow marker. |
| provenance/semantics-sources/l1.txt | 14872 | — | admitted address-depth type for pointer elements. The optional `const` wrapper |
| provenance/semantics-sources/l1.txt | 15231 | — | address-of and `\expr` lowers to raw load/dereference when it is not a |
| provenance/semantics-sources/l1.txt | 16227 | — | generated code dereferences it directly instead of re-selecting the field on |
| provenance/semantics-sources/l1.txt | 16229 | — | contract it was built under, and reads through it remain ordinary explicit-path |
| provenance/semantics-sources/l1.txt | 16263 | — | Unknown implementation or expression-selected route is not an unknown call |
| provenance/semantics-sources/l1.txt | 16377 | — | is activation/Message-owned. setjmp/longjmp is the diagnostic assert route. |
| provenance/semantics-sources/older.txt | 10 | — | not a selected route. |
| provenance/semantics-sources/older.txt | 384 | — | descriptors, models, operation tables, routes, messages, handlers, build |
| provenance/semantics-sources/older.txt | 396 | — | that application endpoint with a REST route; an omitted endpoint means the |
| provenance/semantics-sources/older.txt | 397 | — | current application. HTTP is the transport envelope. Routes are explicit |
| provenance/semantics-sources/older.txt | 847 | — | C-machine compilation route is L2 -> L1 -> C99; direct L2 -> C99 generation |
| provenance/semantics-sources/older.txt | 848 | — | is not permitted by this route. It must not inherit the old hosted |
| provenance/semantics-sources/older.txt | 855 | — | an alternative low-level L2 route. See `include_languages/vm_porting_plan_en.txt` |
| provenance/semantics-sources/older.txt | 1096 | — | child/payload pointers and node links remapped through a source-to-copy map |
| provenance/semantics-sources/older.txt | 1197 | — | describes the call without exposing its implementation or the whole route to |
| provenance/semantics-sources/older.txt | 1730 | — | pointers/node addresses and omitting ancestor copying is not merge. |
| provenance/semantics-sources/older.txt | 3294 | — | route( i = 1, print(choose, hello), print(choose, world) ) |
| provenance/semantics-sources/older.txt | 3308 | — | The names `selector`, `onTrue` and `onFalse` are not created by the parser alone. They are assigned by receiver-signature normalization for the active `route` receiver. The internal layout of the expression Structure is outside this structural-core document. |
| provenance/semantics-sources/older.txt | 4750 | — | the entry's data pointer addresses the actual element backing. A Structure child |
| provenance/semantics-sources/older.txt | 4887 | — | diagnostic`, `c99.ub.policy[c99.null-dereference] = diagnostic` or |
| provenance/semantics-sources/older.txt | 7158 | — | possible future expression. An unknown route with an admitted signature is not |
| provenance/semantics-sources/older.txt | 7425 | — | leafs   child pointer to an Array record describing `count` elements |
| provenance/semantics-sources/older.txt | 7663 | — | cache, not a pointer-to-pointer layer, and not the element backing. A |
| provenance/semantics-sources/older.txt | 7910 | — | returns. A caller cannot dereference the returned address. The same rule |
| provenance/semantics-sources/older.txt | 7918 | — | Prefix `\p` on an already typed parameter address is ordinary C dereference; |
| provenance/semantics-sources/older.txt | 7921 | — | it is not a universal prerequisite for dereferencing a typed raw pointer. |
| provenance/semantics-sources/older.txt | 8149 | — | its data pointer addresses the language array's element backing (6.5). An Lmx |
| provenance/semantics-sources/older.txt | 8213 | — | Structural traversal / dereference-like access uses backslash syntax: |
| provenance/semantics-sources/older.txt | 8291 | — | textual route needs names. Full paths are never cached in Lmx nodes. |
| provenance/semantics-sources/older.txt | 8303 | — | resolver from its supplied branch/root. The two routes must not be conflated. |
| provenance/semantics-sources/older.txt | 10637 | — | explicit route, policy, evidence and provider Lmx values; |
| provenance/semantics-sources/older.txt | 10646 | — | route and target selection |
| provenance/semantics-sources/older.txt | 10647 | — | Follow a direct route/target link or perform explicit-root structural |
| provenance/semantics-sources/older.txt | 10707 | — | -> explicit route/target selection |
| provenance/semantics-sources/older.txt | 10938 | — | operation, route or authority decision was admitted. Its dependencies are |
| provenance/semantics-sources/older.txt | 11120 | — | route: |
| provenance/semantics-sources/older.txt | 11127 | — | end: route |
| provenance/semantics-sources/older.txt | 11311 | — | An envelope can separate its service endpoint from its receiving route: |
| provenance/semantics-sources/older.txt | 11314 | — | route    = "/inbox/save" |
| provenance/semantics-sources/older.txt | 11318 | — | endpoint; neither an endpoint nor a route grants authority: |
| provenance/semantics-sources/older.txt | 11321 | — | route: "/inbox/save" |
| provenance/semantics-sources/older.txt | 11329 | — | route: "/reports/process" |
| provenance/semantics-sources/older.txt | 11418 | — | A Message is a root and its reachable Lmx graph. Envelope fields, routes, |
| provenance/semantics-sources/older.txt | 11456 | — | router is itself a Message, not a substitute for parent-owned scheduling. |
| provenance/semantics-sources/older.txt | 11586 | — | -> explicit route/target link or explicit-root lookup |
| provenance/semantics-sources/older.txt | 11610 | — | Inbox, outbox, route and generator data may be graph nodes or infrastructure |
| provenance/semantics-sources/older.txt | 11649 | — | Its child/payload pointers and node links are rewritten through the copy map; |
| provenance/semantics-sources/older.txt | 12118 | — | a FIFO inbox, locally by route or remotely by HTTP POST (`application/lmx`). |
| provenance/semantics-sources/older.txt | 12274 | — | notifications require explicit ownership and communication routes. Their exact |
| provenance/semantics-sources/older.txt | 12472 | — | reservation or second admission route is required for this concurrent writing. |
| provenance/semantics-sources/older.txt | 13629 | — | -> route table lookup |
| provenance/semantics-sources/older.txt | 13636 | — | The route map is an ordinary explicitly configured value, commonly a Table. |
| provenance/semantics-sources/older.txt | 13640 | — | MessageAddress.route`. A remote sender posts the complete LMX Message document |
| provenance/semantics-sources/older.txt | 13641 | — | as the request body. The receiving application resolves only the route part in |
| provenance/semantics-sources/older.txt | 13642 | — | its local route table. An HTTP route never names an OS worker or exposes a raw |
| provenance/semantics-sources/older.txt | 14142 | — | L2 -> Translator-L2 -> L1 -> Translator-L1 -> C99 -> target toolchain route. |
| provenance/semantics-sources/older.txt | 14232 | — | `^`  is not pointer dereference and is not a field-follow marker. |
| provenance/semantics-sources/older.txt | 14320 | — | admitted address-depth type for pointer elements. The optional `const` wrapper |
| provenance/semantics-sources/older.txt | 14679 | — | address-of and `\expr` lowers to raw load/dereference when it is not a |
| provenance/semantics-sources/older.txt | 15664 | — | generated code dereferences it directly instead of re-selecting the field on |
| provenance/semantics-sources/older.txt | 15666 | — | contract it was built under, and reads through it remain ordinary explicit-path |
| provenance/semantics-sources/older.txt | 15700 | — | Unknown implementation or expression-selected route is not an unknown call |
| provenance/semantics-sources/older.txt | 15814 | — | is activation/Message-owned. setjmp/longjmp is the diagnostic assert route. |
| dev/k3-actors/fable/ACTOR-MAP-20261218.md | 391 | 20261218 | ## 6a. How a program starts (for R0 of the new route; accepted by the lead, 18 December) |
| dev/k3-actors/fable/ACTOR-MAP-20261218.md | 448 | 20261218 | graph and waits for R0 in the new route. Kernel methods with module-level places get locals or arguments instead, |
| dev/k3-actors/fable/AFTER-REMOVAL-20261222.md | 117 | 20261222 | brackets and the address go): `to_codex.md` (79 lines), `to_openrouter.md:26`, `to_sol.archive-2026-12-03.md`, |
| dev/k3-actors/fable/ARENA-RECORDS-BY-KIND-20261228.md | 127 | 20261228 | `address → name` арены. В `storage` S находится указатель на значение; промежуточного поля `int` нет.»; :320 — «содержащий |
| dev/k3-actors/fable/ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md | 275 | 20261223 | and the caller writes `@A` («адрес это адрес», the author, 25 December). |
| dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md | 189 | 20261228 | **Why it could not simply be routed** (its header: «These are source algorithms over checked contexts, not an implemented host |
| dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md | 212 | 20261228 | ## The route to the draft's executors is the bridge, not the kernel (28 December, late; asked by examples; D, mine) |
| dev/k3-actors/fable/ARRAY-OPERATORS-20261228.md | 217 | 20261228 | **It does not reach them.** The draft's own route: the operation's row is a library method named by the sign (the book names it |
| dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md | 137 | 20261220 | the new route (the lead, section 5). |
| dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md | 139 | 20261220 | **Five bridges carry all of it (D).** A bridge is a place where a file of the new route calls a group of the old one. |
| dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md | 240 | 20261220 | a name of the new route. |
| dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md | 292 | 20261220 | **Table 2, the service.** Six files of `tools/lmx_dev` stand on the bootstrap: `new_sources.py` (the route of the |
| dev/k3-actors/fable/BUILD-TOOL-20261218.md | 83 | 20261218 | "the seed is the C snapshot of generation 2" (`CORE.md:237`). Sonnet's flat route prints one unit as the closure |
| dev/k3-actors/fable/BUILD-TOOL-20261218.md | 139 | 20261218 | \| The flat node with the reserve in an arena table \| The base self-checks built by the new route: `tests/physical.lm2:17` (the size and alignment of the node) and the reserves in the arena's roots (`arrays.lm2:260`, `roots\reserves`). Haiku's answer will name the cases. \| |
| dev/k3-actors/fable/BUILD-TOOL-20261218.md | 150 | 20261218 | - **The product:** for the first self-translation ONE C unit, the closure of the program's entry, as the flat route |
| dev/k3-actors/fable/C-VARIADIC-ADAPTER-20261227.md | 16 | 20261227 | pointers to typed Structures. Its native specialization reads the elements in order and forms the finite C |
| dev/k3-actors/fable/C-VARIADIC-ADAPTER-20261227.md | 36 | 20261227 | of the actor that runs the code, after C's default promotions; where there is no route (`%s` given an `int`) |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 557 | 20261224 | statements. I had read `chosen(…)` in the walk and not the dereference after it. |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 660 | 20261224 | as they already treat a pointer stored at run (copy_path_stored); an element of an Array that can be resized |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 701 | 20261224 | - **Q2:** `copy` does nothing to the pointer record (:2418 «`copy` preserves target-record addresses»): new slots, |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1628 | 20261224 | - the conversion of a found value is a ROUTE of the conversion table of the actor that runs the code — :247 «To |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1629 | 20261224 | convert a primitive, a method uses a permitted route from its actor's conversion table. Without such a route, the |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1630 | 20261224 | conversion is rejected … A cached route must retain the same selection»; the guide 8.2 «Each actor has its own |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1634 | 20261224 | - machine code is shared by actors and the table is the actor's: the route cannot be chosen at translation. It is |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1637 | 20261224 | descriptor (conversion_table.lm2, head). No route, or a forbidden pair: the failure by words. |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1638 | 20261224 | - the table changes while running: the kept route holds only while the table is unchanged (the site keeps what the |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1657 | 20261224 | arithmetic is written. With the same TYPE no route of the conversion table is asked. |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1659 | 20261224 | the same TYPE a plain load, a kept route, or the failure. |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1726 | 20261224 | chosen by the address of its TYPE (the same, or a route of the actor's table). That is the choice of the |
| dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md | 1728 | 20261224 | - the access fails only where no value can be produced at all (no field, no route); it checks nothing about values |
| dev/k3-actors/fable/COPIED-METHOD-ROW-20261227.md | 252 | 20261227 | actor needs — its own address, the screen, the keyboard, the journal, the route — by the first letter |
| dev/k3-actors/fable/COPIED-METHOD-ROW-20261227.md | 293 | 20261227 | `Painter` names `Route`, `StepInput`, `KeyInput`, `EscapeRule` (`partial(@(EscapeRule\handle) …)`, :360), `Keyboard` |
| dev/k3-actors/fable/DEBUG-STAND-AND-STEP-20261227.md | 141 | 20261227 | changed. The debugger adds no check of its own. Between integer types the built-in route keeps the low bits and |
| dev/k3-actors/fable/DEBUG-STAND-AND-STEP-20261227.md | 142 | 20261227 | does not fail (the book, 2.6: 300 into a `char` is 44); where the table has no route the write is refused by |
| dev/k3-actors/fable/DEBUG-STAND-AND-STEP-20261227.md | 278 | 20261227 | 4. **The reply** goes by the ask's ordinary `answer` route and is the Structure of section 5; it leaves when the call |
| dev/k3-actors/fable/DEBUG-STAND-AND-STEP-20261227.md | 291 | 20261227 | refused («no route from a written number with a fraction to int»). My check 6 and row 4 said that 300 into a `char` |
| dev/k3-actors/fable/DECIMAL-IS-A-SYSTEM-TYPE-20261223.md | 72 | 20261223 | A fault against :229: «To convert a primitive, a method uses a permitted route from its actor's conversion table. |
| dev/k3-actors/fable/DECIMAL-IS-A-SYSTEM-TYPE-20261223.md | 73 | 20261223 | Without such a route, the conversion is rejected». The condition should be «two primitive TYPEs that differ», not |
| dev/k3-actors/fable/DECISIONS-FORM-20261226.md | 69 | 20261226 | - «Правило одной фразой» в таблице пишется так, чтобы его можно было прочесть без записи. Не «автор уточнил поведение `until`», а «`until` — отдельный блок; тело к нему прицепляет потребитель». |
| dev/k3-actors/fable/EXPECTED-E4-E6-20261218.md | 84 | 20261218 | P1, a sibling reads through an omitted formal: |
| dev/k3-actors/fable/FILE-TO-COMPONENT-20261221.md | 319 | 20261221 | `installed`, `comment_at`, `pointer_source_offset`, `copy_payload_diagnostic`, `grown`). Nineteen of them are called |
| dev/k3-actors/fable/FILE-TO-COMPONENT-20261221.md | 332 | 20261221 | \| `flat_driver`, `flat_unit_probe`, `forms`, `recipe`, the ten `l1_*` tests, `l1_two_routes` \| one of the three groups by name; I did not open each line, a comment may be among them \| |
| dev/k3-actors/fable/FIRST-BUILD-20261222.md | 348 | 20261222 | `html/LMX_semantics.en.md` :229 «To convert a primitive, a method uses a permitted route from its actor's |
| dev/k3-actors/fable/FIRST-BUILD-20261222.md | 349 | 20261222 | conversion table. Without such a route, the conversion is rejected. An argument is converted to the input type |
| dev/k3-actors/fable/FIRST-BUILD-20261222.md | 353 | 20261222 | translator asks it for the route from the actual's TYPE to the input's TYPE; where the answer is known when the |
| dev/k3-actors/fable/FIRST-BUILD-20261222.md | 443 | 20261222 | - The builder's record for `link :@Model 0` and the refusal of a call with no conversion route |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 34 | 20261218 | \| A2 \| R0 under the stub, with the graph pointer in a local. \| "R0 is the root method of an L3 Thread under the supervising stub: it has no DATA and no user arguments, and the pointer to the graph is its local." (`CORE.md:66`). It is also an acceptance condition: "a running program that is the graph |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 58 | 20261218 | \| C3 \| The unit: one C function per method, and nothing that builds or mirrors the graph. \| "The generated C holds one function per method […] It never contains code that creates, checks and links graph nodes one by one, and no static mirror of the graph" (`CORE.md:804-806`) \| Reused unchanged by th |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 69 | 20261218 | \| The native table and the general entry by a node \| Sonnet: the registration and the entry descriptors are "used only to reach a method by a descriptor (calls through a pointer, mail, the interpreter bridge); the flat route has no such need yet". R0 needs them neither (section 3b). \| `CORE.md:203-2 |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 90 | 20261218 | 3. **What of the bootstrap's output has no writer in the new route.** See section 3a. By G3 and G5 every piece |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 102 | 20261218 | \| Piece (where the bootstrap prints it) \| Used by a kernel program while it runs \| The same work in the kernel's LMX \| In the new route \| |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 106 | 20261218 | \| The context: `lm_context_init` (`runtime.py:551`), `Ctx *lm_e`, frame records, `LmEntry_…` wrappers \| Every method of the old path receives it. \| — \| Does not exist: the functions of the flat route take their DATA as parameters and call one another directly (measured, S162–S183). \| |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 133 | 20261218 | **Does a program of the new route need a TypeRef at run time?** By the documents a TypeRef stands only before the |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 148 | 20261218 | **Recommendation.** The unit of the new route prints no TYPE static. Of the four uses, 1 and 4 go with the graph |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 152 | 20261218 | TypeRef, so each is C storage of its element type. What the flat route writes for them today I have not read; it |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 234 | 20261218 | - What the new route must print: ONE C function `main` with `argc` and `argv`, generated by the general path from |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 248 | 20261218 | program USES stays on this list as a missing writer of the new route (section 2, and question 3). |
| dev/k3-actors/fable/FIRST-SELF-TRANSLATION-20261218.md | 267 | 20261218 | \| 7 \| The gates E1 to E8: the test natives of E4 and E6 built by the new route; generation 1 translates to generation 2, generation 2 to generation 3; the C texts compared, in two build directories, on WSL. \| Needs the tool. \| `tests/physical.lm2`, `names_index.lm2`, `arrays.lm2`, `places.lm2` exist |
| dev/k3-actors/fable/FORMER-TREES-20261221.md | 156 | 20261221 | `.gitignore:9`, `to_codex.md`, `to_openrouter.md`, `dev/README.md`; for `dev/l1src_sandbox` |
| dev/k3-actors/fable/FXKERNEL-CONTRACT-PARTIAL-20261225.md | 93 | 20261225 | integer given to a `@` input is — the table of admission, not read by me; by the author's «адрес это адрес» no |
| dev/k3-actors/fable/GENERATIONS-20261219.md | 55 | 20261219 | `int main(void)`). So generation 1 cannot receive its launch values as the stub of the new route gives them, and |
| dev/k3-actors/fable/GENERATIONS-20261219.md | 70 | 20261219 | R0", `CORE.md:252-254`), which the new route writes. |
| dev/k3-actors/fable/INCLUDE-IS-A-PACKAGE-20261224.md | 247 | 20261224 | directory (`MixDirectory`), exchange (`MixExchange`), fields (`MixWire`), peer, receipts (`MixReceipts`), route |
| dev/k3-actors/fable/INCLUDE-IS-A-PACKAGE-20261224.md | 248 | 20261224 | (`MixRoute`), store (`MixData`, `MixStore`). «One file a package» (settled for `number`) would break the author's |
| dev/k3-actors/fable/ITERATE-SUPPLIED-CODE-20261224.md | 102 | 20261224 | as a call through the pointer. So no typing or printing of a call through a bare `@` exists today, and the one |
| dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md | 396 | 20261223 | permitted route from its actor's conversion table. Without such a route, the conversion is rejected»; the author, |
| dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md | 398 | 20261223 | receiving TYPE asks the route; the library authors the rows with their converters. His three proposals are the |
| dev/k3-actors/fable/ORACLE-OPERATIONS-20261222.md | 241 | 20261222 | \| 926 \| `n :int 0 ⏎ p@ := m` \| graph \| «attached postfix `x@` dereferences» (grammar :152), head `var@` (:743); the assignment takes it as its left operand (the accepted op_dereference_assign); two lines of one level are two fields; the declaration is finished (semantics :692 of docs/spec) \| |
| dev/k3-actors/fable/ORACLE-PATHS-20261222.md | 1 | 20261222 | # The oracle for addresses, dereferences and paths: the sentence behind each record (fable_pc, 22 December 2026) |
| dev/k3-actors/fable/ORACLE-PATHS-20261222.md | 24 | 20261222 | \| 241 \| `x: 1@` \| «attached postfix `x@` dereferences» (grammar :152); the head is the name of the form, `var@` (:743); a number is an operand like any other \| |
| dev/k3-actors/fable/P0-COLON-EXPECTED-20261222.md | 329 | 20261222 | `var@` for the postfix dereference». An index after an expression that is no plain name is a postfix form of that |
| dev/k3-actors/fable/POST-AND-THREAD-READING-20261223.md | 84 | 20261223 | 15.11.1: «Before sending, arguments, signatures, result routes to answer and declared exits are checked»; the |
| dev/k3-actors/fable/POST-AND-THREAD-READING-20261223.md | 134 | 20261223 | neither cancels work, deletes routes, suppresses a late answer, nor releases a live arena». |
| dev/k3-actors/fable/PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md | 98 | 20261223 | probe's line, so that route is not shown. |
| dev/k3-actors/fable/READER-FORMS-20261222.md | 176 | 20261222 | \| R7 \| `x: x@y` (**`a\@b` taken out on 24 December, see below the table**) \| a word stands glued after a postfix `@`, as in R5 \| «Attached prefix `@x` takes an address; attached postfix `x@` dereferences» (`G:152`); to address a path, `@(S\field)` (`G:745`). **D** \| 2 \| |
| dev/k3-actors/fable/READER-FORMS-20261222.md | 294 | 20261222 | \| `p@` (11), `1@` \| 12 \| the dereference fused \| the same sentence: `frame head="var@"` (the accepted `op_dereference`) \| |
| dev/k3-actors/fable/READER-FORMS-20261222.md | 309 | 20261222 | So after the two slices in hand, the kinds left are three: the address and the dereference fused with a word (28 |
| dev/k3-actors/fable/READER-FORMS-20261222.md | 677 | 20261222 | By the corrected rule a group glued behind a dereference (`p@(1)`) is a call of what `p` points to, not 18 (**D**). |
| dev/k3-actors/fable/SHARED-REFERENCES-IN-SAVED-TEXT-20261223.md | 133 | 20261223 | A prefix `@` binds before `\`: `@Root\B` is `(@Root)\B`. The grammar, 6.1: «To dereference the whole selected |
| dev/k3-actors/fable/SILENT-LOSSES-20261220.md | 86 | 20261220 | `.0` follow the TYPE of the literal, and `[0]` is the dereference of C (the lead). `0` for a zero pointer is the |
| dev/k3-actors/fable/SLJIT-RUNTIME-BACKEND-20261223.md | 106 | 20261223 | Whether the walk hands L1 as a graph without its text (the two routes of L1 reading: Opus's). Registers against the |
| dev/k3-actors/fable/START-OF-THE-TOOL-20261223.md | 133 | 20261223 | writes the table. A second worker in an arena whose owner goes on working is a fault of the route, not something |
| dev/k3-actors/fable/STRUCTURE-AND-MODEL-20261225.md | 9 | 20261225 | walk.lm2 :964-965 (the invariant), :998-1012 (`state_layout_to_int\differs`), :4589-4598 (the route into `@Model`), |
| dev/k3-actors/fable/STRUCTURE-AND-MODEL-20261225.md | 33 | 20261225 | route into such a place asks `differs(required, pointee) = 0` (:4598); `admits` asks that the Model of the value's |
| dev/k3-actors/fable/STRUCTURE-AND-MODEL-20261225.md | 119 | 20261225 | leaned on the equal COUNT does: a Structure assigned whole through the pointer, a copy into an element of an Array |
| dev/k3-actors/fable/THE-START-20261224.md | 158 | 20261224 | it (the book 15.5.2 has no registry: «There is no global … shared mutable Message registry … A router is another |
| dev/k3-actors/fable/THE-START-20261224.md | 211 | 20261224 | mutable Message registry, or global management lock. A router is another Message with its own state. R0 … has no |
| dev/k3-actors/fable/THREAD-OF-A-PROGRAM-20261223.md | 293 | 20261223 | when the original letter is sent. Expiry alone neither cancels work, deletes routes, suppresses a late answer, nor |
| dev/k3-actors/fable/TYPE-NAME-ONE-LOOKUP-20261223.md | 104 | 20261223 | 11: «the conversion table has no route from the TYPE of the value to the TYPE of the place» and «the kernel of the |
| dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md | 33 | 20261218 | ## The main finding: both halves exist, and nothing joins them in the new route |
| dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md | 41 | 20261218 | 3. **The flat route uses neither half's input.** Its declarations root is the fixed text |
| dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md | 94 | 20261218 | \| The declarations root of the flat route \| The fixed text `include: "<stddef.h>"` (`tests/flat_unit_probe.lm2:57`) \| This is what item 2 replaces. \| |
| dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md | 104 | 20261218 | unit of the new route carries it. The foreign-scalar assertion of §21 is the nearest rule, and it covers a |
| dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md | 121 | 20261218 | So that they can be called from the new route without the rest of `LowerPlan`: |
| dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md | 132 | 20261218 | the parents: no log of Binding. In the new route the list is the methods the walk wrote. |
| dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md | 341 | 20261218 | \| `lmx_callback_done`, `lmx_callback_release` \| none in the new route; as L1 text in a literal of the old lowering, `lower_callback.lm2:34-54` \| `runtime.py:736`, `:778`: C functions with bodies \| |
| dev/k3-actors/fable/UNIT-DECLARATIONS-20261218.md | 370 | 20261218 | more thing written by hand (section 3), and the one of them that a unit of the new route cannot leave out. |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 78 | 20261222 | \| `constant_written` \| a write to, or an address of, a place of a group of literal values: «An explicit path selects a place of the clean graph» (CORE); the flat route folded the place to its literal \| |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 81 | 20261222 | \| `array` (4), `sign` (4), `lmx` (3), `dereference`, `conditional`, `arms` \| an operation over Arrays (elementwise), the slice assignment `.:`, the power, the signature `::`, the prefix backslash, an operation over Structures, the conditional in the old text route. **To read for `lmx` and `arms`:**  |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 85 | 20261222 | \| `path_use` (2), `path_step` (2), `path_level`, `path_other`, `path_end`, `path_noname`, `structure`, `flat_name`, `hidden_foreign_type` \| steps of a path the flat route does not write; a place of an outer group; a value of a Structure TYPE going on into an operation \| |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 90 | 20261222 | \| `operand_float`, `operand_integer`, `operand_row`, `operand_literal`, `operand_form`, `operand_field`, `statement_literal`, `statement_field`, `statement_word`, `operand_noname_*` (5), `record_text`, `condition`, `return_values` \| numbers and literals of rows the text route does not write; a state |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 186 | 20261222 | spelling for the cast the text route writes. A note: «an Array whose element TYPE the text route cannot spell». |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 322 | 20261222 | **`take\go("text")` into `x :int` in native L2.** The compilation owes the refusal as the absence of a route in |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 323 | 20261222 | the conversion table: :229 («Without such a route, the conversion is rejected»), :1712 («A statically known |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 410 | 20261222 | The walk's «flat route» (`kernel/walk.lm2` :7374-7387) prints the literal for a path to a place of a group of |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 424 | 20261222 | number, a store into it is refused by rule; the flat route still stands; the seed is refreshed. (ii) The kernel's |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 425 | 20261222 | groups of codes are marked `immutable`. (iii) The flat route and `constant_written` leave; every other place is read |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 1119 | 20261222 | held by its address as every slot holds a child; `[]@Model` has a pointer as its element, a place that can be turned. |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 1340 | 20261222 | the mechanism («Without such a route, the conversion is rejected»); :237 («keeps the low bits») is between integer |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 1526 | 20261222 | red — root_block_length: 11 «no route … in RootBlockLength\H» before the expected 15. My reading, to be checked by |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2068 | 20261222 | `satisfies`. Divergence for the list: an int VARIABLE into a pointer input is refused (11, «no route») while a |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2396 | 20261222 | that value has a route to `int` in the table of the root's actor; else 0. |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2401 | 20261222 | to the author as a consequence he may overrule. A callee with no result, or a value with no route to `int` |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2497 | 20261222 | the row's own citation («the dereference binds before `\`») speaks of `p@\x`. And :1976 excludes it: an Array |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2498 | 20261222 | pointer indexed gives the element, not the Array. |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2517 | 20261222 | ordinary words of admission (no route from `@` to int in the actor's table); the value is `x :int b[1]@`, 4. |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2526 | 20261222 | machine cast, not a route of the actor's table (a `cast:` is not an admission). Both roads 7. |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2544 | 20261222 | - Through a bare `@` it is never pointer arithmetic: a bare `@` has no size of an element to step by. Arithmetic |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2548 | 20261222 | p[i]` over an Array of int is the element; over a Structure it is refused, an address has no route to an int; |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2605 | 20261222 | with its TYPE; the value is admitted into it by the route of the table of the actor that runs the code, for the |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2607 | 20261222 | there is no route the store is refused by words at run. Never a store of the value's bytes into a field of |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 2656 | 20261222 | indexed and a callable pointer can be called … Access through the pointer preserves the target's type and group |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 3069 | 20261222 | принимающему договору»; it is a route of the actor's table. The rows `view_slots` (98) and `interpreter_slot_view` |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 3114 | 20261222 | has no route from the TYPE of the value to the TYPE of the result»); the translator says the same instead of a cut |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 3115 | 20261222 | or of C that does not compile (section 37: no sentence wants a route from an address to `int`; a translator never |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 3187 | 20261222 | - The stub makes the system's code of that value by the clause that stands: the value where it has a route to |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 3195 | 20261222 | declaration, a condition, a bare `return` or another transfer supplies none. A value that has no route to `int` |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 3440 | 20261222 | position; a primitive agrees by its base TYPE, with no route of the conversion table (else an `int` would fit a |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 3642 | 20261222 | The rule is the author's of 25 December («адрес это адрес»; DECISIONS «array-address-is-written»; semantics 12.1.3 :2139). mac-finder's |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 4052 | 20261222 | No mend of the thirteen lines, no refusal. «Адрес это адрес» (25 December) is about an Array given to a pointer input. |
| dev/k3-actors/fable/WALK-NOTES-20261222.md | 4183 | 20261222 | through the pointer nor keeps it); not remade in 232, a plan line with a count. Not read: walk.lm2 :38233, the library's |

## Что не найдено

- Прямой фразы «`p := u` с `p :[2]int`, `u :@[]int` копирует элементы» или «`p := @a` отвергается» в книгах не найдено; это решение не записано ни в одной книге из списка.
- Вопрос «обязателен ли `@` при чтении через указатель» в найденных книжных строках прямым ответом не закрыт; ближайшее — DECISIONS:812 (для входов).
- Часть Б (счёт присваиваний `X := имя` без `@` при указателе) — в отдельном .tsv после сдачи этой части.

## Часть Б — счёт по написанному (грубо)

Таблица: POINTER-READ-WITHOUT-AT-20261228.tsv — первые 200 строк из общего числа. Метод грубый: имена с типом указателя (`:@…`) и без него собираются по всему файлу (не по методу), затем ищутся `X := имя` и `X :T имя`, где `имя` объявлен с `@` и `X` объявлен без `@`. Поэтому число завышено: одно имя может быть объявлено по-разному в разных методах одного файла.

Общее число таких строк по папкам (до отбора первых 200):
- lmx-dev/kernel-3/kernel — **1505**
- lmx-dev/kernel-3/tests — **161**
- lmx-dev/libraries — **9**
- docs/spec/patterns — **175**
- html/ (примеры) — **1**

В таблице поле `left_TYPE` — тип левого места, `right_TYPE` — тип правого (как объявлены в файле). Не проверено по смыслу, по методам и по семантике присваивания — это следующий шаг.
