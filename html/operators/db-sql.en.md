# SQL databases

SQL databases — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L30562) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L26258) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L27009) | PostgreSQL connections, SQL queries and result access. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Saving a graph in a SQLite catalog](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lm2#L4)
- [Saving a graph parsed from LMX text in a SQLite catalog](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lm2#L16)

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

- [`db\sql\PQcancelReset`](../../docs/core_catalog/bindings/db.lm2#L37575)
- [`db\sql\PQclosePrepared`](../../docs/core_catalog/bindings/db.lm2#L37583)
- [`db\sql\PQdescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L37604)
- [`db\sql\PQexec`](../../docs/core_catalog/bindings/db.lm2#L37619)
- [`db\sql\PQexecPrepared`](../../docs/core_catalog/bindings/db.lm2#L37621)
- [`db\sql\PQprepare`](../../docs/core_catalog/bindings/db.lm2#L37679)
- [`db\sql\PQsendClosePrepared`](../../docs/core_catalog/bindings/db.lm2#L37703)
- [`db\sql\PQsendDescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L37705)
- [`db\sql\PQsendPrepare`](../../docs/core_catalog/bindings/db.lm2#L37708)
- [`db\sql\PQsendQuery`](../../docs/core_catalog/bindings/db.lm2#L37709)
- [`db\sql\PQsendQueryPrepared`](../../docs/core_catalog/bindings/db.lm2#L37711)
- [`db\sql\dbd_pquery`](../../docs/core_catalog/bindings/db.lm2#L37853)
- [`db\sql\dbd_prepare`](../../docs/core_catalog/bindings/db.lm2#L37854)
- [`db\sql\dbd_pselect`](../../docs/core_catalog/bindings/db.lm2#L37855)
- [`db\sql\dbd_query`](../../docs/core_catalog/bindings/db.lm2#L37860)
- [`db\sql\exec`](../../docs/core_catalog/bindings/db.lm2#L37877) — One-Step Query Execution Interface
- [`db\sql\finalize`](../../docs/core_catalog/bindings/db.lm2#L37886) — Destroy A Prepared Statement Object
- [`db\sql\next_stmt`](../../docs/core_catalog/bindings/db.lm2#L37939) — Find the next prepared statement
- [`db\sql\prepare`](../../docs/core_catalog/bindings/db.lm2#L37950) — Compiling An SQL Statement
- [`db\sql\prepare16`](../../docs/core_catalog/bindings/db.lm2#L37951)
- [`db\sql\prepare16_v2`](../../docs/core_catalog/bindings/db.lm2#L37952)
- [`db\sql\prepare16_v3`](../../docs/core_catalog/bindings/db.lm2#L37953)
- [`db\sql\prepare_v2`](../../docs/core_catalog/bindings/db.lm2#L37954)
- [`db\sql\prepare_v3`](../../docs/core_catalog/bindings/db.lm2#L37955)
- [`db\sql\reset`](../../docs/core_catalog/bindings/db.lm2#L37968) — Reset A Prepared Statement Object
- [`db\sql\rtree_query_callback`](../../docs/core_catalog/bindings/db.lm2#L37994)
- [`db\sql\step`](../../docs/core_catalog/bindings/db.lm2#L38075) — Evaluate An SQL Statement
- [`db\sql\stmt_busy`](../../docs/core_catalog/bindings/db.lm2#L38076) — Determine If A Prepared Statement Has Been Reset
- [`db\sql\stmt_explain`](../../docs/core_catalog/bindings/db.lm2#L38077) — Change The EXPLAIN Setting For A Prepared Statement
- [`db\sql\stmt_isexplain`](../../docs/core_catalog/bindings/db.lm2#L38078) — Query The EXPLAIN Setting For A Prepared Statement
- [`db\sql\stmt_readonly`](../../docs/core_catalog/bindings/db.lm2#L38079) — Determine If An SQL Statement Writes The Database
- [`db\sql\stmt_scanstatus`](../../docs/core_catalog/bindings/db.lm2#L38080) — Prepared Statement Scan Status
- [`db\sql\stmt_scanstatus_reset`](../../docs/core_catalog/bindings/db.lm2#L38081) — Zero Scan-Status Counters
- [`db\sql\stmt_scanstatus_v2`](../../docs/core_catalog/bindings/db.lm2#L38082)
- [`db\sql\stmt_status`](../../docs/core_catalog/bindings/db.lm2#L38083) — Prepared Statement Status
- [`db\sql\str_reset`](../../docs/core_catalog/bindings/db.lm2#L38093)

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

- [`db\sql\PQconnectStartParams`](../../docs/core_catalog/bindings/db.lm2#L37589)
- [`db\sql\PQconnectdbParams`](../../docs/core_catalog/bindings/db.lm2#L37591)
- [`db\sql\PQescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L37613)
- [`db\sql\PQescapeByteaConn`](../../docs/core_catalog/bindings/db.lm2#L37614)
- [`db\sql\PQescapeIdentifier`](../../docs/core_catalog/bindings/db.lm2#L37615)
- [`db\sql\PQescapeLiteral`](../../docs/core_catalog/bindings/db.lm2#L37616)
- [`db\sql\PQescapeString`](../../docs/core_catalog/bindings/db.lm2#L37617)
- [`db\sql\PQescapeStringConn`](../../docs/core_catalog/bindings/db.lm2#L37618)
- [`db\sql\PQexecParams`](../../docs/core_catalog/bindings/db.lm2#L37620)
- [`db\sql\PQnparams`](../../docs/core_catalog/bindings/db.lm2#L37666)
- [`db\sql\PQparameterStatus`](../../docs/core_catalog/bindings/db.lm2#L37671)
- [`db\sql\PQparamtype`](../../docs/core_catalog/bindings/db.lm2#L37672)
- [`db\sql\PQpingParams`](../../docs/core_catalog/bindings/db.lm2#L37675)
- [`db\sql\PQsendQueryParams`](../../docs/core_catalog/bindings/db.lm2#L37710)
- [`db\sql\PQunescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L37738)
- [`db\sql\dbd_escape`](../../docs/core_catalog/bindings/db.lm2#L37839)
- [`db\sql\bind_blob`](../../docs/core_catalog/bindings/db.lm2#L37751)
- [`db\sql\bind_blob64`](../../docs/core_catalog/bindings/db.lm2#L37752)
- [`db\sql\bind_double`](../../docs/core_catalog/bindings/db.lm2#L37753)
- [`db\sql\bind_int`](../../docs/core_catalog/bindings/db.lm2#L37754)
- [`db\sql\bind_int64`](../../docs/core_catalog/bindings/db.lm2#L37755)
- [`db\sql\bind_null`](../../docs/core_catalog/bindings/db.lm2#L37756)
- [`db\sql\bind_parameter_count`](../../docs/core_catalog/bindings/db.lm2#L37757) — Number Of SQL Parameters
- [`db\sql\bind_parameter_index`](../../docs/core_catalog/bindings/db.lm2#L37758) — Index Of A Parameter With A Given Name
- [`db\sql\bind_parameter_name`](../../docs/core_catalog/bindings/db.lm2#L37759) — Name Of A Host Parameter
- [`db\sql\bind_pointer`](../../docs/core_catalog/bindings/db.lm2#L37760)
- [`db\sql\bind_text`](../../docs/core_catalog/bindings/db.lm2#L37761)
- [`db\sql\bind_text16`](../../docs/core_catalog/bindings/db.lm2#L37762)
- [`db\sql\bind_text64`](../../docs/core_catalog/bindings/db.lm2#L37763)
- [`db\sql\bind_value`](../../docs/core_catalog/bindings/db.lm2#L37764)
- [`db\sql\bind_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L37765)
- [`db\sql\bind_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L37766)
- [`db\sql\carray_bind`](../../docs/core_catalog/bindings/db.lm2#L37776)
- [`db\sql\carray_bind_v2`](../../docs/core_catalog/bindings/db.lm2#L37777) — Bind array values to the CARRAY table-valued function
- [`db\sql\clear_bindings`](../../docs/core_catalog/bindings/db.lm2#L37780) — Reset All Bindings On A Prepared Statement
- [`db\sql\transfer_bindings`](../../docs/core_catalog/bindings/db.lm2#L38110)
- [`db\sql\uri_parameter`](../../docs/core_catalog/bindings/db.lm2#L38117) — Obtain Values For URI Parameters
- [`db\sql\value_frombind`](../../docs/core_catalog/bindings/db.lm2#L38126)

<a id="purpose-large-objects"></a>
## Large objects and streaming data

Open a PostgreSQL large object through its own descriptor. COPY transfers rows or blocks as a stream and has separate completion operations.

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `fd`, `lobjId`, `filename`, `mode` | A PostgreSQL large-object ID and the handle returned by lo_open; mode sets access, and filename selects an import/export file. |
| `len`, `buf`, `offset`, `whence`, `buffer`, `nbytes`, `errormsg` | Data and chunk size for lo/COPY; offset and whence specify a seek. On COPY completion, errormsg supplies the server with a transfer-failure reason. |

- [`db\sql\PQputCopyData`](../../docs/core_catalog/bindings/db.lm2#L37683)
- [`db\sql\PQputCopyEnd`](../../docs/core_catalog/bindings/db.lm2#L37684)
- [`db\sql\PQputline`](../../docs/core_catalog/bindings/db.lm2#L37685)
- [`db\sql\lo_close`](../../docs/core_catalog/bindings/db.lm2#L37907)
- [`db\sql\lo_creat`](../../docs/core_catalog/bindings/db.lm2#L37908)
- [`db\sql\lo_create`](../../docs/core_catalog/bindings/db.lm2#L37909)
- [`db\sql\lo_export`](../../docs/core_catalog/bindings/db.lm2#L37910)
- [`db\sql\lo_import`](../../docs/core_catalog/bindings/db.lm2#L37911)
- [`db\sql\lo_import_with_oid`](../../docs/core_catalog/bindings/db.lm2#L37912)
- [`db\sql\lo_lseek`](../../docs/core_catalog/bindings/db.lm2#L37913)
- [`db\sql\lo_lseek64`](../../docs/core_catalog/bindings/db.lm2#L37914)
- [`db\sql\lo_open`](../../docs/core_catalog/bindings/db.lm2#L37915)
- [`db\sql\lo_read`](../../docs/core_catalog/bindings/db.lm2#L37916)
- [`db\sql\lo_tell`](../../docs/core_catalog/bindings/db.lm2#L37917)
- [`db\sql\lo_tell64`](../../docs/core_catalog/bindings/db.lm2#L37918)
- [`db\sql\lo_truncate`](../../docs/core_catalog/bindings/db.lm2#L37919)
- [`db\sql\lo_truncate64`](../../docs/core_catalog/bindings/db.lm2#L37920)
- [`db\sql\lo_unlink`](../../docs/core_catalog/bindings/db.lm2#L37921)
- [`db\sql\lo_write`](../../docs/core_catalog/bindings/db.lm2#L37922)

<a id="purpose-extensions"></a>
## Custom functions and extensions

An SQLite extension registers functions, aggregates, collations or virtual tables. A callback receives call context and arguments, then reports its result through the SQLite API.

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `eTextRep`, `zName`, `nArg`, `zFunctionName`, `pApp`, `pArg`, `pClientData`, `zFuncName` | Function/collation name, argument count, encoding and user state available to SQLite callbacks. |
| `xStep`, `xFinal`, `xDestroy`, `xFunc`, `xCompare`, `xEntryPoint`, `xValue`, `xInverse` | Scalar/aggregate/window function, comparison and state-cleanup callbacks; xEntryPoint supplies an extension entry point. |
| `zFile`, `zProc`, `pzErrMsg`, `zVfsName`, `makeDflt`, `onoff` | Library/entry-point name and error-message storage, or a VFS name and default-selection flag. onoff enables the corresponding feature. |

- [`db\sql\aggregate_context`](../../docs/core_catalog/bindings/db.lm2#L37742) — Obtain Aggregate Function Context
- [`db\sql\aggregate_count`](../../docs/core_catalog/bindings/db.lm2#L37743)
- [`db\sql\auto_extension`](../../docs/core_catalog/bindings/db.lm2#L37744)
- [`db\sql\cancel_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L37775)
- [`db\sql\collation_needed`](../../docs/core_catalog/bindings/db.lm2#L37783) — Collation Needed Callbacks
- [`db\sql\collation_needed16`](../../docs/core_catalog/bindings/db.lm2#L37784)
- [`db\sql\create_collation`](../../docs/core_catalog/bindings/db.lm2#L37813) — Define New Collating Sequences
- [`db\sql\create_collation16`](../../docs/core_catalog/bindings/db.lm2#L37814)
- [`db\sql\create_collation_v2`](../../docs/core_catalog/bindings/db.lm2#L37815)
- [`db\sql\create_function`](../../docs/core_catalog/bindings/db.lm2#L37817) — Create Or Redefine SQL Functions
- [`db\sql\create_function16`](../../docs/core_catalog/bindings/db.lm2#L37818)
- [`db\sql\create_function_v2`](../../docs/core_catalog/bindings/db.lm2#L37819)
- [`db\sql\create_module`](../../docs/core_catalog/bindings/db.lm2#L37820) — Register A Virtual Table Implementation
- [`db\sql\create_module_v2`](../../docs/core_catalog/bindings/db.lm2#L37821)
- [`db\sql\create_window_function`](../../docs/core_catalog/bindings/db.lm2#L37822)
- [`db\sql\declare_vtab`](../../docs/core_catalog/bindings/db.lm2#L37867) — Declare The Schema Of A Virtual Table
- [`db\sql\drop_modules`](../../docs/core_catalog/bindings/db.lm2#L37869) — Remove Unnecessary Virtual Table Implementations
- [`db\sql\enable_load_extension`](../../docs/core_catalog/bindings/db.lm2#L37870) — Enable Or Disable Extension Loading
- [`db\sql\load_extension`](../../docs/core_catalog/bindings/db.lm2#L37923) — Load An Extension
- [`db\sql\overload_function`](../../docs/core_catalog/bindings/db.lm2#L37946) — Overload A Function For A Virtual Table
- [`db\sql\reset_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L37969) — Reset Automatic Extension Loading
- [`db\sql\vfs_find`](../../docs/core_catalog/bindings/db.lm2#L38138) — Virtual File System Objects
- [`db\sql\vfs_register`](../../docs/core_catalog/bindings/db.lm2#L38139)
- [`db\sql\vfs_unregister`](../../docs/core_catalog/bindings/db.lm2#L38140)
- [`db\sql\vtab_collation`](../../docs/core_catalog/bindings/db.lm2#L38143) — Determine The Collation For a Virtual Table Constraint
- [`db\sql\vtab_config`](../../docs/core_catalog/bindings/db.lm2#L38144) — Virtual Table Interface Configuration
- [`db\sql\vtab_distinct`](../../docs/core_catalog/bindings/db.lm2#L38145) — Determine if a virtual table query is DISTINCT
- [`db\sql\vtab_in`](../../docs/core_catalog/bindings/db.lm2#L38146) — Identify and handle IN constraints in xBestIndex
- [`db\sql\vtab_in_first`](../../docs/core_catalog/bindings/db.lm2#L38147) — Find all elements on the right-hand side of an IN constraint.
- [`db\sql\vtab_in_next`](../../docs/core_catalog/bindings/db.lm2#L38148)
- [`db\sql\vtab_nochange`](../../docs/core_catalog/bindings/db.lm2#L38149) — Determine If Virtual Table Column Access Is For UPDATE
- [`db\sql\vtab_on_conflict`](../../docs/core_catalog/bindings/db.lm2#L38150) — Determine The Virtual Table Conflict Policy

[All operator groups](../operators.en.md)
