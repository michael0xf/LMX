# Connections and options

Connections and options — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L30562) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L26258) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L27009) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-connection"></a>
## Connections and options

Open a connection with database options, then configure encoding, limits and callbacks. Close it after dependent statements and results have been released.

### Opening and closing connections

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `filename`, `ppDb`, `conninfo`, `params`, `flags`, `zVfs` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `arg1` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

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
- [`db\sql\close`](../../docs/core_catalog/bindings/db.lm2#L37781) — Closing A Database Connection
- [`db\sql\close_v2`](../../docs/core_catalog/bindings/db.lm2#L37782)
- [`db\sql\open`](../../docs/core_catalog/bindings/db.lm2#L37941)
- [`db\sql\open16`](../../docs/core_catalog/bindings/db.lm2#L37942)
- [`db\sql\open_v2`](../../docs/core_catalog/bindings/db.lm2#L37943)

### Connection and access settings

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conninfo`, `connOptions`, `flags` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `ms`, `varargs`, `encoding`, `op`, `N` | A timeout, encoding, option code or a particular database/file. For socket waiting, forRead/forWrite selects events and end_time sets the deadline. |
| `arg1`, `arg2`, `arg3` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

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
- [`db\sql\busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L37774) — Set A Busy Timeout
- [`db\sql\compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L37807)
- [`db\sql\compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L37808)
- [`db\sql\config`](../../docs/core_catalog/bindings/db.lm2#L37811) — Configuring The SQLite Library
- [`db\sql\db_config`](../../docs/core_catalog/bindings/db.lm2#L37826) — Configure database connections
- [`db\sql\setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L38001) — Set the Setlk Timeout

### Connection and resource information

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `conninfo`, `pghost`, `pgport`, `dbName`, `login`, `pwd` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `N`, `zDbName`, `op`, `zDatabase`, `zJournal`, `zWal`, `sock`, `forRead` | A timeout, encoding, option code or a particular database/file. For socket waiting, forRead/forWrite selects events and end_time sets the deadline. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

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
- [`db\sql\context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L37812) — Database Connection For Functions
- [`db\sql\create_filename`](../../docs/core_catalog/bindings/db.lm2#L37816) — Create and Destroy VFS Filenames
- [`db\sql\db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L37825) — Flush caches to disk mid-transaction
- [`db\sql\db_filename`](../../docs/core_catalog/bindings/db.lm2#L37827) — Return The Filename For A Database Connection
- [`db\sql\db_handle`](../../docs/core_catalog/bindings/db.lm2#L37828) — Find The Database Handle Of A Prepared Statement
- [`db\sql\db_mutex`](../../docs/core_catalog/bindings/db.lm2#L37829) — Retrieve the mutex for a database connection
- [`db\sql\db_name`](../../docs/core_catalog/bindings/db.lm2#L37830) — Return The Schema Name For A Database Connection
- [`db\sql\db_readonly`](../../docs/core_catalog/bindings/db.lm2#L37831) — Determine if a database is read-only
- [`db\sql\db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L37832) — Free Memory Used By A Database Connection
- [`db\sql\db_status`](../../docs/core_catalog/bindings/db.lm2#L37833)
- [`db\sql\db_status64`](../../docs/core_catalog/bindings/db.lm2#L37834)
- [`db\sql\enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L37871) — Enable Or Disable Shared Pager Cache
- [`db\sql\filename_database`](../../docs/core_catalog/bindings/db.lm2#L37883) — Translate filenames
- [`db\sql\filename_journal`](../../docs/core_catalog/bindings/db.lm2#L37884)
- [`db\sql\filename_wal`](../../docs/core_catalog/bindings/db.lm2#L37885)
- [`db\sql\free_filename`](../../docs/core_catalog/bindings/db.lm2#L37888)
- [`db\sql\hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L37895)
- [`db\sql\limit`](../../docs/core_catalog/bindings/db.lm2#L37906) — Run-time Limits
- [`db\sql\soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L38010)
- [`db\sql\soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L38011) — Impose A Limit On Heap Size
- [`db\sql\uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L38114)
- [`db\sql\uri_int64`](../../docs/core_catalog/bindings/db.lm2#L38115)
- [`db\sql\uri_key`](../../docs/core_catalog/bindings/db.lm2#L38116)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
