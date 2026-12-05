# Results, rows and columns

Results, rows and columns — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L30562) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L26258) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L27009) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-results"></a>
## Results, rows and columns

A result exposes rows and columns, their types, lengths and NULL flags. Read values while their owning result or statement is alive; text and binary representations are explicit choices.

### Columns of the current row

| Arguments | Meaning and use |
| --- | --- |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | For sqlite3_column_*, arg1/pStmt is the statement positioned on a row, and arg2/iCol is a 0-based column index. APR first obtains row by rownum, then reads col. |

- [`db\sql\dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L37841)
- [`db\sql\dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L37843)
- [`db\sql\column_blob`](../../docs/core_catalog/bindings/db.lm2#L37785)
- [`db\sql\column_bytes`](../../docs/core_catalog/bindings/db.lm2#L37786)
- [`db\sql\column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L37787)
- [`db\sql\column_count`](../../docs/core_catalog/bindings/db.lm2#L37788) — Number Of Columns In A Result Set
- [`db\sql\column_database_name`](../../docs/core_catalog/bindings/db.lm2#L37789) — Source Of Data In A Query Result
- [`db\sql\column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L37790)
- [`db\sql\column_decltype`](../../docs/core_catalog/bindings/db.lm2#L37791) — Declared Datatype Of A Query Result
- [`db\sql\column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L37792)
- [`db\sql\column_double`](../../docs/core_catalog/bindings/db.lm2#L37793)
- [`db\sql\column_int`](../../docs/core_catalog/bindings/db.lm2#L37794)
- [`db\sql\column_int64`](../../docs/core_catalog/bindings/db.lm2#L37795)
- [`db\sql\column_name`](../../docs/core_catalog/bindings/db.lm2#L37796) — Column Names In A Result Set
- [`db\sql\column_name16`](../../docs/core_catalog/bindings/db.lm2#L37797)
- [`db\sql\column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L37798)
- [`db\sql\column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L37799)
- [`db\sql\column_table_name`](../../docs/core_catalog/bindings/db.lm2#L37800)
- [`db\sql\column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L37801)
- [`db\sql\column_text`](../../docs/core_catalog/bindings/db.lm2#L37802)
- [`db\sql\column_text16`](../../docs/core_catalog/bindings/db.lm2#L37803)
- [`db\sql\column_type`](../../docs/core_catalog/bindings/db.lm2#L37804)
- [`db\sql\column_value`](../../docs/core_catalog/bindings/db.lm2#L37805)

### Argument values

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | arg1 is the sqlite3_value to read, copy or release. For sqlite3_value_pointer, arg2 is the type name used to check the stored pointer. |

- [`db\sql\value_blob`](../../docs/core_catalog/bindings/db.lm2#L38119) — Obtaining SQL Values
- [`db\sql\value_bytes`](../../docs/core_catalog/bindings/db.lm2#L38120)
- [`db\sql\value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L38121)
- [`db\sql\value_double`](../../docs/core_catalog/bindings/db.lm2#L38122)
- [`db\sql\value_dup`](../../docs/core_catalog/bindings/db.lm2#L38123) — Copy And Free SQL Values
- [`db\sql\value_encoding`](../../docs/core_catalog/bindings/db.lm2#L38124) — Report the internal text encoding state of an sqlite3_value object
- [`db\sql\value_free`](../../docs/core_catalog/bindings/db.lm2#L38125)
- [`db\sql\value_int`](../../docs/core_catalog/bindings/db.lm2#L38127)
- [`db\sql\value_int64`](../../docs/core_catalog/bindings/db.lm2#L38128)
- [`db\sql\value_nochange`](../../docs/core_catalog/bindings/db.lm2#L38129)
- [`db\sql\value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L38130)
- [`db\sql\value_pointer`](../../docs/core_catalog/bindings/db.lm2#L38131)
- [`db\sql\value_subtype`](../../docs/core_catalog/bindings/db.lm2#L38132) — Finding The Subtype Of SQL Values
- [`db\sql\value_text`](../../docs/core_catalog/bindings/db.lm2#L38133)
- [`db\sql\value_text16`](../../docs/core_catalog/bindings/db.lm2#L38134)
- [`db\sql\value_text16be`](../../docs/core_catalog/bindings/db.lm2#L38135)
- [`db\sql\value_text16le`](../../docs/core_catalog/bindings/db.lm2#L38136)
- [`db\sql\value_type`](../../docs/core_catalog/bindings/db.lm2#L38137)

### User-defined function results

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 is the user-function context. The next argument supplies the result; text/blob accepts data, length and cleanup behavior. In text64, z/n is the text and byte count, and encoding selects the encoding. |

- [`db\sql\result_blob`](../../docs/core_catalog/bindings/db.lm2#L37970)
- [`db\sql\result_blob64`](../../docs/core_catalog/bindings/db.lm2#L37971)
- [`db\sql\result_double`](../../docs/core_catalog/bindings/db.lm2#L37972)
- [`db\sql\result_error`](../../docs/core_catalog/bindings/db.lm2#L37973)
- [`db\sql\result_error16`](../../docs/core_catalog/bindings/db.lm2#L37974)
- [`db\sql\result_error_code`](../../docs/core_catalog/bindings/db.lm2#L37975)
- [`db\sql\result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L37976)
- [`db\sql\result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L37977)
- [`db\sql\result_int`](../../docs/core_catalog/bindings/db.lm2#L37978)
- [`db\sql\result_int64`](../../docs/core_catalog/bindings/db.lm2#L37979)
- [`db\sql\result_null`](../../docs/core_catalog/bindings/db.lm2#L37980)
- [`db\sql\result_pointer`](../../docs/core_catalog/bindings/db.lm2#L37981)
- [`db\sql\result_str`](../../docs/core_catalog/bindings/db.lm2#L37982) — Return A Dynamic String From an SQL Function
- [`db\sql\result_subtype`](../../docs/core_catalog/bindings/db.lm2#L37983)
- [`db\sql\result_text`](../../docs/core_catalog/bindings/db.lm2#L37984)
- [`db\sql\result_text16`](../../docs/core_catalog/bindings/db.lm2#L37985)
- [`db\sql\result_text16be`](../../docs/core_catalog/bindings/db.lm2#L37986)
- [`db\sql\result_text16le`](../../docs/core_catalog/bindings/db.lm2#L37987)
- [`db\sql\result_text64`](../../docs/core_catalog/bindings/db.lm2#L37988)
- [`db\sql\result_value`](../../docs/core_catalog/bindings/db.lm2#L37989)
- [`db\sql\result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L37990)
- [`db\sql\result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L37991)

### Query-result objects

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `driver` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | A result object and cell coordinates; libpq row/column indices are 0-based. A name selects a column; value/len supplies a value when constructing a result. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Result status/flags, a copy source and diagnostic settings. Proc/data sets a server-message callback and its state. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L37568)
- [`db\sql\PQclear`](../../docs/core_catalog/bindings/db.lm2#L37580)
- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L37584)
- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L37585)
- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L37599)
- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/db.lm2#L37623)
- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L37625)
- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/db.lm2#L37627)
- [`db\sql\PQfname`](../../docs/core_catalog/bindings/db.lm2#L37629)
- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L37630)
- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/db.lm2#L37633)
- [`db\sql\PQftype`](../../docs/core_catalog/bindings/db.lm2#L37636)
- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L37645)
- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L37646)
- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L37650)
- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L37661)
- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/db.lm2#L37664)
- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/db.lm2#L37667)
- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L37694)
- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L37695)
- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L37696)
- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L37697)
- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L37698)
- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L37699)
- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L37700)
- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L37701)
- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L37727)
- [`db\sql\dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L37837)
- [`db\sql\dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L37847)
- [`db\sql\dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L37848)

### Receiving and delivering results

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db` | The open database connection on which the operation runs. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | An iterator, session or changeset for transferring changes. Streaming xInput/xOutput reads/writes chunks through their contexts; xFilter/xConflict handles tables and conflicts. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | Database, table, column and rowid select a blob; ppBlob receives its handle. Buffer/length and iOffset define a transfer range; ppValue receives a changeset value. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | When producing a changeset, patchset or rebase data, pp*/pn* pairs return a buffer and its byte size. Release the buffer with sqlite3_free. In sqlite3changeset_fk_conflicts, pnOut receives the number of foreign-key violations. |
| `pp` | In sqlite3changeset_start*, pp receives a changeset iterator; pass it to sqlite3changeset_finalize after traversal. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L37638)
- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L37639)
- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L37640)
- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L37641)
- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L37642)
- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L37643)
- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L37644)
- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/db.lm2#L37647)
- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L37648)
- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L37649)
- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L37668)
- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L37669)
- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L37714)
- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L37721)
- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L37723)
- [`db\sql\blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L37767) — Return The Size Of An Open BLOB
- [`db\sql\blob_close`](../../docs/core_catalog/bindings/db.lm2#L37768) — Close A BLOB Handle
- [`db\sql\blob_open`](../../docs/core_catalog/bindings/db.lm2#L37769) — Open A BLOB For Incremental I/O
- [`db\sql\blob_read`](../../docs/core_catalog/bindings/db.lm2#L37770) — Read Data From A BLOB Incrementally
- [`db\sql\blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L37771) — Move a BLOB Handle to a New Row
- [`db\sql\blob_write`](../../docs/core_catalog/bindings/db.lm2#L37772) — Write Data Into A BLOB Incrementally
- [`db\sql\changes`](../../docs/core_catalog/bindings/db.lm2#L37778) — Count The Number Of Rows Modified
- [`db\sql\changes64`](../../docs/core_catalog/bindings/db.lm2#L37779)
- [`db\sql\data_count`](../../docs/core_catalog/bindings/db.lm2#L37823) — Number of columns in a result set
- [`db\sql\extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L37881) — Enable Or Disable Extended Result Codes
- [`db\sql\last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L37903) — Last Insert Rowid
- [`db\sql\preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L37956)
- [`db\sql\set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L38000) — Set the Last Insert Rowid value.
- [`db\sql\str_value`](../../docs/core_catalog/bindings/db.lm2#L38095)
- [`db\sql\table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L38102) — Extract Metadata About A Column Of A Table
- [`db\sql\total_changes`](../../docs/core_catalog/bindings/db.lm2#L38106) — Total Number Of Rows Modified
- [`db\sql\total_changes64`](../../docs/core_catalog/bindings/db.lm2#L38107)
- [`db\sql\vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L38151) — Constraint values in xBestIndex()
- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L38018) — Add a blob to a changegroup
- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L38030)
- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L38031) — Streaming Versions of API functions.
- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L38032)
- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L38033)
- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L38034)
- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L38035)
- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L38036) — Concatenate Two Changeset Objects
- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L38037)
- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L38038) — Obtain Conflicting Row Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L38039) — Finalize A Changeset Iterator
- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L38040) — Determine The Number Of Foreign Key Constraint Violations
- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L38041) — Invert A Changeset
- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L38042)
- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L38043) — Obtain new.* Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L38044) — Advance A Changeset Iterator
- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L38045) — Obtain old.* Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L38046) — Obtain The Current Operation From A Changeset Iterator
- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L38047) — Obtain The Primary Key Definition Of A Table
- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L38048) — Create An Iterator To Traverse A Changeset
- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L38049)
- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L38050)
- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L38051)
- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L38058) — Generate A Changeset From A Session Object
- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L38059) — Return An Upper-limit For The Size Of The Changeset
- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L38060)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
