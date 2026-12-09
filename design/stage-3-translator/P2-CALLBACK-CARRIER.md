# Фаза P2: носитель callback для `sys\c\callback` (записка до кода)

**Статус.** Черновик Haiku, 9 декабря 2026, по запросу Опуса после коммита `8848cb5af`. Записка отвечает на три вопроса: что ядро уже описывает для носителя (контекст, вход, полезная нагрузка, откат), чего в LMX нет, и что ресивер `sys\c\callback` печатает из фактов. Кода нет. Решения, которые принимает Опус, перечислены в разделе 6 как вопросы.

Пути `kernel/…` и `tests/…` — относительно `lmx-dev/kernel-draft/`. Пути `runtime.py`, `compiler.py`, `README.md` — относительно `lmx-dev/bootstrap/`.

Основа: [P2-C-BODIES](P2-C-BODIES.md) раздел 7s (callback — открытый пункт фазы C); [P2-C-NOTE](P2-C-NOTE.md) (приёмники `fnptr`, `struct`); [README бутстрапа](../../lmx-dev/bootstrap/README.md) 299–338 и 399; спецификация: [C_ABI_TYPES](../../docs/spec/C_ABI_TYPES_2026-11-29.md) §4 и §6, [kernel-implementation](../../docs/spec/kernel-implementation.en.md) §6.3 и §7, [CORE_FUNCTIONS](../../docs/spec/CORE_FUNCTIONS.md) строка 32, [L2_L3](../../docs/spec/L2_L3_CODING_INSTRUCTION.md) 301–312, [redesign](../astra/redesign.md) 254–266.

Сейчас `sys\c\callback` отвергается правилом `native_callback` (`kernel/l1_emit_expr.lm2:88–89, 855–856`).

## 1. Контракт носителя по бутстрапу

Бутстрап задаёт контракт в README и в рантайме. Таблица: что требуется, где это сказано, что уже использует ядро.

| # | Требование | Где сказано | Ядро сейчас |
|---|---|---|---|
| 1 | Форма `sys\c\callback(ref arg)`: типизированная ссылка на метод и один явный аргумент; сигнатура — один native pointer вход и результат `int` или pointer | README 301–302; `compiler.py` 1190–1207 | `thread.lm2:560`, `running_work.lm2:85`, `process_deadline.lm2:28`: во всех трёх вход `payload`, результат `int` |
| 2 | Носитель `@c.LmxCallback`: свой контекст вызова, вход метода, найденный при создании, аргумент; родитель и активные DATA не захватываются | README 303–305; `runtime.py` 582–592 | `RunningWorkFields` и `ProcessDeadlineFields` держат `@: callback` без типа (`layout.lm2:527, 533`) |
| 3 | Вход из C: `c.lmx_callback_posix` (POSIX), `c.lmx_callback_win32` (Win32, `DWORD WINAPI (LPVOID)`) | README 307; `runtime.py` 638–644, 652–656 | `platform.lm2:152` (`CreateThread`), `:219` (`pthread_create`) |
| 4 | Синхронный вход на текущем OS-thread: `c.lmx_callback_call`, статус `int`; TLS OS-thread сохраняется; LMX-код сохраняет и восстанавливает текущий Thread | README 315–317, 321–322; `runtime.py` 646–649 | `thread.lm2:568`; сохранение и восстановление `594–596` |
| 5 | Повторный вход начинается с состояния создания; результат прошлого входа читается до следующего | README 318–320; `runtime.py` 628–631 | `thread.lm2:591–593` перезаписывает поля; отката арены на ходе нет (раздел 3, пункт 5) |
| 6 | Вложенный вход в тот же носитель идёт в том же контексте и ничего не освобождает | README 320; `runtime.py` 629–633 (`depth`) | не выражено |
| 7 | Освобождение: носитель и его арена | README 309–311; `runtime.py` 667–671 | `arena.lm2:174–177`, `platform.lm2:107–113` |
| 8 | Join, порядок освобождения и срок жизни payload — код LMX, не носитель | README 311–313 | `running_work.lm2:40–47`, `process_deadline.lm2:57–62` |
| 9 | Канонические таблицы после старта только читаются; новый TYPE или строка во время исполнения — отказ «вне набора» | README 331–338; `runtime.py` 97–101 | в LMX не описано |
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
- `release_attached` (171–177): `c.lmx_callback_release(arena\context\packet)` (175), затем `Memory\address\free(arena\context)` (176). Комментарий `thread.lm2:546` называет `Arena\arena\release_context`; такой операции нет, есть `release_attached`.
- `KernelArena` (`layout.lm2:335–349`): `context` (344), `mark`, `mark_used`, `mark_owned` (346–348), `eternal_first`, `eternal_last` (338–339), `root` (342).
- `mark` (`arena.lm2:194–198`) запоминает последний чанк и его `used` и `owned`. `rewind` (199–209) восстанавливает их и обнуляет последующие чанки; чанки остаются. Условие из комментария (200–201): арена, которой владелец пользуется один, и корневые таблицы не менялись с метки. Используют `collection.lm2:349, 357`.
- `thread.lm2` не вызывает ни `mark`, ни `rewind`: единственное слово `mark` в файле (513) — переменная счётчика.

