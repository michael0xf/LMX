# Соединения и параметры

Соединения и параметры — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | [Каталог](../../docs/core_catalog/catalog/base_sqlite3.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | [Каталог](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx) |

<a id="purpose-connection"></a>
## Соединения и параметры

- [`db\sql\PQclientEncoding`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L70)
- [`db\sql\PQclosePortal`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L71)
- [`db\sql\PQconndefaults`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L75)
- [`db\sql\PQconnectPoll`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L76)
- [`db\sql\PQconnectStart`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L77)
- [`db\sql\PQconnectdb`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L79)
- [`db\sql\PQconnectionNeedsPassword`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L81)
- [`db\sql\PQconnectionUsedGSSAPI`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L82)
- [`db\sql\PQconnectionUsedPassword`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L83)
- [`db\sql\PQconninfo`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L84)
- [`db\sql\PQconninfoFree`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L85)
- [`db\sql\PQconninfoParse`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L86)
- [`db\sql\PQdb`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L89)
- [`db\sql\PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L91)
- [`db\sql\PQfinish`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L113)
- [`db\sql\PQgssEncInUse`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L141)
- [`db\sql\PQhost`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L142)
- [`db\sql\PQhostaddr`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L143)
- [`db\sql\PQinitOpenSSL`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L144)
- [`db\sql\PQisBusy`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L147)
- [`db\sql\PQoptions`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L162)
- [`db\sql\PQpass`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L165)
- [`db\sql\PQping`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L166)
- [`db\sql\PQport`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L170)
- [`db\sql\PQprotocolVersion`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L174)
- [`db\sql\PQreset`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L183)
- [`db\sql\PQresetPoll`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L184)
- [`db\sql\PQresetStart`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L185)
- [`db\sql\PQsendClosePortal`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L194)
- [`db\sql\PQserverVersion`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L204)
- [`db\sql\PQsetClientEncoding`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L207)
- [`db\sql\PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L214)
- [`db\sql\PQsetdbLogin`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L218)
- [`db\sql\PQsocket`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L221)
- [`db\sql\PQsocketPoll`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L222)
- [`db\sql\PQsslAttribute`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L223)
- [`db\sql\PQsslAttributeNames`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L224)
- [`db\sql\PQsslInUse`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L225)
- [`db\sql\PQsslStruct`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L227)
- [`db\sql\PQstatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L228)
- [`db\sql\PQtty`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L231)
- [`db\sql\PQuser`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L234)
- [`db\sql\apr_dbd_check_conn`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L242)
- [`db\sql\apr_dbd_close`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L243)
- [`db\sql\apr_dbd_open`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L256)
- [`db\sql\apr_dbd_open_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L257)
- [`db\sql\apr_dbd_set_dbname`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L269)
- [`db\sql\sqlite3_busy_handler`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L106)
- [`db\sql\sqlite3_busy_timeout`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L107) — Задать время ожидания занятой базы данных.
- [`db\sql\sqlite3_close`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L115) — Закрыть соединение с базой данных.
- [`db\sql\sqlite3_close_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L116)
- [`db\sql\sqlite3_compileoption_get`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L141)
- [`db\sql\sqlite3_compileoption_used`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L143)
- [`db\sql\sqlite3_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L147) — Настроить библиотеку SQLite.
- [`db\sql\sqlite3_context_db_handle`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L148) — Получить соединение с базой данных из контекста SQL-функции.
- [`db\sql\sqlite3_create_filename`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L152) — Создавать и освобождать имена файлов VFS.
- [`db\sql\sqlite3_db_cacheflush`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L161) — Сбросить кеши на диск в ходе транзакции.
- [`db\sql\sqlite3_db_config`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L162) — Настроить соединения с базой данных.
- [`db\sql\sqlite3_db_filename`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L163) — Получить имя файла для соединения с базой данных.
- [`db\sql\sqlite3_db_handle`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L164) — Получить дескриптор базы данных подготовленного SQL-запроса.
- [`db\sql\sqlite3_db_mutex`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L165) — Получить mutex соединения с базой данных.
- [`db\sql\sqlite3_db_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L166) — Получить имя схемы для соединения с базой данных.
- [`db\sql\sqlite3_db_readonly`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L167) — Проверить, открыта ли база данных только для чтения.
- [`db\sql\sqlite3_db_release_memory`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L168) — Освободить память, используемую соединением с базой данных.
- [`db\sql\sqlite3_db_status`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L169)
- [`db\sql\sqlite3_db_status64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L170)
- [`db\sql\sqlite3_enable_shared_cache`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L176) — Включить или выключить общий кеш страниц.
- [`db\sql\sqlite3_filename_database`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L188) — Преобразовывать имена файлов.
- [`db\sql\sqlite3_filename_journal`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L189)
- [`db\sql\sqlite3_filename_wal`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L190)
- [`db\sql\sqlite3_free_filename`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L193)
- [`db\sql\sqlite3_hard_heap_limit64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L200)
- [`db\sql\sqlite3_limit`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L211) — Настройка ограничений во время выполнения.
- [`db\sql\sqlite3_open`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L230)
- [`db\sql\sqlite3_open16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L231)
- [`db\sql\sqlite3_open_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L232)
- [`db\sql\sqlite3_setlk_timeout`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L287) — Задать время ожидания `Setlk`.
- [`db\sql\sqlite3_soft_heap_limit`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L296)
- [`db\sql\sqlite3_soft_heap_limit64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L297) — Ограничить размер кучи.
- [`db\sql\sqlite3_uri_boolean`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L342)
- [`db\sql\sqlite3_uri_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L343)
- [`db\sql\sqlite3_uri_key`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L344)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
