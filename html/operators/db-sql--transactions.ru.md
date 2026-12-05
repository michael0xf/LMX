# Транзакции и сохранение

Транзакции и сохранение — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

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

- `db\sql\PQtransactionStatus`
- `db\sql\apr_dbd_transaction_end`
- `db\sql\apr_dbd_transaction_mode_get`
- `db\sql\apr_dbd_transaction_mode_set`
- `db\sql\apr_dbd_transaction_start`
- `db\sql\sqlite3_commit_hook`
- `db\sql\sqlite3_get_autocommit` — Проверить режим автоматической фиксации транзакций.
- `db\sql\sqlite3_rollback_hook`

### Резервное копирование

- `db\sql\sqlite3_backup_finish`
- `db\sql\sqlite3_backup_init`
- `db\sql\sqlite3_backup_pagecount`
- `db\sql\sqlite3_backup_remaining`
- `db\sql\sqlite3_backup_step`

### Snapshots и сериализация

- `db\sql\sqlite3_snapshot_cmp` — Сравнить возраст двух снимков по их дескрипторам.
- `db\sql\sqlite3_snapshot_free` — Удалить снимок.
- `db\sql\sqlite3_snapshot_get` — Зафиксировать снимок базы данных.
- `db\sql\sqlite3_snapshot_open` — Начать транзакцию чтения на ранее созданном снимке.
- `db\sql\sqlite3_snapshot_recover` — Восстановить снимки из файла WAL.

### WAL и сохранение состояния

- `db\sql\sqlite3_wal_autocheckpoint` — Настроить автоматический checkpoint.
- `db\sql\sqlite3_wal_checkpoint` — Выполнить checkpoint базы данных.
- `db\sql\sqlite3_wal_checkpoint_v2` — Выполнить checkpoint базы данных.
- `db\sql\sqlite3_wal_hook` — Задать обработчик фиксации транзакции в WAL.
- `db\sql\sqlite3changegroup_add` — Добавить набор изменений в группу изменений.
- `db\sql\sqlite3changegroup_add_change` — Добавить одно изменение в группу изменений.
- `db\sql\sqlite3changegroup_add_strm`
- `db\sql\sqlite3changegroup_change_begin` — Начать добавление изменения в группу изменений.
- `db\sql\sqlite3changegroup_change_double` — Добавить значение `double` в группу изменений.
- `db\sql\sqlite3changegroup_change_finish` — Завершить поэлементное добавление изменений в группу.
- `db\sql\sqlite3changegroup_change_int64` — Добавить 64-битное целое число в группу изменений.
- `db\sql\sqlite3changegroup_change_null` — Добавить `NULL` в группу изменений.
- `db\sql\sqlite3changegroup_change_text` — Добавить текстовое значение в группу изменений.
- `db\sql\sqlite3changegroup_config` — Настроить объект группы изменений.
- `db\sql\sqlite3changegroup_delete` — Удалить объект группы изменений.
- `db\sql\sqlite3changegroup_new` — Создать объект группы изменений.
- `db\sql\sqlite3changegroup_output` — Получить объединённый набор изменений из группы изменений.
- `db\sql\sqlite3changegroup_output_strm`
- `db\sql\sqlite3changegroup_schema` — Добавить схему в группу изменений.
- `db\sql\sqlite3rebaser_configure` — Настроить объект переноса набора изменений на новую основу.
- `db\sql\sqlite3rebaser_create` — Создать объект переноса набора изменений на новую основу.
- `db\sql\sqlite3rebaser_delete` — Удалить объект переноса набора изменений на новую основу.
- `db\sql\sqlite3rebaser_rebase` — Перенести набор изменений на новую основу.
- `db\sql\sqlite3rebaser_rebase_strm`
- `db\sql\sqlite3session_attach` — Присоединить таблицу к объекту сеанса.
- `db\sql\sqlite3session_config` — Настроить глобальные параметры.
- `db\sql\sqlite3session_create` — Создать объект сеанса.
- `db\sql\sqlite3session_delete` — Удалить объект сеанса.
- `db\sql\sqlite3session_diff` — Загрузить различия между таблицами в сеанс.
- `db\sql\sqlite3session_enable` — Включить или выключить объект сеанса.
- `db\sql\sqlite3session_indirect` — Установить или сбросить флаг косвенного изменения.
- `db\sql\sqlite3session_isempty` — Проверить, содержит ли набор записанные изменения.
- `db\sql\sqlite3session_memory_used` — Получить объём памяти в куче, используемый объектом сеанса.
- `db\sql\sqlite3session_object_config` — Настроить объект сеанса.
- `db\sql\sqlite3session_patchset` — Получить набор исправлений из объекта сеанса.
- `db\sql\sqlite3session_patchset_strm`
- `db\sql\sqlite3session_table_filter` — Задать фильтр таблиц для объекта сеанса.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
