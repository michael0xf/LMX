# Транзакции и сохранение

Транзакции и сохранение — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L27482) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L23622) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24309) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-transactions"></a>
## Транзакции и сохранение

Транзакционные интерфейсы управляют фиксацией и откатом. Резервное копирование, snapshots, сериализация и WAL относятся к сохранению состояния базы и имеют собственные этапы начала, работы и завершения.

### Состояние транзакции и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `trans`, `arg1`, `arg2`, `arg3`, `mode` | Транзакция APR и режим её выполнения. В sqlite3_commit_hook/rollback_hook arg1 — соединение, arg2 — callback, arg3 — его пользовательское состояние. |

- [`db\sql\PQtransactionStatus`](../../docs/core_catalog/bindings/db.lm2#L25458)
- [`db\sql\dbd_transaction_end`](../../docs/core_catalog/bindings/db.lm2#L23966)
- [`db\sql\dbd_transaction_mode_get`](../../docs/core_catalog/bindings/db.lm2#L23993)
- [`db\sql\dbd_transaction_mode_set`](../../docs/core_catalog/bindings/db.lm2#L23666)
- [`db\sql\dbd_transaction_start`](../../docs/core_catalog/bindings/db.lm2#L23914)
- [`db\sql\commit_hook`](../../docs/core_catalog/bindings/db.lm2#L28773)
- [`db\sql\get_autocommit`](../../docs/core_catalog/bindings/db.lm2#L29742) — Проверить режим автоматической фиксации транзакций.
- [`db\sql\rollback_hook`](../../docs/core_catalog/bindings/db.lm2#L28778)

### Резервное копирование

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `pDest`, `zDestName`, `pSource`, `zSourceName`, `nPage` | Соединения и имена баз назначения/источника. p — объект backup, nPage — число страниц для одного шага; отрицательное значение просит перенести все оставшиеся страницы. |

- [`db\sql\backup_finish`](../../docs/core_catalog/bindings/db.lm2#L30300)
- [`db\sql\backup_init`](../../docs/core_catalog/bindings/db.lm2#L30350)
- [`db\sql\backup_pagecount`](../../docs/core_catalog/bindings/db.lm2#L30305)
- [`db\sql\backup_remaining`](../../docs/core_catalog/bindings/db.lm2#L30310)
- [`db\sql\backup_step`](../../docs/core_catalog/bindings/db.lm2#L28074)

### Snapshots и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `db`, `zSchema`, `zDb`, `ppSnapshot`, `pSnapshot`, `p1`, `p2`, `arg1` | Соединение и имя схемы, получаемый/открываемый snapshot либо два snapshots для сравнения. В sqlite3_snapshot_free arg1 — освобождаемый snapshot. |

- [`db\sql\snapshot_cmp`](../../docs/core_catalog/bindings/db.lm2#L30326) — Сравнить возраст двух снимков по их дескрипторам.
- [`db\sql\snapshot_free`](../../docs/core_catalog/bindings/db.lm2#L29827) — Удалить снимок.
- [`db\sql\snapshot_get`](../../docs/core_catalog/bindings/db.lm2#L30259) — Зафиксировать снимок базы данных.
- [`db\sql\snapshot_open`](../../docs/core_catalog/bindings/db.lm2#L30247) — Начать транзакцию чтения на ранее созданном снимке.
- [`db\sql\snapshot_recover`](../../docs/core_catalog/bindings/db.lm2#L30158) — Восстановить снимки из файла WAL.

### WAL и сохранение состояния

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `pSession`, `pIn`, `pOut`, `xOutput`, `xInput`, `pRebaser`, `xFilter`, `pCtx` | Итератор, сессия или changeset для переноса изменений. В потоковых вариантах xInput/xOutput читают и пишут порции через свои контексты; xFilter/xConflict обрабатывают таблицы и конфликты. |
| `pnOut`, `ppOut`, `pnData`, `ppData`, `pnPatchset`, `ppPatchset` | Пары pp*/pn* возвращают буфер набора изменений или patchset и его размер в байтах. Буфер освобождают через sqlite3_free. |
| `zDb`, `zTab`, `bIndirect`, `op`, `zFromDb`, `zTbl`, `eMode`, `pnLog` | База/таблица и режим checkpoint или записи изменений. pnLog/pnCkpt получают число кадров WAL и число перенесённых кадров. |
| `arg1`, `arg2`, `arg3` | В sqlite3_wal_hook arg1 — соединение, arg2 — callback, arg3 — его состояние. У changegroup_* и rebaser_* arg1 указывает на соответствующий объект. |
| `arg2`, `arg3`, `arg4`, `bNew`, `iCol`, `iVal`, `pVal`, `nVal` | В change_double/null/text arg2/arg3 соответствуют bNew/iCol: новое или старое значение и индекс столбца. У change_double arg4 — добавляемое число; text получает текст UTF-8 через pVal/nVal, где nVal — число байтов либо отрицательное значение для строки с NUL в конце. |
| `pp`, `ppNew`, `ppSession` | Места для созданных объектов: pp — changegroup, ppNew — rebaser, ppSession — session. Каждый объект освобождают соответствующим методом *_delete. |

- [`db\sql\wal_autocheckpoint`](../../docs/core_catalog/bindings/db.lm2#L28019) — Настроить автоматический checkpoint.
- [`db\sql\wal_checkpoint`](../../docs/core_catalog/bindings/db.lm2#L30163) — Выполнить checkpoint базы данных.
- [`db\sql\wal_checkpoint_v2`](../../docs/core_catalog/bindings/db.lm2#L29134) — Выполнить checkpoint базы данных.
- [`db\sql\wal_hook`](../../docs/core_catalog/bindings/db.lm2#L28788) — Задать обработчик фиксации транзакции в WAL.
- [`db\sql\sqlite3changegroup_add`](../../docs/core_catalog/bindings/db.lm2#L28376) — Добавить набор изменений в группу изменений.
- [`db\sql\sqlite3changegroup_add_change`](../../docs/core_catalog/bindings/db.lm2#L30033) — Добавить одно изменение в группу изменений.
- [`db\sql\sqlite3changegroup_add_strm`](../../docs/core_catalog/bindings/db.lm2#L28812)
- [`db\sql\sqlite3changegroup_change_begin`](../../docs/core_catalog/bindings/db.lm2#L28542) — Начать добавление изменения в группу изменений.
- [`db\sql\sqlite3changegroup_change_double`](../../docs/core_catalog/bindings/db.lm2#L28210) — Добавить значение `double` в группу изменений.
- [`db\sql\sqlite3changegroup_change_finish`](../../docs/core_catalog/bindings/db.lm2#L28364) — Завершить поэлементное добавление изменений в группу.
- [`db\sql\sqlite3changegroup_change_int64`](../../docs/core_catalog/bindings/db.lm2#L28239) — Добавить 64-битное целое число в группу изменений.
- [`db\sql\sqlite3changegroup_change_null`](../../docs/core_catalog/bindings/db.lm2#L28136) — Добавить `NULL` в группу изменений.
- [`db\sql\sqlite3changegroup_change_text`](../../docs/core_catalog/bindings/db.lm2#L28273) — Добавить текстовое значение в группу изменений.
- [`db\sql\sqlite3changegroup_config`](../../docs/core_catalog/bindings/db.lm2#L28340) — Настроить объект группы изменений.
- [`db\sql\sqlite3changegroup_delete`](../../docs/core_catalog/bindings/db.lm2#L29832) — Удалить объект группы изменений.
- [`db\sql\sqlite3changegroup_new`](../../docs/core_catalog/bindings/db.lm2#L30551) — Создать объект группы изменений.
- [`db\sql\sqlite3changegroup_output`](../../docs/core_catalog/bindings/db.lm2#L30072) — Получить объединённый набор изменений из группы изменений.
- [`db\sql\sqlite3changegroup_output_strm`](../../docs/core_catalog/bindings/db.lm2#L28824)
- [`db\sql\sqlite3changegroup_schema`](../../docs/core_catalog/bindings/db.lm2#L30060) — Добавить схему в группу изменений.
- [`db\sql\sqlite3rebaser_configure`](../../docs/core_catalog/bindings/db.lm2#L28388) — Настроить объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_create`](../../docs/core_catalog/bindings/db.lm2#L30561) — Создать объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_delete`](../../docs/core_catalog/bindings/db.lm2#L30315) — Удалить объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_rebase`](../../docs/core_catalog/bindings/db.lm2#L28573) — Перенести набор изменений на новую основу.
- [`db\sql\sqlite3rebaser_rebase_strm`](../../docs/core_catalog/bindings/db.lm2#L28755)
- [`db\sql\sqlite3session_attach`](../../docs/core_catalog/bindings/db.lm2#L30475) — Присоединить таблицу к объекту сеанса.
- [`db\sql\sqlite3session_config`](../../docs/core_catalog/bindings/db.lm2#L27564) — Настроить глобальные параметры.
- [`db\sql\sqlite3session_create`](../../docs/core_catalog/bindings/db.lm2#L30209) — Создать объект сеанса.
- [`db\sql\sqlite3session_delete`](../../docs/core_catalog/bindings/db.lm2#L30417) — Удалить объект сеанса.
- [`db\sql\sqlite3session_diff`](../../docs/core_catalog/bindings/db.lm2#L30464) — Загрузить различия между таблицами в сеанс.
- [`db\sql\sqlite3session_enable`](../../docs/core_catalog/bindings/db.lm2#L28041) — Включить или выключить объект сеанса.
- [`db\sql\sqlite3session_indirect`](../../docs/core_catalog/bindings/db.lm2#L28052) — Установить или сбросить флаг косвенного изменения.
- [`db\sql\sqlite3session_isempty`](../../docs/core_catalog/bindings/db.lm2#L30422) — Проверить, содержит ли набор записанные изменения.
- [`db\sql\sqlite3session_memory_used`](../../docs/core_catalog/bindings/db.lm2#L30427) — Получить объём памяти в куче, используемый объектом сеанса.
- [`db\sql\sqlite3session_object_config`](../../docs/core_catalog/bindings/db.lm2#L28400) — Настроить объект сеанса.
- [`db\sql\sqlite3session_patchset`](../../docs/core_catalog/bindings/db.lm2#L30451) — Получить набор исправлений из объекта сеанса.
- [`db\sql\sqlite3session_patchset_strm`](../../docs/core_catalog/bindings/db.lm2#L28901)
- [`db\sql\sqlite3session_table_filter`](../../docs/core_catalog/bindings/db.lm2#L28884) — Задать фильтр таблиц для объекта сеанса.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
