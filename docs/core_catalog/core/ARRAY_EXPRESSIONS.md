# Массивные, индексные и матричные профили

**Присваивание и объявление Array, 2 декабря 2026.** Объявление массива создаёт собственный дескриптор экземпляра в `value`; состояния `uninit:Array` нет. `A := B` копирует допустимые элементы в существующее `storage` A, сохраняя его дескриптор, `parent`, TypeRef, `length`, адрес storage и резерв. Это не передача ссылки на B и не скрытое изменение размера A. Проверки формы/допуска и необходимый снимок RHS выполняются до записей. Явный разрешённый resize динамического Array — отдельная операция. Ссылка передаётся указателем.

Если при создании указаны длины всех осей, память под полный фиксированный объём выделяется сразу; capacity у такого Array нет, размер не меняется. Нулевая длина оси тоже считается заданной. При хотя бы одной незаданной длине Array динамический; резерв выделяется пропорционально явно заданным осям по политике выделения. Длина инициализатора и `capacity == length` не превращают динамический Array в фиксированный. Наличие массива не обещает нулевые значения незаданных примитивных элементов.

Любое упоминание Array в роли TYPE, в том числе целевого типа в `@[]T`, получает общий канонический дескриптор этого типа. Построение типа указателя также получает его канонический дескриптор и сохраняет целевой TypeRef. Поле `type` имеет настоящую цель; создание описания не откладывается до появления экземпляра Array. Объявление одного указателя не создаёт целевой экземпляр. Общий дескриптор TYPE и дескриптор экземпляра в `value` различны. [Объявление](../../spec/ARRAY_STORAGE.ru.md#array-declaration) · [Фиксированные и динамические](../../spec/ARRAY_STORAGE.ru.md#fixed-and-dynamic) · [Создание TYPE](../../spec/ARRAY_STORAGE.ru.md#type-materialization).

`lmx` — отдельный тип **lmx-link**: ссылка на существующий массив структуры LMX, не сам этот Array и не обычный тип указателя. Голое упоминание структуры в графе является такой ссылкой. `@link` возвращает обычный указатель непосредственно на целевую структуру, не адрес записи ссылки и не двойной указатель. У ссылки и полученного указателя одинаковое `value` — адрес целевой структуры, но разные типы и правила трансляции. Достигнутый неоператорный lmx-link раскрывается в выражениях и актуалах, включая вычисленный результат; `@link` передаёт структуру целиком. [lmx-link](../../spec/LMX_semantics.ru.md#lmx-link).

Обычные указатели прозрачно поддерживают поля, индексирование, вызовы и предусмотренные операции присваивания цели. Присваивание адреса указателю использует существующую таблицу конвертаций и `satisfies`, проверяющий именно адрес. Числовой RHS — кандидат адреса: ноль проходит ту же проверку, голый `@` принимает все числовые адреса, а `@int: p; p := 16384` проверяет адрес 16384 для `@int`, не отвергая числовую запись и не записывая 16384 в целевой int. Адреса стабильны, а TypeRef перед `value` даёт тип адресуемого значения. Указательный RHS сохраняет свой TYPE. Отказ допуска адреса не запускает повторное чтение как запись в цель. Когда договор присваивания цели потребляет Array через указатель на Array, элементы копируются в существующее storage с сохранением дескриптора. Голый lmx-link сохраняет собственное раскрытие; `@link` даёт целевой указатель. [Присваивание через указатель](../../spec/LMX_semantics.ru.md#pointer-assignment).

Редакция 2026-11-28. [LMX-опись](array_expression_forms.lmx) и
[JSON-проекция](array_expression_forms.json) описывают канонические операции и
профили.

Все структурные применения квадратных скобок идут через общий P0 и
[единый подпарсер](../../spec/BRACKET_SUBPARSER.ru.md). Для индексов, срезов, TYPE, VALUE, DATA, голов объявлений и матричных операций
явный [ресивер `` `[]` ``](../../spec/BRACKET_SUBPARSER.ru.md#square-receiver)
использует ключ `60 5B 5D 60`. Каждая пара записей разделяет подготовку и
выбранное тело своего договора.

Обычные арифметика, сравнения и обновления работают поэлементно. `*` и `[*]`
различаются выбором Map и whole матричного профиля. Явные `[op: rules]` выбирают
индексный kernel с независимо объявленным reducer. Бинарный `*` может иметь
default суммирования; для `+`, `&`, `^` reducer не угадывается. `[+: 1:]` — сумма,
`[*: 1:]` — произведение, `[+: 0:1]` — след. Пустые axisRules дают внешнее
произведение и не совпадают с отсутствующим списком в `[*]`.

**left и right** задают стороны применения; тип подаётся общим механизмом, а depth — именованным actual только при явном указании. Отсутствие стороны сохраняется для required. `.(depth)` задаёт глубину обхода внешних осей; 0 означает максимум. `.op` не является
сокращением. Структурные вызовы используют базовое имя с формалом depth.
Конфигурация профиля — обычная LMX-структура; методы — обычные ссылки.

`:=` присваивает поэлементно со снимком RHS и проверками до записи.
`target[:] .: values` присваивает срезу с выравниванием справа и транслированием
осей размера 1. Оба используют одно тело snapshot/admission/write с разными
подготовленными картами RHS.

Минимальный `fuse` принимает Scalar/Map со свежим результатом. Неподдержанный
план с редукцией, contraction или streaming store диагностируется. RAW/PLACE/
TYPE/DATA не проходят через eager VALUE. Структура LMX упоминается ссылкой отдельного типа lmx-link; @link получает обычный указатель с тем же адресом целевой структуры; её элементы и обычные Arrays участвуют по своему договору: применимость определяется типами ячеек и конкретным kernel.

[Полная норма и каталог](../../spec/TENSOR_EXPRESSIONS.md),
[depth](../../spec/OPERATOR_DEPTH.ru.md), [подпарсер](../../spec/BRACKET_SUBPARSER.ru.md),
[общие LMX-тела](../../spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx).
[Матричные backend и альтернативы](../matrix/README.ru.md) задают допуск
конкретных C entry, численного профиля, layout, ошибок и владения.
`[**]` с целым показателем использует одно общее `FxMatrixPower\power`;
другие matrix functions этим не реализуются.
Production parser/translator/runtime: **NOT_RUN**.

| Имя | Expression | Профиль | Роли | Общее тело/граница |
| --- | --- | --- | --- | --- |
| `+` | `+` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `-` | `-` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `*` | `*` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `/` | `/` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `%` | `%` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `**` | `**` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `&` | `&` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `\|` | `\|` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `^` | `^` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `~` | `~` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `!` | `!` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `<<` | `<<` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `>>` | `>>` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `=` | `=` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `!=` | `!=` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `<` | `<` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `<=` | `<=` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `>` | `>` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `>=` | `>=` | scalar-map | VALUE | `FxArrayElementwise\apply / FxArrayDepth\apply` |
| `+=` | `+=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `-=` | `-=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `*=` | `*=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `/=` | `/=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `%=` | `%=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `**=` | `**=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `&=` | `&=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `\|=` | `\|=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `^=` | `^=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `<<=` | `<<=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `>>=` | `>>=` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `++var` | `++var` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `var++` | `var++` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `--var` | `--var` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `var--` | `var--` | pointwise-update | PLACE, VALUE | `snapshot + base profile + FxArrayAssignPrepared\assign + selected old/new result` |
| `:=` | `:=` | pointwise-assignment | PLACE, VALUE | `FxArrayAssignPrepared\assign` |
| `.:` | `.:` | slice-broadcast-assignment | PLACE, VALUE | `broadcast RHS map -> FxArrayAssignPrepared\assign` |
| `+` | `[+]` | whole-linear-algebra | VALUE | `selected declared whole profile` |
| `-` | `[-]` | whole-linear-algebra | VALUE | `selected declared whole profile` |
| `*` | `[*]` | whole-linear-algebra | VALUE | `FxArrayProduct\multiply -> FxArrayIndexed\apply` |
| `/` | `[/]` | whole-linear-algebra | VALUE | `selected declared whole profile` |
| `\` | `[\]` | whole-linear-algebra | VALUE | `selected declared whole profile` |
| `**` | `[**]` | whole-linear-algebra | VALUE | `FxMatrixPower\power (integer exponent)` |
| `=` | `[=]` | whole-linear-algebra | VALUE | `selected declared whole profile` |
| `!=` | `[!=]` | whole-linear-algebra | VALUE | `selected declared whole profile` |
| `op` | `[op: axisRules; options -> outputOrder]` | explicit-indexed-profile | VALUE | `FxArrayIndexed\apply + FxArrayIndexedCell\at` |
| `+` | `[+: 1:]` | unary-sum | VALUE | `ordinary selected index/geometry profile` |
| `*` | `[*: 1:]` | unary-product | VALUE | `ordinary selected index/geometry profile` |
| `+` | `[+: 0:1]` | trace-sum | VALUE | `ordinary selected index/geometry profile` |
| `*` | `[*: 0=1]` | diagonal-view | VALUE | `ordinary selected index/geometry profile` |
| `*` | `[*: -> 1,0]` | permutation-view | VALUE | `ordinary selected index/geometry profile` |
| `fuse` | `fuse` | minimum-scalar-map-fresh-result | RAW | `FxFusePrepared\run` |
| `?:` | `?:` | lazy-conditional | VALUE, RAW, RAW | `existing conditional demand` |
| `slice` | `slice` | signed-strided-slice | VALUE, VALUE | `shared slice normalization` |
