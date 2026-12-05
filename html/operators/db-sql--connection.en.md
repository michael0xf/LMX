# Connections and options

Connections and options — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | PostgreSQL connections, SQL queries and result access. |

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
- [`db\sql\sqlite3_close`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3833) — Closing A Database Connection
- [`db\sql\sqlite3_close_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3845)
- [`db\sql\sqlite3_open`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5247)
- [`db\sql\sqlite3_open16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5260)
- [`db\sql\sqlite3_open_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5273)

### Connection and access settings

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conninfo`, `connOptions`, `flags` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `ms`, `varargs`, `encoding`, `op`, `N` | A timeout, encoding, option code or a particular database/file. For socket waiting, forRead/forWrite selects events and end_time sets the deadline. |
| `arg1`, `arg2`, `arg3` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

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
- [`db\sql\sqlite3_busy_timeout`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3737) — Set A Busy Timeout
- [`db\sql\sqlite3_compileoption_get`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4171)
- [`db\sql\sqlite3_compileoption_used`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4183)
- [`db\sql\sqlite3_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4219) — Configuring The SQLite Library
- [`db\sql\sqlite3_db_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4455) — Configure database connections
- [`db\sql\sqlite3_setlk_timeout`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5992) — Set the Setlk Timeout

### Connection and resource information

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `conninfo`, `pghost`, `pgport`, `dbName`, `login`, `pwd` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `N`, `zDbName`, `op`, `zDatabase`, `zJournal`, `zWal`, `sock`, `forRead` | A timeout, encoding, option code or a particular database/file. For socket waiting, forRead/forWrite selects events and end_time sets the deadline. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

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
- [`db\sql\sqlite3_context_db_handle`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4232) — Database Connection For Functions
- [`db\sql\sqlite3_create_filename`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4293) — Create and Destroy VFS Filenames
- [`db\sql\sqlite3_db_cacheflush`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4443) — Flush caches to disk mid-transaction
- [`db\sql\sqlite3_db_filename`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4469) — Return The Filename For A Database Connection
- [`db\sql\sqlite3_db_handle`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4482) — Find The Database Handle Of A Prepared Statement
- [`db\sql\sqlite3_db_mutex`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4494) — Retrieve the mutex for a database connection
- [`db\sql\sqlite3_db_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4506) — Return The Schema Name For A Database Connection
- [`db\sql\sqlite3_db_readonly`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4519) — Determine if a database is read-only
- [`db\sql\sqlite3_db_release_memory`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4532) — Free Memory Used By A Database Connection
- [`db\sql\sqlite3_db_status`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4544)
- [`db\sql\sqlite3_db_status64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4560)
- [`db\sql\sqlite3_enable_shared_cache`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3187) — Enable Or Disable Shared Pager Cache
- [`db\sql\sqlite3_filename_database`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4772) — Translate filenames
- [`db\sql\sqlite3_filename_journal`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4784)
- [`db\sql\sqlite3_filename_wal`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4796)
- [`db\sql\sqlite3_free_filename`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4832)
- [`db\sql\sqlite3_hard_heap_limit64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4911)
- [`db\sql\sqlite3_limit`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5009) — Run-time Limits
- [`db\sql\sqlite3_soft_heap_limit`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3258)
- [`db\sql\sqlite3_soft_heap_limit64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6087) — Impose A Limit On Heap Size
- [`db\sql\sqlite3_uri_boolean`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6642)
- [`db\sql\sqlite3_uri_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6656)
- [`db\sql\sqlite3_uri_key`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6670)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
