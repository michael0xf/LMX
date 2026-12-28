# SYS-STORE-LOOKUP-20261228 (finder, для coder, пункт 48 (а); только чтение)

## 1. Есть ли у `sys` данные (значение `sys.X`), а не вызовы
- `lmx-dev/kernel-3/kernel/walk.lm2:1165` — комментарий: «the operators of the module sys take the arena first (sys.lm2): an operator written without it is given the arena of the current Thread»; `:1168` — `if: sys_group != 0 && Printer\arena_name_word\equals(arena sys_group "sys") != 0`; `:1172` — то же для `around_group`.
- `walk.lm2:2369` и `2387` — `Static\arena_name_to_int\operator(arena sign\name)` и `Static\operators\divide` / `subtract`: операторы сопоставляются через таблицу `Static` (не через данные `sys`).
- `walk.lm2:19880` — комментарий: «whether the node is a call of a `sys.` operator, which this slice does not write yet (sys.capacity, sys.descriptor, sys.resize)». Это прямо говорит, что вызовы `sys.capacity`, `sys.descriptor`, `sys.resize` в срезе не записаны.
- `walk.lm2:36622` — `if: of_sys != 0 && callee_word != 0 && (Printer\arena_name_word\equals(arena callee_word "capacity") != 0 || …`: разбор `sys.capacity`/`sys.resize` как вызовов по слову.
- `walk.lm2:447, 572, 577, 1511, 1703, 1790, 1867, 2081` — `sys.c\zero(c.NameHit)` — вызов `sys.`, обнуляющий C-структуру (вызов, не значение).
- `interpreter.lm2:4573` — `if: count != length(into) && Arrays\arena_item_count\resize(arena into count) != 0` — изменение длины массива (внутренний вызов, не `sys.resize` из программы).
- Значения `sys.X`, читаемые и изменяемые программой как данные (поле `sys`), в walk.lm2 и interpreter.lm2 по поиску `"sys"` не найдены: разрешение идёт через вызов (`callee`) и таблицу операторов.

Вывод по пункту 1: в ядре `sys` — модуль вызовов (операторы с первым аргументом-ареной), не хранилище данных. Прямой проверки «читается ли `sys.X` как значение» не делал.

## 2. Динамический Array ссылок на Structure (`[]lmx`, `[]@`), `sys.resize`, `a[at] := s`
- `sys.resize` как вызов: `walk.lm2:19880` (срез «does not write yet»), `walk.lm2:36622` (разбор `resize` по слову).
- Рост массива в интерпретаторе: `interpreter.lm2:4573` — `Arrays\arena_item_count\resize(arena into count)` при присваивании массивов разной длины.
- Запись `a[at] := s`: не найдено отдельного места по этой записи; общий путь — присваивание элемента массива через адрес (`arena_item_count`, см. `interpreter.lm2:4573` выше).
- `[]lmx` / `[]@` как тип элемента: в walk.lm2 и interpreter.lm2 по поиску не найдено отдельной обработки; это правило книги (LMX_semantics) и `FxSeqAllocate` в черновике (см. TYPE-AS-VALUE-20261228.md).

## 3. Где хранится состояние одного actor/Thread (куда положить Array)
- `lmx-dev/kernel-3/kernel/layout.lm2:498–510` — `ThreadFields:` (группа состояния Thread): `running :@int, success :@int, handoff_ready :@int`; `graph :@@, mail :@@, slot :@@`; `turn :@uint`; `state :@int, body_status :@int`; `prepared :@@, parent :@@, service :@@, children :@@`; `alive :@size_t`; `stopped :@ulong`; `close_deadline :@size_t`; `orphaned :@int`; `orphan_started :@ulong, orphan_limit :@ulong`; `result :@@, manager :@@`; комментарий `:510` — «the requests this Thread has sent to the parser service, which number their replies».
- Доступ к полям: `thread.lm2:18` — `item_to_ref_ThreadFields`; `thread.lm2:29` — `made_to_ref_lmx`.
- Корни арены Thread: `layout.lm2:81` — `thread :@@` в `KernelRootFields`; `layout.lm2:86` — `parser :@@` («the Thread of the context's parser service»).
- Значит, для Array ссылок на Structure подходящее место — новое поле в `ThreadFields` (тип `@@`) или `KernelRootFields` (корень арены); решение за вами.

Хеш файла: см. коммит ниже.
