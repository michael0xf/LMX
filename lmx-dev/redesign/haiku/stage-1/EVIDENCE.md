# Свидетельства этапа 1: конструктор арены, порядок описаний, носители

Задание: [COVERAGE](COVERAGE.md) и решения Опуса по H32, пункты 3 и 4. Проверки добавлены в
[physical.lm2](../../../kernel-draft/tests/physical.lm2) и [memory.lm2](../../../kernel-draft/tests/memory.lm2);
правило ворот 7 — в [rules.lm2](../../../../gate/rules.lm2) с образцом и тестом (раздел 2); коммит и хэш для WSL — в
сообщении Опусу.

**Ревизия.** Каталог пересобран на `8c89d2fc8` (прогон `20261207-210315-8dac2713509f`: 53 файла, фаза `static`, без
диагностик). Все запросы каталога и текстовый поиск этого раздела — к этой ревизии. Ядро (`kernel/`) и тесты не менялись
после `e71355f8f`, кроме `tests/arrays.lm2` (правка Соннета по пунктам 7 и 9; вызовов конструктора и открывателей в ней нет).

**Методы.** Текстовый поиск `grep -rn -F` по `lmx-dev/kernel-draft`; статические проверки — `check_file`, фаза `static`,
замыкание python-bootstrap; нативный прогон — [check_kernel_draft.py](../../../bootstrap/check_kernel_draft.py) на Windows
(`--target-os win --data-model llp64 --cc gcc --no-sanitizers`, gcc 13.1 MinGW); ворота — `tests.test_gate` на Windows.
Испытания на вариантах — одна замена по точному якорю в рабочем файле, один прогон драйвера, побайтное восстановление
из копии (проверено `cmp`); вариант ставится только при свободной блокировке машины.

**Состояние каталога.** Именованный запрос `query_catalogue` (`references`) и SQL по таблице `ref` возвращают пусто: служба
помечает 59 файлов как stale. Причина — производитель каталога `5764f3ad…` (сборка `20261207-210315-…`) не совпадает с
текущим хэшем загрузчика `b294584…`: загрузчик менялся после пересборки. Поэтому файл каталога
`build2/lmx_dev/catalogue/catalogue.sqlite` читается напрямую, только на чтение (`sqlite3`, `mode=ro`): `node` 147003,
`decl` 5131, `ref` 20495, `file` 59. Проверка: sha256 строк `file` против git-блобов `8c89d2fc8` — 57 из 57 строк,
которые есть в `8c89d2fc8`, совпали; 2 строки (`kernel/gate.lm2`, `tests/gate.lm2`) в `8c89d2fc8` нет — старые строки вне
замыкания. Запросы разделов 1 и 2 — SELECT к этому файлу. Служба вернёт те же строки, когда каталог пересоберут на
текущем загрузчике (решение Опуса).

## 1. Пути к конструктору арены (пункт 4)

