# Diagnostics and resources

Diagnostics and resources — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db`, `handle` | The open database connection on which the operation runs. |
| `driver` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `conn`, `db`, `cancelConn`, `errnum`, `errcode`, `zErrMsg` | A connection/cancellation object and operation diagnostics. errbuf with errbufsize provides storage for cancellation-error text. |
| `op`, `pCurrent`, `pHighwater`, `resetFlag`, `status`, `verbosity`, `show_context` | A metric code, current/peak result locations and a peak-reset flag; verbosity/show_context selects message detail. |

- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1798)
- [`db\sql\PQcancelStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1870)
- [`db\sql\PQerrorMessage`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2291)
- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3072)
- [`db\sql\PQresStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3259)
- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3602)
- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3615)
- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3642)
- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3656)
- [`db\sql\apr_dbd_error`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4131)
- [`db\sql\sqlite3_errcode`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4632) — Error Codes And Messages
- [`db\sql\sqlite3_errmsg`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4644)
- [`db\sql\sqlite3_errmsg16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4656)
- [`db\sql\sqlite3_error_offset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4668)
- [`db\sql\sqlite3_errstr`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4680)
- [`db\sql\sqlite3_extended_errcode`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4732)
- [`db\sql\sqlite3_set_errmsg`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5965) — Set Error Code And Message
- [`db\sql\sqlite3_status`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6122) — SQLite Runtime Status
- [`db\sql\sqlite3_status64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6137)
- [`db\sql\sqlite3_str_errcode`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6325) — Status Of A Dynamic String

### Cancellation and query completion

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conn`, `cancelConn`, `cancel`, `errbuf`, `errbufsize` | A connection/cancellation object and operation diagnostics. errbuf with errbufsize provides storage for cancellation-error text. |

- [`db\sql\PQcancel`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1760)
- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1774)
- [`db\sql\PQcancelCreate`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1786)
- [`db\sql\PQcancelFinish`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1810)
- [`db\sql\PQcancelPoll`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1822)
- [`db\sql\PQcancelSocket`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1846)
- [`db\sql\PQcancelStart`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1858)
- [`db\sql\PQconsumeInput`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2118)
- [`db\sql\PQflush`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2490)
- [`db\sql\PQfreeCancel`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2559)
- [`db\sql\PQrequestCancel`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3247)
- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3462)
- [`db\sql\sqlite3_interrupt`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4935) — Interrupt A Long-Running Query
- [`db\sql\sqlite3_is_interrupted`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4947)

### Memory and allocators

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `varargs`, `arg4`, `ptr`, `resetFlag` | For sqlite3_malloc, arg1 is a size; for free, an address; for realloc, arg1/arg2 is the address and new size. Printf variants use their signature’s format, buffer and value positions. |

- [`db\sql\PQfreemem`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2571)
- [`db\sql\sqlite3_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4820)
- [`db\sql\sqlite3_free_table`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4844)
- [`db\sql\sqlite3_malloc`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5052) — Memory Allocation Subsystem
- [`db\sql\sqlite3_malloc64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5064)
- [`db\sql\sqlite3_memory_alarm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5076)
- [`db\sql\sqlite3_memory_highwater`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5090)
- [`db\sql\sqlite3_memory_used`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5102) — Memory Allocator Statistics
- [`db\sql\sqlite3_mprintf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5113) — Formatted String Printing Functions
- [`db\sql\sqlite3_mutex_alloc`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5138) — Mutexes
- [`db\sql\sqlite3_mutex_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5162)
- [`db\sql\sqlite3_realloc`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5520)
- [`db\sql\sqlite3_realloc64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5533)
- [`db\sql\sqlite3_release_memory`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3231) — Attempt To Free Heap Memory
- [`db\sql\sqlite3_snprintf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6072)
- [`db\sql\sqlite3_str_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6349)
- [`db\sql\sqlite3_vmprintf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6974)
- [`db\sql\sqlite3_vsnprintf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6987)

### File subsystem and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `zDbName`, `op`, `arg4` | For sqlite3_file_control, arg1 is the connection, zDbName the database, op the control operation and arg4 its data. Mutex methods take a mutex as arg1; sqlite3_sleep takes milliseconds. |

- [`db\sql\sqlite3_file_control`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4757) — Low-Level Control Of Database Files
- [`db\sql\sqlite3_mutex_enter`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5150)
- [`db\sql\sqlite3_mutex_held`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5174)
- [`db\sql\sqlite3_mutex_leave`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5186)
- [`db\sql\sqlite3_mutex_notheld`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5198)
- [`db\sql\sqlite3_mutex_try`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5210)
- [`db\sql\sqlite3_sleep`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3250) — Suspend Execution For A Short Time

### Preparing, describing and executing queries

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `conn`, `db` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `statement`, `sql`, `pStmt`, `zSql` | SQL text and a prepared statement. SQLite prepare receives nByte bytes, returns the statement through ppStmt and points pzTail at remaining text. |
| `res`, `args`, `nrows`, `nargs`, `result_buf`, `result_len`, `result_is_int`, `pazResult` | Query arguments and result storage: affected-row count, result object or a flat SQLite table with its dimensions. |
| `random` | Prepare flags, row callback and its state; errmsg receives error text. Label names an APR prepared query, and random selects result-row access mode. |

- [`db\sql\PQdescribePortal`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2183)
- [`db\sql\PQfn`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2515)
- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3436)
- [`db\sql\apr_dbd_pbquery`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4312)
- [`db\sql\apr_dbd_pbselect`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4329)
- [`db\sql\apr_dbd_pvbquery`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4401)
- [`db\sql\apr_dbd_pvbselect`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4418)
- [`db\sql\apr_dbd_pvquery`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4436)
- [`db\sql\apr_dbd_pvselect`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4453)
- [`db\sql\apr_dbd_select`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4486)
- [`db\sql\sqlite3_complete`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4195) — Determine If An SQL Statement Is Complete
- [`db\sql\sqlite3_complete16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4207)
- [`db\sql\sqlite3_expanded_sql`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4708)
- [`db\sql\sqlite3_expired`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4720)
- [`db\sql\sqlite3_get_table`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4894) — Convenience Routines For Running Queries
- [`db\sql\sqlite3_incomplete`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4923)
- [`db\sql\sqlite3_normalized_sql`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5235)
- [`db\sql\sqlite3_sql`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6110) — Retrieving Statement SQL

