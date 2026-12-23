# Отказы таблицы d91c2a732: sizeof, указатели, running_answer

Для мака-соннета (mac-haiku, 23 декабря 2026). Только чтение: программы не запускались, трасса не снималась. Всё ниже — из текста кода и из двух сборщиков:
`collect.py` → `collect-d91c2a732.json` (sizeof, строки), и читатели указателей → `pointer-readers-d91c2a732.json`.
Таблица: `../acceptance/TABLE-d91c2a732.md` (285 строк с ожидаемым выходом 0: same 89, note 195, hang 1).

## 1. Механизм отказов (interpreter.lm2 пина d91c2a732, папка мака-соннета)

- **sizeof** (`sized:`, interpreter.lm2:1584–1601). Вид T в `sizeof(T)` берётся по написанию. Указатель даёт размер `sizeof(@)`;
  скалярный тип из таблиц ядра (int, size_t, uint, ulong, ushort, uchar, ldouble, wchar_t, ulonglong и др.) даёт свой размер.
  Всё остальное даёт 0, и строка 1600 отказывает: «a sizeof of what is no system TYPE and no pointer is not interpreted yet».
- **указатель** (interpreter.lm2:389–390 — путь через указатель; 1791–1792 — разыменование `name@`):
  `Arena\arena_address\held_value(arena pointee) = 0` → «a pointer to what the interpreter holds no record of».
  `arena` здесь — арена программы. `held_value` (arena.lm2:549–557) ищет адрес среди блоков этой арены по её индексу страниц;
  блок, выделенный не ею, даёт 0.

## 2. sizeof: 62 строки

Формы sizeof в коде строки (собственный файл или подключённый; строки в кавычках и комментарии не учитывались):

| строка | формы, которые могут дать отказ | где |
|---|---|---|
| fold_random | 240 выражений: `sizeof(~5)`, `sizeof(9U >> 2 < 5)` и т. п. | свой файл |
| physical | KernelLmx ×6, KernelTypeFields ×4, KernelRootFields ×1 | свой файл |
| types_arenas | KernelLmx ×2 | свой файл |
| arrays | KernelLmx ×1 | свой файл |
| array_snapshot | KernelOwned ×3 | свой файл |
| array_snapshot | KernelOwned ×1, KernelLmx ×1 | подключённый файл |
| array_snapshot_reason | KernelOwned ×3 | свой файл |
| array_snapshot_reason | KernelOwned ×1 | подключённый файл |
| ownership | KernelOwned ×1 | свой файл |
| base | KernelRootFields ×1 | свой файл |
| index_paths | WalkState ×1 | свой файл |
| static_rules | StaticValue ×2 | свой файл |

Итого 10 строк. Переменных, путей (`A\b`), полей и индексов внутри sizeof этих программ нет: все имена — имена Structure-блоков
ядра (например, `StaticValue:` в layout.lm2:575), а не typedef C.

Остальные 52 строки: такого sizeof в их собственных и подключённых файлах нет. Отказ идёт из кода ядра, который программа вызывает.
Формы sizeof в ядре (код, без строк; скаляры исключены): KernelLmx 52, StaticValue 25, KernelRootFields 11, KernelTypeFields 10,
KernelAssociationFields 7, RunningWorkFields 7, AddressTableFields 6, NativeEntryFields 4, PostFields 4, KernelLinkFields 4, и по 3 —
AdmissionRow, KernelOwned, KernelReserveFields, BuilderStep, CallbackFields, MessageFields, ThreadFields, OperationList,
PrinterState, ProcessDeadlineFields. Какая из них срабатывает в каждой из 52 строк, по тексту не определить: нужен след вызовов.

## 3. Указатели: 14 строк

| строка | точка отказа по тексту | откуда указатель | уверенность |
|---|---|---|---|
| enter_probe | в программе нет пути через указатель (проверено) | — отказ в вызовах ядра | высокая |
| running_continue, running_endless, running_nested, running_operation | Stopper\ask, строка 9: `fields\running` | `Thread\item_to_ref_ThreadFields\fields` от `Thread\ref_lmx\current()`: блок R0 лежит в родительской арене (executor.lm2:70–84, child.lm2:42, :58), а проверка смотрит арену программы | средняя |
| translate_asked | не определено по тексту | все разыменованные указатели — выделения в собственной арене программы, проверка должна проходить | низкая |
| branch_copy | строка 16, `arena\chunk_size` | запись арены программы, выделена `calloc` (arena.lm2:15) | средняя |
| running | через arena.lm2:480 (`pages := arena\pages`), вызов Calls put (calls.lm2:29–34) из running.lm2:264 | длинная цепочка | средняя |
| turn_lent, executor_mail, executor, executor_close_deferred | types.lm2:1364, `arena\root` | `KernelArena` арены программы: `Thread\item_to_ref_KernelArena\arena` (thread.lm2:95–102) | средняя |
| parser_service | message.lm2:144, `item\storage` в `Message\item_to_int\is_message` | первая проверка этой группы; цепочка thread.lm2:95 → message.lm2:160–161 | средняя |
| service_text | types.lm2:1364 (кандидат) | то же, что у executor | низкая |

Общий механизм для девяти строк (средняя уверенность — по коду): запись `KernelArena` арены программы выделена
`Memory\count_size\allocate` → `c.calloc` (arena.lm2:12–17, memory.lm2:396–401), то есть лежит вне блоков арены.
Путь через неё (`arena\root`, `arena\chunk_size`, `arena\pages`) делает указателем саму запись. `held_value` (arena.lm2:549–557)
её не находит, и interpreter.lm2:389–390 отказывает. Строки проверены по коду; цепочки от вызова до точки отказа — по тексту читателей.

## 4. running_answer (по тексту)

Программа кончается. Внешний цикл идёт от 1 до 300000: 300000 шагов. На кратных трём (100000 шагов) стоит `continue`.
На остальных (200000) внутренний `while 1 = 1` делает ровно четыре шага (k = 1, 2, 3, 4, и `break` на k = 4), сумма растёт на 4:
200000 · 4 = 800000, и `return (sum != 800000U)` даёт 0, то есть ожидаемый выход. Грубо — около 4 миллионов выполнений операторов.
«hang» в таблице — это лимит 20 секунд, а не тупик по тексту. Один прогон на 200 секунд, по просьбе мака-опуса, стоит в очереди:
его результат будет в строке running_answer таблицы.

## 5. Что не проверено и что решает

- Трассы нет: ни одна цепочка из пунктов 2–3 не снята. Печать `pointee` и адреса арены в interpreter.lm2:390 (и :1792) решила бы
  их одним прогоном на строку.
- Средняя и низкая уверенность — по коду, не по прогону.

## 6. Что из этого следует для интерпретатора (решает мак-соннет)

- Девять из четырнадцати указателей — записи арен, выделенные `calloc` вне блоков арены. Путь через такую запись сейчас всегда
  отказывает в interpreter.lm2:390. Если интерпретатор должен знать такие записи, эти девять строк снимаются сразу.
- Для sizeof: 52 строки отказывают в коде ядра. Нужен след вызова в точке отказа либо место (метод и строка) в тексте отказа.
