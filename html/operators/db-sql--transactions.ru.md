# Транзакции и сохранение

Транзакции и сохранение — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | [Каталог](../../docs/core_catalog/catalog/base_sqlite3.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | [Каталог](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx) |

<a id="purpose-transactions"></a>
## Транзакции и сохранение

- [`db\sql\PQtransactionStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L230)
- [`db\sql\apr_dbd_transaction_end`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L270)
- [`db\sql\apr_dbd_transaction_mode_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L271)
- [`db\sql\apr_dbd_transaction_mode_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L272)
- [`db\sql\apr_dbd_transaction_start`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L273)
- [`db\sql\sqlite3_backup_finish`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L79)
- [`db\sql\sqlite3_backup_init`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L80)
- [`db\sql\sqlite3_backup_pagecount`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L81)
- [`db\sql\sqlite3_backup_remaining`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L82)
- [`db\sql\sqlite3_backup_step`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L83)
- [`db\sql\sqlite3_commit_hook`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L140)
- [`db\sql\sqlite3_get_autocommit`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L195) — Проверить режим автоматической фиксации транзакций.
- [`db\sql\sqlite3_rollback_hook`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L278)
- [`db\sql\sqlite3_snapshot_cmp`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L290) — Сравнить возраст двух снимков по их дескрипторам.
- [`db\sql\sqlite3_snapshot_free`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L291) — Удалить снимок.
- [`db\sql\sqlite3_snapshot_get`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L292) — Зафиксировать снимок базы данных.
- [`db\sql\sqlite3_snapshot_open`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L293) — Начать транзакцию чтения на ранее созданном снимке.
- [`db\sql\sqlite3_snapshot_recover`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L294) — Восстановить снимки из файла WAL.
- [`db\sql\sqlite3_wal_autocheckpoint`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L380) — Настроить автоматический checkpoint.
- [`db\sql\sqlite3_wal_checkpoint`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L381) — Выполнить checkpoint базы данных.
- [`db\sql\sqlite3_wal_checkpoint_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L382) — Выполнить checkpoint базы данных.
- [`db\sql\sqlite3_wal_hook`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L383) — Задать обработчик фиксации транзакции в WAL.
- [`db\sql\sqlite3changegroup_add`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L387) — Добавить набор изменений в группу изменений.
- [`db\sql\sqlite3changegroup_add_change`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L388) — Добавить одно изменение в группу изменений.
- [`db\sql\sqlite3changegroup_add_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L389)
- [`db\sql\sqlite3changegroup_change_begin`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L390) — Начать добавление изменения в группу изменений.
- [`db\sql\sqlite3changegroup_change_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L392) — Добавить значение `double` в группу изменений.
- [`db\sql\sqlite3changegroup_change_finish`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L393) — Завершить поэлементное добавление изменений в группу.
- [`db\sql\sqlite3changegroup_change_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L394) — Добавить 64-битное целое число в группу изменений.
- [`db\sql\sqlite3changegroup_change_null`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L395) — Добавить `NULL` в группу изменений.
- [`db\sql\sqlite3changegroup_change_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L396) — Добавить текстовое значение в группу изменений.
- [`db\sql\sqlite3changegroup_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L397) — Настроить объект группы изменений.
- [`db\sql\sqlite3changegroup_delete`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L398) — Удалить объект группы изменений.
- [`db\sql\sqlite3changegroup_new`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L399) — Создать объект группы изменений.
- [`db\sql\sqlite3changegroup_output`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L400) — Получить объединённый набор изменений из группы изменений.
- [`db\sql\sqlite3changegroup_output_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L401)
- [`db\sql\sqlite3changegroup_schema`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L402) — Добавить схему в группу изменений.
- [`db\sql\sqlite3rebaser_configure`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L425) — Настроить объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_create`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L426) — Создать объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_delete`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L427) — Удалить объект переноса набора изменений на новую основу.
- [`db\sql\sqlite3rebaser_rebase`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L428) — Перенести набор изменений на новую основу.
- [`db\sql\sqlite3rebaser_rebase_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L429)
- [`db\sql\sqlite3session_attach`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L430) — Присоединить таблицу к объекту сеанса.
- [`db\sql\sqlite3session_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L434) — Настроить глобальные параметры.
- [`db\sql\sqlite3session_create`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L435) — Создать объект сеанса.
- [`db\sql\sqlite3session_delete`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L436) — Удалить объект сеанса.
- [`db\sql\sqlite3session_diff`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L437) — Загрузить различия между таблицами в сеанс.
- [`db\sql\sqlite3session_enable`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L438) — Включить или выключить объект сеанса.
- [`db\sql\sqlite3session_indirect`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L439) — Установить или сбросить флаг косвенного изменения.
- [`db\sql\sqlite3session_isempty`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L440) — Проверить, содержит ли набор записанные изменения.
- [`db\sql\sqlite3session_memory_used`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L441) — Получить объём памяти в куче, используемый объектом сеанса.
- [`db\sql\sqlite3session_object_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L442) — Настроить объект сеанса.
- [`db\sql\sqlite3session_patchset`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L443) — Получить набор исправлений из объекта сеанса.
- [`db\sql\sqlite3session_patchset_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L444)
- [`db\sql\sqlite3session_table_filter`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L445) — Задать фильтр таблиц для объекта сеанса.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
