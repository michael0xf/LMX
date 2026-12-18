# ТЗ для Fable: общие Lisp-задачи и обычный Expression

## Поставка и статус

Выполненная общая ревизия содержит десять обычных LMX-функций. Никаких новых
parser modes, типов операнда или дополнительных VM здесь нет. Тела находятся
в ядре; эта директория содержит сравнения, ссылки и приёмку. **LMX NOT_RUN**.

| Цель относительно `spec` | Назначение |
| --- | --- |
| [patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx](../../patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) | Полные тела, один equality/поиск, один адаптер callable |
| [patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP_ADDITIONS.json](../../patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP_ADDITIONS.json) | Точные public lowerCamelCase имена, definitions и hashes |
| [patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP.md](../../patterns/LMX_Fn_Receivers/CORE_STANDARD_LISP.md) | Полные договоры и ограничения |
| [patterns/LMX_Fn_Receivers/tests/core_standard_lisp_cases.json](../../patterns/LMX_Fn_Receivers/tests/core_standard_lisp_cases.json) | 42 содержательные runtime-проверки |
| [patterns/LMX_Fn_Receivers/src/coreStandardText.lmx](../../patterns/LMX_Fn_Receivers/src/coreStandardText.lmx) | Общий `formatInt`, используемый asOperand |
| [patterns/LMX_Fn_Receivers/src/generic_runtime.lmx](../../patterns/LMX_Fn_Receivers/src/generic_runtime.lmx) | Общие `FxOne\make`, `FxTwo\make` и `FxAppend\append` |
| [patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md](../../patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md) | Existing `signatureData`, `callable`, `attempt`, `raise` |
| [patterns/tools/throws_metrics.py](../../patterns/tools/throws_metrics.py) | Единственный общий алгоритм дополнительной метрики Throws |
| [Пример настройки оператора](EXPRESSION_REVIEW.md) | Полный короткий пример бинарной формы `left myOp right` |

## Приёмка asOperand без нового примитива