**Текущий Thread** (`thread_tls.lm2`, `thread.lm2`).
- `tls: @: lmx_thread_current 0` и `sys\c\tls:` (`thread_tls.lm2:1–3`): явный ноль, как в README 340.
- `current` и `make_current` (`thread.lm2:29–36`) работают через `c.lmx_thread_current`. Драйвер выставляет Thread (428) и снимает (436); вокруг входа LMX-код сохраняет и восстанавливает указатель (594–596).
- Вызова `make_current` на OS-thread `RunningWork` и `ProcessDeadline` нет (проверено по всем исходникам черновика): там текущий Thread равен нулю.

**Счётчики** (`memory.lm2`).
- `statistics` (116–125) вызывает `c.lmx_allocations()`, `c.lmx_growth()`, `c.lmx_searches()`, `c.lmx_name_rows()`. Комментарий (113–115) перечисляет, что считается: куча под контексты активаций, рост арены сбора, обходы, строки таблиц имён.
- Функции определены в бутстрапе (`runtime.py` 33–43), `lm_allocation_count` растёт при создании носителя (619). В LMX их описания нет.

## 3. Чего нет в LMX

1. **Запись носителя.** Нет `layout:` записи `LmxCallback`. Ядро использует имя `@c.LmxCallback` (`platform.lm2:148, 215`), а поле `callback` безтиповое (`layout.lm2:527, 533`). Запись должна назвать поля: контекст пакета, `call`, `argument`, `result`, `status`, `invoke`, метку арены, `depth`, `entered`. Записи раскладки уже потребляет `sys\c\layout` (L2_L3 301–306).
2. **Трамплин на сигнатуру.** Есть только в бутстрапе (`compiler.py` 655–669). В LMX его печатает ресивер по сигнатуре (раздел 4).
3. **Создание и вход.** `lm_callback_create` (`runtime.py` 616–626) и `lm_callback_run` (628–636) в LMX не описаны. Ресиверу не нужно печатать их как C: это обычная логика, которую выражает LMX-код (раздел 4).
4. **Набор откатываемого.** Бутстрап откатывает чанк и `used`, резервы с их счётчиком, имена, комментарии и `cells` (`runtime.py` 594–613). Ядро откатывает чанк, `used` и `owned` (`arena.lm2:199–209`). Нужно решить, какие из этих таблиц существуют в продукте. Имена, комментарии и резервы — таблицы бутстрапа; `cells` — кадры DATA. Для каждой нужна формулировка в LMX или доказательство, что её нет.
5. **Откат на ходе Thread.** README 318–321 описывает повторный вход как «заново с состояния создания». Ядро на ходе не откатывает арену (в `thread.lm2` нет `mark` и `rewind`), поля перезаписываются, значит арена Thread растёт между ходами. Это расхождение с README, его надо решить (Q3).
6. **Контекст вызова.** `lm_context_fork` (`runtime.py` 540–563) создаёт дочерний контекст: он читает запечатанные таблицы родителя и выделяет в своих чанках. В ядре черновика операции `fork` нет (поиск по `kernel/*.lm2` пуст).
7. **Ошибки.** `lm_fail` завершает процесс с кодом 70 (`runtime.py` 90–93). C_ABI §6 требует явного пути перевода ошибки в C API для callback. В LMX такого пути нет (Q2).
8. **Код возврата потока.** POSIX-обёртка возвращает `result` (указатель; для `int` это `NULL`: `runtime.py` 638–644), Win32-обёртка возвращает `status` (652–656). README 307–310 устанавливает контракт иначе: поля пакета читаются после join. Ядро код возврата не читает (`running_work.lm2:40–41`). Правило нужно записать одинаково для обеих платформ (Q6).
9. **Канонические таблицы «только чтение».** README 331–338 и `runtime.py` 97–101: после старта таблицы только читаются, новая запись во время исполнения отвергается. В LMX такого правила нет.
10. **Совместное изменяемое состояние.** Полезная нагрузка `RunningWork` — изменяемая запись в арене вызывающего, которую носитель читает и пишет на своём OS-thread (`running_work.lm2:84–85, 104–111`). `CORE_FUNCTIONS.md` строка 32 говорит, что изменяемое состояние не становится общей ссылкой между аренами. Передача владения здесь не описана (Q7).
11. **Счётчики.** `memory.lm2:116–125` вызывает функции бутстрапа. Их описание должно быть в LMX (Q5).
12. **Имя несуществующей операции.** `thread.lm2:546` называет `Arena\arena\release_context` (см. раздел 2).

