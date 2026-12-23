# Общие операции, единые имена и профили данных

Нормативный контракт: каждая применимая операция стандартной библиотеки имеет ресиверную и операндную формы под одним каноническим именем. Они используют общий алгоритм, действительные аргументные роли, полный результат и конечный договор ошибок.

Ниже показано, как общие построители, сравнение и шаблоны Pattern работают с разными профилями данных. Определения из общей библиотеки связывают две формы вызова с одним алгоритмом.

Связанные разделы: [монадические операции](MONADIC_OPERATIONS.md), [общее равенство](GENERIC_EQUALITY.md), [формы всех операций](OPERATION_FORMS.md). Последний раздел распространяет аудит также на типообъявляющие, управляющие и системные ресиверы; существующий P0 уже допускает их в Expression.

## 1. Обязательные правила

У каждой операции одно основное имя. Обычная запись `name(a b)` и операндная `a name b` используют один алгоритм и сохраняют типы, порядок эффектов, результат и описание возможных ошибок `throws`. Если две формы по-разному размещают аргументы, это различие обрабатывает общий адаптер вызова.

«Для всех типов» означает все значения, для которых определён договор операции. Общий обход сохраняет тип пользовательского элемента. Например, целочисленное деление работает в своей числовой области, а декодирование текста — по выбранному текстовому профилю. Индекс типа `int` не делает элемент последовательности целым числом.

Аргументы имеют разные роли. Операция может принимать значение, место для записи, имя объявления, описание типа или невычисленное тело. Вторая форма вызова сохраняет эту роль: объявление типа не становится обычным вычислением значения. Ссылка на типизированную запись также отличается от самого значения, поэтому `value :@` не означает универсальное хранилище любого типа.

Новые словесные имена записываются в `lowerCamelCase`, с предпочтением понятному имени операции. Существующие символьные имена сохраняются; точный идентификатор в обратных кавычках имеет собственный ключ. Для монадической композиции используется `bind`. Старые имена остаются только в описании миграции, без дополнительных вызываемых алиасов.

Общими остаются оба уровня: алгоритм в библиотеке и адаптер формы вызова. Поэтому примеры пользуются готовой операцией, а не повторяют её тело. Структурные шаблоны, связывание через `context` и доступные преобразования сохраняют обычные правила LMX.

## 2. Общие механизмы и исходная инвентаризация

Историческое состояние в этом подразделе объясняет происхождение унификации. Окончательные публичные имена и их договоры установлены далее и в [текущем каталоге](patterns/LMX_Fn_Receivers/CATALOG.md); прежние экспорты не являются действующим API.

| Область | Проверенное состояние | Изменение |
| --- | --- | --- |
| Монады | Обычные `bind`, `bindResult`, `flatMap` есть в обеих версиях. В старом примере 091 есть инфиксный `MaybeOps\bind`. | Единое семейство `bind`; код и миграция в разделе монадических операций. |
| Общий переход к операнду | `FxAsOperand\asOperand` уже существует в [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx). | Регистрировать подходящий исходный метод; переиспользовать адаптер только для действительной переупаковки аргументов и depth. |
| Pattern | `then` уже вызывает последовательную композицию; примитивы и источники ограничены текстом. | Одна общая композиция для любых допустимых Pattern; обе формы назвать `then`. |
| Подготовка значения | `FxCaptureOne`, `FxRecordOperands\record`, `FxBuild`, `FxSignatures` уже есть. | Общий адаптивный вход из раздела монадических операций. |
| Рефлексия | `type(x)`, `type@(p)`, `types`, `names`, `signature`, `signatureTypes`. | Различать тип переменной, тип конечного объекта, вектор типов полей и сигнатуру. |
| Публичный `type` | В проверенных `src/public.lmx` и каталоге обеих версий не найден. | Это добавляемый вход, а не утверждение о ранее готовой функции. |
| Сигнатуры | `Name :: DATA` уже обозначает именованную сигнатуру; `signatureTypes` строит описание по TYPE-токенам. | Не менять смысл `::`. Добавить короткую ориентацию «вход `->` результат», переиспользовав построитель сигнатур. |
| Сравнение | Есть `FxValueSame`, `equalFields`, `FxSequenceDifference`, `wholeMatch`. | Один выбор сравнения и один проход по диапазонам; отдельный `sameText` не вводить. |
| Последовательности | Большинство `FxSeq*` уже работает с фактическими профилями Array. | Сохранить типизированное чтение/запись; обобщать найденные ограничения, а не стирать всё до `[]@`. |

Основания: [public.lmx](patterns/LMX_Fn_Receivers/src/public.lmx), [CATALOG.md](patterns/LMX_Fn_Receivers/CATALOG.md), [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx), [fn_operand.lmx](patterns/LMX_Fn_Receivers/src/fn_operand.lmx), [regex/operands.lmx](patterns/LMX_Fn_Receivers/src/regex/operands.lmx).

### 2.1. Проверять равенство контрактов, а не только похожий результат

Два имени объединяются, если совпадают область входов, порядок вычисления, семантика результата, ошибки и действительные эффекты. Различие обычной упаковки аргументов и `left/right` устраняется общим входным адаптером.

`bind` для Maybe, Result и последовательностей — явно выбранные библиотечные методы соответствующих семейств; целевой метод не подбирается по альтернативным прочтениям actual. `then` для Pattern — последовательная композиция распознавателей и не становится монадическим `bind` только из-за похожей английской формулировки.

Специализированная политика с наблюдаемым отличием не объявляется синонимом. Например, «повторять только ошибку HTTP 503» и «повторять по переданному предикату» отличаются контрактом политики; первую следует выразить аргументом общей операции и убрать локальный повтор алгоритма.

### 2.2. Полный исходный перечень публичных операций

Ниже историческая инвентаризация исходной редакции **23-Nov-2026 до унификации**: `src/public.lmx` содержал **212 экспортов**. Таблица сохраняет происхождение операций, а не действующие прежние callable-имена. Полный актуальный перечень находится в [каталоге](patterns/LMX_Fn_Receivers/CATALOG.md); каждый дополнительный экспорт подчиняется тому же договору двух форм, ролей, результатов и ошибок.

