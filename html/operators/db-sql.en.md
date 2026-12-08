# SQL databases

SQL databases — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L24690) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L21313) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L21951) | PostgreSQL connections, SQL queries and result access. |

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

- [`db\sql\PQcancelReset`](../../docs/core_catalog/bindings/db.lm2#L23879)

  PQcancelReset

  **Call shape [`PQcancelReset`](../../docs/core_catalog/bindings/db.lm2#L23879):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelReset(input_cancelConn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-337)

  Source: [fe-cancel.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L330) · [libpq-fe.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_607ebb38b6676160).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelReset](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQclosePrepared`](../../docs/core_catalog/bindings/db.lm2#L22834)

  Close prepared statements and portals

  **Call shape [`PQclosePrepared`](../../docs/core_catalog/bindings/db.lm2#L22834):**

  ```lm2
  db\sql\postgresql_libpq\PQclosePrepared(input_conn input_stmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2538)

  Source: [fe-exec.c:2526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2526) · [libpq-fe.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7fb238ddd3fa4ec1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclosePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L22841)

  Describe prepared statements and portals

  **Call shape [`PQdescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L22841):**

  ```lm2
  db\sql\postgresql_libpq\PQdescribePrepared(input_conn input_stmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2472)

  Source: [fe-exec.c:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2458) · [libpq-fe.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L610)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_3017c31eab3c2758).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQdescribePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexec`](../../docs/core_catalog/bindings/db.lm2#L22801)

  Simple synchronous query

  **Upstream usage excerpt:**

  ```c
          fprintf(stderr, "%s", PQerrorMessage(conn));
          exit_nicely(conn);
  }

  /* Set always-secure search path, so malicious users can't take control. */
  res = PQexec(conn,
                           "SELECT pg_catalog.set_config('search_path', '', false)");
  if (PQresultStatus(res) != PGRES_TUPLES_OK)
  {
          fprintf(stderr, "SET failed: %s", PQerrorMessage(conn));
          PQclear(res);
          exit_nicely(conn);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

  **Call shape [`PQexec`](../../docs/core_catalog/bindings/db.lm2#L22801):**

  ```lm2
  db\sql\postgresql_libpq\PQexec(input_conn input_query)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2279)

  Source: [fe-exec.c:2267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2267) · [libpq-fe.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_d8646e2ff435cf8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexec](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexecPrepared`](../../docs/core_catalog/bindings/db.lm2#L23019)

  PQexecPrepared Like PQexec, but execute a previously prepared statement, using extended query protocol so we can pass parameters

  **Call shape [`PQexecPrepared`](../../docs/core_catalog/bindings/db.lm2#L23019):**

  ```lm2
  db\sql\postgresql_libpq\PQexecPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2340)

  Source: [fe-exec.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2334) · [libpq-fe.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_bb1789318fb9f97d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexecPrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprepare`](../../docs/core_catalog/bindings/db.lm2#L22949)

  PQprepare Creates a prepared statement by issuing a Parse message.

  **Call shape [`PQprepare`](../../docs/core_catalog/bindings/db.lm2#L22949):**

  ```lm2
  db\sql\postgresql_libpq\PQprepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2323)

  Source: [fe-exec.c:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2311) · [libpq-fe.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_bc7928d0325a346f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprepare](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendClosePrepared`](../../docs/core_catalog/bindings/db.lm2#L22814)

  PQsendClosePrepared Submit a Close Statement command, but don't wait for it to finish

  **Result:** 1 if successfully submitted
  0 if error (conn->errorMessage is set)

  **Call shape [`PQsendClosePrepared`](../../docs/core_catalog/bindings/db.lm2#L22814):**

  ```lm2
  db\sql\postgresql_libpq\PQsendClosePrepared(input_conn input_stmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2573)

  Source: [fe-exec.c:2565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2565) · [libpq-fe.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_18d98ab5b962c8d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendClosePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendDescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L22822)

  PQsendDescribePrepared Submit a Describe Statement command, but don't wait for it to finish

  **Result:** 1 if successfully submitted
  0 if error (conn->errorMessage is set)

  **Call shape [`PQsendDescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L22822):**

  ```lm2
  db\sql\postgresql_libpq\PQsendDescribePrepared(input_conn input_stmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2508)

  Source: [fe-exec.c:2500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2500) · [libpq-fe.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_45aaef07403f834e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendDescribePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendPrepare`](../../docs/core_catalog/bindings/db.lm2#L22931)

  PQsendPrepare Submit a Parse message, but don't wait for it to finish

  **Result:** 1 if successfully submitted
  0 if error (conn->errorMessage is set)

  **Call shape [`PQsendPrepare`](../../docs/core_catalog/bindings/db.lm2#L22931):**

  ```lm2
  db\sql\postgresql_libpq\PQsendPrepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1553)

  Source: [fe-exec.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1545) · [libpq-fe.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_f7b62e287666405b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendPrepare](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQuery`](../../docs/core_catalog/bindings/db.lm2#L22789)

  Interface for multiple-result or asynchronous queries

  **Result:** 1 if successfully submitted
  0 if error (conn->errorMessage is set)

  PQsendQueryContinue is a non-exported version that behaves identically
  except that it doesn't reset conn->errorMessage.

  **Call shape [`PQsendQuery`](../../docs/core_catalog/bindings/db.lm2#L22789):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQuery(input_conn input_query)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1433)

  Source: [fe-exec.c:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1422) · [libpq-fe.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_21d3c3e6b8fb80da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQuery](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQueryPrepared`](../../docs/core_catalog/bindings/db.lm2#L22996)

  PQsendQueryPrepared Like PQsendQuery, but execute a previously prepared statement, using extended query protocol so we can pass parameters

  **Call shape [`PQsendQueryPrepared`](../../docs/core_catalog/bindings/db.lm2#L22996):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQueryPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1650)

  Source: [fe-exec.c:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1644) · [libpq-fe.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_58f09a7b71f4a2ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQueryPrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_pquery`](../../docs/core_catalog/bindings/db.lm2#L21741)

  apr_dbd_pquery: query using a prepared statement + args

  **Result:** 0 for success or error code

  **Call shape [`apr_dbd_pquery`](../../docs/core_catalog/bindings/db.lm2#L21741):**

  ```lm2
  db\sql\apr_util\dbd_pquery(input_driver input_pool input_handle input_nrows input_statement input_nargs input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-478)

  Source: [apr_dbd.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L401) · [apr_dbd.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4306b2ba5257e0f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_prepare`](../../docs/core_catalog/bindings/db.lm2#L21717)

  apr_dbd_prepare: prepare a statement

  **Result:** 0 for success or error code

  **Call shape [`apr_dbd_prepare`](../../docs/core_catalog/bindings/db.lm2#L21717):**

  ```lm2
  db\sql\apr_util\dbd_prepare(input_driver input_pool input_handle input_query input_label input_statement)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-367)

  Source: [apr_dbd.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L367) · [apr_dbd.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ca87bd9112208903).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pselect`](../../docs/core_catalog/bindings/db.lm2#L21854)

  apr_dbd_pselect: select using a prepared statement + args

  **Result:** 0 for success or error code

  **Call shape [`apr_dbd_pselect`](../../docs/core_catalog/bindings/db.lm2#L21854):**

  ```lm2
  db\sql\apr_util\dbd_pselect(input_driver input_pool input_handle input_res input_statement input_random input_nargs input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-487)

  Source: [apr_dbd.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L417) · [apr_dbd.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_301b14438ea34b9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_query`](../../docs/core_catalog/bindings/db.lm2#L21554)

  apr_dbd_query: execute an SQL query that doesn't return a result set

  **Result:** 0 for success or error code

  **Call shape [`apr_dbd_query`](../../docs/core_catalog/bindings/db.lm2#L21554):**

  ```lm2
  db\sql\apr_util\dbd_query(input_driver input_handle input_nrows input_statement)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-307)

  Source: [apr_dbd.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L263) · [apr_dbd.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2dfcaea9b96b059f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\exec`](../../docs/core_catalog/bindings/db.lm2#L26354)

  * CAPI3REF: One-Step Query Execution Interface * METHOD: sqlite3 * * The sqlite3_exec() interface is a convenience wrapper around * [sqlite3_prepare_v2()], [sqlite3_step()], and [sqlite3_finalize()], * that allows an application to run multiple statements of SQL * without having to use a lot of C code. * * ^The sqlite3_exec() interface runs zero or more UTF-8 encoded, * semicolon-separated SQL statements passed into its 2nd argument, * in the context of the [database connection] passed in as its 1st * argument. ^If the callback function of the 3rd argument to * sqlite3_exec() is not NULL, then it is invoked for each result row * coming out of the evaluated SQL statements. ^The 4th argument to * sqlite3_exec() is relayed through to the 1st argument of each * callback invocation. ^If the callback pointer to sqlite3_exec() * is NULL, then no callback is ever invoked and result rows are * ignored. * * ^If an error occurs while evaluating the SQL statements passed into * sqlite3_exec(), then execution of the current statement stops and * subsequent statements are skipped. ^If the 5th parameter to sqlite3_exec() * is not NULL then any error message is written into memory obtained * from [sqlite3_malloc()] and passed back through the 5th parameter. * To avoid memory leaks, the application should invoke [sqlite3_free()] * on error message strings returned through the 5th parameter of * sqlite3_exec() after the error message string is no longer needed. * ^If the 5th parameter to sqlite3_exec() is not NULL and no errors * occur, then sqlite3_exec() sets the pointer in its 5th parameter to * NULL before returning. * * ^If an sqlite3_exec() callback returns non-zero, the sqlite3_exec() * routine returns SQLITE_ABORT without invoking the callback again and * without running any subsequent SQL statements. * * ^The 2nd argument to the sqlite3_exec() callback function is the * number of columns in the result. ^The 3rd argument to the sqlite3_exec() * callback is an array of pointers to strings obtained as if from * [sqlite3_column_text()], one for each column. ^If an element of a * result row is NULL then the corresponding string pointer for the * sqlite3_exec() callback is a NULL pointer. ^The 4th argument to the * sqlite3_exec() callback is an array of pointers to strings where each * entry represents the name of a corresponding result column as obtained * from [sqlite3_column_name()]. * * ^If the 2nd parameter to sqlite3_exec() is a NULL pointer, a pointer * to an empty string, or a pointer that contains only whitespace and/or * SQL comments, then no SQL statements are evaluated and the database * is not changed. * * Restrictions: * * <ul> * <li> The application must ensure that the 1st parameter to sqlite3_exec() * is a valid and open [database connection]. * <li> The application must not close the [database connection] specified by * the 1st parameter to sqlite3_exec() while sqlite3_exec() is running. * <li> The application must not modify the SQL statement text passed into * the 2nd parameter of sqlite3_exec() while sqlite3_exec() is running. * <li> The application must not dereference the arrays or string pointers * passed as the 3rd and 4th callback parameters after it returns. * </ul>

  **Call shape [`sqlite3_exec`](../../docs/core_catalog/bindings/db.lm2#L26354):**

  ```lm2
  db\sql\sqlite3\exec(input_arg1 input_sql input_callback input_arg4 input_errmsg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:142838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-142838)

  Source: [sqlite3.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L366) · [sqlite3.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d4598a6a337d4a98).

  **Further reading:** [DevDocs: sqlite3_exec](https://devdocs.io/sqlite/c3ref/exec) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_exec](https://www.sqlite.org/c3ref/exec.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\finalize`](../../docs/core_catalog/bindings/db.lm2#L29457)

  * CAPI3REF: Destroy A Prepared Statement Object * DESTRUCTOR: sqlite3_stmt * * ^The sqlite3_finalize() function is called to delete a [prepared statement]. * ^If the most recent evaluation of the statement encountered no errors * or if the statement has never been evaluated, then sqlite3_finalize() returns * SQLITE_OK. ^If the most recent evaluation of statement S failed, then * sqlite3_finalize(S) returns the appropriate [error code] or * [extended error code]. * * ^The sqlite3_finalize(S) routine can be called at any point during * the life cycle of [prepared statement] S: * before statement S is ever evaluated, after * one or more calls to [sqlite3_reset()], or after any call * to [sqlite3_step()] regardless of whether or not the statement has * completed execution. * * ^Invoking sqlite3_finalize() on a NULL pointer is a harmless no-op. * * The application must finalize every [prepared statement] in order to avoid * resource leaks. It is a grievous error for the application to try to use * a prepared statement after it has been finalized. Any use of a prepared * statement after it has been finalized can result in undefined and * undesirable behavior such as segfaults and heap corruption.

  **Call shape [`sqlite3_finalize`](../../docs/core_catalog/bindings/db.lm2#L29457):**

  ```lm2
  db\sql\sqlite3\finalize(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93349)

  Source: [sqlite3.c:93340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93340) · [sqlite3.h:5640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8067b64f25a36e2b).

  **Further reading:** [DevDocs: sqlite3_finalize](https://devdocs.io/sqlite/c3ref/finalize) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_finalize](https://www.sqlite.org/c3ref/finalize.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\next_stmt`](../../docs/core_catalog/bindings/db.lm2#L27272)

  * CAPI3REF: Find the next prepared statement * METHOD: sqlite3 * * ^This interface returns a pointer to the next [prepared statement] after * pStmt associated with the [database connection] pDb. ^If pStmt is NULL * then this interface returns a pointer to the first prepared statement * associated with the database connection pDb. ^If no prepared statement * satisfies the conditions of this routine, it returns NULL. * * The [database connection] pointer D in a call to * [sqlite3_next_stmt(D,S)] must refer to an open database * connection and in particular must not be a NULL pointer.

  **Call shape [`sqlite3_next_stmt`](../../docs/core_catalog/bindings/db.lm2#L27272):**

  ```lm2
  db\sql\sqlite3\next_stmt(input_pDb input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95438)

  Source: [sqlite3.c:95432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95432) · [sqlite3.h:7148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c7cbab6993113a77).

  **Further reading:** [DevDocs: sqlite3_next_stmt](https://devdocs.io/sqlite/c3ref/next_stmt) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_next_stmt](https://www.sqlite.org/c3ref/next_stmt.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare`](../../docs/core_catalog/bindings/db.lm2#L26092)

  * CAPI3REF: Compiling An SQL Statement * KEYWORDS: {SQL statement compiler} * METHOD: sqlite3 * CONSTRUCTOR: sqlite3_stmt * * To execute an SQL statement, it must first be compiled into a byte-code * program using one of these routines. Or, in other words, these routines * are constructors for the [prepared statement] object. * * The preferred routine to use is [sqlite3_prepare_v2()]. The * [sqlite3_prepare()] interface is legacy and should be avoided. * [sqlite3_prepare_v3()] has an extra * [SQLITE_PREPARE_FROM_DDL|"prepFlags" option] that is sometimes * needed for special purpose or to pass along security restrictions. * * The use of the UTF-8 interfaces is preferred, as SQLite currently * does all parsing using UTF-8. The UTF-16 interfaces are provided * as a convenience. The UTF-16 interfaces work by converting the * input text into UTF-8, then invoking the corresponding UTF-8 interface. * * The first argument, "db", is a [database connection] obtained from a * prior successful call to [sqlite3_open()], [sqlite3_open_v2()] or * [sqlite3_open16()]. The database connection must not have been closed. * * The second argument, "zSql", is the statement to be compiled, encoded * as either UTF-8 or UTF-16. The sqlite3_prepare(), sqlite3_prepare_v2(), * and sqlite3_prepare_v3() * interfaces use UTF-8, and sqlite3_prepare16(), sqlite3_prepare16_v2(), * and sqlite3_prepare16_v3() use UTF-16. * * ^If the nByte argument is negative, then zSql is read up to the * first zero terminator. ^If nByte is positive, then it is the maximum * number of bytes read from zSql. When nByte is positive, zSql is read * up to the first zero terminator or until the nByte bytes have been read, * whichever comes first. ^If nByte is zero, then no prepared * statement is generated. * If the caller knows that the supplied string is nul-terminated, then * there is a small performance advantage to passing an nByte parameter that * is the number of bytes in the input string <i>including</i> * the nul-terminator. * Note that nByte measures the length of the input in bytes, not * characters, even for the UTF-16 interfaces. * For the sqlite3_prepare16() and sqlite3_prepare16_v2() interfaces, * the nByte value must be even or undefined behavior can result. * * ^If pzTail is not NULL then *pzTail is made to point to the first byte * past the end of the first SQL statement in zSql. These routines only * compile the first statement in zSql, so *pzTail is left pointing to * what remains uncompiled. * * ^*ppStmt is left pointing to a compiled [prepared statement] that can be * executed using [sqlite3_step()]. ^If there is an error, *ppStmt is set * to NULL. ^If the input text contains no SQL (if the input is an empty * string or a comment) then *ppStmt is set to NULL. * The calling procedure is responsible for deleting the compiled * SQL statement using [sqlite3_finalize()] after it has finished with it. * ppStmt may not be NULL. * * ^On success, the sqlite3_prepare() family of routines return [SQLITE_OK]; * otherwise an [error code] is returned. * * The sqlite3_prepare_v2(), sqlite3_prepare_v3(), sqlite3_prepare16_v2(), * and sqlite3_prepare16_v3() interfaces are recommended for all new programs. * The older interfaces (sqlite3_prepare() and sqlite3_prepare16()) * are retained for backwards compatibility, but their use is discouraged. * ^In the "vX" interfaces, the prepared statement * that is returned (the [sqlite3_stmt] object) contains a copy of the * original SQL text. This causes the [sqlite3_step()] interface to * behave differently in three ways: * * <ol> * <li> * ^If the database schema changes, instead of returning [SQLITE_SCHEMA] as it * always used to do, [sqlite3_step()] will automatically recompile the SQL * statement and try to run it again. As many as [SQLITE_MAX_SCHEMA_RETRY] * retries will occur before sqlite3_step() gives up and returns an error. * </li> * * <li> * ^When an error occurs, [sqlite3_step()] will return one of the detailed * [error codes] or [extended error codes]. ^The legacy behavior was that * [sqlite3_step()] would only return a generic [SQLITE_ERROR] result code * and the application would have to make a second call to [sqlite3_reset()] * in order to find the underlying cause of the problem. With the "v2" prepare * interfaces, the underlying reason for the error is returned immediately. * </li> * * <li> * ^If the specific value bound to a [parameter | host parameter] in the * WHERE clause might influence the choice of query plan for a statement, * then the statement will be automatically recompiled, as if there had been * a schema change, on the first [sqlite3_step()] call following any change * to the [sqlite3_bind_text | bindings] of that [parameter]. * ^The specific value of a WHERE-clause [parameter] might influence the * choice of query plan if the parameter is the left-hand side of a [LIKE] * or [GLOB] operator or if the parameter is compared to an indexed column * and the [SQLITE_ENABLE_STAT4] compile-time option is enabled. * </li> * </ol> * * ^sqlite3_prepare_v3() differs from sqlite3_prepare_v2() only in having * the extra prepFlags parameter, which is a bit array consisting of zero or * more of the [SQLITE_PREPARE_PERSISTENT|SQLITE_PREPARE_*] flags. ^The * sqlite3_prepare_v2() interface works exactly the same as * sqlite3_prepare_v3() with a zero prepFlags parameter.

  **Call shape [`sqlite3_prepare`](../../docs/core_catalog/bindings/db.lm2#L26092):**

  ```lm2
  db\sql\sqlite3\prepare(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:149376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-149376)

  Source: [sqlite3.h:4537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4537) · [sqlite3.h:4644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4644)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c53574f474aa4a74).

  **Further reading:** [DevDocs: sqlite3_prepare](https://devdocs.io/sqlite/c3ref/prepare) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_prepare](https://www.sqlite.org/c3ref/prepare.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16`](../../docs/core_catalog/bindings/db.lm2#L26456)

  **Call shape [`sqlite3_prepare16`](../../docs/core_catalog/bindings/db.lm2#L26456):**

  ```lm2
  db\sql\sqlite3\prepare16(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:149504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-149504)

  Source: [sqlite3.h:4666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4666) · [sqlite3.c:4988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_82c2148ebd0bdb9f).

  **Further reading:** [DevDocs: sqlite3_prepare16](https://devdocs.io/sqlite/c3ref/prepare) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_prepare16](https://www.sqlite.org/c3ref/prepare.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16_v2`](../../docs/core_catalog/bindings/db.lm2#L26465)

  **Call shape [`sqlite3_prepare16_v2`](../../docs/core_catalog/bindings/db.lm2#L26465):**

  ```lm2
  db\sql\sqlite3\prepare16_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:149516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-149516)

  Source: [sqlite3.h:4673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4673) · [sqlite3.c:4995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a0f38d1799dc3709).

  **Further reading:** [DevDocs: sqlite3_prepare16_v2](https://devdocs.io/sqlite/c3ref/prepare) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_prepare16_v2](https://www.sqlite.org/c3ref/prepare.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16_v3`](../../docs/core_catalog/bindings/db.lm2#L26485)

  **Call shape [`sqlite3_prepare16_v3`](../../docs/core_catalog/bindings/db.lm2#L26485):**

  ```lm2
  db\sql\sqlite3\prepare16_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:149528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-149528)

  Source: [sqlite3.h:4680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4680) · [sqlite3.c:5002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5002)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_504403d036672ca8).

  **Further reading:** [DevDocs: sqlite3_prepare16_v3](https://devdocs.io/sqlite/c3ref/prepare) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_prepare16_v3](https://www.sqlite.org/c3ref/prepare.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare_v2`](../../docs/core_catalog/bindings/db.lm2#L26101)

  **Call shape [`sqlite3_prepare_v2`](../../docs/core_catalog/bindings/db.lm2#L26101):**

  ```lm2
  db\sql\sqlite3\prepare_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:149388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-149388)

  Source: [sqlite3.h:4651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4651) · [sqlite3.c:4973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_21c8419b9f214b37).

  **Further reading:** [DevDocs: sqlite3_prepare_v2](https://devdocs.io/sqlite/c3ref/prepare) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_prepare_v2](https://www.sqlite.org/c3ref/prepare.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare_v3`](../../docs/core_catalog/bindings/db.lm2#L26121)

  **Call shape [`sqlite3_prepare_v3`](../../docs/core_catalog/bindings/db.lm2#L26121):**

  ```lm2
  db\sql\sqlite3\prepare_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:149406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-149406)

  Source: [sqlite3.h:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4658) · [sqlite3.c:4980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4980)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_807b9b2c6ae18481).

  **Further reading:** [DevDocs: sqlite3_prepare_v3](https://devdocs.io/sqlite/c3ref/prepare) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_prepare_v3](https://www.sqlite.org/c3ref/prepare.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\reset`](../../docs/core_catalog/bindings/db.lm2#L29467)

  * CAPI3REF: Reset A Prepared Statement Object * METHOD: sqlite3_stmt * * The sqlite3_reset() function is called to reset a [prepared statement] * object back to its initial state, ready to be re-executed. * ^Any SQL statement variables that had values bound to them using * the [sqlite3_bind_blob | sqlite3_bind_*() API] retain their values. * Use [sqlite3_clear_bindings()] to reset the bindings. * * ^The [sqlite3_reset(S)] interface resets the [prepared statement] S * back to the beginning of its program. * * ^The return code from [sqlite3_reset(S)] indicates whether or not * the previous evaluation of prepared statement S completed successfully. * ^If [sqlite3_step(S)] has never before been called on S or if * [sqlite3_step(S)] has not been called since the previous call * to [sqlite3_reset(S)], then [sqlite3_reset(S)] will return * [SQLITE_OK]. * * ^If the most recent call to [sqlite3_step(S)] for the * [prepared statement] S indicated an error, then * [sqlite3_reset(S)] returns an appropriate [error code]. * ^The [sqlite3_reset(S)] interface might also return an [error code] * if there were no prior errors but the process of resetting * the prepared statement caused a new error. ^For example, if an * [INSERT] statement with a [RETURNING] clause is only stepped one time, * that one call to [sqlite3_step(S)] might return SQLITE_ROW but * the overall statement might still fail and the [sqlite3_reset(S)] call * might return SQLITE_BUSY if locking constraints prevent the * database change from committing. Therefore, it is important that * applications check the return code from [sqlite3_reset(S)] even if * no prior call to [sqlite3_step(S)] indicated a problem. * * ^The [sqlite3_reset(S)] interface does not change the values * of any [sqlite3_bind_blob|bindings] on the [prepared statement] S.

  **Call shape [`sqlite3_reset`](../../docs/core_catalog/bindings/db.lm2#L29467):**

  ```lm2
  db\sql\sqlite3\reset(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93378)

  Source: [sqlite3.c:93370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93370) · [sqlite3.h:5668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5668)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_6a126a5f3df0195c).

  **Further reading:** [DevDocs: sqlite3_reset](https://devdocs.io/sqlite/c3ref/reset) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_reset](https://www.sqlite.org/c3ref/reset.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\rtree_query_callback`](../../docs/core_catalog/bindings/db.lm2#L26393)

  * Register a 2nd-generation geometry callback named zScore that can be * used as part of an R-Tree geometry query as follows: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zQueryFunc(... params ...)

  **Call shape [`sqlite3_rtree_query_callback`](../../docs/core_catalog/bindings/db.lm2#L26393):**

  ```lm2
  db\sql\sqlite3\rtree_query_callback(input_db input_zQueryFunc input_xQueryFunc input_pContext input_xDestructor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:226051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-226051)

  Source: [sqlite3.h:11529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11529) · [sqlite3.h:11535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11535)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_89cd9c108036fa3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\step`](../../docs/core_catalog/bindings/db.lm2#L29367)

  * CAPI3REF: Evaluate An SQL Statement * METHOD: sqlite3_stmt * * After a [prepared statement] has been prepared using any of * [sqlite3_prepare_v2()], [sqlite3_prepare_v3()], [sqlite3_prepare16_v2()], * or [sqlite3_prepare16_v3()] or one of the legacy * interfaces [sqlite3_prepare()] or [sqlite3_prepare16()], this function * must be called one or more times to evaluate the statement. * * The details of the behavior of the sqlite3_step() interface depend * on whether the statement was prepared using the newer "vX" interfaces * [sqlite3_prepare_v3()], [sqlite3_prepare_v2()], [sqlite3_prepare16_v3()], * [sqlite3_prepare16_v2()] or the older legacy * interfaces [sqlite3_prepare()] and [sqlite3_prepare16()]. The use of the * new "vX" interface is recommended for new applications but the legacy * interface will continue to be supported. * * ^In the legacy interface, the return value will be either [SQLITE_BUSY], * [SQLITE_DONE], [SQLITE_ROW], [SQLITE_ERROR], or [SQLITE_MISUSE]. * ^With the "v2" interface, any of the other [result codes] or * [extended result codes] might be returned as well. * * ^[SQLITE_BUSY] means that the database engine was unable to acquire the * database locks it needs to do its job. ^If the statement is a [COMMIT] * or occurs outside of an explicit transaction, then you can retry the * statement. If the statement is not a [COMMIT] and occurs within an * explicit transaction then you should rollback the transaction before * continuing. * * ^[SQLITE_DONE] means that the statement has finished executing * successfully. sqlite3_step() should not be called again on this virtual * machine without first calling [sqlite3_reset()] to reset the virtual * machine back to its initial state. * * ^If the SQL statement being executed returns any data, then [SQLITE_ROW] * is returned each time a new row of data is ready for processing by the * caller. The values may be accessed using the [column access functions]. * sqlite3_step() is called again to retrieve the next row of data. * * ^[SQLITE_ERROR] means that a run-time error (such as a constraint * violation) has occurred. sqlite3_step() should not be called again on * the VM. More information may be found by calling [sqlite3_errmsg()]. * ^With the legacy interface, a more specific error code (for example, * [SQLITE_INTERRUPT], [SQLITE_SCHEMA], [SQLITE_CORRUPT], and so forth) * can be obtained by calling [sqlite3_reset()] on the * [prepared statement]. ^In the "v2" interface, * the more specific error code is returned directly by sqlite3_step(). * * [SQLITE_MISUSE] means that this routine was called inappropriately. * Perhaps it was called on a [prepared statement] that has * already been [sqlite3_finalize | finalized] or on one that had * previously returned [SQLITE_ERROR] or [SQLITE_DONE]. Or it could * be the case that the same database connection is being used by two or * more threads at the same moment in time. * * For all versions of SQLite up to and including 3.6.23.1, a call to * [sqlite3_reset()] was required after sqlite3_step() returned anything * other than [SQLITE_ROW] before any subsequent invocation of * sqlite3_step(). Failure to reset the prepared statement using * [sqlite3_reset()] would result in an [SQLITE_MISUSE] return from * sqlite3_step(). But after [version 3.6.23.1] ([dateof:3.6.23.1]), * sqlite3_step() began * calling [sqlite3_reset()] automatically in this circumstance rather * than returning [SQLITE_MISUSE]. This is not considered a compatibility * break because any application that ever receives an SQLITE_MISUSE error * is broken by definition. The [SQLITE_OMIT_AUTORESET] compile-time option * can be used to restore the legacy behavior. * * Goofy Interface Alert: In the legacy interface, the sqlite3_step() * API always returns a generic error code, [SQLITE_ERROR], following any * error other than [SQLITE_BUSY] and [SQLITE_MISUSE]. You must call * [sqlite3_reset()] or [sqlite3_finalize()] in order to find one of the * specific [error codes] that better describes the error. * We admit that this is a goofy design. The problem has been fixed * with the "v2" interface. If you prepare all of your SQL statements * using [sqlite3_prepare_v3()] or [sqlite3_prepare_v2()] * or [sqlite3_prepare16_v2()] or [sqlite3_prepare16_v3()] instead * of the legacy [sqlite3_prepare()] and [sqlite3_prepare16()] interfaces, * then the more specific [error codes] are returned directly * by sqlite3_step(). The use of the "vX" interfaces is recommended.

  **Call shape [`sqlite3_step`](../../docs/core_catalog/bindings/db.lm2#L29367):**

  ```lm2
  db\sql\sqlite3\step(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94224)

  Source: [sqlite3.c:94219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94219) · [sqlite3.h:5279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5279)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a529e58f3c6fcc32).

  **Further reading:** [DevDocs: sqlite3_step](https://devdocs.io/sqlite/c3ref/step) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_step](https://www.sqlite.org/c3ref/step.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_busy`](../../docs/core_catalog/bindings/db.lm2#L29377)

  * CAPI3REF: Determine If A Prepared Statement Has Been Reset * METHOD: sqlite3_stmt * * ^The sqlite3_stmt_busy(S) interface returns true (non-zero) if the * [prepared statement] S has been stepped at least once using * [sqlite3_step(S)] but has neither run to completion (returned * [SQLITE_DONE] from [sqlite3_step(S)]) nor * been reset using [sqlite3_reset(S)]. ^The sqlite3_stmt_busy(S) * interface returns false if S is a NULL pointer. If S is not a * NULL pointer and is not a pointer to a valid [prepared statement] * object, then the behavior is undefined and probably undesirable. * * This interface can be used in combination [sqlite3_next_stmt()] * to locate all prepared statements associated with a database * connection that are in need of being reset. This can be used, * for example, in diagnostic routines to search for prepared * statements that are holding a transaction open.

  **Call shape [`sqlite3_stmt_busy`](../../docs/core_catalog/bindings/db.lm2#L29377):**

  ```lm2
  db\sql\sqlite3\stmt_busy(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95427)

  Source: [sqlite3.c:95424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95424) · [sqlite3.h:4832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4832)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5dff6ca0edcdafbe).

  **Further reading:** [DevDocs: sqlite3_stmt_busy](https://devdocs.io/sqlite/c3ref/stmt_busy) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stmt_busy](https://www.sqlite.org/c3ref/stmt_busy.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_explain`](../../docs/core_catalog/bindings/db.lm2#L27990)

  * CAPI3REF: Change The EXPLAIN Setting For A Prepared Statement * METHOD: sqlite3_stmt * * The sqlite3_stmt_explain(S,E) interface changes the EXPLAIN * setting for [prepared statement] S. If E is zero, then S becomes * a normal prepared statement. If E is 1, then S behaves as if * its SQL text began with "[EXPLAIN]". If E is 2, then S behaves as if * its SQL text began with "[EXPLAIN QUERY PLAN]". * * Calling sqlite3_stmt_explain(S,E) might cause S to be reprepared. * SQLite tries to avoid a reprepare, but a reprepare might be necessary * on the first transition into EXPLAIN or EXPLAIN QUERY PLAN mode. * * Because of the potential need to reprepare, a call to * sqlite3_stmt_explain(S,E) will fail with SQLITE_ERROR if S cannot be * reprepared because it was created using [sqlite3_prepare()] instead of * the newer [sqlite3_prepare_v2()] or [sqlite3_prepare_v3()] interfaces and * hence has no saved SQL text with which to reprepare. * * Changing the explain setting for a prepared statement does not change * the original SQL text for the statement. Hence, if the SQL text originally * began with EXPLAIN or EXPLAIN QUERY PLAN, but sqlite3_stmt_explain(S,0) * is called to convert the statement into an ordinary statement, the EXPLAIN * or EXPLAIN QUERY PLAN keywords will still appear in the sqlite3_sql(S) * output, even though the statement now acts like a normal SQL statement. * * This routine returns SQLITE_OK if the explain mode is successfully * changed, or an error code if the explain mode could not be changed. * The explain mode cannot be changed while a statement is active. * Hence, it is good practice to call [sqlite3_reset(S)] * immediately prior to calling sqlite3_stmt_explain(S,E).

  **Call shape [`sqlite3_stmt_explain`](../../docs/core_catalog/bindings/db.lm2#L27990):**

  ```lm2
  db\sql\sqlite3\stmt_explain(input_pStmt input_eMode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95391)

  Source: [sqlite3.c:95388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95388) · [sqlite3.h:4797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4797)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_51056f5c6cb36146).

  **Further reading:** [DevDocs: sqlite3_stmt_explain](https://devdocs.io/sqlite/c3ref/stmt_explain) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stmt_explain](https://www.sqlite.org/c3ref/stmt_explain.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_isexplain`](../../docs/core_catalog/bindings/db.lm2#L29477)

  * CAPI3REF: Query The EXPLAIN Setting For A Prepared Statement * METHOD: sqlite3_stmt * * ^The sqlite3_stmt_isexplain(S) interface returns 1 if the * prepared statement S is an EXPLAIN statement, or 2 if the * statement S is an EXPLAIN QUERY PLAN. * ^The sqlite3_stmt_isexplain(S) interface returns 0 if S is * an ordinary statement or a NULL pointer.

  **Call shape [`sqlite3_stmt_isexplain`](../../docs/core_catalog/bindings/db.lm2#L29477):**

  ```lm2
  db\sql\sqlite3\stmt_isexplain(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95384)

  Source: [sqlite3.c:95380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95380) · [sqlite3.h:4785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4785)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e478cab2baf1cc8c).

  **Further reading:** [DevDocs: sqlite3_stmt_isexplain](https://devdocs.io/sqlite/c3ref/stmt_isexplain) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stmt_isexplain](https://www.sqlite.org/c3ref/stmt_isexplain.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_readonly`](../../docs/core_catalog/bindings/db.lm2#L29487)

  * CAPI3REF: Determine If An SQL Statement Writes The Database * METHOD: sqlite3_stmt * * ^The sqlite3_stmt_readonly(X) interface returns true (non-zero) if * and only if the [prepared statement] X makes no direct changes to * the content of the database file. * * Note that [application-defined SQL functions] or * [virtual tables] might change the database indirectly as a side effect. * ^(For example, if an application defines a function "eval()" that * calls [sqlite3_exec()], then the following SQL statement would * change the database file through side-effects: * * * SELECT eval('DELETE FROM t1') FROM t2; * * * But because the [SELECT] statement does not change the database file * directly, sqlite3_stmt_readonly() would still return true.)^ * * ^Transaction control statements such as [BEGIN], [COMMIT], [ROLLBACK], * [SAVEPOINT], and [RELEASE] cause sqlite3_stmt_readonly() to return true, * since the statements themselves do not actually modify the database but * rather they control the timing of when other statements modify the * database. ^The [ATTACH] and [DETACH] statements also cause * sqlite3_stmt_readonly() to return true since, while those statements * change the configuration of a database connection, they do not make * changes to the content of the database files on disk. * ^The sqlite3_stmt_readonly() interface returns true for [BEGIN] since * [BEGIN] merely sets internal flags, but the [BEGIN|BEGIN IMMEDIATE] and * [BEGIN|BEGIN EXCLUSIVE] commands do touch the database and so * sqlite3_stmt_readonly() returns false for those commands. * * ^This routine returns false if there is any possibility that the * statement might change the database file. ^A false return does * not guarantee that the statement will change the database file. * ^For example, an UPDATE statement might have a WHERE clause that * makes it a no-op, but the sqlite3_stmt_readonly() result would still * be false. ^Similarly, a CREATE TABLE IF NOT EXISTS statement is a * read-only no-op if the table already exists, but * sqlite3_stmt_readonly() still returns false for such a statement. * * ^If prepared statement X is an [EXPLAIN] or [EXPLAIN QUERY PLAN] * statement, then sqlite3_stmt_readonly(X) returns the same value as * if the EXPLAIN or EXPLAIN QUERY PLAN prefix were omitted.

  **Call shape [`sqlite3_stmt_readonly`](../../docs/core_catalog/bindings/db.lm2#L29487):**

  ```lm2
  db\sql\sqlite3\stmt_readonly(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95376)

  Source: [sqlite3.c:95372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95372) · [sqlite3.h:4736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c1ea8e4fa8c2fa9e).

  **Further reading:** [DevDocs: sqlite3_stmt_readonly](https://devdocs.io/sqlite/c3ref/stmt_readonly) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stmt_readonly](https://www.sqlite.org/c3ref/stmt_readonly.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus`](../../docs/core_catalog/bindings/db.lm2#L28190)

  * CAPI3REF: Prepared Statement Scan Status * METHOD: sqlite3_stmt * * These interfaces return information about the predicted and measured * performance for pStmt. Advanced applications can use this * interface to compare the predicted and the measured performance and * issue warnings and/or rerun [ANALYZE] if discrepancies are found. * * Since this interface is expected to be rarely used, it is only * available if SQLite is compiled using the [SQLITE_ENABLE_STMT_SCANSTATUS] * compile-time option. * * The "iScanStatusOp" parameter determines which status information to return. * The "iScanStatusOp" must be one of the [scanstatus options] or the behavior * of this interface is undefined. ^The requested measurement is written into * a variable pointed to by the "pOut" parameter. * * The "flags" parameter must be passed a mask of flags. At present only * one flag is defined - [SQLITE_SCANSTAT_COMPLEX]. If SQLITE_SCANSTAT_COMPLEX * is specified, then status information is available for all elements * of a query plan that are reported by "[EXPLAIN QUERY PLAN]" output. If * SQLITE_SCANSTAT_COMPLEX is not specified, then only query plan elements * that correspond to query loops (the "SCAN..." and "SEARCH..." elements of * the EXPLAIN QUERY PLAN output) are available. Invoking API * sqlite3_stmt_scanstatus() is equivalent to calling * sqlite3_stmt_scanstatus_v2() with a zeroed flags parameter. * * Parameter "idx" identifies the specific query element to retrieve statistics * for. Query elements are numbered starting from zero. A value of -1 may * retrieve statistics for the entire query. ^If idx is out of range * - less than -1 or greater than or equal to the total number of query * elements used to implement the statement - a non-zero value is returned and * the variable that pOut points to is unchanged. * * See also: [sqlite3_stmt_scanstatus_reset()] and the * [nexec and ncycle] columns of the [bytecode virtual table].

  **Call shape [`sqlite3_stmt_scanstatus`](../../docs/core_catalog/bindings/db.lm2#L28190):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus(input_pStmt input_idx input_iScanStatusOp input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95969)

  Source: [sqlite3.h:10788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10788) · [sqlite3.h:10826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10826)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c112a505449d3779).

  **Further reading:** [DevDocs: sqlite3_stmt_scanstatus](https://devdocs.io/sqlite/c3ref/stmt_scanstatus) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stmt_scanstatus](https://www.sqlite.org/c3ref/stmt_scanstatus.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus_reset`](../../docs/core_catalog/bindings/db.lm2#L29403)

  * CAPI3REF: Zero Scan-Status Counters * METHOD: sqlite3_stmt * * ^Zero all [sqlite3_stmt_scanstatus()] related event counters. * * This API is only available if the library is built with pre-processor * symbol [SQLITE_ENABLE_STMT_SCANSTATUS] defined.

  **Call shape [`sqlite3_stmt_scanstatus_reset`](../../docs/core_catalog/bindings/db.lm2#L29403):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus_reset(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95981)

  Source: [sqlite3.c:95978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95978) · [sqlite3.h:10846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_be9efe1182b5deca).

  **Further reading:** [DevDocs: sqlite3_stmt_scanstatus_reset](https://devdocs.io/sqlite/c3ref/stmt_scanstatus_reset) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stmt_scanstatus_reset](https://www.sqlite.org/c3ref/stmt_scanstatus_reset.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus_v2`](../../docs/core_catalog/bindings/db.lm2#L28170)

  **Call shape [`sqlite3_stmt_scanstatus_v2`](../../docs/core_catalog/bindings/db.lm2#L28170):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus_v2(input_pStmt input_idx input_iScanStatusOp input_flags input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95815)

  Source: [sqlite3.h:10832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10832) · [sqlite3.c:11157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_13d40be35b8d9e79).

  **Further reading:** [DevDocs: sqlite3_stmt_scanstatus_v2](https://devdocs.io/sqlite/c3ref/stmt_scanstatus) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stmt_scanstatus_v2](https://www.sqlite.org/c3ref/stmt_scanstatus.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_status`](../../docs/core_catalog/bindings/db.lm2#L28152)

  * CAPI3REF: Prepared Statement Status * METHOD: sqlite3_stmt * * ^(Each prepared statement maintains various * [SQLITE_STMTSTATUS counters] that measure the number * of times it has performed specific operations.)^ These counters can * be used to monitor the performance characteristics of the prepared * statements. For example, if the number of table steps greatly exceeds * the number of table searches or result rows, that would tend to indicate * that the prepared statement is using a full table scan rather than * an index. * * ^(This interface is used to retrieve and reset counter values from * a [prepared statement]. The first argument is the prepared statement * object to be interrogated. The second argument * is an integer code for a specific [SQLITE_STMTSTATUS counter] * to be interrogated.)^ * ^The current value of the requested counter is returned. * ^If the resetFlg is true, then the counter is reset to zero after this * interface call returns. * * See also: [sqlite3_status()] and [sqlite3_db_status()].

  **Call shape [`sqlite3_stmt_status`](../../docs/core_catalog/bindings/db.lm2#L28152):**

  ```lm2
  db\sql\sqlite3\stmt_status(input_arg1 input_op input_resetFlg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95459)

  Source: [sqlite3.c:95456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95456) · [sqlite3.h:9300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_07fee3bab546c83b).

  **Further reading:** [DevDocs: sqlite3_stmt_status](https://devdocs.io/sqlite/c3ref/stmt_status) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stmt_status](https://www.sqlite.org/c3ref/stmt_status.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_reset`](../../docs/core_catalog/bindings/db.lm2#L29553)

  **Call shape [`sqlite3_str_reset`](../../docs/core_catalog/bindings/db.lm2#L29553):**

  ```lm2
  db\sql\sqlite3\str_reset(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34134)

  Source: [sqlite3.h:8971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8971)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_cde1da168cb4febf).

  **Further reading:** [DevDocs: sqlite3_str_reset](https://devdocs.io/sqlite/c3ref/str_append) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_reset](https://www.sqlite.org/c3ref/str_append.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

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

- [`db\sql\PQconnectStartParams`](../../docs/core_catalog/bindings/db.lm2#L22410)

  PQconnectStartParams

  **Call shape [`PQconnectStartParams`](../../docs/core_catalog/bindings/db.lm2#L22410):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectStartParams(input_keywords input_values input_expand_dbname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-867)

  Source: [fe-connect.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L847) · [libpq-fe.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_4b1e62b8ab47b6d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectStartParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectdbParams`](../../docs/core_catalog/bindings/db.lm2#L22418)

  PQconnectdbParams

  **Call shape [`PQconnectdbParams`](../../docs/core_catalog/bindings/db.lm2#L22418):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectdbParams(input_keywords input_values input_expand_dbname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-765)

  Source: [fe-connect.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L742) · [libpq-fe.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_c898e74dc9435a92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectdbParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22487)

  **Call shape [`PQescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22487):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeBytea(input_from input_from_length input_to_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4606)

  Source: [libpq-fe.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L657)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_4801a5bb6dee5f76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeByteaConn`](../../docs/core_catalog/bindings/db.lm2#L23105)

  **Call shape [`PQescapeByteaConn`](../../docs/core_catalog/bindings/db.lm2#L23105):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeByteaConn(input_conn input_from input_from_length input_to_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4590)

  Source: [libpq-fe.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L649)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_2dcf6f0593c42d6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeByteaConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeIdentifier`](../../docs/core_catalog/bindings/db.lm2#L23082)

  **Call shape [`PQescapeIdentifier`](../../docs/core_catalog/bindings/db.lm2#L23082):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeIdentifier(input_conn input_str input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4419)

  Source: [libpq-fe.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L648)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_fb072368b8ed0801).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeIdentifier](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeLiteral`](../../docs/core_catalog/bindings/db.lm2#L23089)

  **Call shape [`PQescapeLiteral`](../../docs/core_catalog/bindings/db.lm2#L23089):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeLiteral(input_conn input_str input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4413)

  Source: [libpq-fe.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L647)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_755f7e79098d9688).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeLiteral](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeString`](../../docs/core_catalog/bindings/db.lm2#L23481)

  These forms are deprecated!

  **Call shape [`PQescapeString`](../../docs/core_catalog/bindings/db.lm2#L23481):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeString(input_to input_from input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4230)

  Source: [libpq-fe.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L655) · [libpq-fe.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_cb809d9831100d05).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeString](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeStringConn`](../../docs/core_catalog/bindings/db.lm2#L23350)

  Quoting strings before inclusion in queries.

  **Call shape [`PQescapeStringConn`](../../docs/core_catalog/bindings/db.lm2#L23350):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeStringConn(input_conn input_to input_from input_length input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4208)

  Source: [libpq-fe.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L643) · [libpq-fe.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7a104d6b4d9c65ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeStringConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexecParams`](../../docs/core_catalog/bindings/db.lm2#L23068)

  PQexecParams Like PQexec, but use extended query protocol so we can pass parameters

  **Upstream usage excerpt:**

  ```c
   */

  /* Here is our out-of-line parameter value */
  paramValues[0] = "joe's place";

  res = PQexecParams(conn,
                                     "SELECT * FROM test1 WHERE t = $1",
                                     1,		/* one param */
                                     NULL,	/* let the backend deduce param type */
                                     paramValues,
                                     NULL,	/* don't need param lengths since text */
                                     NULL,	/* default to all text params */
                                     1);		/* ask for binary results */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL; сначала выполнить соседний testlibpq3.sql в отдельной тестовой БД.

  **Call shape [`PQexecParams`](../../docs/core_catalog/bindings/db.lm2#L23068):**

  ```lm2
  db\sql\postgresql_libpq\PQexecParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2293)

  Source: [fe-exec.c:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2288) · [libpq-fe.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7cca44c86807a073).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexecParams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnparams`](../../docs/core_catalog/bindings/db.lm2#L24330)

  PQnparams: returns the number of input parameters of a prepared statement.

  **Call shape [`PQnparams`](../../docs/core_catalog/bindings/db.lm2#L24330):**

  ```lm2
  db\sql\postgresql_libpq\PQnparams(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3946)

  Source: [fe-exec.c:3942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3942) · [libpq-fe.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a14ba45879f8d0ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnparams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQparameterStatus`](../../docs/core_catalog/bindings/db.lm2#L23522)

  **Call shape [`PQparameterStatus`](../../docs/core_catalog/bindings/db.lm2#L23522):**

  ```lm2
  db\sql\postgresql_libpq\PQparameterStatus(input_conn input_paramName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7599)

  Source: [libpq-fe.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6a20c39eea6ac8ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQparameterStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQparamtype`](../../docs/core_catalog/bindings/db.lm2#L23644)

  PQparamtype: returns type Oid of the specified statement parameter.

  **Call shape [`PQparamtype`](../../docs/core_catalog/bindings/db.lm2#L23644):**

  ```lm2
  db\sql\postgresql_libpq\PQparamtype(input_res input_param_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3957)

  Source: [fe-exec.c:3953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3953) · [libpq-fe.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_8b8b260757aca338).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQparamtype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpingParams`](../../docs/core_catalog/bindings/db.lm2#L22396)

  PQpingParams

  **Call shape [`PQpingParams`](../../docs/core_catalog/bindings/db.lm2#L22396):**

  ```lm2
  db\sql\postgresql_libpq\PQpingParams(input_keywords input_values input_expand_dbname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-783)

  Source: [fe-connect.c:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L777) · [libpq-fe.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_f7efc3a945203fa4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpingParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQueryParams`](../../docs/core_catalog/bindings/db.lm2#L23044)

  PQsendQueryParams Like PQsendQuery, but use extended query protocol so we can pass parameters

  **Call shape [`PQsendQueryParams`](../../docs/core_catalog/bindings/db.lm2#L23044):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQueryParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1509)

  Source: [fe-exec.c:1504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1504) · [libpq-fe.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_f666e02076d960fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQueryParams](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQunescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22473)

  PQunescapeBytea - converts the null terminated string representation of a bytea, strtext, into binary, filling a buffer. It returns a pointer to the buffer (or NULL on error), and the size of the buffer in retbuflen. The pointer may subsequently be used as an argument to the function PQfreemem.

  **Call shape [`PQunescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22473):**

  ```lm2
  db\sql\postgresql_libpq\PQunescapeBytea(input_strtext input_retbuflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4631)

  Source: [fe-exec.c:4618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4618) · [libpq-fe.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6336daac7f012c89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQunescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_escape`](../../docs/core_catalog/bindings/db.lm2#L21602)

  apr_dbd_escape: escape a string so it is safe for use in query/select

  **Result:** the escaped, safe string

  **Call shape [`apr_dbd_escape`](../../docs/core_catalog/bindings/db.lm2#L21602):**

  ```lm2
  db\sql\apr_util\dbd_escape(input_driver input_pool input_string input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-360)

  Source: [apr_dbd.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L355) · [apr_dbd.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_accc3489094b6d87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\bind_blob`](../../docs/core_catalog/bindings/db.lm2#L28052)

  * CAPI3REF: Binding Values To Prepared Statements * KEYWORDS: {host parameter} {host parameters} {host parameter name} * KEYWORDS: {SQL parameter} {SQL parameters} {parameter binding} * METHOD: sqlite3_stmt * * ^(In the SQL statement text input to [sqlite3_prepare_v2()] and its variants, * literals may be replaced by a [parameter] that matches one of the following * templates: * * <ul> * <li> ? * <li> ?NNN * <li> :VVV * <li> @VVV * <li> $VVV * </ul> * * In the templates above, NNN represents an integer literal, * and VVV represents an alphanumeric identifier.)^ ^The values of these * parameters (also called "host parameter names" or "SQL parameters") * can be set using the sqlite3_bind_*() routines defined here. * * ^The first argument to the sqlite3_bind_*() routines is always * a pointer to the [sqlite3_stmt] object returned from * [sqlite3_prepare_v2()] or its variants. * * ^The second argument is the index of the SQL parameter to be set. * ^The leftmost SQL parameter has an index of 1. ^When the same named * SQL parameter is used more than once, second and subsequent * occurrences have the same index as the first occurrence. * ^The index for named parameters can be looked up using the * [sqlite3_bind_parameter_index()] API if desired. ^The index * for "?NNN" parameters is the value of NNN. * ^The NNN value must be between 1 and the [sqlite3_limit()] * parameter [SQLITE_LIMIT_VARIABLE_NUMBER] (default value: 32766). * * ^The third argument is the value to bind to the parameter. * ^If the third parameter to sqlite3_bind_text() or sqlite3_bind_text16() * or sqlite3_bind_blob() is a NULL pointer then the fourth parameter * is ignored and the end result is the same as sqlite3_bind_null(). * ^If the third parameter to sqlite3_bind_text() is not NULL, then * it should be a pointer to well-formed UTF8 text. * ^If the third parameter to sqlite3_bind_text16() is not NULL, then * it should be a pointer to well-formed UTF16 text. * ^If the third parameter to sqlite3_bind_text64() is not NULL, then * it should be a pointer to a well-formed unicode string that is * either UTF8 if the sixth parameter is SQLITE_UTF8 or SQLITE_UTF8_ZT, * or UTF16 otherwise. * * [[byte-order determination rules]] ^The byte-order of * UTF16 input text is determined by the byte-order mark (BOM, U+FEFF) * found in the first character, which is removed, or in the absence of a BOM * the byte order is the native byte order of the host * machine for sqlite3_bind_text16() or the byte order specified in * the 6th parameter for sqlite3_bind_text64().)^ * ^If UTF16 input text contains invalid unicode * characters, then SQLite might change those invalid characters * into the unicode replacement character: U+FFFD. * * ^(In those routines that have a fourth argument, its value is the * number of bytes in the parameter. To be clear: the value is the * number of <u>bytes</u> in the value, not the number of characters.)^ * ^If the fourth parameter to sqlite3_bind_text() or sqlite3_bind_text16() * is negative, then the length of the string is * the number of bytes up to the first zero terminator. * If the fourth parameter to sqlite3_bind_blob() is negative, then * the behavior is undefined. * If a non-negative fourth parameter is provided to sqlite3_bind_text() * or sqlite3_bind_text16() or sqlite3_bind_text64() then * that parameter must be the byte offset * where the NUL terminator would occur assuming the string were NUL * terminated. If any NUL characters occur at byte offsets less than * the value of the fourth parameter then the resulting string value will * contain embedded NULs. The result of expressions involving strings * with embedded NULs is undefined. * * ^The fifth argument to the BLOB and string binding interfaces controls * or indicates the lifetime of the object referenced by the third parameter. * These three options exist: * ^ (1) A destructor to dispose of the BLOB or string after SQLite has finished * with it may be passed. ^It is called to dispose of the BLOB or string even * if the call to the bind API fails, except the destructor is not called if * the third parameter is a NULL pointer or the fourth parameter is negative. * ^ (2) The special constant, [SQLITE_STATIC], may be passed to indicate that * the application remains responsible for disposing of the object. ^In this * case, the object and the provided pointer to it must remain valid until * either the prepared statement is finalized or the same SQL parameter is * bound to something else, whichever occurs sooner. * ^ (3) The constant, [SQLITE_TRANSIENT], may be passed to indicate that the * object is to be copied prior to the return from sqlite3_bind_*(). ^The * object and pointer to it must remain valid until then. ^SQLite will then * manage the lifetime of its private copy. * * ^The sixth argument (the E argument) * to sqlite3_bind_text64(S,K,Z,N,D,E) must be one of * [SQLITE_UTF8], [SQLITE_UTF8_ZT], [SQLITE_UTF16], [SQLITE_UTF16BE], * or [SQLITE_UTF16LE] to specify the encoding of the text in the * third parameter, Z. The special value [SQLITE_UTF8_ZT] means that the * string argument is both UTF-8 encoded and is zero-terminated. In other * words, SQLITE_UTF8_ZT means that the Z array is allocated to hold at * least N+1 bytes and that the Z[N] byte is zero. If * the E argument to sqlite3_bind_text64(S,K,Z,N,D,E) is not one of the * allowed values shown above, or if the text encoding is different * from the encoding specified by the sixth parameter, then the behavior * is undefined. * * ^The sqlite3_bind_zeroblob() routine binds a BLOB of length N that * is filled with zeroes. ^A zeroblob uses a fixed amount of memory * (just an integer to hold its size) while it is being processed. * Zeroblobs are intended to serve as placeholders for BLOBs whose * content is later written using * [sqlite3_blob_open | incremental BLOB I/O] routines. * ^A negative value for the zeroblob results in a zero-length BLOB. * * ^The sqlite3_bind_pointer(S,I,P,T,D) routine causes the I-th parameter in * [prepared statement] S to have an SQL value of NULL, but to also be * associated with the pointer P of type T. ^D is either a NULL pointer or * a pointer to a destructor function for P. ^SQLite will invoke the * destructor D with a single argument of P when it is finished using * P, even if the call to sqlite3_bind_pointer() fails. Due to a * historical design quirk, results are undefined if D is * SQLITE_TRANSIENT. The T parameter should be a static string, * preferably a string literal. The sqlite3_bind_pointer() routine is * part of the [pointer passing interface] added for SQLite 3.20.0. * * ^If any of the sqlite3_bind_*() routines are called with a NULL pointer * for the [prepared statement] or with a prepared statement for which * [sqlite3_step()] has been called more recently than [sqlite3_reset()], * then the call will return [SQLITE_MISUSE]. If any sqlite3_bind_() * routine is passed a [prepared statement] that has been finalized, the * result is undefined and probably harmful. * * ^Bindings are not cleared by the [sqlite3_reset()] routine. * ^Unbound parameters are interpreted as NULL. * * ^The sqlite3_bind_* routines return [SQLITE_OK] on success or an * [error code] if anything goes wrong. * ^[SQLITE_TOOBIG] might be returned if the size of a string or BLOB * exceeds limits imposed by [sqlite3_limit]([SQLITE_LIMIT_LENGTH]) or * [SQLITE_MAX_LENGTH]. * ^[SQLITE_RANGE] is returned if the parameter * index is out of range. ^[SQLITE_NOMEM] is returned if malloc() fails. * * See also: [sqlite3_bind_parameter_count()], * [sqlite3_bind_parameter_name()], and [sqlite3_bind_parameter_index()].

  **Call shape [`sqlite3_bind_blob`](../../docs/core_catalog/bindings/db.lm2#L28052):**

  ```lm2
  db\sql\sqlite3\bind_blob(input_arg1 input_arg2 input_arg3 input_n input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95071)

  Source: [sqlite3.c:95068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95068) · [sqlite3.h:4911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4911)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4b88e6185656bda2).

  **Further reading:** [DevDocs: sqlite3_bind_blob](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_blob](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_blob64`](../../docs/core_catalog/bindings/db.lm2#L28090)

  **Call shape [`sqlite3_bind_blob64`](../../docs/core_catalog/bindings/db.lm2#L28090):**

  ```lm2
  db\sql\sqlite3\bind_blob64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95083)

  Source: [sqlite3.h:5059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5059) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_2a6bd9ac6654fef6).

  **Further reading:** [DevDocs: sqlite3_bind_blob64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_blob64](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_double`](../../docs/core_catalog/bindings/db.lm2#L28105)

  **Call shape [`sqlite3_bind_double`](../../docs/core_catalog/bindings/db.lm2#L28105):**

  ```lm2
  db\sql\sqlite3\bind_double(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95093)

  Source: [sqlite3.h:5061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5061) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5fceffb6a8c90c8d).

  **Further reading:** [DevDocs: sqlite3_bind_double](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_double](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_int`](../../docs/core_catalog/bindings/db.lm2#L28120)

  **Call shape [`sqlite3_bind_int`](../../docs/core_catalog/bindings/db.lm2#L28120):**

  ```lm2
  db\sql\sqlite3\bind_int(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95104)

  Source: [sqlite3.h:5062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5062) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_de6428445d4f8c48).

  **Further reading:** [DevDocs: sqlite3_bind_int](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_int](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_int64`](../../docs/core_catalog/bindings/db.lm2#L28288)

  **Call shape [`sqlite3_bind_int64`](../../docs/core_catalog/bindings/db.lm2#L28288):**

  ```lm2
  db\sql\sqlite3\bind_int64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95107)

  Source: [sqlite3.h:5063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5063) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3dd3e1520f137066).

  **Further reading:** [DevDocs: sqlite3_bind_int64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_int64](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_null`](../../docs/core_catalog/bindings/db.lm2#L27871)

  **Call shape [`sqlite3_bind_null`](../../docs/core_catalog/bindings/db.lm2#L27871):**

  ```lm2
  db\sql\sqlite3\bind_null(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95149)

  Source: [sqlite3.h:5064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5064) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fa82b371cd451190).

  **Further reading:** [DevDocs: sqlite3_bind_null](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_null](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_count`](../../docs/core_catalog/bindings/db.lm2#L29338)

  * CAPI3REF: Number Of SQL Parameters * METHOD: sqlite3_stmt * * ^This routine can be used to find the number of [SQL parameters] * in a [prepared statement]. SQL parameters are tokens of the * form "?", "?NNN", ":AAA", "$AAA", or "@AAA" that serve as * placeholders for values that are [sqlite3_bind_blob | bound] * to the parameters at a later time. * * ^(This routine actually returns the index of the largest (rightmost) * parameter. For all forms except ?NNN, this will correspond to the * number of unique parameters. If parameters of the ?NNN form are used, * there may be gaps in the list.)^ * * See also: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_name()], and * [sqlite3_bind_parameter_index()].

  **Call shape [`sqlite3_bind_parameter_count`](../../docs/core_catalog/bindings/db.lm2#L29338):**

  ```lm2
  db\sql\sqlite3\bind_parameter_count(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95284)

  Source: [sqlite3.c:95280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95280) · [sqlite3.h:5074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5074)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_579dfd6c2576c7ba).

  **Further reading:** [DevDocs: sqlite3_bind_parameter_count](https://devdocs.io/sqlite/c3ref/bind_parameter_count) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_parameter_count](https://www.sqlite.org/c3ref/bind_parameter_count.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_index`](../../docs/core_catalog/bindings/db.lm2#L27742)

  * CAPI3REF: Index Of A Parameter With A Given Name * METHOD: sqlite3_stmt * * ^Return the index of an SQL parameter given its name. ^The * index value returned is suitable for use as the second * parameter to [sqlite3_bind_blob|sqlite3_bind()]. ^A zero * is returned if no matching parameter is found. ^The parameter * name must be given in UTF-8 even if the original statement * was prepared from UTF-16 text using [sqlite3_prepare16_v2()] or * [sqlite3_prepare16_v3()]. * * See also: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_count()], and * [sqlite3_bind_parameter_name()].

  **Call shape [`sqlite3_bind_parameter_index`](../../docs/core_catalog/bindings/db.lm2#L27742):**

  ```lm2
  db\sql\sqlite3\bind_parameter_index(input_arg1 input_zName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95310)

  Source: [sqlite3.h:5123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5123) · [sqlite3.h:5139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_23a68b4083209536).

  **Further reading:** [DevDocs: sqlite3_bind_parameter_index](https://devdocs.io/sqlite/c3ref/bind_parameter_index) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_parameter_index](https://www.sqlite.org/c3ref/bind_parameter_index.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_name`](../../docs/core_catalog/bindings/db.lm2#L27786)

  * CAPI3REF: Name Of A Host Parameter * METHOD: sqlite3_stmt * * ^The sqlite3_bind_parameter_name(P,N) interface returns * the name of the N-th [SQL parameter] in the [prepared statement] P. * ^(SQL parameters of the form "?NNN" or ":AAA" or "@AAA" or "$AAA" * have a name which is the string "?NNN" or ":AAA" or "@AAA" or "$AAA" * respectively. * In other words, the initial ":" or "$" or "@" or "?" * is included as part of the name.)^ * ^Parameters of the form "?" without a following integer have no name * and are referred to as "nameless" or "anonymous parameters". * * ^The first host parameter has an index of 1, not 0. * * ^If the value N is out of range or if the N-th parameter is * nameless, then NULL is returned. ^The returned string is * always in UTF-8 encoding even if the named parameter was * originally specified as UTF-16 in [sqlite3_prepare16()], * [sqlite3_prepare16_v2()], or [sqlite3_prepare16_v3()]. * * See also: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_count()], and * [sqlite3_bind_parameter_index()].

  **Call shape [`sqlite3_bind_parameter_name`](../../docs/core_catalog/bindings/db.lm2#L27786):**

  ```lm2
  db\sql\sqlite3\bind_parameter_name(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95295)

  Source: [sqlite3.c:95289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95289) · [sqlite3.h:5095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5095)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ed30168210232fa0).

  **Further reading:** [DevDocs: sqlite3_bind_parameter_name](https://devdocs.io/sqlite/c3ref/bind_parameter_name) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_parameter_name](https://www.sqlite.org/c3ref/bind_parameter_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_pointer`](../../docs/core_catalog/bindings/db.lm2#L28209)

  **Call shape [`sqlite3_bind_pointer`](../../docs/core_catalog/bindings/db.lm2#L28209):**

  ```lm2
  db\sql\sqlite3\bind_pointer(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95159)

  Source: [sqlite3.h:5070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5070) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5ef09556ab33e07e).

  **Further reading:** [DevDocs: sqlite3_bind_pointer](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_pointer](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text`](../../docs/core_catalog/bindings/db.lm2#L28009)

  **Call shape [`sqlite3_bind_text`](../../docs/core_catalog/bindings/db.lm2#L28009):**

  ```lm2
  db\sql\sqlite3\bind_text(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95178)

  Source: [sqlite3.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5065) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_adf86a231048feef).

  **Further reading:** [DevDocs: sqlite3_bind_text](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_text](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text16`](../../docs/core_catalog/bindings/db.lm2#L28071)

  **Call shape [`sqlite3_bind_text16`](../../docs/core_catalog/bindings/db.lm2#L28071):**

  ```lm2
  db\sql\sqlite3\bind_text16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95203)

  Source: [sqlite3.h:5066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5066) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_269f6b394356755f).

  **Further reading:** [DevDocs: sqlite3_bind_text16](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_text16](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text64`](../../docs/core_catalog/bindings/db.lm2#L28030)

  **Call shape [`sqlite3_bind_text64`](../../docs/core_catalog/bindings/db.lm2#L28030):**

  ```lm2
  db\sql\sqlite3\bind_text64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95187)

  Source: [sqlite3.h:5067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5067) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_957927c1345f2728).

  **Further reading:** [DevDocs: sqlite3_bind_text64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_text64](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_value`](../../docs/core_catalog/bindings/db.lm2#L28273)

  **Call shape [`sqlite3_bind_value`](../../docs/core_catalog/bindings/db.lm2#L28273):**

  ```lm2
  db\sql\sqlite3\bind_value(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95213)

  Source: [sqlite3.h:5069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5069) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_959cec1556151451).

  **Further reading:** [DevDocs: sqlite3_bind_value](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_value](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L28134)

  **Call shape [`sqlite3_bind_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L28134):**

  ```lm2
  db\sql\sqlite3\bind_zeroblob(input_arg1 input_arg2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95247)

  Source: [sqlite3.h:5071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5071) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_69d4ddcff1e0cbd0).

  **Further reading:** [DevDocs: sqlite3_bind_zeroblob](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_zeroblob](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28303)

  **Call shape [`sqlite3_bind_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28303):**

  ```lm2
  db\sql\sqlite3\bind_zeroblob64(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95262)

  Source: [sqlite3.h:5072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5072) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3efae8bf0a97287c).

  **Further reading:** [DevDocs: sqlite3_bind_zeroblob64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_bind_zeroblob64](https://www.sqlite.org/c3ref/bind_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\carray_bind`](../../docs/core_catalog/bindings/db.lm2#L28257)

  * Invoke this interface in order to bind to the single-argument * version of CARRAY(). Same as sqlite3_carray_bind_v2() with the * pDestroy parameter set to NULL.

  **Call shape [`sqlite3_carray_bind`](../../docs/core_catalog/bindings/db.lm2#L28257):**

  ```lm2
  db\sql\sqlite3\carray_bind(input_pStmt input_i input_aData input_nData input_mFlags input_xDel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:235033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-235033)

  Source: [sqlite3.c:235028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L235028) · [sqlite3.h:11413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11413)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_02e74ddf4bf8b466).

  **Further reading:** [DevDocs: sqlite3_carray_bind](https://devdocs.io/sqlite/c3ref/carray_bind) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_carray_bind](https://www.sqlite.org/c3ref/carray_bind.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\carray_bind_v2`](../../docs/core_catalog/bindings/db.lm2#L28235)

  * CAPI3REF: Bind array values to the CARRAY table-valued function * * The sqlite3_carray_bind_v2(S,I,P,N,F,X,D) interface binds an array value to * parameter that is the first argument of the [carray() table-valued function]. * The S parameter is a pointer to the [prepared statement] that uses the * carray() functions. I is the parameter index to be bound. I must be the * index of the parameter that is the first argument to the carray() * table-valued function. P is a pointer to the array to be bound, and N * is the number of elements in the array. The F argument is one of * constants [SQLITE_CARRAY_INT32], [SQLITE_CARRAY_INT64], * [SQLITE_CARRAY_DOUBLE], [SQLITE_CARRAY_TEXT], * or [SQLITE_CARRAY_BLOB] to indicate the datatype of the array P. * * If the X argument is not a NULL pointer or one of the special * values [SQLITE_STATIC] or [SQLITE_TRANSIENT], then SQLite will invoke * the function X with argument D when it is finished using the data in P. * The call to X(D) is a destructor for the array P. The destructor X(D) * is invoked even if the call to sqlite3_carray_bind_v2() fails. If the X * parameter is the special-case value [SQLITE_STATIC], then SQLite assumes * that the data static and the destructor is never invoked. If the X * parameter is the special-case value [SQLITE_TRANSIENT], then * sqlite3_carray_bind_v2() makes its own private copy of the data prior * to returning and never invokes the destructor X. * * The sqlite3_carray_bind() function works the same as sqlite3_carray_bind_v2() * with a D parameter set to P. In other words, * sqlite3_carray_bind(S,I,P,N,F,X) is same as * sqlite3_carray_bind_v2(S,I,P,N,F,X,P).

  **Call shape [`sqlite3_carray_bind_v2`](../../docs/core_catalog/bindings/db.lm2#L28235):**

  ```lm2
  db\sql\sqlite3\carray_bind_v2(input_pStmt input_i input_aData input_nData input_mFlags input_xDel input_pDel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:234928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-234928)

  Source: [sqlite3.c:234913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L234913) · [sqlite3.h:11374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_2e2b77e247af4594).

  **Further reading:** [DevDocs: sqlite3_carray_bind_v2](https://devdocs.io/sqlite/c3ref/carray_bind) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_carray_bind_v2](https://www.sqlite.org/c3ref/carray_bind.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\clear_bindings`](../../docs/core_catalog/bindings/db.lm2#L29347)

  * CAPI3REF: Reset All Bindings On A Prepared Statement * METHOD: sqlite3_stmt * * ^Contrary to the intuition of many, [sqlite3_reset()] does not reset * the [sqlite3_bind_blob | bindings] on a [prepared statement]. * ^Use this routine to reset all host parameters to NULL.

  **Call shape [`sqlite3_clear_bindings`](../../docs/core_catalog/bindings/db.lm2#L29347):**

  ```lm2
  db\sql\sqlite3\clear_bindings(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93399)

  Source: [sqlite3.c:93396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93396) · [sqlite3.h:5141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5141)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_128f9e8b5fcf0c29).

  **Further reading:** [DevDocs: sqlite3_clear_bindings](https://devdocs.io/sqlite/c3ref/clear_bindings) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_clear_bindings](https://www.sqlite.org/c3ref/clear_bindings.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\transfer_bindings`](../../docs/core_catalog/bindings/db.lm2#L29324)

  * Deprecated external interface. Internal/core SQLite code * should call sqlite3TransferBindings. * * It is misuse to call this routine with statements from different * database connections. But as this is a deprecated interface, we * will not bother to check for that condition. * * If the two statements contain a different number of bindings, then * an SQLITE_ERROR is returned. Nothing else can go wrong, so otherwise * SQLITE_OK is returned.

  **Call shape [`sqlite3_transfer_bindings`](../../docs/core_catalog/bindings/db.lm2#L29324):**

  ```lm2
  db\sql\sqlite3\transfer_bindings(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95344)

  Source: [sqlite3.c:95332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95332) · [sqlite3.h:6054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6054)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_424b9c201b1e612b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_parameter`](../../docs/core_catalog/bindings/db.lm2#L28459)

  * CAPI3REF: Obtain Values For URI Parameters * * These are utility routines, useful to [VFS|custom VFS implementations], * that check if a database file was a URI that contained a specific query * parameter, and if so obtains the value of that query parameter. * * The first parameter to these interfaces (hereafter referred to * as F) must be one of: * <ul> * <li> A database filename pointer created by the SQLite core and * passed into the xOpen() method of a VFS implementation, or * <li> A filename obtained from [sqlite3_db_filename()], or * <li> A new filename constructed using [sqlite3_create_filename()]. * </ul> * If the F parameter is not one of the above, then the behavior is * undefined and probably undesirable. Older versions of SQLite were * more tolerant of invalid F parameters than newer versions. * * If F is a suitable filename (as described in the previous paragraph) * and if P is the name of the query parameter, then * sqlite3_uri_parameter(F,P) returns the value of the P * parameter if it exists or a NULL pointer if P does not appear as a * query parameter on F. If P is a query parameter of F and it * has no explicit value, then sqlite3_uri_parameter(F,P) returns * a pointer to an empty string. * * The sqlite3_uri_boolean(F,P,B) routine assumes that P is a boolean * parameter and returns true (1) or false (0) according to the value * of P. The sqlite3_uri_boolean(F,P,B) routine returns true (1) if the * value of query parameter P is one of "yes", "true", or "on" in any * case or if the value begins with a non-zero number. The * sqlite3_uri_boolean(F,P,B) routines returns false (0) if the value of * query parameter P is one of "no", "false", or "off" in any case or * if the value begins with a numeric zero. If P is not a query * parameter on F or if the value of P does not match any of the * above, then sqlite3_uri_boolean(F,P,B) returns (B!=0). * * The sqlite3_uri_int64(F,P,D) routine converts the value of P into a * 64-bit signed integer and returns that integer, or D if P does not * exist or if the value of P is something other than an integer. * * The sqlite3_uri_key(F,N) returns a pointer to the name (not * the value) of the N-th query parameter for filename F, or a NULL * pointer if N is less than zero or greater than the number of query * parameters minus 1. The N value is zero-based so N should be 0 to obtain * the name of the first query parameter, 1 for the second parameter, and * so forth. * * If F is a NULL pointer, then sqlite3_uri_parameter(F,P) returns NULL and * sqlite3_uri_boolean(F,P,B) returns B. If F is not a NULL pointer and * is not a database file pathname pointer that the SQLite core passed * into the xOpen VFS method, then the behavior of this routine is undefined * and probably undesirable. * * Beginning with SQLite [version 3.31.0] ([dateof:3.31.0]) the input F * parameter can also be the name of a rollback journal file or WAL file * in addition to the main database file. Prior to version 3.31.0, these * routines would only work if F was the name of the main database file. * When the F parameter is the name of the rollback journal or WAL file, * it has access to all the same query parameters as were found on the * main database file. * * See the [URI filename] documentation for additional information.

  **Call shape [`sqlite3_uri_parameter`](../../docs/core_catalog/bindings/db.lm2#L28459):**

  ```lm2
  db\sql\sqlite3\uri_parameter(input_z input_zParam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:193297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193297)

  Source: [sqlite3.h:4043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4043) · [sqlite3.h:4108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e821ff11397cf67c).

  **Further reading:** [DevDocs: sqlite3_uri_parameter](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_uri_parameter](https://www.sqlite.org/c3ref/uri_boolean.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_frombind`](../../docs/core_catalog/bindings/db.lm2#L29639)

  Return true if a parameter value originated from an sqlite3_bind()

  **Call shape [`sqlite3_value_frombind`](../../docs/core_catalog/bindings/db.lm2#L29639):**

  ```lm2
  db\sql\sqlite3\value_frombind(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93589)

  Source: [sqlite3.c:93588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93588) · [sqlite3.h:6199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_88f79c8c3ec89077).

  **Further reading:** [DevDocs: sqlite3_value_frombind](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_frombind](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

<a id="purpose-large-objects"></a>
## Large objects and streaming data

Open a PostgreSQL large object through its own descriptor. COPY transfers rows or blocks as a stream and has separate completion operations.

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `fd`, `lobjId`, `filename`, `mode` | A PostgreSQL large-object ID and the handle returned by lo_open; mode sets access, and filename selects an import/export file. |
| `len`, `buf`, `offset`, `whence`, `buffer`, `nbytes`, `errormsg` | Data and chunk size for lo/COPY; offset and whence specify a seek. On COPY completion, errormsg supplies the server with a transfer-failure reason. |

- [`db\sql\PQputCopyData`](../../docs/core_catalog/bindings/db.lm2#L22964)

  Routines for copy in/out

  **Call shape [`PQputCopyData`](../../docs/core_catalog/bindings/db.lm2#L22964):**

  ```lm2
  db\sql\postgresql_libpq\PQputCopyData(input_conn input_buffer input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2712)

  Source: [fe-exec.c:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2705) · [libpq-fe.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_dc07b41fde6a582f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputCopyEnd`](../../docs/core_catalog/bindings/db.lm2#L22723)

  PQputCopyEnd - send EOF indication to the backend during COPY IN

  **Call shape [`PQputCopyEnd`](../../docs/core_catalog/bindings/db.lm2#L22723):**

  ```lm2
  db\sql\postgresql_libpq\PQputCopyEnd(input_conn input_errormsg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2766)

  Source: [fe-exec.c:2758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2758) · [libpq-fe.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_d8bd8e97a94ab97e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputCopyEnd](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputline`](../../docs/core_catalog/bindings/db.lm2#L22853)

  PQputline -- sends a string to the backend during COPY IN. Returns 0 if OK, EOF if not.

  **Call shape [`PQputline`](../../docs/core_catalog/bindings/db.lm2#L22853):**

  ```lm2
  db\sql\postgresql_libpq\PQputline(input_conn input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2935)

  Source: [fe-exec.c:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2926) · [libpq-fe.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_8c4e46202d2e9589).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_close`](../../docs/core_catalog/bindings/db.lm2#L23142)

  lo_close closes an existing large object

  **Call shape [`lo_close`](../../docs/core_catalog/bindings/db.lm2#L23142):**

  ```lm2
  db\sql\postgresql_libpq\lo_close(input_conn input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-96)

  Source: [fe-lobj.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L88) · [libpq-fe.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L690)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_b73d4797df732f6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_creat`](../../docs/core_catalog/bindings/db.lm2#L23184)

  lo_creat create a new large object the mode is ignored (once upon a time it had a use)

  **Call shape [`lo_creat`](../../docs/core_catalog/bindings/db.lm2#L23184):**

  ```lm2
  db\sql\postgresql_libpq\lo_creat(input_conn input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-438)

  Source: [fe-lobj.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L429) · [libpq-fe.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_5d119dfa6bd9dafe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_create`](../../docs/core_catalog/bindings/db.lm2#L22559)

  lo_create create a new large object if lobjId isn't InvalidOid, it specifies the OID to (attempt to) create

  **Call shape [`lo_create`](../../docs/core_catalog/bindings/db.lm2#L22559):**

  ```lm2
  db\sql\postgresql_libpq\lo_create(input_conn input_lobjId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-474)

  Source: [fe-lobj.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L465) · [libpq-fe.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L696)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_be672b335b628e40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_export`](../../docs/core_catalog/bindings/db.lm2#L22586)

  lo_export - exports an (inversion) large object. returns -1 upon failure, 1 if OK

  **Call shape [`lo_export`](../../docs/core_catalog/bindings/db.lm2#L22586):**

  ```lm2
  db\sql\postgresql_libpq\lo_export(input_conn input_lobjId input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-748)

  Source: [fe-lobj.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L742) · [libpq-fe.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_f215e8ad605065c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_import`](../../docs/core_catalog/bindings/db.lm2#L22735)

  lo_import - imports a file as an (inversion) large object.

  **Call shape [`lo_import`](../../docs/core_catalog/bindings/db.lm2#L22735):**

  ```lm2
  db\sql\postgresql_libpq\lo_import(input_conn input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-626)

  Source: [fe-lobj.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L617) · [libpq-fe.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1caf7baff5337260).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_import_with_oid`](../../docs/core_catalog/bindings/db.lm2#L22879)

  lo_import_with_oid - imports a file as an (inversion) large object. large object id can be specified.

  **Call shape [`lo_import_with_oid`](../../docs/core_catalog/bindings/db.lm2#L22879):**

  ```lm2
  db\sql\postgresql_libpq\lo_import_with_oid(input_conn input_filename input_lobjId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-641)

  Source: [fe-lobj.c:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L631) · [libpq-fe.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L703)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6890e9f26bc40f9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_lseek`](../../docs/core_catalog/bindings/db.lm2#L23250)

  lo_lseek change the current read or write location on a large object

  **Call shape [`lo_lseek`](../../docs/core_catalog/bindings/db.lm2#L23250):**

  ```lm2
  db\sql\postgresql_libpq\lo_lseek(input_conn input_fd input_offset input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-344)

  Source: [fe-lobj.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L339) · [libpq-fe.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L693)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_be303b7b603bdd67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_lseek64`](../../docs/core_catalog/bindings/db.lm2#L23233)

  lo_lseek64 change the current read or write location on a large object

  **Call shape [`lo_lseek64`](../../docs/core_catalog/bindings/db.lm2#L23233):**

  ```lm2
  db\sql\postgresql_libpq\lo_lseek64(input_conn input_fd input_offset input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-385)

  Source: [fe-lobj.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L380) · [libpq-fe.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L694)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_cf15bec7a2e71bb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_open`](../../docs/core_catalog/bindings/db.lm2#L22601)

  Large-object access routines

  **Call shape [`lo_open`](../../docs/core_catalog/bindings/db.lm2#L22601):**

  ```lm2
  db\sql\postgresql_libpq\lo_open(input_conn input_lobjId input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-57)

  Source: [fe-lobj.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L49) · [libpq-fe.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L688)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_e564f94d327dea04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_read`](../../docs/core_catalog/bindings/db.lm2#L23267)

  lo_read read len bytes of the large object into buf

  **Call shape [`lo_read`](../../docs/core_catalog/bindings/db.lm2#L23267):**

  ```lm2
  db\sql\postgresql_libpq\lo_read(input_conn input_fd input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-245)

  Source: [fe-lobj.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L236) · [libpq-fe.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L691)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_20788dcc76eaf198).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_tell`](../../docs/core_catalog/bindings/db.lm2#L23149)

  lo_tell returns the current seek location of the large object

  **Call shape [`lo_tell`](../../docs/core_catalog/bindings/db.lm2#L23149):**

  ```lm2
  db\sql\postgresql_libpq\lo_tell(input_conn input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-515)

  Source: [fe-lobj.c:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L510) · [libpq-fe.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L697)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_41757a893ccf2860).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_tell64`](../../docs/core_catalog/bindings/db.lm2#L23161)

  lo_tell64 returns the current seek location of the large object

  **Call shape [`lo_tell64`](../../docs/core_catalog/bindings/db.lm2#L23161):**

  ```lm2
  db\sql\postgresql_libpq\lo_tell64(input_conn input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-548)

  Source: [fe-lobj.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L543) · [libpq-fe.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_94e9269a9d49e41e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_truncate`](../../docs/core_catalog/bindings/db.lm2#L23306)

  lo_truncate truncates an existing large object to the given size

  **Call shape [`lo_truncate`](../../docs/core_catalog/bindings/db.lm2#L23306):**

  ```lm2
  db\sql\postgresql_libpq\lo_truncate(input_conn input_fd input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-131)

  Source: [fe-lobj.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L123) · [libpq-fe.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_b63d35d389fbf0a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_truncate64`](../../docs/core_catalog/bindings/db.lm2#L23216)

  lo_truncate64 truncates an existing large object to the given size

  **Call shape [`lo_truncate64`](../../docs/core_catalog/bindings/db.lm2#L23216):**

  ```lm2
  db\sql\postgresql_libpq\lo_truncate64(input_conn input_fd input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-195)

  Source: [fe-lobj.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L187) · [libpq-fe.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L700)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_4e08eab15b69b572).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_unlink`](../../docs/core_catalog/bindings/db.lm2#L22571)

  lo_unlink delete a file

  **Call shape [`lo_unlink`](../../docs/core_catalog/bindings/db.lm2#L22571):**

  ```lm2
  db\sql\postgresql_libpq\lo_unlink(input_conn input_lobjId)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-589)

  Source: [fe-lobj.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L583) · [libpq-fe.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a2ba3fefd354c8f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_write`](../../docs/core_catalog/bindings/db.lm2#L23201)

  lo_write write len bytes of buf into the large object fd

  **Call shape [`lo_write`](../../docs/core_catalog/bindings/db.lm2#L23201):**

  ```lm2
  db\sql\postgresql_libpq\lo_write(input_conn input_fd input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-lobj.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-295)

  Source: [fe-lobj.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L288) · [libpq-fe.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L692)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_5ee0d41b18ff9158).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

<a id="purpose-extensions"></a>
## Custom functions and extensions

An SQLite extension registers functions, aggregates, collations or virtual tables. A callback receives call context and arguments, then reports its result through the SQLite API.

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `eTextRep`, `zName`, `nArg`, `zFunctionName`, `pApp`, `pArg`, `pClientData`, `zFuncName` | Function/collation name, argument count, encoding and user state available to SQLite callbacks. |
| `xStep`, `xFinal`, `xDestroy`, `xFunc`, `xCompare`, `xEntryPoint`, `xValue`, `xInverse` | Scalar/aggregate/window function, comparison and state-cleanup callbacks; xEntryPoint supplies an extension entry point. |
| `zFile`, `zProc`, `pzErrMsg`, `zVfsName`, `makeDflt`, `onoff` | Library/entry-point name and error-message storage, or a VFS name and default-selection flag. onoff enables the corresponding feature. |

- [`db\sql\aggregate_context`](../../docs/core_catalog/bindings/db.lm2#L26694)

  * CAPI3REF: Obtain Aggregate Function Context * METHOD: sqlite3_context * * Implementations of aggregate SQL functions use this * routine to allocate memory for storing their state. * * ^The first time the sqlite3_aggregate_context(C,N) routine is called * for a particular aggregate function, SQLite allocates * N bytes of memory, zeroes out that memory, and returns a pointer * to the new memory. ^On second and subsequent calls to * sqlite3_aggregate_context() for the same aggregate function instance, * the same buffer is returned. Sqlite3_aggregate_context() is normally * called once for each invocation of the xStep callback and then one * last time when the xFinal callback is invoked. ^(When no rows match * an aggregate query, the xStep() callback of the aggregate function * implementation is never called and xFinal() is called exactly once. * In those cases, sqlite3_aggregate_context() might be called for the * first time from within xFinal().)^ * * ^The sqlite3_aggregate_context(C,N) routine returns a NULL pointer * when first called if N is less than or equal to zero or if a memory * allocation error occurs. * * ^(The amount of space allocated by sqlite3_aggregate_context(C,N) is * determined by the N parameter on the first successful call. Changing the * value of N in any subsequent call to sqlite3_aggregate_context() within * the same aggregate function instance will not resize the memory * allocation.)^ Within the xFinal callback, it is customary to set * N=0 in calls to sqlite3_aggregate_context(C,N) so that no * pointless memory allocations occur. * * ^SQLite automatically frees the memory allocated by * sqlite3_aggregate_context() when the aggregate query concludes. * * The first parameter must be a copy of the * [sqlite3_context | SQL function context] that is the first parameter * to the xStep or xFinal callback routine that implements the aggregate * function. * * This routine must be called from the same thread in which * the aggregate SQL function is running.

  **Call shape [`sqlite3_aggregate_context`](../../docs/core_catalog/bindings/db.lm2#L26694):**

  ```lm2
  db\sql\sqlite3\aggregate_context(input_arg1 input_nBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94459)

  Source: [sqlite3.c:94454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94454) · [sqlite3.h:6260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e1cc24bef5c63f33).

  **Further reading:** [DevDocs: sqlite3_aggregate_context](https://devdocs.io/sqlite/c3ref/aggregate_context) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_aggregate_context](https://www.sqlite.org/c3ref/aggregate_context.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\aggregate_count`](../../docs/core_catalog/bindings/db.lm2#L29101)

  * CAPI3REF: Deprecated Functions * DEPRECATED * * These functions are [deprecated]. In order to maintain * backwards compatibility with older code, these functions continue * to be supported. However, new applications should avoid * the use of these functions. To encourage programmers to avoid * these functions, we will not explain what they do.

  **Call shape [`sqlite3_aggregate_count`](../../docs/core_catalog/bindings/db.lm2#L29101):**

  ```lm2
  db\sql\sqlite3\aggregate_count(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94568)

  Source: [sqlite3.c:94559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94559) · [sqlite3.h:6041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6041)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_56b29468625ce303).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29748)

  * CAPI3REF: Automatically Load Statically Linked Extensions * * ^This interface causes the xEntryPoint() function to be invoked for * each new [database connection] that is created. The idea here is that * xEntryPoint() is the entry point for a statically linked [SQLite extension] * that is to be automatically loaded into all new database connections. * * ^(Even though the function prototype shows that xEntryPoint() takes * no arguments and returns void, SQLite invokes xEntryPoint() with three * arguments and expects an integer result as if the signature of the * entry point were as follows: * * * int xEntryPoint( * sqlite3 *db, * char **pzErrMsg, * const struct sqlite3_api_routines *pThunk * ); * )^ * * If the xEntryPoint routine encounters an error, it should make *pzErrMsg * point to an appropriate error message (obtained from [sqlite3_mprintf()]) * and return an appropriate [error code]. ^SQLite ensures that *pzErrMsg * is NULL before calling the xEntryPoint(). ^SQLite will invoke * [sqlite3_free()] on *pzErrMsg after xEntryPoint() returns. ^If any * xEntryPoint() returns an error, the [sqlite3_open()], [sqlite3_open16()], * or [sqlite3_open_v2()] call that provoked the xEntryPoint() will fail. * * ^Calling sqlite3_auto_extension(X) with an entry point X that is already * on the list of automatic extensions is a harmless no-op. ^No entry point * will be called more than once for each database connection that is opened. * * See also: [sqlite3_reset_auto_extension()] * and [sqlite3_cancel_auto_extension()]

  **Call shape [`sqlite3_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29748):**

  ```lm2
  db\sql\sqlite3\auto_extension(input_xEntryPoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:144512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-144512)

  Source: [sqlite3.c:144508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144508) · [sqlite3.h:7657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7657)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c30f9febd05f0729).

  **Further reading:** [DevDocs: sqlite3_auto_extension](https://devdocs.io/sqlite/c3ref/auto_extension) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_auto_extension](https://www.sqlite.org/c3ref/auto_extension.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\cancel_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29882)

  * CAPI3REF: Cancel Automatic Extension Loading * * ^The [sqlite3_cancel_auto_extension(X)] interface unregisters the * initialization routine X that was registered using a prior call to * [sqlite3_auto_extension(X)]. ^The [sqlite3_cancel_auto_extension(X)] * routine returns 1 if initialization routine X was successfully * unregistered and it returns 0 if X was not on the list of initialization * routines.

  **Call shape [`sqlite3_cancel_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29882):**

  ```lm2
  db\sql\sqlite3\cancel_auto_extension(input_xEntryPoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:144562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-144562)

  Source: [sqlite3.c:144553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144553) · [sqlite3.h:7695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7fdfdaa979aac69c).

  **Further reading:** [DevDocs: sqlite3_cancel_auto_extension](https://devdocs.io/sqlite/c3ref/cancel_auto_extension) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_cancel_auto_extension](https://www.sqlite.org/c3ref/cancel_auto_extension.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\collation_needed`](../../docs/core_catalog/bindings/db.lm2#L27254)

  * CAPI3REF: Collation Needed Callbacks * METHOD: sqlite3 * * ^To avoid having to register all collation sequences before a database * can be used, a single callback function may be registered with the * [database connection] to be invoked whenever an undefined collation * sequence is required. * * ^If the function is registered using the sqlite3_collation_needed() API, * then it is passed the names of undefined collation sequences as strings * encoded in UTF-8. ^If sqlite3_collation_needed16() is used, * the names are passed as UTF-16 in machine native byte order. * ^A call to either function replaces the existing collation-needed callback. * * ^(When the callback is invoked, the first argument passed is a copy * of the second argument to sqlite3_collation_needed() or * sqlite3_collation_needed16(). The second argument is the database * connection. The third argument is one of [SQLITE_UTF8], [SQLITE_UTF16BE], * or [SQLITE_UTF16LE], indicating the most desirable form of the collation * sequence function required. The fourth parameter is the name of the * required collation sequence.)^ * * The callback function should register the desired collation using * [sqlite3_create_collation()], [sqlite3_create_collation16()], or * [sqlite3_create_collation_v2()].

  **Call shape [`sqlite3_collation_needed`](../../docs/core_catalog/bindings/db.lm2#L27254):**

  ```lm2
  db\sql\sqlite3\collation_needed(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192231)

  Source: [sqlite3.c:192227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192227) · [sqlite3.h:6792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6792)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_9424d673e14467f2).

  **Further reading:** [DevDocs: sqlite3_collation_needed](https://devdocs.io/sqlite/c3ref/collation_needed) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_collation_needed](https://www.sqlite.org/c3ref/collation_needed.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\collation_needed16`](../../docs/core_catalog/bindings/db.lm2#L27235)

  * Register a collation sequence factory callback with the database handle * db. Replace any previously installed collation sequence factory.

  **Call shape [`sqlite3_collation_needed16`](../../docs/core_catalog/bindings/db.lm2#L27235):**

  ```lm2
  db\sql\sqlite3\collation_needed16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192252)

  Source: [sqlite3.c:192248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192248) · [sqlite3.h:6824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6824)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d044925e89887ca6).

  **Further reading:** [DevDocs: sqlite3_collation_needed16](https://devdocs.io/sqlite/c3ref/collation_needed) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_collation_needed16](https://www.sqlite.org/c3ref/collation_needed.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation`](../../docs/core_catalog/bindings/db.lm2#L26048)

  * CAPI3REF: Define New Collating Sequences * METHOD: sqlite3 * * ^These functions add, remove, or modify a [collation] associated * with the [database connection] specified as the first argument. * * ^The name of the collation is a UTF-8 string * for sqlite3_create_collation() and sqlite3_create_collation_v2() * and a UTF-16 string in native byte order for sqlite3_create_collation16(). * ^Collation names that compare equal according to [sqlite3_strnicmp()] are * considered to be the same name. * * ^(The third argument (eTextRep) must be one of the constants: * <ul> * <li> [SQLITE_UTF8], * <li> [SQLITE_UTF16LE], * <li> [SQLITE_UTF16BE], * <li> [SQLITE_UTF16], or * <li> [SQLITE_UTF16_ALIGNED]. * </ul>)^ * ^The eTextRep argument determines the encoding of strings passed * to the collating function callback, xCompare. * ^The [SQLITE_UTF16] and [SQLITE_UTF16_ALIGNED] values for eTextRep * force strings to be UTF16 with native byte order. * ^The [SQLITE_UTF16_ALIGNED] value for eTextRep forces strings to begin * on an even byte address. * * ^The fourth argument, pArg, is an application data pointer that is passed * through as the first argument to the collating function callback. * * ^The fifth argument, xCompare, is a pointer to the collating function. * ^Multiple collating functions can be registered using the same name but * with different eTextRep parameters and SQLite will use whichever * function requires the least amount of data transformation. * ^If the xCompare argument is NULL then the collating function is * deleted. ^When all collating functions having the same name are deleted, * that collation is no longer usable. * * ^The collating function callback is invoked with a copy of the pArg * application data pointer and with two strings in the encoding specified * by the eTextRep argument. The two integer parameters to the collating * function callback are the length of the two strings, in bytes. The collating * function must return an integer that is negative, zero, or positive * if the first string is less than, equal to, or greater than the second, * respectively. A collating function must always return the same answer * given the same inputs. If two or more collating functions are registered * to the same collation name (using different eTextRep values) then all * must give an equivalent answer when invoked with equivalent strings. * The collating function must obey the following properties for all * strings A, B, and C: * * <ol> * <li> If A==B then B==A. * <li> If A==B and B==C then A==C. * <li> If A<B THEN B>A. * <li> If A<B and B<C then A<C. * </ol> * * If a collating function fails any of the above constraints and that * collating function is registered and used, then the behavior of SQLite * is undefined. * * ^The sqlite3_create_collation_v2() works like sqlite3_create_collation() * with the addition that the xDestroy callback is invoked on pArg when * the collating function is deleted. * ^Collating functions are deleted when they are overridden by later * calls to the collation creation functions or when the * [database connection] is closed using [sqlite3_close()]. * * ^The xDestroy callback is <u>not</u> called if the * sqlite3_create_collation_v2() function fails. Applications that invoke * sqlite3_create_collation_v2() with a non-NULL xDestroy argument should * check the return code and dispose of the application data pointer * themselves rather than expecting SQLite to deal with it for them. * This is different from every other SQLite interface. The inconsistency * is unfortunate but cannot be changed without breaking backwards * compatibility. * * See also: [sqlite3_collation_needed()] and [sqlite3_collation_needed16()].

  **Call shape [`sqlite3_create_collation`](../../docs/core_catalog/bindings/db.lm2#L26048):**

  ```lm2
  db\sql\sqlite3\create_collation(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192163)

  Source: [sqlite3.c:192160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192160) · [sqlite3.h:6688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6688)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f6c428424784cdee).

  **Further reading:** [DevDocs: sqlite3_create_collation](https://devdocs.io/sqlite/c3ref/create_collation) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_collation](https://www.sqlite.org/c3ref/create_collation.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation16`](../../docs/core_catalog/bindings/db.lm2#L26438)

  * Register a new collation sequence with the database handle db.

  **Call shape [`sqlite3_create_collation16`](../../docs/core_catalog/bindings/db.lm2#L26438):**

  ```lm2
  db\sql\sqlite3\create_collation16(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192201)

  Source: [sqlite3.c:192198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192198) · [sqlite3.h:6784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6784)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3a8d729435fd0530).

  **Further reading:** [DevDocs: sqlite3_create_collation16](https://devdocs.io/sqlite/c3ref/create_collation) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_collation16](https://www.sqlite.org/c3ref/create_collation.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation_v2`](../../docs/core_catalog/bindings/db.lm2#L26025)

  * Register a new collation sequence with the database handle db.

  **Call shape [`sqlite3_create_collation_v2`](../../docs/core_catalog/bindings/db.lm2#L26025):**

  ```lm2
  db\sql\sqlite3\create_collation_v2(input_arg1 input_zName input_eTextRep input_pArg input_xCompare input_xDestroy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192176)

  Source: [sqlite3.c:192173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192173) · [sqlite3.h:6776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6776)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5682692c21a93532).

  **Further reading:** [DevDocs: sqlite3_create_collation_v2](https://devdocs.io/sqlite/c3ref/create_collation) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_collation_v2](https://www.sqlite.org/c3ref/create_collation.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function`](../../docs/core_catalog/bindings/db.lm2#L25953)

  * CAPI3REF: Create Or Redefine SQL Functions * KEYWORDS: {function creation routines} * METHOD: sqlite3 * * ^These functions (collectively known as "function creation routines") * are used to add SQL functions or aggregates or to redefine the behavior * of existing SQL functions or aggregates. The only differences between * the three "sqlite3_create_function*" routines are the text encoding * expected for the second parameter (the name of the function being * created) and the presence or absence of a destructor callback for * the application data pointer. Function sqlite3_create_window_function() * is similar, but allows the user to supply the extra callback functions * needed by [aggregate window functions]. * * ^The first parameter is the [database connection] to which the SQL * function is to be added. ^If an application uses more than one database * connection then application-defined SQL functions must be added * to each database connection separately. * * ^The second parameter is the name of the SQL function to be created or * redefined. ^The length of the name is limited to 255 bytes in a UTF-8 * representation, exclusive of the zero-terminator. ^Note that the name * length limit is in UTF-8 bytes, not characters nor UTF-16 bytes. * ^Any attempt to create a function with a longer name * will result in [SQLITE_MISUSE] being returned. * * ^The third parameter (nArg) * is the number of arguments that the SQL function or * aggregate takes. ^If this parameter is -1, then the SQL function or * aggregate may take any number of arguments between 0 and the limit * set by [sqlite3_limit]([SQLITE_LIMIT_FUNCTION_ARG]). If the third * parameter is less than -1 or greater than 127 then the behavior is * undefined. * * ^The fourth parameter, eTextRep, specifies what * [SQLITE_UTF8 | text encoding] this SQL function prefers for * its parameters. The application should set this parameter to * [SQLITE_UTF16LE] if the function implementation invokes * [sqlite3_value_text16le()] on an input, or [SQLITE_UTF16BE] if the * implementation invokes [sqlite3_value_text16be()] on an input, or * [SQLITE_UTF16] if [sqlite3_value_text16()] is used, or [SQLITE_UTF8] * otherwise. ^The same SQL function may be registered multiple times using * different preferred text encodings, with different implementations for * each encoding. * ^When multiple implementations of the same function are available, SQLite * will pick the one that involves the least amount of data conversion. * * ^The fourth parameter may optionally be ORed with [SQLITE_DETERMINISTIC] * to signal that the function will always return the same result given * the same inputs within a single SQL statement. Most SQL functions are * deterministic. The built-in [random()] SQL function is an example of a * function that is not deterministic. The SQLite query planner is able to * perform additional optimizations on deterministic functions, so use * of the [SQLITE_DETERMINISTIC] flag is recommended where possible. * * ^The fourth parameter may also optionally include the [SQLITE_DIRECTONLY] * flag, which if present prevents the function from being invoked from * within VIEWs, TRIGGERs, CHECK constraints, generated column expressions, * index expressions, or the WHERE clause of partial indexes. * * For best security, the [SQLITE_DIRECTONLY] flag is recommended for * all application-defined SQL functions that do not need to be * used inside of triggers, views, CHECK constraints, or other elements of * the database schema. This flag is especially recommended for SQL * functions that have side effects or reveal internal application state. * Without this flag, an attacker might be able to modify the schema of * a database file to include invocations of the function with parameters * chosen by the attacker, which the application will then execute when * the database file is opened and read. * * ^(The fifth parameter is an arbitrary pointer. The implementation of the * function can gain access to this pointer using [sqlite3_user_data()].)^ * * ^The sixth, seventh and eighth parameters passed to the three * "sqlite3_create_function*" functions, xFunc, xStep and xFinal, are * pointers to C-language functions that implement the SQL function or * aggregate. ^A scalar SQL function requires an implementation of the xFunc * callback only; NULL pointers must be passed as the xStep and xFinal * parameters. ^An aggregate SQL function requires an implementation of xStep * and xFinal and NULL pointer must be passed for xFunc. ^To delete an existing * SQL function or aggregate, pass NULL pointers for all three function * callbacks. * * ^The sixth, seventh, eighth and ninth parameters (xStep, xFinal, xValue * and xInverse) passed to sqlite3_create_window_function are pointers to * C-language callbacks that implement the new function. xStep and xFinal * must both be non-NULL. xValue and xInverse may either both be NULL, in * which case a regular aggregate function is created, or must both be * non-NULL, in which case the new function may be used as either an aggregate * or aggregate window function. More details regarding the implementation * of aggregate window functions are * [user-defined window functions|available here]. * * ^(If the final parameter to sqlite3_create_function_v2() or * sqlite3_create_window_function() is not NULL, then it is the destructor for * the application data pointer. The destructor is invoked when the function * is deleted, either by being overloaded or when the database connection * closes.)^ ^The destructor is also invoked if the call to * sqlite3_create_function_v2() fails. ^When the destructor callback is * invoked, it is passed a single argument which is a copy of the application * data pointer which was the fifth parameter to sqlite3_create_function_v2(). * * ^It is permitted to register multiple implementations of the same * functions with the same name but with either differing numbers of * arguments or differing preferred text encodings. ^SQLite will use * the implementation that most closely matches the way in which the * SQL function is used. ^A function implementation with a non-negative * nArg parameter is a better match than a function implementation with * a negative nArg. ^A function where the preferred text encoding * matches the database encoding is a better * match than a function where the encoding is different. * ^A function where the encoding difference is between UTF16le and UTF16be * is a closer match than a function where the encoding difference is * between UTF8 and UTF16. * * ^Built-in functions may be overloaded by new application-defined functions. * * ^An application-defined function is permitted to call other * SQLite interfaces. However, such calls must not * close the database connection nor finalize or reset the prepared * statement in which the function is running.

  **Call shape [`sqlite3_create_function`](../../docs/core_catalog/bindings/db.lm2#L25953):**

  ```lm2
  db\sql\sqlite3\create_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190503)

  Source: [sqlite3.c:190500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190500) · [sqlite3.h:5708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5708)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d132d1088f54f0e9).

  **Further reading:** [DevDocs: sqlite3_create_function](https://devdocs.io/sqlite/c3ref/create_function) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_function](https://www.sqlite.org/c3ref/create_function.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function16`](../../docs/core_catalog/bindings/db.lm2#L26418)

  **Call shape [`sqlite3_create_function16`](../../docs/core_catalog/bindings/db.lm2#L26418):**

  ```lm2
  db\sql\sqlite3\create_function16(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190547)

  Source: [sqlite3.h:5841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5841) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_cb1c3cb3c8181415).

  **Further reading:** [DevDocs: sqlite3_create_function16](https://devdocs.io/sqlite/c3ref/create_function) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_function16](https://www.sqlite.org/c3ref/create_function.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function_v2`](../../docs/core_catalog/bindings/db.lm2#L25924)

  **Call shape [`sqlite3_create_function_v2`](../../docs/core_catalog/bindings/db.lm2#L25924):**

  ```lm2
  db\sql\sqlite3\create_function_v2(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal input_xDestroy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190516)

  Source: [sqlite3.h:5851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5851) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a454d992d93140a2).

  **Further reading:** [DevDocs: sqlite3_create_function_v2](https://devdocs.io/sqlite/c3ref/create_function) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_function_v2](https://www.sqlite.org/c3ref/create_function.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_module`](../../docs/core_catalog/bindings/db.lm2#L26172)

  * CAPI3REF: Register A Virtual Table Implementation * METHOD: sqlite3 * * ^These routines are used to register a new [virtual table module] name. * ^Module names must be registered before * creating a new [virtual table] using the module and before using a * preexisting [virtual table] for the module. * * ^The module name is registered on the [database connection] specified * by the first parameter. ^The name of the module is given by the * second parameter. ^The third parameter is a pointer to * the implementation of the [virtual table module]. ^The fourth * parameter is an arbitrary client data pointer that is passed through * into the [xCreate] and [xConnect] methods of the virtual table module * when a new virtual table is being created or reinitialized. * * ^The sqlite3_create_module_v2() interface has a fifth parameter which * is a pointer to a destructor for the pClientData. ^SQLite will * invoke the destructor function (if it is not NULL) when SQLite * no longer needs the pClientData pointer. ^The destructor will also * be invoked if the call to sqlite3_create_module_v2() fails. * ^The sqlite3_create_module() * interface is equivalent to sqlite3_create_module_v2() with a NULL * destructor. * * ^If the third parameter (the pointer to the sqlite3_module object) is * NULL then no new module is created and any existing modules with the * same name are dropped. * * See also: [sqlite3_drop_modules()]

  **Call shape [`sqlite3_create_module`](../../docs/core_catalog/bindings/db.lm2#L26172):**

  ```lm2
  db\sql\sqlite3\create_module(input_db input_zName input_p input_pClientData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:162712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-162712)

  Source: [sqlite3.h:7984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7984) · [sqlite3.h:8016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8016)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_33f58545b6168db9).

  **Further reading:** [DevDocs: sqlite3_create_module](https://devdocs.io/sqlite/c3ref/create_module) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_module](https://www.sqlite.org/c3ref/create_module.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_module_v2`](../../docs/core_catalog/bindings/db.lm2#L26190)

  **Call shape [`sqlite3_create_module_v2`](../../docs/core_catalog/bindings/db.lm2#L26190):**

  ```lm2
  db\sql\sqlite3\create_module_v2(input_db input_zName input_p input_pClientData input_xDestroy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:162727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-162727)

  Source: [sqlite3.h:8022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8022) · [sqlite3.c:8344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8344)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_9eb114e65b7ef038).

  **Further reading:** [DevDocs: sqlite3_create_module_v2](https://devdocs.io/sqlite/c3ref/create_module) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_module_v2](https://www.sqlite.org/c3ref/create_module.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_window_function`](../../docs/core_catalog/bindings/db.lm2#L25982)

  **Call shape [`sqlite3_create_window_function`](../../docs/core_catalog/bindings/db.lm2#L25982):**

  ```lm2
  db\sql\sqlite3\create_window_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xStep input_xFinal input_xValue input_xInverse input_xDestroy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190530)

  Source: [sqlite3.h:5862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5862) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4b7674e6e82f4ae7).

  **Further reading:** [DevDocs: sqlite3_create_window_function](https://devdocs.io/sqlite/c3ref/create_function) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_window_function](https://www.sqlite.org/c3ref/create_function.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\declare_vtab`](../../docs/core_catalog/bindings/db.lm2#L25727)

  * CAPI3REF: Declare The Schema Of A Virtual Table * * ^The [xCreate] and [xConnect] methods of a * [virtual table module] call this interface * to declare the format (the names and datatypes of the columns) of * the virtual tables they implement.

  **Call shape [`sqlite3_declare_vtab`](../../docs/core_catalog/bindings/db.lm2#L25727):**

  ```lm2
  db\sql\sqlite3\declare_vtab(input_arg1 input_zSQL)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:163419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-163419)

  Source: [sqlite3.c:163414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L163414) · [sqlite3.h:8094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8094)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_9bec26b758685e98).

  **Further reading:** [DevDocs: sqlite3_declare_vtab](https://devdocs.io/sqlite/c3ref/declare_vtab) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_declare_vtab](https://www.sqlite.org/c3ref/declare_vtab.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\drop_modules`](../../docs/core_catalog/bindings/db.lm2#L26137)

  * CAPI3REF: Remove Unnecessary Virtual Table Implementations * METHOD: sqlite3 * * ^The sqlite3_drop_modules(D,L) interface removes all virtual * table modules from database connection D except those named on list L. * The L parameter must be either NULL or a pointer to an array of pointers * to strings where the array is terminated by a single NULL pointer. * ^If the L parameter is NULL, then all virtual table modules are removed. * * See also: [sqlite3_create_module()]

  **Call shape [`sqlite3_drop_modules`](../../docs/core_catalog/bindings/db.lm2#L26137):**

  ```lm2
  db\sql\sqlite3\drop_modules(input_db input_azKeep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:162744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-162744)

  Source: [sqlite3.c:162740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L162740) · [sqlite3.h:8030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8030)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_72642a09848bf6db).

  **Further reading:** [DevDocs: sqlite3_drop_modules](https://devdocs.io/sqlite/c3ref/drop_modules) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_drop_modules](https://www.sqlite.org/c3ref/drop_modules.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\enable_load_extension`](../../docs/core_catalog/bindings/db.lm2#L26941)

  * CAPI3REF: Enable Or Disable Extension Loading * METHOD: sqlite3 * * ^So as not to open security holes in older applications that are * unprepared to deal with [extension loading], and as a means of disabling * [extension loading] while evaluating user-entered SQL, the following API * is provided to turn the [sqlite3_load_extension()] mechanism on and off. * * ^Extension loading is off by default. * ^Call the sqlite3_enable_load_extension() routine with onoff==1 * to turn extension loading on and call it with onoff==0 to turn * it back off again. * * ^This interface enables or disables both the C-API * [sqlite3_load_extension()] and the SQL function [load_extension()]. * ^(Use [sqlite3_db_config](db,[SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION],..) * to enable or disable only the C-API.)^ * * Security warning: It is recommended that extension loading * be enabled using the [SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION] method * rather than this interface, so the [load_extension()] SQL function * remains disabled. This will prevent SQL injections from giving attackers * access to extension loading capabilities.

  **Call shape [`sqlite3_enable_load_extension`](../../docs/core_catalog/bindings/db.lm2#L26941):**

  ```lm2
  db\sql\sqlite3\enable_load_extension(input_db input_onoff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:144463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-144463)

  Source: [sqlite3.c:144459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144459) · [sqlite3.h:7630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7630)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_765210a3574f3ad4).

  **Further reading:** [DevDocs: sqlite3_enable_load_extension](https://devdocs.io/sqlite/c3ref/enable_load_extension) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_enable_load_extension](https://www.sqlite.org/c3ref/enable_load_extension.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\load_extension`](../../docs/core_catalog/bindings/db.lm2#L25878)

  * CAPI3REF: Load An Extension * METHOD: sqlite3 * * ^This interface loads an SQLite extension library from the named file. * * ^The sqlite3_load_extension() interface attempts to load an * [SQLite extension] library contained in the file zFile. If * the file cannot be loaded directly, attempts are made to load * with various operating-system specific filename extensions added. * So for example, if "samplelib" cannot be loaded, then names like * "samplelib.so" or "samplelib.dylib" or "samplelib.dll" might * be tried also. * * ^The entry point is zProc. * ^(zProc may be 0, in which case SQLite will try to come up with an * entry point name on its own. It first tries "sqlite3_extension_init". * If that does not work, it tries names of the form "sqlite3_X_init" * where X consists of the lower-case equivalent of all ASCII alphabetic * characters or all ASCII alphanumeric characters in the filename from * the last "/" to the first following "." and omitting any initial "lib".)^ * ^The sqlite3_load_extension() interface returns * [SQLITE_OK] on success and [SQLITE_ERROR] if something goes wrong. * ^If an error occurs and pzErrMsg is not 0, then the * [sqlite3_load_extension()] interface shall attempt to * fill *pzErrMsg with error message text stored in memory * obtained from [sqlite3_malloc()]. The calling function * should free this memory by calling [sqlite3_free()]. * * ^Extension loading must be enabled using * [sqlite3_enable_load_extension()] or * [sqlite3_db_config](db,[SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION],1,NULL) * prior to calling this API, * otherwise an error will be returned. * * Security warning: It is recommended that the * [SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION] method be used to enable only this * interface. The use of the [sqlite3_enable_load_extension()] interface * should be avoided. This will keep the SQL function [load_extension()] * disabled and prevent SQL injections from giving attackers * access to extension loading capabilities. * * See also the [load_extension() SQL function].

  **Call shape [`sqlite3_load_extension`](../../docs/core_catalog/bindings/db.lm2#L25878):**

  ```lm2
  db\sql\sqlite3\load_extension(input_db input_zFile input_zProc input_pzErrMsg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:144432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-144432)

  Source: [sqlite3.h:7579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7579) · [sqlite3.h:7623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_1b542938561bb8be).

  **Further reading:** [DevDocs: sqlite3_load_extension](https://devdocs.io/sqlite/c3ref/load_extension) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_load_extension](https://www.sqlite.org/c3ref/load_extension.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\overload_function`](../../docs/core_catalog/bindings/db.lm2#L25897)

  * CAPI3REF: Overload A Function For A Virtual Table * METHOD: sqlite3 * * ^(Virtual tables can provide alternative implementations of functions * using the [xFindFunction] method of the [virtual table module]. * But global versions of those functions * must exist in order to be overloaded.)^ * * ^(This API makes sure a global version of a function with a particular * name and number of parameters exists. If no such function exists * before this API is called, a new function is created.)^ ^The implementation * of the new function always causes an exception to be thrown. So * the new function is not good for anything by itself. Its only * purpose is to be a placeholder function that can be overloaded * by a [virtual table].

  **Call shape [`sqlite3_overload_function`](../../docs/core_catalog/bindings/db.lm2#L25897):**

  ```lm2
  db\sql\sqlite3\overload_function(input_arg1 input_zFuncName input_nArg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190609)

  Source: [sqlite3.c:190597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190597) · [sqlite3.h:8104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_cc94764d6cfe1520).

  **Further reading:** [DevDocs: sqlite3_overload_function](https://devdocs.io/sqlite/c3ref/overload_function) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_overload_function](https://www.sqlite.org/c3ref/overload_function.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\reset_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L28693)

  * CAPI3REF: Reset Automatic Extension Loading * * ^This interface disables all automatic extensions previously * registered using [sqlite3_auto_extension()].

  **Call shape [`sqlite3_reset_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L28693):**

  ```lm2
  db\sql\sqlite3\reset_auto_extension()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:144590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-144590)

  Source: [sqlite3.c:144587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144587) · [sqlite3.h:7707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7707)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ecd28999897e73ab).

  **Further reading:** [DevDocs: sqlite3_reset_auto_extension](https://devdocs.io/sqlite/c3ref/reset_auto_extension) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_reset_auto_extension](https://www.sqlite.org/c3ref/reset_auto_extension.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_find`](../../docs/core_catalog/bindings/db.lm2#L24789)

  * CAPI3REF: Virtual File System Objects * * A virtual filesystem (VFS) is an [sqlite3_vfs] object * that SQLite uses to interact * with the underlying operating system. Most SQLite builds come with a * single default VFS that is appropriate for the host computer. * New VFSes can be registered and existing VFSes can be unregistered. * The following interfaces are provided. * * ^The sqlite3_vfs_find() interface returns a pointer to a VFS given its name. * ^Names are case sensitive. * ^Names are zero-terminated UTF-8 strings. * ^If there is no match, a NULL pointer is returned. * ^If zVfsName is NULL then the default VFS is returned. * * ^New VFSes are registered with sqlite3_vfs_register(). * ^Each new VFS becomes the default VFS if the makeDflt flag is set. * ^The same VFS can be registered multiple times without injury. * ^To make an existing VFS into the default VFS, register it again * with the makeDflt flag set. If two different VFSes with the * same name are registered, the behavior is undefined. If a * VFS is registered with a name that is NULL or an empty string, * then the behavior is undefined. * * ^Unregister a VFS with the sqlite3_vfs_unregister() interface. * ^(If the default VFS is unregistered, another VFS is chosen as * the default. The choice for the new VFS is arbitrary.)^

  **Call shape [`sqlite3_vfs_find`](../../docs/core_catalog/bindings/db.lm2#L24789):**

  ```lm2
  db\sql\sqlite3\vfs_find(input_zVfsName)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:28027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-28027)

  Source: [sqlite3.c:28023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28023) · [sqlite3.h:8365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c39c0f5f2346922f).

  **Further reading:** [DevDocs: sqlite3_vfs_find](https://devdocs.io/sqlite/c3ref/vfs_find) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vfs_find](https://www.sqlite.org/c3ref/vfs_find.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_register`](../../docs/core_catalog/bindings/db.lm2#L28443)

  * Register a VFS with the system. It is harmless to register the same * VFS multiple times. The new VFS becomes the default if makeDflt is * true.

  **Call shape [`sqlite3_vfs_register`](../../docs/core_catalog/bindings/db.lm2#L28443):**

  ```lm2
  db\sql\sqlite3\vfs_register(input_arg1 input_makeDflt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:28073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-28073)

  Source: [sqlite3.c:28068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28068) · [sqlite3.h:8395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_cac70e656999c107).

  **Further reading:** [DevDocs: sqlite3_vfs_register](https://devdocs.io/sqlite/c3ref/vfs_find) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vfs_register](https://www.sqlite.org/c3ref/vfs_find.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_unregister`](../../docs/core_catalog/bindings/db.lm2#L29714)

  * Unregister a VFS so that it is no longer accessible.

  **Call shape [`sqlite3_vfs_unregister`](../../docs/core_catalog/bindings/db.lm2#L29714):**

  ```lm2
  db\sql\sqlite3\vfs_unregister(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:28101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-28101)

  Source: [sqlite3.c:28098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28098) · [sqlite3.h:8396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8396)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8d4407d8b68419b8).

  **Further reading:** [DevDocs: sqlite3_vfs_unregister](https://devdocs.io/sqlite/c3ref/vfs_find) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vfs_unregister](https://www.sqlite.org/c3ref/vfs_find.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_collation`](../../docs/core_catalog/bindings/db.lm2#L26827)

  * CAPI3REF: Determine The Collation For a Virtual Table Constraint * METHOD: sqlite3_index_info * * This function may only be called from within a call to the [xBestIndex] * method of a [virtual table]. This function returns a pointer to a string * that is the name of the appropriate collation sequence to use for text * comparisons on the constraint identified by its arguments. * * The first argument must be the pointer to the [sqlite3_index_info] object * that is the first parameter to the xBestIndex() method. The second argument * must be an index into the aConstraint[] array belonging to the * sqlite3_index_info structure passed to xBestIndex. * * Important: * The first parameter must be the same pointer that is passed into the * xBestMethod() method. The first parameter may not be a pointer to a * different [sqlite3_index_info] object, even an exact copy. * * The return value is computed as follows: * * <ol> * <li> If the constraint comes from a WHERE clause expression that contains * a [COLLATE operator], then the name of the collation specified by * that COLLATE operator is returned. * <li> If there is no COLLATE operator, but the column that is the subject * of the constraint specifies an alternative collating sequence via * a [COLLATE clause] on the column definition within the CREATE TABLE * statement that was passed into [sqlite3_declare_vtab()], then the * name of that alternative collating sequence is returned. * <li> Otherwise, "BINARY" is returned. * </ol>

  **Call shape [`sqlite3_vtab_collation`](../../docs/core_catalog/bindings/db.lm2#L26827):**

  ```lm2
  db\sql\sqlite3\vtab_collation(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:174263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-174263)

  Source: [sqlite3.c:174248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174248) · [sqlite3.h:10405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_435f75d82979ea37).

  **Further reading:** [DevDocs: sqlite3_vtab_collation](https://devdocs.io/sqlite/c3ref/vtab_collation) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_collation](https://www.sqlite.org/c3ref/vtab_collation.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8004521cee66e694)

  * CAPI3REF: Virtual Table Interface Configuration * * This function may be called by either the [xConnect] or [xCreate] method * of a [virtual table] implementation to configure * various facets of the virtual table interface. * * If this interface is invoked outside the context of an xConnect or * xCreate virtual table method then the behavior is undefined. * * In the call sqlite3_vtab_config(D,C,...) the D parameter is the * [database connection] in which the virtual table is being created and * which is passed in as the first argument to the [xConnect] or [xCreate] * method that is invoking sqlite3_vtab_config(). The C parameter is one * of the [virtual table configuration options]. The presence and meaning * of parameters after C depend on which [virtual table configuration option] * is used.

  **Call form `sqlite3_vtab_config`:** variadic arguments require a finite typed specialization

  **C implementation:** [sqlite3.c:163954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-163954)

  Source: [sqlite3.h:10271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10271) · [sqlite3.h:10289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8004521cee66e694).

  **Further reading:** [DevDocs: sqlite3_vtab_config](https://devdocs.io/sqlite/c3ref/vtab_config) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_config](https://www.sqlite.org/c3ref/vtab_config.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_distinct`](../../docs/core_catalog/bindings/db.lm2#L29174)

  * CAPI3REF: Determine if a virtual table query is DISTINCT * METHOD: sqlite3_index_info * * This API may only be used from within an [xBestIndex|xBestIndex method] * of a [virtual table] implementation. The result of calling this * interface from outside of xBestIndex() is undefined and probably harmful. * * ^The sqlite3_vtab_distinct() interface returns an integer between 0 and * 3. The integer returned by sqlite3_vtab_distinct() * gives the virtual table additional information about how the query * planner wants the output to be ordered. As long as the virtual table * can meet the ordering requirements of the query planner, it may set * the "orderByConsumed" flag. * * <ol><li value="0"> * ^If the sqlite3_vtab_distinct() interface returns 0, that means * that the query planner needs the virtual table to return all rows in the * sort order defined by the "nOrderBy" and "aOrderBy" fields of the * [sqlite3_index_info] object. This is the default expectation. If the * virtual table outputs all rows in sorted order, then it is always safe for * the xBestIndex method to set the "orderByConsumed" flag, regardless of * the return value from sqlite3_vtab_distinct(). * <li value="1"> * ^(If the sqlite3_vtab_distinct() interface returns 1, that means * that the query planner does not need the rows to be returned in sorted order * as long as all rows with the same values in all columns identified by the * "aOrderBy" field are adjacent.)^ This mode is used when the query planner * is doing a GROUP BY. * <li value="2"> * ^(If the sqlite3_vtab_distinct() interface returns 2, that means * that the query planner does not need the rows returned in any particular * order, as long as rows with the same values in all columns identified * by "aOrderBy" are adjacent.)^ ^(Furthermore, when two or more rows * contain the same values for all columns identified by "colUsed", all but * one such row may optionally be omitted from the result.)^ * The virtual table is not required to omit rows that are duplicates * over the "colUsed" columns, but if the virtual table can do that without * too much extra effort, it could potentially help the query to run faster. * This mode is used for a DISTINCT query. * <li value="3"> * ^(If the sqlite3_vtab_distinct() interface returns 3, that means the * virtual table must return rows in the order defined by "aOrderBy" as * if the sqlite3_vtab_distinct() interface had returned 0. However if * two or more rows in the result have the same values for all columns * identified by "colUsed", then all but one such row may optionally be * omitted.)^ Like when the return value is 2, the virtual table * is not required to omit rows that are duplicates over the "colUsed" * columns, but if the virtual table can do that without * too much extra effort, it could potentially help the query to run faster. * This mode is used for queries * that have both DISTINCT and ORDER BY clauses. * </ol> * * The following table summarizes the conditions under which the * virtual table is allowed to set the "orderByConsumed" flag based on * the value returned by sqlite3_vtab_distinct(). This table is a * restatement of the previous four paragraphs: * * <table border=1 cellspacing=0 cellpadding=10 width="90%"> * <tr> * <td valign="top">sqlite3_vtab_distinct() return value * <td valign="top">Rows are returned in aOrderBy order * <td valign="top">Rows with the same value in all aOrderBy columns are * adjacent * <td valign="top">Duplicates over all colUsed columns may be omitted * <tr><td>0<td>yes<td>yes<td>no * <tr><td>1<td>no<td>yes<td>no * <tr><td>2<td>no<td>yes<td>yes * <tr><td>3<td>yes<td>yes<td>yes * </table> * * ^For the purposes of comparing virtual table output values to see if the * values are the same value for sorting purposes, two NULL values are * considered to be the same. In other words, the comparison operator is "IS" * (or "IS NOT DISTINCT FROM") and not "==". * * If a virtual table implementation is unable to meet the requirements * specified above, then it must not set the "orderByConsumed" flag in the * [sqlite3_index_info] object or an incorrect answer may result. * * ^A virtual table implementation is always free to return rows in any order * it wants, as long as the "orderByConsumed" flag is not set. ^When the * "orderByConsumed" flag is unset, the query planner will add extra * [bytecode] to ensure that the final results returned by the SQL query are * ordered correctly. The use of the "orderByConsumed" flag and the * sqlite3_vtab_distinct() interface is merely an optimization. ^Careful * use of the sqlite3_vtab_distinct() interface and the "orderByConsumed" * flag might help queries against a virtual table to run faster. Being * overly aggressive and setting the "orderByConsumed" flag when it is not * valid to do so, on the other hand, might cause SQLite to return incorrect * results.

  **Call shape [`sqlite3_vtab_distinct`](../../docs/core_catalog/bindings/db.lm2#L29174):**

  ```lm2
  db\sql\sqlite3\vtab_distinct(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:174338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-174338)

  Source: [sqlite3.c:174335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174335) · [sqlite3.h:10440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10440)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_71b5daf6e387da22).

  **Further reading:** [DevDocs: sqlite3_vtab_distinct](https://devdocs.io/sqlite/c3ref/vtab_distinct) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_distinct](https://www.sqlite.org/c3ref/vtab_distinct.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in`](../../docs/core_catalog/bindings/db.lm2#L26845)

  * CAPI3REF: Identify and handle IN constraints in xBestIndex * * This interface may only be used from within an * [xBestIndex|xBestIndex() method] of a [virtual table] implementation. * The result of invoking this interface from any other context is * undefined and probably harmful. * * ^(A constraint on a virtual table of the form * "[IN operator|column IN (...)]" is * communicated to the xBestIndex method as a * [SQLITE_INDEX_CONSTRAINT_EQ] constraint.)^ If xBestIndex wants to use * this constraint, it must set the corresponding * aConstraintUsage[].argvIndex to a positive integer. ^(Then, under * the usual mode of handling IN operators, SQLite generates [bytecode] * that invokes the [xFilter|xFilter() method] once for each value * on the right-hand side of the IN operator.)^ Thus the virtual table * only sees a single value from the right-hand side of the IN operator * at a time. * * In some cases, however, it would be advantageous for the virtual * table to see all values on the right-hand of the IN operator all at * once. The sqlite3_vtab_in() interfaces facilitates this in two ways: * * <ol> * <li> * ^A call to sqlite3_vtab_in(P,N,-1) will return true (non-zero) * if and only if the [sqlite3_index_info|P->aConstraint][N] constraint * is an [IN operator] that can be processed all at once. ^In other words, * sqlite3_vtab_in() with -1 in the third argument is a mechanism * by which the virtual table can ask SQLite if all-at-once processing * of the IN operator is even possible. * * <li> * ^A call to sqlite3_vtab_in(P,N,F) with F==1 or F==0 indicates * to SQLite that the virtual table does or does not want to process * the IN operator all-at-once, respectively. ^Thus when the third * parameter (F) is non-negative, this interface is the mechanism by * which the virtual table tells SQLite how it wants to process the * IN operator. * </ol> * * ^The sqlite3_vtab_in(P,N,F) interface can be invoked multiple times * within the same xBestIndex method call. ^For any given P,N pair, * the return value from sqlite3_vtab_in(P,N,F) will always be the same * within the same xBestIndex call. ^If the interface returns true * (non-zero), that means that the constraint is an IN operator * that can be processed all-at-once. ^If the constraint is not an IN * operator or cannot be processed all-at-once, then the interface returns * false. * * ^(All-at-once processing of the IN operator is selected if both of the * following conditions are met: * * <ol> * <li> The P->aConstraintUsage[N].argvIndex value is set to a positive * integer. This is how the virtual table tells SQLite that it wants to * use the N-th constraint. * * <li> The last call to sqlite3_vtab_in(P,N,F) for which F was * non-negative had F>=1. * </ol>)^ * * ^If either or both of the conditions above are false, then SQLite uses * the traditional one-at-a-time processing strategy for the IN constraint. * ^If both conditions are true, then the argvIndex-th parameter to the * xFilter method will be an [sqlite3_value] that appears to be NULL, * but which can be passed to [sqlite3_vtab_in_first()] and * [sqlite3_vtab_in_next()] to find all values on the right-hand side * of the IN constraint.

  **Call shape [`sqlite3_vtab_in`](../../docs/core_catalog/bindings/db.lm2#L26845):**

  ```lm2
  db\sql\sqlite3\vtab_in(input_arg1 input_iCons input_bHandle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:174283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-174283)

  Source: [sqlite3.c:174278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174278) · [sqlite3.h:10535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10535)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f398c596bc8a5f45).

  **Further reading:** [DevDocs: sqlite3_vtab_in](https://devdocs.io/sqlite/c3ref/vtab_in) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_in](https://www.sqlite.org/c3ref/vtab_in.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in_first`](../../docs/core_catalog/bindings/db.lm2#L28419)

  * CAPI3REF: Find all elements on the right-hand side of an IN constraint. * * These interfaces are only useful from within the * [xFilter|xFilter() method] of a [virtual table] implementation. * The result of invoking these interfaces from any other context * is undefined and probably harmful. * * The X parameter in a call to sqlite3_vtab_in_first(X,P) or * sqlite3_vtab_in_next(X,P) should be one of the parameters to the * xFilter method which invokes these routines, and specifically * a parameter that was previously selected for all-at-once IN constraint * processing using the [sqlite3_vtab_in()] interface in the * [xBestIndex|xBestIndex method]. ^(If the X parameter is not * an xFilter argument that was selected for all-at-once IN constraint * processing, then these routines return [SQLITE_ERROR].)^ * * ^(Use these routines to access all values on the right-hand side * of the IN constraint using code like the following: * * * for(rc=sqlite3_vtab_in_first(pList, &pVal); * rc==SQLITE_OK && pVal; * rc=sqlite3_vtab_in_next(pList, &pVal) * ){ * // do something with pVal * } * if( rc!=SQLITE_DONE ){ * // an error has occurred * } * )^ * * ^On success, the sqlite3_vtab_in_first(X,P) and sqlite3_vtab_in_next(X,P) * routines return SQLITE_OK and set *P to point to the first or next value * on the RHS of the IN constraint. ^If there are no more values on the * right hand side of the IN constraint, then *P is set to NULL and these * routines return [SQLITE_DONE]. ^The return value might be * some other value, such as SQLITE_NOMEM, in the event of a malfunction. * * The *ppOut values returned by these routines are only valid until the * next call to either of these routines or until the end of the xFilter * method from which these routines were called. If the virtual table * implementation needs to retain the *ppOut values for longer, it must make * copies. The *ppOut values are [protected sqlite3_value|protected].

  **Call shape [`sqlite3_vtab_in_first`](../../docs/core_catalog/bindings/db.lm2#L28419):**

  ```lm2
  db\sql\sqlite3\vtab_in_first(input_pVal input_ppOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94398)

  Source: [sqlite3.c:94394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94394) · [sqlite3.h:10608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10608)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_2bf073cd39c96c05).

  **Further reading:** [DevDocs: sqlite3_vtab_in_first](https://devdocs.io/sqlite/c3ref/vtab_in_first) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_in_first](https://www.sqlite.org/c3ref/vtab_in_first.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in_next`](../../docs/core_catalog/bindings/db.lm2#L28429)

  * Set the iterator value pVal to point to the next value in the set. * Set (*ppOut) to point to this value before returning.

  **Call shape [`sqlite3_vtab_in_next`](../../docs/core_catalog/bindings/db.lm2#L28429):**

  ```lm2
  db\sql\sqlite3\vtab_in_next(input_pVal input_ppOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94406)

  Source: [sqlite3.c:94402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94402) · [sqlite3.h:10654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10654)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3246dd7ed98745e9).

  **Further reading:** [DevDocs: sqlite3_vtab_in_next](https://devdocs.io/sqlite/c3ref/vtab_in_first) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_in_next](https://www.sqlite.org/c3ref/vtab_in_first.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_nochange`](../../docs/core_catalog/bindings/db.lm2#L29110)

  * CAPI3REF: Determine If Virtual Table Column Access Is For UPDATE * * If the sqlite3_vtab_nochange(X) routine is called within the [xColumn] * method of a [virtual table], then it might return true if the * column is being fetched as part of an UPDATE operation during which the * column value will not change. The virtual table implementation can use * this hint as permission to substitute a return value that is less * expensive to compute and that the corresponding * [xUpdate] method understands as a "no-change" value. * * If the [xColumn] method calls sqlite3_vtab_nochange() and finds that * the column is not changed by the UPDATE statement, then the xColumn * method can optionally return without setting a result, without calling * any of the [sqlite3_result_int|sqlite3_result_xxxxx() interfaces]. * In that case, [sqlite3_value_nochange(X)] will return true for the * same column in the [xUpdate] method. * * The sqlite3_vtab_nochange() routine is an optimization. Virtual table * implementations should continue to give a correct answer even if the * sqlite3_vtab_nochange() interface were to always return false. In the * current implementation, the sqlite3_vtab_nochange() interface does always * returns false for the enhanced [UPDATE FROM] statement.

  **Call shape [`sqlite3_vtab_nochange`](../../docs/core_catalog/bindings/db.lm2#L29110):**

  ```lm2
  db\sql\sqlite3\vtab_nochange(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94319)

  Source: [sqlite3.c:94305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94305) · [sqlite3.h:10379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10379)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_90b5ffe7716920f9).

  **Further reading:** [DevDocs: sqlite3_vtab_nochange](https://devdocs.io/sqlite/c3ref/vtab_nochange) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_nochange](https://www.sqlite.org/c3ref/vtab_nochange.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_on_conflict`](../../docs/core_catalog/bindings/db.lm2#L28914)

  * CAPI3REF: Determine The Virtual Table Conflict Policy * * This function may only be called from within a call to the [xUpdate] method * of a [virtual table] implementation for an INSERT or UPDATE operation. ^The * value returned is one of [SQLITE_ROLLBACK], [SQLITE_IGNORE], [SQLITE_FAIL], * [SQLITE_ABORT], or [SQLITE_REPLACE], according to the [ON CONFLICT] mode * of the SQL statement that triggered the call to the [xUpdate] method of the * [virtual table].

  **Call shape [`sqlite3_vtab_on_conflict`](../../docs/core_catalog/bindings/db.lm2#L28914):**

  ```lm2
  db\sql\sqlite3\vtab_on_conflict(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:163936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-163936)

  Source: [sqlite3.c:163929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L163929) · [sqlite3.h:10367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_dcd37d9098dd0fa7).

  **Further reading:** [DevDocs: sqlite3_vtab_on_conflict](https://devdocs.io/sqlite/c3ref/vtab_on_conflict) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_on_conflict](https://www.sqlite.org/c3ref/vtab_on_conflict.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

[All operator groups](../operators.en.md)
