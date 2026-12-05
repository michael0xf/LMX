# Results, rows and columns

Results, rows and columns — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-results"></a>
## Results, rows and columns

A result exposes rows and columns, their types, lengths and NULL flags. Read values while their owning result or statement is alive; text and binary representations are explicit choices.

### Columns of the current row

| Arguments | Meaning and use |
| --- | --- |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | For sqlite3_column_*, arg1/pStmt is the statement positioned on a row, and arg2/iCol is a 0-based column index. APR first obtains row by rownum, then reads col. |

- [`db\sql\apr_dbd_get_entry`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4174)
- [`db\sql\apr_dbd_get_row`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4202)
- [`db\sql\sqlite3_column_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3885)
- [`db\sql\sqlite3_column_bytes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3898)
- [`db\sql\sqlite3_column_bytes16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3911)
- [`db\sql\sqlite3_column_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3924) — Number Of Columns In A Result Set
- [`db\sql\sqlite3_column_database_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3936) — Source Of Data In A Query Result
- [`db\sql\sqlite3_column_database_name16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3949)
- [`db\sql\sqlite3_column_decltype`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3962) — Declared Datatype Of A Query Result
- [`db\sql\sqlite3_column_decltype16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3975)
- [`db\sql\sqlite3_column_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3988)
- [`db\sql\sqlite3_column_int`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4001)
- [`db\sql\sqlite3_column_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4014)
- [`db\sql\sqlite3_column_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4027) — Column Names In A Result Set
- [`db\sql\sqlite3_column_name16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4040)
- [`db\sql\sqlite3_column_origin_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4053)
- [`db\sql\sqlite3_column_origin_name16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4066)
- [`db\sql\sqlite3_column_table_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4079)
- [`db\sql\sqlite3_column_table_name16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4092)
- [`db\sql\sqlite3_column_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4105)
- [`db\sql\sqlite3_column_text16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4118)
- [`db\sql\sqlite3_column_type`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4131)
- [`db\sql\sqlite3_column_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4144)

### Argument values

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | arg1 is the sqlite3_value to read, copy or release. For sqlite3_value_pointer, arg2 is the type name used to check the stored pointer. |

- [`db\sql\sqlite3_value_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6708) — Obtaining SQL Values
- [`db\sql\sqlite3_value_bytes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6720)
- [`db\sql\sqlite3_value_bytes16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6732)
- [`db\sql\sqlite3_value_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6744)
- [`db\sql\sqlite3_value_dup`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6756) — Copy And Free SQL Values
- [`db\sql\sqlite3_value_encoding`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6768) — Report the internal text encoding state of an sqlite3_value object
- [`db\sql\sqlite3_value_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6780)
- [`db\sql\sqlite3_value_int`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6804)
- [`db\sql\sqlite3_value_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6816)
- [`db\sql\sqlite3_value_nochange`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6828)
- [`db\sql\sqlite3_value_numeric_type`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6840)
- [`db\sql\sqlite3_value_pointer`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6852)
- [`db\sql\sqlite3_value_subtype`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6865) — Finding The Subtype Of SQL Values
- [`db\sql\sqlite3_value_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6877)
- [`db\sql\sqlite3_value_text16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6889)
- [`db\sql\sqlite3_value_text16be`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6901)
- [`db\sql\sqlite3_value_text16le`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6913)
- [`db\sql\sqlite3_value_type`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6925)

### User-defined function results

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 is the user-function context. The next argument supplies the result; text/blob accepts data, length and cleanup behavior. In text64, z/n is the text and byte count, and encoding selects the encoding. |

