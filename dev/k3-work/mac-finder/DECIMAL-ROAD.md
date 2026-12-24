# DECIMAL-ROAD: где системный TYPE `decimal` проходит через ядро

Для mac-numbers (слайс 1, `real` рядом с `decimal`: место, вход, результат, поле DATA, копия, буква). Только поиск: код не менялся, сборок не было. Основа: main после `git pull --ff-only` (уже актуален); `lmx-dev/kernel-3/kernel/*.lm2`, `tools/lmx_dev/packages.sh`, `lmx-dev/libraries/numbers/`.

Все строки ниже проверены чтением; номера строк — текущего main.

## Что нашлось всего

- 452 строки в `kernel/*.lm2` содержат слово `decimal` без учёта регистра: 253 кодовые строки и 199 строки комментариев.
- 56 из 452 — ложные: слово внутри `hexadecimal` или `is_decimal_digit`. Они про другое, в список не входят.
- `tools/lmx_dev/packages.sh` не содержит ни одного слова `decimal`. Он общий: читает `NAME.defines` и `NAME.sources` пакета. Для `decimal` здесь нужен только пакет `numbers` (см. раздел 5).

## 1. Места, которые `real` тоже проходит

### 1.1 Регистрация слова, размер, выравнивание, класс

| Место | Метод | Что делает для `decimal` |
| --- | --- | --- |
| `types.lm2:351` | `system` | `roots\written_decimal := Types\arena_bytes_alignment\primary(arena 16U 8U)`: клетка записанного числа, 16 байт, выравнивание 8 |
| `types.lm2:352–353` | `system` | кладёт `KernelTypeFields` в клетку и пишет `numeric` в поля |
| `types.lm2:357` | `system` | отказ, если корень записанного числа или `hex`, `octal`, `quoted`, `name` не создались |
| `types.lm2:404` | `system` | `spelled_bytes_alignment\own("decimal" 16U 8U)`: регистрирует слово `decimal` с размером 16 и выравниванием 8 |
| `types.lm2:421` | `system` | `roots\decimal_class := …primary(arena 0U 1U)`: собственный числовой класс |
| `types.lm2:425` | `system` | отказ, если класс `decimal` (или `bigint`) не создан |
| `types.lm2:454` | `system` | `spelled_numeric\mark("decimal" roots\decimal_class 0)`: слово → класс |
| `types.lm2:472` | `system` | `roots\decimal_written := 0`: сброс поля при новом корне |
| `types.lm2:546` | `of` | имя TYPE в тексте: `return: "decimal"` |
| `layout.lm2:27–28` | — | `LmxDecimal: first :ulonglong, second :ulonglong`: C-структура 16 байт, которую печатает ядро |
| `layout.lm2:64` | `KernelRootFields` | поле корня `written_decimal :@KernelLmx` |
| `layout.lm2:95` | `KernelRootFields` | поле корня `decimal_class :@KernelLmx` |
| `layout.lm2:98` | `KernelRootFields` | поле корня `decimal_written :@KernelLmx` |
| `layout.lm2:1156` | `WalkState` | `decimal_met :int`: отметка «TYPE встретился в программе» (нужна для модуля) |
| `names.lm2:158` | `intern` | `met\decimal_written := met\decimal_class`: при интернировании имени |

Для `real`: нужны свои строки в тех же местах: слово, размер, выравнивание, класс (или общий класс с `floating_class`, решать), поле корня, структура C. Размер и выравнивание в ядре берутся из этой регистрации (`types.lm2:351`, `404`), отдельной арифметики для клетки нет.

### 1.2 Предикат «это TYPE X» и доступ к корням

| Место | Метод | Что делает для `decimal` |
| --- | --- | --- |
| `types.lm2:1041–1044` | `arena_type_to_int\decimal_cell` | предикат: числовой класс TYPE равен классу `decimal` |
| `types.lm2:1505–1507` | `arena_to_ref_lmx\written_decimal` | доступ к корню записанного числа |
| `types.lm2:1535–1537` | `arena_to_ref_lmx\decimal_class` | доступ к классу |
| `interpreter_numbers.lm2:18–19` | `module` | для `decimal_cell` модуль библиотеки: `"Decimal"` |
| `interpreter_numbers.lm2:311` | `writes` | предикат для поиска TYPE в записи |
| `graph_tool.lm2:150, 168` | `kind` | сравнение элементов графа с корнями |
| `graph_put.lm2:162, 185` | `type` | возврат корня записанного числа / класса |
| `unit.lm2:288–290` | `write` | модуль `Decimal` находится и его строки C пишутся вместе с TYPE (слово приносит строки модуля) |

