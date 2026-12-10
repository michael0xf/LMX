# Фаза P2: носитель callback для `sys\c\callback` (записка до кода)

**Статус.** Черновик Haiku, 9 декабря 2026, версия 2: ответы Опуса на Q1–Q7 записаны в раздел 6; факты 4 и 5 исправлены; ссылка README бутстрапа исправлена. LMX-сторона (запись `CallbackFields` и методы create, enter, outcome, release) — раздел 7. Печать ресивера пока не начата.

Пути `kernel/…` и `tests/…` — относительно `lmx-dev/kernel-draft/`. Пути `runtime.py`, `compiler.py`, `README.md` — относительно `lmx-dev/bootstrap/`.

Основа: [P2-C-BODIES](P2-C-BODIES.md) раздел 7s (callback — открытый пункт фазы C); [P2-C-NOTE](P2-C-NOTE.md) (приёмники `fnptr`, `struct`); [README бутстрапа](../../lmx-dev/bootstrap/README.md) 299–338 и 399; спецификация: [CORE](../../docs/spec/CORE.md) §7 (строки 671–699), [CORE_FUNCTIONS](../../docs/spec/CORE_FUNCTIONS.md) строка 32, [L2 spec](../../docs/spec/L2_spec_en.md) строки 515, 578, 1171, [C_ABI_TYPES](../../docs/spec/C_ABI_TYPES_2026-11-29.md) §4 и §6, [kernel-implementation](../../docs/spec/kernel-implementation.en.md) §6.3 и §7, [L2_L3](../../docs/spec/L2_L3_CODING_INSTRUCTION.md) 301–312, [redesign](../astra/redesign.md) 254–266.

Сейчас `sys\c\callback` отвергается правилом `native_callback` (`kernel/l1_emit_expr.lm2:88–89, 855–856`).

## 1. Контракт носителя по бутстрапу

Бутстрап задаёт контракт в README и в рантайме. Таблица: что требуется, где это сказано, что уже использует ядро. Строки 5, 6 и 9 уточнены решениями раздела 6.

| # | Требование | Где сказано | Ядро сейчас |
|---|---|---|---|
| 1 | Форма `sys\c\callback(ref arg)`: типизированная ссылка на метод и один явный аргумент; сигнатура — один native pointer вход и результат `int` или pointer | README 301–302; `compiler.py` 1190–1207 | `thread.lm2:560`, `running_work.lm2:85`, `process_deadline.lm2:28`: во всех трёх вход `payload`, результат `int` |
| 2 | Носитель `@c.LmxCallback`: свой контекст вызова, вход метода, найденный при создании, аргумент; родитель и активные DATA не захватываются | README 303–305; `runtime.py` 582–592 | `RunningWorkFields` и `ProcessDeadlineFields` держат `@: callback` без типа (`layout.lm2:527, 533`) |
| 3 | Вход из C: `c.lmx_callback_posix` (POSIX), `c.lmx_callback_win32` (Win32, `DWORD WINAPI (LPVOID)`) | README 307; `runtime.py` 638–644, 652–656 | `platform.lm2:152` (`CreateThread`), `:219` (`pthread_create`) |
| 4 | Синхронный вход на текущем OS-thread: `c.lmx_callback_call`, статус `int`; TLS OS-thread сохраняется; LMX-код сохраняет и восстанавливает текущий Thread | README 315–317, 321–322; `runtime.py` 646–649 | `thread.lm2:568`; сохранение и восстановление `594–596` |
| 5 | Повторный вход: бутстрап начинает контекст заново с состояния создания (`runtime.py` 629–631). **Продукт — без отката (Q3).** Результат прошлого входа читается до следующего входа | README 318–320 (исправлено, раздел 6); `runtime.py` 628–631 | отката на ходе нет; `thread.lm2:591–593` перезаписывает поля |
| 6 | Вложенный вход в тот же носитель идёт в том же контексте и ничего не освобождает | README 320; `runtime.py` 629–633 | в продукте не выражено (без отката `depth` не нужен, раздел 6, Q3) |
| 7 | Освобождение: носитель и его арена | README 309–311; `runtime.py` 667–671 | `arena.lm2:174–177`, `platform.lm2:107–113` |
| 8 | Join, порядок освобождения и срок жизни payload — код LMX, не носитель | README 311–313 | `running_work.lm2:40–47`, `process_deadline.lm2:57–62` |
| 9 | Канонические таблицы после старта только читаются; новый TYPE или строка во время исполнения — отказ «вне набора» | README 331–338; `runtime.py` 97–101 | в LMX не описано; таблица преобразований наследуется дочерним актором (`L2 spec` 578) — раздел 6, Q4 |
| 10 | Владелец исходного графа живёт дольше всех носителей | README 335, 399 | `arena.lm2:171–177`: пакет освобождается раньше контекста арены |
| 11 | Счётчики: выделения под контексты активаций, рост, обходы | README 326–329; `runtime.py` 33–43, 619 | `memory.lm2:113–125` (вызовы `c.lmx_*`) |

