# Шаг 4 пункта 29.12: присваивание указателю выбирает ветвь по полученному RHS

Opus, 2 декабря 2026. Пункт плана — `next_core_tasks_v3.md#revision-20261202`, шаг 4. Кода нет. Исполнитель —
Sonnet. Опись мест — `dev/pointer_forms/sonnet/p2912/STEP4-SITES.md` (`bd3099ba5`, строки по сцене `a3c`).

## Норма

`LMX_semantics.en.md#pointer-assignment` (таблица «Destination and RHS»), `ARRAY_STORAGE.en.md:532-545`: «For
assignment, obtain RHS once and use its type and the existing conversion/`satisfies` contract. A pointer RHS assigns the
pointer itself under its pointer TYPE admission. A numeric RHS is an address candidate: bare `@` accepts every numeric
address, and a typed pointer checks that address against its target requirement. … Zero is admitted by this same
address contract and resets the pointer; it is not a separate assignment rule. Failed address admission does not fall
back to writing the numeric value into the pointee. A nonpointer, nonnumeric Array RHS instead copies elements into the
existing target Array storage. Never dereference a pointer RHS to find another assignment interpretation or obtain RHS
twice. … An absent/null target cannot supply a write-through place». Оператор `@x` — `LMX_grammar.en.md:846`
(«`@x` explicitly obtains a numeric address») и `ARRAY_EXPRESSIONS.en.md:11` («A pointer-valued RHS retains its TYPE»).

## Правило реализации

1. **Одна операция для места указателя.** `lmx_graph_pointer_assign(g, place, rhs)` (имя — Sonnet) зовут все маршруты,
   когда описание места — указатель (вид описания, не вид узла графа): место кадра по имени, известное место, путь
   (`S\p`, `data\p` — лист указателя в пути больше не уходит в скалярную ветвь), приём указателя в удержанное DATA,
   объявление со значением-выражением и выпущенный эмиттером код. Первая запись в отсутствующий указатель — часть этой
   операции на любом маршруте (сегодня её делает только маршрут кадра, `lmx_graph_leaf_establish_in`); отсюда дефект 2
   описи уходит как следствие. Литеральное объявление (`@int: p 7`), которое построитель строит при построении,
   проверяется тем же адресным допуском при построении — фаза литеральных записей не меняется.
2. **Ветвь — по TYPE полученного RHS.** RHS получается один раз; ветвь выбирает его TypeRef, никогда вид места и
   никогда биты значения:
   - (а) **TYPE RHS — указатель** (переменная-указатель, результат `@x`, `@link`): допуск TYPE указателя —
     `lmx_types_admits(требование места, TYPE RHS)`; допущен — место перепривязывается к адресу, который RHS держит
     (нулевой остаётся нулевым); не допущен — отказ 4. RHS не разыменовывается. Голый `@` в `@int` — отказ:
     общий тип в частный не подходит.
   - (б) **TYPE RHS — числовая строка** (любая строка, между которыми работает таблица конвертаций, в том числе
     переменная `int: i`): число переводится в адрес парой таблицы из своей строки в строку адреса (`size_t`,
     `LMX_POINTER_SIZE` байт), точно; нет пары, отрицательное, неточное или не помещается — отказ 4 (контракт целых,
     Р137). Таблица — данные автора (L1.4); пар этот шаг не добавляет (уточнение до сборки `a4b`: у таблицы нет пары
     `double` → `size_t`, поэтому `16.0` в голый `@` — отказ; первая редакция ошибочно обещала перевод). Затем адресный
     допуск: адрес 0 допускается для любого требования (первая строка той же проверки, не ветвь присваивания) и
     обнуляет указатель; голый `@` допускает любой адрес без поиска; типизированный указатель читает TypeRef перед
     значением по адресу (`value - LMX_POINTER_SIZE`, доступ арены адрес/тип) и допускает его требованием цели
     (`lmx_types_admits`); адрес, которого арена не знает, — 0, отказ 4. Число в цель не пишется никогда.
   - (в) **TYPE RHS — Array** (значение, не указатель): берётся текущая цель указателя; цель — экземпляр Array —
     `lmx_graph_array_assign(цель, rhs)` по шагу 3 (допуск, форма, снимок); цели нет (отсутствие, нуль) или цель —
     не Array — отказ 4. Указатель не перепривязывается (сегодняшняя перепривязка `p := a` уходит).
   - (г) **Другие RHS** (Structure, lmx-link, строка): договор этого шага их не меняет; lmx-link — шаг 5. Общего
     запасного пути нет.
