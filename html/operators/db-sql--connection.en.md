# Connections and options

Connections and options — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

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
- `db\sql\sqlite3_close` — Closing A Database Connection
- `db\sql\sqlite3_close_v2`
- `db\sql\sqlite3_open`
- `db\sql\sqlite3_open16`
- `db\sql\sqlite3_open_v2`

### Connection and access settings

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
- `db\sql\sqlite3_busy_timeout` — Set A Busy Timeout
- `db\sql\sqlite3_compileoption_get`
- `db\sql\sqlite3_compileoption_used`
- `db\sql\sqlite3_config` — Configuring The SQLite Library
- `db\sql\sqlite3_db_config` — Configure database connections
- `db\sql\sqlite3_setlk_timeout` — Set the Setlk Timeout

### Connection and resource information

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
- `db\sql\sqlite3_context_db_handle` — Database Connection For Functions
- `db\sql\sqlite3_create_filename` — Create and Destroy VFS Filenames
- `db\sql\sqlite3_db_cacheflush` — Flush caches to disk mid-transaction
- `db\sql\sqlite3_db_filename` — Return The Filename For A Database Connection
- `db\sql\sqlite3_db_handle` — Find The Database Handle Of A Prepared Statement
- `db\sql\sqlite3_db_mutex` — Retrieve the mutex for a database connection
- `db\sql\sqlite3_db_name` — Return The Schema Name For A Database Connection
- `db\sql\sqlite3_db_readonly` — Determine if a database is read-only
- `db\sql\sqlite3_db_release_memory` — Free Memory Used By A Database Connection
- `db\sql\sqlite3_db_status`
- `db\sql\sqlite3_db_status64`
- `db\sql\sqlite3_enable_shared_cache` — Enable Or Disable Shared Pager Cache
- `db\sql\sqlite3_filename_database` — Translate filenames
- `db\sql\sqlite3_filename_journal`
- `db\sql\sqlite3_filename_wal`
- `db\sql\sqlite3_free_filename`
- `db\sql\sqlite3_hard_heap_limit64`
- `db\sql\sqlite3_limit` — Run-time Limits
- `db\sql\sqlite3_soft_heap_limit`
- `db\sql\sqlite3_soft_heap_limit64` — Impose A Limit On Heap Size
- `db\sql\sqlite3_uri_boolean`
- `db\sql\sqlite3_uri_int64`
- `db\sql\sqlite3_uri_key`

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