## 2. Что уже описано в модулях ядра

**Контекст активации Thread** (`thread.lm2`, `layout.lm2`).
- `Enter :: @Thread\payload` (`thread.lm2:4`): вход — метод `run` (573–577), полезная нагрузка — `KernelContext`.
- `open_context` (552–563): `KernelContext` выделяется в куче (555); в него пишутся `item` и `packet := sys\c\callback(target context)` (560); контекст привязан к арене (`arena\context`, 561). Один носитель на Thread, как в README 321.
- `enter` (567–568): `c.lmx_callback_call(activation\packet)` на каждом ходе.
- `KernelContext` (`layout.lm2:368–377`): `packet`, `item`, `whole`, `entry`, `ticks`, `now`, `graph`, `row`, `table`. Отдельного контекста вызова (`LmContext` бутстрапа) нет.
- Ход `item_entry_now\turn` (589–597) пишет `whole`, `entry`, `now` (591–593): поля перезаписываются, арена не откатывается.

**Работа на отдельном OS-thread** (`running_work.lm2`).
- `Bridge :: @RunningWork\payload` (3); `prepare` (84–90): `@Bridge: bridge @payload\begin`, `sys\c\callback(bridge item)` (85), носитель в `\fields\callback` (90).
- `launch` (17–28): `Platform\carrier_callback\start` (24).
- `payload:begin` (103–112): полезная нагрузка — элемент `RunningWork`, созданный в арене вызывающего (`create_shape`, 68); `entry(\fields\argument)` (109); статус (110) и `finished` (111).
- `join` (29–48): `Platform\carrier\join` (40), затем `callback_release` (43).

**Наблюдатель срока** (`process_deadline.lm2`).
- `Entry :: @ProcessDeadline\payload` (4); `arm` (27–37): `@Entry: entry @payload\watch`, `sys\c\callback(entry item)` (28), старт (34), освобождение при отказе (37).
- `disarm` (57–60): join (57), освобождение (59). `expire` (72–74) — `Platform\text\abort`, аварийный выход, а не код возврата.

**Носитель OS-thread** (`platform.lm2`).
- Windows: `carrier_callback` (146–155): `@c.LmxCallback` (148), `c.CreateThread(... c.lmx_callback_win32 callback ...)` (152); `join` (156–168).
- POSIX: `carrier_callback` (213–220): `@c.LmxCallback` (215), `c.pthread_create(handle c.NULL c.lmx_callback_posix callback)` (219); `join` (221–227).
- `callback_release` (107–113): `c.lmx_callback_release` (111).

**Арена и её откат** (`arena.lm2`, `layout.lm2`, `collection.lm2`).
- `release_attached` (171–177): `c.lmx_callback_release(arena\context\packet)` (175), затем `Memory\address\free(arena\context)` (176). Имя `release_context` в комментарии `thread.lm2:546` исправлено на `release_attached` (раздел 6, факт 5).
- `KernelArena` (`layout.lm2:335–349`): `context` (344), `mark`, `mark_used`, `mark_owned` (346–348), `eternal_first`, `eternal_last` (338–339), `root` (342).
- `mark` (`arena.lm2:194–198`) запоминает последний чанк и его `used` и `owned`. `rewind` (199–209) восстанавливает их и обнуляет последующие чанки; чанки остаются. Условие из комментария (200–201): арена, которой владелец пользуется один, и корневые таблицы не менялись с метки. Используют `collection.lm2:349, 357`. Для носителя продукта эта пара не нужна (раздел 6, Q3).
- `thread.lm2` не вызывает ни `mark`, ни `rewind`: единственное слово `mark` в файле (513) — переменная счётчика.

