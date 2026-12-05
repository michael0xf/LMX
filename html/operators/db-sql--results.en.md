# Results, rows and columns

Results, rows and columns — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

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

- `db\sql\apr_dbd_get_entry`
- `db\sql\apr_dbd_get_row`
- `db\sql\sqlite3_column_blob`
- `db\sql\sqlite3_column_bytes`
- `db\sql\sqlite3_column_bytes16`
- `db\sql\sqlite3_column_count` — Number Of Columns In A Result Set
- `db\sql\sqlite3_column_database_name` — Source Of Data In A Query Result
- `db\sql\sqlite3_column_database_name16`
- `db\sql\sqlite3_column_decltype` — Declared Datatype Of A Query Result
- `db\sql\sqlite3_column_decltype16`
- `db\sql\sqlite3_column_double`
- `db\sql\sqlite3_column_int`
- `db\sql\sqlite3_column_int64`
- `db\sql\sqlite3_column_name` — Column Names In A Result Set
- `db\sql\sqlite3_column_name16`
- `db\sql\sqlite3_column_origin_name`
- `db\sql\sqlite3_column_origin_name16`
- `db\sql\sqlite3_column_table_name`
- `db\sql\sqlite3_column_table_name16`
- `db\sql\sqlite3_column_text`
- `db\sql\sqlite3_column_text16`
- `db\sql\sqlite3_column_type`
- `db\sql\sqlite3_column_value`

### Argument values

- `db\sql\sqlite3_value_blob` — Obtaining SQL Values
- `db\sql\sqlite3_value_bytes`
- `db\sql\sqlite3_value_bytes16`
- `db\sql\sqlite3_value_double`
- `db\sql\sqlite3_value_dup` — Copy And Free SQL Values
- `db\sql\sqlite3_value_encoding` — Report the internal text encoding state of an sqlite3_value object
- `db\sql\sqlite3_value_free`
- `db\sql\sqlite3_value_int`
- `db\sql\sqlite3_value_int64`
- `db\sql\sqlite3_value_nochange`
- `db\sql\sqlite3_value_numeric_type`
- `db\sql\sqlite3_value_pointer`
- `db\sql\sqlite3_value_subtype` — Finding The Subtype Of SQL Values
- `db\sql\sqlite3_value_text`
- `db\sql\sqlite3_value_text16`
- `db\sql\sqlite3_value_text16be`
- `db\sql\sqlite3_value_text16le`
- `db\sql\sqlite3_value_type`

### User-defined function results

- `db\sql\sqlite3_result_blob`
- `db\sql\sqlite3_result_blob64`
- `db\sql\sqlite3_result_double`
- `db\sql\sqlite3_result_error`
- `db\sql\sqlite3_result_error16`
- `db\sql\sqlite3_result_error_code`
- `db\sql\sqlite3_result_error_nomem`
- `db\sql\sqlite3_result_error_toobig`
- `db\sql\sqlite3_result_int`
- `db\sql\sqlite3_result_int64`
- `db\sql\sqlite3_result_null`
- `db\sql\sqlite3_result_pointer`
- `db\sql\sqlite3_result_str` — Return A Dynamic String From an SQL Function
- `db\sql\sqlite3_result_subtype`
- `db\sql\sqlite3_result_text`
- `db\sql\sqlite3_result_text16`
- `db\sql\sqlite3_result_text16be`
- `db\sql\sqlite3_result_text16le`
- `db\sql\sqlite3_result_text64`
- `db\sql\sqlite3_result_value`
- `db\sql\sqlite3_result_zeroblob`
- `db\sql\sqlite3_result_zeroblob64`

### Query-result objects

- `db\sql\PQbinaryTuples`
- `db\sql\PQclear`
- `db\sql\PQcmdStatus`
- `db\sql\PQcmdTuples`
- `db\sql\PQcopyResult`
- `db\sql\PQfformat`
- `db\sql\PQfireResultCreateEvents`
- `db\sql\PQfmod`
- `db\sql\PQfname`
- `db\sql\PQfnumber`
- `db\sql\PQfsize`
- `db\sql\PQftype`
- `db\sql\PQgetisnull`
- `db\sql\PQgetlength`
- `db\sql\PQgetvalue`
- `db\sql\PQmakeEmptyPGresult`
- `db\sql\PQnfields`
- `db\sql\PQntuples`
- `db\sql\PQresultAlloc`
- `db\sql\PQresultErrorField`
- `db\sql\PQresultErrorMessage`
- `db\sql\PQresultInstanceData`
- `db\sql\PQresultMemorySize`
- `db\sql\PQresultSetInstanceData`
- `db\sql\PQresultStatus`
- `db\sql\PQresultVerboseErrorMessage`
- `db\sql\PQsetvalue`
- `db\sql\apr_dbd_datum_get`
- `db\sql\apr_dbd_num_cols`
- `db\sql\apr_dbd_num_tuples`

