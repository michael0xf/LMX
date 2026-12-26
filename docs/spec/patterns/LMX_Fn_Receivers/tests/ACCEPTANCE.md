# Приёмка общего набора ресиверов ядра

**Статус:** подготовлены исходники и статическая проверка. Ни один пункт ниже
не отмечен выполненным настоящим LMX-ядром. Файл [STATIC_REPORT.json](STATIC_REPORT.json)
проверяет комплектность/сборку/скобки/структурные границы и не заменяет эту матрицу.

## Запускаемые подготовленные fixtures

Выполнение программы всегда начинается с обычного L3 Thread R0 без DATA и пользовательских аргументов. После подготовки графа уже работающий R0 либо достигнутый обработчик сообщения обычным вызовом `FxAllExamples\run()` выполняет подготовленные проверки. Выбор имени проверяемого метода не заменяет этот старт.

[run_all.lmx](../examples/run_all.lmx) явно вызывает:

1. [fn_and_assignment.lmx](../examples/fn_and_assignment.lmx): готовые TypeRef
   токены, uninit без payload, void, групповые перестановки и явный copy-stream.
2. [generic_callable_examples.lmx](../examples/generic_callable_examples.lmx):
   разнородные int/double/string входы, double/Structure/callable/void результаты,
   нулевая арность, префиксы 0/N, независимые ветви curry, uncurry/flip.
3. [structure_examples.lmx](../examples/structure_examples.lmx): выбор, перестановка,
   сохранение общих ссылок, diff/patch, defaults, bindFields с переопределением.
4. [fn_equivalence.lmx](../examples/fn_equivalence.lmx): оба направления именованного
   и построенного из типов требования, разные имена formal, void и нулевая арность.
5. [value_generic_examples.lmx](../examples/value_generic_examples.lmx): строки и
   double в map, строковые Maybe/Bounce, точный double-result lazy, смешанные поля.

Каждый probe возвращает int 1 как индикатор теста. Это не тип результата
проверяемых функций. Собранный файл сам ни одного probe не запускает.

### Отдельные программы числовых случаев

[numeric_cases.py](../tools/numeric_cases.py) читает ожидаемые значения из
[standard_text_numeric_cases.json](standard_text_numeric_cases.json).
Первые 13 программ охватывают `clamp`, `sign`, `gcd`, `lcm` и `divMod`.
В каждой программе 0 означает совпадение с ответом или именованным исходом
из JSON. Вариант для Tool содержит свой вызов в R0. Вариант для
интерпретатора заканчивается проверяемым методом для LM3 runner.

```sh
python3 -B tools/numeric_cases.py
python3 -B tools/numeric_cases.py TN_GCD_SIGN > case.lm2
python3 -B tools/numeric_cases.py --interpreter TN_GCD_SIGN > case.lm3
```

Команды выполняются из папки `LMX_Fn_Receivers`. Для Tool используется
рецепт с `packages: number` и `product: "lmx.c"`. Для интерпретации
чисел нужен runner с пакетом `number` и сохранёнными входами в его числовые
операции. Исходные тела берутся из текущего `src/` по явному пути.

## Обязательная семантическая матрица