**Текущий Thread** (`thread_tls.lm2`, `thread.lm2`).
- `tls: @: lmx_thread_current 0` и `sys\c\tls:` (`thread_tls.lm2:1–3`): явный ноль, как в README 340.
- `current` и `make_current` (`thread.lm2:29–36`) работают через `c.lmx_thread_current`. Драйвер выставляет Thread (428) и снимает (436); вокруг входа LMX-код сохраняет и восстанавливает указатель (594–596).
- Вызова `make_current` на OS-thread `RunningWork` и `ProcessDeadline` нет (проверено по всем исходникам черновика): там текущий Thread равен нулю.

**Счётчики** (`memory.lm2`).
- `statistics` (116–125) вызывает `c.lmx_allocations()`, `c.lmx_growth()`, `c.lmx_searches()`, `c.lmx_name_rows()`. Комментарий (113–115) перечисляет, что считается: куча под контексты активаций, рост арены сбора, обходы, строки таблиц имён.
- Функции определены в бутстрапе (`runtime.py` 33–43), `lm_allocation_count` растёт при создании носителя (619). В LMX их описания нет.

**Почтовый транспорт ядра** (для раздела 6, Q7): `post.lm2` — `Post` с `inbox`, `outbox`, `staged` (`lane`, строки 10–13) и операциями `Accept`, `Take`, `Count`, `Close` (14–22); `thread_mail.lm2` — `ThreadMail` (приём элемента); `deliver.lm2` — `Deliver` с `send` (13–17).

## 3. Чего нет в LMX (состояние после ответов Опуса)

1. **Запись носителя.** Была нужна. Теперь она есть в LMX: `CallbackFields` (`kernel/layout.lm2`, раздел 7). Поля: `entry`, `argument`, `status` (ссылки `@@` и `@int`, как в `RunningWorkFields`). Поля `mark`, `depth`, `entered`, `invoke` и `context` не нужны: откат отсутствует (Q3), трамплин не нужен для LMX-входа (раздел 4), контекст вызова — арена Thread (Q4).
2. **Трамплин на сигнатуру.** Бутстрап строит его в `compiler.py` 655–669. В LMX вход вызывает типизированная ссылка напрямую (`enter`, раздел 7). Ресиверу остаются адрес входа и C-обёртки потока (раздел 4).
3. **Создание, вход и освобождение.** Были не описаны. Теперь LMX-методы (раздел 7).
4. **Набор откатываемого.** Не нужен: отката нет (Q3).
5. **Откат на ходе Thread.** Решено: нет (Q3).
6. **Контекст вызова, fork.** Решено: fork — шаг создания Thread с собственной ареной (Q4). Операции создания Thread в черновике нет; её надо назвать и реализовать отдельным шагом.
7. **Ошибки.** Решено: исход объявлен, сбой LMX — в поле статуса, аварийный выход — `Platform\text\abort` (Q2).
8. **Код возврата потока.** Решено: поля после join, одинаково на обеих платформах (Q6).
9. **Канонические таблицы «только чтение».** Открыто в LMX: правило «вне набора» не описано. Таблица преобразований переиспользуется или копируется при создании Thread (Q4).
10. **Совместное изменяемое состояние.** Решено по существу (Q7, передача владения через почту). Черновик `RunningWork` переписывается на `post`/`receive`; этот шаг блокирован созданием Thread (раздел 7).
11. **Счётчики.** Решено по существу: состояние арены LMX, без глобалов (Q5). Реализация не начата.
12. **Имя `release_context`.** Исправлено (раздел 6, факт 5).

## 4. Что печатает ресивер `sys\c\callback` (эскиз; представление ссылки на метод в C открыто)

Ресивер получает четыре факта:
- **F1.** Типизированная ссылка на метод и его C-имя по разделу 7n (`c_name_of`, `kernel/l1_emit_fn.lm2:264`), например `l_RunningWork_payload_begin_<hash>` для `RunningWork\payload\begin`.
- **F2.** Сигнатура: один вход `@` и результат `int` или pointer (ограничение `compiler.py:1202`).
- **F3.** Запись `CallbackFields` (раздел 7). Её C-struct печатает слой раскладки, рукописного C нет.
- **F4.** Выражение полезной нагрузки (указатель).

Ресивер печатает то, без чего C не обойтись: C-обёртки потока (с сигнатурой C) и форму `sys\c\callback` (адрес входа с полезной нагрузкой). Всё остальное — обычные методы LMX, которые печатает тот же L1-печатник.