| Источник | Исходные публичные имена |
| --- | --- |
| [reflection.lmx](patterns/LMX_Fn_Receivers/src/reflection.lmx) | `types` |
| [reflection_bridges.lmx](patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx) | `names`, `signature`, `rename` |
| [fn_operand.lmx](patterns/LMX_Fn_Receivers/src/fn_operand.lmx) | `signatureTypes` |
| [generic_functions.lmx](patterns/LMX_Fn_Receivers/src/generic_functions.lmx) | `curry`, `partial`, `uncurry`, `flip`, `record` |
| [generic_runtime.lmx](patterns/LMX_Fn_Receivers/src/generic_runtime.lmx) | `apply` |
| [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) | `compose`, `pipe`, `identity`, `memoize`, `fix`, `adapter`, `permute`, `overload`, `predicate`, `guard`, `contract` |
| [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) | `map`, `mapMany`, `filter`, `foldl`, `zip`, `zipWith`, `scanl`, `traverse`, `transpose`, `groupBy` |
| [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) | `bind`, `some`, `none`, `ok`, `err`, `bindResult`, `list`, `flatMap`, `done`, `more`, `trampoline` |
| [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) | `select`, `omit`, `reorder`, `project`, `defaults`, `diff`, `patch`, `bindFields`, `derive`, `composeData` |
| [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) | `lazy`, `force`, `once`, `repeat`, `runUntil`, `retryCall`, `bracket`, `recover`, `trace` |
| [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) | `range`, `slice`, `reverse`, `concat`, `compress`, `any`, `all`, `index`, `count` |
| [sequences_mutation.lmx](patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx) | `replaceRange`, `splice`, `append`, `insert`, `deleteAt` |
| [regex/primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) | `literal`, `oneOf`, `noneOf`, `charRange`, `satisfy`, `boundaryOf`, `sameAs` |
| [regex/combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) | `sequence`, `choice`, `repeated`, `atomic`, `capture`, `ahead`, `notAhead`, `behind`, `notBehind` |
| [regex/text.lmx](patterns/LMX_Fn_Receivers/src/regex/text.lmx) | `utf8Text`, `byteText` |
| [regex/operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) | `matchAt`, `wholeMatch`, `find`, `eachMatch`, `contains`, `hasPrefix`, `hasSuffix`, `matches`, `matchedSpan`, `matchedText`, `captureSpans`, `lastCapture`, `captureText`, `captureTexts`, `replaceFirst`, `replace`, `split` |
| [regex/operands.lmx](patterns/LMX_Fn_Receivers/src/regex/operands.lmx) | `then`, `times`, `atLeast`, `atMost`, `optional` |
| [coreComparisonGroups.lmx](patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx) | `findFirst`, `allOf`, `equalFields`, `retryPost` |
| [coreComparisonExamples.lmx](patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx) | `between`, `iterateUntilStop` |
| [corePerlExamples.lmx](patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx) | `sort`, `unique` |
| [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) | `take`, `drop`, `splitAt`, `takeWhile`, `dropWhile`, `span`, `partition`, `enumerate`, `windows`, `chunks`, `intersperse`, `intercalate`, `unzip`, `foldr`, `scanr`, `filterMap`, `mapWhile`, `findMap`, `mapAccumL`, `mapAccumR`, `groupAdjacent`, `replicate`, `cycle`, `starmap`, `zipLongest`, `collect`, `includes`, `adjoin`, `union`, `intersection`, `difference`, `symmetricDifference`, `isSubset` |
| [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) | `mapOption`, `filterOption`, `orElse`, `orElseGet`, `orElseOption`, `foldOption`, `flattenOption`, `mapResult`, `mapErr`, `orElseResult`, `foldResult`, `attempt`, `tap`, `findField`, `hasField`, `getField` |
| [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) | `assoc`, `pairlis`, `getProperty`, `setProperty`, `removeProperty`, `getProperties`, `asOperand`, `mismatch`, `searchSequence`, `substitute` |
| [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx) | `indexOf`, `lastIndexOf`, `compareText`, `trim`, `trimStart`, `trimEnd`, `repeatText`, `padLeft`, `padRight`, `translate`, `join`, `formatInt`, `parseInt`, `removePrefix`, `removeSuffix` |
| [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) | `sum`, `product`, `minimum`, `maximum`, `argMin`, `argMax`, `extrema`, `min`, `max`, `minMax`, `clamp`, `sign`, `gcd`, `lcm`, `divMod` |

Для каждого экспорта зафиксировать: основной алгоритм, роли аргументов, полный результат, `throws`, обычную форму, операндную форму и решение об имени. Отсутствие изменения тела у уже общего ресивера — нормальный результат проверки; отсутствие второй формы — незавершённая публикация.

Дополнительно пройти внутренние операнды `PipeLibrary`, `FindLibrary`, `SpecificationLibrary`, `MoneyLibrary`, `RetryLibrary`, `FxBetween`, `FxRecordOperands`, `FxSignatureOperand`, `RxThenOperand`, `RxRepeatOperands`. Их не видно целиком по одной таблице публичных имён.

## 3. Один механизм двух форм

### 3.1. Регистрация существующего метода

Для метода с подходящими входами обычная и операторная записи используют один адрес, один parent и одну сигнатуру. Регистрация хранит адрес метода и форму его применения. Вторая вызываемая структура только ради операторного написания не создаётся.

Библиотечный пример описаний:

```lmx
FxOperatorRegistration:
    operation :@
    template :lmx
FxOperatorTemplates:
    prefix:
        left :int 0
        right :int 1
    suffix:
        left :int 1
        right :int 0
    binary:
        left :int 1
        right :int 1
```

`operation` и `template` — поля записи регистрации; `left` и `right` — наличие сторон формы. Имена пользовательских аргументов свободны. Один метод допускает несколько записей регистрации; 0/0 не задаёт оператор. Все пользовательские формы принадлежат высшей группе приоритета выражений.

Обычный библиотечный helper добавляет запись в `sys.operators` через существующие операции массива и возвращает тот же метод. Регистрацию явно выполняют при подготовке библиотечного контекста:

```lmx
FxRegisterOperator\register(@(FxStdCut\take) FxOperatorTemplates\binary)
```

После этого `FxStdCut\take(items 5)` и `items FxStdCut\take 5` выбирают одно тело и одинаковые входы. Реализация helper и общие шаблоны представлены в [operator_registration.lmx](patterns/LMX_Fn_Receivers/src/operator_registration.lmx); имена Fx — библиотечные, не зарезервированные языком.

`FxAsOperand\asOperand(operation template)` остаётся общим адаптером, когда действительно нужна переупаковка целой стороны в несколько обычных аргументов или транспорт явно поданного depth. Он сохраняет алгоритм, результат и отказы исходной операции. Для уже подходящего метода достаточно прямой регистрации. Пара `(call, operand)` не является обязательным представлением каждой опубликованной функции. [Договор и перенос регистраций](patterns/LMX_Fn_Receivers/OPERATOR_REGISTRATION_MIGRATION.md).

<a id="32-публикация-под-одним-именем-и-пересечение-перегрузок"></a>
### 3.2. Публикация и явный выбор метода