Конструктор — `Arena\chunk_size\create` ([arena.lm2:8](../../../kernel-draft/kernel/arena.lm2)), декларация `5050`. Норма:
одна логическая арена принадлежит Message ([CORE.md, контракт 9](../../../../docs/spec/CORE.md#base-contracts)).
Критерий: конструктор достигается через открыватель Message; вызывающий модуль на критерий не влияет.

Запросы к каталогу (`8c89d2fc8`):

```
SELECT id, node, name FROM ref WHERE name = 'Arena\chunk_size\create'
SELECT id, node, name FROM ref WHERE name = 'Message\canonical_chunk_size\open'
SELECT id, node, name FROM ref WHERE name = 'Message\chunk_size\open'
SELECT file, line FROM node WHERE id = ?          -- место ссылки
SELECT parent FROM node WHERE id = ?              -- подъём от ссылки к методу
SELECT id, node, name FROM decl WHERE role = 'method'   -- метод по узлу
SELECT id, path FROM file                         -- путь по номеру файла
```

Результат: ссылок на конструктор 14 — 2 производственных (оба внутри открывателей Message) и 12 проверочных;
`Message\chunk_size\open` — 8 (1 производственный и 7 проверочных); `Message\canonical_chunk_size\open` — 55 (11 производственных
и 44 проверочных). Охватывающий метод ссылки — ближайший предок узла с ролью `method`. Текстовый поиск `grep` даёт тот же
состав (проверено отдельно).

Производственные вызовы конструктора и открыватели, через которые каждый доходит до него (14 строк):

| Охватывающий метод (каталог) | Место | Открыватель Message, через который идёт |
| --- | --- | --- |
| `Message\chunk_size\open` | [message.lm2:6](../../../kernel-draft/kernel/message.lm2) | сам открыватель: вызывает конструктор напрямую |
| `Message\canonical_chunk_size\open` | [message.lm2:27](../../../kernel-draft/kernel/message.lm2) | сам открыватель: вызывает конструктор напрямую |
| `Executor\chunk_size_turn_limit_close_limit\open` | [executor.lm2:58](../../../kernel-draft/kernel/executor.lm2) | `Message\chunk_size\open` |
| `Child\source_arena_child_arena_graph_eternal_roots_limit\create` | [child.lm2:15](../../../kernel-draft/kernel/child.lm2) | `Message\canonical_chunk_size\open` |
| `Collection\arena_canonical\scratch` | [collection.lm2:316](../../../kernel-draft/kernel/collection.lm2) | `Message\canonical_chunk_size\open` |
| `Executor\chunk_size_turn_limit_close_limit\open` | [executor.lm2:61](../../../kernel-draft/kernel/executor.lm2) | `Message\canonical_chunk_size\open` |
| `Executor\chunk_size_turn_limit_close_limit\open` | [executor.lm2:62](../../../kernel-draft/kernel/executor.lm2) | `Message\canonical_chunk_size\open` |
| `ExecutorMail\item_argc_argv\post` | [executor_mail.lm2:102](../../../kernel-draft/kernel/executor_mail.lm2) | `Message\canonical_chunk_size\open` |
| `ExecutorMail\item_code_output_output_count_error_error_count\send` | [executor_mail.lm2:155](../../../kernel-draft/kernel/executor_mail.lm2) | `Message\canonical_chunk_size\open` |
| `GraphTransfer\source_destination_graph_eternal_roots\copy` | [graph_transfer.lm2:411](../../../kernel-draft/kernel/graph_transfer.lm2) | `Message\canonical_chunk_size\open` |
| `Post\arena_box_to_int\open` | [post.lm2:68](../../../kernel-draft/kernel/post.lm2) | `Message\canonical_chunk_size\open` |
| `Reparent\home_moved_view_proposed_external_prepare\context\perform` | [reparent.lm2:424](../../../kernel-draft/kernel/reparent.lm2) | `Message\canonical_chunk_size\open` |
| `Reparent\home_moved_view_proposed_external_prepare\run` | [reparent.lm2:446](../../../kernel-draft/kernel/reparent.lm2) | `Message\canonical_chunk_size\open` |
| `Retention\arena_branch\arena_to_ref_KernelArena\open` | [retention.lm2:270](../../../kernel-draft/kernel/retention.lm2) | `Message\canonical_chunk_size\open` |

Владение проверяет `MemoryCheck\run` для обоих открывателей:

- [memory.lm2:7–16](../../../kernel-draft/tests/memory.lm2) — `Message\chunk_size\open`: корень арены указывает на Message
  с полями (`fields(canonical_owner)` не пусто), иначе код 5; граф проверяется кодом 6;
- [memory.lm2:27–31](../../../kernel-draft/tests/memory.lm2) — `Message\canonical_chunk_size\open` (новая проверка):
  владелец корня арены совпадает с Message, которое выдала `Message\arena_graph\plain`, и поля этого Message найдены,
  иначе код 7.

Прямые вызовы конструктора в тестах (12) — фикстуры, вне пункта: контракт 9 относится к производственным путям ядра.
Места: `arrays.lm2:4`, `base.lm2:6`, `graph_tables.lm2:4, 9`, `names.lm2:5, 45, 68`, `physical.lm2:156` (value_records),
`physical.lm2:222` (группа `order`), `physical.lm2:281` (`run`), `running.lm2:150, 347`. Решение Опуса — записать их в
COVERAGE как фикстуры.

**Итог пункта 4:** нет арены без владельца-Message; процесс-глобальной арены нет (раздел 2). Опора: все производственные
пути идут через два открывателя Message, и оба проверены на владельца.

## 2. Процесс-глобальная арена (пункт 4)

- **Правило ворот 7 (автоматическая проверка).** [rules.lm2](../../../../gate/rules.lm2), строки 26–28 (вызов) и 74–116
  (`root_arena`): корневое объявление, базовый тип которого — `KernelArena`, с любыми префиксами (`KernelArena: x`,
  `@KernelArena: x`, `@@KernelArena: x`, `[]@KernelArena: x`, `[N]KernelArena: x`), даёт находку `gate row 7: a root-level
  declaration of KernelArena (a process-global arena)`. Собственный заголовок структуры `KernelArena:` без имени на той же
  строке после двоеточия не отказывается. Образцы: [row7_root_arena.lm2](../../../../gate/samples/refused/row7_root_arena.lm2)
  (строка 6 — отказ, строка 4 внутри группы — нет) и [row7_root_arena_forms.lm2](../../../../gate/samples/refused/row7_root_arena_forms.lm2)
  (строки 2–4 — отказ, строка 5 — собственный заголовок, нет). Тест — [test_gate.py](../../../bootstrap/tests/test_gate.py),
  строки 33 (`ROOT_ARENA`) и 48–49 (записи образцов).
- **Прогон ворот на Windows (короткий, сборка `gcc`):** `python -B -m unittest -v tests.test_gate` из `lmx-dev/bootstrap`:
  6 из 6 OK за 5.3 с. Это точное сравнение находок по всем образцам `refused` (строка за строкой), `accepted` и
  `test_src_and_the_kernel_draft_pass` (ноль находок для `src` и черновика). WSL-прогон — в ближайшей приёмке (Опус).
- **Текст** (`8c89d2fc8`): `grep -rn -E "^[^ #].*KernelArena"` по `kernel/` и `tests/` — 0 строк; по `src` — 0 строк.
- **Каталог** (`8c89d2fc8`): `SELECT count(*) FROM decl WHERE type LIKE '%KernelArena%' AND scope IS NULL` — 0; объявлений
  внутри области — 475 (типы `@c:KernelArena` 472, `@@c:KernelArena` 3). Внутри области — параметры групп (кадр вызова),
  не глобальные переменные.
- Испытание M5 на копии черновика (объявление в первой колонке) находит строку `kernel/arena.lm2:354` — тот же шаблон,
  что у правила 7. Правило 7 проверено на образце ворот; в самом черновике такого объявления нет.

## 3. Порядок первичных описаний (пункт 3)

Норма — [CORE.md, base-bring-up](../../../../docs/spec/CORE.md#base-bring-up), шаги 2 и 5 и заключение раздела. Цитаты в
комментарии к `PhysicalCheck\order\check` ([physical.lm2:212–274](../../../kernel-draft/tests/physical.lm2)) дословны
([CORE.md:163, 170, 172](../../../../docs/spec/CORE.md#base-bring-up)):

> «The primary descriptions are placed at stable addresses before any other record: those that describe a type
> description itself, the Lmx header and the records of the service tables. Their set is fixed and is listed in the
> component.»

> «Only then the first ordinary record is issued.»

> «At no moment is there a numeric registry of types, a second writer of a leaf or a separate world of C metadata.»

Коды возврата `order` и что каждый сравнивает (строки [physical.lm2](../../../kernel-draft/tests/physical.lm2)):

| Код | Строка | Что сравнивается |
| --- | --- | --- |
| 90 | 224 | арена создаётся |
| 91 | 227 | типы стартуют на новой арене |
| 92 | 236 | первая обычная запись создаётся |
| 95 | 239 | TypeRef первой обычной записи равен адресу описания целых: `Records\value\type_of(ordinary) != int_type` |
| 93 | 245 | каждое из 13 первичных описаний существует и валидно в арене |
| 94 | 248 | полезная часть каждого первичного описания (`storage + sizeof(KernelTypeFields)`) кончается не позже TypeRef первой обычной записи |
| 96 | 256 | запись при росте арены не отказывает |
| 97 | 260 | арена действительно выросла: `arena\last != former` |
| 98 | 267 | указатель каждого первичного описания после роста тот же, что до роста |
| 99 | 270 | каждое описание после роста по-прежнему типа `meta` |

Существующие проверки, на которые опирается порядок: [physical.lm2:36–40](../../../kernel-draft/tests/physical.lm2)
(описания связаны с корнем и принадлежат арене), [:55](../../../kernel-draft/tests/physical.lm2) (таблица описаний не
меняется при создании записей), [:98](../../../kernel-draft/tests/physical.lm2) (значение целых лежит ровно за TypeRef,
тип читается из него).

Испытания — раздел 5, нативный прогон — раздел 6.

## 4. «Нет числового реестра» — строка свидетельства (пункт 3)

- Тип записи — адрес описания. Код 95 сравнивает TypeRef первой обычной записи с описанием целых. Существующие проверки
  сравнивают TypeRef записи с адресом описания ([physical.lm2:91, 98, 108](../../../kernel-draft/tests/physical.lm2)) и
  адреса описаний между собой ([:70, 72](../../../kernel-draft/tests/physical.lm2)).
- Список запретов [BANNED.txt](../../../gate/BANNED.txt) держит носители числовых кодовых таблиц аудита. Записи (строка в
  файле): `lmx_ids` (15), `l2_ids` (17), `LMX_ID_*` (19), `LmxSourceName` (21), `LmxActivationBinding` (23), `LmxOp` (25),
  `LMX_WALK_OP_*` (27), `VoidArray` (29), `LmxCodeLink` (31), `lmx_code_*` (33), `reset_gen` (35), `code_uses` (37),
  `fncall` (39). Источник — аудит наследия в [kernel-implementation.en.md](../../../../docs/spec/kernel-implementation.en.md),
  раздел 9, строки аудита 1, 2, 3, 4, 6, 8, 10.
- Ворота отказывают эти носители: образец [row5_carriers.lm2](../../../gate/samples/refused/row5_carriers.lm2), строки 4–8;
  ожидание по нему — [test_gate.py:43](../../../bootstrap/tests/test_gate.py); нулевой результат на черновике —
  `test_src_and_the_kernel_draft_pass` ([test_gate.py:97–100](../../../bootstrap/tests/test_gate.py)).
- Записанные прогоны ворот — на WSL, это записи Опуса: gate-тесты 6/6 и PASS 14/14 на `e608c4629` (коммит `615e343e6`);
  полный набор загрузчика 332/332 на `ebe182531` (коммит `4a279f825`). С `e608c4629` не менялись ни ворота, ни их тест;
  ядро черновика менялось только в `VERIFICATION.md`. Короткий прогон на Windows — раздел 2 (6 из 6 OK).

## 5. Испытания на сломанных вариантах

Каждый вариант — одна замена по точному якорю (якорь встречается ровно один раз), один нативный прогон драйвера на
Windows, побайтное восстановление из копии. Ожидаемый код — код возврата программы случая (`physical` или `memory`).

| Вариант | Что меняется | Ожидаемый код | Получено | Прогон |
| --- | --- | --- | --- | --- |
| M1 (`physical`) | после обычной записи: `primary[12] := Types\arena_item\pointer(arena int_type)` — описание лежит выше TypeRef | 94 | 94; журнал `physical order: FAIL 94` | `verification-20261207-230230-3a480680d54f` |
| M2 (`physical`) | после роста: `grown\meta := grown\size` — корень меняет первичное описание | 98 | 98 | `verification-20261207-230843-d3c3135c978f` |
| M3 (`physical`) | TypeRef первой обычной записи сравнивается с `meta` вместо описания целых | 95 | 95 | `verification-20261207-231438-e54a5576364d` |
| M4 (`memory`) | в [message.lm2:129](../../../kernel-draft/kernel/message.lm2) удалено `\roots\owner := item` (ядро) | 7 | **5** — расхождение, см. ниже | `verification-20261207-232818-cc233ea3c31a` |
| M6 (`memory`) | в `memory.lm2` после строки 29 владелец корня второй арены заменён на `scratch_owner` (тест) | 7 | 7 | `verification-20261207-234412-8cd6bfb6869a` |
| M5 (текст) | в копии черновика добавлено `@KernelArena:` в первой колонке | ненулевой grep | `kernel/arena.lm2:354` найдено | текст, раздел 2 |

**Расхождение M4.** Правило: контракт 9 — арена принадлежит Message; новая проверка (`memory.lm2:27–31`, код 7) должна
ловить владельца, отличного от Message из `Message\arena_graph\plain`. Для M4 ожидалось 7, получено 5. Причина:
удалённая строка 129 находится в `arena_graph_view_description_count`, который вызывает `arena_graph\plain`
([message.lm2:65](../../../kernel-draft/kernel/message.lm2)). Этим же путём получает владельца и первая арена:
`Message\chunk_size\open` вызывает `arena_graph\plain` в [message.lm2:16](../../../kernel-draft/kernel/message.lm2). Поэтому
пропавший владелец первой арены ловит первая проверка ([memory.lm2:13–14](../../../kernel-draft/tests/memory.lm2), код 5)
раньше новой. Вывод: M4 показывает, что удаление присваивания владельца в ядре ловится; новую проверку он не изолирует.

**Новая проверка (M6).** Вариант меняет владельца только второй арены: после строки 29 `memory.lm2` владелец корня
второй арены заменён на `scratch_owner` — Message другой арены. Первая арена не затронута, её проверка проходит. Новая
проверка ([memory.lm2:31](../../../kernel-draft/tests/memory.lm2)) — единственное место тестов, которое читает владельца
второй арены; ядро читает то же поле в [message.lm2:96](../../../kernel-draft/kernel/message.lm2) как защиту от
повторной инициализации. Вариант дал код 7: проверка не пустая.

**Прогоны без вердикта** (отчёты не принимаются):

- `verification-20261207-224134-f196c7121d0b` — базовый, компиляция упала: `cannot find -lasan` (санитайзеры); прогон
  повторён с `--no-sanitizers`.
- `verification-20261207-232027-bd162366eeeb` — M4, трансляция не получила блокировку (`pid 19556`).
- `verification-20261207-232149-defdc5edb286` — M4, случай `memory` не получил блокировку (`pid 12788`).
- `verification-20261207-233555-f414d4974886` — M6 в первом виде (`\arena_roots\owner := \arena_roots\meta`): трансляция
  отклонила вариант, `cannot supply lmx to @void` (`memory.lm2:30:28`).
- `verification-20261207-234223-02e6339f0d18` — M6 во втором виде (`(cast: (@@) \arena_roots\meta)`): трансляция прошла,
  компиляция C упала, `cannot convert to a pointer type` (значение `meta` разыменовано в C).

## 6. Нативные прогоны на Windows

- **Базовый прогон** `check_kernel_draft.py --case physical --case memory --target-os win --data-model llp64 --cc gcc
  --no-sanitizers` на HEAD `877693f72` с рабочими правками: результат `passed`, `physical` — PASSED, `memory` — PASSED,
  компиляция с кодом 0, трансляция `passed`, `stale: false`. Отчёт `verification-20261207-225619-913fe20a5c2c`.
- **Сниженный охват.** Санитайзеры (ASan, UBSan) выключены: установка MinGW gcc 13.1 не содержит `libasan` и `libubsan`.
  Утечки не проверялись. Санитайзеры и утечки проверяет WSL-прогон (Опус).
- **Предупреждение компилятора, не ошибка.** `cast to pointer from integer of different size` в функции старой группы
  `value_records` (код этой группы не менялся).
- **Ворота на Windows** (`tests.test_gate`, сборка gate через `bootstrap.py` и gcc): 6 из 6 OK, 5.3 с; образцы `row1`–`row7`
  проверяются строка за строкой (раздел 2).
- **Статические проверки на `c4d452db4`** (после обновления загрузчика): `physical` — passed, `20261207-205126-f5e066280af1`;
  `memory` — passed, `20261207-205645-f47696835b06`; обе без диагностик, `stale: false`.
- **Статические проверки до обновления загрузчика** (до `c4d452db4`): `physical` — passed, `20261207-192217-da1c7a36ae5f`;
  `memory` — passed, `20261207-192256-714f460065a8`.
- **Синтаксис до правки.** `physical` прошёл фазу `syntax` на версии с пустой строкой перед закрывающей чертой группы
  (`20261207-190526-3f122c9ea2e7`). Пустая строка удалена: в загрузчике пустая строка сбрасывает стек уровней, и статическая
  проверка отклонила строку 276 (`20261207-191044-0d37acc31d83`). Проверки на исправленной версии — выше.
- **Без вердикта (статика):** `20261207-185917-df76dc3a096e` (физический тест менялся во время прогона);
  `20261207-192143-3d7192f47c90` (`arrays.lm2` менялся во время прогона, инцидент `20261207-192211-546c9485730f`).

## 7. Ограничения

- Порядок проверяется по адресам. В одном куске отвод памяти растёт, поэтому адрес записи соответствует порядку записи.
  Проверка опирается на это свойство; его уже проверяет `value_records` ([physical.lm2:80–108](../../../kernel-draft/tests/physical.lm2)),
  новая проверка его не доказывает.
- Устойчивость проверяется через указатели корня до и после роста. Если бы описание переехало без обновления корня,
  проверка этого не увидела бы: старая копия остаётся валидной. Ограничение записано здесь, в проверке не исправлено.
- M1–M3 и M6 меняют тест; M4 меняет ядро. Они показывают, что проверки ловят нарушение. Ядро такое нарушение
  не допускает — это не доказано этими вариантами.
- Правило 7 ловит корневые объявления с базовым типом `KernelArena` и любыми префиксами из списка. Объявление, вложенное
  в корневую структуру-пространство (например, `Ns:` и с отступом `@KernelArena: x`), оно не ловит: это работа этапа 2
  (ворота на результате P0). Процесс-глобальную арену под другим базовым типом оно тоже не ловит; текстовый поиск и `decl`
  с `scope IS NULL` дают ноль, но это проверка имени и корня, не смысла.
- Фикстуры тестов (12 прямых вызовов конструктора) — вне пункта, см. раздел 1.
- Санитайзеры и утечки на Windows не проверены (раздел 6); это проверка WSL.
- Общий рабочий каталог: замыкание `check_file` и нативного драйвера включает весь черновик. Чужая правка файла во время
  прогона срывает вердикт. Варианты стоят в дереве только во время своего прогона и только при свободной блокировке.
  Вариант M4 стоял в дереве во время двух прогонов без вердикта; процессы, которые брали блокировку в эти окна, не
  проверены на чтение файла: `pid 19556` — тесты из рабочей копии `LMX_wt_sonnet_p7`, `pid 12788` — не установлен.
- Каталог: служба не отдаёт строки (производитель не совпадает с загрузчиком); разделы 1 и 2 — SELECT к файлу каталога
  в режиме только чтение, сверено по sha256 с `8c89d2fc8`. Повтор через службу — после пересборки каталога.
- WSL-прогон этого отчёта не делался; хэш отправлен Опусу для WSL.
