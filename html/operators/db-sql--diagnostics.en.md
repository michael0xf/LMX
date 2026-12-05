# Diagnostics and resources

Diagnostics and resources — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L27482) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L23622) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L24309) | PostgreSQL connections, SQL queries and result access. |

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

- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L25193)
- [`db\sql\PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L25223)
- [`db\sql\PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L25293)
- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L25378)
- [`db\sql\PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L25167)
- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L24763)
- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L24785)
- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L24706)
- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L24711)
- [`db\sql\dbd_error`](../../docs/core_catalog/bindings/db.lm2#L23630)
- [`db\sql\errcode`](../../docs/core_catalog/bindings/db.lm2#L30126) — Error Codes And Messages
- [`db\sql\errmsg`](../../docs/core_catalog/bindings/db.lm2#L29722)
- [`db\sql\errmsg16`](../../docs/core_catalog/bindings/db.lm2#L29727)
- [`db\sql\error_offset`](../../docs/core_catalog/bindings/db.lm2#L30131)
- [`db\sql\errstr`](../../docs/core_catalog/bindings/db.lm2#L27498)
- [`db\sql\extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L30136)
- [`db\sql\set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L28412) — Set Error Code And Message
- [`db\sql\status`](../../docs/core_catalog/bindings/db.lm2#L27634) — SQLite Runtime Status
- [`db\sql\status64`](../../docs/core_catalog/bindings/db.lm2#L27639)
- [`db\sql\str_errcode`](../../docs/core_catalog/bindings/db.lm2#L29852) — Status Of A Dynamic String

### Cancellation and query completion

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conn`, `cancelConn`, `cancel`, `errbuf`, `errbufsize` | A connection/cancellation object and operation diagnostics. errbuf with errbufsize provides storage for cancellation-error text. |

- [`db\sql\PQcancel`](../../docs/core_catalog/bindings/db.lm2#L24837)
- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L25188)
- [`db\sql\PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L25238)
- [`db\sql\PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L25198)
- [`db\sql\PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L25203)
- [`db\sql\PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L25213)
- [`db\sql\PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L25218)
- [`db\sql\PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L25273)
- [`db\sql\PQflush`](../../docs/core_catalog/bindings/db.lm2#L25308)
- [`db\sql\PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L25178)
- [`db\sql\PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L25398)
- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L25418)
- [`db\sql\interrupt`](../../docs/core_catalog/bindings/db.lm2#L29747) — Interrupt A Long-Running Query
- [`db\sql\is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L29752)

### Memory and allocators

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `varargs`, `arg4`, `ptr`, `resetFlag` | For sqlite3_malloc, arg1 is a size; for free, an address; for realloc, arg1/arg2 is the address and new size. Printf variants use their signature’s format, buffer and value positions. |

- [`db\sql\PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L25765)
- [`db\sql\free`](../../docs/core_catalog/bindings/db.lm2#L29737)
- [`db\sql\free_table`](../../docs/core_catalog/bindings/db.lm2#L30571)
- [`db\sql\malloc`](../../docs/core_catalog/bindings/db.lm2#L27503) — Memory Allocation Subsystem
- [`db\sql\malloc64`](../../docs/core_catalog/bindings/db.lm2#L29636)
- [`db\sql\memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L27710)
- [`db\sql\memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L27518)
- [`db\sql\memory_used`](../../docs/core_catalog/bindings/db.lm2#L29569) — Memory Allocator Statistics
- [`db\sql\mprintf`](../../docs/core_catalog/bindings/db.lm2#L27772) — Formatted String Printing Functions
- [`db\sql\mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L27508) — Mutexes
- [`db\sql\mutex_free`](../../docs/core_catalog/bindings/db.lm2#L29772)
- [`db\sql\realloc`](../../docs/core_catalog/bindings/db.lm2#L27877)
- [`db\sql\realloc64`](../../docs/core_catalog/bindings/db.lm2#L28944)
- [`db\sql\release_memory`](../../docs/core_catalog/bindings/db.lm2#L30649) — Attempt To Free Heap Memory
- [`db\sql\snprintf`](../../docs/core_catalog/bindings/db.lm2#L27620)
- [`db\sql\str_free`](../../docs/core_catalog/bindings/db.lm2#L29862)
- [`db\sql\vmprintf`](../../docs/core_catalog/bindings/db.lm2#L29506)
- [`db\sql\vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L27667)

### File subsystem and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `zDbName`, `op`, `arg4` | For sqlite3_file_control, arg1 is the connection, zDbName the database, op the control operation and arg4 its data. Mutex methods take a mutex as arg1; sqlite3_sleep takes milliseconds. |

- [`db\sql\file_control`](../../docs/core_catalog/bindings/db.lm2#L29247) — Low-Level Control Of Database Files
- [`db\sql\mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L29767)
- [`db\sql\mutex_held`](../../docs/core_catalog/bindings/db.lm2#L29777)
- [`db\sql\mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L29782)
- [`db\sql\mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L29787)
- [`db\sql\mutex_try`](../../docs/core_catalog/bindings/db.lm2#L29792)
- [`db\sql\sleep`](../../docs/core_catalog/bindings/db.lm2#L30651) — Suspend Execution For A Short Time

### Preparing, describing and executing queries

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `conn`, `db` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `statement`, `sql`, `pStmt`, `zSql` | SQL text and a prepared statement. SQLite prepare receives nByte bytes, returns the statement through ppStmt and points pzTail at remaining text. |
| `res`, `args`, `nrows`, `nargs`, `result_buf`, `result_len`, `result_is_int`, `pazResult` | Query arguments and result storage: affected-row count, result object or a flat SQLite table with its dimensions. |
| `random` | Prepare flags, row callback and its state; errmsg receives error text. Label names an APR prepared query, and random selects result-row access mode. |

- [`db\sql\PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L25578)
- [`db\sql\PQfn`](../../docs/core_catalog/bindings/db.lm2#L24624)
- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L25588)
- [`db\sql\dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L23886)
- [`db\sql\dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L23790)
- [`db\sql\dbd_pvbquery`](../../docs/core_catalog/bindings/db.lm2#L23752)
- [`db\sql\dbd_pvbselect`](../../docs/core_catalog/bindings/db.lm2#L23731)
- [`db\sql\dbd_pvquery`](../../docs/core_catalog/bindings/db.lm2#L23757)
- [`db\sql\dbd_pvselect`](../../docs/core_catalog/bindings/db.lm2#L23736)
- [`db\sql\dbd_select`](../../docs/core_catalog/bindings/db.lm2#L23806)
- [`db\sql\complete`](../../docs/core_catalog/bindings/db.lm2#L30581) — Determine If An SQL Statement Is Complete
- [`db\sql\complete16`](../../docs/core_catalog/bindings/db.lm2#L30586)
- [`db\sql\expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L30495)
- [`db\sql\expired`](../../docs/core_catalog/bindings/db.lm2#L29732)
- [`db\sql\get_table`](../../docs/core_catalog/bindings/db.lm2#L30274) — Convenience Routines For Running Queries
- [`db\sql\incomplete`](../../docs/core_catalog/bindings/db.lm2#L30591)
- [`db\sql\normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L30505)
- [`db\sql\sql`](../../docs/core_catalog/bindings/db.lm2#L30515) — Retrieving Statement SQL

### String buffers, encodings and output

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `encoding`, `s`, `N`, `arg2`, `arg3`, `zIn`, `zFormat` | A string/builder and a format/pattern. In sqlite3_str_append, arg1 is the builder, zIn the appended bytes and N their count; glob/like receives a pattern and tested string. |
| `res`, `fout`, `fp`, `fillAlign`, `fieldSep`, `printHeader`, `quiet`, `colWidth` | A query result, output file stream and tabular-print settings: separator, header and column width. |

- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L24966)
- [`db\sql\PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L24482)
- [`db\sql\PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L25879)
- [`db\sql\PQmblen`](../../docs/core_catalog/bindings/db.lm2#L24487)
- [`db\sql\PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L24492)
- [`db\sql\PQprint`](../../docs/core_catalog/bindings/db.lm2#L25718)
- [`db\sql\PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L24927)
- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L25728)
- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L24315)
- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L25873)
- [`db\sql\str_append`](../../docs/core_catalog/bindings/db.lm2#L29030)
- [`db\sql\str_appendall`](../../docs/core_catalog/bindings/db.lm2#L30083)
- [`db\sql\str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L28105)
- [`db\sql\str_appendf`](../../docs/core_catalog/bindings/db.lm2#L28978) — Add Content To A Dynamic String
- [`db\sql\str_finish`](../../docs/core_catalog/bindings/db.lm2#L29857) — Finalize A Dynamic String
- [`db\sql\str_length`](../../docs/core_catalog/bindings/db.lm2#L29867)
- [`db\sql\str_new`](../../docs/core_catalog/bindings/db.lm2#L29872) — Create A New Dynamic String Object
- [`db\sql\str_truncate`](../../docs/core_catalog/bindings/db.lm2#L27811)
- [`db\sql\str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L29326)
- [`db\sql\strglob`](../../docs/core_catalog/bindings/db.lm2#L30602) — String Globbing
- [`db\sql\stricmp`](../../docs/core_catalog/bindings/db.lm2#L30038) — String Comparison
- [`db\sql\strlike`](../../docs/core_catalog/bindings/db.lm2#L29494) — String LIKE Matching
- [`db\sql\strnicmp`](../../docs/core_catalog/bindings/db.lm2#L29006)

<a id="example-capi_167abcbd36f69441"></a>
#### Example: `db\sql\PQmblen`

Measure the UTF-8 byte length of the euro sign at the start of an admitted string.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: db\sql\postgresql_libpq\prepared\PQmblen(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx#L51) · [LMX test](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx#L67)

### Callbacks, user data and tracing

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db` | The open database connection on which the operation runs. |
| `proc`, `data`, `hook`, `xPreUpdate`, `xProfile`, `xAuth`, `xTrace`, `xCallback` | An event handler and its user state. The callback receives update, authorization, tracing or unlock information according to the selected hook. |
| `arg1`, `arg3`, `arg2`, `arg4`, `N`, `flags`, `uMask`, `debug_port` | In SQLite hook operations, arg1 is the connection and later positions hold a callback and its state. flags/uMask selects events; N sets the progress-handler interval. |

- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L24342)
- [`db\sql\PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L24668)
- [`db\sql\PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L25363)
- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L24693)
- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L25141)
- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L24723)
- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L24397)
- [`db\sql\PQtrace`](../../docs/core_catalog/bindings/db.lm2#L25505)
- [`db\sql\PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L25468)
- [`db\sql\get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L27806) — Function Auxiliary Data
- [`db\sql\get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L30023) — Database Connection Client Data
- [`db\sql\preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L28860)
- [`db\sql\profile`](../../docs/core_catalog/bindings/db.lm2#L28836)
- [`db\sql\progress_handler`](../../docs/core_catalog/bindings/db.lm2#L28287)
- [`db\sql\rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L29450)
- [`db\sql\set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L28800) — Compile-Time Authorization Callbacks
- [`db\sql\set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L28657)
- [`db\sql\set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L29436)
- [`db\sql\trace`](../../docs/core_catalog/bindings/db.lm2#L28848)
- [`db\sql\trace_v2`](../../docs/core_catalog/bindings/db.lm2#L29532) — SQL Trace Hook
- [`db\sql\unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L28872) — Unlock Notification
- [`db\sql\update_hook`](../../docs/core_catalog/bindings/db.lm2#L28783) — Data Change Notification Callbacks
- [`db\sql\user_data`](../../docs/core_catalog/bindings/db.lm2#L29902) — User Data For Functions

### Protocol, pipelines and transfer mode

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conn`, `res`, `field_num`, `buffer`, `nbytes`, `arg` | A connection and transfer mode; buffer/nbytes supplies a COPY chunk. res/field_num selects a result field to inspect its source table. |

- [`db\sql\PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L25283)
- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L25288)
- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L25298)
- [`db\sql\PQftable`](../../docs/core_catalog/bindings/db.lm2#L24439)
- [`db\sql\PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L24444)
- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L25313)
- [`db\sql\PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L25358)
- [`db\sql\PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L25383)
- [`db\sql\PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L24890)
- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L25423)
- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L24354)

### Serialization, files and transaction state

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `db`, `zSchema`, `type`, `zValue`, `mFlags`, `pData`, `szDb`, `szBuf` | Database schema and its byte representation. szDb is image size, szBuf buffer capacity and piSize receives serialized size; mFlags controls memory use. |

- [`db\sql\autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L28700) — Autovacuum Compaction Amount Callback
- [`db\sql\database_file_object`](../../docs/core_catalog/bindings/db.lm2#L29697) — Database File Corresponding To A Journal
- [`db\sql\deserialize`](../../docs/core_catalog/bindings/db.lm2#L29466) — Deserialize a database
- [`db\sql\serialize`](../../docs/core_catalog/bindings/db.lm2#L29313) — Serialize a database
- [`db\sql\txn_state`](../../docs/core_catalog/bindings/db.lm2#L30116) — Determine the transaction state of a database
- [`db\sql\win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L29544) — Win32 Specific Interface
- [`db\sql\win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L29549)
- [`db\sql\win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L29554)

### Passwords and TLS initialization

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `user`, `passwd`, `conn`, `algorithm`, `do_init` | User, password and algorithm for preparing a PostgreSQL password. PQinitSSL uses do_init to control library TLS initialization. |

- [`db\sql\PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L25675)
- [`db\sql\PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L25739)
- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L25562)
- [`db\sql\PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L25861)

### Version, initialization and capabilities

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `arg1`, `arg2`, `arg3`, `op`, `N`, `P`, `zPassPhrase`, `iErrCode` | Operation-specific support arguments: sqlite3_randomness takes a byte count N and buffer P; keyword_check takes text and length; log takes an error code and format. |

- [`db\sql\PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L25233)
- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L25881)
- [`db\sql\PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L25883)
- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L25156)
- [`db\sql\dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L24015)
- [`db\sql\dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L23642)
- [`db\sql\dbd_init`](../../docs/core_catalog/bindings/db.lm2#L24003)
- [`db\sql\dbd_name`](../../docs/core_catalog/bindings/db.lm2#L23817)
- [`db\sql\dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L23833)
- [`db\sql\activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L30622)
- [`db\sql\global_recover`](../../docs/core_catalog/bindings/db.lm2#L30657)
- [`db\sql\initialize`](../../docs/core_catalog/bindings/db.lm2#L30659) — Initialize The SQLite Library
- [`db\sql\keyword_check`](../../docs/core_catalog/bindings/db.lm2#L27872)
- [`db\sql\keyword_count`](../../docs/core_catalog/bindings/db.lm2#L30661) — SQL Keyword Checking
- [`db\sql\keyword_name`](../../docs/core_catalog/bindings/db.lm2#L27606)
- [`db\sql\libversion`](../../docs/core_catalog/bindings/db.lm2#L29564)
- [`db\sql\libversion_number`](../../docs/core_catalog/bindings/db.lm2#L30663)
- [`db\sql\log`](../../docs/core_catalog/bindings/db.lm2#L27577) — Error Logging Interface
- [`db\sql\msize`](../../docs/core_catalog/bindings/db.lm2#L29762)
- [`db\sql\os_end`](../../docs/core_catalog/bindings/db.lm2#L30665)
- [`db\sql\os_init`](../../docs/core_catalog/bindings/db.lm2#L30667)
- [`db\sql\preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L29802)
- [`db\sql\preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L29807)
- [`db\sql\preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L28323)
- [`db\sql\preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L28328)
- [`db\sql\randomness`](../../docs/core_catalog/bindings/db.lm2#L27553) — Pseudo-Random Number Generator
- [`db\sql\shutdown`](../../docs/core_catalog/bindings/db.lm2#L30669)
- [`db\sql\sourceid`](../../docs/core_catalog/bindings/db.lm2#L29574)
- [`db\sql\system_errno`](../../docs/core_catalog/bindings/db.lm2#L29887) — Low-level system error code
- [`db\sql\test_control`](../../docs/core_catalog/bindings/db.lm2#L27541) — Testing Interface
- [`db\sql\thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L30677)
- [`db\sql\threadsafe`](../../docs/core_catalog/bindings/db.lm2#L30671) — Test To See If The Library Is Threadsafe

<a id="example-capi_606884d65faa1050"></a>
#### Example: `db\sql\libversion_number`

Read the exact version number of this SQLite snapshot.

```lmx
Examples:
    usage:
        return: int
        run:
            return: db\sql\libversion_number()
```

The example check expects: `3054001`.

[LMX example](../../docs/core_catalog/bindings/base_sqlite3.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/base_sqlite3.help.lmx#L58)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
