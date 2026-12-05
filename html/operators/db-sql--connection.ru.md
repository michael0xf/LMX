# Соединения и параметры

Соединения и параметры — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-connection"></a>
## Соединения и параметры

Соединение открывают с параметрами базы, затем настраивают кодировку, ограничения и обработчики. Закрытие освобождает соединение после завершения зависимых запросов и результатов.

### Открытие и закрытие соединений

- `db\sql\PQclosePortal`
- `db\sql\PQconnectPoll`
- `db\sql\PQconnectStart`
- `db\sql\PQconnectdb`
- `db\sql\PQconnectionNeedsPassword`
- `db\sql\PQconnectionUsedGSSAPI`
- `db\sql\PQconnectionUsedPassword`
- `db\sql\PQdefaultSSLKeyPassHook_OpenSSL`
- `db\sql\PQfinish`
- `db\sql\PQinitOpenSSL`
- `db\sql\PQreset`
- `db\sql\PQresetPoll`
- `db\sql\PQresetStart`
- `db\sql\PQsendClosePortal`
- `db\sql\PQsetSSLKeyPassHook_OpenSSL`
- `db\sql\apr_dbd_close`
- `db\sql\apr_dbd_open`
- `db\sql\apr_dbd_open_ex`
- `db\sql\sqlite3_close` — Закрыть соединение с базой данных.
- `db\sql\sqlite3_close_v2`
- `db\sql\sqlite3_open`
- `db\sql\sqlite3_open16`
- `db\sql\sqlite3_open_v2`

### Параметры соединения и доступа

- `db\sql\PQclientEncoding`
- `db\sql\PQconninfo`
- `db\sql\PQconninfoFree`
- `db\sql\PQconninfoParse`
- `db\sql\PQisBusy`
- `db\sql\PQoptions`
- `db\sql\PQsetClientEncoding`
- `db\sql\PQsslAttribute`
- `db\sql\PQsslAttributeNames`
- `db\sql\PQsslInUse`
- `db\sql\PQsslStruct`
- `db\sql\sqlite3_busy_handler`
- `db\sql\sqlite3_busy_timeout` — Задать время ожидания занятой базы данных.
- `db\sql\sqlite3_compileoption_get`
- `db\sql\sqlite3_compileoption_used`
- `db\sql\sqlite3_config` — Настроить библиотеку SQLite.
- `db\sql\sqlite3_db_config` — Настроить соединения с базой данных.
- `db\sql\sqlite3_setlk_timeout` — Задать время ожидания `Setlk`.

### Сведения о соединении и ресурсах

- `db\sql\PQconndefaults`
- `db\sql\PQdb`
- `db\sql\PQgssEncInUse`
- `db\sql\PQhost`
- `db\sql\PQhostaddr`
- `db\sql\PQpass`
- `db\sql\PQping`
- `db\sql\PQport`
- `db\sql\PQprotocolVersion`
- `db\sql\PQserverVersion`
- `db\sql\PQsetdbLogin`
- `db\sql\PQsocket`
- `db\sql\PQsocketPoll`
- `db\sql\PQstatus`
- `db\sql\PQtty`
- `db\sql\PQuser`
- `db\sql\apr_dbd_check_conn`
- `db\sql\apr_dbd_set_dbname`
- `db\sql\sqlite3_context_db_handle` — Получить соединение с базой данных из контекста SQL-функции.
- `db\sql\sqlite3_create_filename` — Создавать и освобождать имена файлов VFS.
- `db\sql\sqlite3_db_cacheflush` — Сбросить кеши на диск в ходе транзакции.
- `db\sql\sqlite3_db_filename` — Получить имя файла для соединения с базой данных.
- `db\sql\sqlite3_db_handle` — Получить дескриптор базы данных подготовленного SQL-запроса.
- `db\sql\sqlite3_db_mutex` — Получить mutex соединения с базой данных.
- `db\sql\sqlite3_db_name` — Получить имя схемы для соединения с базой данных.
- `db\sql\sqlite3_db_readonly` — Проверить, открыта ли база данных только для чтения.
- `db\sql\sqlite3_db_release_memory` — Освободить память, используемую соединением с базой данных.
- `db\sql\sqlite3_db_status`
- `db\sql\sqlite3_db_status64`
- `db\sql\sqlite3_enable_shared_cache` — Включить или выключить общий кеш страниц.
- `db\sql\sqlite3_filename_database` — Преобразовывать имена файлов.
- `db\sql\sqlite3_filename_journal`
- `db\sql\sqlite3_filename_wal`
- `db\sql\sqlite3_free_filename`
- `db\sql\sqlite3_hard_heap_limit64`
- `db\sql\sqlite3_limit` — Настройка ограничений во время выполнения.
- `db\sql\sqlite3_soft_heap_limit`
- `db\sql\sqlite3_soft_heap_limit64` — Ограничить размер кучи.
- `db\sql\sqlite3_uri_boolean`
- `db\sql\sqlite3_uri_int64`
- `db\sql\sqlite3_uri_key`

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
