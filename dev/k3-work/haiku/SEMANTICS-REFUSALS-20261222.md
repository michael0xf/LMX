# Отказы переводчика: `html/LMX_semantics.en.md`

Дата: 22 декабря 2026. Только чтение, без прогонов. Таблица приёмки — `tools/lmx_dev/acceptance_cases.tsv`: `refused:11` — переводчик отказывает кодом 11; `refused:15` — форма ядром ещё не переводится, это не отказ правилом, в таблицу не входит.

## Как составлено

- Просмотрены все 45 строк семантики со словами «refus» и «reject», а также строки с `translator`, `translation`, `compile` и словом отказа. Из них выбраны предложения, которые говорят об ошибке или отказе переводчика (при переводе, компиляции, разрешении имени), и предложения «is rejected» / «is refused», стадия которых переводчику доступна.
- Стадия указана по тексту. Если текст её не называет, стоит «не названа».
- Предложения дословные: каждое проверено по строке страницы. Жирная разметка `**` убрана; маркер списка `- ` убран.
- Случай приёмки указан, если его тело проверяет то же правило по смыслу. Заголовки случаев ссылаются на источник правила; проверено по заголовку и телу случая.

## A. Переводчик (и переводчик вместе с интерпретатором)

| № | строка | предложение (дословно) | стадия | уровень (L2/L3) | кратчайший источник | случай приёмки (код 11) |
|---|---|---|---|---|---|---|
| A01 | 58 | The builder refuses only what prevents it from grouping expressions and writing finished primitive values; it places no other restriction on names or forms, and compilation alone, along the call tree, judges a name. | переводчик (построитель) | L2 (:1428) | `a +` (нет правого операнда) | refused_no_right (`x :int a +`); refused_no_left (`return: / a`); refused_no_left_statement (`:= a`) — по смыслу: операция, которую нельзя сгруппировать, отказывается; три случая проверяют это правило |
| A02 | 359 | A reference to an ambiguous name requires an occurrence prefix. | переводчик (разрешение имени) | L2 (:1428) | две `x` в группе и `S\x` | refused_repeated_name (`return: S\x`) |
| A03 | 475 | Once a same-named place appears on the same level, an ambiguous reference requires `(number)name`. | переводчик (разрешение имени) | L2 (:1428) | две `x` на одном уровне и `x` | refused_repeated_name — то же правило, что A02 |
| A04 | 452 | In CODE `i := 5` writes an existing place, while call syntax requires a callable target. | переводчик (по нам) | L2 (:1428) | `n(2)` при `n :int 1` | refused_call_scalar (`return: n(2)`) — обязательство вызова; отказ по случаю |
| A05 | 517 | The correspondence follows the operation's meaning: LMX `:=` matches C assignment `=`, and LMX `=` matches C equality `==`; `==` itself is not an LMX operation, and the translator refuses it. | переводчик | L2 (:1428) | `a == b` | none |
| A06 | 1123 | An ambiguous target name needs an occurrence prefix, as in `S\(1)func()`. | переводчик (разрешение имени) | L2 (:1428) | `plain\m()` при двух `m` | refused_repeated_call (`plain\m()` при двух `m`) |
| A07 | 1171 | For a direct call the translator refuses a call that does not supply a `required` input, at every level, native L2 included: it is the program's own requirement written in the source, and nothing is emitted for it into native code. | переводчик | L2 (:1171, «native L2 included») | `f()` при обязательном входе `f` | none — в приёмке нет случая с required и кодом 11 |
| A08 | 1438 | The types of operands, reading a local place that has no value yet, access, and writing to a constant by name are checked by compiled L3 once, when the code is compiled. | переводчик (компиляция) | L3 (:1438) | `c := 5` при константе `c` | none |
| A09 | 1581 | Compiled L3 rejects it once, when the code is compiled. | переводчик (компиляция) | L3 (:1581) | `x := 6` при неизменяемом `x` | none |
| A10 | 1712 | A statically known incompatibility in a call's data is diagnosed when that call is compiled. | переводчик (компиляция) | L2 (:1712; решение fable_pc) | `take\go("text")`: текст в int-входе | в папке: refused_static_incompatible (refused:11, долг Sonnet) |
| A11 | 2057 | Rejected because a pointer to the variable `T` is required | переводчик (по нам): декларация указателя | L2 (:1428) | `p :@T @ColoredPoint` | none — строка таблицы; стадия по тексту не ясна |
| A12 | 2287 | `S\novalue := 5` cannot write a missing payload or change its absence type to int and is rejected by the translator and interpreter. | переводчик и интерпретатор | L3 (:1438) | `S\novalue := 5` при `novalue :int` | absent_store (запись по пути); absent_step (приращение такого места) — оба случая проверяют одно правило записи в место без значения |
| A13 | 2284 | It does not apply execution-binding `const` merely because a const method occurs on the written path: `D\const\value := 8` can update an initialized int graph value, while bare `value := 8` is refused for a const frame binding. | переводчик (по нам) | L3 (:2284, :1438) | `value := 8` при const-связывании кадра | none |
| A14 | 3776 | `sys.translate` produces L1 without installing machine code; an error leaves no completed L1 result. | переводчик (sys.translate) | L2 (:1428), перевод | `a)` в `sys.translate` | none — приёмка запускает инструмент, а не sys.translate |
| A15 | 229 | Without such a route, the conversion is rejected. | переводчик и интерпретатор | L2 (:229; решение fable_pc) | `take\go("text")`: маршрута нет | в папке: та же программа, что A10; refused_conversion_route снят |
| A16 | 267 | A byte with code 0 (NUL) is invalid in such a key and is rejected before lookup or registration. | переводчик и интерпретатор | L3 (:1437) | имя с NUL: `"a\0b"` | none — регистрация при переводе, поиск при выполнении |
| A17 | 670 | A method without a `depth` input rejects this call. | переводчик и интерпретатор | L2 (:1428), прямой вызов | `.(2) f(a b)` при `f` без `depth` | none |
| A18 | 1077 | A compatible candidate can still reject an omitted required input; hidden autofill does not rescue that selection. | переводчик и интерпретатор | L2 (:1428), прямой вызов | `g()` при обязательном входе кандидата | none |
| A19 | 1188 | For a target with no inputs, one declaration is an excess argument and is rejected without running its initializer. | переводчик и интерпретатор | L2 (:1428), прямой вызов | `f(1)` при `f` без входов | none |
| A20 | 1999 | An input `[5]int` admits an evaluated `[n]int` when `n = 5` and rejects it when `n = 6`. | переводчик и интерпретатор | L2 (:1428); вычисляемое n — L3 (:1431) | `[6]int` в вход `[5]int` | none |
| A21 | 1673 | For each declared name a caller provides a `catch` or declares outward propagation in its own `throws`; otherwise the call is rejected. | переводчик (по нам) | L2 (:1428) | вызов с объявленным отказом без `catch` | none |
| A22 | 2483 | Missing input is rejected. | переводчик (по нам) | L2 (:1428) | `some()` без входа | none |
| A23 | 3743 | The source declaration is a Structure without a ready value payload, so writing into it as though it were a pointer leaf is rejected. | переводчик (по нам) | L3 (:1438) | `запись в структуру без готового значения как в лист-указатель` | none |
| A24 | 2644 | A wrong arity is rejected before the target runs. | переводчик и интерпретатор | L2 (:1428), прямой вызов | `f(1 2 3)` при двух входах `f` | none |
| A25 | 3727 | If no admitted value exists, consuming `uninit:T` where T is required is rejected by ordinary type checking; an additional `required` mark is unnecessary. | переводчик (по нам) | L3 (:1438) | `uninit:int`, потреблённый там, где нужен int | none |
| A26 | 913 | Spaces in `[] @int` and `[n] @(N)T` split the head, so these forms are errors in a type description. | переводчик (тип в объявлении) | L2 (:1428), грамматика | `x :[] @int 5` | none в таблице приёмки; кейс tests/refused_split_head.lm2 |
| A27 | 913 | Spaces in `[] @int` and `[n] @(N)T` split the head, so these forms are errors in a type description. | переводчик (тип в объявлении) | L2 (:1428), грамматика | `x :[2] @(1)int 5` | none в таблице приёмки; кейс tests/refused_split_head_b.lm2 |

