# Diagnostics and resources

Diagnostics and resources — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-diagnostics"></a>
## Diagnostics and resources

Read error codes and messages from the object that performed the operation. Query cancellation, resource settings and version information complement diagnostics; still check the result of the call itself.

### Codes, messages and status

- `db\sql\PQcancelErrorMessage`
- `db\sql\PQcancelStatus`
- `db\sql\PQerrorMessage`
- `db\sql\PQpipelineStatus`
- `db\sql\PQresStatus`
- `db\sql\PQsetErrorContextVisibility`
- `db\sql\PQsetErrorVerbosity`
- `db\sql\PQsetNoticeProcessor`
- `db\sql\PQsetNoticeReceiver`
- `db\sql\apr_dbd_error`
- `db\sql\sqlite3_errcode` — Error Codes And Messages
- `db\sql\sqlite3_errmsg`
- `db\sql\sqlite3_errmsg16`
- `db\sql\sqlite3_error_offset`
- `db\sql\sqlite3_errstr`
- `db\sql\sqlite3_extended_errcode`
- `db\sql\sqlite3_set_errmsg` — Set Error Code And Message
- `db\sql\sqlite3_status` — SQLite Runtime Status
- `db\sql\sqlite3_status64`
- `db\sql\sqlite3_str_errcode` — Status Of A Dynamic String

### Cancellation and query completion

- `db\sql\PQcancel`
- `db\sql\PQcancelBlocking`
- `db\sql\PQcancelCreate`
- `db\sql\PQcancelFinish`
- `db\sql\PQcancelPoll`
- `db\sql\PQcancelSocket`
- `db\sql\PQcancelStart`
- `db\sql\PQconsumeInput`
- `db\sql\PQflush`
- `db\sql\PQfreeCancel`
- `db\sql\PQrequestCancel`
- `db\sql\PQsendFlushRequest`
- `db\sql\sqlite3_interrupt` — Interrupt A Long-Running Query
- `db\sql\sqlite3_is_interrupted`

### Memory and allocators

- `db\sql\PQfreemem`
- `db\sql\sqlite3_free`
- `db\sql\sqlite3_free_table`
- `db\sql\sqlite3_malloc` — Memory Allocation Subsystem
- `db\sql\sqlite3_malloc64`
- `db\sql\sqlite3_memory_alarm`
- `db\sql\sqlite3_memory_highwater`
- `db\sql\sqlite3_memory_used` — Memory Allocator Statistics
- `db\sql\sqlite3_mprintf` — Formatted String Printing Functions
- `db\sql\sqlite3_mutex_alloc` — Mutexes
- `db\sql\sqlite3_mutex_free`
- `db\sql\sqlite3_realloc`
- `db\sql\sqlite3_realloc64`
- `db\sql\sqlite3_release_memory` — Attempt To Free Heap Memory
- `db\sql\sqlite3_snprintf`
- `db\sql\sqlite3_str_free`
- `db\sql\sqlite3_vmprintf`
- `db\sql\sqlite3_vsnprintf`

### File subsystem and synchronization

- `db\sql\sqlite3_file_control` — Low-Level Control Of Database Files
- `db\sql\sqlite3_mutex_enter`
- `db\sql\sqlite3_mutex_held`
- `db\sql\sqlite3_mutex_leave`
- `db\sql\sqlite3_mutex_notheld`
- `db\sql\sqlite3_mutex_try`
- `db\sql\sqlite3_sleep` — Suspend Execution For A Short Time

### Preparing, describing and executing queries

- `db\sql\PQdescribePortal`
- `db\sql\PQfn`
- `db\sql\PQsendDescribePortal`
- `db\sql\apr_dbd_pbquery`
- `db\sql\apr_dbd_pbselect`
- `db\sql\apr_dbd_pvbquery`
- `db\sql\apr_dbd_pvbselect`
- `db\sql\apr_dbd_pvquery`
- `db\sql\apr_dbd_pvselect`
- `db\sql\apr_dbd_select`
- `db\sql\sqlite3_complete` — Determine If An SQL Statement Is Complete
- `db\sql\sqlite3_complete16`
- `db\sql\sqlite3_expanded_sql`
- `db\sql\sqlite3_expired`
- `db\sql\sqlite3_get_table` — Convenience Routines For Running Queries
- `db\sql\sqlite3_incomplete`
- `db\sql\sqlite3_normalized_sql`
- `db\sql\sqlite3_sql` — Retrieving Statement SQL

### String buffers, encodings and output

- `db\sql\PQdisplayTuples`
- `db\sql\PQdsplen`
- `db\sql\PQenv2encoding`
- `db\sql\PQmblen`
- `db\sql\PQmblenBounded`
- `db\sql\PQprint`
- `db\sql\PQprintTuples`
- `db\sql\pg_char_to_encoding`
- `db\sql\pg_encoding_to_char`
- `db\sql\pg_valid_server_encoding_id`
- `db\sql\sqlite3_str_append`
- `db\sql\sqlite3_str_appendall`
- `db\sql\sqlite3_str_appendchar`
- `db\sql\sqlite3_str_appendf` — Add Content To A Dynamic String
- `db\sql\sqlite3_str_finish` — Finalize A Dynamic String
- `db\sql\sqlite3_str_length`
- `db\sql\sqlite3_str_new` — Create A New Dynamic String Object
- `db\sql\sqlite3_str_truncate`
- `db\sql\sqlite3_str_vappendf`
- `db\sql\sqlite3_strglob` — String Globbing
- `db\sql\sqlite3_stricmp` — String Comparison
- `db\sql\sqlite3_strlike` — String LIKE Matching
- `db\sql\sqlite3_strnicmp`

