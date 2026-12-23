# Каталог ожиданий в ядре kernel-3 (`lmx-dev/kernel-3/kernel/*.lm2`)

Запрос Opus, часть 1 из двух (далее SCRIPTS-CATALOGUE.md). Только чтение; ничего не менял и не запускал. Метод указан по цепочке заголовков (`< метод < тип`), как её печатает `grep` по отступам. Где вызывающего не удалось проследить, написано «не прослежено».

## Слова автора (16 декабря, `LMX_blog/2026-12-16-mail-only-synchronization.md`, дословно)

Текст записи — ответы автора в чате Opus; сохраняю без правок. Про ожидание прямо говорит первая фраза; остальные задают, как устроена синхронизация (почта и Message).

> продолжайте, сообщи когда найдёте причину замедления, и фиксите такое сразу. **Запомни что никаких локов кроме как в почте нигде в ядре нет.**

> Не используйте Си-многопоточность, то есть сразу пишите в Message которая надстройка над выбранными Си реаизациями

> Даже если кажется что это замедляет -- надо разбираться почему (я не верю, тут нет задач совместного доступа в массивы и тп)

> то есть своместное чтение из массивов есть, а записи нет, больше никаких изъянов у Message нет

> Все накладные расходы почты легко окупаются тем что вся уместная асинхронность касается довольно громоздких структур котороые сами по себе акторы

Вступление самой записи (не слова автора): «Почта — единственная синхронизация: замков вне почты нет, Си-многопоточности в коде ядра нет, совместно только чтение». Внесено в `docs/spec/CORE.md#mail-only-synchronization`, раздел 7.

**Что это значит для каталога.** Замки есть только у почты: `Post` box monitor (`post.lm2:187–199`). Ожидание через флаги, таймеры и опросы — это не замок, а опрос состояния Thread, и его надо учитывать отдельно. Ниже три рода ожиданий: (A) опрос с паузой 1 мс или `yield`; (B) отметка «ждёт» с сроком у расписания; (C) одноразовая проверка, которая только отказывает и не ждёт.

## Части A: опросы (цикл, который ждёт)

| № | файл:строка | метод (цепочка) | что ждёт | что кроме этого заканчивает ожидание | кто вызывает |
|---|---|---|---|---|---|
| A1 | `executor.lm2:222–236` | Executor › item_entry › run | работу R0: каждый шаг `item_entry_ticks_now\step`, пауза `Platform\ms\milliseconds(1U)` (`:234`) | `root_end` running = 0 или success = 1, шаг вернул `status\done` (`:228`); ошибка (`:229–231`) → `status\invalid`; **срока нет** | диспетчер Thread через связанную точку входа (`thread.lm2:828`, `Calls\entry_lexical\invoke`); точный вызывающий не прослежен |
| A2 | `interpreter.lm2:2863–2869` | Interpreter › checked › arena_tests_to_int | конец Thread-интерпретатора после запроса `Thread\item_now_deadline\request` (`:2863`); цикл `while: RunningLane\schedule\ended(schedule) = 0` с `ms(1)` (`:2867–2868`) | срок, поставленный запросом (`:2863`), делает дочерний Thread конченым; сам цикл **без своего срока** | `tool.lm2:736` (проверка сборки, `arena_recipe_sources_program_product`) |
| A3 | `parser_service.lm2:282–296` | ParserService › arena_asker_service_number › awaited | ответ парсера на письмо: цикл `while: reply = 0` берёт письма из курсора (`:285–291`), пауза `ms(1)` (`:296`) | владелец запроса не `running` (`:294`), или срок слота `(slot\limit)@` прошёл (`:294`); ответ найден → выход | `parser_service.lm2:267` (ParserService exchange, `arena_text_graph_count_kind`) и `interpreter.lm2:2903` (`asked`, проверки) |
| A4 | `running_lane.lm2:66–69` | RunningLane › payload › begin | окончание дочернего Thread: `while: running(owner) != 0 && Schedule\item_to_int\read(schedule) = state\waiting`; шаги `item_ticks_now\step(owner 1U …)` и `ms(1)` | владелец перестал `running` (тогда `relinquish`, `:72–76`); состояние расписания стало не `waiting` (срок прошёл или ended) | тело полосы, запущенной `RunningLane\arena_schedule\start` (`interpreter.lm2:2856`, `parser_service.lm2:59`) |
| A5 | `settle.lm2:52–78` | Settle › item_arena_deadline › one_level | дочерние Thread уровня: `live` ставится, пока остались живые дети; пауза `ms(1)` (`:77–78`) | детей не осталось (`Thread\item_to_size_t\count = 0`), или ребёнок просрочен по `stamp_now` (`:55–60`, `status\overdue`) | `executor.lm2:326` (`stages`, `item_deadline`, закрытие R0); `thread.lm2:742` |
| A6 | `process_deadline.lm2:82–97` | ProcessDeadline › watch | сигнал `fields\signaled` (флаг) от отмены: `while: Memory\flag\acquire(fields\signaled) = 0`, шаги по `min(remaining, 10)` мс (`:90–94`) | `disarm` ставит `signaled` = 1 (`process_deadline.lm2:57`; вызов `executor.lm2:396`) → вернуть 0; срок прошёл → `returned\expire()` → `Platform\text\abort` (`:70–75`, `:98`) — **программа прерывается** | `ProcessDeadline\arena_deadline\arm` (`executor.lm2:370`, закрытие исполнителя); ждёт не процесс, а отмечаемый OS-поток с обратным вызовом |
| A7 | `post.lm2:187–199` | Post › box_to_int › enter | замок ящика (box monitor), занятого другим Thread: `while: acquired = 0`; каждые 64 попытки `Platform\ms\milliseconds(0U)` = уступить процессор (`:196–199`) | флаг `monitor_held` получен (`:190–192`); **срока нет**; выход через `leave` (`post.lm2:214`) | все входы и выходы почты в `post.lm2` (вызовы `box_to_int\enter` в строках 83, 317, 368, 473, 495, 547, 577, 677, 680, 697); через них `thread_mail.lm2` и `executor_mail.lm2` |