Итого в A: 27 строк; с случаем приёмки 6; none 21.
Уровни: L2 — 20 строк, L3 — 7 строк. В скобках основание: :1428 — таблица режимов (компиляция проверяет вызовы и их данные для всех уровней); :1171 — прямой вызов «at every level, native L2 included»; :1431 и :1435–1439 — предел автоматических проверок (нативный L2 их не делает; L3 проверяет операнды, доступ и запись в константу по имени при выполнении или один раз при компиляции); :1581 и :2284 — явные указания L3. A10 и A15 — одна программа; решение fable_pc (22 декабря): отказ при компиляции, L2 (:229, :1712). Случай refused_static_incompatible остаётся с refused:11 и долгом Sonnet; refused_conversion_route снят как дубликат.

## B. Только интерпретатор

Здесь отказ происходит при выполнении, в вызове, в протоколе или у провайдера; переводчику он не принадлежит. Строки таблиц — фрагмент ячейки.

| № | строка | предложение (дословно) | стадия |
|---|---|---|---|
| B01 | 209 | A converter that the program supplies can check the range and refuse. | интерпретатор (конвертер программы) |
| B02 | 1445 | The interpreter writes through a pointer by means of the same wrapper as L3, so an invalid write is found in the `test` phase, before compilation. | интерпретатор (фаза проверок) |
| B03 | 1581 | The interpreter rejects an immutable write before changing the value. | интерпретатор |
| B04 | 1171 | In CODE, it checks that same fact for the current call when execution reaches the statement. | интерпретатор (CODE) |
| B05 | 2230 | Checked modes refuse a move into the Structure itself or a descendant; native L2 does not add this check automatically. | интерпретатор |
| B06 | 2444 | Each method retains its own named failure and access/admission checks; a later refusal does not roll back already completed effects. | интерпретатор |
| B07 | 2679 | An incompatible argument rejects the call. | интерпретатор |
| B08 | 2687 | A refused write concerns the place already selected; it does not change the source selection. | интерпретатор |
| B09 | 2703 | A predicate may demand a value, run its default, and reject the call | интерпретатор (обёртка) |
| B10 | 2721 | An unusable intermediate or incompatible input/result causes ordinary refusal there, before later bodies. | интерпретатор |
| B11 | 2751 | invalid length refuses before F runs | интерпретатор (таблица) |
| B12 | 3001 | Handle refusal to deliver an original request before execution. | интерпретатор (таблица) |
| B13 | 3097 | The protocol defines when exclusion begins, what happens to already admitted commands, and how late commands under revoked grants are rejected. | интерпретатор (протокол) |
| B14 | 3193 | Parsing failure, admission refusal, execution error, lost reply, and still-running work remain distinct. | интерпретатор (вызовы) |
| B15 | 3287 | If forming an argument, result, or copied context would disclose forbidden material, the operation follows its ordinary refusal contract. | интерпретатор |
| B16 | 3328 | non-extractability produces refusal | интерпретатор (таблица) |
| B17 | 3334 | Prohibited nonce reuse is refused; a helper can generate a nonce, but it remains explicit protocol data. | интерпретатор (провайдер) |
| B18 | 3564 | If the caller declares plain `x :int 5`, the selected place can still be read, but a direct dynamic write is refused. | интерпретатор |
| B19 | 3644 | Its new place retains the distinct `uninit:int` type; ordinary int admission rejects consumption when initializing seen. | интерпретатор |
| B20 | 3658 | A direct write to the caller is refused. | интерпретатор (таблица) |
| B21 | 3721 | Refuses before CODE | интерпретатор (таблица вызовов) |
| B22 | 3723 | Refuses at `required` | интерпретатор (таблица вызовов) |
| B23 | 3724 | Refuses: this call supplied no actual | интерпретатор (таблица вызовов) |
| B24 | 3725 | Refuses at the applicable DATA/CODE check point | интерпретатор (таблица вызовов) |