### String buffers, encodings and output

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `encoding`, `s`, `N`, `arg2`, `arg3`, `zIn`, `zFormat` | A string/builder and a format/pattern. In sqlite3_str_append, arg1 is the builder, zIn the appended bytes and N their count; glob/like receives a pattern and tested string. |
| `res`, `fout`, `fp`, `fillAlign`, `fieldSep`, `printHeader`, `quiet`, `colWidth` | A query result, output file stream and tabular-print settings: separator, header and column width. |

- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2209)
- [`db\sql\PQdsplen`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2226)
- [`db\sql\PQenv2encoding`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1693)
- [`db\sql\PQmblen`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2898)
- [`db\sql\PQmblenBounded`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2911)
- [`db\sql\PQprint`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3124)
- [`db\sql\PQprintTuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3138)
- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4152)
- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4164)
- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1726)
- [`db\sql\sqlite3_str_append`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6270)
- [`db\sql\sqlite3_str_appendall`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6284)
- [`db\sql\sqlite3_str_appendchar`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6297)
- [`db\sql\sqlite3_str_appendf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6311) — Add Content To A Dynamic String
- [`db\sql\sqlite3_str_finish`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6337) — Finalize A Dynamic String
- [`db\sql\sqlite3_str_length`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6361)
- [`db\sql\sqlite3_str_new`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6373) — Create A New Dynamic String Object
- [`db\sql\sqlite3_str_truncate`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6397)
- [`db\sql\sqlite3_str_vappendf`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6422)
- [`db\sql\sqlite3_strglob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6436) — String Globbing
- [`db\sql\sqlite3_stricmp`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6449) — String Comparison
- [`db\sql\sqlite3_strlike`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6462) — String LIKE Matching
- [`db\sql\sqlite3_strnicmp`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6476)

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

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db` | The open database connection on which the operation runs. |
| `proc`, `data`, `hook`, `xPreUpdate`, `xProfile`, `xAuth`, `xTrace`, `xCallback` | An event handler and its user state. The callback receives update, authorization, tracing or unlock information according to the selected hook. |
| `arg1`, `arg3`, `arg2`, `arg4`, `N`, `flags`, `uMask`, `debug_port` | In SQLite hook operations, arg1 is the connection and later positions hold a callback and its state. flags/uMask selects events; N sets the progress-handler interval. |

- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2155)
- [`db\sql\PQinstanceData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2848)
- [`db\sql\PQnotifies`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2936)
- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3220)
- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3564)
- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3628)
- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3708)
- [`db\sql\PQtrace`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3857)
- [`db\sql\PQuntrace`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3907)
- [`db\sql\sqlite3_get_auxdata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4868) — Function Auxiliary Data
- [`db\sql\sqlite3_get_clientdata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4881) — Database Connection Client Data
- [`db\sql\sqlite3_preupdate_hook`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5436)
- [`db\sql\sqlite3_profile`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5478)
- [`db\sql\sqlite3_progress_handler`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5492)
- [`db\sql\sqlite3_rtree_geometry_callback`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5875)
- [`db\sql\sqlite3_set_authorizer`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5921) — Compile-Time Authorization Callbacks
- [`db\sql\sqlite3_set_auxdata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5935)
- [`db\sql\sqlite3_set_clientdata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5950)
- [`db\sql\sqlite3_trace`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6559)
- [`db\sql\sqlite3_trace_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6573) — SQL Trace Hook
- [`db\sql\sqlite3_unlock_notify`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6614) — Unlock Notification
- [`db\sql\sqlite3_update_hook`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6628) — Data Change Notification Callbacks
- [`db\sql\sqlite3_user_data`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6696) — User Data For Functions