3. **Таблица конвертаций и `satisfies`.** Точки входа `satisfies` в ядре нет (опись, раздел 3). Адресный допуск 2(б)
   и есть `satisfies` адреса — `lmx_graph_pointer_admit_in`; языковой оператор `satisfies`, когда он появится,
   зовёт ту же проверку. Таблица конвертаций в 2(б) переводит число в адрес. Тип значения по адресу таблицей не
   конвертируется: указатель цель не конвертирует, поэтому пара таблицы (`i8` в `int`) не допускает `@int` над
   значением `i8` — допуск TYPE цели требованием.
4. **Оператор `@x`.** Одна функция для каждой цели с записью: значение — адрес места значения `x`, TYPE — `@T`, где T
   — TypeRef `x` (`lmx_types_record_reference`; у элемента Array по пути — описание элемента Array, отдельного
   TypeRef перед элементом нет). `lmx_graph_ref_int` — частный случай этой функции и уходит как отдельная; выпущенный
   код (`l2_graph_tool.lm2:798`) зовёт ту же функцию. Цель Structure (`lmx_graph_ref_lmx`) переходит на ту же функцию
   в шаге 5 вместе с lmx-link.

## Контроли

До сборки (Sonnet, `dev/pointer_forms/sonnet/controls`, раздел шага 4 в `ARRAY-EXPECTED.md`), по правилу выше:
- `@x` над Array, элементом Array, указателем: `@[]int: p @a`, `@[3]int: p @s`, `@int: p @values[1]` — успех;
  `G8_admits` — успех; `G9_refused` (`@[3]int` из `@[]int`-цели длины 2) — отказ по допуску TYPE (теперь по правилу);
- (а): `@int` из `@int` — успех; `@int` из голого `@` — отказ 4; `@` из `@int` — успех;
- (б): `@int: p` и `p := 7`, `p := i` (`int: i 5`), `p := -1`, `p := 1.5` — отказ 4, цель не меняется;
  `@: p` и `p := 7` — успех без разыменования; `p := 0` — нуль для `@int`, `@[]int`, `@`;
- (в): `[3]int: s [1 2 3]`, `[3]int: b [7 8 9]`, `@[]int: p @s`, `p := b` — `s[0]` равно 7, `p` по-прежнему на `s`;
  `@[]int: p` без значения и `@[]int: p 0` с `p := b` — отказ 4; `@: q @i` и `q := b` — отказ 4; `@[3]int: q @s` и
  `q := t` (`[2]int: t`) — отказ 4 по форме, `s` прежний;
- путь: `data\p := @i` в отсутствующий `@int: p` DATA — успех (пробы описи `p1`–`p4`).
Строки набора: `checks_pointer_takes_number` и `checks_reference_structure_takes_int` — по правилу 6
`design/pointer-forms/POINTER-LEAF-ROWS-EXPECTED.md` (универсальный `@` принимает любой адрес); строки, которые
сегодня отвечают 4 из-за маршрута пути (`k3_reference_places`, `uninit_reference_visibility`,
`physical_reference_records`), — исход по правилу 1 после сборки; Sonnet до сборки выписывает их ожидания по правилу,
Opus подтверждает.

## Приёмка (Opus, 2 декабря)

Шаг 4 и пункт PNX (путь ничего не исполняет, книга `#path-reads-no-execution`) приняты на сборке `a4e` (наложение
`6ca4e6940`, s5 `1e1c8bb86`; подшаги 4b–4e и перевод исходников — `from_opus.md`, раздел 3):
- контроли: 190 из 236, все строки шага (`S4_*`, `S4C_*`, `S4D_*`, `S4E_*`, `S5_merge_literal_*`) как записаны,
  включая `S4D_path_read_computed_refused` (PNX); ни один контроль, проходивший на `a4d`, не падает;
- самопроверки: 19 программ, 0 отказов;
- набор: 394 проходят (`a3c` — 378); против `a4d` новых падений нет, `marks_ref_code_private` проходит; строки PNX
  движутся ровно по описи `dev/pointer_forms/sonnet/pnx/ROWS.md` (`merge_held` 3→4, `own_initializer` 5→11,
  `known_data_deferred` →11, `merge_nested_part` ok→3, `merge_reference` →3, `received_field_read_refused` —
  исполняется до конца, `calls 0`); переведённые программы — по вердиктам `MIGRATION-POINTER-FORM.md`.
Повторный прогон по правилу 4c закрепил `checks_data_read_not_reference` как `0 1 0`. Строка с `seen 5`
проходит в интерпретаторе и обоих нативных режимах. Удержанное DATA остаётся открытым. При вложенной передаче
указателя внешний метод после возврата видит 7 вместо 9. Строки с текстом вне нормы остаются в фазе B.
[Наблюдения и контроли](../../dev/pointer_forms/codex/p2912/STEP4-FOLLOWUP.md)

