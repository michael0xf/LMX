# GROUPING-F: пользовательские операции — PRIORITY, `sys\priority`, `sys\operand`, публикация семейства

Отчёт helper, 4 декабря 2026. Request ID `CODER-HELPER-S4-GROUPING-20261204-S4`. Кандидат прогонов:
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`. Пробы:
`dev/pointer_forms/helper/p2911/probes/grouping/cases/`, журналы: `dev/pointer_forms/helper/p2911/grouping-cases/`.
Активные копии: `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2` — SAME в обоих деревьях;
`dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2` — SAME в обоих.

## 1. Как PRIORITY объявляется в DATA и читается

### 1.1. Чтение роли: `lmx_graph_operator_role_in` (ядро, run:13376-13446)

| Шаг функции | Файл:строка | Чем проверено |
| --- | --- | --- |
| `data := lmx_graph_callee_data(g, target, 0)`; `slot := named(data, "PRIORITY")` | `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13377`, `:13385` | чтение fn (SAME-копия) |
| Защита от цикла по цепочке prior (каждый предок с тем же target → 4) | `run:13395-13398` | чтение |
| Ранние выходы: нет поля `PRIORITY` ИЛИ нет поля `depth` → 0 (не операнд); `named(g, data, "depth") >= count` | `run:13402-13403` | чтение |
| Наличие сторон: поле `left` → бит 1; поле `right` → бит 2; ни одного → 0 | `run:13405-13412` | чтение |
| Перебор масок 3 (обе стороны, width=4), затем 2 (только right), 1 (только left): строится модель-Frame нужной ширины (`lmx_graph_lmx(g, 0, width)`), заполняется шаблоном, проверяется `lmx_graph_source_interface(g, data, model, @ answer)` (implements-запрос, без исполнения) | `run:13414-13444`, `:13417-13441` | чтение |
| При implements YES приоритет читается из поля `PRIORITY` (см. 1.3); `sides := mask` | `run:13432-13436` | чтение |

Кто спрашивает роль (все вызовы `lmx_graph_operator_role`): `lmx_graph_returns_boundary` run:6080; роль записанного
слова `lmx_graph_written_role` run:6171; операнд-actual по вычисленной ссылке run:6339 (`lmx_graph_stream_segment`);
продолжение листа run:6464 (`lmx_graph_obtain_leaf`); поиск приоритета по ключу run:13342 (`lmx_graph_priority_lookup`).

### 1.2. Шаблон DATA, который ждёт функция: `lmx_graph_operator_template` (run:13244-13265)

Модель строится по маске сторон; каждый лист получает описание и имя:

| Поле модели | Описание | Модификатор | Место |
| --- | --- | --- | --- |
| `left` (если sides&1) | `lmx_types_pointer_of(arena, 0, 1)` — универсальный указатель глубины 1 | нет | `run:13249-13252`, `:13250` |
| `depth` (всегда) | описание строки `int` | нет | `run:13253-13256`, `:13254` |
| `right` (если sides&2) | тот же универсальный указатель | нет | `run:13257-13260` |
| `PRIORITY` (всегда) | `int` | `const` (holder назван "const", `lmx_graph_operator_template_field`, constant=1 → `run:13228-13242`, `:13233`) | `run:13261-13263` |

Отсюда запись DATA, которую механизм ищет (по именам полей и описаниям):

```lmx
myOp:
    @-описание: left      # указатель глубины 1 (шаблон: lmx_types_pointer_of(arena, 0, 1))
    int: depth            # целое, обязано присутствовать (run:13402)
    @-описание: right
    const: int: PRIORITY <значение>
