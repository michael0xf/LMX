# Results, rows and columns

Results, rows and columns — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Group: `db\sql`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) | [Catalog](../../docs/core_catalog/catalog/base_sqlite3.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | [Catalog](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx) |

<a id="purpose-results"></a>
## Results, rows and columns

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L57)
- [`db\sql\PQclear`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L69)
- [`db\sql\PQcmdStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L73)
- [`db\sql\PQcmdTuples`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L74)
- [`db\sql\PQcopyResult`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L88)
- [`db\sql\PQfformat`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L112)
- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L114)
- [`db\sql\PQfmod`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L116)
- [`db\sql\PQfname`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L118)
- [`db\sql\PQfnumber`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L119)
- [`db\sql\PQfsize`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L123)
- [`db\sql\PQftype`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L126)
- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L128)
- [`db\sql\PQgetCancel`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L129)
- [`db\sql\PQgetCopyData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L130)
- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L131)
- [`db\sql\PQgetResult`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L132)
- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L133)
- [`db\sql\PQgetgssctx`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L134)
- [`db\sql\PQgetisnull`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L135)
- [`db\sql\PQgetlength`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L136)
- [`db\sql\PQgetline`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L137)
- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L138)
- [`db\sql\PQgetssl`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L139)
- [`db\sql\PQgetvalue`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L140)
- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L151)
- [`db\sql\PQnfields`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L154)
- [`db\sql\PQntuples`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L159)
- [`db\sql\PQoidStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L160)
- [`db\sql\PQoidValue`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L161)
- [`db\sql\PQresultAlloc`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L186)
- [`db\sql\PQresultErrorField`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L187)
- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L188)
- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L189)
- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L190)
- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L191)
- [`db\sql\PQresultStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L192)
- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L193)
- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L206)
- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L213)
- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L215)
- [`db\sql\PQsetvalue`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L220)
- [`db\sql\apr_dbd_datum_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L244)
- [`db\sql\apr_dbd_get_entry`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L248)
- [`db\sql\apr_dbd_get_row`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L250)
- [`db\sql\apr_dbd_num_cols`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L254)
- [`db\sql\apr_dbd_num_tuples`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L255)
- [`db\sql\sqlite3_blob_bytes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L100) — Return The Size Of An Open BLOB
- [`db\sql\sqlite3_blob_close`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L101) — Close A BLOB Handle
- [`db\sql\sqlite3_blob_open`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L102) — Open A BLOB For Incremental I/O
- [`db\sql\sqlite3_blob_read`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L103) — Read Data From A BLOB Incrementally
- [`db\sql\sqlite3_blob_reopen`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L104) — Move a BLOB Handle to a New Row
- [`db\sql\sqlite3_blob_write`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L105) — Write Data Into A BLOB Incrementally
- [`db\sql\sqlite3_changes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L112) — Count The Number Of Rows Modified
- [`db\sql\sqlite3_changes64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L113)
- [`db\sql\sqlite3_column_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L119)
- [`db\sql\sqlite3_column_bytes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L120)
- [`db\sql\sqlite3_column_bytes16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L121)
- [`db\sql\sqlite3_column_count`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L122) — Number Of Columns In A Result Set
- [`db\sql\sqlite3_column_database_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L123) — Source Of Data In A Query Result
- [`db\sql\sqlite3_column_database_name16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L124)
- [`db\sql\sqlite3_column_decltype`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L125) — Declared Datatype Of A Query Result
- [`db\sql\sqlite3_column_decltype16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L126)
- [`db\sql\sqlite3_column_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L127)
- [`db\sql\sqlite3_column_int`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L128)
- [`db\sql\sqlite3_column_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L129)
- [`db\sql\sqlite3_column_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L130) — Column Names In A Result Set
- [`db\sql\sqlite3_column_name16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L131)
- [`db\sql\sqlite3_column_origin_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L132)
- [`db\sql\sqlite3_column_origin_name16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L133)
- [`db\sql\sqlite3_column_table_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L134)
- [`db\sql\sqlite3_column_table_name16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L135)
- [`db\sql\sqlite3_column_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L136)
- [`db\sql\sqlite3_column_text16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L137)
- [`db\sql\sqlite3_column_type`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L138)
- [`db\sql\sqlite3_column_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L139)
- [`db\sql\sqlite3_data_count`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L159) — Number of columns in a result set
- [`db\sql\sqlite3_extended_result_codes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L186) — Enable Or Disable Extended Result Codes
- [`db\sql\sqlite3_last_insert_rowid`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L208) — Last Insert Rowid
- [`db\sql\sqlite3_preupdate_blobwrite`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L242)
- [`db\sql\sqlite3_result_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L256)
- [`db\sql\sqlite3_result_blob64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L257)
- [`db\sql\sqlite3_result_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L258)
- [`db\sql\sqlite3_result_error`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L259)
- [`db\sql\sqlite3_result_error16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L260)
- [`db\sql\sqlite3_result_error_code`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L261)
- [`db\sql\sqlite3_result_error_nomem`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L262)
- [`db\sql\sqlite3_result_error_toobig`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L263)
- [`db\sql\sqlite3_result_int`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L264)
- [`db\sql\sqlite3_result_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L265)
- [`db\sql\sqlite3_result_null`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L266)
- [`db\sql\sqlite3_result_pointer`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L267)
- [`db\sql\sqlite3_result_str`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L268) — Return A Dynamic String From an SQL Function
- [`db\sql\sqlite3_result_subtype`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L269)
- [`db\sql\sqlite3_result_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L270)
- [`db\sql\sqlite3_result_text16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L271)
- [`db\sql\sqlite3_result_text16be`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L272)
- [`db\sql\sqlite3_result_text16le`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L273)
- [`db\sql\sqlite3_result_text64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L274)
- [`db\sql\sqlite3_result_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L275)
- [`db\sql\sqlite3_result_zeroblob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L276)
- [`db\sql\sqlite3_result_zeroblob64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L277)
- [`db\sql\sqlite3_set_last_insert_rowid`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L286) — Set the Last Insert Rowid value.
- [`db\sql\sqlite3_str_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L322)
- [`db\sql\sqlite3_table_column_metadata`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L330) — Extract Metadata About A Column Of A Table
- [`db\sql\sqlite3_total_changes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L334) — Total Number Of Rows Modified
- [`db\sql\sqlite3_total_changes64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L335)
- [`db\sql\sqlite3_value_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L347) — Obtaining SQL Values
- [`db\sql\sqlite3_value_bytes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L348)
- [`db\sql\sqlite3_value_bytes16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L349)
- [`db\sql\sqlite3_value_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L350)
- [`db\sql\sqlite3_value_dup`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L351) — Copy And Free SQL Values
- [`db\sql\sqlite3_value_encoding`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L352) — Report the internal text encoding state of an sqlite3_value object
- [`db\sql\sqlite3_value_free`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L353)
- [`db\sql\sqlite3_value_int`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L355)
- [`db\sql\sqlite3_value_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L356)
- [`db\sql\sqlite3_value_nochange`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L357)
- [`db\sql\sqlite3_value_numeric_type`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L358)
- [`db\sql\sqlite3_value_pointer`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L359)
- [`db\sql\sqlite3_value_subtype`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L360) — Finding The Subtype Of SQL Values
- [`db\sql\sqlite3_value_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L361)
- [`db\sql\sqlite3_value_text16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L362)
- [`db\sql\sqlite3_value_text16be`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L363)
- [`db\sql\sqlite3_value_text16le`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L364)
- [`db\sql\sqlite3_value_type`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L365)
- [`db\sql\sqlite3_vtab_rhs_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L379) — Constraint values in xBestIndex()
- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L391) — Add a blob to a changegroup
- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L403)
- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L404) — Streaming Versions of API functions.
- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L405)
- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L406)
- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L407)
- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L408)
- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L409) — Concatenate Two Changeset Objects
- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L410)
- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L411) — Obtain Conflicting Row Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L412) — Finalize A Changeset Iterator
- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L413) — Determine The Number Of Foreign Key Constraint Violations
- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L414) — Invert A Changeset
- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L415)
- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L416) — Obtain new.* Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L417) — Advance A Changeset Iterator
- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L418) — Obtain old.* Values From A Changeset Iterator
- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L419) — Obtain The Current Operation From A Changeset Iterator
- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L420) — Obtain The Primary Key Definition Of A Table
- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L421) — Create An Iterator To Traverse A Changeset
- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L422)
- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L423)
- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L424)
- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L431) — Generate A Changeset From A Session Object
- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L432) — Return An Upper-limit For The Size Of The Changeset
- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L433)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
