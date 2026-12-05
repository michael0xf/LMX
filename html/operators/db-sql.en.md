# SQL databases

SQL databases — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md)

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

- `db\sql\PQcancelReset`
- `db\sql\PQclosePrepared`
- `db\sql\PQdescribePrepared`
- `db\sql\PQexec`
- `db\sql\PQexecPrepared`
- `db\sql\PQprepare`
- `db\sql\PQsendClosePrepared`
- `db\sql\PQsendDescribePrepared`
- `db\sql\PQsendPrepare`
- `db\sql\PQsendQuery`
- `db\sql\PQsendQueryPrepared`
- `db\sql\apr_dbd_pquery`
- `db\sql\apr_dbd_prepare`
- `db\sql\apr_dbd_pselect`
- `db\sql\apr_dbd_query`
- `db\sql\sqlite3_exec` — One-Step Query Execution Interface
- `db\sql\sqlite3_finalize` — Destroy A Prepared Statement Object
- `db\sql\sqlite3_next_stmt` — Find the next prepared statement
- `db\sql\sqlite3_prepare` — Compiling An SQL Statement
- `db\sql\sqlite3_prepare16`
- `db\sql\sqlite3_prepare16_v2`
- `db\sql\sqlite3_prepare16_v3`
- `db\sql\sqlite3_prepare_v2`
- `db\sql\sqlite3_prepare_v3`
- `db\sql\sqlite3_reset` — Reset A Prepared Statement Object
- `db\sql\sqlite3_rtree_query_callback`
- `db\sql\sqlite3_step` — Evaluate An SQL Statement
- `db\sql\sqlite3_stmt_busy` — Determine If A Prepared Statement Has Been Reset
- `db\sql\sqlite3_stmt_explain` — Change The EXPLAIN Setting For A Prepared Statement
- `db\sql\sqlite3_stmt_isexplain` — Query The EXPLAIN Setting For A Prepared Statement
- `db\sql\sqlite3_stmt_readonly` — Determine If An SQL Statement Writes The Database
- `db\sql\sqlite3_stmt_scanstatus` — Prepared Statement Scan Status
- `db\sql\sqlite3_stmt_scanstatus_reset` — Zero Scan-Status Counters
- `db\sql\sqlite3_stmt_scanstatus_v2`
- `db\sql\sqlite3_stmt_status` — Prepared Statement Status
- `db\sql\sqlite3_str_reset`

<a id="purpose-binding"></a>
## Parameters and value binding

Pass parameters separately from SQL text. Escaping functions help construct text, whereas bind and execParams supply parameter values; buffer length, format and lifetime remain significant.

- `db\sql\PQconnectStartParams`
- `db\sql\PQconnectdbParams`
- `db\sql\PQescapeBytea`
- `db\sql\PQescapeByteaConn`
- `db\sql\PQescapeIdentifier`
- `db\sql\PQescapeLiteral`
- `db\sql\PQescapeString`
- `db\sql\PQescapeStringConn`
- `db\sql\PQexecParams`
- `db\sql\PQnparams`
- `db\sql\PQparameterStatus`
- `db\sql\PQparamtype`
- `db\sql\PQpingParams`
- `db\sql\PQsendQueryParams`
- `db\sql\PQunescapeBytea`
- `db\sql\apr_dbd_escape`
- `db\sql\sqlite3_bind_blob`
- `db\sql\sqlite3_bind_blob64`
- `db\sql\sqlite3_bind_double`
- `db\sql\sqlite3_bind_int`
- `db\sql\sqlite3_bind_int64`
- `db\sql\sqlite3_bind_null`
- `db\sql\sqlite3_bind_parameter_count` — Number Of SQL Parameters
- `db\sql\sqlite3_bind_parameter_index` — Index Of A Parameter With A Given Name
- `db\sql\sqlite3_bind_parameter_name` — Name Of A Host Parameter
- `db\sql\sqlite3_bind_pointer`
- `db\sql\sqlite3_bind_text`
- `db\sql\sqlite3_bind_text16`
- `db\sql\sqlite3_bind_text64`
- `db\sql\sqlite3_bind_value`
- `db\sql\sqlite3_bind_zeroblob`
- `db\sql\sqlite3_bind_zeroblob64`
- `db\sql\sqlite3_carray_bind`
- `db\sql\sqlite3_carray_bind_v2` — Bind array values to the CARRAY table-valued function
- `db\sql\sqlite3_clear_bindings` — Reset All Bindings On A Prepared Statement
- `db\sql\sqlite3_transfer_bindings`
- `db\sql\sqlite3_uri_parameter` — Obtain Values For URI Parameters
- `db\sql\sqlite3_value_frombind`

