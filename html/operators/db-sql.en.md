# SQL databases

SQL databases — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | PostgreSQL connections, SQL queries and result access. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Saving a graph in a SQLite catalog](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lmx#L4)
- [Saving a graph parsed from LMX text in a SQLite catalog](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lmx#L17)

## Related groups

- [Vector search in SQL](db-sql-vector.en.md) — `db\sql\vector`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Connections and options](db-sql--connection.en.md) | 82 |
| [Results, rows and columns](db-sql--results.en.md) | 152 |
| [Transactions and persistence](db-sql--transactions.en.md) | 55 |
| [Diagnostics and resources](db-sql--diagnostics.en.md) | 178 |

## Contents

- [Statement preparation and execution](#purpose-statements)
- [Parameters and value binding](#purpose-binding)
- [Large objects and streaming data](#purpose-large-objects)
- [Custom functions and extensions](#purpose-extensions)

<a id="purpose-statements"></a>
## Statement preparation and execution

A prepared statement separates SQL from parameter values. SQLite steps through it and releases it with finalize; libpq returns a result object or retrieves it after asynchronous submission.

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db`, `handle`, `pDb` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `pStmt`, `zSql`, `nByte`, `ppStmt`, `pzTail`, `query`, `statement`, `stmt` | SQL text and a prepared statement. SQLite prepare receives nByte bytes, returns the statement through ppStmt and points pzTail at remaining text. |
| `stmtName`, `nParams`, `paramTypes`, `paramValues`, `paramLengths`, `paramFormats`, `resultFormat` | A prepared-statement name and libpq parameter arrays. Each index joins a type, value, length and text/binary format; resultFormat selects reply representation. |
| `nargs`, `args`, `nrows`, `res` | Query arguments and result storage: affected-row count, result object or a flat SQLite table with its dimensions. |
| `prepFlags`, `callback`, `errmsg`, `pContext`, `xDestructor`, `label`, `random` | Prepare flags, row callback and its state; errmsg receives error text. Label names an APR prepared query, and random selects result-row access mode. |

- [`db\sql\PQcancelReset`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1834)
- [`db\sql\PQclosePrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1933)
- [`db\sql\PQdescribePrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2196)
- [`db\sql\PQexec`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2390)
- [`db\sql\PQexecPrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2422)
- [`db\sql\PQprepare`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3108)
- [`db\sql\PQsendClosePrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3423)
- [`db\sql\PQsendDescribePrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3449)
- [`db\sql\PQsendPrepare`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3486)
- [`db\sql\PQsendQuery`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3502)
- [`db\sql\PQsendQueryPrepared`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3534)
- [`db\sql\apr_dbd_pquery`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4347)
- [`db\sql\apr_dbd_prepare`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4365)
- [`db\sql\apr_dbd_pselect`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4382)
- [`db\sql\apr_dbd_query`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4471)
- [`db\sql\sqlite3_exec`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4692) — One-Step Query Execution Interface
- [`db\sql\sqlite3_finalize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4808) — Destroy A Prepared Statement Object
- [`db\sql\sqlite3_next_stmt`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5222) — Find the next prepared statement
- [`db\sql\sqlite3_prepare`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5302) — Compiling An SQL Statement
- [`db\sql\sqlite3_prepare16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5318)
- [`db\sql\sqlite3_prepare16_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5334)
- [`db\sql\sqlite3_prepare16_v3`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5350)
- [`db\sql\sqlite3_prepare_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5367)
- [`db\sql\sqlite3_prepare_v3`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5383)
- [`db\sql\sqlite3_reset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5546) — Reset A Prepared Statement Object
- [`db\sql\sqlite3_rtree_query_callback`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5890)
- [`db\sql\sqlite3_step`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6152) — Evaluate An SQL Statement
- [`db\sql\sqlite3_stmt_busy`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6164) — Determine If A Prepared Statement Has Been Reset
- [`db\sql\sqlite3_stmt_explain`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6176) — Change The EXPLAIN Setting For A Prepared Statement
- [`db\sql\sqlite3_stmt_isexplain`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6189) — Query The EXPLAIN Setting For A Prepared Statement
- [`db\sql\sqlite3_stmt_readonly`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6201) — Determine If An SQL Statement Writes The Database
- [`db\sql\sqlite3_stmt_scanstatus`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6213) — Prepared Statement Scan Status
- [`db\sql\sqlite3_stmt_scanstatus_reset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6228) — Zero Scan-Status Counters
- [`db\sql\sqlite3_stmt_scanstatus_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6240)
- [`db\sql\sqlite3_stmt_status`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6256) — Prepared Statement Status
- [`db\sql\sqlite3_str_reset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6385)

<a id="purpose-binding"></a>
## Parameters and value binding

Pass parameters separately from SQL text. Escaping functions help construct text, whereas bind and execParams supply parameter values; buffer length, format and lifetime remain significant.

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `nParams`, `paramTypes`, `paramValues`, `paramLengths`, `paramFormats`, `resultFormat` | A prepared-statement name and libpq parameter arrays. Each index joins a type, value, length and text/binary format; resultFormat selects reply representation. |
| `arg1`, `arg2`, `arg3`, `arg5`, `arg4` | In sqlite3_bind_*, arg1 is the prepared statement, arg2 is its 1-based parameter index, followed by the value. For text/blob, arg4 gives length and arg5 cleanup behavior; bind_null needs only the first two. |
| `pStmt`, `i`, `aData`, `nData`, `mFlags`, `xDel`, `paramName`, `param_num` | A name or index selects the bound parameter; aData/nData supplies data and size, and a cleanup callback determines the lifetime of supplied memory. |
| `from`, `from_length`, `to`, `to_length`, `str`, `len`, `string`, `retbuflen` | Input text and length for escaping, an output buffer or allocated output with its length. Error reports escaping failure. |

- [`db\sql\PQconnectStartParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2005)
- [`db\sql\PQconnectdbParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2031)
- [`db\sql\PQescapeBytea`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2303)
- [`db\sql\PQescapeByteaConn`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2317)
- [`db\sql\PQescapeIdentifier`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2332)
- [`db\sql\PQescapeLiteral`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2346)
- [`db\sql\PQescapeString`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2360)
- [`db\sql\PQescapeStringConn`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2374)
- [`db\sql\PQexecParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2403)
- [`db\sql\PQnparams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2948)
- [`db\sql\PQparameterStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3008)
- [`db\sql\PQparamtype`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3021)
- [`db\sql\PQpingParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3058)
- [`db\sql\PQsendQueryParams`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3515)
- [`db\sql\PQunescapeBytea`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3894)
- [`db\sql\apr_dbd_escape`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4145)
- [`db\sql\sqlite3_bind_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3406)
- [`db\sql\sqlite3_bind_blob64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3422)
- [`db\sql\sqlite3_bind_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3438)
- [`db\sql\sqlite3_bind_int`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3452)
- [`db\sql\sqlite3_bind_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3466)
- [`db\sql\sqlite3_bind_null`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3480)
- [`db\sql\sqlite3_bind_parameter_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3493) — Number Of SQL Parameters
- [`db\sql\sqlite3_bind_parameter_index`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3505) — Index Of A Parameter With A Given Name
- [`db\sql\sqlite3_bind_parameter_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3518) — Name Of A Host Parameter
- [`db\sql\sqlite3_bind_pointer`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3531)
- [`db\sql\sqlite3_bind_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3547)
- [`db\sql\sqlite3_bind_text16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3563)
- [`db\sql\sqlite3_bind_text64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3579)
- [`db\sql\sqlite3_bind_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3596)
- [`db\sql\sqlite3_bind_zeroblob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3610)
- [`db\sql\sqlite3_bind_zeroblob64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3624)
- [`db\sql\sqlite3_carray_bind`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3762)
- [`db\sql\sqlite3_carray_bind_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3779) — Bind array values to the CARRAY table-valued function
- [`db\sql\sqlite3_clear_bindings`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3821) — Reset All Bindings On A Prepared Statement
- [`db\sql\sqlite3_transfer_bindings`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6588)
- [`db\sql\sqlite3_uri_parameter`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6683) — Obtain Values For URI Parameters
- [`db\sql\sqlite3_value_frombind`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6792)

<a id="purpose-large-objects"></a>
## Large objects and streaming data

Open a PostgreSQL large object through its own descriptor. COPY transfers rows or blocks as a stream and has separate completion operations.

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `fd`, `lobjId`, `filename`, `mode` | A PostgreSQL large-object ID and the handle returned by lo_open; mode sets access, and filename selects an import/export file. |
| `len`, `buf`, `offset`, `whence`, `buffer`, `nbytes`, `errormsg` | Data and chunk size for lo/COPY; offset and whence specify a seek. On COPY completion, errormsg supplies the server with a transfer-failure reason. |

- [`db\sql\PQputCopyData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3166)
- [`db\sql\PQputCopyEnd`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3180)
- [`db\sql\PQputline`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3193)
- [`db\sql\lo_close`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3931)
- [`db\sql\lo_creat`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3944)
- [`db\sql\lo_create`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3957)
- [`db\sql\lo_export`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3970)
- [`db\sql\lo_import`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3984)
- [`db\sql\lo_import_with_oid`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3997)
- [`db\sql\lo_lseek`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4011)
- [`db\sql\lo_lseek64`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4026)
- [`db\sql\lo_open`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4041)
- [`db\sql\lo_read`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4055)
- [`db\sql\lo_tell`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4070)
- [`db\sql\lo_tell64`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4083)
- [`db\sql\lo_truncate`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4096)
- [`db\sql\lo_truncate64`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4110)
- [`db\sql\lo_unlink`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4124)
- [`db\sql\lo_write`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L4137)

<a id="purpose-extensions"></a>
## Custom functions and extensions

An SQLite extension registers functions, aggregates, collations or virtual tables. A callback receives call context and arguments, then reports its result through the SQLite API.

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `eTextRep`, `zName`, `nArg`, `zFunctionName`, `pApp`, `pArg`, `pClientData`, `zFuncName` | Function/collation name, argument count, encoding and user state available to SQLite callbacks. |
| `xStep`, `xFinal`, `xDestroy`, `xFunc`, `xCompare`, `xEntryPoint`, `xValue`, `xInverse` | Scalar/aggregate/window function, comparison and state-cleanup callbacks; xEntryPoint supplies an extension entry point. |
| `zFile`, `zProc`, `pzErrMsg`, `zVfsName`, `makeDflt`, `onoff` | Library/entry-point name and error-message storage, or a VFS name and default-selection flag. onoff enables the corresponding feature. |

- [`db\sql\sqlite3_aggregate_context`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3290) — Obtain Aggregate Function Context
- [`db\sql\sqlite3_aggregate_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3303)
- [`db\sql\sqlite3_auto_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3315)
- [`db\sql\sqlite3_cancel_auto_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3750)
- [`db\sql\sqlite3_collation_needed`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3857) — Collation Needed Callbacks
- [`db\sql\sqlite3_collation_needed16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3871)
- [`db\sql\sqlite3_create_collation`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4244) — Define New Collating Sequences
- [`db\sql\sqlite3_create_collation16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4260)
- [`db\sql\sqlite3_create_collation_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4276)
- [`db\sql\sqlite3_create_function`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4309) — Create Or Redefine SQL Functions
- [`db\sql\sqlite3_create_function16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4328)
- [`db\sql\sqlite3_create_function_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4347)
- [`db\sql\sqlite3_create_module`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4367) — Register A Virtual Table Implementation
- [`db\sql\sqlite3_create_module_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4382)
- [`db\sql\sqlite3_create_window_function`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4398)
- [`db\sql\sqlite3_declare_vtab`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4576) — Declare The Schema Of A Virtual Table
- [`db\sql\sqlite3_drop_modules`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4606) — Remove Unnecessary Virtual Table Implementations
- [`db\sql\sqlite3_enable_load_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4619) — Enable Or Disable Extension Loading
- [`db\sql\sqlite3_load_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5023) — Load An Extension
- [`db\sql\sqlite3_overload_function`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5288) — Overload A Function For A Virtual Table
- [`db\sql\sqlite3_reset_auto_extension`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3239) — Reset Automatic Extension Loading
- [`db\sql\sqlite3_vfs_find`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6937) — Virtual File System Objects
- [`db\sql\sqlite3_vfs_register`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6949)
- [`db\sql\sqlite3_vfs_unregister`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6962)
- [`db\sql\sqlite3_vtab_collation`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7002) — Determine The Collation For a Virtual Table Constraint
- [`db\sql\sqlite3_vtab_config`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7015) — Virtual Table Interface Configuration
- [`db\sql\sqlite3_vtab_distinct`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7029) — Determine if a virtual table query is DISTINCT
- [`db\sql\sqlite3_vtab_in`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7041) — Identify and handle IN constraints in xBestIndex
- [`db\sql\sqlite3_vtab_in_first`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7055) — Find all elements on the right-hand side of an IN constraint.
- [`db\sql\sqlite3_vtab_in_next`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7068)
- [`db\sql\sqlite3_vtab_nochange`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7081) — Determine If Virtual Table Column Access Is For UPDATE
- [`db\sql\sqlite3_vtab_on_conflict`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7093) — Determine The Virtual Table Conflict Policy

[All operator groups](../operators.en.md)