| Область | Действие | Требуемое наблюдение |
|---|---|---|
| Взаимозаменяемость сигнатур | named requirement → generated callable и token requirement → named callable | Одинаковый admission по ordered full types/R; имена/defaults не identity |
| Именованная сигнатура/call | Старый corpus `Name :: DATA` вместе с `call` | Все прежние ожидания сохранены; новая auto-execution сигнатуры не вводится |
| Различия сигнатур | Изменить count/order/model/result/hasResult | Несовместимость ловится в обоих направлениях |
| uninit token | Нормализовать uninit:T | Читается tag, не payload; исходная запись не меняется |
| void | Nullary/ненулевая процедура | Не возникает фиктивного входа/return, @0 и пустая Structure отличимы |
| Арность | 0, 1, 2, несколько разных входов; затем арность больше всех демонстрационных | Нет фиксированных таблиц/лимитов; тип каждого входа сохраняется |
| prefix | k=0, k=N, k>N, смешанные типы | Последний случай FxArity до вызова F; первые два отложены |
| callable R | Последний R сам является функцией | Он возвращён как значение, а не исполнен дополнительным шагом |
| Точные имена | Контракт pN, исходные входы с другими именами | Actuals mapping по позиции, own names candidate не повреждены |
| Capture | Изменить исходный primitive после partial | Captured primitive сохраняет значение; ссылочный target сохраняет identity |
| Lifetime | Вернуть record/native temporary через границу | Нет dangling pointer / чтения TypeRef перед адресом native local: у native local нет префикса графовой записи |
| Общая Structure | Передать Structure вместо Array<@> в каждую sequence operation | Прямой length/index обход, без items-оболочки и лишнего copy |
| Dense Array<T> | Передать целиком как значение/попытаться reinterpret как @ vector | Значение сохраняется; неявная reinterpretation запрещена |
| Maybe | some(0), some(@0), some(empty), none | Первые три present, none absent; next не вызывается на none |
| List | Пустые/смешанные списки | Порядок стабилен; callback допускает собственные реальные типы |
| Result | Ошибка с non-int reason | reason сохраняет тип и identity; next не вызывается |
| Bounce | Большая цепь, финальная строка/Structure/callable | Итеративный runner, нет дополнительного вызова готового результата |
| compose | N-арный inner, unary outer, void R | Точная внешняя сигнатура; unary outer — определение composition |
| permute/flip | Смешанные типы и некорректные перестановки | Типы и actuals переставляются вместе; ошибка до F |
| memoize | Два равных ключа, неуспех F, nullary/void F | Первый успех кешируется; неуспех нет; ключ не перепринимается после F |
| fix | Self + произвольное число входов | Self указывает на обычный residual callable; нет раннего запуска |
| lazy/once | Успех, неуспех→повтор, рекурсивное force | Кеш первого успеха; состояние сброшено после failure; FxLazyCycle |
| bracket | acquire failure, action failure, release failure, void action | Release после успешного acquire ровно по finally; прежний finally contract |
| retry/recover | Несколько declared имён и payload разных типов | Сохранены имя/payload; системные implicit failures не превращены в Result |
| FxWrap effects | Target, engine и техническая ошибка record | Generated throws содержит все escaping names; пойманный envelope не теряет target failure |
| trace/contract | События/предикаты с mixed inputs и void R | Не подставляется int-value sentinel; обычный порядок эффектов |
| names/rename | Анонимное поле, повторы, пустое exact имя если допустимо | Различия сохранены; переименование не редактирует литералы исходника |
| Graph | Общие ссылки, циклы, actual parent после factory/import | Один чистый граф и правильные owners, без второго environment |
| Source operands | План групп/потоков и отдельный адаптер применения | left упакован в один actual, right — ссылки текущего уровня; никакого второго раскрытия/P0-unwrapping |
| Message | Одновременные независимые экземпляры | Состояние не делится скрыто между Message/Thread |

Каждую существенную строку выполнить для interpreter→interpreter, interpreter→native, native→native. Native создаётся явно;
проверка не должна тайно подставлять старый native entry другого ABI.

## Группировщик и потребление операции

Все случаи этой редакции — подготовленные ожидания **NOT_RUN**. Дескриптор типа и явно заданный `depth` передаются по общим правилам обычного вызова. Пользовательская операторная запись требует регистрации унарной или двусторонней формы в `sys.operators`; её приоритет — высший. Унарная форма примыкает к операнду, двусторонняя отделяется пробелами. `required` проверяет обязательность входов. Правая группа — один аргумент, а не автоматически созданный вектор её членов.

Проверить `1 + ((2)) = 3`, сохранение группы `(a b)` в `right` и её потребление нужным методом. Статический и вычисленный массив сохраняют границу внутри выражения; при `S: 2 + 3` выражение `10 * S` даёт 50. При `S1: 3` и `S2: 5` запись `1 + 2 + S1 S2 + 4` даёт LMX-группу `(6 9)`. Проверить также возвращённый оператор и `@Struct` как адрес. Неиспользованный producer не вызывается, выполненный эффект не повторяется. Любая группа является структурой и массивом LMX.

