# MAIL-WAIT-FACTS-20261228 (finder; факты, без оценок)

Дерево: замороженная 231, `C:\Users\mtkra\AppData\Local\Temp\claude\s\855982031723\scratchpad\lmx-dev\kernel-3\kernel` (строки ниже — по нему). Только чтение. Книги по синхронизации не проверялись, кроме поиска слова `synchronized` в html/LMX_semantics.ru.md и html/LMX_grammar.ru.md (ничего не найдено).

## 1. Как Thread без работы ждёт письмо

Ждёт, а не опрашивает пустым циклом. Опрос с паузой есть, но только в другом месте (см. пункт 3).

- Ожидание письма: `Post\box_milliseconds_to_int\await` — post.lm2:513–525. Внутри: если у ящика есть колокольчик (`fields\bell`), вызывается `Platform\bell_waiter\wait(bell milliseconds)` (post.lm2:521–522); если колокольчика нет или он вернул «время вышло», — `Platform\ms\milliseconds(milliseconds)` (post.lm2:524), то есть сон на заданное время.
- Вызывающий сон в цикле — running_lane.lm2:66–84: `while` (пока Thread работает и расписание в состоянии waiting) берёт голову ящика, делает шаг, и если письма есть — `continue` без сна; если нет — `Post\box_milliseconds_to_int\await(box 1U)` (running_lane.lm2:84). То есть ожидание 1 мс максимум.
- Другие ожидания в ядре: stub.lm2:64 и 113, control.lm2:168, parser_service.lm2:317 — `await(…, 1U)` или `10U`; `Platform\ms\milliseconds(1U)` в executor.lm2:234 (цикл R0, «the loop does not spin»), settle.lm2:78, interpreter.lm2:13050 (цикл `RunningLane\schedule\ended` с паузой 1 мс), parser_service.lm2:319; process_deadline.lm2:88–93 — куски сна до 10 мс.
- Механизм колокольчика по ОС (platform.lm2, метод `os:`):
  - Windows (`win:`, строки 520–618): `bell_made\open` = `CreateEventA` (523–526); `bell\ring` = `SetEvent` (531–532); `bell\close` = `CloseHandle` (533–534); `bell_waiter\wait` = `WaitForSingleObject` с таймаутом (541–542; возврат 1, 0 при таймауте, -1 при отказе системы). Сон `ms\milliseconds` = `Sleep` (612).
  - macOS (`mac:`, строки 965–1026): колокольчик = `pthread_mutex` + `pthread_cond` + флаг `rung` (969–979); ожидание `pthread_cond_timedwait_relative_np` под `pthread_mutex_lock` (990–1003).
  - Прочие POSIX (`default:`, строки 1027–1180): то же на `pthread_cond_timedwait` с часами `CLOCK_MONOTONIC` (1031–1092: ожидание 1075–1092, `pthread_cond_timedwait` на 1089); сигнал `pthread_cond_signal` (1058); сон `nanosleep` (1155); уступка процессора `sched_yield` (1147); создание потока `pthread_create` (1177).

## 2. Что будит

- Отправитель: `Platform\bell\ring` вызывается из `box_to_int\ring` (post.lm2:177–185, вызов в строке 184) и из `arena_box_target_donor` (post.lm2:316–356, вызов в строке 355). Комментарий post.lm2:353: «the change first, then the ring, both under the box's monitor».
- Время: если никто не звонил, ожидание кончается по таймауту (1 мс у running_lane, см. выше); после него Thread сам снова смотрит ящик (running_lane.lm2:66–84).
- Звонок, поданный, когда никто не ждёт, сохраняется: комментарий platform.lm2:522 и 524 (bell_waiter). Это следствие Windows event и POSIX флага `rung`.

## 3. Как ребёнок следит за родителем (и наоборот)

- Ожидания «ребёнок следит за родителем» нет. Нет ни будильника, ни ожидания у ребёнка на родителя.
- Родитель опрашивает детей в своём ходе: `Thread\item_now\poll_children` вызывается из turn.lm2:189 (`if: Thread\item_now\poll_children(item now) != 0`). Метод `poll_children` — thread.lm2:850 и далее: для каждого ребёнка читается счётчик `fields\alive` (`Memory\counter\load`); если счётчик ненулевой (штамп), он сравнивается с пределом `slot\limit` через `Clock\stamp_now\read` (thread.lm2:~862–866). Если предел прошёл — `running` ребёнка ставится в 0 (turn.lm2:185 `Memory\flag_value\store(fields\running 0)`), иначе штамп обновляется (turn.lm2:180). Значит, останавливает ребёнка родитель, а не ребёнок сам.
- Слово «poll» в thread.lm2:473–475 — это бюджет шагов (`work :int 10000`, `nested :int 8`), не опрос.
- Опроса с паузой в этом пути нет: это проверка в ходе родителя при каждом его шаге.

## 4. Каждый lock, mutex и atomic вне файлов почты

Замков (`pthread_mutex`) вне platform.lm2 нет (grep по всем *.lm2 и *.h/*.c: только platform.lm2:969–1092). Атомарные операции — `Memory\flag` / `Memory\counter` (обёртки C `__atomic_*`, memory.lm2:665–710; объявления atomic_doors.lm2). Где используются вне почты:
- thread.lm2 и turn.lm2: счётчик `fields\alive` (штамп) и флаг `fields\running` (turn.lm2:175–191; thread.lm2 poll_children).
- exchange.lm2:1215 (`Memory\flag_value\store(fields\running 0)`) и 1446 (`Memory\flag\load(down\running)` и `down\success`).
- child.lm2:196 `Memory\flag\acquire(fields\handoff_ready)` — ожидание передачи, без сна.
- callback.lm2, executor.lm2, executor_mail.lm2, interpreter_debug.lm2, interpreter_post.lm2, orphan.lm2, process_deadline.lm2, running_work.lm2, settle.lm2, stub.lm2, sys.lm2 — читают или пишут `Memory\flag`/`Memory\counter` (grep по имени функции; построчно не разбирал каждый).
- Имя `enter` в других местах не является замком почты: `Arena\pages_chunk\enter` (arena.lm2:443, 486, 490) и `GraphPut\put_object\enter` (graph_put.lm2:104, 348, 379, 410) — тела не читал, замком не считаю без проверки.

Почтовые файлы (для справки, не входили в список): post.lm2 — монитор ящика `box_to_int\enter` (186–213): атомарный флаг `fields\monitor_held` через `Memory\flag_value_to_int\exchange` (≈201), владелец `fields\monitor_owner` через `Memory\counter`, вложенность `fields\monitor_depth`; при 64 неудачных попытках — `Platform\ms\milliseconds(0U)` (207–210); `leave` (215–236) освобождает флаг `Memory\flag_value\release(fields\monitor_held 0)`.

## 5. Форма `synchronized` в L2

Формы `synchronized` в ядре нет: grep по kernel/*.lm2 даёт 8 совпадений, все — слово «synchronous» в комментариях (например, callback.lm2:2, 118, 187). Поиск по книгам: слова `synchronized` в html/LMX_semantics.ru.md и html/LMX_grammar.ru.md нет. Замки берутся не формой языка, а вызовами C (platform.lm2:969–1092) и монитором ящика через атомарные флаги (post.lm2:186–236).

## Чего не сделано
- Не прочитаны целиком thread.lm2, turn.lm2, exchange.lm2, executor.lm2, child.lm2 — даны только места из grep.
- Тела `Arena\pages_chunk\enter` и `GraphPut\put_object\enter` не проверены.
- Книги не проверялись на эти понятия, кроме `synchronized`.