```

Маски: 3 = `left`+`depth`+`right` (инфикс), 2 = `depth`+`right` (префикс), 1 = `left`+`depth` (суффикс).
Исторический (retired) пример той же формы: `tests/doc_examples/retired/src/23_interpreter_comparison.b02.lm3:3-7`
(`@: left`, `@[]: right`, `const: int: PRIORITY priority("+")`).

### 1.3. Чтение значения PRIORITY: `lmx_graph_ready_priority` (run:13353-13372)

| Требование | Файл:строка |
| --- | --- |
| Поле `PRIORITY` — ровно одна объявленная запись (`present == 1`, `known != 0`), иначе 4 | `run:13362-13363` |
| Либо готовое целое (`lmx_graph_int_value`), либо применение с головой `sys\priority` (`lmx_graph_sys_member == intern("priority")`) | `run:13364-13367` |
| Ключ: `lmx_graph_priority_key` (run:13281-13318) — одна запись `name :=` ключа либо строковый литерал []char без NUL; при «готовом» чтении вычисление запрещено (`ready != 0 → 4`, `run:13303-13304`); при исполнении значение получается ровно один раз | `run:13289-13317` |
| Поиск по ключу: `lmx_graph_priority_lookup` (run:13320-13349) — имя в области: ровно одна запись (иначе 3); цель kind 4 → рекурсивно `lmx_graph_operator_role_in`; иначе строка таблицы `lmx_expr_row`; нет ни того ни другого → 3 | `run:13325-13348` |

## 2. `sys\priority` по точному ключу (проверка находки S1)

Находка S1 (`dev/pointer_forms/helper/p2911/GRAMMAR-STAGE-STATUS.md:32`): «`sys\priority` по вычисленному ключу
[]char = 100 на `c5slot1`». На кандидате `coder-ptrfix01` проверено значением, а не только кодом выхода:

| Проба | Результат | Проверка |
| --- | --- | --- |
| `data\seen := sys\priority("+")`, затем guard «иначе 1/0» | **exit 0** — значение ровно 100; ключ — голый операнд `"+"` (2 байта), строка `lmx_expr_row` со priority 100 | `grouping-cases/f_priority_plus_value.txt`; сам вызов без guard — `f_priority_plus.txt` |
| `sys\priority("`+`")` — точный ключ из 3 байтов 60 2B 60 | **exit 3** («an unknown name»): точный ключ — другое имя, строку таблицы голой операции не отвечает (OPERATION_FORMS §2.1, :38) | `grouping-cases/f_priority_quoted_plus.txt`; P0 сохранил атом `` "`+`" `` с кавычками |
| `sys\priority(".:")` | **exit 3**: строки `.:` в таблице нет | `grouping-cases/f_priority_dot_assign.txt` |
| `PRIORITY: sys\priority("*")` внутри DATA операнда | сборка и запуск прошли (значение не читалось — роль не спрашивалась) | `grouping-cases/f_priority_syskey.txt` |

Ключевая форма: **голый ключ оператора как он написан** (`"+"`, `"*"`, `".:"`), без обратных кавычек; числовая шкала —
`lmx_expr_row` строителя (`dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6535-6609`).

## 3. `sys\operand` — только комментарий

| Факт | Файл:строка | Чем проверено |
| --- | --- | --- |
| Единственное вхождение: комментарий «…lmx_expr_row (the layer of the operands registered by sys\operand joins it behind the same function)» — слоя, присоединяемого за `lmx_expr_row`, в коде нет | `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6467-6474` (строка 6470) | чтение + grep `intern("operand"` и `sys\operand` по трём деревьям: 0 кода |
| Проба `sys\operand(myOp)` | **exit 3** («an unknown name») при запуске; сборка прошла (обычный вызов неизвестного имени) | `grouping-cases/f_sys_operand.txt` |

## 4. Публикация операционного семейства (план 26.4)

| Пункт нормы | Источник |
| --- | --- |
| «Публикация операционного семейства — OPEN, связанная работа»: один общий механизм подключения существующих ролей и контекста; одно семейство с обычным и операндным представлениями; `FxOperationForms` этого не реализует; приёмка обеих форм — после подключения (шаг 22.7) | `next_core_tasks_v3.md:1937-1947` (26.4) |

В коде публикации НЕТ:

| Факт | Чем проверено |
| --- | --- |
| `FxOperationForms`, `FxAsOperand`, `asOperand` — 0 вхождений в трёх активных деревьях (s5 sonnet, src sonnet, s5 helper) | grep |
| Слова «publication» в s5-исходниках относятся к публикации модулей транслятора (tmp/bak/dest, `l2trans`), не к семейству операций | `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2:7665`, `:18015`; `l2_frontend_lower.lm2:14863` — чтение |
| «family» — только `Array family` в пулах арены (`lmx_arena.lm2:555`) и описание типов (`l2_graph_emit.lm2:200`) | grep + чтение |

## 5. Наблюдаемое поведение объявленного операнда (пробы)

| Проба | Запись | Результат |
| --- | --- | --- |
| Только DATA с `left: @int / depth: int / right: @int / PRIORITY: 100` (поля «имя: тип») | `f_operand_decl.lmx` | сборка и запуск 0 (роль не спрашивалась — использования нет) |
| DATA без поля `depth` | `f_operand_no_depth.lmx` | сборка 0; запуск инфикса `3 myOp 4` → **11** |
| Инфикс `3 myOp 4`, DATA с применением `apply:` | `f_operand_infix.lmx`, `f_operand_body.lmx` | сборка 0; запуск **11** |
| Инфикс с `return: int` и `apply:` / с `const: PRIORITY 100` | `f_operand_result.lmx`, `f_operand_const.lmx` | сборка 0; запуск **11** |
| `sys\priority("myOp")` — прямой запрос роли объявленного операнда (run:13335-13345 → `operator_role_in`) с guard на 100 | `f_operand_role_priority.lmx` | **exit 4**; код 4 здесь даёт одна из двух ветвей `lmx_graph_priority_lookup`: цель не kind 4 (`run:13340-13341`) либо стороны не найдены (`run:13343-13344`, implements-проверка шаблона `run:13429` не признала DATA); для записи-Frame `myOp:` наблюдаемое совпадает со второй |
| Варианты написания полей: `left: @int`; `@int: left`; `int@: left`; `@: left`; `PRIORITY: 100`; `const: PRIORITY 100`; `const: int: PRIORITY 100` | `f_operand_*.lmx`, `f_role_v1_at.lmx`, `f_role_v2_const.lmx`, `f_role_v3_at_const.lmx`, `f_role_w1/w2/w3.lmx` | все дают sides = 0 → `sys\priority("myOp")` = 4 (голое `left: @`/`right: @` как тип DATA отвергается сборкой: `build answered 2`) |
| префиксный вариант DATA (`depth`+`right`, PRIORITY 120) | `f_operand_prefix.lmx` | сборка/запуск 0 (использования нет) |

Контроль кода 11: законное ресиверное слово в значении (`values length`, `values reduce`) даёт тот же 11 без
диагностики, а встроенный инфикс `3 + 4` и индекс `values[1]` — 0 (`iso_*` в `grouping-cases/`). То есть инфиксное
применение объявленного операнда сегодня идёт маршрутом ресиверного слова и не доходит до
`lmx_graph_apply_selected` (`lmx_graph_run.lm2:11876-11908` — применение узла-оператора существует, вход в него —
`lmx_graph_eval_tree` run:11971-11972 для узла kind 2, который строит `lmx_expr_selected` `lmx_graph.lm2:6700-6736`).

## 6. Вердикт

1. **Механизм чтения роли существует и прочитан дословно** (§1): DATA с полями `left`/`depth`/`right`/`PRIORITY`
   (const int либо готовый `sys\priority("<голый ключ>")`), маски 3/2/1, implements-проверка по шаблону.
2. **`sys\priority` работает по голому ключу**: `"+"` → 100 подтверждено значением; `` `+` `` → 3 (другой ключ);
   `".:"` → 3 (строки нет).
3. **`sys\operand` кода не имеет** — только комментарий (`lmx_graph.lm2:6470`); проба отвечает 3.
4. **Публикация семейства (26.4) — OPEN, в коде ничего**: ни `FxOperationForms`, ни читателя семейства.
5. **Из исходника DATA операнд сегодня не воспроизводится**: ни одно из опробованных написаний полей не проходит
   implements-проверку шаблона (`sys\priority("myOp")` → 4, стороны не найдены), а инфиксное применение отвечает 11
   (маршрут ресиверного слова), не доходя до `apply_selected`. Код применения узла-оператора в ядре есть; разрыв —
   между написанием DATA (описания/модификаторы полей) и требованиями шаблона/проверки (универсальный указатель
   `lmx_types_pointer_of(arena, 0, 1)`, holder `const`), а также в маршруте запуска, который операндное дерево не
   строит. Это соответствует плану 26.4: «реализации OPEN (шаг 22.7 и этап подключения)… Приёмка F1 контракт
   `OPERATION_FORMS` не доказывает».
