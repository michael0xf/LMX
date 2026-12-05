# Diagnostics and resources

Diagnostics and resources — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L30562) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L26258) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L27009) | PostgreSQL connections, SQL queries and result access. |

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

- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L37572)
- [`db\sql\PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L37578)
- [`db\sql\PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L37612)
- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L37676)
- [`db\sql\PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L37690)
- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L37716)
- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L37717)
- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L37719)
- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L37720)
- [`db\sql\dbd_error`](../../docs/core_catalog/bindings/db.lm2#L37838)
- [`db\sql\errcode`](../../docs/core_catalog/bindings/db.lm2#L37872) — Error Codes And Messages
- [`db\sql\errmsg`](../../docs/core_catalog/bindings/db.lm2#L37873)
- [`db\sql\errmsg16`](../../docs/core_catalog/bindings/db.lm2#L37874)
- [`db\sql\error_offset`](../../docs/core_catalog/bindings/db.lm2#L37875)
- [`db\sql\errstr`](../../docs/core_catalog/bindings/db.lm2#L37876)
- [`db\sql\extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L37880)
- [`db\sql\set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L37999) — Set Error Code And Message
- [`db\sql\status`](../../docs/core_catalog/bindings/db.lm2#L38073) — SQLite Runtime Status
- [`db\sql\status64`](../../docs/core_catalog/bindings/db.lm2#L38074)
- [`db\sql\str_errcode`](../../docs/core_catalog/bindings/db.lm2#L38088) — Status Of A Dynamic String

### Cancellation and query completion

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conn`, `cancelConn`, `cancel`, `errbuf`, `errbufsize` | A connection/cancellation object and operation diagnostics. errbuf with errbufsize provides storage for cancellation-error text. |

- [`db\sql\PQcancel`](../../docs/core_catalog/bindings/db.lm2#L37569)
- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L37570)
- [`db\sql\PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L37571)
- [`db\sql\PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L37573)
- [`db\sql\PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L37574)
- [`db\sql\PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L37576)
- [`db\sql\PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L37577)
- [`db\sql\PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L37598)
- [`db\sql\PQflush`](../../docs/core_catalog/bindings/db.lm2#L37626)
- [`db\sql\PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L37631)
- [`db\sql\PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L37689)
- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L37706)
- [`db\sql\interrupt`](../../docs/core_catalog/bindings/db.lm2#L37898) — Interrupt A Long-Running Query
- [`db\sql\is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L37899)

### Memory and allocators

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `varargs`, `arg4`, `ptr`, `resetFlag` | For sqlite3_malloc, arg1 is a size; for free, an address; for realloc, arg1/arg2 is the address and new size. Printf variants use their signature’s format, buffer and value positions. |

- [`db\sql\PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L37632)
- [`db\sql\free`](../../docs/core_catalog/bindings/db.lm2#L37887)
- [`db\sql\free_table`](../../docs/core_catalog/bindings/db.lm2#L37889)
- [`db\sql\malloc`](../../docs/core_catalog/bindings/db.lm2#L37925) — Memory Allocation Subsystem
- [`db\sql\malloc64`](../../docs/core_catalog/bindings/db.lm2#L37926)
- [`db\sql\memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L37927)
- [`db\sql\memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L37928)
- [`db\sql\memory_used`](../../docs/core_catalog/bindings/db.lm2#L37929) — Memory Allocator Statistics
- [`db\sql\mprintf`](../../docs/core_catalog/bindings/db.lm2#L37930) — Formatted String Printing Functions
- [`db\sql\mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L37932) — Mutexes
- [`db\sql\mutex_free`](../../docs/core_catalog/bindings/db.lm2#L37934)
- [`db\sql\realloc`](../../docs/core_catalog/bindings/db.lm2#L37965)
- [`db\sql\realloc64`](../../docs/core_catalog/bindings/db.lm2#L37966)
- [`db\sql\release_memory`](../../docs/core_catalog/bindings/db.lm2#L37967) — Attempt To Free Heap Memory
- [`db\sql\snprintf`](../../docs/core_catalog/bindings/db.lm2#L38009)
- [`db\sql\str_free`](../../docs/core_catalog/bindings/db.lm2#L38090)
- [`db\sql\vmprintf`](../../docs/core_catalog/bindings/db.lm2#L38141)
- [`db\sql\vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L38142)

### File subsystem and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `zDbName`, `op`, `arg4` | For sqlite3_file_control, arg1 is the connection, zDbName the database, op the control operation and arg4 its data. Mutex methods take a mutex as arg1; sqlite3_sleep takes milliseconds. |

- [`db\sql\file_control`](../../docs/core_catalog/bindings/db.lm2#L37882) — Low-Level Control Of Database Files
- [`db\sql\mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L37933)
- [`db\sql\mutex_held`](../../docs/core_catalog/bindings/db.lm2#L37935)
- [`db\sql\mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L37936)
- [`db\sql\mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L37937)
- [`db\sql\mutex_try`](../../docs/core_catalog/bindings/db.lm2#L37938)
- [`db\sql\sleep`](../../docs/core_catalog/bindings/db.lm2#L38003) — Suspend Execution For A Short Time

### Preparing, describing and executing queries

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `conn`, `db` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `statement`, `sql`, `pStmt`, `zSql` | SQL text and a prepared statement. SQLite prepare receives nByte bytes, returns the statement through ppStmt and points pzTail at remaining text. |
| `res`, `args`, `nrows`, `nargs`, `result_buf`, `result_len`, `result_is_int`, `pazResult` | Query arguments and result storage: affected-row count, result object or a flat SQLite table with its dimensions. |
| `random` | Prepare flags, row callback and its state; errmsg receives error text. Label names an APR prepared query, and random selects result-row access mode. |

- [`db\sql\PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L37603)
- [`db\sql\PQfn`](../../docs/core_catalog/bindings/db.lm2#L37628)
- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L37704)
- [`db\sql\dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L37851)
- [`db\sql\dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L37852)
- [`db\sql\dbd_pvbquery`](../../docs/core_catalog/bindings/db.lm2#L37856)
- [`db\sql\dbd_pvbselect`](../../docs/core_catalog/bindings/db.lm2#L37857)
- [`db\sql\dbd_pvquery`](../../docs/core_catalog/bindings/db.lm2#L37858)
- [`db\sql\dbd_pvselect`](../../docs/core_catalog/bindings/db.lm2#L37859)
- [`db\sql\dbd_select`](../../docs/core_catalog/bindings/db.lm2#L37861)
- [`db\sql\complete`](../../docs/core_catalog/bindings/db.lm2#L37809) — Determine If An SQL Statement Is Complete
- [`db\sql\complete16`](../../docs/core_catalog/bindings/db.lm2#L37810)
- [`db\sql\expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L37878)
- [`db\sql\expired`](../../docs/core_catalog/bindings/db.lm2#L37879)
- [`db\sql\get_table`](../../docs/core_catalog/bindings/db.lm2#L37893) — Convenience Routines For Running Queries
- [`db\sql\incomplete`](../../docs/core_catalog/bindings/db.lm2#L37896)
- [`db\sql\normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L37940)
- [`db\sql\sql`](../../docs/core_catalog/bindings/db.lm2#L38013) — Retrieving Statement SQL

### String buffers, encodings and output

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `encoding`, `s`, `N`, `arg2`, `arg3`, `zIn`, `zFormat` | A string/builder and a format/pattern. In sqlite3_str_append, arg1 is the builder, zIn the appended bytes and N their count; glob/like receives a pattern and tested string. |
| `res`, `fout`, `fp`, `fillAlign`, `fieldSep`, `printHeader`, `quiet`, `colWidth` | A query result, output file stream and tabular-print settings: separator, header and column width. |

- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L37605)
- [`db\sql\PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L37606)
- [`db\sql\PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L37611)
- [`db\sql\PQmblen`](../../docs/core_catalog/bindings/db.lm2#L37662)
- [`db\sql\PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L37663)
- [`db\sql\PQprint`](../../docs/core_catalog/bindings/db.lm2#L37680)
- [`db\sql\PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L37681)
- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L37947)
- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L37948)
- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L37949)
- [`db\sql\str_append`](../../docs/core_catalog/bindings/db.lm2#L38084)
- [`db\sql\str_appendall`](../../docs/core_catalog/bindings/db.lm2#L38085)
- [`db\sql\str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L38086)
- [`db\sql\str_appendf`](../../docs/core_catalog/bindings/db.lm2#L38087) — Add Content To A Dynamic String
- [`db\sql\str_finish`](../../docs/core_catalog/bindings/db.lm2#L38089) — Finalize A Dynamic String
- [`db\sql\str_length`](../../docs/core_catalog/bindings/db.lm2#L38091)
- [`db\sql\str_new`](../../docs/core_catalog/bindings/db.lm2#L38092) — Create A New Dynamic String Object
- [`db\sql\str_truncate`](../../docs/core_catalog/bindings/db.lm2#L38094)
- [`db\sql\str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L38096)
- [`db\sql\strglob`](../../docs/core_catalog/bindings/db.lm2#L38097) — String Globbing
- [`db\sql\stricmp`](../../docs/core_catalog/bindings/db.lm2#L38098) — String Comparison
- [`db\sql\strlike`](../../docs/core_catalog/bindings/db.lm2#L38099) — String LIKE Matching
- [`db\sql\strnicmp`](../../docs/core_catalog/bindings/db.lm2#L38100)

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

- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L37601)
- [`db\sql\PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L37656)
- [`db\sql\PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L37665)
- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L37687)
- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L37713)
- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L37718)
- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L37724)
- [`db\sql\PQtrace`](../../docs/core_catalog/bindings/db.lm2#L37735)
- [`db\sql\PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L37739)
- [`db\sql\get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L37891) — Function Auxiliary Data
- [`db\sql\get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L37892) — Database Connection Client Data
- [`db\sql\preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L37959)
- [`db\sql\profile`](../../docs/core_catalog/bindings/db.lm2#L37962)
- [`db\sql\progress_handler`](../../docs/core_catalog/bindings/db.lm2#L37963)
- [`db\sql\rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L37993)
- [`db\sql\set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L37996) — Compile-Time Authorization Callbacks
- [`db\sql\set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L37997)
- [`db\sql\set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L37998)
- [`db\sql\trace`](../../docs/core_catalog/bindings/db.lm2#L38108)
- [`db\sql\trace_v2`](../../docs/core_catalog/bindings/db.lm2#L38109) — SQL Trace Hook
- [`db\sql\unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L38112) — Unlock Notification
- [`db\sql\update_hook`](../../docs/core_catalog/bindings/db.lm2#L38113) — Data Change Notification Callbacks
- [`db\sql\user_data`](../../docs/core_catalog/bindings/db.lm2#L38118) — User Data For Functions

### Protocol, pipelines and transfer mode

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conn`, `res`, `field_num`, `buffer`, `nbytes`, `arg` | A connection and transfer mode; buffer/nbytes supplies a COPY chunk. res/field_num selects a result field to inspect its source table. |

- [`db\sql\PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L37609)
- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L37610)
- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L37622)
- [`db\sql\PQftable`](../../docs/core_catalog/bindings/db.lm2#L37634)
- [`db\sql\PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L37635)
- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L37637)
- [`db\sql\PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L37658)
- [`db\sql\PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L37677)
- [`db\sql\PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L37686)
- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L37707)
- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L37726)

### Serialization, files and transaction state

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `db`, `zSchema`, `type`, `zValue`, `mFlags`, `pData`, `szDb`, `szBuf` | Database schema and its byte representation. szDb is image size, szBuf buffer capacity and piSize receives serialized size; mFlags controls memory use. |

- [`db\sql\autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L37745) — Autovacuum Compaction Amount Callback
- [`db\sql\database_file_object`](../../docs/core_catalog/bindings/db.lm2#L37824) — Database File Corresponding To A Journal
- [`db\sql\deserialize`](../../docs/core_catalog/bindings/db.lm2#L37868) — Deserialize a database
- [`db\sql\serialize`](../../docs/core_catalog/bindings/db.lm2#L37995) — Serialize a database
- [`db\sql\txn_state`](../../docs/core_catalog/bindings/db.lm2#L38111) — Determine the transaction state of a database
- [`db\sql\win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L38156) — Win32 Specific Interface
- [`db\sql\win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L38157)
- [`db\sql\win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L38158)

### Passwords and TLS initialization

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `user`, `passwd`, `conn`, `algorithm`, `do_init` | User, password and algorithm for preparing a PostgreSQL password. PQinitSSL uses do_init to control library TLS initialization. |

- [`db\sql\PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L37579)
- [`db\sql\PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L37607)
- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L37608)
- [`db\sql\PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L37655)

### Version, initialization and capabilities

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `arg1`, `arg2`, `arg3`, `op`, `N`, `P`, `zPassPhrase`, `iErrCode` | Operation-specific support arguments: sqlite3_randomness takes a byte count N and buffer P; keyword_check takes text and length; log takes an error code and format. |

- [`db\sql\PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L37567)
- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L37659)
- [`db\sql\PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L37660)
- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L37688)
- [`db\sql\dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L37840)
- [`db\sql\dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L37842)
- [`db\sql\dbd_init`](../../docs/core_catalog/bindings/db.lm2#L37844)
- [`db\sql\dbd_name`](../../docs/core_catalog/bindings/db.lm2#L37845)
- [`db\sql\dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L37846)
- [`db\sql\activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L37741)
- [`db\sql\global_recover`](../../docs/core_catalog/bindings/db.lm2#L37894)
- [`db\sql\initialize`](../../docs/core_catalog/bindings/db.lm2#L37897) — Initialize The SQLite Library
- [`db\sql\keyword_check`](../../docs/core_catalog/bindings/db.lm2#L37900)
- [`db\sql\keyword_count`](../../docs/core_catalog/bindings/db.lm2#L37901) — SQL Keyword Checking
- [`db\sql\keyword_name`](../../docs/core_catalog/bindings/db.lm2#L37902)
- [`db\sql\libversion`](../../docs/core_catalog/bindings/db.lm2#L37904)
- [`db\sql\libversion_number`](../../docs/core_catalog/bindings/db.lm2#L37905)
- [`db\sql\log`](../../docs/core_catalog/bindings/db.lm2#L37924) — Error Logging Interface
- [`db\sql\msize`](../../docs/core_catalog/bindings/db.lm2#L37931)
- [`db\sql\os_end`](../../docs/core_catalog/bindings/db.lm2#L37944)
- [`db\sql\os_init`](../../docs/core_catalog/bindings/db.lm2#L37945)
- [`db\sql\preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L37957)
- [`db\sql\preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L37958)
- [`db\sql\preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L37960)
- [`db\sql\preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L37961)
- [`db\sql\randomness`](../../docs/core_catalog/bindings/db.lm2#L37964) — Pseudo-Random Number Generator
- [`db\sql\shutdown`](../../docs/core_catalog/bindings/db.lm2#L38002)
- [`db\sql\sourceid`](../../docs/core_catalog/bindings/db.lm2#L38012)
- [`db\sql\system_errno`](../../docs/core_catalog/bindings/db.lm2#L38101) — Low-level system error code
- [`db\sql\test_control`](../../docs/core_catalog/bindings/db.lm2#L38103) — Testing Interface
- [`db\sql\thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L38104)
- [`db\sql\threadsafe`](../../docs/core_catalog/bindings/db.lm2#L38105) — Test To See If The Library Is Threadsafe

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
