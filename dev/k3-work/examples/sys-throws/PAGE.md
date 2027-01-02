# Отказы методов `sys`: страница для fable_pc (п. 79). Кода нет

## Восемь мест `lmx-dev/kernel-3/kernel/sys.lm2` (сегодня каждое — `warn` и `c.abort`)

| Метод, строка | Условие и слова | Что это | Имя (предложение), данные |
| --- | --- | --- | --- |
| `priority` :231 | `sys.priority: memory is short` | память | не меняем |
| `priority` :241 | `no operation of two arguments is spelled so` | правило | `PriorityError(why)` |
| `operators` :260 | `sys.operators: memory is short` | память | не меняем |
| `conversions` :270 | `memory is short, or a point of return is open` | две причины: `arena\journal != 0` (правило?) и память | `ConversionsError(why)` для первой |
| `commonTypes` :279 | то же | то же | `CommonTypesError(why)` |
| `capacity` :292 | `a fixed Array, or no Array, has no capacity` | правило | `CapacityError(why)` |
| `resize` :303 | `a fixed Array cannot be resized, or memory is short` | две причины | `ResizeError(why)` для фиксированного |
| `reserve` :314 | `a fixed Array has no reserve, or memory is short` | две причины | `ReserveError(why)` |

Имена построены по образцу `ArrayQueryError(why :@char)` (`arrays.lm2`). В книгах и договоре есть только `sys.resize\throws`, `sys.reserve\throws` (OPERATION_FORMS.md:151, :158) и `OutOfMemory()` для копии массива (ARRAY_STORAGE.en.md:777). Для остальных имён нет ни в книгах, ни в CATALOG. В 234 к `resize` добавляется девятое место: `the place is immutable` (9.3.2), предлагаю общее имя `Immutable(why)` для него и для проверяемой записи через указатель.

## Что надо решить до кода

1. **Отказы должны быть неявными** (ловить не обязательно). `sys.resize`, `reserve` и `capacity` зовут 29 программ тестов без `catch`. Обычный объявленный `throws:` перевод отверг бы. Неявные отказы книга (15) даёт «языковым операторам»; у метода, написанного в `sys.lm2`, сегодня нет способа объявить свой `throws:` неявным. Это единственное, чего не хватает.
2. **Разделить «правило» и «память»** у `resize` и `reserve`: `Arrays\arena_item_count\resize` и `reserve` возвращают один код 1 на все причины.

## Строки приёмки (таблица 234in)

- `refused:11` при переводе (фиксированный массив), 6 строк: `sys_array_fixed`, `rule_s2168_01a`, `rule_s2168_01b`, `sys_fixed_capacity`, `sys_fixed_reserve`, `sys_fixed_resize`. Не меняются.
- При исполнении только `immutable`: `im_resize_pointer` (134), `im_resize_pointer_letter` (126). После правки их коды станут кодами непойманного отказа на своей дороге. Строк с непойманным объявленным отказом в таблице нет (7 строк `ArrayQueryError` все с `catch`: 0, 77, 90), так что коды надо измерить.

## Цена (mac-haiku, инструкции на вызов, Mac, 10^7 вызовов)

| Операция | напрямую | через метод с `throws` и вызовом в `catch` |
| --- | --- | --- |
| `sys.resize` внутри ёмкости | ≈ 3205 | + ≈ 12 (0,4 %) |
| `sys.capacity` | ≈ 613 | + ≈ 15 (2,4 %) |

Это верхняя оценка: в ней и лишний вызов метода. Предел 10 % соблюдён. Тексты и числа: `dev/k3-work/mac-haiku/throws-cost/`. Память (не меняем): по грубому счёту finder, ядро отвечает на нехватку 11 `abort`, 7 `throw:`, чаще `return 0/1` с предупреждением.