Обычная и операндная формы обращаются к уже выбранному определению и разделяют его алгоритм. Синтаксическая роль определяет нужную форму применения, а не запускает подбор целей по альтернативным чтениям аргументов. Неоднозначное имя требует явного префикса, например `struct\(1)func()`. [Правило выбора](EXPRESSION_ALGORITHM.md#occurrence-selection).

Maybe, Result и последовательности сохраняют отдельные библиотечные контракты. Нужный метод указывается квалифицированным именем, подготовленным указателем или явным префиксом номера вхождения. Контекст может заранее публиковать выбранное определение, но совпадение фактического Array-layout не создаёт скрытого type-directed overload. Пробное исполнение callback/конвертера ради выбора цели запрещено.

После выбора метода его шапка задаёт порядок входов. Каждый вызов получает свои места. Пропущенный вход может получить значение из активного кадра по общим правилам подстановки.

### 3.3. Роли, которые нельзя смешивать

| Роль | Что передаётся | Общий путь |
| --- | --- | --- |
| Значение целиком | Одно принятое значение с действительным типом | Захват типизированной записи и обычное принятие. |
| Callable | Настоящая операция с её владельцем, сигнатурой и динамическим контекстом | Существующие `FxApply`/`FxTry` либо прямой типизированный вызов. |
| TYPE | Описание типа: структурная модель, Array или указательное требование; модификаторы хранятся отдельно | `normalizeType` и построитель сигнатуры; не выдавать число кода за адрес. |
| DATA/NAME | Объявление, поле или имя с существующей семантикой | Соответствующий штатный принимающий путь. |
| Отложенный CODE/выражение | Исходное выражение с исходным живым контекстом | Существующий raw/accepted-form путь; не превращать его заранее в значение. |
| Цель мутации | Прежняя цель записи/ссылка, а не её оторванная копия | Сохранить правила записи, преобразования и ошибок. |

Генератор asOperand сохраняет VALUE-договор выбранного метода. Он не подменяет управление потоком, отложенное тело `iterateUntilStop`, действие `bracket` или TYPE-параметр только тем, что записан через `@`.

RAW-потребитель сохраняет исходный граф и контекст и использует sys.eval по своему договору. Один явный eval — одно новое вычисление; несколько вызовов могут повторять эффекты. Группировщик не исполняет невостребованные вхождения. Полученный lmx проверяется по тем же явным регистрациям или сохраняет границу массива как данных. Типизированный указатель поддерживает операции цели по её типу; это не разрешает снимать границы групп. Имена с принимающим `context` используют разрешённый контекст, остальные — лексический.

Основания: [prepared operands](LMX_semantics.en.md#prepared-operands), [raw operands](LMX_semantics.en.md#raw-operands), [expression eval](LMX_semantics.en.md#expression-eval), [conversion context](LMX_semantics.en.md#conversion-context), [AE01 и AR01](patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md).

### 3.4. Формы оператора и общая подстановка

Пользовательские операторы явно регистрируются в `sys.operators`. Регистрация описывает префиксную, суффиксную либо двустороннюю форму и сторону примыкания унарной формы. Унарный оператор примыкает к операнду, двусторонний отделяется пробелами. Транслятор читает зарегистрированные описания. Пользовательские операторы имеют высшую группу приоритета выражений. Имена полей DATA не определяют регистрацию, метка `operatorPriority` не применяется. С каждой стороны потребляется не более одного вхождения; это вхождение может быть группой или массивом. Тот же обычный метод доступен прямым вызовом.

Запись в storage `sys.operators` содержит `operation :@` — адрес обычного метода — и `template :lmx` — ссылку на структуру формы. Поля шаблона `left :int` и `right :int` задают наличие сторон: 0/1 — префиксная форма, 1/0 — суффиксная, 1/1 — двусторонняя; 0/0 не является оператором. Один метод может иметь несколько регистраций. Автоматические аргументы типа и depth не являются сторонами. Транслятор получает адреса регистраций до исполнения; нативный L2 не ищет их по строковым именам.

Общий тип операции определяется по обычным правилам, включая контекстные типы литералов, и его дескриптор подаётся во вход типа метода. Автоматический аргумент типа действует также при обычном обобщённом вызове. Каждый имеющийся операнд занимает своё место; при каждом операторном применении отсутствующая объявленная сторона получает `nil` и статус неподанного аргумента. Написанный числовой ноль подан. `depth := val` подаётся последним только при явно указанной глубине и вычисляется один раз в исходном контексте. Конвертация, допуск и потребление следуют обычному вызову. DATA `required` проверяет подачу до входа, CODE `required` — в текущем вызове при достижении. Оператор `isArgument` не вводится.

Общий тип определяют по обычным правилам операции с учётом поданных сторон. Например, `int` с `double` даёт `double` в обоих порядках. Общий тип — значение `lmx`, дескриптор типа; какой дескриптор общий для пары, говорит таблица пар. Для машинных типов её строки — правила C99, для остальных пар строки добавляет библиотека ([автор, 23 декабря 2026 года](../../LMX_blog/2026-12-23-common-type-is-lmx-tables-are-ours.md)). У пары `decimal` и `double` строки нет: такое выражение получает ответ «общего типа в таблице нет», и преобразование пишет программа. Реализация любого оператора, в том числе `**`, выбирается по типам выражения, и она же определяет тип результата ([автор, 23 декабря 2026 года](../../LMX_blog/2026-12-23-operator-implementation-by-type.md)). Первый неявный аргумент `someLmx` подставляют в первый вход. Внутренний счётчик слева уже равен 1, внешний пока равен 0. Далее подставляют имеющиеся стороны с обычным приведением. Только явный модификатор добавляет последним именованный `depth := val`.

`(a b) op (c d)` подаёт две целые группы. В `a op b c` бинарный op связывает a и b, а c начинает следующее Expression. Необъявленная сторона не заменяется 0, null или пустым массивом. Ссылка S на данные сохраняет группу: `10 * S` при `S: 2 + 3` соответствует `10 * (2 + 3)`. Вложенные оболочки одного атома упрощает группировщик; группа из нескольких элементов не превращается в несколько actual. `@Struct` явно передаёт целый адрес.

## 4. Сопоставление с Scala и Haskell; код недостающих входов

| Исходная запись | Смысл | Основное имя LMX и обычная форма | Операндная форма | Решение |
| --- | --- | --- | --- | --- |
| Scala `.flatMap(f)`, Haskell `>>=` | Применить продолжение, возвращающее контейнер того же семейства, и связать результат на один уровень | `bind(m f)` | `m bind f` | Уже есть алгоритмы; объединить имена и формы. |
| Haskell `x :: T` | Аннотация типа | Существующее объявление `x :T` | Не вводить второй смысл LMX `::` | `type(x)` — отдельный запрос фактического типа, а не эквивалент статической аннотации. |
| Запрос типа | Тип переменной либо конечного объекта | `type(x)` или `type@(ptr)` | Унарная библиотечная проекция с примыканием, если зарегистрирована | Результат имеет тип `lmx`. |
| Haskell `A -> B` | Тип функции со входом A и результатом B | `` `->`(tokens := (A B)) `` | `A -> B` | Добавить короткий вход к существующему построителю сигнатуры. |
| LMX `return:` | Описание результата в DATA либо возврат из CODE | Сохранить | Сохранить | Это не новый синоним операции `->`. |

`flatMap` имеет смысл отображения со снятием одного уровня; не требуется реально создавать промежуточный `Some(Some(...))`. См. [Scala Option](https://www.scala-lang.org/api/current/scala/Option.html). Аннотация типа и стрелка типа функции различаются в [Haskell 2010, declarations and bindings](https://www.haskell.org/onlinereport/haskell2010/haskellch4.html).

### 4.1. Общий type

`type(x)` возвращает тип из записи `{type value}` переменной `x`. Общие правила подстановки и раскрытия сохраняются. После допуска `ColoredPoint` к входу `Point` переменная этого входа сохраняет тип `Point`. `type@(ptr)` проходит всю цепочку указателей и при встрече нулевого указателя возвращает `nil`.

Полные определения находятся в [operation_forms.lmx](patterns/LMX_Fn_Receivers/src/operation_forms.lmx) и [generic_functions.lmx](patterns/LMX_Fn_Receivers/src/generic_functions.lmx); локальная копия алгоритма не нужна. TYPE не является integer-кодом; описание сохраняет оси, размеры, указательные и callable-требования. Время жизни подготовленного record следует общей модели.

`type(@double)` даёт `@double`, `type@(@double)` — `double`; само имя `double` достаточно в позиции типа. `T :lmx type(x)` позволяет использовать `arg :T`, группы `T:` и `return: T`. В `math\(choose(T))\sqrt(x)` имя choose разрешается в текущем кадре, а math передаётся как неявная текущая цель пути. Выбор рассматривает только прямые ветви case: первая структура, прошедшая `satisfies`, либо примитив с соответствующим базовым типом. Результат — указатель. Массив значений является одним аргументом и не добавляет скрытых шагов пути. Буквальное поле T выбирается `math\T`; `dispatch(methods, code, args)` выбирает реализацию и возвращает результат её вызова.

### 4.2. Общий конструктор сигнатуры `->`

Публичный порядок — **сначала входные типы, последний тип — результат**. Infix -> имеет один left и один right. Если справа несколько TYPE-элементов, они передаются одной явной группой; сам TYPE-потребитель читает их в указанном порядке. Это не общее раскрытие аргументов группировщиком.

| Форма | Сигнатура |
| --- | --- |
| `int -> int` | Один вход int, результат int |
| `int -> (double int)` | Входы int и double, результат int |
| `int -> (int int)` | Два входа int, результат int |
| `int -> (int -> int)` | Один вход int, результат — callable int→int |
| `` `->`(tokens := (int)) `` | Нет входов, результат int |
| `int -> ()` | Присутствующая пустая группа; отсутствие результата диагностирует TYPE-договор |

`int -> int int` не означает один оператор с двумя правыми actual. Вложенный завершённый конструктор даёт один полный callable TYPE; его служебные поля не перечитываются как входы. Обычные модели и полные TYPE-требования также сохраняют собственную целостность.

```lmx
f :: (int -> (int int))
g :: (int: first second; return: int)
h :: (x :int makeInitial(); return: int)
```

У f и g одинаковая сигнатура из двух int-входов и int-результата. У h один int-вход; makeInitial не исполняется ради сигнатуры. :: получает DATA, извлекает только требования переменных кадра и результат, игнорирует имена и инициализаторы. Обычные определения структур не добавляют входов. `x :int f()` остаётся переменной int, несмотря на структурное представление объявления.

Приоритет -> равен sys.priority("+"), :: — sys.priority(":="). Группы задают нужные границы; многотипный right явно группируется. Нулевходовый callable остаётся обычной ресиверной формой, бинарный -> не превращается неявно в prefix.

Один нормализатор и построитель сохраняются в [fn_operand.lmx](patterns/LMX_Fn_Receivers/src/fn_operand.lmx): FxToOperand потребляет свою TYPE-группу, FxToTokens сохраняет публичный порядок, FxToTypes делегирует общему внутреннему построителю. Внутренний вход result/inputs не меняет публичную ориентацию. Прежние публичные to/signatureTypes удаляются без алиасов.

### 4.3. bind

Полный код — в [монадических операциях](MONADIC_OPERATIONS.md). Здесь обязательна миграция прежних `bindResult` и `flatMap` в `bind` соответствующего семейства. Старые публичные имена удаляются; внутренние методы также получают единое имя `bind`. Сами тела связывания не копируются.

Array-bind соединяет результаты продолжения ровно на один уровень, сохраняя фактические типы элементов и объявленный профиль результата. Это явный библиотечный договор обработки последовательностей. []@ содержит непосредственные void-указатели; его нельзя описывать как универсальный массив произвольных числовых payload. Структурный результат, употреблённый в Expression, сохраняет свою границу группы.

## 5. Один общий проход сравнения

В [общем равенстве](GENERIC_EQUALITY.md) определён общий `FxValueSame`: явный comparator либо обычное сравнение фактических значений; вложенные конечные ациклические Arrays идут через `equalFields`. Этот выбор использовать во всех перечисленных ниже операциях.

Вместо ещё одного обхода текста расширить уже существующий `FxSequenceDifference` двумя независимыми начальными позициями. Его первые пять позиций сохраняют существующий порядок; шестая — `secondStart` с нулём по умолчанию.

<a id="51-диапазоны"></a>
### 5.1. Диапазоны

```lmx
FxSequenceDifference:
    @: first second same := 0
    int:
        firstStart := 0
        count
        secondStart := 0
    return: int
    find:
        throws: copy(@(FxThrows\predicate))
        @: heldFirst := first, heldSecond := second
        int:
            heldFirstStart := firstStart
            heldCount := count
            heldSecondStart := secondStart
        FxSeqInfo\get(heldFirst)
        FxSeqInfo\get(heldSecond)
        if: heldFirstStart < 0 || heldSecondStart < 0 || heldCount < 0
            throw: ReceiverIndex()
        if: heldFirstStart > length(heldFirst) || heldSecondStart > length(heldSecond)
            throw: ReceiverIndex()
        if: heldCount > length(heldFirst) - heldFirstStart || heldCount > length(heldSecond) - heldSecondStart
            throw: ReceiverIndex()
        if: heldCount = 0
            return: -1
        heldSame :@ same
        i :int 0
        while: i < heldCount
            if: FxValueSame\test(
                FxSeqRead\read(heldFirst, heldFirstStart + i),
                FxSeqRead\read(heldSecond, heldSecondStart + i),
                heldSame
            ) = 0
                return: i
            i += 1
        return: -1

FxEqualFields:
    @: first second same := 0
    return: int
    equalFields:
        throws: copy(@(FxThrows\predicate))
        FxSeqInfo\get(first)
        FxSeqInfo\get(second)
        if: length(first) != length(second)
            return: 0
        return: FxSequenceDifference\find(
            first := first,
            second := second,
            same := same,
            count := length(first)
        ) < 0
```

`-1` здесь — внутренний результат «несовпадение не найдено». Он не подменяет публичный Maybe. Пустой диапазон равен пустому; недопустимые границы порождают ошибку. Проверки через `length - start` избегают переполнения суммы до проверки.

`FxEqualFields` использует этот диапазонный алгоритм, как установлено также в [общем равенстве](GENERIC_EQUALITY.md). В итоговом коде остаётся один полный обход пары диапазонов — `FxSequenceDifference`. `unique`, вложенное равенство, поиск последовательности, литеральный Pattern и обратные ссылки используют его. Текст с точным сравнением тоже не получает второй цикл.

### 5.2. Общий поиск элемента

Для `oneOf`, `noneOf` и прежнего поиска символа использовать уже существующий `FxKeyIndex`. Элемент может быть числом, строкой, вложенным Array, Structure или ссылкой; `int` относится только к позиции и результату предиката. Полное обобщение существующего тела — необязательный `same = 0` при сохранении поиска ключей с `stride/field`:

```lmx
FxKeyIndex:
    @: source key same := 0
    int: stride := 1, field := -1
    return: int
    find:
        throws: copy(@(FxThrows\predicate)) FxShape
        heldSource :@ source
        int: heldStride := stride, size := FxKeyShape\count(heldSource heldStride)
        if: size = 0
            return: -1
        @: heldKey := key, heldSame := same
        int: heldField := field, i := 0
        while: i < size
            candidate :@ FxSeqRead\read(heldSource i)
            usable :int 1
            if: heldField >= 0
                FxSeqInfo\get(candidate)
                if: length(candidate) = 0
                    usable := 0
                else:
                    candidate := FxSeqRead\read(candidate heldField)
            ---
            if: usable != 0
                if: FxValueSame\test(heldKey candidate heldSame) != 0
                    return: i
            ---
            i += heldStride
        return: -1
```

Это замена прежнего определения `FxKeyIndex`. `includes`, распознавание класса и бывший `FxCharIndex` используют его. Для обычного списка значений остаются `stride = 1` и `field = -1`. Порядок аргументов пользовательского comparator — ключ, затем текущий элемент; он сохранён. Нового параллельного `FxElementIndex` нет.

`wholeMatch` распознаёт Pattern по всей длине источника; это иной контракт, чем обычное равенство данных. Точное текстовое равенство можно выразить существующим буквальным Pattern, но не следует добавлять `sameText` с ещё одним алгоритмом. Сравнение без регистра, нормализация Unicode или доменная эквивалентность требуют явно выбранного comparator/профиля.

## 6. Pattern над произвольными данными

### 6.1. Где находится текстовое ограничение

В исходном текстовом профиле [regex/support.lmx](patterns/LMX_Fn_Receivers/src/regex/support.lmx) `Pattern` прежде принимал `@RxPreparedText`. В [regex/primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) литералы и классы принимают `[]char`, предикат — `int`. Это были ограничения входа и источника; сами последовательная композиция, выбор, повторение, захват и возврат к альтернативам работают через курсор и кандидатов.

В обобщении общий Pattern получает источник с последовательностью **типизированных единиц** и отдельным профилем. Для Array единица — целый элемент исходного Array. Для текста единица — результат существующего декодирования, а профиль сохраняет текст и отображение позиций в байтовые границы.

Не переписывать движок как отдельные «text regex» и «array regex». Поменять входные требования и общие примитивы; оставить один курсор, один журнал захватов и один порядок кандидатов.

### 6.2. Полный код общего источника и двух адаптеров

`TextView`, `RxPreparedText` и текстовый декодер остаются внутри текстового профиля. Единственная общая сигнатура `Pattern` использует `RxPreparedSource`, как в коде ниже.

```lmx
RxSourceDomain:
    literalUnits :@ 0
    rangeUnit :@ 0
    slice :@ 0

RxPreparedSource:
    view :@ 0
    units :@ 0
    profile :@ 0
    domain :@RxSourceDomain 0

Pattern :: (source :@RxPreparedSource; position :int; captures :@; return: @)

ArrayView:
    items :@ 0
    prepare :@ @(RxArrayPrepare\make)

RxArrayProfile:

RxArrayView:
    items :@
    return: @
    arrayView:
        throws: copy(@(FxThrows\pattern))
        FxSeqInfo\get(items)
        view :@ (merge(@ArrayView, ()))
        view\items := items
        return: view

RxSourceMake:
    @: view units
    domain :@RxSourceDomain
    profile :@
    return: @
    make:
        source :@ (merge(@RxPreparedSource, ()))
        source\view := view
        source\units := units
        source\domain := domain
        source\profile := profile
        return: source

RxArrayLiteralUnits:
    @: value profile
    return: @
    make:
        throws: copy(@(FxThrows\pattern))
        FxSeqInfo\get(value)
        return: value

RxTextLiteralUnits:
    value :@
    profile :@RxPreparedText
    return: @
    make:
        throws: copy(@(FxThrows\pattern))
        text :[]char value@
        prepared :@ RxTextBuild\make(text profile\profile)
        return: prepared\units

RxArrayDomain:
    literalUnits :@ @(RxArrayLiteralUnits\make)
    rangeUnit :@ @(RxArrayRangeUnit\get)
    slice :@ @(RxArraySourceSlice\copyValue)

RxTextDomain:
    literalUnits :@ @(RxTextLiteralUnits\make)
    rangeUnit :@ @(RxTextRangeUnit\get)
    slice :@ @(RxTextSourceSlice\copyValue)

RxArrayPrepare:
    source :@ArrayView
    return: @
    make:
        throws: copy(@(FxThrows\pattern))
        FxSeqInfo\get(source\items)
        return: RxSourceMake\make(
            source,
            source\items,
            @RxArrayDomain,
            @RxArrayProfile
        )

RxTextPrepareSource:
    source :@TextView
    return: @
    make:
        throws: copy(@(FxThrows\pattern))
        text :@ RxPrepare\make(source)
        return: RxSourceMake\make(source, text.units, @RxTextDomain, text)
```

`units` у Array указывает на исходную типизированную последовательность; преобразование всех элементов в `int` или все плотные Arrays в `[]@` не выполняется. `int position` — координата, а не тип содержимого. Пустой `RxArrayProfile` — явное состояние профиля, а не отсутствие источника.

`arrayView(xs)` — обычный вход значения целиком по разделу 3. Внутренний `RxArrayView` получает готовую запись Array. `utf8Text` и `byteText` продолжают выбирать текстовые профили. Автоматическое удобное преобразование голого Array допустимо только в однозначном контексте источника; не распознавать произвольную Structure по нескольким случайно совпавшим полям.

Для других доменов — токенов, записей, узлов дерева — используются те же конечные последовательности либо свой явный адаптер источника с тем же контрактом. Приведённый код реализует индексируемый конечный источник; поддержку бесконечных потоков, графовых циклов и иных координат нельзя приписать ему без отдельного контракта.

### 6.3. Литерал произвольной последовательности

Конструктор хранит одну исходную запись, а источник определяет её единицы. В текстовом профиле выполняется прежнее декодирование; в Array-профиле сравниваются целые элементы.

```lmx
RxLiteral:
    value :@
    return: @
    literal:
        return: RxPrimitiveMake\make(@(RxLiteralProbe\probe), value)

RxLiteralProbe:
    payload :@
    source :@RxPreparedSource
    position :int
    captures :@
    return: int
    probe:
        throws: copy(@(FxThrows\pattern))
        @: heldPayload := payload, heldSource := source
        heldPosition :int position
        @:
            heldCaptures := captures
            prepare := heldSource\domain\literalUnits
            part := prepare(value := heldPayload, profile := heldSource\profile)
        count :int length(part)
        if: count > length(heldSource\units) - heldPosition
            return: -1
        if: FxSequenceDifference\find(heldSource\units part 0 heldPosition count) >= 0
            return: -1
        return: heldPosition + count
```

Предусловие `probe`: позиция проверена общим `RxOpen` и находится в `[0, length(units)]`. Публичный вход не должен обходить эту проверку. Пустой литерал успешно сопоставляется с нулевой длиной; это не None.

`literal(xs)` означает блок элементов. Один вложенный Array остаётся целым элементом, если он находится в одноэлементном внешнем блоке. Произвольное одиночное значение без ручной упаковки принимает общий конструктор `element`.

```lmx
RxElement:
    value :@
    return: @
    element:
        return: RxPrimitiveMake\make(@(RxElementProbe\probe), value)

RxElementProbe:
    payload :@
    source :@RxPreparedSource
    position :int
    captures :@
    return: int
    probe:
        throws: copy(@(FxThrows\pattern))
        @: heldPayload := payload, heldSource := source
        heldPosition :int position
        heldCaptures :@ captures
        if: heldPosition = length(heldSource\units)
            return: -1
        if: FxValueSame\test(FxSeqRead\read(heldSource\units heldPosition), heldPayload) = 0
            return: -1
        return: heldPosition + 1
```

У `element(x)` также нужен единичный захват фактического значения: значение-ссылка не превращается в её цель, а Array не раскрывается.

Обобщённый `literal` переносит проверку совместимости литерала с выбранным доменом к моменту сопоставления, потому что при создании Pattern источник ещё не выбран. Это наблюдаемое изменение времени ошибки и должно быть указано в документации. Если существующий типизированный текстовый вход должен сохранять раннюю проверку, его адаптивное представление проверяет `[]char` до общей фабрики, без отдельного распознавателя и без старого имени-алиаса.

### 6.4. Предикат над настоящим элементом

Сначала проверить настоящую сигнатуру предиката без исполнения тела. Требуется один вход произвольного допустимого типа и результат `int`. Проверка общая для `satisfy` и `boundaryOf`; поэтому неверный callable отвергается и при пустом источнике.

```lmx
FxUnaryPredicate:
    operation :@
    return: @
    check:
        throws: copy(@(FxThrows\selection)) FxArity
        shape :@ FxKernel\signature(operation)
        if: length(shape\inputTypes) != 1
            throw: FxArity()
        if: shape\hasResult = 0
            throw: FxTypeToken()
        integerType :@ FxKernel\normalizeType(
            FxAllOfTypeToken\integer[0]
        )
        if: \shape\resultType != \integerType
            throw: FxTypeToken()
        return: operation

RxSatisfy:
    predicate :@
    return: @
    satisfy:
        throws: copy(@(FxThrows\pattern))
        return: RxPrimitiveMake\make(
            @(RxPredicateProbe\probe),
            FxUnaryPredicate\check(predicate)
        )

RxPredicateProbe:
    payload :@
    source :@RxPreparedSource
    position :int
    captures :@
    return: int
    probe:
        throws: copy(@(FxThrows\pattern))
        @: heldPayload := payload, heldSource := source
        heldPosition :int position
        heldCaptures :@ captures
        if: heldPosition = length(heldSource\units)
            return: -1
        @:
            item := FxSeqRead\read(heldSource\units heldPosition)
            accepted := FxApply\apply(heldPayload, FxOne\make(item))
        if: FxSeqPredicate\truth(accepted) = 0
            return: -1
        return: heldPosition + 1
```

Предикат принимает настоящий тип целого элемента. Результат проверяет единственный `FxSeqPredicate`; ошибка типа предиката не выдаётся за несовпадение. Ошибка callback также не становится `-1`.

### 6.5. Общие oneOf и noneOf

Список допустимых единиц готовит выбранный домен; тест членства общий. Проверка списка выполняется до проверки конца источника, сохраняя прежний порядок ошибок неверного текстового литерала.

```lmx
RxClassConfig:
    values :@ 0
    inverted :int 0

RxClassMake:
    values :@
    inverted :int
    return: @
    make:
        config :@ (merge(@RxClassConfig, ()))
        config\values := values
        config\inverted := inverted
        return: RxPrimitiveMake\make(@(RxClassProbe\probe), config)

RxMembers:
    values :@
    return: @
    oneOf:
        return: RxClassMake\make(values 0)
    noneOf:
        return: RxClassMake\make(values 1)

RxClassProbe:
    payload :@RxClassConfig
    source :@RxPreparedSource
    position :int
    captures :@
    return: int
    probe:
        throws: copy(@(FxThrows\pattern))
        @: heldPayload := payload, heldSource := source
        heldPosition :int position
        @:
            heldCaptures := captures
            prepare := heldSource\domain\literalUnits
            values := prepare(value := heldPayload\values, profile := heldSource\profile)
        if: heldPosition = length(heldSource\units)
            return: -1
        item :@ FxSeqRead\read(heldSource\units heldPosition)
        found :int (FxKeyIndex\find(values item) >= 0)
        if: found = heldPayload\inverted
            return: -1
        return: heldPosition + 1
```

Используется единственный помощник поиска из раздела 5.2; отдельного цикла поиска символов нет.

### 6.6. Общая композиция then: оба входа, один алгоритм

`RxSequence\then` реализует композицию. Обычный вызов принимает последовательность patterns. Ноль частей даёт emptyPattern, одна возвращает эту часть. Оператор требует обе стороны. Цепочка `P then Q then R` строит длинную композицию.

```lmx
P then Q
(P | Q) then (R | S)
then(patterns := @Patterns)
```

Здесь P/Q/R/S — уже полученные обычные указательные значения Pattern; именованные структуры передаются явно как @Pattern. Группа не становится variadic-хвостом right. Методы получают требуемые значения по своим договорам без PASS_ARGS_AS_IS; Pattern-тело не запускается для проверки его роли.

См. [regex/operands.lmx](patterns/LMX_Fn_Receivers/src/regex/operands.lmx) и [regex/combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx). `optional` требует только левый вход. `times`, `atLeast` и `atMost` требуют обе стороны.

### 6.7. Остальные изменения движка

Это обязательная карта переноса уже существующего кода; тела обхода не нужно копировать в документацию или переписывать отдельно по типу данных.

| Файл / узлы | Требуемая замена |
| --- | --- |
| `regex/support.lmx`: `RxPatternOwner\Call\open`, `RxOpen`, фабрики `Span`/`Match` | Обязательно заменить входы на `RxPreparedSource`. Иначе новая сигнатура `Pattern` будет противоречить настоящему callable, который возвращает фабрика. |
| `regex/combinators.lmx` | Заменить узкие аргументы `source :@RxPreparedText` на `source :@RxPreparedSource`. Сохранить порядок ветвей, кадров и кандидатов. |
| `regex/primitives.lmx` | Перенести общий `RxPrimitiveOpen` на новый источник; подключить приведённые probe. |
| `regex/values.lmx` | Общие `emptyPattern`, `neverPattern`, «любой элемент», начало и конец используют единый заголовок Pattern. Убрать повторные специализированные заголовки. |
| `Span` и `Match` | Общая ссылка на исходный view и подготовленный источник; координаты соответствуют его единицам. Текстовый профиль сохраняет таблицу байтовых смещений. |
| `sameAs` | Сравнивать текущий диапазон и захваченный диапазон через `FxSequenceDifference`, передав оба смещения. |
| `boundaryOf` | Проверять общий предикат единицы по обе стороны; край источника и отсутствие единицы не смешивать с нулевым значением. |
| `within` | Общий упорядоченный тест через профиль сравнения и преобразования границ; текстовый диапазон является доменной настройкой. Имя отличается от конструктора последовательности `range`. |
| `matchAt`, `wholeMatch`, `find`, `eachMatch`, `contains`, `hasPrefix`, `hasSuffix` | Один публичный вход источника через общий подготовитель; прежний результат/порядок совпадений сохраняется. |
| `matchedValue`, `captureValue`, `captureValues` | Общее извлечение фрагмента: текстовый профиль возвращает текст, Array-профиль — соответствующий Array. |
| `replaceFirst`, `replace`, `split` | Общая сборка источника через его профиль; текст не теряет кодировку, Array — требования элементов и разрешённый профиль результата. |

Для AST один узел поступает в `satisfy` целиком. Рекурсивный Pattern может сопоставить `arrayView(children)` тем же движком. При объединении захватов из разных источников нужен явный источник/путь координаты; нельзя просто смешать два числовых интервала в одном журнале.

Сохранить защёлку завершения курсора, существование успеха нулевой длины, защиту повторения от отсутствия продвижения и неизменяемость уже опубликованного журнала захватов. В `REGEX_IMPLEMENTATION.md` предусмотрен прозрачный проброс исходных callback-ошибок через конечные сигнатуры и общий шлюз. Внутренний `FxCallFailure` из приведённого `probe` должен проходить этот установленный публичный путь, а не менять контракт regex на «только оболочка ошибки».

## 7. Обобщение остальных узких библиотечных операций

Ниже обязательные изменения после инвентаризации. Это не исключения из требования двух форм: у каждого результирующего имени должны быть обычный вход и операнд. Уже общие операции используют механизм раздела 3 без копирования своих тел.

### 7.1. Текст и последовательности

| Текущая область | Общий контракт и место единственного алгоритма |
| --- | --- |
| `indexOf`, `lastIndexOf` | Поиск блока элементов в Array с `same = 0`; один общий `FxSequenceDifference`. Сохранить начальную позицию, направление, пустой образец и `-1` при отсутствии. |
| `searchSequence` | Тот же поиск, но установленный публичный результат — Maybe позиции. Это наблюдаемое отличие от `indexOf`; общим должен быть проход, а не насильственная замена результата. |
| `compare` | Лексикографическое сравнение по профилю элементов. Текстовый профиль сохраняет существующее сравнение беззнаковых байтов; пользовательский порядок явно передаётся. |
| `trim`, `trimStart`, `trimEnd` | Общий поиск границ по множеству элементов либо predicate. Удалить `FxCharIndex`; использовать `FxKeyIndex`/общий предикат и существующий `slice`. Текстовый набор пробелов — профиль по умолчанию только текста. |
| `padLeft`, `padRight` | Общие `cycle`, `slice` и `concat` с фактическим профилем результата. Пустой заполнитель при требуемом расширении — прежняя ошибка. Для произвольного T пробел не является универсальным default. |
| `translate` | Одна одновременная замена целого элемента по первой подходящей позиции таблицы. Поиск общий; результат проходит принятие целевого профиля. Не заменять её последовательными переписываниями уже заменённого результата. |
| `join` | Одно имя для обеих форм и всех Arrays; единственный алгоритм вставки разделителя и соединения. Пустой разделитель определяется явным профилем/требованием результата. |
| `cycle` | Политика отрицательного числа задаётся параметром `rejectNegative` общего алгоритма. Код ниже. |
| `removePrefix`, `removeSuffix` | Общий диапазонный comparator и `slice`; неизменность источника и отсутствие совпадения сохранить. |
| `format` / `parse` | Типизированные профили кодирования/разбора. Точный целочисленный алгоритм — одна реализация профиля; генераторы имён используют тот же `format`. |

Текстовое преобразование вида «без учёта регистра» не включается молча. Кодировка, нормализация, разбиение на байты/кодовые точки и порядок сравнения задаются профилем. Наличие общего прохода не делает эти разные контракты взаимозаменяемыми.

### 7.2. cycle без второго текстового тела

`cycle` возвращает пустую последовательность при неположительном числе повторений. Политика `rejectNegative` сохраняет возможность явного отказа для отрицательного числа в том же алгоритме:

```lmx
FxStdCycle:
    items :@
    int: count rejectNegative := 0
    return: @
    cycle:
        throws: copy(@(FxThrows\sequence))
        if: rejectNegative != 0 && count < 0
            throw: SequenceSize()
        info :@ FxSeqInfo\get(items)
        if: count <= 0 || length(items) = 0
            return: FxSeqEmpty\make(items)
        if: count > info\int\maxLength / length(items)
            throw: SequenceSize()
        return: FxSeqConcat\concat(FxStdReplicate\replicate(items count))
```

Прежний вызов `repeatText(text n)` мигрирует в `cycle(text, n, rejectNegative := 1)`, если требуется сохранить его отрицательную границу. Это один дополнительный аргумент политики, не копия реализации. При доказанном неотрицательном n используется `cycle(text n)`. Публичное текстовое представление сохраняет результат `[]char` через точное требование, а не выдаёт пользователю служебную ссылку на запись.

### 7.3. Числа и упорядоченные значения

`sum`, `product`, `minimum`, `maximum`, `argMin`, `argMax`, `extrema`, `min`, `max`, `minMax`, `clamp` и `sign` проверить на фактические требования элементов. Не сужать готовые общие реализации обратно к `int` ради одинакового примера.

`gcd`, `lcm` и `divMod` используют точную целочисленную арифметику. Общий контракт принимает тип/профиль с нужными операциями деления и остатка; дробным или произвольным объектам не приписывается такой профиль автоматически. Пределы, знак остатка и округление остаются частью договора.

`range` принимает явный профиль шага и порядка с полузакрытыми границами. Точный целочисленный вход — профиль по умолчанию. В профиле задаются проверка нулевого/непродвигающего шага, допустимое направление, построение следующего значения, предел длины и представление элемента. Для точного целочисленного профиля сохранить текущий предварительный подсчёт длины в `bigint` и проверку `maxLength`. Для округляемой арифметики отдельно проверить фактическое продвижение; не обещать завершение цикла только по положительности написанного шага.

`between` уже сравнивает подготовленные значения с границами через общие операции. Его не нужно размножать на отдельные версии для каждого числа. Общие типы сравнения должны поддерживаться как в обычном вызове, так и в операнде.

### 7.4. Составление и применение функций

В исходной редакции 23-Nov-2026 `FxPipe\pipe` создавал композицию двух функций, вызывая `compose` с обратным порядком аргументов, а демонстрационный `PipeLibrary\pipe` немедленно проводил `int` через стадии. Эти разные действия получили самостоятельные канонические имена.

Действующий контракт:

- **`compose`** строит функцию; обе формы используют текущий `FxCompose`. Старый вызов `pipe(first second)`, создававший функцию, становится `compose(outer := second, inner := first)`. Прежнего перенаправляющего тела и callable-псевдонима нет.
- **`pipe`** применяет последовательность стадий к исходному значению. Полезное значение и результаты стадий имеют их фактические типы; каждая стадия получает целую запись предыдущего результата. Операнд и обычный вызов используют одну реализацию в [coreGenericOperations.lmx](patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx).
- Если стадии меняют тип, построитель готового `pipe` извлекает итоговое требование последней стадии и использует существующий `FxWrap`. Универсальная внутренняя ссылка на запись не должна стать ложным публичным типом результата `@`.

Динамическая связь свободных имён сохраняется через промежуточные библиотечные вызовы. Нельзя переписать этот механизм в локальную лексическую копию только из-за привычек другого языка.

### 7.5. Предикаты, поиск, доменные значения и повторные попытки

| Найденный узкий пример | Перенос |
| --- | --- |
| `SpecificationLibrary\Operators\both` над двумя `int`-предикатами | Перевести в общий `allOf`; обе формы используют существующий построитель общей сигнатуры и короткое замыкание. `both` удалить. Для пустого набора требуется явный контракт. |
| `FindLibrary` с `int id` | Использовать общий `findFirst` с фактическим типом ключа и явной проекцией/предикатом. Тело прохода не оставлять в локальном примере. |
| `MoneyLibrary\Equality\equals` | Общее `equals` принимает значения и выбранную проекцию/эквивалентность. Денежный профиль сравнивает `cents` и `currency`, а не все физические поля Structure. |
| `equalFields` | Сохраняет точный договор длины и упорядоченных полей; использует раздел 5. Прямой вызов на всей Money-структуре не эквивалентен сравнению двух избранных полей. |
| `RetryLibrary\retry` | Обобщить тип результата и условия повторения через явные predicate/delay/limit; профиль HTTP 503 становится настройкой этой политики. Не ограничивать общий результат `int`. |
| `retryCall` | Сохраняет установленный повтор объявленных исключений и фактический успешный результат; общий механизм эффектов/ошибок не заменяется проверкой кода 503. |
| `retryPost` | Сохраняет асинхронный Message job, timeout, завершение и владение состоянием. Это не синоним синхронного `retryCall`. |

Для `equals` использовать существующий `FxValueSame` и явную проекцию, без ещё одного рекурсивного сравнения. Для применения нескольких предикатов и компараторов — общий вызов фактических записей. Проекция и callback не вычисляются повторно только для проверки подходящей перегрузки.

## 8. Таблица обязательной миграции имён

Эта таблица задаёт переход от исходных имён, перечисленных в аудите, к окончательному API. Прежние имена нужны в документации истории и миграции; в итоговом коде они не остаются callable.

| Прежнее имя / действие | Итоговое имя | Изменение вызова и контракта |
| --- | --- | --- |
| `bindResult` | `bind` | Выбрать Result-семейство; алгоритм тот же. |
| `flatMap` | `bind` | Выбрать Array/последовательностное семейство; снять ровно один уровень. |
| `sequence` для Pattern | `then` | Сохранить обычную арность 0/1/N и установленную арность операнда. |
| `signatureTypes` | `->` | Перенести TYPE результата в последнюю позицию; входы сохраняют порядок. |
| `to` | `->` | Сохранить порядок входов и последнего результата; ресивер и сегмент квалифицированного пути записывать в обратных кавычках. |
| `both` из примера предикатов | `allOf` | Снять ограничения двух `int`-предикатов; использовать общий построитель. |
| `pipe`, создававший композицию | `compose` | Явно переставить аргументы `outer := second; inner := first`. `pipe` остаётся только применением стадий. |
| `intercalate` | `join` | Общие последовательности и точный профиль результата; один алгоритм вставки разделителя. |
| `repeatText` | `cycle` | При сохранении старого отрицательного случая передать `rejectNegative := 1`. |
| `compareText` | `compare` | Общий профиль сравнения; прежний текстовый порядок сохранён его профилем. |
| `formatInt`, `parseInt` | `format`, `parse` | Целочисленный профиль остаётся точным; новые типы подключаются своими профилями. |
| `charRange` | `within` | Pattern допустимого диапазона значений по выбранному порядку. |
| `anyChar` | `anyElement` | Одна произвольная единица источника. |
| `textStart`, `textEnd` | `start`, `end` | Границы общего источника. |
| `matchedText` | `matchedValue` | Фрагмент в профиле исходных данных. |
| `captureText`, `captureTexts` | `captureValue`, `captureValues` | Один или несколько захваченных фрагментов своего источника. |

`times`, `atLeast`, `atMost`, `optional` и `repeated` — разные установленные параметры/контракты повторения, а не старые алиасы одного и того же вызова. Каждая операция получает обе формы и делегирует одному движку. `repeat`, исполняющий callback, также не является Pattern-`repeated`.

При миграции обновить:

1. Декларации и публичные экспорты.
2. Все внутренние вызовы и именованные actuals.
3. Импорты и таблицы обычных/операндных представлений.
4. Строки генерируемого LMX внутри `FxBuild` и других построителей.
5. Документацию, каталог, примеры сравнений, фикстуры и ожидаемые результаты.

В исходниках после миграции не остаются прежние определения, ссылки, разрешающие fallback или тесты старых alias. Историю переименования хранить в документации миграции, не поддерживать её отдельным кодом.

## 9. Исключения и компактные примеры

Полные `throws` остаются в узле. Общие списки ошибок не превращаются в скрытое `throws any`. Возможность увидеть, какие ошибки порождает метод, считаю преимуществом LMX; сокращать эту часть ради победы в количестве символов не требуется.

Повторяемый список задаётся один раз:

```lmx
Throws:
    FxIndex
    FxArity
    FxRecordArity
    FxTypeToken
    FxKernelFailure
    FxCallFailure
    ReceiverIndex
    SequenceSize
```

Использование остаётся обычным `throws: copy(@Throws)`. Для конкретного узла состав списка обязан соответствовать достигнутым вызовам; приведённый список не универсальная замена всех ошибок Pattern, predicates или mutation.

В функциональных сравнениях публикуются две полные LMX-формы одного наблюдаемого договора: процедурная с явными циклами, ветвлениями и изменением данных и функциональная с общими операциями, Expression и короткими адаптивными входами. Каждая форма использует уместную краткую запись своего стиля; исходники, Markdown и статистика содержат обе формы. Единое библиотечное тело не копируется ради двух клиентов. Если неизменяемый низкоуровневый договор допускает только одну минимальную форму, один исходник и один блок публикуются с явным обоснованием и двумя равными показателями.

Для `SBCL_comparison` использовать бинарные инфиксные операции LMX: `a myOp b`, а для цепочки — `a myOp b myOp c`. У каждого применения ровно один left и один right. Свёртка последовательности выполняется отдельным методом по его договору; она не выводится из расположения соседних аргументов. Обычный вызов функции сохраняет её собственную арность.

Статистика считает полный исходник каждого стиля: все аргументы Throws, обработчики и полные ссылки `throws: copy(target\throws)` остаются в счёте. Списки копируются из фактически вызываемых методов; для перегрузки указывается выбранный source-handler либо явное конечное объединение применимых договоров, а не первая случайная ветвь семейства. Общая норма [доступа к договору операции](OPERATION_FORMS.md#operation-contract-throws) распространяется и на системные ресиверы. В XLS/PDF зелёным выделяются минимальные полные значения в сопоставимой строке, включая равные минимумы; сокращённой статистической колонки Throws нет.

## 10. Приёмка

### 10.1. Имена, покрытие и отсутствие дублей

- Для каждого из 212 исходных экспортов и каждого нового экспорта есть решение о каноническом имени, общем алгоритме, принимающих ролях и двух формах.
- Типообъявляющие, системные и управляющие ресиверы входят в аудит с сохранением их действительных ролей; сложность обработки не служит основанием пропустить определение.
- Старых callable-имён из таблицы миграции нет. Переименование обновило также сгенерированный исходный текст и внутренние вызовы.
- В общей библиотеке один алгоритм каждого обхода. `equalFields`, `unique`, поиск, литерал и backreference используют согласованное сравнение; отдельного `sameText` нет.
- Для каждого результирующего обычного ресивера есть операнд; для каждого исходного операнда есть обычный вход. У обоих одно основное имя.

### 10.2. Формы и типы

| Проверка | Требуемое наблюдение |
| --- | --- |
| Две формы | При одинаковых принятых аргументах совпадают результат, тип, ошибки и эффекты; различие разрешённой арности явно описано. |
| Общий шаблон | Один метод допускает разные применения с учётом `required`. Проверяются свежий `nil` при пропуске, явный ноль и положение правой группы. |
| Скаляры/Arrays/Structure/ссылки | Подготовка не теряет фактический тип, вложенность и идентичность; элемент остаётся одним аргументом. |
| Адаптивный вход | Пользователю не нужны ручной `record`, объявление типа для каждой разновидности или локальная копия адаптера. |
| Перегрузки | Проверены Maybe/Result/Array-пересечения, callable как Structure, TYPE-токен как Structure; нет выбора по порядку объявления. |
| Контекст | Имена с видимым принимающим объявлением `context` используют текущую цепочку вызовов; остальные остаются лексическими. Перенос исходного вхождения сохраняет его контекст, служебные поля не подменяют окружение. |
| Мутация | Цель записи остаётся исходной целью; копия значения не выдаётся за ссылку на цель. |
| TYPE | `type` не совпадает по смыслу с `types`, `Name :: DATA` или `return`. `->` принимает полные токены и не открывает внутреннюю модель как список входов. |
| Генерация | Зарегистрированная форма в `sys.operators` и известное описание доступны без запуска тела. Вычисленные значения подставляются по востребованности. |

### 10.3. Pattern и общие профили

Проверить одинаковыми сценариями текст, плотный числовой Array, Array строк, смешанную Structure, ссылки и Array узлов. Нужны пустой источник, нулевой литерал, None и успешный нулевой Match, альтернативы с возвратом, повторение без продвижения, captures и `sameAs`.

Для текста отдельно проверить Unicode/байтовые профили и исходные смещения; для Arrays — целостность вложенного элемента и требования результата `replace/split`. Неверный predicate должен отвергаться при построении `satisfy`, в том числе перед сопоставлением с пустым источником. Неверный литерал проверяется в документированной фазе.

Для `times`, `atLeast`, `atMost`, `optional` и `repeated` сохранить границы и порядок кандидатов. Нельзя считать семантически одинаковыми `times(p n)` и `repeated(p, minimum := n)`.

### 10.4. Режимы исполнения и статусы

После переноса выполнить проверки интерпретатор/интерпретатор, интерпретатор/native, native/интерпретатор, native/native, где эти пути поддержаны проектом. Проверка Markdown, поиск имён или построение графа не заменяют исполнение.

Проверки охватывают общий путь аргументов и результатов, включая точки AR01/AE01 и публичную обработку ошибок regex. Требуемое поведение каждой проверки определяется выбранным договором операции.

## 11. Порядок интеграции общих механизмов

1. Фактические владельцы и все действующие экспорты перечисляются в текущем каталоге; новые операции проходят тот же полный аудит.
2. Канонические имена соответствуют таблице миграции; совместимые aliases отсутствуют.
3. Публикация связывает обычную и операндную формы с общими принимающими ролями и явным контекстом семантического семейства.
4. Конструкторы и `bind` используют общий адаптер значений; `type` возвращает каноническую TypeRef, `->` сохраняет полные TYPE-требования.
5. Сравнение, источники Pattern и движки общие; текстовые и числовые правила находятся в их явных профилях.
6. Изменение реализации сопровождается обновлением каталога, коротких примеров и проверкой наблюдений приёмки.

Единое ядро использует общий библиотечный код на LMX, две формы каждого установленного имени, полные контракты узлов и клиентские примеры без повторяющейся обвязки.
