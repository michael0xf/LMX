# Транзакции и сохранение

Транзакции и сохранение — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-transactions"></a>
## Транзакции и сохранение

Транзакционные интерфейсы управляют фиксацией и откатом. Резервное копирование, snapshots, сериализация и WAL относятся к сохранению состояния базы и имеют собственные этапы начала, работы и завершения.

### Состояние транзакции и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `trans`, `arg1`, `arg2`, `arg3`, `mode` | Транзакция APR и режим её выполнения. В sqlite3_commit_hook/rollback_hook arg1 — соединение, arg2 — callback, arg3 — его пользовательское состояние. |

- [`db\sql\PQtransactionStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3870)
- [`db\sql\apr_dbd_transaction_end`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4518)
- [`db\sql\apr_dbd_transaction_mode_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4532)
- [`db\sql\apr_dbd_transaction_mode_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4545)
- [`db\sql\apr_dbd_transaction_start`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4559)
- [`db\sql\sqlite3_commit_hook`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4157)
- [`db\sql\sqlite3_get_autocommit`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4856) — Проверить режим автоматической фиксации транзакций.
- [`db\sql\sqlite3_rollback_hook`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5861)

### Резервное копирование

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `pDest`, `zDestName`, `pSource`, `zSourceName`, `nPage` | Соединения и имена баз назначения/источника. p — объект backup, nPage — число страниц для одного шага; отрицательное значение просит перенести все оставшиеся страницы. |

- [`db\sql\sqlite3_backup_finish`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3342)
- [`db\sql\sqlite3_backup_init`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3354)
- [`db\sql\sqlite3_backup_pagecount`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3369)
- [`db\sql\sqlite3_backup_remaining`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3381)
- [`db\sql\sqlite3_backup_step`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3393)

### Snapshots и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `db`, `zSchema`, `zDb`, `ppSnapshot`, `pSnapshot`, `p1`, `p2`, `arg1` | Соединение и имя схемы, получаемый/открываемый snapshot либо два snapshots для сравнения. В sqlite3_snapshot_free arg1 — освобождаемый snapshot. |

- [`db\sql\sqlite3_snapshot_cmp`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6006) — Сравнить возраст двух снимков по их дескрипторам.
- [`db\sql\sqlite3_snapshot_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6019) — Удалить снимок.
- [`db\sql\sqlite3_snapshot_get`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6031) — Зафиксировать снимок базы данных.
- [`db\sql\sqlite3_snapshot_open`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6045) — Начать транзакцию чтения на ранее созданном снимке.
- [`db\sql\sqlite3_snapshot_recover`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6059) — Восстановить снимки из файла WAL.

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

- [`db\sql\sqlite3_wal_autocheckpoint`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7119) — Настроить автоматический checkpoint.
- [`db\sql\sqlite3_wal_checkpoint`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7132) — Выполнить checkpoint базы данных.
- [`db\sql\sqlite3_wal_checkpoint_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7145) — Выполнить checkpoint базы данных.
- [`db\sql\sqlite3_wal_hook`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7161) — Задать обработчик фиксации транзакции в WAL.
- [`db\sql\sqlite3changegroup_add`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7214) — Добавить набор изменений в группу изменений.
- [`db\sql\sqlite3changegroup_add_change`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7228) — Добавить одно изменение в группу изменений.
- [`db\sql\sqlite3changegroup_add_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7241)
- [`db\sql\sqlite3changegroup_change_begin`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7255) — Начать добавление изменения в группу изменений.
- [`db\sql\sqlite3changegroup_change_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7287) — Добавить значение `double` в группу изменений.
- [`db\sql\sqlite3changegroup_change_finish`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7302) — Завершить поэлементное добавление изменений в группу.
- [`db\sql\sqlite3changegroup_change_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7316) — Добавить 64-битное целое число в группу изменений.
- [`db\sql\sqlite3changegroup_change_null`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7331) — Добавить `NULL` в группу изменений.
- [`db\sql\sqlite3changegroup_change_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7345) — Добавить текстовое значение в группу изменений.
- [`db\sql\sqlite3changegroup_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7361) — Настроить объект группы изменений.
- [`db\sql\sqlite3changegroup_delete`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7375) — Удалить объект группы изменений.
- [`db\sql\sqlite3changegroup_new`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7387) — Создать объект группы изменений.
- [`db\sql\sqlite3changegroup_output`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7399) — Получить объединённый набор изменений из группы изменений.
- [`db\sql\sqlite3changegroup_output_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7413)
- [`db\sql\sqlite3changegroup_schema`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7427) — Добавить схему в группу изменений.
- [`db\sql\sqlite3rebaser_configure`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7786) — Настроить объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_create`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7800) — Создать объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_delete`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7812) — Удалить объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_rebase`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7824) — Перенести набор изменений на новую основу.
- [`db\sql\sqlite3rebaser_rebase_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7840)
- [`db\sql\sqlite3session_attach`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7856) — Присоединить таблицу к объекту сеанса.
- [`db\sql\sqlite3session_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7909) — Настроить глобальные параметры.
- [`db\sql\sqlite3session_create`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7922) — Создать объект сеанса.
- [`db\sql\sqlite3session_delete`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7936) — Удалить объект сеанса.
- [`db\sql\sqlite3session_diff`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7948) — Загрузить различия между таблицами в сеанс.
- [`db\sql\sqlite3session_enable`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7963) — Включить или выключить объект сеанса.
- [`db\sql\sqlite3session_indirect`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7976) — Установить или сбросить флаг косвенного изменения.
- [`db\sql\sqlite3session_isempty`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7989) — Проверить, содержит ли набор записанные изменения.
- [`db\sql\sqlite3session_memory_used`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L8001) — Получить объём памяти в куче, используемый объектом сеанса.
- [`db\sql\sqlite3session_object_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L8013) — Настроить объект сеанса.
- [`db\sql\sqlite3session_patchset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L8027) — Получить набор исправлений из объекта сеанса.
- [`db\sql\sqlite3session_patchset_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L8041)
- [`db\sql\sqlite3session_table_filter`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L8055) — Задать фильтр таблиц для объекта сеанса.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