### 1.3 Чтение записанного числа в место `decimal`

| Место | Метод | Что делает для `decimal` |
| --- | --- | --- |
| `numbers.lm2:166` (комментарий) + `numbers.lm2:162` | `exact` | **единственное место**, где записанное число становится `decimal`: 16 байт DPD decimal128 |
| `numbers.lm2:92, 117, 141` | `automatic` | запись числа с семейством `written_decimal` для автоматического значения |
| `numbers.lm2:630–694` | `exact`, `name` | проверки семейства: `written_decimal` или `hex`/`octal` |
| `numbers.lm2:632` | `exact` | семейство записи должно совпадать с числовым классом |
| `literal.lm2:305, 349, 362, 636` | `integer`, `floating`, `widest`, `descriptors` | семейство записанного литерала и его основание |
| `builder.lm2:895, 952` | `extent`, `refusal` | литерал `decimal` в конструкции и текст отказа |
| `builder.lm2:1130` | `value` | значение с `decimal` или `bigint` клеткой |
| `builder.lm2:1163` | `record` | числовой класс источника |
| `admission.lm2:36` | `record` | допуск по клетке TYPE |
| `admission.lm2:158` | `record` | числовой класс источника при допуске |
| `admission.lm2:524` | `number` | семейство записи при допуске числа |
| `types.lm2:1075, 1117, 1243, 1574, 1899` | `numeric`, `integer`, `admitted`, `held`, `intern` | семейство записи в проверках типа (1899: семейство литерала) |
| `fold.lm2:353, 364, 516` | `known`, `real` | свёртка: записанное число `decimal` и его точное значение |
| `exchange.lm2:351, 1117`, `interpreter.lm2:1821` | `given`, `travelled`, `carried` | точное значение записи переходит между частями ядра |
| `writer.lm2:1681` | `digits` | цифры записанного числа в записи |
| `interpreter_numbers.lm2:151` | `placed` | `reading := "text_to_decimal"`: библиотека читает текст в значение |
| `interpreter_numbers.lm2:337` | `reached` | модуль `"Decimal"` регистрирует свои методы |

### 1.4 Печать значения и C-объявления

| Место | Метод | Что делает для `decimal` |
| --- | --- | --- |
| `printer.lm2:364–373` | `literal` | значение `decimal` печатается текстом через `Numbers\record_text_to_int\spelled` |
| `printer.lm2:493–502` | `scalar` | то же для места (`scalar`) |
| `printer.lm2:813` | `matches` | сравнение цели с записанным числом |
| `l1_text.lm2:172–173` | `of` | имя TYPE в C: `decimal` → `LmxDecimal` |
| `l1_emit_decl.lm2:541, 568, 584` | `L1EmitDecl`, `write` | `decimal_put\write(number)`: константа в C-объявлении |
| `l1_emit_expr.lm2:649, 732, 781` | `write` | запись числа в C-выражении для семейства `written_decimal` |
| `l1_emit_expr.lm2:55` | `literal_type` | отказ: число этого TYPE не пишется в этом слайсе (только целые) |
| `numbers.lm2:659, 750, 1015, 1473` | `name`, `spelling`, `buffer_*` | буферы и числа в тексте (здесь слово `hexadecimal` в имени метода, а не TYPE) |

Для `real` нужны такие же строки: печать текстом, C-имя (`l1_text.lm2:173`), константа в C (`l1_emit_decl.lm2`), и отказ для нерасписанных литералов (`l1_emit_expr.lm2:55`).

### 1.5 Модуль библиотеки (вызовы операций `decimal`)

