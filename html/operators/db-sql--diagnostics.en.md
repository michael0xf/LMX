# Diagnostics and resources

Diagnostics and resources — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Group: `db\sql`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) | [Catalog](../../docs/core_catalog/catalog/base_sqlite3.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | [Catalog](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx) |

<a id="purpose-diagnostics"></a>
## Diagnostics and resources

- [`db\sql\PQbackendPID`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L56)
- [`db\sql\PQcancel`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L58)
- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L59)
- [`db\sql\PQcancelCreate`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L60)
- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L61)
- [`db\sql\PQcancelFinish`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L62)
- [`db\sql\PQcancelPoll`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L63)
- [`db\sql\PQcancelSocket`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L65)
- [`db\sql\PQcancelStart`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L66)
- [`db\sql\PQcancelStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L67)
- [`db\sql\PQchangePassword`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L68)
- [`db\sql\PQconsumeInput`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L87)
- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L90)
- [`db\sql\PQdescribePortal`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L92)
- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L94)
- [`db\sql\PQdsplen`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L95)
- [`db\sql\PQencryptPassword`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L96)
- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L97)
- [`db\sql\PQendcopy`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L98)
- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L99)
- [`db\sql\PQenv2encoding`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L100)
- [`db\sql\PQerrorMessage`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L101)
- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L111)
- [`db\sql\PQflush`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L115)
- [`db\sql\PQfn`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L117)
- [`db\sql\PQfreeCancel`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L120)
- [`db\sql\PQfreemem`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L122)
- [`db\sql\PQftable`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L124)
- [`db\sql\PQftablecol`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L125)
- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L127)
- [`db\sql\PQinitSSL`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L145)
- [`db\sql\PQinstanceData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L146)
- [`db\sql\PQisnonblocking`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L148)
- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L149)
- [`db\sql\PQlibVersion`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L150)
- [`db\sql\PQmblen`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L152)
- [`db\sql\PQmblenBounded`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L153)
- [`db\sql\PQnotifies`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L157)
- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L168)
- [`db\sql\PQpipelineSync`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L169)
- [`db\sql\PQprint`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L172)
- [`db\sql\PQprintTuples`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L173)
- [`db\sql\PQputnbytes`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L178)
- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L179)
- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L180)
- [`db\sql\PQrequestCancel`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L181)
- [`db\sql\PQresStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L182)
- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L196)
- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L198)
- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L199)
- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L205)
- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L208)
- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L209)
- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L210)
- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L211)
- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L212)
- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L216)
- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L219)
- [`db\sql\PQtrace`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L229)
- [`db\sql\PQuntrace`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L233)
- [`db\sql\apr_dbd_error`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L245)
- [`db\sql\apr_dbd_get_driver`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L247)
- [`db\sql\apr_dbd_get_name`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L249)
- [`db\sql\apr_dbd_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L251)
- [`db\sql\apr_dbd_name`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L252)
- [`db\sql\apr_dbd_native_handle`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L253)
- [`db\sql\apr_dbd_pbquery`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L258)
- [`db\sql\apr_dbd_pbselect`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L259)
- [`db\sql\apr_dbd_pvbquery`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L263)
- [`db\sql\apr_dbd_pvbselect`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L264)
- [`db\sql\apr_dbd_pvquery`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L265)
- [`db\sql\apr_dbd_pvselect`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L266)
- [`db\sql\apr_dbd_select`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L268)
- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L253)
- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L254)
- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L255)
- [`db\sql\sqlite3_activate_cerod`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L74)
- [`db\sql\sqlite3_autovacuum_pages`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L78) — Autovacuum Compaction Amount Callback
- [`db\sql\sqlite3_complete`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L145) — Determine If An SQL Statement Is Complete
- [`db\sql\sqlite3_complete16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L146)
- [`db\sql\sqlite3_database_file_object`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L160) — Database File Corresponding To A Journal
- [`db\sql\sqlite3_deserialize`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L172) — Deserialize a database
- [`db\sql\sqlite3_errcode`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L177) — Error Codes And Messages
- [`db\sql\sqlite3_errmsg`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L178)
- [`db\sql\sqlite3_errmsg16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L179)
- [`db\sql\sqlite3_error_offset`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L180)
- [`db\sql\sqlite3_errstr`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L181)
- [`db\sql\sqlite3_expanded_sql`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L183)
- [`db\sql\sqlite3_expired`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L184)
- [`db\sql\sqlite3_extended_errcode`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L185)
- [`db\sql\sqlite3_file_control`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L187) — Low-Level Control Of Database Files
- [`db\sql\sqlite3_free`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L192)
- [`db\sql\sqlite3_free_table`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L194)
- [`db\sql\sqlite3_get_auxdata`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L196) — Function Auxiliary Data
- [`db\sql\sqlite3_get_clientdata`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L197) — Database Connection Client Data
- [`db\sql\sqlite3_get_table`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L198) — Convenience Routines For Running Queries
- [`db\sql\sqlite3_global_recover`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L199)
- [`db\sql\sqlite3_incomplete`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L201)
- [`db\sql\sqlite3_initialize`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L202) — Initialize The SQLite Library
- [`db\sql\sqlite3_interrupt`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L203) — Interrupt A Long-Running Query
- [`db\sql\sqlite3_is_interrupted`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L204)
- [`db\sql\sqlite3_keyword_check`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L205)
- [`db\sql\sqlite3_keyword_count`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L206) — SQL Keyword Checking
- [`db\sql\sqlite3_keyword_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L207)
- [`db\sql\sqlite3_libversion`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L209)
- [`db\sql\sqlite3_libversion_number`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L210)
- [`db\sql\sqlite3_log`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L213) — Error Logging Interface
- [`db\sql\sqlite3_malloc`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L214) — Memory Allocation Subsystem
- [`db\sql\sqlite3_malloc64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L215)
- [`db\sql\sqlite3_memory_alarm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L216)
- [`db\sql\sqlite3_memory_highwater`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L217)
- [`db\sql\sqlite3_memory_used`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L218) — Memory Allocator Statistics
- [`db\sql\sqlite3_mprintf`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L219) — Formatted String Printing Functions
- [`db\sql\sqlite3_msize`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L220)
- [`db\sql\sqlite3_mutex_alloc`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L221) — Mutexes
- [`db\sql\sqlite3_mutex_enter`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L222)
- [`db\sql\sqlite3_mutex_free`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L223)
- [`db\sql\sqlite3_mutex_held`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L224)
- [`db\sql\sqlite3_mutex_leave`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L225)
- [`db\sql\sqlite3_mutex_notheld`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L226)
- [`db\sql\sqlite3_mutex_try`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L227)
- [`db\sql\sqlite3_normalized_sql`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L229)
- [`db\sql\sqlite3_os_end`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L233)
- [`db\sql\sqlite3_os_init`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L234)
- [`db\sql\sqlite3_preupdate_count`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L243)
- [`db\sql\sqlite3_preupdate_depth`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L244)
- [`db\sql\sqlite3_preupdate_hook`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L245)
- [`db\sql\sqlite3_preupdate_new`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L246)
- [`db\sql\sqlite3_preupdate_old`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L247)
- [`db\sql\sqlite3_profile`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L248)
- [`db\sql\sqlite3_progress_handler`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L249)
- [`db\sql\sqlite3_randomness`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L250) — Pseudo-Random Number Generator
- [`db\sql\sqlite3_realloc`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L251)
- [`db\sql\sqlite3_realloc64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L252)
- [`db\sql\sqlite3_release_memory`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L253) — Attempt To Free Heap Memory
- [`db\sql\sqlite3_rtree_geometry_callback`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L279)
- [`db\sql\sqlite3_serialize`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L281) — Serialize a database
- [`db\sql\sqlite3_set_authorizer`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L282) — Compile-Time Authorization Callbacks
- [`db\sql\sqlite3_set_auxdata`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L283)
- [`db\sql\sqlite3_set_clientdata`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L284)
- [`db\sql\sqlite3_set_errmsg`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L285) — Set Error Code And Message
- [`db\sql\sqlite3_shutdown`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L288)
- [`db\sql\sqlite3_sleep`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L289) — Suspend Execution For A Short Time
- [`db\sql\sqlite3_snprintf`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L295)
- [`db\sql\sqlite3_sourceid`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L298)
- [`db\sql\sqlite3_sql`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L299) — Retrieving Statement SQL
- [`db\sql\sqlite3_status`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L300) — SQLite Runtime Status
- [`db\sql\sqlite3_status64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L301)
- [`db\sql\sqlite3_str_append`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L311)
- [`db\sql\sqlite3_str_appendall`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L312)
- [`db\sql\sqlite3_str_appendchar`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L313)
- [`db\sql\sqlite3_str_appendf`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L314) — Add Content To A Dynamic String
- [`db\sql\sqlite3_str_errcode`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L315) — Status Of A Dynamic String
- [`db\sql\sqlite3_str_finish`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L316) — Finalize A Dynamic String
- [`db\sql\sqlite3_str_free`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L317)
- [`db\sql\sqlite3_str_length`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L318)
- [`db\sql\sqlite3_str_new`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L319) — Create A New Dynamic String Object
- [`db\sql\sqlite3_str_truncate`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L321)
- [`db\sql\sqlite3_str_vappendf`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L323)
- [`db\sql\sqlite3_strglob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L324) — String Globbing
- [`db\sql\sqlite3_stricmp`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L325) — String Comparison
- [`db\sql\sqlite3_strlike`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L326) — String LIKE Matching
- [`db\sql\sqlite3_strnicmp`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L327)
- [`db\sql\sqlite3_system_errno`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L329) — Low-level system error code
- [`db\sql\sqlite3_test_control`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L331) — Testing Interface
- [`db\sql\sqlite3_thread_cleanup`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L332)
- [`db\sql\sqlite3_threadsafe`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L333) — Test To See If The Library Is Threadsafe
- [`db\sql\sqlite3_trace`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L336)
- [`db\sql\sqlite3_trace_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L337) — SQL Trace Hook
- [`db\sql\sqlite3_txn_state`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L339) — Determine the transaction state of a database
- [`db\sql\sqlite3_unlock_notify`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L340) — Unlock Notification
- [`db\sql\sqlite3_update_hook`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L341) — Data Change Notification Callbacks
- [`db\sql\sqlite3_user_data`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L346) — User Data For Functions
- [`db\sql\sqlite3_vmprintf`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L369)
- [`db\sql\sqlite3_vsnprintf`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L370)
- [`db\sql\sqlite3_win32_set_directory`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L384) — Win32 Specific Interface
- [`db\sql\sqlite3_win32_set_directory16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L385)
- [`db\sql\sqlite3_win32_set_directory8`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L386)

<a id="example-capi_606884d65faa1050"></a>
### Example: `db\sql\sqlite3_libversion_number`

Read the exact version number of this SQLite snapshot.

```lmx
Examples:
    usage:
        return: int
        run:
            return: C99Direct_capi_606884d65faa1050\invoke()
```

The example check expects: `3054001`.

[Example and result check](../../docs/core_catalog/bindings/base_sqlite3.help.lmx)

<a id="example-capi_167abcbd36f69441"></a>
### Example: `db\sql\PQmblen`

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

[Example and result check](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