Итого в B: 24 строк.

## C. Случаи приёмки с кодом 11 без предложения в `html/LMX_semantics.en.md`

| случай | код | где правило |
|---|---|---|
| refused_two_values | 11 | правило в html/LMX_grammar.en.md:1467–1468 (EBNF), не в семантике |
| refused_return_values | 11 | ссылка в случае: docs/spec/LMX_semantics.en.md:1444; в html такого предложения нет |
| refused_index_scalar | 11 | ссылка в случае: docs/spec/LMX_semantics.en.md:165–167; в html такого предложения нет |
| refused_type_names_nothing | 11 | правило в html/LMX_grammar.en.md:850, не в семантике |

Из двенадцати случаев с кодом 11 восемь покрыты строками A: `refused_no_right`, `refused_no_left`, `refused_no_left_statement` (A01), `refused_repeated_name` (A02, A03), `refused_call_scalar` (A04), `refused_repeated_call` (A06), `absent_store` и `absent_step` (A12).

## Примечание: случаи с кодом 15

`test_in_data`, `test_expression`, `test_unreadable`, `type_word_input`, `shape_local`, `pointer_other` ожидают код 15: форма ещё не переводится ядром. Они не относятся к отказам переводчика по правилу и в таблицы A–C не входят; см. `html/LMX_grammar.en.md` (таблица отказов грамматики).