| Место | Метод | Что делает для `decimal` |
| --- | --- | --- |
| `interpreter_numbers.lm2:336–337` | `reached` | пары имён групп/методов модуля `"Decimal"` (`left_right_to_decimal`, `add`, …) |
| `walk.lm2:3999–4008` | `state_slot_text_to_int` (место `decimal`) | присваивание записанного числа в место `decimal`: литерал → `Decimal\text_to_decimal\from`; отказ, если библиотеки нет в сборке |
| `walk.lm2:4201–4202` | `state_into_value_text_to_int` | читатель `Decimal\text_to_decimal` при записи значения |
| `walk.lm2:6826–6831` | `state_…` | читатель для печати и `LowerOut` (`:decimal`) |
| `walk.lm2:17955–17975` | `state_slot_…` | `place_right_to_decimal` и `int_to_decimal`: присваивание через библиотеку |
| `walk.lm2:18027–18043` | `state_…` | `left_right_to_decimal\add` и т. п.: операции через библиотеку |
| `walk.lm2:18137, 18155, 18202` | `state_…` | `value_to_decimal\negate`, `place_to_decimal`: унарные операции |

Для `real` нужен свой модуль библиотеки (имя, группы, `text_to_real`, `real_to_text`, `value_to_real`, `place_to_real`), и строки, которые его используют. Сам модуль `decimal` выставлен в `lmx-dev/libraries/numbers/decimal.lm2:10–175`.

## 2. Только о знаках, сравнениях и конверсиях (пропускаю, как велено)

| Место | Что |
| --- | --- |
| `operations.lm2:255–308` (27 кодовых строк) | степень, `:=`, сравнения, знак двух decimal, отказы по правилам |
| `walk.lm2:4041–4048` | конверсия `int` → `decimal` при присваивании (`int_to_decimal`) |
| `walk.lm2:4243–4244` | та же конверсия в записи значения |
| `walk.lm2:5006–5008` | операторы с записанным числом (знак, сравнение) |
| `walk.lm2:6551` | маршрут элемента |
| `walk.lm2:7209–7227`, `10936–10938` | условия и тесты со знаком |
| `walk.lm2:9633, 9643–9664, 9757, 9996` | знаки и значения сравнения (`decimal_value`, `decimal_literal`) |
| `walk.lm2:10555–10556`, `10789–10791` | конверсия и операции с записью |
| `walk.lm2:15865–15955` | `decimal_value` в операторах `++`, `--`, `-`, `+` |
| `walk.lm2:17832–17975` | составное присваивание `+= -= *= /=` (знак, конверсия) |
| `walk.lm2:17995–18043` | `+ - * / = != < <= > >=` на decimal |
| `walk.lm2:18134–18205` | `-x`, `++`, `--` на decimal (знак, унарная операция) |
| `printer.lm2:421` | перевод записи в `ldouble` (конверсия несущей) |
| `interpreter_numbers.lm2:161, 166, 221, 230` | строки конверсий и групп знаков |
| `interpreter.lm2:1757, 2947, 2967, 3021, 3186, 4078, 4157, 4203, 4763` | тексты отказа по знаку/конверсии |
| `common_table.lm2:58–60` | строки таблицы конверсий `decimal`/`int` |
| `conversion_table.lm2` | таблица конверсий |
| `fold.lm2` (кроме 353, 364, 516) | свёртка знаков |
| `walk.lm2:9630` | семейство и `numeric` при знаке |

## 3. Копирование и «буква» (что найдено и чего нет)

- Копирование `decimal` по своему коду не найдено: клетка 16 байт, копия идёт по размеру из регистрации (`types.lm2:351`, `404`). Для `real` достаточно правильного размера и выравнивания.
- «Буква» понимаю как имя TYPE в C и L1-тексте: `l1_text.lm2:172–173` (`decimal` → `LmxDecimal`). Если имелось в виду другое, уточните.

## 4. Пакеты и библиотеки

- `tools/lmx_dev/packages.sh`: слово `decimal` не встречается, пакет задаётся именем.
- `lmx-dev/libraries/numbers/numbers.defines`: `default.include=decnumber`; заголовки decNumber и `lmx_decquad.c`.
- `lmx-dev/libraries/numbers/numbers.sources`: C-файлы decNumber.
- `lmx-dev/libraries/numbers/decimal.lm2`: модуль `Decimal`, `include: "<lmx_decquad.c>"`.
- Тесты пакета: `lmx-dev/libraries/numbers/tests/` и `lmx-dev/kernel-3/tests/decimal_*.lm2`.

## 5. Открыто

- Хвосты знаков и конверсий в разделе 2 пропущены по просьбе. Если понадобятся позже, список выше полный.
- Я не проверял, как ядро обходит `interpreter_numbers.lm2:336` при `real`, и не сверял строки с документацией `docs/spec`.