Основания: [структурное обнаружение](../../LMX_semantics.ru.md#operand-receiver),
[prepared left/right](../../LMX_semantics.ru.md#prepared-operands),
[границы групп](../../LMX_semantics.ru.md#operand-right-only-opening),
[единая композиция](../../LMX_semantics.ru.md#composition).

1. `signatureData(inputs void labels)` по существующему договору **не создаёт
   return declaration**. Поэтому обычный поток входов содержит ровно left/right;
   отдельный `signatureData((), R, ())` добавляет один return:R, либо ничего для
   procedure. Проверить это на фактическом графе.
2. `FxOwnPolicy` хранит `source:=contract`; provider `callable` должен сохранить
   обычные DATA declarations, модификатор `context` и требование `required` и две готовые константы. Проверить
   structural discovery на настоящем `parent` результата после выхода фабрики.
   Нельзя оставить вместо DATA только позиционную пару типов, утратив свойства.
3. `5 myOp 10` передаёт две явно выбранные стороны тому же исходному
   callable, что и обычный вызов `Numbers\add(5, 10)`. Каждая сторона — одно
   вхождение; группу принимает только подходящий контракт исходного метода.
4. Проверить обе обязательные стороны бинарного оператора, ноль, null, uninit,
   контейнер как один actual, обычные defaults и
   `required`/`context`, чтение через неиспользующий имя посредник и модификатор `context` у поля вызывающего для непосредственной динамической записи на обычных лексических условиях.
5. Сохранить точный R для primitive, Array, Structure, callable и procedure;
   исходные объявленные failures проходят со своим именем и payload. Не вводить
   catch-all или побайтовые проверки имени в клиенте.
6. Проверить сочетания native → native, интерпретатор → native и интерпретатор → интерпретатор и lifetime результата. Ни F, ни его
   defaults не запускаются при конструировании. Объявление свойств и body не
   парсятся заново на каждом вызове; новая ABI не использует чужую native entry.

Если текущий provider нарушит пункт 1 или 2, это дефект/недостаток конкретной
интеграции существующего `signatureData/callable`. Фикстура должна показать реальный граф и результат;
подготовленный текст сам по себе этого не доказывает.

Отдельно проверить `FxSum\sum(items)` и `FxProduct\product(items)`: пустой вход,
плотные числовые массивы, Structure из готовых числовых записей, 0 против uninit
и однократное вычисление источника. Общий цикл применяет бинарный оператор
к накопленному значению и очередному элементу. Типизированный Array сохраняет
тип и размерность; группы Structure следуют
[общим правилам Expression](../../LMX_semantics.ru.md#stream-or-group).

## Оставшиеся группы совместимости

Эти пункты не требуют переносить чужой runtime в LMX. Сначала выбирается задача
и её LMX-native решение. Только если требуется отмеченное точное поведение,
нужен конкретный provider или дополнительная библиотека с реализацией.

### L01. Multiple values

Обычный структурный результат, positional destructuring, `copy` и `apply`
закрывают передачу нескольких результатов. CL-правила динамического числа
values, заполнения/отбрасывания лишних values и специальных consumers не
возникают автоматически. Основание:
[структурный результат](../../LMX_semantics.ru.md#structure-result).

### L02. Symbols и packages

Использовать обычные имена, `sys.name`, reflection, `import` и явные пути. Поиск у вызывающего разрешает принимающее объявление с `context`. Для прямой записи в найденное место дополнительно нужен `context` у поля вызывающего.
Если действительно нужны интернированные символы с отдельными function/value/
plist cells и точной identity, определить их как предметную библиотеку. Нельзя
выдать сравнение строк за полную symbol identity или создать вторую таблицу имён
самого языка. Основание: [sys.name](../../LMX_semantics.ru.md#string-identifier).

### L03. Reader и macro environments

Обычные receiver-формы и Expression уже задают пользовательскую запись операций.
Для исходного CODE существует raw mode и `sys.eval` с сохранённым исходным
контекстом. `asOperand` принимает готовые значения и не заменяет произвольный
macroexpander. Отдельные reader tables для чтения Lisp-данных нужны только
явному compatibility consumer. Основание:
[raw operands](../../LMX_semantics.ru.md#raw-operands).

### L04. CLOS/MOP

Обычные Structure, методы и структурные требования покрывают объекты примеров.
Полная multiple dispatch, method combination, class redefinition и чужая MOP
требуют отдельного договора. Не объявлять их реализованными одним методом area.
Основание: [callable/requirements](../../LMX_semantics.ru.md#fn-satisfies).

### L05. Conditions и resumable restarts

`throw/catch/finally`, конечные declared failures и typed payload уже решают
показанные ошибки. Возобновление произвольного стека и поиск restart в чужом
динамическом окружении не имитируются возвратом 0 или общим exception wrapper.
Для такой задачи задаётся явный continuation protocol либо настоящий provider.
Основание: [выходы](../../LMX_semantics.ru.md#exits).

### L06. FORMAT и pretty printing

Общие text API и ограниченный positional formatter сокращают обычную запись.
Полный FORMAT DSL, pretty-print dispatch, графовые циклы/readably Lisp-печать —
отдельная библиотечная задача; один `format` не считается всей её реализацией.
Использовать existing `toLmx` для родной сериализации графа.

### L07. Streams, filesystem и network

Ownership, cleanup и Message уже определены, но реальные read/write/path/OS/
socket действия требуют конкретных host/provider функций. Их договор должен
фиксировать units/encoding, EOF, partial I/O, cancellation и lifetime. Фасад без
реального backend не добавляется как якобы готовая реализация.

### L08. Clock, random и environment

Нужен фактический provider с единицами времени, профилем календаря/timezone и
договорами random state/entropy. Метаданные среды читаются из настоящего host.
Задержка не реализуется busy wait; случайность не подменяется константой.

### L09. Hash tables

`assoc`, `same` и `memoize` честно покрывают конечные линейные задачи. Для
ожидаемой hash-сложности нужны согласованные equality/hash, политики изменяемых
ключей и итерации; weak keys потребуют настоящего lifetime/GC профиля. Этот
пакет не объявляет линейный поиск O(1) таблицей.

### L10. Полный числовой профиль

Обычная арифметика, bigint/rational/complex и написанные сокращения действуют
в выбранном профиле. Точные rounding/remainder варианты, float decomposition,
числовые пределы и transcendental functions требуют подтверждённых тел/provider.
Различия машинного int и CL integer не скрываются доменом одного примера.

### L11. Unicode и external formats

ByteText и UTF-8 scalar TextView уже различаются. Полные case mapping/folding,
titlecase, контекстные правила, character properties и дополнительные encodings
требуют **версионированных таблиц** и определённого профиля. ASCII-преобразование
не маркируется как стандартный Unicode. Основание:
[text profiles](../../CORE_SEQUENCES_REGEX.en.md).

### L12. Cons identity и деревья

Array/Structure, copy, references и индексные пути задают родное представление.
Нужно сохранять требуемые aliases/cycles; shallow copy-list не заменяется
deep copy(graph), а общий индекс не называется cons tail. Рекурсивные tree
замены требуют явного договора на форму и shared nodes.

### L13. Compiler и инструменты

Использовать явную компиляцию, реальную reflection и существующий debugging
протокол. Профилировщик, debugger, coverage и image/build инструменты должны
работать на соответствующем executor; подготовленная таблица не является
измерением скорости, памяти или фактического native исполнения.

## Учёт Throws

Основной размер содержит полный исходник. Дополнительная колонка «без сложного
Throws» использует один общий `patterns/tools/throws_metrics.py`: сохраняются
заголовок и первый синтаксический аргумент объявления, остальные аргументы
только для этой метрики не считаются. `copy(Throws)` и ссылки остаются целиком.
Банк учтён там, где объявлен, без повторного прибавления каждому клиенту.
Исходники и семантика ошибок не меняются.