## 4. Что печатает ресивер `sys\c\callback` (эскиз, не реализовано)

Ресивер получает четыре факта:
- **F1.** Типизированная ссылка на метод и его C-имя по разделу 7n (`c_name_of`, `kernel/l1_emit_fn.lm2:264`), например `l_RunningWork_payload_begin_<hash>` для `RunningWork\payload\begin`.
- **F2.** Сигнатура: один вход `@` и результат `int` или pointer (ограничение `compiler.py:1202`).
- **F3.** Запись `LmxCallback` (раздел 3, пункт 1).
- **F4.** Выражение полезной нагрузки (указатель).

Ресивер печатает только то, без чего C не обойтись: запись (`struct`), трамплин, форму создания и обёртки потока. Остальная логика — обычные методы LMX, которые печатает тот же L1-печатник.

Эскиз для `RunningWork\payload\begin`. Имена с `<hash>` — заглушки; настоящий хеш считает `c_name_of`.

```c
/* 1. Запись LmxCallback, печатается из записи раскладки (F3) */
typedef struct LmxCallback LmxCallback;
struct LmxCallback {
    void *context;                  /* контекст пакета: решение Q4 */
    const void *call;               /* адрес входа: l_RunningWork_payload_begin_<hash> */
    void *argument;                 /* полезная нагрузка */
    void *result;                   /* результат-указатель: в ядре не используется */
    int status;                     /* результат int */
    void (*invoke)(LmxCallback *);  /* трамплин этой сигнатуры */
    KernelChunk *mark_chunk;        /* метка арены: чанк, used, owned (layout.lm2:346-348) */
    size_t mark_used;
    size_t mark_owned;
    int depth;
    int entered;
};

/* 2. Трамплин, печатается из сигнатуры (F2) */
static void invoke_RunningWork_payload_begin(LmxCallback *packet)
{
    packet->status = l_RunningWork_payload_begin_<hash>(packet->argument);
}

/* 3. Форма sys\c\callback: адреса входа и трамплина и полезная нагрузка (F1, F4) */
static LmxCallback *make_RunningWork_payload_begin(void *payload)
{
    return l_Callback_make_<hash>(l_RunningWork_payload_begin_<hash>, invoke_RunningWork_payload_begin, payload);
}
```

Остальное печатает L1 как обычный код:
- `Callback\make`: выделение записи, контекст пакета, метка арены, запись `call`, `argument`, `invoke`. Делает то, что `lm_callback_create` делает в `runtime.py`.
- `Callback\run`: `if (!depth && entered) rewind(mark)`; `entered = 1`; `depth++`; `invoke`; `depth--`. Откат — вызов `Arena\arena\rewind` (`arena.lm2:199–209`).
- `call`, `status`, `result`, `release`: тонкие методы над `run` и полями записи.
- Обёртки потока `lmx_callback_posix(void *)` и `lmx_callback_win32(LPVOID)` нужны в C-сигнатуре: ядро вызывает их по имени (`platform.lm2:152, 219`). Они печатаются из фактов `os:`; каждая вызывает `run` и возвращает то, что решено в Q6.

