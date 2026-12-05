# Results, rows and columns

Results, rows and columns — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L27482) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L23622) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L24309) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-results"></a>
## Results, rows and columns

A result exposes rows and columns, their types, lengths and NULL flags. Read values while their owning result or statement is alive; text and binary representations are explicit choices.

### Columns of the current row

| Arguments | Meaning and use |
| --- | --- |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | For sqlite3_column_*, arg1/pStmt is the statement positioned on a row, and arg2/iCol is a 0-based column index. APR first obtains row by rownum, then reads col. |

- [`db\sql\dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L23654)
- [`db\sql\dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L23714)
- [`db\sql\column_blob`](../../docs/core_catalog/bindings/db.lm2#L27903)
- [`db\sql\column_bytes`](../../docs/core_catalog/bindings/db.lm2#L27908)
- [`db\sql\column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L27913)
- [`db\sql\column_count`](../../docs/core_catalog/bindings/db.lm2#L30485) — Number Of Columns In A Result Set
- [`db\sql\column_database_name`](../../docs/core_catalog/bindings/db.lm2#L27832) — Source Of Data In A Query Result
- [`db\sql\column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L27837)
- [`db\sql\column_decltype`](../../docs/core_catalog/bindings/db.lm2#L27842) — Declared Datatype Of A Query Result
- [`db\sql\column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L27847)
- [`db\sql\column_double`](../../docs/core_catalog/bindings/db.lm2#L27918)
- [`db\sql\column_int`](../../docs/core_catalog/bindings/db.lm2#L27923)
- [`db\sql\column_int64`](../../docs/core_catalog/bindings/db.lm2#L27928)
- [`db\sql\column_name`](../../docs/core_catalog/bindings/db.lm2#L27796) — Column Names In A Result Set
- [`db\sql\column_name16`](../../docs/core_catalog/bindings/db.lm2#L27801)
- [`db\sql\column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L27852)
- [`db\sql\column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L27857)
- [`db\sql\column_table_name`](../../docs/core_catalog/bindings/db.lm2#L27862)
- [`db\sql\column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L27867)
- [`db\sql\column_text`](../../docs/core_catalog/bindings/db.lm2#L27933)
- [`db\sql\column_text16`](../../docs/core_catalog/bindings/db.lm2#L27938)
- [`db\sql\column_type`](../../docs/core_catalog/bindings/db.lm2#L27943)
- [`db\sql\column_value`](../../docs/core_catalog/bindings/db.lm2#L27948)

### Argument values

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | arg1 is the sqlite3_value to read, copy or release. For sqlite3_value_pointer, arg2 is the type name used to check the stored pointer. |

- [`db\sql\value_blob`](../../docs/core_catalog/bindings/db.lm2#L29907) — Obtaining SQL Values
- [`db\sql\value_bytes`](../../docs/core_catalog/bindings/db.lm2#L29912)
- [`db\sql\value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L29917)
- [`db\sql\value_double`](../../docs/core_catalog/bindings/db.lm2#L29922)
- [`db\sql\value_dup`](../../docs/core_catalog/bindings/db.lm2#L29927) — Copy And Free SQL Values
- [`db\sql\value_encoding`](../../docs/core_catalog/bindings/db.lm2#L29932) — Report the internal text encoding state of an sqlite3_value object
- [`db\sql\value_free`](../../docs/core_catalog/bindings/db.lm2#L29937)
- [`db\sql\value_int`](../../docs/core_catalog/bindings/db.lm2#L29947)
- [`db\sql\value_int64`](../../docs/core_catalog/bindings/db.lm2#L29952)
- [`db\sql\value_nochange`](../../docs/core_catalog/bindings/db.lm2#L29957)
- [`db\sql\value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L29962)
- [`db\sql\value_pointer`](../../docs/core_catalog/bindings/db.lm2#L30048)
- [`db\sql\value_subtype`](../../docs/core_catalog/bindings/db.lm2#L29967) — Finding The Subtype Of SQL Values
- [`db\sql\value_text`](../../docs/core_catalog/bindings/db.lm2#L29972)
- [`db\sql\value_text16`](../../docs/core_catalog/bindings/db.lm2#L29977)
- [`db\sql\value_text16be`](../../docs/core_catalog/bindings/db.lm2#L29982)
- [`db\sql\value_text16le`](../../docs/core_catalog/bindings/db.lm2#L29987)
- [`db\sql\value_type`](../../docs/core_catalog/bindings/db.lm2#L29992)

### User-defined function results

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 is the user-function context. The next argument supplies the result; text/blob accepts data, length and cleanup behavior. In text64, z/n is the text and byte count, and encoding selects the encoding. |

- [`db\sql\result_blob`](../../docs/core_catalog/bindings/db.lm2#L29213)
- [`db\sql\result_blob64`](../../docs/core_catalog/bindings/db.lm2#L29385)
- [`db\sql\result_double`](../../docs/core_catalog/bindings/db.lm2#L27784)
- [`db\sql\result_error`](../../docs/core_catalog/bindings/db.lm2#L28991)
- [`db\sql\result_error16`](../../docs/core_catalog/bindings/db.lm2#L28996)
- [`db\sql\result_error_code`](../../docs/core_catalog/bindings/db.lm2#L27882)
- [`db\sql\result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L29812)
- [`db\sql\result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L29817)
- [`db\sql\result_int`](../../docs/core_catalog/bindings/db.lm2#L27887)
- [`db\sql\result_int64`](../../docs/core_catalog/bindings/db.lm2#L28949)
- [`db\sql\result_null`](../../docs/core_catalog/bindings/db.lm2#L29822)
- [`db\sql\result_pointer`](../../docs/core_catalog/bindings/db.lm2#L29431)
- [`db\sql\result_str`](../../docs/core_catalog/bindings/db.lm2#L29001) — Return A Dynamic String From an SQL Function
- [`db\sql\result_subtype`](../../docs/core_catalog/bindings/db.lm2#L29518)
- [`db\sql\result_text`](../../docs/core_catalog/bindings/db.lm2#L29218)
- [`db\sql\result_text16`](../../docs/core_catalog/bindings/db.lm2#L29223)
- [`db\sql\result_text16be`](../../docs/core_catalog/bindings/db.lm2#L29228)
- [`db\sql\result_text16le`](../../docs/core_catalog/bindings/db.lm2#L29233)
- [`db\sql\result_text64`](../../docs/core_catalog/bindings/db.lm2#L29356)
- [`db\sql\result_value`](../../docs/core_catalog/bindings/db.lm2#L30028)
- [`db\sql\result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L27981)
- [`db\sql\result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28965)

### Query-result objects

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `driver` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | A result object and cell coordinates; libpq row/column indices are 0-based. A name selects a column; value/len supplies a value when constructing a result. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Result status/flags, a copy source and diagnostic settings. Proc/data sets a server-message callback and its state. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L25775)
- [`db\sql\PQclear`](../../docs/core_catalog/bindings/db.lm2#L25780)
- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L25785)
- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L25790)
- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L24503)
- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/db.lm2#L24419)
- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L25615)
- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/db.lm2#L24424)
- [`db\sql\PQfname`](../../docs/core_catalog/bindings/db.lm2#L24429)
- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L25841)
- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/db.lm2#L24434)
- [`db\sql\PQftype`](../../docs/core_catalog/bindings/db.lm2#L24449)
- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L24543)
- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L24548)
- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L24553)
- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L24774)
- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/db.lm2#L25795)
- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/db.lm2#L25805)
- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L25092)
- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L24460)
- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L25820)
- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L24679)
- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L25825)
- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L24735)
- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L25830)
- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24811)
- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L24582)
- [`db\sql\dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L23681)
- [`db\sql\dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L23977)
- [`db\sql\dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L23982)

### Receiving and delivering results

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db` | The open database connection on which the operation runs. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | An iterator, session or changeset for transferring changes. Streaming xInput/xOutput reads/writes chunks through their contexts; xFilter/xConflict handles tables and conflicts. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | Database, table, column and rowid select a blob; ppBlob receives its handle. Buffer/length and iOffset define a transfer range; ppValue receives a changeset value. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | When producing a changeset, patchset or rebase data, pp*/pn* pairs return a buffer and its byte size. Release the buffer with sqlite3_free. In sqlite3changeset_fk_conflicts, pnOut receives the number of foreign-key violations. |
| `pp` | In sqlite3changeset_start*, pp receives a changeset iterator; pass it to sqlite3changeset_finalize after traversal. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L25120)
- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L25318)
- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L24849)
- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L25125)
- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L25323)
- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L25130)
- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L25328)
- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/db.lm2#L24873)
- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L24861)
- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L25333)
- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L25810)
- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L25815)
- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L24365)
- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L24607)
- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L25433)
- [`db\sql\blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L29657) — Return The Size Of An Open BLOB
- [`db\sql\blob_close`](../../docs/core_catalog/bindings/db.lm2#L29662) — Close A BLOB Handle
- [`db\sql\blob_open`](../../docs/core_catalog/bindings/db.lm2#L29402) — Open A BLOB For Incremental I/O
- [`db\sql\blob_read`](../../docs/core_catalog/bindings/db.lm2#L29044) — Read Data From A BLOB Incrementally
- [`db\sql\blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L28939) — Move a BLOB Handle to a New Row
- [`db\sql\blob_write`](../../docs/core_catalog/bindings/db.lm2#L29057) — Write Data Into A BLOB Incrementally
- [`db\sql\changes`](../../docs/core_catalog/bindings/db.lm2#L29667) — Count The Number Of Rows Modified
- [`db\sql\changes64`](../../docs/core_catalog/bindings/db.lm2#L29672)
- [`db\sql\data_count`](../../docs/core_catalog/bindings/db.lm2#L30490) — Number of columns in a result set
- [`db\sql\extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L28003) — Enable Or Disable Extended Result Codes
- [`db\sql\last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L29757) — Last Insert Rowid
- [`db\sql\preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L29797)
- [`db\sql\set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L28954) — Set the Last Insert Rowid value.
- [`db\sql\str_value`](../../docs/core_catalog/bindings/db.lm2#L29882)
- [`db\sql\table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L30197) — Extract Metadata About A Column Of A Table
- [`db\sql\total_changes`](../../docs/core_catalog/bindings/db.lm2#L29892) — Total Number Of Rows Modified
- [`db\sql\total_changes64`](../../docs/core_catalog/bindings/db.lm2#L29897)
- [`db\sql\vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L28352) — Constraint values in xBestIndex()
- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L28268) — Add a blob to a changegroup
- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L28589)
- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L28716) — Streaming Versions of API functions.
- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L28638)
- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L28735)
- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L28643)
- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L28740)
- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L27593) — Concatenate Two Changeset Objects
- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L27683)
- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L28424) — Obtain Conflicting Row Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L30360) — Finalize A Changeset Iterator
- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L30388) — Determine The Number Of Foreign Key Constraint Violations
- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L27653) — Invert A Changeset
- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L27697)
- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L28429) — Obtain new.* Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L30365) — Advance A Changeset Iterator
- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L28434) — Obtain old.* Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L30402) — Obtain The Current Operation From A Changeset Iterator
- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L30377) — Obtain The Primary Key Definition Of A Table
- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L28446) — Create An Iterator To Traverse A Changeset
- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L28913)
- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L28460)
- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L28927)
- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L30439) — Generate A Changeset From A Session Object
- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L30412) — Return An Upper-limit For The Size Of The Changeset
- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L28896)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