Эскиз. Имена с `<hash>` — заглушки; настоящий хеш считает `c_name_of`. Представление типизированной ссылки в C решается при печати формы.

```c
/* 1. Тело входа в потоке, печатается из os:-фактов. Вызывает LMX-метод enter; результат читается по полю status после join (Q6). */
static void *lmx_callback_posix(void *argument)
{
    l_Callback_packet_enter_<hash>(argument);
    return NULL;
}
#ifdef _WIN32
static DWORD WINAPI lmx_callback_win32(LPVOID argument)
{
    l_Callback_packet_enter_<hash>(argument);
    return 0;
}
#endif

/* 2. Форма sys\c\callback(ref payload): адрес входа и полезная нагрузка; создание — LMX-метод maker\make в арене Thread.
   Представление арены и ссылки на метод в C решается при печати формы. */
static void *make_RunningWork_payload_begin(void *arena, void *payload)
{
    return l_Callback_maker_make_<hash>(arena, l_RunningWork_payload_begin_<hash>, payload);
}
```

Остальное печатает L1 как обычный код: `Callback\maker\make(arena entry argument)` (элемент арены, ссылки на вход и полезную нагрузку, статус), `Callback\packet\enter` (вызов входа, исход в `status`), `Callback\packet\read` (чтение `status`), `Callback\packet\release` (сброс ссылок; запись уходит с ареной по сборке). Откат не печатается: его нет (Q3).

Таблица входов бутстрапа (`LmShape`, `lm_entry_table`: `compiler.py` 639–648, `runtime.py` 188–205) не нужна. Сигнатура известна при печати, адрес берётся напрямую. Это соответствует `kernel-implementation.en.md` §7 (строки 1183–1185): вызов в C с необходимыми скрытыми аргументами, без таблиц вызовов и без универсального трамплина. Мосты сохраняют семантику §6.3 (строки 1186–1188).

## 5. Ответы на три вопроса Опуса

- **Что ядро уже описывает для носителя.** Контекст: `KernelContext` в арене Thread (`layout.lm2:368–377`). Вход: `Enter`, `Bridge`, `Entry` (раздел 2). Полезная нагрузка: `KernelContext` и элемент арены вызывающего. Результат: `status` и `finished` в `RunningWork`. Освобождение: после join (`running_work.lm2:40–47`, `process_deadline.lm2:57–62`) и при уничтожении арены (`arena.lm2:174–177`). Метки отката на ходе нет (`thread.lm2`), записи носителя нет, операции fork нет.
- **Чего не хватает в LMX.** Раздел 3: запись носителя (теперь есть), создание, вход, освобождение (теперь есть), создание Thread как fork (нет), канонические таблицы (открыто), счётчики (открыто).
- **Что печатает ресивер из фактов.** Раздел 4: C-обёртки потока и форма `sys\c\callback`. Запись печатает слой раскладки. Создание, вход, исход и освобождение — LMX-код.

## 6. Решения Опуса (9 декабря) и их основания

- **Q1. Текущий Thread — да.** Каждый Thread задаёт свой текущий при входе. Носитель, который исполняет LMX-код, — Thread и задаёт его. Чистый C-носитель без LMX текущего не имеет и держит ноль (`thread_tls.lm2:2`). Ядро уже так делает драйвером (`thread.lm2:428, 436`; сохранение и восстановление `594–596`). Для `RunningWork` и `ProcessDeadline` на OS-thread текущий Thread пока ноль; это меняется вместе с переписыванием на почту (Q7).

- **Q2. Ошибки — да.** Результат — объявленный исход. Сбой уровня LMX пишется в поле статуса: `enter` кладёт исход в `status`. Аварийный выход — только `Platform\text\abort` (образец: `process_deadline.lm2:73`).

- **Q3. Откат — нет, вариант (б).** CORE §7 (`CORE.md` 679–681): «One executor runs a turn for a Message identity. Successful finalization publishes prepared mail and child reservations; failure discards unpublished work without rolling back earlier explicit graph changes.» CORE §7 (`CORE.md` 694–695): «Collection follows the live graph, Message/Thread state, mail targets, and the single children collection. Its ownership unit is an arena chunk.» Значит, у носителя нет метки и отката (`mark`, `depth`, `entered` не нужны), а занятую память возвращает сборка по чанкам арены. README бутстрапа (318–320) исправлен: он описывает бутстрап, а не норму продукта; бутстрап-рантайм (`runtime.py` 629–631) ещё откатывает — это расхождение временного бутстрапа.

