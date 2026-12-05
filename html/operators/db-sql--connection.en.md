# Connections and options

Connections and options — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L27482) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L23622) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L24309) | PostgreSQL connections, SQL queries and result access. |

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
- [`db\sql\close`](../../docs/core_catalog/bindings/db.lm2#L29682) — Closing A Database Connection
- [`db\sql\close_v2`](../../docs/core_catalog/bindings/db.lm2#L29687)
- [`db\sql\open`](../../docs/core_catalog/bindings/db.lm2#L30285)
- [`db\sql\open16`](../../docs/core_catalog/bindings/db.lm2#L30290)
- [`db\sql\open_v2`](../../docs/core_catalog/bindings/db.lm2#L29260)

### Connection and access settings

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conninfo`, `connOptions`, `flags` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `ms`, `varargs`, `encoding`, `op`, `N` | A timeout, encoding, option code or a particular database/file. For socket waiting, forRead/forWrite selects events and end_time sets the deadline. |
| `arg1`, `arg2`, `arg3` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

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
- [`db\sql\busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L27970) — Set A Busy Timeout
- [`db\sql\compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L27488)
- [`db\sql\compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L30612)
- [`db\sql\config`](../../docs/core_catalog/bindings/db.lm2#L27530) — Configuring The SQLite Library
- [`db\sql\db_config`](../../docs/core_catalog/bindings/db.lm2#L28087) — Configure database connections
- [`db\sql\setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L28184) — Set the Setlk Timeout

### Connection and resource information

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `conninfo`, `pghost`, `pgport`, `dbName`, `login`, `pwd` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `N`, `zDbName`, `op`, `zDatabase`, `zJournal`, `zWal`, `sock`, `forRead` | A timeout, encoding, option code or a particular database/file. For socket waiting, forRead/forWrite selects events and end_time sets the deadline. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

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
- [`db\sql\context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29692) — Database Connection For Functions
- [`db\sql\create_filename`](../../docs/core_catalog/bindings/db.lm2#L29481) — Create and Destroy VFS Filenames
- [`db\sql\db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L29702) — Flush caches to disk mid-transaction
- [`db\sql\db_filename`](../../docs/core_catalog/bindings/db.lm2#L30174) — Return The Filename For A Database Connection
- [`db\sql\db_handle`](../../docs/core_catalog/bindings/db.lm2#L29707) — Find The Database Handle Of A Prepared Statement
- [`db\sql\db_mutex`](../../docs/core_catalog/bindings/db.lm2#L29712) — Retrieve the mutex for a database connection
- [`db\sql\db_name`](../../docs/core_catalog/bindings/db.lm2#L28014) — Return The Schema Name For A Database Connection
- [`db\sql\db_readonly`](../../docs/core_catalog/bindings/db.lm2#L30179) — Determine if a database is read-only
- [`db\sql\db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L29717) — Free Memory Used By A Database Connection
- [`db\sql\db_status`](../../docs/core_catalog/bindings/db.lm2#L28686)
- [`db\sql\db_status64`](../../docs/core_catalog/bindings/db.lm2#L28672)
- [`db\sql\enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L30647) — Enable Or Disable Shared Pager Cache
- [`db\sql\filename_database`](../../docs/core_catalog/bindings/db.lm2#L29616) — Translate filenames
- [`db\sql\filename_journal`](../../docs/core_catalog/bindings/db.lm2#L29621)
- [`db\sql\filename_wal`](../../docs/core_catalog/bindings/db.lm2#L29626)
- [`db\sql\free_filename`](../../docs/core_catalog/bindings/db.lm2#L29631)
- [`db\sql\hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L29601)
- [`db\sql\limit`](../../docs/core_catalog/bindings/db.lm2#L28172) — Run-time Limits
- [`db\sql\soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L30641)
- [`db\sql\soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L29606) — Impose A Limit On Heap Size
- [`db\sql\uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L27747)
- [`db\sql\uri_int64`](../../docs/core_catalog/bindings/db.lm2#L27760)
- [`db\sql\uri_key`](../../docs/core_catalog/bindings/db.lm2#L27722)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