<a id="example-capi_167abcbd36f69441"></a>
#### Example: `db\sql\PQmblen`

Measure the UTF-8 byte length of the euro sign at the start of an admitted string.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_postgresql_postgresql_libpq\capi_167abcbd36f69441(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_s` | A readable NUL-terminated UTF-8 string beginning with bytes E2 82 AC for U+20AC. |
| `arg_encoding` | `6` — The pinned PostgreSQL encoding identifier PG_UTF8. |

Conditions of this example:

- Supply a valid complete UTF-8 character. PQmblen is a length helper, not a complete string validator.
- The helper borrows the input string and retains no pointer.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx#L66)

### Callbacks, user data and tracing

- `db\sql\PQdefaultAuthDataHook`
- `db\sql\PQinstanceData`
- `db\sql\PQnotifies`
- `db\sql\PQregisterEventProc`
- `db\sql\PQsetAuthDataHook`
- `db\sql\PQsetInstanceData`
- `db\sql\PQsetTraceFlags`
- `db\sql\PQtrace`
- `db\sql\PQuntrace`
- `db\sql\sqlite3_get_auxdata` — Function Auxiliary Data
- `db\sql\sqlite3_get_clientdata` — Database Connection Client Data
- `db\sql\sqlite3_preupdate_hook`
- `db\sql\sqlite3_profile`
- `db\sql\sqlite3_progress_handler`
- `db\sql\sqlite3_rtree_geometry_callback`
- `db\sql\sqlite3_set_authorizer` — Compile-Time Authorization Callbacks
- `db\sql\sqlite3_set_auxdata`
- `db\sql\sqlite3_set_clientdata`
- `db\sql\sqlite3_trace`
- `db\sql\sqlite3_trace_v2` — SQL Trace Hook
- `db\sql\sqlite3_unlock_notify` — Unlock Notification
- `db\sql\sqlite3_update_hook` — Data Change Notification Callbacks
- `db\sql\sqlite3_user_data` — User Data For Functions

### Protocol, pipelines and transfer mode

- `db\sql\PQendcopy`
- `db\sql\PQenterPipelineMode`
- `db\sql\PQexitPipelineMode`
- `db\sql\PQftable`
- `db\sql\PQftablecol`
- `db\sql\PQfullProtocolVersion`
- `db\sql\PQisnonblocking`
- `db\sql\PQpipelineSync`
- `db\sql\PQputnbytes`
- `db\sql\PQsendPipelineSync`
- `db\sql\PQsetnonblocking`

### Serialization, files and transaction state

- `db\sql\sqlite3_autovacuum_pages` — Autovacuum Compaction Amount Callback
- `db\sql\sqlite3_database_file_object` — Database File Corresponding To A Journal
- `db\sql\sqlite3_deserialize` — Deserialize a database
- `db\sql\sqlite3_serialize` — Serialize a database
- `db\sql\sqlite3_txn_state` — Determine the transaction state of a database
- `db\sql\sqlite3_win32_set_directory` — Win32 Specific Interface
- `db\sql\sqlite3_win32_set_directory16`
- `db\sql\sqlite3_win32_set_directory8`

### Passwords and TLS initialization

- `db\sql\PQchangePassword`
- `db\sql\PQencryptPassword`
- `db\sql\PQencryptPasswordConn`
- `db\sql\PQinitSSL`

### Version, initialization and capabilities

- `db\sql\PQbackendPID`
- `db\sql\PQisthreadsafe`
- `db\sql\PQlibVersion`
- `db\sql\PQregisterThreadLock`
- `db\sql\apr_dbd_get_driver`
- `db\sql\apr_dbd_get_name`
- `db\sql\apr_dbd_init`
- `db\sql\apr_dbd_name`
- `db\sql\apr_dbd_native_handle`
- `db\sql\sqlite3_activate_cerod`
- `db\sql\sqlite3_global_recover`
- `db\sql\sqlite3_initialize` — Initialize The SQLite Library
- `db\sql\sqlite3_keyword_check`
- `db\sql\sqlite3_keyword_count` — SQL Keyword Checking
- `db\sql\sqlite3_keyword_name`
- `db\sql\sqlite3_libversion`
- `db\sql\sqlite3_libversion_number`
- `db\sql\sqlite3_log` — Error Logging Interface
- `db\sql\sqlite3_msize`
- `db\sql\sqlite3_os_end`
- `db\sql\sqlite3_os_init`
- `db\sql\sqlite3_preupdate_count`
- `db\sql\sqlite3_preupdate_depth`
- `db\sql\sqlite3_preupdate_new`
- `db\sql\sqlite3_preupdate_old`
- `db\sql\sqlite3_randomness` — Pseudo-Random Number Generator
- `db\sql\sqlite3_shutdown`
- `db\sql\sqlite3_sourceid`
- `db\sql\sqlite3_system_errno` — Low-level system error code
- `db\sql\sqlite3_test_control` — Testing Interface
- `db\sql\sqlite3_thread_cleanup`
- `db\sql\sqlite3_threadsafe` — Test To See If The Library Is Threadsafe

<a id="example-capi_606884d65faa1050"></a>
#### Example: `db\sql\sqlite3_libversion_number`

Read the exact version number of this SQLite snapshot.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_606884d65faa1050\invoke()
```

The example check expects: `3054001`.

[LMX example](../../docs/core_catalog/bindings/base_sqlite3.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/base_sqlite3.help.lmx#L56)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