- **Q4. Контекст вызова — вариант (б); fork — это шаг создания Thread.** Каждый носитель, исполняющий LMX-код, — Thread со своей ареной. Он читает удержанные ветви `independent: immutable` родителя; они неизменяемы и без блокировки. `CORE.md` 181–183: «`independent: immutable` obeys the general owner rule: a borrowed branch keeps its physical address and original arena, and the owner retains every created occurrence until its arena is destroyed.» CORE §7 (`CORE.md` 696): «Retained `independent: immutable` branches stay in their owner's arena.» Таблица преобразований наследуется дочерним актором (`L2 spec` 578: «A child actor inherits that table»); решение автора о её копировании при создании Thread передано Опусом. Fork, таким образом, не отдельная операция, а шаг создания Thread. Операции создания Thread с ареной в черновике нет: её надо назвать и реализовать отдельным шагом.

- **Q5. Счётчики — состояние арены LMX.** Без глобалов процесса и без блокировок. Блокировки — только доставка почты: `L2 spec` 1171: «The mail monitor is one concrete reentrant use without `wait`/`notify`; pure L3 has no raw locks.» Реализация не начата (раздел 7).

- **Q6. Код возврата потока — поля после join, одинаково на обеих платформах.** Join — синхронизация. C-обёртки потока возвращают ноль; результат — поле `status`, которое читают после join (`platform.lm2:156–168, 221–227`; `running_work.lm2:40–41`).

- **Q7. Полезная нагрузка — передача владения через почту, вариант (а).** CORE §7 (`CORE.md` 689–692): «`post`, `send`, and `receive` share one transport. An inbox item carries its target and donor arena together. Taking it attaches the donor under the existing ownership contract; refusal preserves the pair.» `L2 spec` 515: «An `inbox` element is the inseparable pair `[target, source_arena]`: the producer does not mutate the recipient arena; its owner attaches the donor before releasing the target.» `CORE_FUNCTIONS.md` 32 запрещает общие изменяемые ссылки между аренами. Значит, `RunningWork` в черновике — дефект: изменяемая запись арены вызывающего читается и пишется на другом OS-thread (`running_work.lm2:84–85, 104–111`). Переписывание: вызывающий кладёт элемент `[носитель, арена элемента]` в почту; носитель-Thread принимает его и прикрепляет арену по контракту владения; результат возвращается сообщением. Это требует, чтобы носитель был Thread с почтой (Q1, Q4), то есть шага создания Thread. Переписывание откладывается до этого шага; до него `RunningWork` и `ProcessDeadline` в печать не переносятся.

- **Факт 5. `release_context`.** Имя встречалось только в комментарии `thread.lm2:546`. Привязка комментарии не читает: `binding.lm2:1056–1059` исключает `comment` из полей выражения, а в бутстрап-графе комментарии хранятся отдельно (`graph.py` 154–155, 200–203). Отказ B1 поэтому не сработал не из-за недостижимого пути и не из-за двери: проверять там было нечего. Имя исправлено на `release_attached` (`arena.lm2:171`).

- **Факт 4. `RunningWork` — дефект черновика.** Исправлено как требование: переписать на `post`/`receive` (Q7), не раньше шага создания Thread.

## 7. Что сделано и что дальше