### Receiving and delivering results

- `db\sql\PQgetAuthDataHook`
- `db\sql\PQgetCancel`
- `db\sql\PQgetCopyData`
- `db\sql\PQgetCurrentTimeUSec`
- `db\sql\PQgetResult`
- `db\sql\PQgetSSLKeyPassHook_OpenSSL`
- `db\sql\PQgetgssctx`
- `db\sql\PQgetline`
- `db\sql\PQgetlineAsync`
- `db\sql\PQgetssl`
- `db\sql\PQoidStatus`
- `db\sql\PQoidValue`
- `db\sql\PQsetChunkedRowsMode`
- `db\sql\PQsetResultAttrs`
- `db\sql\PQsetSingleRowMode`
- `db\sql\sqlite3_blob_bytes` — Return The Size Of An Open BLOB
- `db\sql\sqlite3_blob_close` — Close A BLOB Handle
- `db\sql\sqlite3_blob_open` — Open A BLOB For Incremental I/O
- `db\sql\sqlite3_blob_read` — Read Data From A BLOB Incrementally
- `db\sql\sqlite3_blob_reopen` — Move a BLOB Handle to a New Row
- `db\sql\sqlite3_blob_write` — Write Data Into A BLOB Incrementally
- `db\sql\sqlite3_changes` — Count The Number Of Rows Modified
- `db\sql\sqlite3_changes64`
- `db\sql\sqlite3_data_count` — Number of columns in a result set
- `db\sql\sqlite3_extended_result_codes` — Enable Or Disable Extended Result Codes
- `db\sql\sqlite3_last_insert_rowid` — Last Insert Rowid
- `db\sql\sqlite3_preupdate_blobwrite`
- `db\sql\sqlite3_set_last_insert_rowid` — Set the Last Insert Rowid value.
- `db\sql\sqlite3_str_value`
- `db\sql\sqlite3_table_column_metadata` — Extract Metadata About A Column Of A Table
- `db\sql\sqlite3_total_changes` — Total Number Of Rows Modified
- `db\sql\sqlite3_total_changes64`
- `db\sql\sqlite3_vtab_rhs_value` — Constraint values in xBestIndex()
- `db\sql\sqlite3changegroup_change_blob` — Add a blob to a changegroup
- `db\sql\sqlite3changeset_apply`
- `db\sql\sqlite3changeset_apply_strm` — Streaming Versions of API functions.
- `db\sql\sqlite3changeset_apply_v2`
- `db\sql\sqlite3changeset_apply_v2_strm`
- `db\sql\sqlite3changeset_apply_v3`
- `db\sql\sqlite3changeset_apply_v3_strm`
- `db\sql\sqlite3changeset_concat` — Concatenate Two Changeset Objects
- `db\sql\sqlite3changeset_concat_strm`
- `db\sql\sqlite3changeset_conflict` — Obtain Conflicting Row Values From A Changeset Iterator
- `db\sql\sqlite3changeset_finalize` — Finalize A Changeset Iterator
- `db\sql\sqlite3changeset_fk_conflicts` — Determine The Number Of Foreign Key Constraint Violations
- `db\sql\sqlite3changeset_invert` — Invert A Changeset
- `db\sql\sqlite3changeset_invert_strm`
- `db\sql\sqlite3changeset_new` — Obtain new.* Values From A Changeset Iterator
- `db\sql\sqlite3changeset_next` — Advance A Changeset Iterator
- `db\sql\sqlite3changeset_old` — Obtain old.* Values From A Changeset Iterator
- `db\sql\sqlite3changeset_op` — Obtain The Current Operation From A Changeset Iterator
- `db\sql\sqlite3changeset_pk` — Obtain The Primary Key Definition Of A Table
- `db\sql\sqlite3changeset_start` — Create An Iterator To Traverse A Changeset
- `db\sql\sqlite3changeset_start_strm`
- `db\sql\sqlite3changeset_start_v2`
- `db\sql\sqlite3changeset_start_v2_strm`
- `db\sql\sqlite3session_changeset` — Generate A Changeset From A Session Object
- `db\sql\sqlite3session_changeset_size` — Return An Upper-limit For The Size Of The Changeset
- `db\sql\sqlite3session_changeset_strm`

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