В `(a b) := (copy(@Pair))` проверить чтение всех правых значений до первой записи. Если число целевых мест не соответствует принятой группе, ни одна запись не начинается; эффекты уже потреблённого выражения не откатываются. Короткая запись с соседним потоком не объявляется универсально эквивалентной.

## DATA-описание и сигнатура

`Name :: (int: x y; return: int)` передаёт одно описание. `::` читает требования переменных кадра, не исполняет их инициализаторы и не добавляет обычные подструктуры в список входов. `int: x f()` сохраняет вход int; замена имени x и тела инициализатора не меняет тождество сигнатуры.

`int -> (double int)` означает входы int,double и результат int; `int -> (int -> int)` — вход int и полный callable TYPE результата. Пустой правый TYPE-аргумент диагностируется. Обычный конструктор получает один tokens: `` `->`(tokens := (int)) `` создаёт нульарную сигнатуру.

Два одноимённых объявления переменной одного уровня запрещены. Две одноимённые структуры сохраняются и выбираются явно по индексу. Повторное исполнение одного исходного объявления в следующем вызове или итерации не является повторным объявлением. Передача actuals заполняет известные DATA-места и сохраняет установленное переиспользование активного DATA.

## Отрицательные примеры формы

- `T0 -> (T1 T2) R` при неструктурном левом type token: один контейнер, а не два
  правых type-токена. Для готового вектора входов используют внутренний именованный
  вызов `` FxToTypes\`->`(inputs := types, result := R) ``; обычная публичная
  форма `` `->`(T0, T1, ..., R) `` получает TYPE-токены с результатом последним.
- Массив, полученный от `f()`, сохраняет границу группы внутри выражения. Проверить `10 * S` при содержимом `S`, равном `2 + 3`: ожидается `50`. Соседние `S1 S2` не должны склеиваться; вложенные одноатомные группы упрощает группировщик.
- `(a b) := (copy(@Pair))` передаёт один RHS-аргумент-группу. `@Pair` передаёт целую исходную Structure в copy; результат копирования потребляется внутри этой группы по контракту присваивания. Форму без RHS-группы нельзя объявлять универсально эквивалентной.
- Скобки задают группу и не превращают lmx-link в обычный указатель. Сам массив сохраняет свою границу внутри Expression; вложенные одноатомные группы может упростить группировщик. `@link` передаёт адрес целевой структуры. Группа сама является структурой и массивом LMX.
- `curry`/`partial` сохраняют обычное selection: required без actual и собственного applicable default отклоняется; defaults не исполняются ради анализа.
- `uncurry` не запускает ступени для анализа их следующей сигнатуры.
- `names(S)` не реализуется через sys.name(pointerIdentifier).
- `rename` не реализуется заменой строк результата toLmx.
- `satisfies` не превращается в запуск candidate для проверки совместимости.

## Текущая попытка исправления callable adapters

Новые тела описаны в [ADAPTER_IMPLEMENTATION.md](../ADAPTER_IMPLEMENTATION.md). [adapter_semantics.lmx](adapter_semantics.lmx) содержит конкретные исходные пробы, запускаемые через `FxAdapterExamples\run()` после подключения настоящих call-phase bridges. [ADAPTER_ACCEPTANCE.md](ADAPTER_ACCEPTANCE.md) отделяет написанные пробы от ещё требующих инстанцирования сценариев; [adapter_acceptance.json](adapter_acceptance.json) содержит все A01–A20/B01–B11 из текущего §37. Все четыре execution режима каждого случая имеют статус NOT_RUN.

Механическая проверка отсутствия старой eager capture/Ti→@ таблицы не доказывает runtime-сохранение default, parent, lifetime и native ABI. Эти проверки остаются обязательными; старые исходники под reference не участвуют в текущей сборке.

## Canonical generic operations and both forms

[generic_operations_acceptance.json](generic_operations_acceptance.json) records
constructor capture, generic equality, Pattern source profiles and exact-role
checks for every canonical export and variant. All execution modes are NOT_RUN.
[generic_operations.lmx](generic_operations.lmx) contains prepared representative
source fixtures. Family/role publication follows [PUBLICATION_CONTRACT.md](../PUBLICATION_CONTRACT.md).