- **Сделано в этом шаге.** Ответы Q1–Q7 записаны с цитатами (раздел 6). README бутстрапа (318–320) исправлен по §7. Имя в комментарии `thread.lm2:546` исправлено на `release_attached`.
- **LMX-сторона (сделано).** Запись `CallbackFields` в `kernel/layout.lm2`; модуль `kernel/callback.lm2` с `Callback\maker\make(arena entry argument)`, `Callback\packet\enter`, `Callback\packet\read`, `Callback\packet\release`; проверка `tests/callback.lm2` (`CallbackCheck\check\run`): синхронная — создание в арене, вход, чтение исхода, освобождение. Windows, llp64: перевод, MinGW и запуск — 0; `RunningCheck` и `ThreadCheck` тоже проходят. Одиночные `@:`-поля и имя поля `call` дали ошибки перевода, поэтому поля — `@@` и `@int`, как в `RunningWorkFields`; метод назван `read`. Комментарий `thread.lm2:546` исправлен на `release_attached`. По указанию Опуса дальше: шаг 2 — создание дочернего Thread с ареной и почтой (с проверкой того, что уже есть в `thread.lm2`), шаг 3 — `RunningWork` на почту, шаг 4 — печатный трамплин.
- **Не сделано и почему.** Переписывание `RunningWork` и `ProcessDeadline` на почту (Q7) — блокируется созданием Thread с ареной (Q4) и правилом «носитель = Thread» (Q1). Создание Thread — отдельный шаг.
- **Блокеры печати ресивера.** Создание Thread (до переписывания); миграция вызовов `c.lmx_callback_*` на LMX-методы — после печати C-обёрток; представление ссылки на метод в C — при печати формы.
- **Проверка сервиса.** По шести затронутым случаям сервис вернул «недоступно»: «Pipeline busy … holder is running; holder pid 17460» (общая блокировка машины). Это не провал перевода. Отчёт: `build2/kernel-draft/verification-20261209-221945-d32beb5d2b30/report.json`. Прямые прогоны `bootstrap.py` на Windows проходят.
- **Шаг 2 (создание дочернего Thread).** `tests/child.lm2` (`ChildCheck\run`): ребёнок на канонической арене родителя и ребёнок на другой канонической арене дают одинаковые ответы таблицы преобразований для тех же написаний; почта ребёнка своя (сообщение донора, принятое во входящие ребёнка, не доходит до входящих родителя). Прямой прогон на Windows: код 0. Найденный дефект: `Types\arena_spelled_description\get` в дочерней арене возвращал 0; теперь он разрешается через канонический корень байтовым путём (`arena_bytes_description`, `types.lm2`), случай добавлен в `ChildCheck`.
- **Открыто.** «cross-canonical child = transfer with description remapping, not implemented»: дочерняя арена на другой канонической арене требует переноса графа с переотображением описаний TypeRef (CORE §6, «полный используемый граф»). В драфте этого нет; отказ `graph_transfer.lm2:87` (и `reparent.lm2:45`) оставлен намеренно.
- **Шаг 3 (`RunningWork` на почту): решения Опуса.** (i) Работа оборачивается в сообщение: граф сообщения в донорской арене — сама запись работы. Запись `LmxMsg` закрыта `{running, success, handoff_ready, graph}` (CORE §7), `RunningWork` ею не становится. (ii) Получатель — дочерний поток того потока, который запускает работу (родитель поддерживает прямых детей, «A parent settles direct children»; дочерний поток создаётся шагом 2). (iii) Нативный дескриптор `Platform\ref` сохраняется в этом шаге: несущий поток остаётся потоком ОС, дескриптор меняется только при печати трамплина ресивера (шаг 4).
- **Кейсы шага 3 (план).** Работа, отправленная дочернему потоку, исполняется при приёме; до приёма `running` = 0; пустой приём ничего не возвращает; входящие родителя не затронуты. Затронутые случаи: `running`, `deadline_expiry`, `thread`, `executor_mail`.
- **Состояние на конец сессии (10 декабря).** Шаг 3 (`RunningWork` на почту): кода нет. Прочитан путь `launch` (`running_work.lm2`, строки 17–28); не проверено, принимает ли `arena_graph_view_description_count\create` (`message.lm2`, 62–65) запись работы, которую нужно обернуть в граф сообщения. Пункты поручения Опуса в очереди после шага 3: (1) символы рантайма `lmx_allocations`, `lmx_growth`, `lmx_searches`, `lmx_name_rows`, `lmx_callback_release` становятся методами ядра: счётчики — состояние LMX на арену (Q5), освобождение — на стороне LMX `Callback`; (2) H1–H6 из P5-LOWERING §7 от Sonnet. Файлы `kernel/types.lm2` и `bootstrap/check_kernel_draft.py` изменены коммитами Sonnet (`00c621da0`, `cd4dee308`) после `d0e0c3df6`.
- **Счётчики на текущем Thread (`c3d667b9f`, принято Опусом).** Четыре счётчика (`allocations`, `growth`, `searches`, `name_rows`) — четыре `@@`-слота `ThreadFields`, каждый ссылка на запись `size_t`; создаются одной процедурой создания слотов Thread (`message.lm2`), которую проходят все создатели, а проверка полноты гарантирует ненулевые слоты. Инкремент идёт на текущий Thread; чтение — `Thread\count\value`.
- **Инвариант R0.** Пока работает код ядра, некоторый Thread текущий: во время хода — сам Thread (`within`); пока планировщик работает для субъекта (шаг `item_ticks_now.step`, его сборка и учёт хода) — субъект, конец хода текущий не сбрасывает; цикл исполнителя (`executor.lm2`, `item_entry.run`) держит R0 текущим на время цикла; проверка, которая сама запускает код ядра, создаёт свой R0 и держит его текущим на весь прогон (`RunningCheck\run`). Пустой указатель остаётся только у чистых C-носителей, которые кода ядра не выполняют.
- **Диагностика.** `lmx_unattributed` (TLS на поток ОС, `thread_tls.lm2`) растёт на каждый инкремент, сделанный при пустом текущем Thread. Создание самого первого R0 выполняется до того, как какой-либо Thread текущий (это бутстрап процесса), поэтому проверка сравнивает диагностику с её значением в момент, когда R0 стал текущим: она не должна вырасти до конца прогона.
- **Состояние после `c3d667b9f`.** Проверки `names`, `running`, `thread`, `ownership`, `running_message` проходят (нативный код 0, прямой запуск). Следующий шаг — `RunningWork` на почту, пункт (ii): получатель — дочерний Thread запускающего Thread, через транспорт почты.
- **Шаг 3 (ii), `RunningWork` на почту (сделано в рабочем дереве).** `arena_entry_argument.start` (`kernel/running_work.lm2`): запись работы создаётся в донорской арене канонической ветки и оборачивается в сообщение (решение (i)); запускающий Thread создаёт дочерний Thread (`Child` из шага 2) с собственной ареной; запускающий кладёт сообщение во входящие ребёнка (`ThreadMail.arena_item_target_donor_queue.accept`), ребёнок принимает его в своём контексте (`make_current(child)`, `take`) и только тогда запускает работу `launch` (решение (ii)). Нативный дескриптор `Platform\ref` сохраняется (решение (iii)). Проверки: `running`, `thread`, `executor_mail` — нативный код 0; `deadline_expiry` — 3, это ожидаемый код Windows (`check_kernel_draft.py`, `"win": 3`). Освобождение сделано в шаге 3 (см. следующий пункт): утечки арен при старте больше нет.
- **Освобождение арен и счётчик `arenas` (сделано в рабочем дереве).** Пятый счётчик `Thread` — `arenas`. Арена запоминает Thread-создателя (`KernelArena.creator`, ставится при создании из текущего Thread; если Thread не текущий, поле остаётся 0 и ничего не считается). Освобождение уменьшает счётчик именно этого Thread, кто бы ни был текущим (`Thread\count\adjust\run`). `start` возвращает дескриптор запускающего Thread (`RunningWorkFields` в его арене: `finished`, `status`, `child`, `payload`); полезная нагрузка остаётся в донорской записи. `join` ждёт носитель, копирует исход по значению в дескриптор, затем урегулирует ребёнка: `ThreadMail\arena_item\close` закрывает ящик и отдаёт его приватную арену, потом `Ownership\arena\release` освобождает арену ребёнка. Это та же пара, что `parent.discard` выполняет для каждой строки резерва; ребёнок в эти строки не записан, поэтому пара вызывается напрямую. Урок по групповым методам: вызов метода той же группы с аргументами перепривязывает групповые параметры (`arena`), поэтому арену запускающего держим в локальной переменной до вызова `prepare`.
- **Проверка цикла.** Цикл «старт — присоединение» ×3 в `running` (`tests/running.lm2`) возвращает `arenas` к значению до цикла. Отдельный случай `running_loop` не зарегистрирован: переводчик отказал в его переводе (`lmx-dev/bootstrap/flow.py:1154`, «typed method reference has no translated compatible target» на `kernel/calls.lm2:54`). `signature_targets` ищет совместимые цели только среди уже сформированных методов (`program.formed`). Предполагаемая причина: порядок формирования; не проверено. Сообщено Опусу.
- **Проверки (Windows, по одному случаю, `check_kernel_draft.py`).** `running`, `deadline_expiry`, `thread`, `executor_mail`, `running_message`, `child`, `callback`, `names`, `ownership` — все PASSED. Ранний прогон с «Pipeline busy» (занятый общий конвейер) не считается результатом и повторён.
