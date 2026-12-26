# Библиотека операций на ядрах 218 и 219

Первая опись на ядре 218. Linux x86-64, Tool от `05ae3c39d2`, seed `c668f0e54`, LM3 runner в короткой
сборке и TinyCC 0.9.27. Состав сверён с [каталогом](catalog.json) и
[порядком сборки](tools/assemble.py). Это 216 публичных имён, 228 вариантов
и 46 файлов в `src/`. Первая опись описывает исходный черновик. Результаты
проверок по `tests/` после неё собраны ниже.

## Повтор на ядре 219

[Результаты и воспроизводимые пробы](validation/219/README.md).
Вызов `length(@independent\RxSlotPatch)` дал 0 в собранной программе и 5 в LM3.
Со скобками вокруг пути получено 5 на обоих путях. Совпали также ответы
`type(x)` для числа и массива. Для `Receivers_FxKernelSignatureAPI` временный
вариант с результатом `[]int` дал 42 через указатель. Исходный договор
с результатом `@` по-прежнему останавливает Tool с отказом 11.

## Проверки после первой описи

- [Числа, контейнеры и тип значения](validation/basic/README.md). На ядре 218 C для старого `FxValueType\type` содержал самовызов. При запуске TinyCC-программы получался сигнал 11. После разделения имён правильные дескрипторы `int` и `double` подтверждены обоими путями. Ниже сохранены исходные измерения Е1.
- [FxKernel и отдельные программы на LMX](validation/bridge/README.md). Проверки 19 договоров и дополнительного вызова AE01, с подсчётом мест и ограничениями для каждого.
- [Все 228 вариантов и их зависимости](validation/coverage/variants.tsv), [программы из книг и пилот partial](validation/coverage/README.md). В 200 проекциях есть ссылки на мост. У 28 остальных отмечены конкретные ограничения или подтверждённые вызовы.
- [Повторная проверка `partial`](validation/coverage/README.md#пилот-partial). В 40 программах добавлены списки отказов. По решению автора от 26 декабря одно значение пишется `prefix := [4]`; измерения ниже сделаны до него, с `(4)`. В `s2607/02a` с явным путём к телу больше нет отказа 11 про `FxArity`. Tool 218 сообщает о нехватке мест и о вызове с отказом в корне (15). Письмо требует обработчика. Обе пробы `length(prefix)` с `(4)` и `[4]` не дошли до результата. Отдельный контроль локального массива `[4]` даёт длину 1 и значение 4 обоими путями.
- [Текст и числа](validation/text/README.md), [списки](validation/lists/README.md), [Regex](validation/regex/README.md). Проверки значений отделены от проверок адресов. В шести методах чтения совпадений и захватов добавлены пропущенные списки отказов.

## Загрузка и отдельная операция

- В одном файле с порядком исходников из сборщика Tool отказывается даже
  на контрольном входе `return: 7`. Первый отказ, 15, относится к `merge` в
  `RxPrimitiveOpen\open`. Следом — `merge` в `RxCursorFactory\make` и
  сравнение в `RxPrimitiveStep\step`. LM3 прочитал тот же текст и вернул 7
  на контрольном входе.
- При `packages: Receivers` и одном
  `Receivers/Receivers.lm2` с этими же 46 исходниками Tool отказывается
  на `Receivers_FxKernelSignatureAPI`, код 11
  (`a declaration spells a type word that is no system TYPE and no type
  of the unit`). Контроль `Receivers.Tiny\go(6)` с объявлением `Tiny`
  в одноимённом файле переведён. Когда `Tiny` и ещё одна структура
  лежат в двух отдельных файлах одной папки, код 15 на `Receivers.Tiny`.
  Изолированный `fill` в однофайловом пакете найден, первый отказ 15
  на копировании списка `throws` из отсутствующей зависимости.
  Отдельно проверен отказ 15 для `include: "library.lmx"`.
  LM3 runner принимает один текст и в этих пробах не загружает пакеты
  из рецепта Tool.
- С одним исходным телом прямые вызовы `FxIdentity\identity(6)`,
  `FxValueType\type(6)` и `FxRecordOperands\record(@n)` проходят
  Tool и LM3. Для `identity` проверен результат 6, для `type` —
  ненулевой результат, для `record` — сохранение адреса `@n`.
  Для `FxOrElse\orElse` проверено, что пустой `FxMaybe` возвращает
  адрес запасного значения, а заполненный возвращает адрес своего значения.
  Сравнение `FxValueType\type(6) = type(6)` отдельно проходит LM3.
  Tool отказывает на правом `type(6)` для значения, которое не Array.
  Для `FxSign\sign(@n)` при `n :int -5` LM3 подтвердил -1. Tool
  остановился на вычитании сравнений с кодом 15. Развёртывание в
  два условия перешло к отказу на самом `>` через `value@`.
  В отдельной пробе с автоматическим `T :lmx` и входом `value :T`
  оба пути дали -1, 0 и 1 на целых -5, 0 и 5. Вход `value :@T`
  переведён в C, но LM3 отказался создать место этого TYPE.
  Для `gcd` и `lcm` рецепт без `packages: number` остановился на
  зависимости `number.bigint`. С этим пакетом исходные тела остановились
  на имени `first`, объявленном в строке `bigint: first second`. После
  развёртывания строки в два объявления контроль `gcd(-54 24) = 6`
  прошёл в сборке TinyCC и в отдельном LM3 runner с `packages: number`.

Замер одной операции, по одному телу из исходников. Ниже размер файла
программных данных `lmx.lmx`, исполняемого файла и медиана шести
повторных нативных запусков после первого. Каждая программа вернула 0,
интерпретатор дал то же значение. В графе пробы ровно один библиотечный
метод. Измеренное время зависит от параллельной нагрузки.

| Вход | lmx.lmx, байт | lmx, байт | Медиана, мс |
| --- | ---: | ---: | ---: |
| Контроль `return: 6 != 6` | 69 | 2 171 856 | 1,883 |
| `FxIdentity\identity(n) != 6`, `n :int 6` | 189 | 2 172 144 | 2,560 |
| `got :@ FxRecordOperands\record(@n)`, затем `got != @n` | 350 | 2 172 128 | 1,943 |

Эта проба использует явный путь к одному телу с его DATA. По
[договору пробного `partial`](../../../../dev/k3-actors/fable/FXKERNEL-CONTRACT-PARTIAL-20261225.md)
исходники остаются в `src/`. Сборка объединит их в `fun.lm2`,
полный путь — `fun.const\partial`. По [правилу fable_pc](../../../../dev/k3-actors/fable/LANGUAGE-METHODS-BY-NAME-20261225.md),
раздел 6, голое имя выбирается после своих и импортированных.
Строки `sys.operators` со знаком, сторонами и операцией извлекаются
при сборке из текстов библиотеки. Вызов через поле ещё предстоит проверить.

В каталоге одиннадцать операторных входов с `role-aware-translator`.
`identity` и `record` требуют автоматический TYPE и целую запись
значения соответственно. `uncurry` принимает callable, TYPE и имена
исходов. `replaceFirst` и `replace` различают источник, Pattern или
литерал и форму замены. Эти три профиля отложены.
`iterateUntilStop` принимает исходные объявления
и тело. `times`, `atLeast`, `atMost`, `optional` и `between` оставляют
роли в обычном объявлении. Успех `identity` относится к прямому вызову.

## Короткие программы для ядра

Счёт по `src/` без комментариев и строк. Для вызовов через поле взяты
[строки finder](../../../../dev/k3-work/finder/FIELD-CALLS.tsv) с
полем без именованной сигнатуры: 387 кандидатов по имени поля, в том числе
24 с именованным аргументом. Для `merge` и формы `sys` лексический
счёт сверён с [таблицей finder](../../../../dev/k3-work/finder/LIBRARY-ASKS-KERNEL.tsv).
Числа показывают места в тексте, где эта форма написана.

В каждой пробе тело `run` ниже заменяется строкой из таблицы.
Для `copy`, `merge` и `sys` с несколькими строками декларация
стоит непосредственно перед вызовом. Прямой `Other\go()` даёт 7
в обеих проверках.

```lmx
Other:
    return: int
    go:
        return: 7
Model:
    n :int 1
    f :@ @(Other\go)
Probe:
    return: int
    run:
        return: Other\go()
Probe\run()
```

| Конструкция | Мест | Минимальное тело | Tool 218 | LM3 |
| --- | ---: | --- | --- | --- |
| Вызов через поле | 387 кандидатов | `return: Model\f()` | 15, путь через `f` | 1, форма оператора не исполняется |
| `merge` в теле | 86 | `x :@ merge(@Model, ())`, затем `return: x != 0` | 15, вызов `merge` | 1, вызов не указывает на метод программы |
| `copy` вне `throws` | 58 | `x :@ copy(@Model)`, затем `return: x != 0` | 15, вызов `copy` | 1, вызов не указывает на метод программы |
| `sys.resize` | 60 | `a :[]char "a"`, затем `sys.resize(a, 2)` и `return: length(a)` | 11, раздел 7l | 1, вызов не указывает на метод программы |
| `sys.reserve` | 1 | заменить `sys.resize` на `sys.reserve` | 11, раздел 7l | 1, вызов не указывает на метод программы |
| `sys.capacity` | 0 | `a :[]char "a"`, затем `return: sys.capacity(a)` | 11, раздел 7l | 1, вызов не указывает на метод программы |
| `FxKernel\signature` | 53 из 107 прямых вызовов моста | `return: FxKernel\signature(@(Other\go)) != 0` | 11, `FxKernel` не объявлен | 1, вызов не указывает на метод программы |
| `satisfies` | 0 | `return: satisfies(@Model, @Model)` | 15, вызов `satisfies` | 1, вызов не указывает на метод программы |
| `call` | 0 | `return: call(@(Other\go), ())` | 15, вызов `call` | 1, вызов не указывает на метод программы |
| `dispatch` | 0 прямых | `return: dispatch(@Model, "f", ())` | 15, вызов `dispatch` | 1, вызов не указывает на метод программы |
| `retryable` | 0 | `return: retryable(1)` | 15, вызов `retryable` | 1, вызов не указывает на метод программы |
| `yield:` | 1 | `yield:` с вложенным `return: 7`, затем `return: 0` | 15, форма `yield` | 1, форма оператора не исполняется |

Для интерпретатора убрать последнюю строку `Probe\run()` и передать
путь к файлу собранному LM3 runner через stdin. Для Tool положить код в
`case.lm2`, создать пустой каталог `examples` и выходной каталог `out`,
затем вызвать `/path/to/lmx recipe.lm2 . case.lm2 out` с таким рецептом:

```lmx
recipe:
    program: examples
    product: "lmx.c"
    checks:
```

Отдельно 299 `throws: copy(...)`. Отказ на списке исходов в пробе
`fill` зависит от присутствия настоящего владельца списка.
[Таблица из 17 имён](../../../../dev/k3-work/finder/LIBRARY-FORMS-17.tsv)
различает `throw:`, `throws:`, поля списка и строки. Число написаний имени
само по себе не показывает нехватку механизма `throws`. В
[kernel_contracts.lmx](src/kernel_contracts.lmx) 19 объявлений API. Отдельно
есть `attemptAccepted` в [coreComparisonExamples.lmx](src/coreComparisonExamples.lmx)
с двумя вызовами. Отказ на имени моста не определяет какие из этих
договоров можно выразить средствами языка.

## Результаты по именам

[Скрипт](tools/kernel_status.py) берёт пути и входы из каталога и оставляет
исходные объявления в порядке сборщика. Набор объявлений для одной пробы
замкнут по буквальным ссылкам на имена верхнего уровня. Это
приближение к области разрешения имён. Оно может захватывать соседнее
тело, а имя, спрятанное в строке, само по себе зависимость не добавляет.

Tool берёт адрес целевого метода, чтобы запросить его тело в C. В таблице
`C` означает найденное определение. Адресная проба может отказать раньше
прямого вызова, в частности на вычисляемом входе, и не подменяет
проверку типов аргументов. LM3 вызывает путь явно с условными входами
из каталога и возвращает 1 после конца вызова. Диагностика LM3 может
относиться к этим входам. Для `identity` и `type` дополнительно проверены
обычные вызовы с автоматически полученным TYPE выше. При истечении
лимита 14 секунд первой диагностики нет.

```sh
python3 -B tools/kernel_status.py /path/to/lmx /path/to/lm3 --jobs 6 --timeout 14
python3 -B tools/kernel_status.py /path/to/lmx /path/to/lm3 --match '^(identity|record|type)$'
python3 -B tools/kernel_status.py /path/to/lmx /path/to/lm3 --body-only --timeout 12 --match '^(partial|foldl|hasPrefix|hasSuffix|fill|splice|replaceRange)$'
```

<!-- Начало результатов прогона -->

Итого 228 адресных проб Tool (0 × 2, 10 × 17, 11 × 12, 15 × 47, timeout × 150) и 228 явных запусков LM3 (0 × 4, 1 × 224).
150 проб с лимитом повторены без связанных объявлений (11 × 9, 15 × 132, timeout × 9).
Этот отдельный результат показывает, где останавливается тело в одиночку.
Обозначение T1 соответствует `throws list (what is copied is no list and no method of the program)`.

Повторяющиеся первые сообщения LM3:

- I1 — `a call of what is not one method of the program is not interpreted yet`.
- I2 — `a path through a pointer to no Structure is not interpreted yet`.
- I3 — `a dereference of a null pointer`.
- I4 — `a place of this TYPE is not interpreted yet`.
- I5 — `a name that no place of the method has is not interpreted yet`.
- I6 — `a length of what is no Array and no pointer to a Structure is not interpreted yet`.
- I7 — `a failure that no caller handles left the method that was started`.
- I8 — `a parent of what is no pointer to a Structure is not interpreted yet`.

| Имя | Вариант и путь | Объявлений | Tool, первая диагностика | LM3 |
| --- | --- | ---: | --- | --- |
| `types` | [`RxTypes\types`](src/reflection.lmx) · default | 2 | 15, `the TYPE of a value that is no Array, as a value i [in RxTypesInto\types]` | 1, I1 |
| `names` | [`RxNames\names`](src/reflection_bridges.lmx) · default | 46 | 11, `the name is not declared FxKernel [in RxNames\names]` | 1, I1 |
| `signature` | [`RxSignature\signature`](src/reflection_bridges.lmx) · default | 46 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `->` | [`` FxToTokens\`->` ``](src/fn_operand.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I4 |
| `curry` | [`FxLambda\lambda`](src/generic_functions.lmx) · default | 55 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `apply` | [`FxApply\apply`](src/generic_runtime.lmx) · default | 45 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `partial` | [`FxPartial\partial`](src/generic_functions.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `uncurry` | [`FxUncurry\uncurry`](src/generic_functions.lmx) · default | 54 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `flip` | [`FxFlip\flip`](src/generic_functions.lmx) · default | 54 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `compose` | [`FxCompose\compose`](src/generic_combinators.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `identity` | [`FxIdentity\identity`](src/generic_combinators.lmx) · default | 1 | лимит 14 с. Одно объявление — 15, `A name whose TYPE is not known here is not written yet. arg [in FxIdentity\identity]` | 1, `the address of what is no place of an activation is not interpreted yet` |
| `map` | [`FxMap\map`](src/collections.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `filter` | [`FxFilter\filter`](src/collections.lmx) · default | 47 | 10, без дополнительной строки | 1, I1 |
| `foldl` | [`FxFold\fold`](src/collections.lmx) · default | 46 | лимит 14 с. Одно объявление — 11, `the name is not declared FxSeqInfo [in FxFold\fold]` | 1, I1 |
| `zip` | [`FxZip\zip`](src/collections.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `zipWith` | [`FxZipWith\zipWith`](src/collections.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `scanl` | [`FxScan\scan`](src/collections.lmx) · default | 46 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `bind` | [`FxBind\bind`](src/containers.lmx) · Maybe | 48 | лимит 14 с. Одно объявление — лимит 12 с | 1, I3 |
| `bind` | [`FxBindResult\bind`](src/containers.lmx) · Result | 48 | лимит 14 с. Одно объявление — лимит 12 с | 1, I3 |
| `bind` | [`FxListBind\bind`](src/containers.lmx) · Array | 48 | 15, `A name whose TYPE is not known here is not written yet. input [in FxListBind\bind]` | 1, I4 |
| `traverse` | [`FxTraverse\traverse`](src/collections.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `memoize` | [`FxMemo\memo`](src/generic_combinators.lmx) · default | 53 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `fix` | [`FxFix\fix`](src/generic_combinators.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `select` | [`RxSelect\select`](src/structures.lmx) · default | 49 | 10, без дополнительной строки | 1, I1 |
| `omit` | [`RxOmit\omit`](src/structures.lmx) · default | 48 | 10, без дополнительной строки | 1, I1 |
| `rename` | [`RxRename\rename`](src/reflection_bridges.lmx) · default | 1 | 15, `an operation whose operands only a conversion joins var@ [in RxRename\rename]` | 1, I6 |
| `reorder` | [`RxReorder\reorder`](src/structures.lmx) · default | 49 | 10, без дополнительной строки | 1, I1 |
| `project` | [`RxProject\project`](src/structures.lmx) · default | 50 | 10, без дополнительной строки | 1, I1 |
| `defaults` | [`RxDefaults\defaults`](src/structures.lmx) · default | 1 | 15, `A call of a method reached through a path is not written yet. merge [in RxDefaults\defaults]` | 1, I1 |
| `diff` | [`RxDiff\diff`](src/structures.lmx) · default | 1 | 15, `an input of the group has no TYPE text for the header of its functions` | 1, `more arguments than the method has inputs` |
| `patch` | [`RxPatch\patch`](src/structures.lmx) · default | 1 | 15, `A name whose TYPE is not known here is not written yet. change [in RxPatch\patch]` | 1, I4 |
| `bindFields` | [`RxBindFields\bindFields`](src/structures.lmx) · default | 2 | 15, `A call whose lexical parent is needed here is not written yet. code [in RxComposeData\composeData]` | 1, I8 |
| `derive` | [`RxDerive\derive`](src/structures.lmx) · default | 1 | 15, `A call of a method reached through a path is not written yet. merge [in RxDerive\derive]` | 1, I1 |
| `transpose` | [`FxTranspose\transpose`](src/collections.lmx) · default | 46 | лимит 14 с. Одно объявление — лимит 12 с | 1, I1 |
| `groupBy` | [`FxGroupBy\groupBy`](src/collections.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `lazy` | [`FxLazy\lazy`](src/generic_wrappers.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `force` | [`FxForce\force`](src/generic_wrappers.lmx) · default | 46 | 15, `A call of a method reached through a path is not written yet. copy [in FxForce\force]` | 1, I1 |
| `once` | [`FxOnce\once`](src/generic_wrappers.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `repeat` | [`FxRepeat\repeat`](src/generic_wrappers.lmx) · default | 50 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet repeat [in AstraKernelStatus\run]` | 1, I1 |
| `runUntil` | [`FxUntil\runUntil`](src/generic_wrappers.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `retryCall` | [`FxRetry\retryCall`](src/generic_wrappers.lmx) · default | 50 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet retryCall [in AstraKernelStatus\run]` | 1, I7 |
| `bracket` | [`FxAround\around`](src/generic_wrappers.lmx) · default | 46 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet around [in AstraKernelStatus\run]` | 1, I1 |
| `recover` | [`FxRecover\recover`](src/generic_wrappers.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `adapter` | [`FxAdapter\adapter`](src/generic_combinators.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `permute` | [`FxPermute\permute`](src/generic_combinators.lmx) · default | 53 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `overload` | [`FxOverload\overload`](src/generic_combinators.lmx) · default | 55 | лимит 14 с. Одно объявление — 15, T1 | 1, I6 |
| `predicate` | [`FxPredicate\predicate`](src/generic_combinators.lmx) · default | 45 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `guard` | [`FxGuard\guard`](src/generic_combinators.lmx) · default | 58 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `trace` | [`FxTrace\trace`](src/generic_wrappers.lmx) · default | 54 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `contract` | [`FxContract\contract`](src/generic_combinators.lmx) · default | 57 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `composeData` | [`RxComposeData\composeData`](src/structures.lmx) · default | 1 | 15, `A call whose lexical parent is needed here is not written yet. code [in RxComposeData\composeData]` | 1, I8 |
| `record` | [`FxRecordOperands\record`](src/generic_functions.lmx) · default | 1 | C | 0, `1` |
| `some` | [`FxSome\some`](src/containers.lmx) · default | 2 | 15, `A call of a method reached through a path is not written yet. merge [in FxSome\some]` | 1, I1 |
| `none` | [`FxNone\none`](src/containers.lmx) · default | 2 | 15, `A call of a method reached through a path is not written yet. merge [in FxNone\none]` | 1, I1 |
| `ok` | [`FxOk\ok`](src/containers.lmx) · default | 2 | 15, `A call of a method reached through a path is not written yet. merge [in FxOk\ok]` | 1, I1 |
| `err` | [`FxErr\err`](src/containers.lmx) · default | 2 | 15, `A call of a method reached through a path is not written yet. merge [in FxErr\err]` | 1, I1 |
| `list` | [`FxList\list`](src/containers.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `done` | [`FxDone\done`](src/containers.lmx) · default | 2 | 15, `A call of a method reached through a path is not written yet. merge [in FxDone\done]` | 1, I1 |
| `more` | [`FxMore\more`](src/containers.lmx) · default | 2 | 11, `the name is not declared FxKernel [in FxMore\more]` | 1, I1 |
| `trampoline` | [`FxTrampoline\trampoline`](src/containers.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `range` | [`FxSeqRange\range`](src/sequences.lmx) · default | 46 | 11, `the name is not declared FxKernel [in FxSeqInfo\get]` | 1, I7 |
| `range` | [`FxProfileRange\range`](src/sequence_profiles.lmx) · profile | 50 | 10, без дополнительной строки | 1, I3 |
| `slice` | [`FxSeqSlice\slice`](src/sequences.lmx) · default | 45 | 10, без дополнительной строки | 1, I1 |
| `reverse` | [`FxSeqReverse\reverse`](src/sequences.lmx) · default | 45 | 10, без дополнительной строки | 1, I1 |
| `concat` | [`FxSeqConcat\concat`](src/sequences.lmx) · default | 45 | 10, без дополнительной строки | 1, I1 |
| `compress` | [`FxSeqCompress\compress`](src/sequences.lmx) · default | 47 | 10, без дополнительной строки | 1, I1 |
| `any` | [`FxSeqAny\any`](src/sequences.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `all` | [`FxSeqAll\all`](src/sequences.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `index` | [`FxSeqIndex\index`](src/sequences.lmx) · default | 50 | лимит 14 с. Одно объявление — лимит 12 с | 1, I1 |
| `count` | [`FxSeqCount\count`](src/sequences.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `replaceRange` | [`FxSeqReplaceRange\replaceRange`](src/sequences_mutation.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `splice` | [`FxSeqSplice\splice`](src/sequences_mutation.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `append` | [`FxSeqAppend\append`](src/sequences_mutation.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `insert` | [`FxSeqInsert\insert`](src/sequences_mutation.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `deleteAt` | [`FxSeqDeleteAt\deleteAt`](src/sequences_mutation.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, `an occurrence that the activation does not have is not interpreted yet` |
| `literal` | [`RxLiteral\literal`](src/regex/primitives.lmx) · default | 63 | лимит 14 с. Одно объявление — 11, `the name is not declared RxPrimitiveMake [in RxLiteral\literal]` | 1, `` the running program holds no machine code of a method whose address is taken as `@`: probe `` |
| `oneOf` | [`RxMembers\oneOf`](src/regex/primitives.lmx) · default | 67 | лимит 14 с. Одно объявление — 11, `the name is not declared RxClassMake [in RxMembers\oneOf]` | 1, I1 |
| `noneOf` | [`RxMembers\noneOf`](src/regex/primitives.lmx) · default | 67 | лимит 14 с. Одно объявление — 11, `the name is not declared RxClassMake [in RxMembers\noneOf]` | 1, I1 |
| `within` | [`RxWithin\within`](src/regex/primitives.lmx) · default | 65 | лимит 14 с. Одно объявление — 15, `A call of a method reached through a path is not written yet. merge [in RxWithin\within]` | 1, I1 |
| `satisfy` | [`RxSatisfy\satisfy`](src/regex/primitives.lmx) · default | 66 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `boundaryOf` | [`RxBoundaryOf\boundaryOf`](src/regex/primitives.lmx) · default | 66 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `sameAs` | [`RxSameAs\sameAs`](src/regex/primitives.lmx) · default | 65 | лимит 14 с. Одно объявление — 15, `A call of a method reached through a path is not written yet. merge [in RxSameAs\sameAs]` | 1, I1 |
| `then` | [`RxSequence\then`](src/regex/combinators.lmx) · Pattern | 75 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `choice` | [`RxChoice\choice`](src/regex/combinators.lmx) · default | 73 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `repeated` | [`RxRepeated\repeated`](src/regex/combinators.lmx) · default | 75 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet repeated [in AstraKernelStatus\run]` | 1, I5 |
| `atomic` | [`RxAtomic\atomic`](src/regex/combinators.lmx) · default | 72 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `capture` | [`RxCapture\capture`](src/regex/combinators.lmx) · default | 74 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `ahead` | [`RxAhead\ahead`](src/regex/combinators.lmx) · default | 70 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `notAhead` | [`RxNotAhead\notAhead`](src/regex/combinators.lmx) · default | 70 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `behind` | [`RxBehind\behind`](src/regex/combinators.lmx) · default | 70 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `notBehind` | [`RxNotBehind\notBehind`](src/regex/combinators.lmx) · default | 70 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `utf8Text` | [`RxUtf8Text\utf8Text`](src/regex/text.lmx) · default | 60 | лимит 14 с. Одно объявление — 11, `the name is not declared RxTextViewMake [in RxUtf8Text\utf8Text]` | 1, I1 |
| `byteText` | [`RxByteText\byteText`](src/regex/text.lmx) · default | 60 | лимит 14 с. Одно объявление — 11, `the name is not declared RxTextViewMake [in RxByteText\byteText]` | 1, I1 |
| `matchAt` | [`RxMatchAt\matchAt`](src/regex/operations.lmx) · default | 72 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `wholeMatch` | [`RxWholeMatch\wholeMatch`](src/regex/operations.lmx) · default | 72 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `find` | [`RxFind\find`](src/regex/operations.lmx) · default | 75 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `eachMatch` | [`RxEachMatch\eachMatch`](src/regex/operations.lmx) · default | 76 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `contains` | [`RxContains\contains`](src/regex/operations.lmx) · default | 76 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `hasPrefix` | [`RxHasPrefix\hasPrefix`](src/regex/operations.lmx) · default | 73 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `hasSuffix` | [`RxHasSuffix\hasSuffix`](src/regex/operations.lmx) · default | 72 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `matches` | [`RxMatches\matches`](src/regex/operations.lmx) · default | 73 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `matchedSpan` | [`RxMatchedSpan\matchedSpan`](src/regex/operations.lmx) · default | 6 | 15, `A call of a method reached through a path is not written yet. merge [in RxSpanMake\make]` | 1, I3 |
| `matchedValue` | [`RxMatchedValue\matchedValue`](src/regex/operations.lmx) · default | 50 | 11, `a failure of the method called is neither caught nor declared in the throws of the caller FxArity [in RxMatchedValue\matchedValue]` | 1, I3 |
| `captureSpans` | [`RxCaptureSpans\captureSpans`](src/regex/operations.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, `A name whose TYPE is not known here is not written yet. result [in RxCaptureSpans\captureSpans]` | 1, I3 |
| `lastCapture` | [`RxLastCapture\lastCapture`](src/regex/operations.lmx) · default | 55 | лимит 14 с. Одно объявление — 11, `the name is not declared RxCaptureLatest [in RxLastCapture\lastCapture]` | 1, I3 |
| `captureValue` | [`RxCaptureValue\captureValue`](src/regex/operations.lmx) · default | 57 | лимит 14 с. Одно объявление — 11, `the name is not declared RxLastCapture [in RxCaptureValue\captureValue]` | 1, I3 |
| `captureValues` | [`RxCaptureValues\captureValues`](src/regex/operations.lmx) · default | 53 | лимит 14 с. Одно объявление — лимит 12 с | 1, I3 |
| `replaceFirst` | [`RxReplaceFirst\replaceFirst`](src/regex/operations.lmx) · default | 84 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `replace` | [`RxReplace\replace`](src/regex/operations.lmx) · default | 84 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `split` | [`RxSplit\split`](src/regex/operations.lmx) · default | 78 | лимит 14 с. Одно объявление — 15, T1 | 1, I2 |
| `times` | [`RxRepeatOperands\times`](src/regex/operands.lmx) · default | 76 | лимит 14 с. Одно объявление — 15, T1 | 1, I5 |
| `atLeast` | [`RxRepeatOperands\atLeast`](src/regex/operands.lmx) · default | 76 | лимит 14 с. Одно объявление — 15, T1 | 1, I5 |
| `atMost` | [`RxRepeatOperands\atMost`](src/regex/operands.lmx) · default | 76 | лимит 14 с. Одно объявление — 15, T1 | 1, I5 |
| `optional` | [`RxOptionalOperand\optional`](src/regex/operands.lmx) · default | 76 | лимит 14 с. Одно объявление — 15, T1 | 1, I5 |
| `findFirst` | [`FxFindFirst\findFirst`](src/coreComparisonGroups.lmx) · default | 50 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `allOf` | [`FxAllOf\allOf`](src/coreComparisonGroups.lmx) · default | 57 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `equalFields` | [`FxEqualFields\equalFields`](src/coreComparisonGroups.lmx) · default | 45 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `retryPost` | [`FxRetryPost\retryPost`](src/coreComparisonGroups.lmx) · default | 52 | 15, `A call of a method reached through a path is not written yet. merge [in FxRetryPost\retryPost]` | 1, I7 |
| `between` | [`FxBetween\between`](src/coreComparisonExamples.lmx) · default | 1 | 15, `an operation whose operands only a conversion joins var@ [in FxBetween\between]` | 1, I6 |
| `iterateUntilStop` | [`FxIterateUntilStop\iterateUntilStop`](src/coreComparisonExamples.lmx) · default | 46 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `sort` | [`FxSort\sort`](src/corePerlExamples.lmx) · default | 49 | лимит 14 с. Одно объявление — лимит 12 с | 1, I1 |
| `unique` | [`FxUnique\unique`](src/corePerlExamples.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `take` | [`FxStdCut\take`](src/coreStandardFunctional.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `drop` | [`FxStdCut\drop`](src/coreStandardFunctional.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `splitAt` | [`FxStdCut\splitAt`](src/coreStandardFunctional.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `takeWhile` | [`FxStdPrefix\takeWhile`](src/coreStandardFunctional.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `dropWhile` | [`FxStdPrefix\dropWhile`](src/coreStandardFunctional.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `span` | [`FxStdPrefix\span`](src/coreStandardFunctional.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `partition` | [`FxStdPartition\partition`](src/coreStandardFunctional.lmx) · default | 52 | 10, без дополнительной строки | 1, I1 |
| `enumerate` | [`FxStdEnumerate\enumerate`](src/coreStandardFunctional.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `windows` | [`FxStdWindows\windows`](src/coreStandardFunctional.lmx) · default | 48 | 10, без дополнительной строки | 1, I1 |
| `chunks` | [`FxStdChunks\chunks`](src/coreStandardFunctional.lmx) · default | 49 | 10, без дополнительной строки | 1, I1 |
| `intersperse` | [`FxStdIntersperse\intersperse`](src/coreStandardFunctional.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `join` | [`FxStdJoin\join`](src/coreStandardFunctional.lmx) · Array | 50 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `join` | [`FxTextJoin\join`](src/sequence_profiles.lmx) · text | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `unzip` | [`FxStdUnzip\unzip`](src/coreStandardFunctional.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `foldr` | [`FxStdRightFold\foldr`](src/coreStandardFunctional.lmx) · default | 57 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `scanr` | [`FxStdRightFold\scanr`](src/coreStandardFunctional.lmx) · default | 57 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `filterMap` | [`FxStdMaybeMap\filterMap`](src/coreStandardFunctional.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `mapWhile` | [`FxStdMaybeMap\mapWhile`](src/coreStandardFunctional.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `findMap` | [`FxStdMaybeMap\findMap`](src/coreStandardFunctional.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `mapAccumL` | [`FxStdMapAccum\mapAccumL`](src/coreStandardFunctional.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `mapAccumR` | [`FxStdMapAccum\mapAccumR`](src/coreStandardFunctional.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `groupAdjacent` | [`FxStdGroupAdjacent\groupAdjacent`](src/coreStandardFunctional.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `replicate` | [`FxStdReplicate\replicate`](src/coreStandardFunctional.lmx) · default | 46 | 15, `A field named as an operand is not written yet in this position. make [in FxStdReplicate\replicate]` | 1, `an occurrence that the activation does not have is not interpreted yet` |
| `cycle` | [`FxStdCycle\cycle`](src/coreStandardFunctional.lmx) · default | 48 | 10, без дополнительной строки | 1, I1 |
| `cycle` | [`FxTextCycle\cycle`](src/sequence_profiles.lmx) · text | 49 | 10, без дополнительной строки | 1, I1 |
| `starmap` | [`FxStdStarMap\starmap`](src/coreStandardFunctional.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `zipLongest` | [`FxStdZipLongest\zipLongest`](src/coreStandardFunctional.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `collect` | [`FxStdCollect\collect`](src/coreStandardFunctional.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, `an occurrence that the activation does not have is not interpreted yet` |
| `includes` | [`FxStdMembership\includes`](src/coreStandardFunctional.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `adjoin` | [`FxStdAdjoin\adjoin`](src/coreStandardFunctional.lmx) · default | 53 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `union` | [`FxStdSets\union`](src/coreStandardFunctional.lmx) · default | 55 | лимит 14 с. Одно объявление — 15, T1 | 1, `a group of several expressions has no one value` |
| `intersection` | [`FxStdSets\intersection`](src/coreStandardFunctional.lmx) · default | 55 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `difference` | [`FxStdSets\difference`](src/coreStandardFunctional.lmx) · default | 55 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `symmetricDifference` | [`FxStdSets\symmetricDifference`](src/coreStandardFunctional.lmx) · default | 55 | лимит 14 с. Одно объявление — 15, T1 | 1, `a group of several expressions has no one value` |
| `isSubset` | [`FxStdSubset\isSubset`](src/coreStandardFunctional.lmx) · default | 56 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `mapOption` | [`FxMapOption\mapOption`](src/coreStandardObjects.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I3 |
| `filterOption` | [`FxFilterOption\filterOption`](src/coreStandardObjects.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I3 |
| `orElse` | [`FxOrElse\orElse`](src/coreStandardObjects.lmx) · default | 2 | C | 1, I3 |
| `orElseGet` | [`FxOrElseGet\orElseGet`](src/coreStandardObjects.lmx) · default | 47 | 15, `A group that holds several values here is not written yet. fallback [in FxOrElseGet\orElseGet]` | 1, I3 |
| `orElseOption` | [`FxOrElseOption\orElseOption`](src/coreStandardObjects.lmx) · default | 47 | 15, `A group that holds several values here is not written yet. fallback [in FxOrElseOption\orElseOption]` | 1, I3 |
| `foldOption` | [`FxFoldOption\foldOption`](src/coreStandardObjects.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I3 |
| `flattenOption` | [`FxFlattenOption\flattenOption`](src/coreStandardObjects.lmx) · default | 2 | 15, `a pointer place takes a target of its Model's own layout: this one is not told to be one result [in FxFlattenOption\flattenOption]` | 1, I3 |
| `mapResult` | [`FxMapResult\mapResult`](src/coreStandardObjects.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I3 |
| `mapErr` | [`FxMapErr\mapErr`](src/coreStandardObjects.lmx) · default | 49 | лимит 14 с. Одно объявление — лимит 12 с | 1, I3 |
| `orElseResult` | [`FxOrElseResult\orElseResult`](src/coreStandardObjects.lmx) · default | 48 | лимит 14 с. Одно объявление — лимит 12 с | 1, I3 |
| `foldResult` | [`FxFoldResult\foldResult`](src/coreStandardObjects.lmx) · default | 48 | лимит 14 с. Одно объявление — лимит 12 с | 1, I3 |
| `attempt` | [`FxAttemptResult\attempt`](src/coreStandardObjects.lmx) · default | 50 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet attempt [in AstraKernelStatus\run]` | 1, I1 |
| `tap` | [`FxTap\tap`](src/coreStandardObjects.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `findField` | [`FxFindField\findField`](src/coreStandardObjects.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, `an Array that a copy or merge gives is not interpreted yet` |
| `hasField` | [`FxHasField\hasField`](src/coreStandardObjects.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, `an Array that a copy or merge gives is not interpreted yet` |
| `getField` | [`FxGetField\getField`](src/coreStandardObjects.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, `an Array that a copy or merge gives is not interpreted yet` |
| `assoc` | [`FxAssoc\assoc`](src/coreStandardLisp.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `pairlis` | [`FxPairlis\pairlis`](src/coreStandardLisp.lmx) · default | 49 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet pairlis [in AstraKernelStatus\run]` | 1, I1 |
| `getProperty` | [`FxGetProperty\getProperty`](src/coreStandardLisp.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `setProperty` | [`FxSetProperty\setProperty`](src/coreStandardLisp.lmx) · default | 51 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `removeProperty` | [`FxRemoveProperty\removeProperty`](src/coreStandardLisp.lmx) · default | 50 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `getProperties` | [`FxGetProperties\getProperties`](src/coreStandardLisp.lmx) · default | 52 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `asOperand` | [`FxAsOperand\asOperand`](src/coreStandardLisp.lmx) · default | 61 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet asOperand [in AstraKernelStatus\run]` | 1, `the address of what is no place of an activation is not interpreted yet` |
| `mismatch` | [`FxMismatch\mismatch`](src/coreStandardLisp.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `searchSequence` | [`FxSearchSequence\searchSequence`](src/coreStandardLisp.lmx) · default | 50 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `substitute` | [`FxSubstitute\substitute`](src/coreStandardLisp.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `indexOf` | [`FxIndexOf\indexOf`](src/coreStandardText.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `lastIndexOf` | [`FxLastIndexOf\lastIndexOf`](src/coreStandardText.lmx) · default | 47 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet lastIndexOf [in AstraKernelStatus\run]` | 1, I1 |
| `compare` | [`FxCompare\compare`](src/coreStandardText.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `trim` | [`FxTrim\trim`](src/coreStandardText.lmx) · default | 52 | 11, `return: value in a method whose group describes no result return [in FxTrim\trim]` | 1, `a return: with a value where the group describes no result is not interpreted yet` |
| `trim` | [`FxTextTrim\trim`](src/sequence_profiles.lmx) · text | 51 | 15, `an input of the group has no TYPE text for the header of its functions` | 1, `more arguments than the method has inputs` |
| `trimStart` | [`FxTrimStart\trim`](src/coreStandardText.lmx) · default | 52 | 11, `return: value in a method whose group describes no result return [in FxTrimStart\trim]` | 1, `a return: with a value where the group describes no result is not interpreted yet` |
| `trimStart` | [`FxTextTrim\trimStart`](src/sequence_profiles.lmx) · text | 51 | 15, `an input of the group has no TYPE text for the header of its functions` | 1, `more arguments than the method has inputs` |
| `trimEnd` | [`FxTrimEnd\trim`](src/coreStandardText.lmx) · default | 52 | 11, `return: value in a method whose group describes no result return [in FxTrimEnd\trim]` | 1, `a return: with a value where the group describes no result is not interpreted yet` |
| `trimEnd` | [`FxTextTrim\trimEnd`](src/sequence_profiles.lmx) · text | 51 | 15, `an input of the group has no TYPE text for the header of its functions` | 1, `more arguments than the method has inputs` |
| `padLeft` | [`FxPadLeft\pad`](src/coreStandardText.lmx) · default | 51 | 11, `return: value in a method whose group describes no result return [in FxPadLeft\pad]` | 1, `a return: with a value where the group describes no result is not interpreted yet` |
| `padLeft` | [`FxTextPad\padLeft`](src/sequence_profiles.lmx) · text | 50 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `padRight` | [`FxPadRight\pad`](src/coreStandardText.lmx) · default | 51 | 11, `return: value in a method whose group describes no result return [in FxPadRight\pad]` | 1, `a return: with a value where the group describes no result is not interpreted yet` |
| `padRight` | [`FxTextPad\padRight`](src/sequence_profiles.lmx) · text | 50 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `translate` | [`FxTranslate\translate`](src/coreStandardText.lmx) · default | 50 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `format` | [`FxFormat\format`](src/coreStandardText.lmx) · default | 45 | 10, без дополнительной строки | 1, `the library of this method is not among the components of the build (packages: number): number.bigint` |
| `format` | [`FxProfileFormat\format`](src/sequence_profiles.lmx) · profile | 48 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet format [in AstraKernelStatus\run]` | 1, `a group of several expressions has no one value` |
| `parse` | [`FxParse\parse`](src/coreStandardText.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I7 |
| `parse` | [`FxProfileParse\parse`](src/sequence_profiles.lmx) · profile | 48 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet parse [in AstraKernelStatus\run]` | 1, `a group of several expressions has no one value` |
| `removePrefix` | [`FxRemovePrefix\remove`](src/coreStandardText.lmx) · default | 48 | 11, `return: value in a method whose group describes no result return [in FxRemovePrefix\remove]` | 1, `a return: with a value where the group describes no result is not interpreted yet` |
| `removeSuffix` | [`FxRemoveSuffix\remove`](src/coreStandardText.lmx) · default | 48 | 11, `return: value in a method whose group describes no result return [in FxRemoveSuffix\remove]` | 1, `a return: with a value where the group describes no result is not interpreted yet` |
| `sum` | [`FxSum\sum`](src/coreStandardNumeric.lmx) · default | 47 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet sum [in AstraKernelStatus\run]` | 1, I1 |
| `product` | [`FxProduct\product`](src/coreStandardNumeric.lmx) · default | 47 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet product [in AstraKernelStatus\run]` | 1, I1 |
| `minimum` | [`FxMinimum\minimum`](src/coreStandardNumeric.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `maximum` | [`FxMaximum\maximum`](src/coreStandardNumeric.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `argMin` | [`FxArgMin\argMin`](src/coreStandardNumeric.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `argMax` | [`FxArgMax\argMax`](src/coreStandardNumeric.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `extrema` | [`FxExtrema\extrema`](src/coreStandardNumeric.lmx) · default | 50 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `min` | [`FxMin\min`](src/coreStandardNumeric.lmx) · default | 2 | 15, `an operation whose operands only a conversion joins [in FxNumericPair\choose]` | 0, `1` |
| `max` | [`FxMax\max`](src/coreStandardNumeric.lmx) · default | 2 | 15, `an operation whose operands only a conversion joins [in FxNumericPair\choose]` | 0, `1` |
| `minMax` | [`FxMinMax\minMax`](src/coreStandardNumeric.lmx) · default | 2 | 15, `an operation whose operands only a conversion joins < [in FxMinMax\minMax]` | 1, I1 |
| `clamp` | [`FxClamp\clamp`](src/coreStandardNumeric.lmx) · default | 4 | 15, `an operation whose operands only a conversion joins < [in FxClamp\clamp]` | 0, `1` |
| `sign` | [`FxSign\sign`](src/coreStandardNumeric.lmx) · default | 1 | 15, `an operation whose operands only a conversion joins - [in FxSign\sign]` | 1, `a comparison of unlike pointers is not interpreted yet` |
| `gcd` | [`FxGcd\gcd`](src/coreStandardNumeric.lmx) · default | 1 | 15, `A name that is not declared here is not written yet. first [in FxGcd\gcd]` | 1, `the library of this method is not among the components of the build (packages: number): number.bigint` |
| `lcm` | [`FxLcm\lcm`](src/coreStandardNumeric.lmx) · default | 2 | 15, `A name that is not declared here is not written yet. first [in FxLcm\lcm]` | 1, `the library of this method is not among the components of the build (packages: number): number.bigint` |
| `divMod` | [`FxDivMod\divMod`](src/coreStandardNumeric.lmx) · default | 1 | 15, `A name that is not declared here is not written yet. divisor [in FxDivMod\divMod]` | 1, `the library of this method is not among the components of the build (packages: number): number.bigint` |
| `type` | [`FxValueType\type`](src/operation_forms.lmx) · default | 1 | 15, `A name whose TYPE is not known here is not written yet. value [in FxValueType\type]` | 1, `the address of what is no place of an activation is not interpreted yet` |
| `arrayView` | [`RxArrayView\arrayView`](src/regex/source.lmx) · default | 56 | 11, `the name is not declared FxKernel [in FxSeqInfo\get]` | 1, I1 |
| `element` | [`RxElement\element`](src/regex/primitives.lmx) · default | 63 | лимит 14 с. Одно объявление — 11, `the name is not declared RxPrimitiveMake [in RxElement\element]` | 1, `` the running program holds no machine code of a method whose address is taken as `@`: probe `` |
| `equals` | [`FxEquals\equals`](src/coreGenericOperations.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `pipe` | [`FxPipe\pipe`](src/coreGenericOperations.lmx) · default | 47 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `retry` | [`FxRetryValue\retry`](src/coreGenericOperations.lmx) · default | 47 | 15, `the address of a method whose input has a computed declared value: a reference does not pass the mask of the inputs left out yet retry [in AstraKernelStatus\run]` | 1, I7 |
| `fill` | [`FxArrayFill\fill`](src/fill.lmx) · default | 48 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `lowerBound` | [`FxLowerBound\lowerBound`](src/lowerBound.lmx) · default | 46 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
| `last` | [`FxSeqLast\last`](src/last.lmx) · default | 50 | 10, без дополнительной строки | 1, I1 |
| `mapMany` | [`FxMapMany\mapMany`](src/collections.lmx) · default | 49 | лимит 14 с. Одно объявление — 15, T1 | 1, I1 |