**Строки с `Platform\ms\milliseconds` вне этих циклов:** `platform.lm2:284–298` (Windows) и `platform.lm2:466–482` (POSIX) — сами реализации: `ms = 0` → `Sleep(0)` / `sched_yield()`; иначе `Sleep(ms)` / `nanosleep`. Это не ожидания ядра, а примитивы, на которых стоят A1–A7.

## Часть B: отметки «ждёт» со сроком у расписания

Расписание (`schedule.lm2:56–76`): `item_now\wait` ставит `state waiting` и время начала; `item_now\tick` (`schedule.lm2:88–95`, см. `:57–60`) переводит в `overdue`, когда прошёл `limit`. Сама отметка не ждёт; ждут читающие её.

| № | файл:строка | метод | что делает | что её читает (кто ждёт) |
|---|---|---|---|---|
| B1 | `executor.lm2:117` | Executor › open | ставит «ждёт» Thread R0 при открытии | A4 (`running_lane.lm2:66`), `Schedule\item_to_int\read` |
| B2 | `executor.lm2:212` | Executor › renew | то же при продлении | то же |
| B3 | `interpreter.lm2:2856` | Interpreter › checked | ставит «ждёт» и запускает полосу интерпретатора (`RunningLane\arena_schedule\start`) | A2 |
| B4 | `parser_service.lm2:57` | ParserService › start | ставит «ждёт» при запуске службы, затем `start` (`:59`) | A4 |
| B5 | `orphan.lm2:96` | Orphan › adopt | ставит «ждёт» при усыновлении сироты | `Orphan\owner_now\maintain` (`orphan.lm2:160–182`, сроки и `reclaim`) |
| B6 | `thread.lm2:775, 798` | Thread › item_ticks_now › step, within | тикают отметку, если Thread без арены (`:773–776`) или по ходу | `Schedule\item_to_int\read` (A4, A5) |

## Часть C: одноразовые проверки (не ждут)

| № | файл:строка | что проверяет | поведение | кто вызывает |
|---|---|---|---|---|
| C1 | `callback.lm2:150–156` | `Callback › packet › done`: `Memory\flag\acquire(fields\thread_done)` | возвращает 0/1, не ждёт; отказ `1`, пока поток не отработал | `callback.lm2:163` (retire); `platform.lm2:254` |
| C2 | `child.lm2:188–202` | `parent_arena_child_arena_message › attachable`: флаг `handoff_ready` | `acquire = 0` → `status\invalid`, не ждёт | `settle.lm2:131` |
| C3 | `executor_mail.lm2:249–262` | `Executor › take` | `while: count(inbox) != 0` — слив ящика, не ожидание | вызывающий закрытия исполнителя (не прослежено) |
| C4 | `parser_service.lm2:67–73`, `interpreter.lm2:2930–2938` | `serve`: `while: 1` берёт письма, `break` на пустом | обслуживает всё в ящике и заканчивает ход; ждать письма не будет | ход службы (диспетчер); ожидание, если есть, — у диспетчера, не здесь |
| C5 | `manager.lm2:124–132` | Manager › step: `item_to_ref_lmx\take(manager)` → `status\empty` | не ждёт; пустая очередь отвечает `empty` | ход менеджера (не прослежено) |
| C6 | `thread.lm2:471–490`, `thread.lm2:697–736` | Thread › enter / leave | ворота: `status\stopped`, `status\invalid`, флаги `running`/`success`; без ожидания | `executor.lm2:81, 85`; `stub.lm2:209`; `thread.lm2:718, 736` |
| C7 | `clock.lm2:48–60` | `Clock › deadline_now_to_size_t › milliseconds` | только сравнение сроков | A5, A6, B5 |

## Что кончает ожидание, кроме главного условия (сводка)

- **Есть срок (limit / deadline):** A3 (слот), A5 (`overdue`), A6 (`expire` → прерывание программы), B1–B5 (через `overdue`).
- **Есть условие «владелец не running»:** A3, A4; у A2 конец дочернего Thread задан запросом с сроком.
- **Срока нет:** A1 (цикл R0 — до конца работы R0), A2 (сам цикл; срок только в запросе перед ним), A7 (замок почты — без срока, без проверки на «жив ли владелец»).

## Кто в ядре ждёт письма

В ядре нет цикла «ждать, пока придёт письмо». Письмо берут в ходе службы: `serve` (C4) и `awaited` (A3) отвечают на письма, которые уже лежат в ящике; A3 ждёт ответа на своё письмо, но опрашивает ящик курсором с паузой. Это вся почтовая часть ожидания.

## Оговорки

- Список строит `grep` по `Platform\ms\milliseconds`, `Schedule\item_now\wait`, `Memory\flag\acquire`, `while:` и `yield` в `kernel/*.lm2`. Ожидания, выраженные другими именами (например, через `c.`-вызов), могли выпасть; их в ядре не видел.
- Точные вызывающие A1, C3, C5 и B6 в этой странице не прослежены до конца; помечено выше.
- `Post` (A7) — единственный замок; подтверждает слова автора о замках только в почте.