Таблица входов бутстрапа (`LmShape`, `lm_entry_table`: `compiler.py` 639–648, `runtime.py` 188–205) не нужна. Сигнатура известна при печати, адрес берётся напрямую. Это соответствует `kernel-implementation.en.md` §7 (строки 1183–1185): вызов в C с необходимыми скрытыми аргументами, без таблиц вызовов и без универсального трамплина. Мосты при этом сохраняют семантику §6.3 (строки 1186–1188).

## 5. Ответы на три вопроса Опуса

- **Что ядро уже описывает для носителя.** Контекст: `KernelContext` в арене Thread (`layout.lm2:368–377`). Вход: `Enter`, `Bridge`, `Entry` (раздел 2). Полезная нагрузка: `KernelContext` и элемент арены вызывающего. Результат: `status` и `finished` в `RunningWork`. Освобождение: после join (`running_work.lm2:40–47`, `process_deadline.lm2:57–62`) и при уничтожении арены (`arena.lm2:174–177`). Метки отката на ходе нет (`thread.lm2`), записи носителя нет, операции fork нет.
- **Чего не хватает в LMX.** Раздел 3, пункты 1–12.
- **Что печатает ресивер из фактов.** Раздел 4. Запись, трамплин, форма создания и обёртки потока — печатает ресивер. Создание, вход, откат и освобождение — обычный LMX-код.

## 6. Вопросы Опусу (решений нет)

- **Q1. Текущий Thread.** README 321–322: LMX-код сохраняет и восстанавливает указатель Thread вокруг входа; ядро так и делает (`thread.lm2:594–596`). Предложение: оставить как есть. Для OS-thread `RunningWork` и `ProcessDeadline` записать, что текущий Thread там ноль (`thread_tls.lm2:2`), или задать его в методе полезной нагрузки.
- **Q2. Ошибки.** Нужен путь перевода ошибки в C API (C_ABI §6). Предложение: результат — только объявленный исход; сбой на уровне LMX пишется в поле статуса; аварийный выход — только `Platform\text\abort`, как в `process_deadline.lm2:73`.
- **Q3. Откат на ходе.** (а) Откат на каждом ходе: у Thread появляется метка и откат, а правило корней из `arena.lm2:200–201` выполняется только при неизменных корнях хода. (б) Без отката: арена растёт, README 318–320 не норма продукта и текст надо менять. Предложение: (а), с отдельным контекстом хода (Q4).
- **Q4. Контекст вызова.** (а) Арена Thread без fork: откат ломает долгоживущее состояние Thread. (б) Отдельная арена на носитель, которая читает запечатанные таблицы родителя; нужна операция fork, её в LMX нет (`runtime.py` 540–563; README 331–333). Предложение: (б). Запечатанную часть может давать цепочка `eternal` (`layout.lm2:326–327, 338–339`), если её смысл подходит; решение за Опусом.
- **Q5. Счётчики.** Должны ли `allocations`, `growth`, `searches`, `name_rows` стать состоянием LMX (потоко-локальным), а не функциями бутстрапа?
- **Q6. Код возврата потока.** Предложение: результат — поля пакета после join (README 307–310), код возврата потока не используется; записать одинаково для POSIX и Win32.
- **Q7. Полезная нагрузка между аренами.** `RunningWork` передаёт изменяемую запись арены вызывающего носителю; флаг `finished` и join дают синхронизацию. `CORE_FUNCTIONS.md` строка 32 запрещает общие изменяемые ссылки между аренами. Варианты: (а) передача владения (запись переходит в арену носителя, назад возвращается результат); (б) копия входа и результата; (в) исключение, записанное в норме. Решение за Опусом; до него `RunningWork` и `ProcessDeadline` в печать не переносятся.

## 7. Что дальше

Кода нет. Блокирующие для кода: Q1–Q4 и Q7. Q5 и Q6 нужны до печати обёрток. Остальные пункты фазы P2 (B1–B3 и A5) ждут узлов P4, как сказано в сообщении Опуса.
