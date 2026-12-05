# Соединения и параметры

Соединения и параметры — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L30562) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L26258) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L27009) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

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

- [`db\sql\PQclosePortal`](../../docs/core_catalog/bindings/db.lm2#L37582)
- [`db\sql\PQconnectPoll`](../../docs/core_catalog/bindings/db.lm2#L37587)
- [`db\sql\PQconnectStart`](../../docs/core_catalog/bindings/db.lm2#L37588)
- [`db\sql\PQconnectdb`](../../docs/core_catalog/bindings/db.lm2#L37590)
- [`db\sql\PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/db.lm2#L37592)
- [`db\sql\PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/db.lm2#L37593)
- [`db\sql\PQconnectionUsedPassword`](../../docs/core_catalog/bindings/db.lm2#L37594)
- [`db\sql\PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L37602)
- [`db\sql\PQfinish`](../../docs/core_catalog/bindings/db.lm2#L37624)
- [`db\sql\PQinitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L37654)
- [`db\sql\PQreset`](../../docs/core_catalog/bindings/db.lm2#L37691)
- [`db\sql\PQresetPoll`](../../docs/core_catalog/bindings/db.lm2#L37692)
- [`db\sql\PQresetStart`](../../docs/core_catalog/bindings/db.lm2#L37693)
- [`db\sql\PQsendClosePortal`](../../docs/core_catalog/bindings/db.lm2#L37702)
- [`db\sql\PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L37722)
- [`db\sql\dbd_close`](../../docs/core_catalog/bindings/db.lm2#L37836)
- [`db\sql\dbd_open`](../../docs/core_catalog/bindings/db.lm2#L37849)
- [`db\sql\dbd_open_ex`](../../docs/core_catalog/bindings/db.lm2#L37850)
- [`db\sql\close`](../../docs/core_catalog/bindings/db.lm2#L37781) — Закрыть соединение с базой данных.
- [`db\sql\close_v2`](../../docs/core_catalog/bindings/db.lm2#L37782)
- [`db\sql\open`](../../docs/core_catalog/bindings/db.lm2#L37941)
- [`db\sql\open16`](../../docs/core_catalog/bindings/db.lm2#L37942)
- [`db\sql\open_v2`](../../docs/core_catalog/bindings/db.lm2#L37943)

### Параметры соединения и доступа

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conninfo`, `connOptions`, `flags` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `ms`, `varargs`, `encoding`, `op`, `N` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQclientEncoding`](../../docs/core_catalog/bindings/db.lm2#L37581)
- [`db\sql\PQconninfo`](../../docs/core_catalog/bindings/db.lm2#L37595)
- [`db\sql\PQconninfoFree`](../../docs/core_catalog/bindings/db.lm2#L37596)
- [`db\sql\PQconninfoParse`](../../docs/core_catalog/bindings/db.lm2#L37597)
- [`db\sql\PQisBusy`](../../docs/core_catalog/bindings/db.lm2#L37657)
- [`db\sql\PQoptions`](../../docs/core_catalog/bindings/db.lm2#L37670)
- [`db\sql\PQsetClientEncoding`](../../docs/core_catalog/bindings/db.lm2#L37715)
- [`db\sql\PQsslAttribute`](../../docs/core_catalog/bindings/db.lm2#L37730)
- [`db\sql\PQsslAttributeNames`](../../docs/core_catalog/bindings/db.lm2#L37731)
- [`db\sql\PQsslInUse`](../../docs/core_catalog/bindings/db.lm2#L37732)
- [`db\sql\PQsslStruct`](../../docs/core_catalog/bindings/db.lm2#L37733)
- [`db\sql\busy_handler`](../../docs/core_catalog/bindings/db.lm2#L37773)
- [`db\sql\busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L37774) — Задать время ожидания занятой базы данных.
- [`db\sql\compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L37807)
- [`db\sql\compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L37808)
- [`db\sql\config`](../../docs/core_catalog/bindings/db.lm2#L37811) — Настроить библиотеку SQLite.
- [`db\sql\db_config`](../../docs/core_catalog/bindings/db.lm2#L37826) — Настроить соединения с базой данных.
- [`db\sql\setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L38001) — Задать время ожидания `Setlk`.

### Сведения о соединении и ресурсах

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `conninfo`, `pghost`, `pgport`, `dbName`, `login`, `pwd` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `N`, `zDbName`, `op`, `zDatabase`, `zJournal`, `zWal`, `sock`, `forRead` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQconndefaults`](../../docs/core_catalog/bindings/db.lm2#L37586)
- [`db\sql\PQdb`](../../docs/core_catalog/bindings/db.lm2#L37600)
- [`db\sql\PQgssEncInUse`](../../docs/core_catalog/bindings/db.lm2#L37651)
- [`db\sql\PQhost`](../../docs/core_catalog/bindings/db.lm2#L37652)
- [`db\sql\PQhostaddr`](../../docs/core_catalog/bindings/db.lm2#L37653)
- [`db\sql\PQpass`](../../docs/core_catalog/bindings/db.lm2#L37673)
- [`db\sql\PQping`](../../docs/core_catalog/bindings/db.lm2#L37674)
- [`db\sql\PQport`](../../docs/core_catalog/bindings/db.lm2#L37678)
- [`db\sql\PQprotocolVersion`](../../docs/core_catalog/bindings/db.lm2#L37682)
- [`db\sql\PQserverVersion`](../../docs/core_catalog/bindings/db.lm2#L37712)
- [`db\sql\PQsetdbLogin`](../../docs/core_catalog/bindings/db.lm2#L37725)
- [`db\sql\PQsocket`](../../docs/core_catalog/bindings/db.lm2#L37728)
- [`db\sql\PQsocketPoll`](../../docs/core_catalog/bindings/db.lm2#L37729)
- [`db\sql\PQstatus`](../../docs/core_catalog/bindings/db.lm2#L37734)
- [`db\sql\PQtty`](../../docs/core_catalog/bindings/db.lm2#L37737)
- [`db\sql\PQuser`](../../docs/core_catalog/bindings/db.lm2#L37740)
- [`db\sql\dbd_check_conn`](../../docs/core_catalog/bindings/db.lm2#L37835)
- [`db\sql\dbd_set_dbname`](../../docs/core_catalog/bindings/db.lm2#L37862)
- [`db\sql\context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L37812) — Получить соединение с базой данных из контекста SQL-функции.
- [`db\sql\create_filename`](../../docs/core_catalog/bindings/db.lm2#L37816) — Создавать и освобождать имена файлов VFS.
- [`db\sql\db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L37825) — Сбросить кеши на диск в ходе транзакции.
- [`db\sql\db_filename`](../../docs/core_catalog/bindings/db.lm2#L37827) — Получить имя файла для соединения с базой данных.
- [`db\sql\db_handle`](../../docs/core_catalog/bindings/db.lm2#L37828) — Получить дескриптор базы данных подготовленного SQL-запроса.
- [`db\sql\db_mutex`](../../docs/core_catalog/bindings/db.lm2#L37829) — Получить mutex соединения с базой данных.
- [`db\sql\db_name`](../../docs/core_catalog/bindings/db.lm2#L37830) — Получить имя схемы для соединения с базой данных.
- [`db\sql\db_readonly`](../../docs/core_catalog/bindings/db.lm2#L37831) — Проверить, открыта ли база данных только для чтения.
- [`db\sql\db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L37832) — Освободить память, используемую соединением с базой данных.
- [`db\sql\db_status`](../../docs/core_catalog/bindings/db.lm2#L37833)
- [`db\sql\db_status64`](../../docs/core_catalog/bindings/db.lm2#L37834)
- [`db\sql\enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L37871) — Включить или выключить общий кеш страниц.
- [`db\sql\filename_database`](../../docs/core_catalog/bindings/db.lm2#L37883) — Преобразовывать имена файлов.
- [`db\sql\filename_journal`](../../docs/core_catalog/bindings/db.lm2#L37884)
- [`db\sql\filename_wal`](../../docs/core_catalog/bindings/db.lm2#L37885)
- [`db\sql\free_filename`](../../docs/core_catalog/bindings/db.lm2#L37888)
- [`db\sql\hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L37895)
- [`db\sql\limit`](../../docs/core_catalog/bindings/db.lm2#L37906) — Настройка ограничений во время выполнения.
- [`db\sql\soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L38010)
- [`db\sql\soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L38011) — Ограничить размер кучи.
- [`db\sql\uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L38114)
- [`db\sql\uri_int64`](../../docs/core_catalog/bindings/db.lm2#L38115)
- [`db\sql\uri_key`](../../docs/core_catalog/bindings/db.lm2#L38116)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