### Protocol, pipelines and transfer mode

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conn`, `res`, `field_num`, `buffer`, `nbytes`, `arg` | A connection and transfer mode; buffer/nbytes supplies a COPY chunk. res/field_num selects a result field to inspect its source table. |

- [`db\sql\PQendcopy`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2267)
- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2279)
- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2440)
- [`db\sql\PQftable`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2596)
- [`db\sql\PQftablecol`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2609)
- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2635)
- [`db\sql\PQisnonblocking`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2873)
- [`db\sql\PQpipelineSync`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3084)
- [`db\sql\PQputnbytes`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3206)
- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3474)
- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3739)

### Serialization, files and transaction state

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `db`, `zSchema`, `type`, `zValue`, `mFlags`, `pData`, `szDb`, `szBuf` | Database schema and its byte representation. szDb is image size, szBuf buffer capacity and piSize receives serialized size; mFlags controls memory use. |

- [`db\sql\sqlite3_autovacuum_pages`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3327) — Autovacuum Compaction Amount Callback
- [`db\sql\sqlite3_database_file_object`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4431) — Database File Corresponding To A Journal
- [`db\sql\sqlite3_deserialize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4589) — Deserialize a database
- [`db\sql\sqlite3_serialize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5906) — Serialize a database
- [`db\sql\sqlite3_txn_state`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6601) — Determine the transaction state of a database
- [`db\sql\sqlite3_win32_set_directory`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7175) — Win32 Specific Interface
- [`db\sql\sqlite3_win32_set_directory16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7188)
- [`db\sql\sqlite3_win32_set_directory8`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7201)

### Passwords and TLS initialization

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `user`, `passwd`, `conn`, `algorithm`, `do_init` | User, password and algorithm for preparing a PostgreSQL password. PQinitSSL uses do_init to control library TLS initialization. |

- [`db\sql\PQchangePassword`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1882)
- [`db\sql\PQencryptPassword`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2239)
- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2252)
- [`db\sql\PQinitSSL`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1707)

### Version, initialization and capabilities

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `arg1`, `arg2`, `arg3`, `op`, `N`, `P`, `zPassPhrase`, `iErrCode` | Operation-specific support arguments: sqlite3_randomness takes a byte count N and buffer P; keyword_check takes text and length; log takes an error code and format. |

- [`db\sql\PQbackendPID`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1736)
- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1714)
- [`db\sql\PQlibVersion`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1720)
- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3235)
- [`db\sql\apr_dbd_get_driver`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4160)
- [`db\sql\apr_dbd_get_name`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4188)
- [`db\sql\apr_dbd_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4218)
- [`db\sql\apr_dbd_name`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4230)
- [`db\sql\apr_dbd_native_handle`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4242)
- [`db\sql\sqlite3_activate_cerod`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3278)
- [`db\sql\sqlite3_global_recover`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3195)
- [`db\sql\sqlite3_initialize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3201) — Initialize The SQLite Library
- [`db\sql\sqlite3_keyword_check`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4959)
- [`db\sql\sqlite3_keyword_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3207) — SQL Keyword Checking
- [`db\sql\sqlite3_keyword_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4972)
- [`db\sql\sqlite3_libversion`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4998)
- [`db\sql\sqlite3_libversion_number`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3213)
- [`db\sql\sqlite3_log`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5038) — Error Logging Interface
- [`db\sql\sqlite3_msize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5126)
- [`db\sql\sqlite3_os_end`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3219)
- [`db\sql\sqlite3_os_init`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3225)
- [`db\sql\sqlite3_preupdate_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5412)
- [`db\sql\sqlite3_preupdate_depth`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5424)
- [`db\sql\sqlite3_preupdate_new`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5450)
- [`db\sql\sqlite3_preupdate_old`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5464)
- [`db\sql\sqlite3_randomness`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5507) — Pseudo-Random Number Generator
- [`db\sql\sqlite3_shutdown`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3244)
- [`db\sql\sqlite3_sourceid`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6099)
- [`db\sql\sqlite3_system_errno`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6490) — Low-level system error code
- [`db\sql\sqlite3_test_control`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6522) — Testing Interface
- [`db\sql\sqlite3_thread_cleanup`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3265)
- [`db\sql\sqlite3_threadsafe`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3270) — Test To See If The Library Is Threadsafe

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
