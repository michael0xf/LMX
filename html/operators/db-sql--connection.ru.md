# Соединения и параметры

Соединения и параметры — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L27482) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L23622) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24309) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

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

- [`db\sql\PQclosePortal`](../../docs/core_catalog/bindings/db.lm2#L25573)
- [`db\sql\PQconnectPoll`](../../docs/core_catalog/bindings/db.lm2#L25248)
- [`db\sql\PQconnectStart`](../../docs/core_catalog/bindings/db.lm2#L25685)
- [`db\sql\PQconnectdb`](../../docs/core_catalog/bindings/db.lm2#L25690)
- [`db\sql\PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/db.lm2#L25253)
- [`db\sql\PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/db.lm2#L25258)
- [`db\sql\PQconnectionUsedPassword`](../../docs/core_catalog/bindings/db.lm2#L25263)
- [`db\sql\PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L24595)
- [`db\sql\PQfinish`](../../docs/core_catalog/bindings/db.lm2#L25303)
- [`db\sql\PQinitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L25867)
- [`db\sql\PQreset`](../../docs/core_catalog/bindings/db.lm2#L25403)
- [`db\sql\PQresetPoll`](../../docs/core_catalog/bindings/db.lm2#L25408)
- [`db\sql\PQresetStart`](../../docs/core_catalog/bindings/db.lm2#L25413)
- [`db\sql\PQsendClosePortal`](../../docs/core_catalog/bindings/db.lm2#L25583)
- [`db\sql\PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L25146)
- [`db\sql\dbd_close`](../../docs/core_catalog/bindings/db.lm2#L23828)
- [`db\sql\dbd_open`](../../docs/core_catalog/bindings/db.lm2#L23927)
- [`db\sql\dbd_open_ex`](../../docs/core_catalog/bindings/db.lm2#L23941)
- [`db\sql\close`](../../docs/core_catalog/bindings/db.lm2#L29682) — Закрыть соединение с базой данных.
- [`db\sql\close_v2`](../../docs/core_catalog/bindings/db.lm2#L29687)
- [`db\sql\open`](../../docs/core_catalog/bindings/db.lm2#L30285)
- [`db\sql\open16`](../../docs/core_catalog/bindings/db.lm2#L30290)
- [`db\sql\open_v2`](../../docs/core_catalog/bindings/db.lm2#L29260)

### Параметры соединения и доступа

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conninfo`, `connOptions`, `flags` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `ms`, `varargs`, `encoding`, `op`, `N` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQclientEncoding`](../../docs/core_catalog/bindings/db.lm2#L25243)
- [`db\sql\PQconninfo`](../../docs/core_catalog/bindings/db.lm2#L25268)
- [`db\sql\PQconninfoFree`](../../docs/core_catalog/bindings/db.lm2#L25483)
- [`db\sql\PQconninfoParse`](../../docs/core_catalog/bindings/db.lm2#L25706)
- [`db\sql\PQisBusy`](../../docs/core_catalog/bindings/db.lm2#L25353)
- [`db\sql\PQoptions`](../../docs/core_catalog/bindings/db.lm2#L25368)
- [`db\sql\PQsetClientEncoding`](../../docs/core_catalog/bindings/db.lm2#L25516)
- [`db\sql\PQsslAttribute`](../../docs/core_catalog/bindings/db.lm2#L25494)
- [`db\sql\PQsslAttributeNames`](../../docs/core_catalog/bindings/db.lm2#L25443)
- [`db\sql\PQsslInUse`](../../docs/core_catalog/bindings/db.lm2#L25448)
- [`db\sql\PQsslStruct`](../../docs/core_catalog/bindings/db.lm2#L25663)
- [`db\sql\busy_handler`](../../docs/core_catalog/bindings/db.lm2#L28768)
- [`db\sql\busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L27970) — Задать время ожидания занятой базы данных.
- [`db\sql\compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L27488)
- [`db\sql\compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L30612)
- [`db\sql\config`](../../docs/core_catalog/bindings/db.lm2#L27530) — Настроить библиотеку SQLite.
- [`db\sql\db_config`](../../docs/core_catalog/bindings/db.lm2#L28087) — Настроить соединения с базой данных.
- [`db\sql\setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L28184) — Задать время ожидания `Setlk`.

### Сведения о соединении и ресурсах

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `conninfo`, `pghost`, `pgport`, `dbName`, `login`, `pwd` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `N`, `zDbName`, `op`, `zDatabase`, `zJournal`, `zWal`, `sock`, `forRead` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQconndefaults`](../../docs/core_catalog/bindings/db.lm2#L25115)
- [`db\sql\PQdb`](../../docs/core_catalog/bindings/db.lm2#L25278)
- [`db\sql\PQgssEncInUse`](../../docs/core_catalog/bindings/db.lm2#L25338)
- [`db\sql\PQhost`](../../docs/core_catalog/bindings/db.lm2#L25343)
- [`db\sql\PQhostaddr`](../../docs/core_catalog/bindings/db.lm2#L25348)
- [`db\sql\PQpass`](../../docs/core_catalog/bindings/db.lm2#L25373)
- [`db\sql\PQping`](../../docs/core_catalog/bindings/db.lm2#L25695)
- [`db\sql\PQport`](../../docs/core_catalog/bindings/db.lm2#L25388)
- [`db\sql\PQprotocolVersion`](../../docs/core_catalog/bindings/db.lm2#L25393)
- [`db\sql\PQserverVersion`](../../docs/core_catalog/bindings/db.lm2#L25428)
- [`db\sql\PQsetdbLogin`](../../docs/core_catalog/bindings/db.lm2#L25755)
- [`db\sql\PQsocket`](../../docs/core_catalog/bindings/db.lm2#L25438)
- [`db\sql\PQsocketPoll`](../../docs/core_catalog/bindings/db.lm2#L24329)
- [`db\sql\PQstatus`](../../docs/core_catalog/bindings/db.lm2#L25453)
- [`db\sql\PQtty`](../../docs/core_catalog/bindings/db.lm2#L25463)
- [`db\sql\PQuser`](../../docs/core_catalog/bindings/db.lm2#L25473)
- [`db\sql\dbd_check_conn`](../../docs/core_catalog/bindings/db.lm2#L23858)
- [`db\sql\dbd_set_dbname`](../../docs/core_catalog/bindings/db.lm2#L23871)
- [`db\sql\context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29692) — Получить соединение с базой данных из контекста SQL-функции.
- [`db\sql\create_filename`](../../docs/core_catalog/bindings/db.lm2#L29481) — Создавать и освобождать имена файлов VFS.
- [`db\sql\db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L29702) — Сбросить кеши на диск в ходе транзакции.
- [`db\sql\db_filename`](../../docs/core_catalog/bindings/db.lm2#L30174) — Получить имя файла для соединения с базой данных.
- [`db\sql\db_handle`](../../docs/core_catalog/bindings/db.lm2#L29707) — Получить дескриптор базы данных подготовленного SQL-запроса.
- [`db\sql\db_mutex`](../../docs/core_catalog/bindings/db.lm2#L29712) — Получить mutex соединения с базой данных.
- [`db\sql\db_name`](../../docs/core_catalog/bindings/db.lm2#L28014) — Получить имя схемы для соединения с базой данных.
- [`db\sql\db_readonly`](../../docs/core_catalog/bindings/db.lm2#L30179) — Проверить, открыта ли база данных только для чтения.
- [`db\sql\db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L29717) — Освободить память, используемую соединением с базой данных.
- [`db\sql\db_status`](../../docs/core_catalog/bindings/db.lm2#L28686)
- [`db\sql\db_status64`](../../docs/core_catalog/bindings/db.lm2#L28672)
- [`db\sql\enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L30647) — Включить или выключить общий кеш страниц.
- [`db\sql\filename_database`](../../docs/core_catalog/bindings/db.lm2#L29616) — Преобразовывать имена файлов.
- [`db\sql\filename_journal`](../../docs/core_catalog/bindings/db.lm2#L29621)
- [`db\sql\filename_wal`](../../docs/core_catalog/bindings/db.lm2#L29626)
- [`db\sql\free_filename`](../../docs/core_catalog/bindings/db.lm2#L29631)
- [`db\sql\hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L29601)
- [`db\sql\limit`](../../docs/core_catalog/bindings/db.lm2#L28172) — Настройка ограничений во время выполнения.
- [`db\sql\soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L30641)
- [`db\sql\soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L29606) — Ограничить размер кучи.
- [`db\sql\uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L27747)
- [`db\sql\uri_int64`](../../docs/core_catalog/bindings/db.lm2#L27760)
- [`db\sql\uri_key`](../../docs/core_catalog/bindings/db.lm2#L27722)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