<a id="purpose-large-objects"></a>
## Large objects and streaming data

Open a PostgreSQL large object through its own descriptor. COPY transfers rows or blocks as a stream and has separate completion operations.

- `db\sql\PQputCopyData`
- `db\sql\PQputCopyEnd`
- `db\sql\PQputline`
- `db\sql\lo_close`
- `db\sql\lo_creat`
- `db\sql\lo_create`
- `db\sql\lo_export`
- `db\sql\lo_import`
- `db\sql\lo_import_with_oid`
- `db\sql\lo_lseek`
- `db\sql\lo_lseek64`
- `db\sql\lo_open`
- `db\sql\lo_read`
- `db\sql\lo_tell`
- `db\sql\lo_tell64`
- `db\sql\lo_truncate`
- `db\sql\lo_truncate64`
- `db\sql\lo_unlink`
- `db\sql\lo_write`

<a id="purpose-extensions"></a>
## Custom functions and extensions

An SQLite extension registers functions, aggregates, collations or virtual tables. A callback receives call context and arguments, then reports its result through the SQLite API.

- `db\sql\sqlite3_aggregate_context` — Obtain Aggregate Function Context
- `db\sql\sqlite3_aggregate_count`
- `db\sql\sqlite3_auto_extension`
- `db\sql\sqlite3_cancel_auto_extension`
- `db\sql\sqlite3_collation_needed` — Collation Needed Callbacks
- `db\sql\sqlite3_collation_needed16`
- `db\sql\sqlite3_create_collation` — Define New Collating Sequences
- `db\sql\sqlite3_create_collation16`
- `db\sql\sqlite3_create_collation_v2`
- `db\sql\sqlite3_create_function` — Create Or Redefine SQL Functions
- `db\sql\sqlite3_create_function16`
- `db\sql\sqlite3_create_function_v2`
- `db\sql\sqlite3_create_module` — Register A Virtual Table Implementation
- `db\sql\sqlite3_create_module_v2`
- `db\sql\sqlite3_create_window_function`
- `db\sql\sqlite3_declare_vtab` — Declare The Schema Of A Virtual Table
- `db\sql\sqlite3_drop_modules` — Remove Unnecessary Virtual Table Implementations
- `db\sql\sqlite3_enable_load_extension` — Enable Or Disable Extension Loading
- `db\sql\sqlite3_load_extension` — Load An Extension
- `db\sql\sqlite3_overload_function` — Overload A Function For A Virtual Table
- `db\sql\sqlite3_reset_auto_extension` — Reset Automatic Extension Loading
- `db\sql\sqlite3_vfs_find` — Virtual File System Objects
- `db\sql\sqlite3_vfs_register`
- `db\sql\sqlite3_vfs_unregister`
- `db\sql\sqlite3_vtab_collation` — Determine The Collation For a Virtual Table Constraint
- `db\sql\sqlite3_vtab_config` — Virtual Table Interface Configuration
- `db\sql\sqlite3_vtab_distinct` — Determine if a virtual table query is DISTINCT
- `db\sql\sqlite3_vtab_in` — Identify and handle IN constraints in xBestIndex
- `db\sql\sqlite3_vtab_in_first` — Find all elements on the right-hand side of an IN constraint.
- `db\sql\sqlite3_vtab_in_next`
- `db\sql\sqlite3_vtab_nochange` — Determine If Virtual Table Column Access Is For UPDATE
- `db\sql\sqlite3_vtab_on_conflict` — Determine The Virtual Table Conflict Policy

[All operator groups](../operators.en.md)