- [`db\sql\sqlite3_result_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5558)
- [`db\sql\sqlite3_result_blob64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5573)
- [`db\sql\sqlite3_result_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5588)
- [`db\sql\sqlite3_result_error`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5601)
- [`db\sql\sqlite3_result_error16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5615)
- [`db\sql\sqlite3_result_error_code`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5629)
- [`db\sql\sqlite3_result_error_nomem`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5642)
- [`db\sql\sqlite3_result_error_toobig`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5654)
- [`db\sql\sqlite3_result_int`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5666)
- [`db\sql\sqlite3_result_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5679)
- [`db\sql\sqlite3_result_null`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5692)
- [`db\sql\sqlite3_result_pointer`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5704)
- [`db\sql\sqlite3_result_str`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5719) — Return A Dynamic String From an SQL Function
- [`db\sql\sqlite3_result_subtype`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5733)
- [`db\sql\sqlite3_result_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5746)
- [`db\sql\sqlite3_result_text16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5761)
- [`db\sql\sqlite3_result_text16be`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5776)
- [`db\sql\sqlite3_result_text16le`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5791)
- [`db\sql\sqlite3_result_text64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5806)
- [`db\sql\sqlite3_result_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5822)
- [`db\sql\sqlite3_result_zeroblob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5835)
- [`db\sql\sqlite3_result_zeroblob64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5848)

### Query-result objects

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `driver` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | A result object and cell coordinates; libpq row/column indices are 0-based. A name selects a column; value/len supplies a value when constructing a result. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Result status/flags, a copy source and diagnostic settings. Proc/data sets a server-message callback and its state. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1748)
- [`db\sql\PQclear`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1896)
- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1946)
- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1958)
- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2130)
- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2452)
- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2477)
- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2502)
- [`db\sql\PQfname`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2533)
- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2546)
- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2583)
- [`db\sql\PQftype`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2622)
- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2730)
- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2744)
- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2798)
- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2885)
- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2924)
- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2960)
- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3307)
- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3320)
- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3333)
- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3345)
- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3358)
- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3370)
- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3384)
- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3396)
- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3752)
- [`db\sql\apr_dbd_datum_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4115)
- [`db\sql\apr_dbd_num_cols`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4255)
- [`db\sql\apr_dbd_num_tuples`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4268)

### Receiving and delivering results

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db` | The open database connection on which the operation runs. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | An iterator, session or changeset for transferring changes. Streaming xInput/xOutput reads/writes chunks through their contexts; xFilter/xConflict handles tables and conflicts. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | Database, table, column and rowid select a blob; ppBlob receives its handle. Buffer/length and iOffset define a transfer range; ppValue receives a changeset value. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | When producing a changeset, patchset or rebase data, pp*/pn* pairs return a buffer and its byte size. Release the buffer with sqlite3_free. In sqlite3changeset_fk_conflicts, pnOut receives the number of foreign-key violations. |
| `pp` | In sqlite3changeset_start*, pp receives a changeset iterator; pass it to sqlite3changeset_finalize after traversal. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2647)
- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2658)
- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2670)
- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2684)
- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2695)
- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2707)
- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2718)
- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2758)
- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2772)
- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2786)
- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2972)
- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2984)
- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3576)
- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3670)
- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3696)
- [`db\sql\sqlite3_blob_bytes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3638) — Return The Size Of An Open BLOB
- [`db\sql\sqlite3_blob_close`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3650) — Close A BLOB Handle
- [`db\sql\sqlite3_blob_open`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3662) — Open A BLOB For Incremental I/O
- [`db\sql\sqlite3_blob_read`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3680) — Read Data From A BLOB Incrementally
- [`db\sql\sqlite3_blob_reopen`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3695) — Move a BLOB Handle to a New Row
- [`db\sql\sqlite3_blob_write`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3708) — Write Data Into A BLOB Incrementally
- [`db\sql\sqlite3_changes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3797) — Count The Number Of Rows Modified
- [`db\sql\sqlite3_changes64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3809)
- [`db\sql\sqlite3_data_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4419) — Number of columns in a result set
- [`db\sql\sqlite3_extended_result_codes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4744) — Enable Or Disable Extended Result Codes
- [`db\sql\sqlite3_last_insert_rowid`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4986) — Last Insert Rowid
- [`db\sql\sqlite3_preupdate_blobwrite`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5400)
- [`db\sql\sqlite3_set_last_insert_rowid`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5979) — Set the Last Insert Rowid value.
- [`db\sql\sqlite3_str_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6410)
- [`db\sql\sqlite3_table_column_metadata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6502) — Extract Metadata About A Column Of A Table
- [`db\sql\sqlite3_total_changes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6535) — Total Number Of Rows Modified
- [`db\sql\sqlite3_total_changes64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6547)
- [`db\sql\sqlite3_vtab_rhs_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7105) — Constraint values in xBestIndex()
- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7271) — Add a blob to a changegroup
- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7441)
- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7458) — Streaming Versions of API functions.
- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7475)
- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7495)
- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7515)
- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7535)
- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7555) — Concatenate Two Changeset Objects
- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7572)
- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7589) — Obtain Conflicting Row Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7603) — Finalize A Changeset Iterator
- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7615) — Determine The Number Of Foreign Key Constraint Violations
- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7628) — Invert A Changeset
- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7643)
- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7658) — Obtain new.* Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7672) — Advance A Changeset Iterator
- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7684) — Obtain old.* Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7698) — Obtain The Current Operation From A Changeset Iterator
- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7714) — Obtain The Primary Key Definition Of A Table
- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7728) — Create An Iterator To Traverse A Changeset
- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7742)
- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7756)
- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7771)
- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7869) — Generate A Changeset From A Session Object
- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7883) — Return An Upper-limit For The Size Of The Changeset
- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7895)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
