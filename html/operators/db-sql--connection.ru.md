# Соединения и параметры

Соединения и параметры — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `filename`, `ppDb`, `conninfo`, `params`, `flags`, `zVfs` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `arg1` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQclosePortal`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1920)
- [`db\sql\PQconnectPoll`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1981)
- [`db\sql\PQconnectStart`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1993)
- [`db\sql\PQconnectdb`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2019)
- [`db\sql\PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2045)
- [`db\sql\PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2057)
- [`db\sql\PQconnectionUsedPassword`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2069)
- [`db\sql\PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2169)
- [`db\sql\PQfinish`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2465)
- [`db\sql\PQinitOpenSSL`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1699)
- [`db\sql\PQreset`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3271)
- [`db\sql\PQresetPoll`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3283)
- [`db\sql\PQresetStart`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3295)
- [`db\sql\PQsendClosePortal`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3410)
- [`db\sql\PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3684)
- [`db\sql\apr_dbd_close`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4102)
- [`db\sql\apr_dbd_open`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4281)
- [`db\sql\apr_dbd_open_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4296)
- [`db\sql\sqlite3_close`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3833) — Закрыть соединение с базой данных.
- [`db\sql\sqlite3_close_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3845)
- [`db\sql\sqlite3_open`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5247)
- [`db\sql\sqlite3_open16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5260)
- [`db\sql\sqlite3_open_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5273)

### Параметры соединения и доступа

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conninfo`, `connOptions`, `flags` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `ms`, `varargs`, `encoding`, `op`, `N` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQclientEncoding`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1908)
- [`db\sql\PQconninfo`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2081)
- [`db\sql\PQconninfoFree`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2093)
- [`db\sql\PQconninfoParse`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2105)
- [`db\sql\PQisBusy`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2861)
- [`db\sql\PQoptions`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2996)
- [`db\sql\PQsetClientEncoding`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3589)
- [`db\sql\PQsslAttribute`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3795)
- [`db\sql\PQsslAttributeNames`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3808)
- [`db\sql\PQsslInUse`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3820)
- [`db\sql\PQsslStruct`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3832)
- [`db\sql\sqlite3_busy_handler`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3723)
- [`db\sql\sqlite3_busy_timeout`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3737) — Задать время ожидания занятой базы данных.
- [`db\sql\sqlite3_compileoption_get`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4171)
- [`db\sql\sqlite3_compileoption_used`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4183)
- [`db\sql\sqlite3_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4219) — Настроить библиотеку SQLite.
- [`db\sql\sqlite3_db_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4455) — Настроить соединения с базой данных.
- [`db\sql\sqlite3_setlk_timeout`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5992) — Задать время ожидания `Setlk`.

### Сведения о соединении и ресурсах

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `conninfo`, `pghost`, `pgport`, `dbName`, `login`, `pwd` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `N`, `zDbName`, `op`, `zDatabase`, `zJournal`, `zWal`, `sock`, `forRead` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQconndefaults`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1970)
- [`db\sql\PQdb`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2143)
- [`db\sql\PQgssEncInUse`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2812)
- [`db\sql\PQhost`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2824)
- [`db\sql\PQhostaddr`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2836)
- [`db\sql\PQpass`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3034)
- [`db\sql\PQping`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3046)
- [`db\sql\PQport`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3096)
- [`db\sql\PQprotocolVersion`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3154)
- [`db\sql\PQserverVersion`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3552)
- [`db\sql\PQsetdbLogin`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3721)
- [`db\sql\PQsocket`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3768)
- [`db\sql\PQsocketPoll`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3780)
- [`db\sql\PQstatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3845)
- [`db\sql\PQtty`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3882)
- [`db\sql\PQuser`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3919)
- [`db\sql\apr_dbd_check_conn`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4088)
- [`db\sql\apr_dbd_set_dbname`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4503)
- [`db\sql\sqlite3_context_db_handle`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4232) — Получить соединение с базой данных из контекста SQL-функции.
- [`db\sql\sqlite3_create_filename`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4293) — Создавать и освобождать имена файлов VFS.
- [`db\sql\sqlite3_db_cacheflush`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4443) — Сбросить кеши на диск в ходе транзакции.
- [`db\sql\sqlite3_db_filename`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4469) — Получить имя файла для соединения с базой данных.
- [`db\sql\sqlite3_db_handle`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4482) — Получить дескриптор базы данных подготовленного SQL-запроса.
- [`db\sql\sqlite3_db_mutex`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4494) — Получить mutex соединения с базой данных.
- [`db\sql\sqlite3_db_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4506) — Получить имя схемы для соединения с базой данных.
- [`db\sql\sqlite3_db_readonly`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4519) — Проверить, открыта ли база данных только для чтения.
- [`db\sql\sqlite3_db_release_memory`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4532) — Освободить память, используемую соединением с базой данных.
- [`db\sql\sqlite3_db_status`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4544)
- [`db\sql\sqlite3_db_status64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4560)
- [`db\sql\sqlite3_enable_shared_cache`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3187) — Включить или выключить общий кеш страниц.
- [`db\sql\sqlite3_filename_database`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4772) — Преобразовывать имена файлов.
- [`db\sql\sqlite3_filename_journal`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4784)
- [`db\sql\sqlite3_filename_wal`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4796)
- [`db\sql\sqlite3_free_filename`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4832)
- [`db\sql\sqlite3_hard_heap_limit64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4911)
- [`db\sql\sqlite3_limit`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5009) — Настройка ограничений во время выполнения.
- [`db\sql\sqlite3_soft_heap_limit`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3258)
- [`db\sql\sqlite3_soft_heap_limit64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6087) — Ограничить размер кучи.
- [`db\sql\sqlite3_uri_boolean`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6642)
- [`db\sql\sqlite3_uri_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6656)
- [`db\sql\sqlite3_uri_key`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6670)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
