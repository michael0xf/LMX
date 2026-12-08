# Diagnostics and resources

Diagnostics and resources — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L24690) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L21313) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L21951) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-diagnostics"></a>
## Diagnostics and resources

Read error codes and messages from the object that performed the operation. Query cancellation, resource settings and version information complement diagnostics; still check the result of the call itself.

### Codes, messages and status

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db`, `handle` | The open database connection on which the operation runs. |
| `driver` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `conn`, `db`, `cancelConn`, `errnum`, `errcode`, `zErrMsg` | A connection/cancellation object and operation diagnostics. errbuf with errbufsize provides storage for cancellation-error text. |
| `op`, `pCurrent`, `pHighwater`, `resetFlag`, `status`, `verbosity`, `show_context` | A metric code, current/peak result locations and a peak-reset flag; verbosity/show_context selects message detail. |

- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24152)

  PQcancelErrorMessage

  **Call shape [`PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24152):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelErrorMessage(input_cancelConn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-325)

  Source: [fe-cancel.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L318) · [libpq-fe.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_c6fb27c4eff24317).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelErrorMessage](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L24132)

  PQcancelStatus

  **Call shape [`PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L24132):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelStatus(input_cancelConn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-302)

  Source: [fe-cancel.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L296) · [libpq-fe.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_977960365a229020).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelStatus](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24253)

  **Upstream usage excerpt:**

  ```c
  conn = PQconnectdb(conninfo);

  /* Check to see that the backend connection was successfully made */
  if (PQstatus(conn) != CONNECTION_OK)
  {
          fprintf(stderr, "%s", PQerrorMessage(conn));
          exit_nicely(conn);
  }

  /* Set always-secure search path, so malicious users can't take control. */
  res = PQexec(conn,
                           "SELECT pg_catalog.set_config('search_path', '', false)");
  if (PQresultStatus(res) != PGRES_TUPLES_OK)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

  **Call shape [`PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24253):**

  ```lm2
  db\sql\postgresql_libpq\PQerrorMessage(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7644)

  Source: [libpq-fe.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L414) · [testlibpq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_54127c46fd5b2190).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQerrorMessage](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L24180)

  **Call shape [`PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L24180):**

  ```lm2
  db\sql\postgresql_libpq\PQpipelineStatus(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7688)

  Source: [libpq-fe.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a1726c6d25f486d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpipelineStatus](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L21979)

  **Call shape [`PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L21979):**

  ```lm2
  db\sql\postgresql_libpq\PQresStatus(input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3450)

  Source: [libpq-fe.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_531a7731b7f2a7e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L22614)

  Set CONTEXT visibility for PQerrorMessage and PQresultErrorMessage

  **Call shape [`PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L22614):**

  ```lm2
  db\sql\postgresql_libpq\PQsetErrorContextVisibility(input_conn input_show_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7796)

  Source: [libpq-fe.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L449) · [libpq-fe.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_d6ef48a0451aaa70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetErrorContextVisibility](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L22659)

  Set verbosity for PQerrorMessage and PQresultErrorMessage

  **Call shape [`PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L22659):**

  ```lm2
  db\sql\postgresql_libpq\PQsetErrorVerbosity(input_conn input_verbosity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7784)

  Source: [libpq-fe.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L446) · [libpq-fe.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_07be57f94f2e4840).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetErrorVerbosity](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L22673)

  **Call shape [`PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L22673):**

  ```lm2
  db\sql\postgresql_libpq\PQsetNoticeProcessor(input_conn input_proc input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7825)

  Source: [libpq-fe.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_9d0efff01db42379).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetNoticeProcessor](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L22688)

  Override default notice handling routines

  **Call shape [`PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L22688):**

  ```lm2
  db\sql\postgresql_libpq\PQsetNoticeReceiver(input_conn input_proc input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7808)

  Source: [libpq-fe.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L453) · [libpq-fe.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7052b33d44523309).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetNoticeReceiver](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_error`](../../docs/core_catalog/bindings/db.lm2#L21536)

  apr_dbd_error: get current error message (if any)

  **Result:** the database current error message, or message for errnum
  (implementation-dependent whether errnum is ignored)

  **Call shape [`apr_dbd_error`](../../docs/core_catalog/bindings/db.lm2#L21536):**

  ```lm2
  db\sql\apr_util\dbd_error(input_driver input_handle input_errnum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-354)

  Source: [apr_dbd.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L344) · [apr_dbd.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3deef951a4aaabff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\errcode`](../../docs/core_catalog/bindings/db.lm2#L28995)

  * CAPI3REF: Error Codes And Messages * METHOD: sqlite3 * * ^If the most recent sqlite3_* API call associated with * [database connection] D failed, then the sqlite3_errcode(D) interface * returns the numeric [result code] or [extended result code] for that * API call. * ^The sqlite3_extended_errcode() * interface is the same except that it always returns the * [extended result code] even when extended result codes are * disabled. * * The values returned by sqlite3_errcode() and/or * sqlite3_extended_errcode() might change with each API call. * Except, there are some interfaces that are guaranteed to never * change the value of the error code. The error-code preserving * interfaces include the following: * * <ul> * <li> sqlite3_errcode() * <li> sqlite3_extended_errcode() * <li> sqlite3_errmsg() * <li> sqlite3_errmsg16() * <li> sqlite3_error_offset() * <li> sqlite3_db_handle() * </ul> * * ^The sqlite3_errmsg() and sqlite3_errmsg16() return English-language * text that describes the error, as either UTF-8 or UTF-16 respectively, * or NULL if no error message is available. * (See how SQLite handles [invalid UTF] for exceptions to this rule.) * ^(Memory to hold the error message string is managed internally. * The application does not need to worry about freeing the result. * However, the error string might be overwritten or deallocated by * subsequent calls to other SQLite interface functions.)^ * * ^The sqlite3_errstr(E) interface returns the English-language text * that describes the [result code] E, as UTF-8, or NULL if E is not a * result code for which a text error message is available. * ^(Memory to hold the error message string is managed internally * and must not be freed by the application)^. * * ^If the most recent error references a specific token in the input * SQL, the sqlite3_error_offset() interface returns the byte offset * of the start of that token. ^The byte offset returned by * sqlite3_error_offset() assumes that the input SQL is UTF-8. * ^If the most recent error does not reference a specific token in the input * SQL, then the sqlite3_error_offset() function returns -1. * * When the serialized [threading mode] is in use, it might be the * case that a second error occurs on a separate thread in between * the time of the first error and the call to these interfaces. * When that happens, the second error will be reported since these * interfaces always report the most recent result. To avoid * this, each thread can obtain exclusive use of the [database connection] D * by invoking [sqlite3_mutex_enter]([sqlite3_db_mutex](D)) before beginning * to use D and invoking [sqlite3_mutex_leave]([sqlite3_db_mutex](D)) after * all calls to the interfaces listed here are completed. * * If an interface fails with SQLITE_MISUSE, that means the interface * was invoked incorrectly by the application. In that case, the * error code and message may or may not be set.

  **Call shape [`sqlite3_errcode`](../../docs/core_catalog/bindings/db.lm2#L28995):**

  ```lm2
  db\sql\sqlite3\errcode(input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:191205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191205)

  Source: [sqlite3.c:191201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191201) · [sqlite3.h:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3a41c2c7a2bb8ef4).

  **Further reading:** [DevDocs: sqlite3_errcode](https://devdocs.io/sqlite/c3ref/errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_errcode](https://www.sqlite.org/c3ref/errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errmsg`](../../docs/core_catalog/bindings/db.lm2#L28783)

  * Return UTF-8 encoded English language explanation of the most recent * error.

  **Call shape [`sqlite3_errmsg`](../../docs/core_catalog/bindings/db.lm2#L28783):**

  ```lm2
  db\sql\sqlite3\errmsg(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:191097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191097)

  Source: [sqlite3.c:191093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191093) · [sqlite3.h:4283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_47f0e635e097b535).

  **Further reading:** [DevDocs: sqlite3_errmsg](https://devdocs.io/sqlite/c3ref/errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_errmsg](https://www.sqlite.org/c3ref/errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errmsg16`](../../docs/core_catalog/bindings/db.lm2#L28794)

  * Return UTF-16 encoded English language explanation of the most recent * error.

  **Call shape [`sqlite3_errmsg16`](../../docs/core_catalog/bindings/db.lm2#L28794):**

  ```lm2
  db\sql\sqlite3\errmsg16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:191163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191163)

  Source: [sqlite3.c:191159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191159) · [sqlite3.h:4284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4284)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d3234185f038b2b5).

  **Further reading:** [DevDocs: sqlite3_errmsg16](https://devdocs.io/sqlite/c3ref/errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_errmsg16](https://www.sqlite.org/c3ref/errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\error_offset`](../../docs/core_catalog/bindings/db.lm2#L29002)

  * Return the byte offset of the most recent error

  **Call shape [`sqlite3_error_offset`](../../docs/core_catalog/bindings/db.lm2#L29002):**

  ```lm2
  db\sql\sqlite3\error_offset(input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:191146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191146)

  Source: [sqlite3.c:191143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191143) · [sqlite3.h:4286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4286)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f81c9edd8e5ea845).

  **Further reading:** [DevDocs: sqlite3_error_offset](https://devdocs.io/sqlite/c3ref/errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_error_offset](https://www.sqlite.org/c3ref/errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errstr`](../../docs/core_catalog/bindings/db.lm2#L24885)

  * Return a string that describes the kind of error specified in the * argument. For now, this simply calls the internal sqlite3ErrStr() * function.

  **Call shape [`sqlite3_errstr`](../../docs/core_catalog/bindings/db.lm2#L24885):**

  ```lm2
  db\sql\sqlite3\errstr(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:191250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191250)

  Source: [sqlite3.c:191245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191245) · [sqlite3.h:4285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_bc0dd4055d49cc95).

  **Further reading:** [DevDocs: sqlite3_errstr](https://devdocs.io/sqlite/c3ref/errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_errstr](https://www.sqlite.org/c3ref/errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L29008)

  **Call shape [`sqlite3_extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L29008):**

  ```lm2
  db\sql\sqlite3\extended_errcode(input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:191220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191220)

  Source: [sqlite3.h:4282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4282) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_185486f46934c531).

  **Further reading:** [DevDocs: sqlite3_extended_errcode](https://devdocs.io/sqlite/c3ref/errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_extended_errcode](https://www.sqlite.org/c3ref/errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L26960)

  * CAPI3REF: Set Error Code And Message * METHOD: sqlite3 * * Set the error code of the database handle passed as the first argument * to errcode, and the error message to a copy of nul-terminated string * zErrMsg. If zErrMsg is passed NULL, then the error message is set to * the default message associated with the supplied error code. Subsequent * calls to [sqlite3_errcode()] and [sqlite3_errmsg()] and similar will * return the values set by this routine in place of what was previously * set by SQLite itself. * * This function returns SQLITE_OK if the error code and error message are * successfully set, SQLITE_NOMEM if an OOM occurs, and SQLITE_MISUSE if * the database handle is NULL or invalid. * * The error code and message set by this routine remains in effect until * they are changed, either by another call to this routine or until they are * changed to by SQLite itself to reflect the result of some subsquent * API call. * * This function is intended for use by SQLite extensions or wrappers. The * idea is that an extension or wrapper can use this routine to set error * messages and error codes and thus behave more like a core SQLite * feature from the point of view of an application.

  **Call shape [`sqlite3_set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L26960):**

  ```lm2
  db\sql\sqlite3\set_errmsg(input_db input_errcode input_zErrMsg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:191127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191127)

  Source: [sqlite3.c:191120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191120) · [sqlite3.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4288)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_203900cc7807ae42).

  **Further reading:** [DevDocs: sqlite3_set_errmsg](https://devdocs.io/sqlite/c3ref/set_errmsg) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_set_errmsg](https://www.sqlite.org/c3ref/set_errmsg.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\status`](../../docs/core_catalog/bindings/db.lm2#L25171)

  * CAPI3REF: SQLite Runtime Status * * ^These interfaces are used to retrieve runtime status information * about the performance of SQLite, and optionally to reset various * highwater marks. ^The first argument is an integer code for * the specific parameter to measure. ^(Recognized integer codes * are of the form [status parameters | SQLITE_STATUS_...].)^ * ^The current value of the parameter is returned into *pCurrent. * ^The highest recorded value is returned in *pHighwater. ^If the * resetFlag is true, then the highest record value is reset after * *pHighwater is written. ^(Some parameters do not record the highest * value. For those parameters * nothing is written into *pHighwater and the resetFlag is ignored.)^ * ^(Other parameters record only the highwater mark and not the current * value. For these latter parameters nothing is written into *pCurrent.)^ * * ^The sqlite3_status() and sqlite3_status64() routines return * SQLITE_OK on success and a non-zero [error code] on failure. * * If either the current value or the highwater mark is too large to * be represented by a 32-bit integer, then the values returned by * sqlite3_status() are undefined. * * See also: [sqlite3_db_status()]

  **Call shape [`sqlite3_status`](../../docs/core_catalog/bindings/db.lm2#L25171):**

  ```lm2
  db\sql\sqlite3\status(input_op input_pCurrent input_pHighwater input_resetFlag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:25467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-25467)

  Source: [sqlite3.h:9007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9007) · [sqlite3.h:9033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9033)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_38a71dea6fe37e55).

  **Further reading:** [DevDocs: sqlite3_status](https://devdocs.io/sqlite/c3ref/status) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_status](https://www.sqlite.org/c3ref/status.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\status64`](../../docs/core_catalog/bindings/db.lm2#L25188)

  * Query status information.

  **Call shape [`sqlite3_status64`](../../docs/core_catalog/bindings/db.lm2#L25188):**

  ```lm2
  db\sql\sqlite3\status64(input_op input_pCurrent input_pHighwater input_resetFlag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:25442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-25442)

  Source: [sqlite3.c:25439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25439) · [sqlite3.h:9034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9034)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4bdc0b2d47500fa6).

  **Further reading:** [DevDocs: sqlite3_status64](https://devdocs.io/sqlite/c3ref/status) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_status64](https://www.sqlite.org/c3ref/status.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_errcode`](../../docs/core_catalog/bindings/db.lm2#L29514)

  * CAPI3REF: Status Of A Dynamic String * METHOD: sqlite3_str * * These interfaces return the current status of an [sqlite3_str] object. * * ^If any prior errors have occurred while constructing the dynamic string * in sqlite3_str X, then the [sqlite3_str_errcode(X)] method will return * an appropriate error code. ^The [sqlite3_str_errcode(X)] method returns * [SQLITE_NOMEM] following any out-of-memory error, or * [SQLITE_TOOBIG] if the size of the dynamic string exceeds * [SQLITE_MAX_LENGTH], or [SQLITE_OK] if there have been no errors. * * ^The [sqlite3_str_length(X)] method returns the current length, in bytes, * of the dynamic string under construction in [sqlite3_str] object X. * ^The length returned by [sqlite3_str_length(X)] does not include the * zero-termination byte. * * ^The [sqlite3_str_value(X)] method returns a pointer to the current * content of the dynamic string under construction in X. The value * returned by [sqlite3_str_value(X)] is managed by the sqlite3_str object X * and might be freed or altered by any subsequent method on the same * [sqlite3_str] object. Applications must not use the pointer returned by * [sqlite3_str_value(X)] after any subsequent method call on the same * object. ^Applications may change the content of the string returned * by [sqlite3_str_value(X)] as long as they do not write into any bytes * outside the range of 0 to [sqlite3_str_length(X)] and do not read or * write any byte after any subsequent sqlite3_str method call.

  **Call shape [`sqlite3_str_errcode`](../../docs/core_catalog/bindings/db.lm2#L29514):**

  ```lm2
  db\sql\sqlite3\str_errcode(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34107)

  Source: [sqlite3.c:34106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34106) · [sqlite3.h:8974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8974)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_64b99ade2e223050).

  **Further reading:** [DevDocs: sqlite3_str_errcode](https://devdocs.io/sqlite/c3ref/str_errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_errcode](https://www.sqlite.org/c3ref/str_errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Cancellation and query completion

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conn`, `cancelConn`, `cancel`, `errbuf`, `errbufsize` | A connection/cancellation object and operation diagnostics. errbuf with errbufsize provides storage for cancellation-error text. |

- [`db\sql\PQcancel`](../../docs/core_catalog/bindings/db.lm2#L22533)

  deprecated version of PQcancelBlocking, but one which is signal-safe

  **Call shape [`PQcancel`](../../docs/core_catalog/bindings/db.lm2#L22533):**

  ```lm2
  db\sql\postgresql_libpq\PQcancel(input_cancel input_errbuf input_errbufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-548)

  Source: [fe-cancel.c:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L527) · [libpq-fe.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_fa9c4e69f0a819e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L23858)

  issue a blocking cancel request

  **Call shape [`PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L23858):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelBlocking(input_cancelConn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-190)

  Source: [fe-cancel.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L183) · [libpq-fe.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_70eae5f8c63379e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelBlocking](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L24033)

  Create a PGcancelConn that's used to cancel a query on the given PGconn

  **Call shape [`PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L24033):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelCreate(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-68)

  Source: [fe-cancel.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L58) · [libpq-fe.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_9f97df9e67db915e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelCreate](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L23873)

  PQcancelFinish

  **Call shape [`PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L23873):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelFinish(input_cancelConn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-353)

  Source: [fe-cancel.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L347) · [libpq-fe.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_3e0829bd7543e63f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelFinish](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L23848)

  poll a non-blocking cancel request

  **Call shape [`PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L23848):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelPoll(input_cancelConn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-226)

  Source: [fe-cancel.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L220) · [libpq-fe.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_8994332913ba2743).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelPoll](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L24142)

  PQcancelSocket

  **Call shape [`PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L24142):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelSocket(input_cancelConn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-313)

  Source: [fe-cancel.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L307) · [libpq-fe.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_4968037a8dbc9cbd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelSocket](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L23864)

  issue a cancel request in a non-blocking manner

  **Call shape [`PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L23864):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelStart(input_cancelConn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-204)

  Source: [fe-cancel.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L197) · [libpq-fe.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_fa5e0b3a6fa019d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelStart](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L23915)

  Consume any available input from the backend 0 return: some kind of trouble 1 return: no problem

  **Upstream usage excerpt:**

  ```c
          fprintf(stderr, "select() failed: %s\n", strerror(errno));
          exit_nicely(conn);
  }

  /* Now check for input */
  PQconsumeInput(conn);
  while ((notify = PQnotifies(conn)) != NULL)
  {
          fprintf(stderr,
                          "ASYNC NOTIFY of '%s' received from backend PID %d\n",
                          notify->relname, notify->be_pid);
          PQfreemem(notify);
          nnotifies++;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и четыре NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

  **Call shape [`PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L23915):**

  ```lm2
  db\sql\postgresql_libpq\PQconsumeInput(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2001)

  Source: [fe-exec.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1995) · [libpq-fe.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_821206aeb06f01c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconsumeInput](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQflush`](../../docs/core_catalog/bindings/db.lm2#L23941)

  Force the write buffer to be written (or at least try)

  **Call shape [`PQflush`](../../docs/core_catalog/bindings/db.lm2#L23941):**

  ```lm2
  db\sql\postgresql_libpq\PQflush(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4031)

  Source: [fe-exec.c:4029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4029) · [libpq-fe.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L566)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_ce7407ccb78bc59e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQflush](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L23837)

  free a cancel structure

  **Call shape [`PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L23837):**

  ```lm2
  db\sql\postgresql_libpq\PQfreeCancel(input_cancel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-502)

  Source: [fe-cancel.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L500) · [libpq-fe.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_36b664606c5510c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfreeCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L23965)

  deprecated version of PQcancel; not thread-safe

  **Call shape [`PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L23965):**

  ```lm2
  db\sql\postgresql_libpq\PQrequestCancel(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-752)

  Source: [fe-cancel.c:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L739) · [libpq-fe.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_24f9f58d02f19d73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQrequestCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L23978)

  PQsendFlushRequest Send request for server to flush its buffer. Useful in pipeline mode when a sync point is not desired.

  **Call shape [`PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L23978):**

  ```lm2
  db\sql\postgresql_libpq\PQsendFlushRequest(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3402)

  Source: [fe-exec.c:3396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3396) · [libpq-fe.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_dc3d7031404d37d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendFlushRequest](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\interrupt`](../../docs/core_catalog/bindings/db.lm2#L28981)

  * CAPI3REF: Interrupt A Long-Running Query * METHOD: sqlite3 * * ^This function causes any pending database operation to abort and * return at its earliest opportunity. This routine is typically * called in response to a user action such as pressing "Cancel" * or Ctrl-C where the user wants a long query operation to halt * immediately. * * ^It is safe to call this routine from a thread different from the * thread that is currently running the database operation. But it * is not safe to call this routine with a [database connection] that * is closed or might close before sqlite3_interrupt() returns. * * ^If an SQL operation is very nearly finished at the time when * sqlite3_interrupt() is called, then it might not have an opportunity * to be interrupted and might continue to completion. * * ^An SQL operation that is interrupted will return [SQLITE_INTERRUPT]. * ^If the interrupted SQL operation is an INSERT, UPDATE, or DELETE * that is inside an explicit transaction, then the entire transaction * will be rolled back automatically. * * ^The sqlite3_interrupt(D) call is in effect until all currently running * SQL statements on [database connection] D complete. ^Any new SQL statements * that are started after the sqlite3_interrupt() call and before the * running statement count reaches zero are interrupted as if they had been * running prior to the sqlite3_interrupt() call. ^New SQL statements * that are started after the running statement count reaches zero are * not effected by the sqlite3_interrupt(). * ^A call to sqlite3_interrupt(D) that occurs when there are no running * SQL statements is a no-op and has no effect on SQL statements * that are started after the sqlite3_interrupt() call returns. * * ^The [sqlite3_is_interrupted(D)] interface can be used to determine whether * or not an interrupt is currently in effect for [database connection] D. * It returns 1 if an interrupt is currently in effect, or 0 otherwise.

  **Call shape [`sqlite3_interrupt`](../../docs/core_catalog/bindings/db.lm2#L28981):**

  ```lm2
  db\sql\sqlite3\interrupt(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190283)

  Source: [sqlite3.c:190280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190280) · [sqlite3.h:2915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2915)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e23d23fe7429275d).

  **Further reading:** [DevDocs: sqlite3_interrupt](https://devdocs.io/sqlite/c3ref/interrupt) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_interrupt](https://www.sqlite.org/c3ref/interrupt.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L28861)

  * Return true or false depending on whether or not an interrupt is * pending on connection db.

  **Call shape [`sqlite3_is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L28861):**

  ```lm2
  db\sql\sqlite3\is_interrupted(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190299)

  Source: [sqlite3.c:190295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190295) · [sqlite3.h:2955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2955)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f89fc10dad26500b).

  **Further reading:** [DevDocs: sqlite3_is_interrupted](https://devdocs.io/sqlite/c3ref/interrupt) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_is_interrupted](https://www.sqlite.org/c3ref/interrupt.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Memory and allocators

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `varargs`, `arg4`, `ptr`, `resetFlag` | For sqlite3_malloc, arg1 is a size; for free, an address; for realloc, arg1/arg2 is the address and new size. Printf variants use their signature’s format, buffer and value positions. |

- [`db\sql\PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L23827)

  For freeing other alloc'd results, such as PGnotify structs

  **Upstream usage excerpt:**

  ```c
          while ((notify = PQnotifies(conn)) != NULL)
          {
                  fprintf(stderr,
                                  "ASYNC NOTIFY of '%s' received from backend PID %d\n",
                                  notify->relname, notify->be_pid);
                  PQfreemem(notify);
                  nnotifies++;
                  PQconsumeInput(conn);
          }
  }

  fprintf(stderr, "Done.\n");

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и четыре NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

  **Call shape [`PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L23827):**

  ```lm2
  db\sql\postgresql_libpq\PQfreemem(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4063)

  Source: [fe-exec.c:4056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4056) · [libpq-fe.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_0deeb3a8e58729c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfreemem](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\free`](../../docs/core_catalog/bindings/db.lm2#L28720)

  * Free memory previously obtained from sqlite3Malloc().

  **Call shape [`sqlite3_free`](../../docs/core_catalog/bindings/db.lm2#L28720):**

  ```lm2
  db\sql\sqlite3\free(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:32217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32217)

  Source: [sqlite3.c:32214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32214) · [sqlite3.h:3338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3338)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5fa4c9e1cc5ba41b).

  **Further reading:** [DevDocs: sqlite3_free](https://devdocs.io/sqlite/c3ref/free) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_free](https://www.sqlite.org/c3ref/free.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\free_table`](../../docs/core_catalog/bindings/db.lm2#L28744)

  **Call shape [`sqlite3_free_table`](../../docs/core_catalog/bindings/db.lm2#L28744):**

  ```lm2
  db\sql\sqlite3\free_table(input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:158862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-158862)

  Source: [sqlite3.h:3212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3212) · [sqlite3.c:158863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L158863)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0008331f4a3a97e8).

  **Further reading:** [DevDocs: sqlite3_free_table](https://devdocs.io/sqlite/c3ref/free_table) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_free_table](https://www.sqlite.org/c3ref/free_table.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\malloc`](../../docs/core_catalog/bindings/db.lm2#L24898)

  * CAPI3REF: Memory Allocation Subsystem * * The SQLite core uses these three routines for all of its own * internal memory allocation needs. "Core" in the previous sentence * does not include operating-system specific [VFS] implementation. The * Windows VFS uses native malloc() and free() for some operations. * * ^The sqlite3_malloc() routine returns a pointer to a block * of memory at least N bytes in length, where N is the parameter. * ^If sqlite3_malloc() is unable to obtain sufficient free * memory, it returns a NULL pointer. ^If the parameter N to * sqlite3_malloc() is zero or negative then sqlite3_malloc() returns * a NULL pointer. * * ^The sqlite3_malloc64(N) routine works just like * sqlite3_malloc(N) except that N is an unsigned 64-bit integer instead * of a signed 32-bit integer. * * ^Calling sqlite3_free() with a pointer previously returned * by sqlite3_malloc() or sqlite3_realloc() releases that memory so * that it might be reused. ^The sqlite3_free() routine is * a no-op if it is called with a NULL pointer. Passing a NULL pointer * to sqlite3_free() is harmless. After being freed, memory * should neither be read nor written. Even reading previously freed * memory might result in a segmentation fault or other severe error. * Memory corruption, a segmentation fault, or other severe error * might result if sqlite3_free() is called with a non-NULL pointer that * was not obtained from sqlite3_malloc() or sqlite3_realloc(). * * ^The sqlite3_realloc(X,N) interface attempts to resize a * prior memory allocation X to be at least N bytes. * ^If the X parameter to sqlite3_realloc(X,N) * is a NULL pointer then its behavior is identical to calling * sqlite3_malloc(N). * ^If the N parameter to sqlite3_realloc(X,N) is zero or * negative then the behavior is exactly the same as calling * sqlite3_free(X). * ^sqlite3_realloc(X,N) returns a pointer to a memory allocation * of at least N bytes in size or NULL if insufficient memory is available. * ^If M is the size of the prior allocation, then min(N,M) bytes of the * prior allocation are copied into the beginning of the buffer returned * by sqlite3_realloc(X,N) and the prior allocation is freed. * ^If sqlite3_realloc(X,N) returns NULL and N is positive, then the * prior allocation is not freed. * * ^The sqlite3_realloc64(X,N) interface works the same as * sqlite3_realloc(X,N) except that N is a 64-bit unsigned integer instead * of a 32-bit signed integer. * * ^If X is a memory allocation previously obtained from sqlite3_malloc(), * sqlite3_malloc64(), sqlite3_realloc(), or sqlite3_realloc64(), then * sqlite3_msize(X) returns the size of that memory allocation in bytes. * ^The value returned by sqlite3_msize(X) might be larger than the number * of bytes requested when X was allocated. ^If X is a NULL pointer then * sqlite3_msize(X) returns zero. If X points to something that is not * the beginning of memory allocation, or if it points to a formerly * valid memory allocation that has now been freed, then the behavior * of sqlite3_msize(X) is undefined and possibly harmful. * * ^The memory returned by sqlite3_malloc(), sqlite3_realloc(), * sqlite3_malloc64(), and sqlite3_realloc64() * is always aligned to at least an 8 byte boundary, or to a * 4 byte boundary if the [SQLITE_4_BYTE_ALIGNED_MALLOC] compile-time * option is used. * * The pointer arguments to [sqlite3_free()] and [sqlite3_realloc()] * must be either NULL or else pointers obtained from a prior * invocation of [sqlite3_malloc()] or [sqlite3_realloc()] that have * not yet been released. * * The application must not read or write any part of * a block of memory after it has been released using * [sqlite3_free()] or [sqlite3_realloc()].

  **Call shape [`sqlite3_malloc`](../../docs/core_catalog/bindings/db.lm2#L24898):**

  ```lm2
  db\sql\sqlite3\malloc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:32142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32142)

  Source: [sqlite3.c:32137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32137) · [sqlite3.h:3259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_05fedbb2254059fa).

  **Further reading:** [DevDocs: sqlite3_malloc](https://devdocs.io/sqlite/c3ref/free) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_malloc](https://www.sqlite.org/c3ref/free.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\malloc64`](../../docs/core_catalog/bindings/db.lm2#L30556)

  **Call shape [`sqlite3_malloc64`](../../docs/core_catalog/bindings/db.lm2#L30556):**

  ```lm2
  db\sql\sqlite3\malloc64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:32148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32148)

  Source: [sqlite3.h:3335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3335) · [sqlite3.c:32148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_956c26367beba6a0).

  **Further reading:** [DevDocs: sqlite3_malloc64](https://devdocs.io/sqlite/c3ref/free) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_malloc64](https://www.sqlite.org/c3ref/free.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L28513)

  **Call shape [`sqlite3_memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L28513):**

  ```lm2
  db\sql\sqlite3\memory_alarm(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:31898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-31898)

  Source: [sqlite3.h:6057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6057)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4f3044ac5f1062a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L24922)

  * Return the maximum amount of memory that has ever been * checked out since either the beginning of this process * or since the most recent reset.

  **Call shape [`sqlite3_memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L24922):**

  ```lm2
  db\sql\sqlite3\memory_highwater(input_resetFlag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:32034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32034)

  Source: [sqlite3.c:32029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32029) · [sqlite3.h:3365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0b8d7127c8a2e91e).

  **Further reading:** [DevDocs: sqlite3_memory_highwater](https://devdocs.io/sqlite/c3ref/memory_highwater) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_memory_highwater](https://www.sqlite.org/c3ref/memory_highwater.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_used`](../../docs/core_catalog/bindings/db.lm2#L28684)

  * CAPI3REF: Memory Allocator Statistics * * SQLite provides these two interfaces for reporting on the status * of the [sqlite3_malloc()], [sqlite3_free()], and [sqlite3_realloc()] * routines, which form the built-in memory allocation subsystem. * * ^The [sqlite3_memory_used()] routine returns the number of bytes * of memory currently outstanding (malloced but not freed). * ^The [sqlite3_memory_highwater()] routine returns the maximum * value of [sqlite3_memory_used()] since the high-water mark * was last reset. ^The values returned by [sqlite3_memory_used()] and * [sqlite3_memory_highwater()] include any overhead * added by SQLite in its implementation of [sqlite3_malloc()], * but not overhead added by any underlying system library * routines that [sqlite3_malloc()] may call. * * ^The memory high-water mark is reset to the current value of * [sqlite3_memory_used()] if and only if the parameter to * [sqlite3_memory_highwater()] is true. ^The value returned * by [sqlite3_memory_highwater(1)] is the high-water mark * prior to the reset.

  **Call shape [`sqlite3_memory_used`](../../docs/core_catalog/bindings/db.lm2#L28684):**

  ```lm2
  db\sql\sqlite3\memory_used()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:32023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32023)

  Source: [sqlite3.c:32020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32020) · [sqlite3.h:3341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3341)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_18e4c749ed01b616).

  **Further reading:** [DevDocs: sqlite3_memory_used](https://devdocs.io/sqlite/c3ref/memory_highwater) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_memory_used](https://www.sqlite.org/c3ref/memory_highwater.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mprintf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4f38b9ae2f16c987)

  * CAPI3REF: Formatted String Printing Functions * * These routines are work-alikes of the "printf()" family of functions * from the standard C library. * These routines understand most of the common formatting options from * the standard library printf() * plus some additional non-standard formats ([%q], [%Q], [%w], and [%z]). * See the [built-in printf()] documentation for details. * * ^The sqlite3_mprintf() and sqlite3_vmprintf() routines write their * results into memory obtained from [sqlite3_malloc64()]. * The strings returned by these two routines should be * released by [sqlite3_free()]. ^Both routines return a * NULL pointer if [sqlite3_malloc64()] is unable to allocate enough * memory to hold the resulting string. * * ^(The sqlite3_snprintf() routine is similar to "snprintf()" from * the standard C library. The result is written into the * buffer supplied as the second parameter whose size is given by * the first parameter. Note that the order of the * first two parameters is reversed from snprintf().)^ This is an * historical accident that cannot be fixed without breaking * backwards compatibility. ^(Note also that sqlite3_snprintf() * returns a pointer to its buffer instead of the number of * characters actually written into the buffer.)^ We admit that * the number of characters written would be a more useful return * value but we cannot change the implementation of sqlite3_snprintf() * now without breaking compatibility. * * ^As long as the buffer size is greater than zero, sqlite3_snprintf() * guarantees that the buffer is always zero-terminated. ^The first * parameter "n" is the total size of the buffer, including space for * the zero terminator. So the longest string that can be completely * written will be n-1 characters. * * ^The sqlite3_vsnprintf() routine is a varargs version of sqlite3_snprintf(). * * See also: [built-in printf()], [printf() SQL function]

  **Call form `sqlite3_mprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [sqlite3.c:34254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34254)

  Source: [sqlite3.h:3214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3214) · [sqlite3.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4f38b9ae2f16c987).

  **Further reading:** [DevDocs: sqlite3_mprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_mprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L24911)

  * CAPI3REF: Mutexes * * The SQLite core uses these routines for thread * synchronization. Though they are intended for internal * use by SQLite, code that links against SQLite is * permitted to use any of these routines. * * The SQLite source code contains multiple implementations * of these mutex routines. An appropriate implementation * is selected automatically at compile-time. The following * implementations are available in the SQLite core: * * <ul> * <li> SQLITE_MUTEX_PTHREADS * <li> SQLITE_MUTEX_W32 * <li> SQLITE_MUTEX_NOOP * </ul> * * The SQLITE_MUTEX_NOOP implementation is a set of routines * that does no real locking and is appropriate for use in * a single-threaded application. The SQLITE_MUTEX_PTHREADS and * SQLITE_MUTEX_W32 implementations are appropriate for use on Unix * and Windows. * * * ^The sqlite3_mutex_alloc() routine allocates a new * mutex and returns a pointer to it. ^The sqlite3_mutex_alloc() * routine returns NULL if it is unable to allocate the requested * mutex. The argument to sqlite3_mutex_alloc() must be one of these * integer constants: * * <ul> * <li> SQLITE_MUTEX_FAST * <li> SQLITE_MUTEX_RECURSIVE * <li> SQLITE_MUTEX_STATIC_MAIN * <li> SQLITE_MUTEX_STATIC_MEM * <li> SQLITE_MUTEX_STATIC_OPEN * <li> SQLITE_MUTEX_STATIC_PRNG * <li> SQLITE_MUTEX_STATIC_LRU * <li> SQLITE_MUTEX_STATIC_PMEM * <li> SQLITE_MUTEX_STATIC_APP1 * <li> SQLITE_MUTEX_STATIC_APP2 * <li> SQLITE_MUTEX_STATIC_APP3 * <li> SQLITE_MUTEX_STATIC_VFS1 * <li> SQLITE_MUTEX_STATIC_VFS2 * <li> SQLITE_MUTEX_STATIC_VFS3 * </ul> * * ^The first two constants (SQLITE_MUTEX_FAST and SQLITE_MUTEX_RECURSIVE) * cause sqlite3_mutex_alloc() to create * a new mutex. ^The new mutex is recursive when SQLITE_MUTEX_RECURSIVE * is used but not necessarily so when SQLITE_MUTEX_FAST is used. * The mutex implementation does not need to make a distinction * between SQLITE_MUTEX_RECURSIVE and SQLITE_MUTEX_FAST if it does * not want to. SQLite will only request a recursive mutex in * cases where it really needs one. If a faster non-recursive mutex * implementation is available on the host platform, the mutex subsystem * might return such a mutex in response to SQLITE_MUTEX_FAST. * * ^The other allowed parameters to sqlite3_mutex_alloc() (anything other * than SQLITE_MUTEX_FAST and SQLITE_MUTEX_RECURSIVE) each return * a pointer to a static preexisting mutex. ^Nine static mutexes are * used by the current version of SQLite. Future versions of SQLite * may add additional static mutexes. Static mutexes are for internal * use by SQLite only. Applications that use SQLite mutexes should * use only the dynamic mutexes returned by SQLITE_MUTEX_FAST or * SQLITE_MUTEX_RECURSIVE. * * ^Note that if one of the dynamic mutex parameters (SQLITE_MUTEX_FAST * or SQLITE_MUTEX_RECURSIVE) is used then sqlite3_mutex_alloc() * returns a different mutex on every call. ^For the static * mutex types, the same mutex is returned on every call that has * the same type number. * * ^The sqlite3_mutex_free() routine deallocates a previously * allocated dynamic mutex. Attempting to deallocate a static * mutex results in undefined behavior. * * ^The sqlite3_mutex_enter() and sqlite3_mutex_try() routines attempt * to enter a mutex. ^If another thread is already within the mutex, * sqlite3_mutex_enter() will block and sqlite3_mutex_try() will return * SQLITE_BUSY. ^The sqlite3_mutex_try() interface returns [SQLITE_OK] * upon successful entry. ^(Mutexes created using * SQLITE_MUTEX_RECURSIVE can be entered multiple times by the same thread. * In such cases, the * mutex must be exited an equal number of times before another thread * can enter.)^ If the same thread tries to enter any mutex other * than an SQLITE_MUTEX_RECURSIVE more than once, the behavior is undefined. * * ^(Some systems (for example, Windows 95) do not support the operation * implemented by sqlite3_mutex_try(). On those systems, sqlite3_mutex_try() * will always return SQLITE_BUSY. In most cases the SQLite core only uses * sqlite3_mutex_try() as an optimization, so this is acceptable * behavior. The exceptions are unix builds that set the * SQLITE_ENABLE_SETLK_TIMEOUT build option. In that case a working * sqlite3_mutex_try() is required.)^ * * ^The sqlite3_mutex_leave() routine exits a mutex that was * previously entered by the same thread. The behavior * is undefined if the mutex is not currently entered by the * calling thread or is not currently allocated. * * ^If the argument to sqlite3_mutex_enter(), sqlite3_mutex_try(), * sqlite3_mutex_leave(), or sqlite3_mutex_free() is a NULL pointer, * then any of the four routines behaves as a no-op. * * See also: [sqlite3_mutex_held()] and [sqlite3_mutex_notheld()].

  **Call shape [`sqlite3_mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L24911):**

  ```lm2
  db\sql\sqlite3\mutex_alloc(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:30660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-30660)

  Source: [sqlite3.c:30657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30657) · [sqlite3.h:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_07e943bfa74782ac).

  **Further reading:** [DevDocs: sqlite3_mutex_alloc](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_mutex_alloc](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_free`](../../docs/core_catalog/bindings/db.lm2#L29214)

  * Free a dynamic mutex.

  **Call shape [`sqlite3_mutex_free`](../../docs/core_catalog/bindings/db.lm2#L29214):**

  ```lm2
  db\sql\sqlite3\mutex_free(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:30681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-30681)

  Source: [sqlite3.c:30678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30678) · [sqlite3.h:8508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8508)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d944ff9d9ec14f13).

  **Further reading:** [DevDocs: sqlite3_mutex_free](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_mutex_free](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\realloc`](../../docs/core_catalog/bindings/db.lm2#L25202)

  * The public interface to sqlite3Realloc. Make sure that the memory * subsystem is initialized prior to invoking sqliteRealloc.

  **Call shape [`sqlite3_realloc`](../../docs/core_catalog/bindings/db.lm2#L25202):**

  ```lm2
  db\sql\sqlite3\realloc(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:32388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32388)

  Source: [sqlite3.c:32384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32384) · [sqlite3.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5f9bd8c04dbb2111).

  **Further reading:** [DevDocs: sqlite3_realloc](https://devdocs.io/sqlite/c3ref/free) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_realloc](https://www.sqlite.org/c3ref/free.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\realloc64`](../../docs/core_catalog/bindings/db.lm2#L25214)

  **Call shape [`sqlite3_realloc64`](../../docs/core_catalog/bindings/db.lm2#L25214):**

  ```lm2
  db\sql\sqlite3\realloc64(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:32395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32395)

  Source: [sqlite3.h:3337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3337) · [sqlite3.c:32395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_26a3861a95beba40).

  **Further reading:** [DevDocs: sqlite3_realloc64](https://devdocs.io/sqlite/c3ref/free) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_realloc64](https://www.sqlite.org/c3ref/free.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\release_memory`](../../docs/core_catalog/bindings/db.lm2#L24865)

  * CAPI3REF: Attempt To Free Heap Memory * * ^The sqlite3_release_memory() interface attempts to free N bytes * of heap memory by deallocating non-essential memory allocations * held by the database library. Memory used to cache database * pages to improve performance is an example of non-essential memory. * ^sqlite3_release_memory() returns the number of bytes actually freed, * which might be more or less than the amount requested. * ^The sqlite3_release_memory() routine is a no-op returning zero * if SQLite is not compiled with [SQLITE_ENABLE_MEMORY_MANAGEMENT]. * * See also: [sqlite3_db_release_memory()]

  **Call shape [`sqlite3_release_memory`](../../docs/core_catalog/bindings/db.lm2#L24865):**

  ```lm2
  db\sql\sqlite3\release_memory(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:31849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-31849)

  Source: [sqlite3.c:31844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31844) · [sqlite3.h:7389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7389)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_6078821d134b391c).

  **Further reading:** [DevDocs: sqlite3_release_memory](https://devdocs.io/sqlite/c3ref/release_memory) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_release_memory](https://www.sqlite.org/c3ref/release_memory.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snprintf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_24d6f413dadf776f)

  **Call form `sqlite3_snprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [sqlite3.c:34294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34294)

  Source: [sqlite3.h:3256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3256)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_24d6f413dadf776f).

  **Further reading:** [DevDocs: sqlite3_snprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_snprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_free`](../../docs/core_catalog/bindings/db.lm2#L29548)

  * Destroy a dynamically allocate sqlite3_str object and all * of its content, all in one call.

  **Call shape [`sqlite3_str_free`](../../docs/core_catalog/bindings/db.lm2#L29548):**

  ```lm2
  db\sql\sqlite3\str_free(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34150)

  Source: [sqlite3.c:34146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34146) · [sqlite3.h:8894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8894)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_67e7d477d35c9e83).

  **Further reading:** [DevDocs: sqlite3_str_free](https://devdocs.io/sqlite/c3ref/str_finish) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_free](https://www.sqlite.org/c3ref/str_finish.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vmprintf`](../../docs/core_catalog/bindings/db.lm2#L25031)

  * Print into memory obtained from sqlite3_malloc(). Omit the internal * %-conversion extensions.

  **Call shape [`sqlite3_vmprintf`](../../docs/core_catalog/bindings/db.lm2#L25031):**

  ```lm2
  db\sql\sqlite3\vmprintf(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34230)

  Source: [sqlite3.c:34226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34226) · [sqlite3.h:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3255)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7a3c58c033aa14f8).

  **Further reading:** [DevDocs: sqlite3_vmprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vmprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L25151)

  * sqlite3_snprintf() works like snprintf() except that it ignores the * current locale settings. This is important for SQLite because we * are not able to use a "," as the decimal point in place of "." as * specified by some locales. * * Oops: The first two arguments of sqlite3_snprintf() are backwards * from the snprintf() standard. Unfortunately, it is too late to change * this without breaking compatibility, so we just have to live with the * mistake. * * sqlite3_vsnprintf() is the varargs version.

  **Call shape [`sqlite3_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L25151):**

  ```lm2
  db\sql\sqlite3\vsnprintf(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34279)

  Source: [sqlite3.c:34266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34266) · [sqlite3.h:3257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3257)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_118ed25e2588b8df).

  **Further reading:** [DevDocs: sqlite3_vsnprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vsnprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### File subsystem and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `zDbName`, `op`, `arg4` | For sqlite3_file_control, arg1 is the connection, zDbName the database, op the control operation and arg4 its data. Mutex methods take a mutex as arg1; sqlite3_sleep takes milliseconds. |

- [`db\sql\file_control`](../../docs/core_catalog/bindings/db.lm2#L26003)

  * CAPI3REF: Low-Level Control Of Database Files * METHOD: sqlite3 * KEYWORDS: {file control} * * ^The [sqlite3_file_control()] interface makes a direct call to the * xFileControl method for the [sqlite3_io_methods] object associated * with a particular database identified by the second argument. ^The * name of the database is "main" for the main database or "temp" for the * TEMP database, or the name that appears after the AS keyword for * databases that are added using the [ATTACH] SQL command. * ^A NULL pointer can be used in place of "main" to refer to the * main database file. * ^The third and fourth parameters to this routine * are passed directly through to the second and third parameters of * the xFileControl method. ^The return value of the xFileControl * method becomes the return value of this routine. * * A few opcodes for [sqlite3_file_control()] are handled directly * by the SQLite core and never invoke the * sqlite3_io_methods.xFileControl method. * ^The [SQLITE_FCNTL_FILE_POINTER] value for the op parameter causes * a pointer to the underlying [sqlite3_file] object to be written into * the space pointed to by the 4th parameter. The * [SQLITE_FCNTL_JOURNAL_POINTER] works similarly except that it returns * the [sqlite3_file] object associated with the journal file instead of * the main database. The [SQLITE_FCNTL_VFS_POINTER] opcode returns * a pointer to the underlying [sqlite3_vfs] object for the file. * The [SQLITE_FCNTL_DATA_VERSION] returns the data version counter * from the pager. * * ^If the second parameter (zDbName) does not match the name of any * open database file, then SQLITE_ERROR is returned. ^This error * code is not remembered and will not be recalled by [sqlite3_errcode()] * or [sqlite3_errmsg()]. The underlying xFileControl method might * also return SQLITE_ERROR. There is no way to distinguish between * an incorrect zDbName and an SQLITE_ERROR return from the underlying * xFileControl method. * * See also: [file control opcodes]

  **Call shape [`sqlite3_file_control`](../../docs/core_catalog/bindings/db.lm2#L26003):**

  ```lm2
  db\sql\sqlite3\file_control(input_arg1 input_zDbName input_op input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192575)

  Source: [sqlite3.c:192572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192572) · [sqlite3.h:8668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8668)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7a475eb64559b47d).

  **Further reading:** [DevDocs: sqlite3_file_control](https://devdocs.io/sqlite/c3ref/file_control) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_file_control](https://www.sqlite.org/c3ref/file_control.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L29208)

  * Obtain the mutex p. If some other thread already has the mutex, block * until it can be obtained.

  **Call shape [`sqlite3_mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L29208):**

  ```lm2
  db\sql\sqlite3\mutex_enter(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:30692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-30692)

  Source: [sqlite3.c:30688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30688) · [sqlite3.h:8509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_525e7e1d3ff5956c).

  **Further reading:** [DevDocs: sqlite3_mutex_enter](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_mutex_enter](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_held`](../../docs/core_catalog/bindings/db.lm2#L29187)

  * CAPI3REF: Mutex Verification Routines * * The sqlite3_mutex_held() and sqlite3_mutex_notheld() routines * are intended for use inside assert() statements. The SQLite core * never uses these routines except inside an assert() and applications * are advised to follow the lead of the core. The SQLite core only * provides implementations for these routines when it is compiled * with the SQLITE_DEBUG flag. External mutex implementations * are only required to provide these routines if SQLITE_DEBUG is * defined and if NDEBUG is not defined. * * These routines should return true if the mutex in their argument * is held or not held, respectively, by the calling thread. * * The implementation is not required to provide versions of these * routines that actually work. If the implementation does not provide working * versions of these routines, it should at least provide stubs that always * return true so that one does not get spurious assertion failures. * * If the argument to sqlite3_mutex_held() is a NULL pointer then * the routine should return 1. This seems counter-intuitive since * clearly the mutex cannot be held if it does not exist. But * the reason the mutex does not exist is because the build is not * using mutexes. And we do not want the assert() containing the * call to sqlite3_mutex_held() to fail, so a non-zero return is * the appropriate thing to do. The sqlite3_mutex_notheld() * interface should also return 1 when given a NULL pointer.

  **Call shape [`sqlite3_mutex_held`](../../docs/core_catalog/bindings/db.lm2#L29187):**

  ```lm2
  db\sql\sqlite3\mutex_held(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:30733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-30733)

  Source: [sqlite3.c:30726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30726) · [sqlite3.h:8591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_33262f6be9ec88ef).

  **Further reading:** [DevDocs: sqlite3_mutex_held](https://devdocs.io/sqlite/c3ref/mutex_held) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_mutex_held](https://www.sqlite.org/c3ref/mutex_held.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L29222)

  * The sqlite3_mutex_leave() routine exits a mutex that was previously * entered by the same thread. The behavior is undefined if the mutex * is not currently entered. If a NULL pointer is passed as an argument * this function is a no-op.

  **Call shape [`sqlite3_mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L29222):**

  ```lm2
  db\sql\sqlite3\mutex_leave(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:30718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-30718)

  Source: [sqlite3.c:30712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30712) · [sqlite3.h:8511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4c739c9ac7f9538e).

  **Further reading:** [DevDocs: sqlite3_mutex_leave](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_mutex_leave](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L29192)

  **Call shape [`sqlite3_mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L29192):**

  ```lm2
  db\sql\sqlite3\mutex_notheld(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:30742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-30742)

  Source: [sqlite3.h:8622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8622) · [sqlite3.c:30742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30742)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f43ff774c78bd957).

  **Further reading:** [DevDocs: sqlite3_mutex_notheld](https://devdocs.io/sqlite/c3ref/mutex_held) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_mutex_notheld](https://www.sqlite.org/c3ref/mutex_held.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_try`](../../docs/core_catalog/bindings/db.lm2#L29199)

  * Obtain the mutex p. If successful, return SQLITE_OK. Otherwise, if another * thread holds the mutex and it cannot be obtained, return SQLITE_BUSY.

  **Call shape [`sqlite3_mutex_try`](../../docs/core_catalog/bindings/db.lm2#L29199):**

  ```lm2
  db\sql\sqlite3\mutex_try(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:30703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-30703)

  Source: [sqlite3.c:30699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30699) · [sqlite3.h:8510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8510)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_9ef1e98e3456d537).

  **Further reading:** [DevDocs: sqlite3_mutex_try](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_mutex_try](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sleep`](../../docs/core_catalog/bindings/db.lm2#L24874)

  * CAPI3REF: Suspend Execution For A Short Time * * The sqlite3_sleep() function causes the current thread to suspend execution * for at least a number of milliseconds specified in its parameter. * * If the operating system does not support sleep requests with * millisecond time resolution, then the time will be rounded up to * the nearest second. The number of milliseconds of sleep actually * requested from the operating system is returned. * * ^SQLite implements this interface by calling the xSleep() * method of the default [sqlite3_vfs] object. If the xSleep() method * of the default VFS is not implemented correctly, or not implemented at * all, then the behavior of sqlite3_sleep() may deviate from the description * in the previous paragraphs. * * If a negative argument is passed to sqlite3_sleep() the results vary by * VFS and operating system. Some system treat a negative argument as an * instruction to sleep forever. Others understand it to mean do not sleep * at all. ^In SQLite version 3.42.0 and later, a negative * argument passed into sqlite3_sleep() is changed to zero before it is relayed * down into the xSleep method of the VFS.

  **Call shape [`sqlite3_sleep`](../../docs/core_catalog/bindings/db.lm2#L24874):**

  ```lm2
  db\sql\sqlite3\sleep(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192546)

  Source: [sqlite3.c:192543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192543) · [sqlite3.h:6840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6840)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b45cd7caf11ab39b).

  **Further reading:** [DevDocs: sqlite3_sleep](https://devdocs.io/sqlite/c3ref/sleep) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_sleep](https://www.sqlite.org/c3ref/sleep.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Preparing, describing and executing queries

| Arguments | Meaning and use |
| --- | --- |
| `handle`, `conn`, `db` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `statement`, `sql`, `pStmt`, `zSql` | SQL text and a prepared statement. SQLite prepare receives nByte bytes, returns the statement through ppStmt and points pzTail at remaining text. |
| `res`, `args`, `nrows`, `nargs`, `result_buf`, `result_len`, `result_is_int`, `pazResult` | Query arguments and result storage: affected-row count, result object or a flat SQLite table with its dimensions. |
| `random` | Prepare flags, row callback and its state; errmsg receives error text. Label names an APR prepared query, and random selects result-row access mode. |

- [`db\sql\PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22775)

  PQdescribePortal Obtain information about a previously created portal

  **Call shape [`PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22775):**

  ```lm2
  db\sql\postgresql_libpq\PQdescribePortal(input_conn input_portal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2491)

  Source: [fe-exec.c:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2481) · [libpq-fe.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_32b4f45076d1bcd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQdescribePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfn`](../../docs/core_catalog/bindings/db.lm2#L23291)

  "Fast path" interface --- not really recommended for application use

  **Call shape [`PQfn`](../../docs/core_catalog/bindings/db.lm2#L23291):**

  ```lm2
  db\sql\postgresql_libpq\PQfn(input_conn input_fnid input_result_buf input_result_len input_result_is_int input_args input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2997)

  Source: [fe-exec.c:2975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2975) · [libpq-fe.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1ed84f44e7849762).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfn](https://www.postgresql.org/docs/18/libpq-fastpath.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22756)

  PQsendDescribePortal Submit a Describe Portal command, but don't wait for it to finish

  **Result:** 1 if successfully submitted
  0 if error (conn->errorMessage is set)

  **Call shape [`PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22756):**

  ```lm2
  db\sql\postgresql_libpq\PQsendDescribePortal(input_conn input_portal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2521)

  Source: [fe-exec.c:2513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2513) · [libpq-fe.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_5769a7bbf6a50c23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendDescribePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L21763)

  apr_dbd_pbquery: query using a prepared statement + binary args

  **Result:** 0 for success or error code

  **Call shape [`apr_dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L21763):**

  ```lm2
  db\sql\apr_util\dbd_pbquery(input_driver input_pool input_handle input_nrows input_statement input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-523)

  Source: [apr_dbd.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L466) · [apr_dbd.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4da9dde6840d4781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L21805)

  apr_dbd_pbselect: select using a prepared statement + binary args

  **Result:** 0 for success or error code

  **Call shape [`apr_dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L21805):**

  ```lm2
  db\sql\apr_util\dbd_pbselect(input_driver input_pool input_handle input_res input_statement input_random input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-532)

  Source: [apr_dbd.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L481) · [apr_dbd.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6758ed56751e4344).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvbquery`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6de3d6ed4849493a)

  apr_dbd_pvbquery: query using a prepared statement + binary args

  **Result:** 0 for success or error code

  **Call form `apr_dbd_pvbquery`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_dbd.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-541)

  Source: [apr_dbd.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L498) · [apr_dbd.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6de3d6ed4849493a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvbselect`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c66a9a5a109a231a)

  apr_dbd_pvbselect: select using a prepared statement + binary args

  **Result:** 0 for success or error code

  **Call form `apr_dbd_pvbselect`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_dbd.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-554)

  Source: [apr_dbd.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L513) · [apr_dbd.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c66a9a5a109a231a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvquery`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6be10522cff7f7dd)

  apr_dbd_pvquery: query using a prepared statement + args

  **Result:** 0 for success or error code

  **Call form `apr_dbd_pvquery`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_dbd.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-496)

  Source: [apr_dbd.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L434) · [apr_dbd.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6be10522cff7f7dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvselect`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dad671ab628af7bd)

  apr_dbd_pvselect: select using a prepared statement + args

  **Result:** 0 for success or error code

  **Call form `apr_dbd_pvselect`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_dbd.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-509)

  Source: [apr_dbd.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L449) · [apr_dbd.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dad671ab628af7bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_select`](../../docs/core_catalog/bindings/db.lm2#L21828)

  apr_dbd_select: execute an SQL query that returns a result set

  **Result:** 0 for success or error code

  **Call shape [`apr_dbd_select`](../../docs/core_catalog/bindings/db.lm2#L21828):**

  ```lm2
  db\sql\apr_util\dbd_select(input_driver input_pool input_handle input_res input_statement input_random)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-314)

  Source: [apr_dbd.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L274) · [apr_dbd.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_62a68b8865d915f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\complete`](../../docs/core_catalog/bindings/db.lm2#L24729)

  * CAPI3REF: Determine If An SQL Statement Is Complete * * These routines are useful during command-line input to determine if the * currently entered text seems to form a complete SQL statement or * if additional input is needed before sending the text into * SQLite for parsing. ^The sqlite3_complete(X) and sqlite3_complete16(X) * routines return 1 if the input string X appears to be a complete SQL * statement. ^A statement is judged to be * complete if it ends with a semicolon token and is not a prefix of a * well-formed CREATE TRIGGER statement. ^Semicolons that are embedded within * string literals or quoted identifier names or comments are not * independent tokens (they are part of the token in which they are * embedded) and thus do not count as a statement terminator. ^Whitespace * and comments that follow the final semicolon are ignored. * * ^The sqlite3_complete(X) and sqlite3_complete16(X) routines return 0 * if the statement is incomplete. ^If a memory allocation fails, then * SQLITE_NOMEM is returned. * * The [sqlite3_incomplete(X)] routine is similar to [sqlite3_complete(X)] * except that sqlite3_incomplete(X) returns SQLITE_OK if the input X is * complete, SQLITE_EMPTY if input X consists entirely of whitespace and/or * comments, SQLITE_MISUSE if X is a NULL pointer, and some other non-zero * value if X is incomplete. The non-zero return from * sqlite3_incomplete(X) contains additional information about what is * needed to complete the input X. See the header comment on the * implemenation of the sqlite3_incomplete() routine for a full description * of its non-zero return values. The sqlite3_incomplete(X) interface * is only available for UTF-8 text. * * ^None of these routines do a full parse the SQL statements and thus * will not detect syntactically incorrect SQL. They only determine if * input text has properly terminated comments, string literals, and * quoted identifiers, and if the statement ends with a semicolon. * * ^(If SQLite has not been initialized using [sqlite3_initialize()] prior * to invoking sqlite3_complete16() then sqlite3_initialize() is invoked * automatically by sqlite3_complete16(). If that initialization fails, * then the return value from sqlite3_complete16() will be non-zero * regardless of whether or not the input SQL is complete.)^ * * The X input to [sqlite3_complete(X)] and [sqlite3_incomplete(X)] * must be a zero-terminated UTF-8 string. * * The input to [sqlite3_complete16()] must be a zero-terminated * UTF-16 string in native byte order.

  **Call shape [`sqlite3_complete`](../../docs/core_catalog/bindings/db.lm2#L24729):**

  ```lm2
  db\sql\sqlite3\complete(input_sql)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:188223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188223)

  Source: [sqlite3.h:2957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2957) · [sqlite3.h:3005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3005)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a5057cd117b3f1fc).

  **Further reading:** [DevDocs: sqlite3_complete](https://devdocs.io/sqlite/c3ref/complete) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_complete](https://www.sqlite.org/c3ref/complete.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\complete16`](../../docs/core_catalog/bindings/db.lm2#L24821)

  * This routine is the same as the sqlite3_complete() routine described * above, except that the parameter is required to be UTF-16 encoded, not * UTF-8.

  **Call shape [`sqlite3_complete16`](../../docs/core_catalog/bindings/db.lm2#L24821):**

  ```lm2
  db\sql\sqlite3\complete16(input_sql)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:188233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188233)

  Source: [sqlite3.c:188228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188228) · [sqlite3.h:3006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3006)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_45f24887f6ed43a0).

  **Further reading:** [DevDocs: sqlite3_complete16](https://devdocs.io/sqlite/c3ref/complete) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_complete16](https://www.sqlite.org/c3ref/complete.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L29501)

  * Return the SQL associated with a prepared statement with * bound parameters expanded. Space to hold the returned string is * obtained from sqlite3_malloc(). The caller is responsible for * freeing the returned string by passing it to sqlite3_free(). * * The SQLITE_TRACE_SIZE_LIMIT puts an upper bound on the size of * expanded bound parameters.

  **Call shape [`sqlite3_expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L29501):**

  ```lm2
  db\sql\sqlite3\expanded_sql(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95505)

  Source: [sqlite3.c:95496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95496) · [sqlite3.h:4731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4731)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_feeaf216fc5af292).

  **Further reading:** [DevDocs: sqlite3_expanded_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_expanded_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\expired`](../../docs/core_catalog/bindings/db.lm2#L29357)

  * Return TRUE (non-zero) of the statement supplied as an argument needs * to be recompiled. A statement needs to be recompiled whenever the * execution environment changes in a way that would alter the program * that sqlite3_prepare() generates. For example, if new functions or * collating sequences are registered or if an authorizer function is * added or changed.

  **Call shape [`sqlite3_expired`](../../docs/core_catalog/bindings/db.lm2#L29357):**

  ```lm2
  db\sql\sqlite3\expired(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93273)

  Source: [sqlite3.c:93265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93265) · [sqlite3.h:6053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_9ef8928b7940590f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\get_table`](../../docs/core_catalog/bindings/db.lm2#L26214)

  * CAPI3REF: Convenience Routines For Running Queries * METHOD: sqlite3 * * This is a legacy interface that is preserved for backwards compatibility. * Use of this interface is not recommended. * * Definition: A result table is a memory data structure created by the * [sqlite3_get_table()] interface. A result table records the * complete query results from one or more queries. * * The table conceptually has a number of rows and columns. But * these numbers are not part of the result table itself. These * numbers are obtained separately. Let N be the number of rows * and M be the number of columns. * * A result table is an array of pointers to zero-terminated UTF-8 strings. * There are (N+1)*M elements in the array. The first M pointers point * to zero-terminated strings that contain the names of the columns. * The remaining entries all point to query results. NULL values result * in NULL pointers. All other values are in their UTF-8 zero-terminated * string representation as returned by [sqlite3_column_text()]. * * A result table might consist of one or more memory allocations. * It is not safe to pass a result table directly to [sqlite3_free()]. * A result table should be deallocated using [sqlite3_free_table()]. * * ^(As an example of the result table format, suppose a query result * is as follows: * * * Name | Age * ----------------------- * Alice | 43 * Bob | 28 * Cindy | 21 * * * There are two columns (M==2) and three rows (N==3). Thus the * result table has 8 entries. Suppose the result table is stored * in an array named azResult. Then azResult holds this content: * * * azResult[0] = "Name"; * azResult[1] = "Age"; * azResult[2] = "Alice"; * azResult[3] = "43"; * azResult[4] = "Bob"; * azResult[5] = "28"; * azResult[6] = "Cindy"; * azResult[7] = "21"; * )^ * * ^The sqlite3_get_table() function evaluates one or more * semicolon-separated SQL statements in the zero-terminated UTF-8 * string of its 2nd parameter and returns a result table to the * pointer given in its 3rd parameter. * * After the application has finished with the result from sqlite3_get_table(), * it must pass the result table pointer to sqlite3_free_table() in order to * release the memory that was malloced. Because of the way the * [sqlite3_malloc()] happens within sqlite3_get_table(), the calling * function must not try to call [sqlite3_free()] directly. Only * [sqlite3_free_table()] is able to release the memory properly and safely. * * The sqlite3_get_table() interface is implemented as a wrapper around * [sqlite3_exec()]. The sqlite3_get_table() routine does not have access * to any internal data structures of SQLite. It uses only the public * interface defined here. As a consequence, errors that occur in the * wrapper layer outside of the internal [sqlite3_exec()] call are not * reflected in subsequent calls to [sqlite3_errcode()] or * [sqlite3_errmsg()].

  **Call shape [`sqlite3_get_table`](../../docs/core_catalog/bindings/db.lm2#L26214):**

  ```lm2
  db\sql\sqlite3\get_table(input_db input_zSql input_pazResult input_pnRow input_pnColumn input_pzErrmsg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:158793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-158793)

  Source: [sqlite3.h:3131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3131) · [sqlite3.h:3204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5e720f9210298225).

  **Further reading:** [DevDocs: sqlite3_get_table](https://devdocs.io/sqlite/c3ref/free_table) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_get_table](https://www.sqlite.org/c3ref/free_table.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\incomplete`](../../docs/core_catalog/bindings/db.lm2#L24742)

  * Return zero if the given SQL string is complete - if all comments, * string and blob literals, and quoted identifiers have been closed and * if the entire string ends with ";" and possibly with ";END;" if the * string is a CREATE TRIGGER statement. A non-zero return indicates * that the string is empty or incomplete. Bits of the return value * indicate what is missing and is needed to close out the statement. * * Special handling is require for CREATE TRIGGER statements. * Whenever the CREATE TRIGGER keywords are seen, the statement * must end with ";END;". * * Let the return code be a value R. R is split up into various * subfields, at byte boundaries: * * R = 0xwwwwwwww00xxyyzz * * In other words, zz is the least significant byte, yy is the next * most significant byte, xx is the third byte, wwwwwwww is the upper * four bytes of the return value. * * zz == SQLITE_OK Input is complete * zz == SQLITE_ERROR Input is incomplete * zz == SQLITE_EMPTY Input contains only whitespace * zz == SQLITE_MISUSE Input is a NULL pointer * zz != 0 New values for zz may be added in the future * * yy == 0x01 Need a semicolon at the end * yy == 0x02 Need "END" and a semicolon * yy == 0x03 Need semicolon, "END", and semicolon * yy != 0 New values for yy may be added in the future * * xx == '\'' Incomplete string or blob literal * xx == '"' Incomplete quoted identifier * xx == '`' Incompelte MySQL-style quoted identifier * xx == ']' Incomplete SQLServer-style quoted identifer * xx == '-' Incomplete SQL-style comment * xx == '/' Incomplete C-style comment * xx != 0 New values of xx may be added in the future * * wwwwwwww Interpret as a signed integer, the number * of unmatched "(". Negative means there are * more ")" and "(". * * ((R>>24)&0xff)!=0 New uses for the 4th byte may be added * in the future * * This implementation uses a state machine with 8 states: * * (0) NOTHING We have not yet seen a non-whitespace character. * * (1) START At the beginning or end of an SQL statement. This routine * returns 1 if it ends in the START state and 0 if it ends * in any other state. * * (2) NORMAL We are in the middle of statement which ends with a single * semicolon. * * (3) EXPLAIN The keyword EXPLAIN has been seen at the beginning of * a statement. * * (4) CREATE The keyword CREATE has been seen at the beginning of a * statement, possibly preceded by EXPLAIN and/or followed by * TEMP or TEMPORARY * * (5) TRIGGER We are in the middle of a trigger definition that must be * ended by a semicolon, the keyword END, and another semicolon. * * (6) SEMI We've seen the first semicolon in the ";END;" that occurs at * the end of a trigger definition. * * (7) END We've seen the ";END" of the ";END;" that occurs at the end * of a trigger definition. * * Transitions between states above are determined by tokens extracted * from the input. The following tokens are significant: * * (0) tkSEMI A semicolon. * (1) tkWS Whitespace. * (2) tkOTHER Any other SQL token. * (3) tkEXPLAIN The "explain" keyword. * (4) tkCREATE The "create" keyword. * (5) tkTEMP The "temp" or "temporary" keyword. * (6) tkTRIGGER The "trigger" keyword. * (7) tkEND The "end" keyword. * * Whitespace never causes a state transition and is always ignored. * This means that a SQL string of all whitespace is invalid. * * If we compile with SQLITE_OMIT_TRIGGER, all of the computation needed * to recognize the end of a trigger can be omitted. All we have to do * is look for a semicolon that is not part of an string or comment.

  **Call shape [`sqlite3_incomplete`](../../docs/core_catalog/bindings/db.lm2#L24742):**

  ```lm2
  db\sql\sqlite3\incomplete(input_sql)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:188025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188025)

  Source: [sqlite3.c:187932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L187932) · [sqlite3.h:3007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_bf38139f7645ccb5).

  **Further reading:** [DevDocs: sqlite3_incomplete](https://devdocs.io/sqlite/c3ref/complete) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_incomplete](https://www.sqlite.org/c3ref/complete.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L29414)

  * Return the normalized SQL associated with a prepared statement.

  **Call shape [`sqlite3_normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L29414):**

  ```lm2
  db\sql\sqlite3\normalized_sql(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95525)

  Source: [sqlite3.c:95522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95522) · [sqlite3.h:4733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4733)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_9915dad03d3c7fbb).

  **Further reading:** [DevDocs: sqlite3_normalized_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_normalized_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sql`](../../docs/core_catalog/bindings/db.lm2#L29424)

  * CAPI3REF: Retrieving Statement SQL * METHOD: sqlite3_stmt * * ^The sqlite3_sql(P) interface returns a pointer to a copy of the UTF-8 * SQL text used to create [prepared statement] P if P was * created by [sqlite3_prepare_v2()], [sqlite3_prepare_v3()], * [sqlite3_prepare16_v2()], or [sqlite3_prepare16_v3()]. * ^The sqlite3_expanded_sql(P) interface returns a pointer to a UTF-8 * string containing the SQL text of prepared statement P with * [bound parameters] expanded. * ^The sqlite3_normalized_sql(P) interface returns a pointer to a UTF-8 * string containing the normalized SQL text of prepared statement P. The * semantics used to normalize a SQL statement are unspecified and subject * to change. At a minimum, literal values will be replaced with suitable * placeholders. * * ^(For example, if a prepared statement is created using the SQL * text "SELECT $abc,:xyz" and if parameter $abc is bound to integer 2345 * and parameter :xyz is unbound, then sqlite3_sql() will return * the original string, "SELECT $abc,:xyz" but sqlite3_expanded_sql() * will return "SELECT 2345,NULL".)^ * * ^The sqlite3_expanded_sql() interface returns NULL if insufficient memory * is available to hold the result, or if the result would exceed the * maximum string length determined by the [SQLITE_LIMIT_LENGTH]. * * ^The [SQLITE_TRACE_SIZE_LIMIT] compile-time option limits the size of * bound parameter expansions. ^The [SQLITE_OMIT_TRACE] compile-time * option causes sqlite3_expanded_sql() to always return NULL. * * ^The strings returned by sqlite3_sql(P) and sqlite3_normalized_sql(P) * are managed by SQLite and are automatically freed when the prepared * statement is finalized. * ^The string returned by sqlite3_expanded_sql(P), on the other hand, * is obtained from [sqlite3_malloc()] and must be freed by the application * by passing it to [sqlite3_free()]. * * ^The sqlite3_normalized_sql() interface is only available if * the [SQLITE_ENABLE_NORMALIZE] compile-time option is defined.

  **Call shape [`sqlite3_sql`](../../docs/core_catalog/bindings/db.lm2#L29424):**

  ```lm2
  db\sql\sqlite3\sql(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95491)

  Source: [sqlite3.c:95488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95488) · [sqlite3.h:4689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4689)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_63ca093592dff3fb).

  **Further reading:** [DevDocs: sqlite3_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### String buffers, encodings and output

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `encoding`, `s`, `N`, `arg2`, `arg3`, `zIn`, `zFormat` | A string/builder and a format/pattern. In sqlite3_str_append, arg1 is the builder, zIn the appended bytes and N their count; glob/like receives a pattern and tested string. |
| `res`, `fout`, `fp`, `fillAlign`, `fieldSep`, `printHeader`, `quiet`, `colWidth` | A query result, output file stream and tabular-print settings: separator, header and column width. |

- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L23713)

  really old printing routines

  **Call shape [`PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L23713):**

  ```lm2
  db\sql\postgresql_libpq\PQdisplayTuples(input_res input_fp input_fillAlign input_fieldSep input_printHeader input_quiet)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-print.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-605)

  Source: [libpq-fe.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L668) · [libpq-fe.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L671)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_edd8067cef09edd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L22431)

  Determine display length of multibyte encoded char at *s

  **Call shape [`PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L22431):**

  ```lm2
  db\sql\postgresql_libpq\PQdsplen(input_s input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-misc.c:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1420)

  Source: [fe-misc.c:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1415) · [libpq-fe.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L724)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_05556c4ba271a7d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L23757)

  Get encoding id from environment variable PGCLIENTENCODING

  **Call shape [`PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L23757):**

  ```lm2
  db\sql\postgresql_libpq\PQenv2encoding()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [fe-misc.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1429)

  Source: [fe-misc.c:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1425) · [libpq-fe.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L727)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_420d04f9146dce18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmblen`](../../docs/core_catalog/bindings/db.lm2#L22438)

  Determine length of multibyte encoded char at *s

  **Call shape [`PQmblen`](../../docs/core_catalog/bindings/db.lm2#L22438):**

  ```lm2
  db\sql\postgresql_libpq\PQmblen(input_s input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-misc.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1399)

  Source: [fe-misc.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1393) · [libpq-fe.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L718)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_167abcbd36f69441).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L22445)

  Same, but not more than the distance to the end of string s

  **Call shape [`PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L22445):**

  ```lm2
  db\sql\postgresql_libpq\PQmblenBounded(input_s input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-misc.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1410)

  Source: [fe-misc.c:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1404) · [libpq-fe.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L721)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_4f8444466ea33269).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprint`](../../docs/core_catalog/bindings/db.lm2#L22518)

  === in fe-print.c ===

  **Call shape [`PQprint`](../../docs/core_catalog/bindings/db.lm2#L22518):**

  ```lm2
  db\sql\postgresql_libpq\PQprint(input_fout input_res input_po)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-print.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-69)

  Source: [fe-print.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L55) · [libpq-fe.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_2014a73354f65f9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprint](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L23730)

  **Call shape [`PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L23730):**

  ```lm2
  db\sql\postgresql_libpq\PQprintTuples(input_res input_fout input_PrintAttNames input_TerseOutput input_colWidth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-print.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-702)

  Source: [libpq-fe.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L678) · [fe-print.c:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_de477fb6bc7fe76f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L22294)

  === in encnames.c ===

  **Call shape [`pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L22294):**

  ```lm2
  db\sql\postgresql_libpq\pg_char_to_encoding(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [encnames.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-552)

  Source: [encnames.c:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/common/encnames.c#L546) · [libpq-fe.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_b00b64568a124534).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L22367)

  **Call shape [`pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L22367):**

  ```lm2
  db\sql\postgresql_libpq\pg_encoding_to_char(input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [encnames.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-590)

  Source: [libpq-fe.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L822)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_8efc0e1eb3dfa629).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L22358)

  **Call shape [`pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L22358):**

  ```lm2
  db\sql\postgresql_libpq\pg_valid_server_encoding_id(input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [encnames.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-516)

  Source: [libpq-fe.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L823)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_3db551cead9666fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\str_append`](../../docs/core_catalog/bindings/db.lm2#L28330)

  * Append N bytes of text from z to the StrAccum object. Increase the * size of the memory allocation for StrAccum if necessary.

  **Call shape [`sqlite3_str_append`](../../docs/core_catalog/bindings/db.lm2#L28330):**

  ```lm2
  db\sql\sqlite3\str_append(input_arg1 input_zIn input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34029)

  Source: [sqlite3.c:34025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34025) · [sqlite3.h:8968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8968)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ad943f5f079f01b0).

  **Further reading:** [DevDocs: sqlite3_str_append](https://devdocs.io/sqlite/c3ref/str_append) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_append](https://www.sqlite.org/c3ref/str_append.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendall`](../../docs/core_catalog/bindings/db.lm2#L28315)

  * Append the complete text of zero-terminated string z[] to the p string.

  **Call shape [`sqlite3_str_appendall`](../../docs/core_catalog/bindings/db.lm2#L28315):**

  ```lm2
  db\sql\sqlite3\str_appendall(input_arg1 input_zIn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34060)

  Source: [sqlite3.c:34057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34057) · [sqlite3.h:8969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_1dc886e4920d8459).

  **Further reading:** [DevDocs: sqlite3_str_appendall](https://devdocs.io/sqlite/c3ref/str_append) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_appendall](https://www.sqlite.org/c3ref/str_append.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L28369)

  * Append N copies of character c to the given string buffer.

  **Call shape [`sqlite3_str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L28369):**

  ```lm2
  db\sql\sqlite3\str_appendchar(input_arg1 input_N input_C)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:33993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-33993)

  Source: [sqlite3.c:33990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L33990) · [sqlite3.h:8970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8970)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_9cd9a5b19e181814).

  **Further reading:** [DevDocs: sqlite3_str_appendchar](https://devdocs.io/sqlite/c3ref/str_append) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_appendchar](https://www.sqlite.org/c3ref/str_append.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_06b177fcd89cf251)

  * CAPI3REF: Add Content To A Dynamic String * METHOD: sqlite3_str * * These interfaces add or remove content to an sqlite3_str object * previously obtained from [sqlite3_str_new()]. * * ^The [sqlite3_str_appendf(X,F,...)] and * [sqlite3_str_vappendf(X,F,V)] interfaces uses the [built-in printf] * functionality of SQLite to append formatted text onto the end of * [sqlite3_str] object X. * * ^The [sqlite3_str_append(X,S,N)] method appends exactly N bytes from string S * onto the end of the [sqlite3_str] object X. N must be non-negative. * S must contain at least N non-zero bytes of content. To append a * zero-terminated string in its entirety, use the [sqlite3_str_appendall()] * method instead. * * ^The [sqlite3_str_appendall(X,S)] method appends the complete content of * zero-terminated string S onto the end of [sqlite3_str] object X. * * ^The [sqlite3_str_appendchar(X,N,C)] method appends N copies of the * single-byte character C onto the end of [sqlite3_str] object X. * ^This method can be used, for example, to add whitespace indentation. * * ^The [sqlite3_str_reset(X)] method resets the string under construction * inside [sqlite3_str] object X back to zero bytes in length. * * ^The [sqlite3_str_truncate(X,N)] method changes the length of the string * under construction to be N bytes or less. This routine is a no-op if * N is negative or if the string is already N bytes or smaller in size. * * These methods do not return a result code. ^If an error occurs, that fact * is recorded in the [sqlite3_str] object and can be recovered by a * subsequent call to [sqlite3_str_errcode(X)].

  **Call form `sqlite3_str_appendf`:** variadic arguments require a finite typed specialization

  **C implementation:** [sqlite3.c:34390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34390)

  Source: [sqlite3.h:8930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8930) · [sqlite3.h:8966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8966)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_06b177fcd89cf251).

  **Further reading:** [DevDocs: sqlite3_str_appendf](https://devdocs.io/sqlite/c3ref/str_append) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_appendf](https://www.sqlite.org/c3ref/str_append.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_finish`](../../docs/core_catalog/bindings/db.lm2#L29533)

  * CAPI3REF: Finalize A Dynamic String * DESTRUCTOR: sqlite3_str * * ^The [sqlite3_str_finish(X)] interface destroys the sqlite3_str object X * and returns a pointer to a memory buffer obtained from [sqlite3_malloc64()] * that contains the constructed string. The calling application should * pass the returned value to [sqlite3_free()] to avoid a memory leak. * ^The [sqlite3_str_finish(X)] interface may return a NULL pointer if any * errors were encountered during construction of the string. ^The * [sqlite3_str_finish(X)] interface might also return a NULL pointer if the * string in [sqlite3_str] object X is zero bytes long. * * ^The [sqlite3_str_free(X)] interface destroys both the sqlite3_str object * X and the string content it contains. Calling sqlite3_str_free(X) is * the equivalent of calling [sqlite3_free](sqlite3_str_finish(X)).

  **Call shape [`sqlite3_str_finish`](../../docs/core_catalog/bindings/db.lm2#L29533):**

  ```lm2
  db\sql\sqlite3\str_finish(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34095)

  Source: [sqlite3.c:34093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34093) · [sqlite3.h:8876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_dbb08f54fc5762e7).

  **Further reading:** [DevDocs: sqlite3_str_finish](https://devdocs.io/sqlite/c3ref/str_finish) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_finish](https://www.sqlite.org/c3ref/str_finish.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_length`](../../docs/core_catalog/bindings/db.lm2#L29520)

  Return the current length of p in bytes

  **Call shape [`sqlite3_str_length`](../../docs/core_catalog/bindings/db.lm2#L29520):**

  ```lm2
  db\sql\sqlite3\str_length(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34112)

  Source: [sqlite3.c:34111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34111) · [sqlite3.h:9004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9004)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3608b178d2c569a1).

  **Further reading:** [DevDocs: sqlite3_str_length](https://devdocs.io/sqlite/c3ref/str_errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_length](https://www.sqlite.org/c3ref/str_errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_new`](../../docs/core_catalog/bindings/db.lm2#L28941)

  * CAPI3REF: Create A New Dynamic String Object * CONSTRUCTOR: sqlite3_str * * ^The [sqlite3_str_new(D)] interface allocates and initializes * a new [sqlite3_str] object. To avoid memory leaks, the object returned by * [sqlite3_str_new()] must be freed by a subsequent call to * [sqlite3_str_finish(X)]. * * ^The [sqlite3_str_new(D)] interface always returns a pointer to a * valid [sqlite3_str] object, though in the event of an out-of-memory * error the returned object might be a special singleton that will * silently reject new text, always return SQLITE_NOMEM from * [sqlite3_str_errcode()], always return 0 for * [sqlite3_str_length()], and always return NULL from * [sqlite3_str_finish(X)]. It is always safe to use the value * returned by [sqlite3_str_new(D)] as the sqlite3_str parameter * to any of the other [sqlite3_str] methods. * * The D parameter to [sqlite3_str_new(D)] may be NULL. If the * D parameter in [sqlite3_str_new(D)] is not NULL, then the maximum * length of the string contained in the [sqlite3_str] object will be * the value set for [sqlite3_limit](D,[SQLITE_LIMIT_LENGTH]) instead * of [SQLITE_MAX_LENGTH].

  **Call shape [`sqlite3_str_new`](../../docs/core_catalog/bindings/db.lm2#L28941):**

  ```lm2
  db\sql\sqlite3\str_new(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34182)

  Source: [sqlite3.c:34181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34181) · [sqlite3.h:8849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8849)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7f65c1ee63409164).

  **Further reading:** [DevDocs: sqlite3_str_new](https://devdocs.io/sqlite/c3ref/str_new) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_new](https://www.sqlite.org/c3ref/str_new.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_truncate`](../../docs/core_catalog/bindings/db.lm2#L28355)

  Truncate the text of the string to be no more than N bytes.

  **Call shape [`sqlite3_str_truncate`](../../docs/core_catalog/bindings/db.lm2#L28355):**

  ```lm2
  db\sql\sqlite3\str_truncate(input_arg1 input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34117)

  Source: [sqlite3.c:34116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34116) · [sqlite3.h:8972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ee1d2526dd9feec2).

  **Further reading:** [DevDocs: sqlite3_str_truncate](https://devdocs.io/sqlite/c3ref/str_append) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_truncate](https://www.sqlite.org/c3ref/str_append.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L28343)

  **Call shape [`sqlite3_str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L28343):**

  ```lm2
  db\sql\sqlite3\str_vappendf(input_arg1 input_zFormat input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:32937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32937)

  Source: [sqlite3.h:8967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8967) · [sqlite3.c:32938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32938)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_641e25bec56e7658).

  **Further reading:** [DevDocs: sqlite3_str_vappendf](https://devdocs.io/sqlite/c3ref/str_append) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_vappendf](https://www.sqlite.org/c3ref/str_append.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strglob`](../../docs/core_catalog/bindings/db.lm2#L24754)

  * CAPI3REF: String Globbing

  **Call shape [`sqlite3_strglob`](../../docs/core_catalog/bindings/db.lm2#L24754):**

  ```lm2
  db\sql\sqlite3\strglob(input_zGlob input_zStr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:135138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-135138)

  Source: [sqlite3.c:135134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L135134) · [sqlite3.h:9980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9980)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_20ad0f89442680c7).

  **Further reading:** [DevDocs: sqlite3_strglob](https://devdocs.io/sqlite/c3ref/strglob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_strglob](https://www.sqlite.org/c3ref/strglob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stricmp`](../../docs/core_catalog/bindings/db.lm2#L24703)

  * CAPI3REF: String Comparison * * ^The [sqlite3_stricmp()] and [sqlite3_strnicmp()] APIs allow applications * and extensions to compare the contents of two buffers containing UTF-8 * strings in a case-independent fashion, using the same definition of "case * independence" that SQLite uses internally when comparing identifiers.

  **Call shape [`sqlite3_stricmp`](../../docs/core_catalog/bindings/db.lm2#L24703):**

  ```lm2
  db\sql\sqlite3\stricmp(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:37250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-37250)

  Source: [sqlite3.c:37240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L37240) · [sqlite3.h:9969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3e40f2f0ada8ddf6).

  **Further reading:** [DevDocs: sqlite3_stricmp](https://devdocs.io/sqlite/c3ref/stricmp) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_stricmp](https://www.sqlite.org/c3ref/stricmp.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strlike`](../../docs/core_catalog/bindings/db.lm2#L24973)

  * CAPI3REF: String LIKE Matching

  **Call shape [`sqlite3_strlike`](../../docs/core_catalog/bindings/db.lm2#L24973):**

  ```lm2
  db\sql\sqlite3\strlike(input_zGlob input_zStr input_cEsc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:135152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-135152)

  Source: [sqlite3.c:135148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L135148) · [sqlite3.h:9997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9997)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ea04d06b8b29dfa3).

  **Further reading:** [DevDocs: sqlite3_strlike](https://devdocs.io/sqlite/c3ref/strlike) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_strlike](https://www.sqlite.org/c3ref/strlike.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strnicmp`](../../docs/core_catalog/bindings/db.lm2#L24958)

  **Call shape [`sqlite3_strnicmp`](../../docs/core_catalog/bindings/db.lm2#L24958):**

  ```lm2
  db\sql\sqlite3\strnicmp(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:37277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-37277)

  Source: [sqlite3.h:9978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9978) · [sqlite3.c:37277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L37277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_2841b43ff93c2bf7).

  **Further reading:** [DevDocs: sqlite3_strnicmp](https://devdocs.io/sqlite/c3ref/stricmp) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_strnicmp](https://www.sqlite.org/c3ref/stricmp.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

<a id="example-capi_167abcbd36f69441"></a>
#### Call template: `db\sql\PQmblen`

Measure the UTF-8 byte length of the euro sign at the start of an admitted string.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: s
        int: encoding
        return: int
        run:
            return: db\sql\PQmblen(s encoding)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `s` | A readable NUL-terminated UTF-8 string beginning with bytes E2 82 AC for U+20AC. |
| `encoding` | `6` — The pinned PostgreSQL encoding identifier PG_UTF8. |

Conditions of this example:

- Supply a valid complete UTF-8 character. PQmblen is a length helper, not a complete string validator.
- The helper borrows the input string and retains no pointer.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2#L53) · [LMX test](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2#L67)

Test execution status: `NOT_RUN`.

### Callbacks, user data and tracing

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db` | The open database connection on which the operation runs. |
| `proc`, `data`, `hook`, `xPreUpdate`, `xProfile`, `xAuth`, `xTrace`, `xCallback` | An event handler and its user state. The callback receives update, authorization, tracing or unlock information according to the selected hook. |
| `arg1`, `arg3`, `arg2`, `arg4`, `N`, `flags`, `uMask`, `debug_port` | In SQLite hook operations, arg1 is the connection and later positions hold a callback and its state. flags/uMask selects events; N sets the progress-handler interval. |

- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22381)

  **Call shape [`PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22381):**

  ```lm2
  db\sql\postgresql_libpq\PQdefaultAuthDataHook(input_type input_conn input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-auth.c:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1603)

  Source: [libpq-fe.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L817)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_fa7bfa6a51611c31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L23510)

  Gets the PGconn instance data for the provided proc.

  **Call shape [`PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L23510):**

  ```lm2
  db\sql\postgresql_libpq\PQinstanceData(input_conn input_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libpq-events.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-121)

  Source: [libpq-events.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L117) · [libpq-events.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_93f307338fee5218).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L24043)

  LISTEN/NOTIFY support

  **Upstream usage excerpt:**

  ```c
          exit_nicely(conn);
  }

  /* Now check for input */
  PQconsumeInput(conn);
  while ((notify = PQnotifies(conn)) != NULL)
  {
          fprintf(stderr,
                          "ASYNC NOTIFY of '%s' received from backend PID %d\n",
                          notify->relname, notify->be_pid);
          PQfreemem(notify);
          nnotifies++;
          PQconsumeInput(conn);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и четыре NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

  **Call shape [`PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L24043):**

  ```lm2
  db\sql\postgresql_libpq\PQnotifies(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2684)

  Source: [fe-exec.c:2670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2670) · [libpq-fe.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L543)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1c54b57dc0028e9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnotifies](https://www.postgresql.org/docs/18/libpq-notify.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L22631)

  Registers an event proc with the given PGconn.

  **Call shape [`PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L22631):**

  ```lm2
  db\sql\postgresql_libpq\PQregisterEventProc(input_conn input_proc input_name input_passThrough)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libpq-events.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-40)

  Source: [libpq-events.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L21) · [libpq-events.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a6ab7031e747b0a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQregisterEventProc](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22138)

  **Call shape [`PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22138):**

  ```lm2
  db\sql\postgresql_libpq\PQsetAuthDataHook(input_hook)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-auth.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1597)

  Source: [libpq-fe.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_4862c38c91fee26c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L22646)

  Sets the PGconn instance data for the provided proc to data.

  **Call shape [`PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L22646):**

  ```lm2
  db\sql\postgresql_libpq\PQsetInstanceData(input_conn input_proc input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libpq-events.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-98)

  Source: [libpq-events.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L93) · [libpq-events.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_dae8f0e0d686e8d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L23172)

  redact portions of some messages, for testing frameworks

  **Call shape [`PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L23172):**

  ```lm2
  db\sql\postgresql_libpq\PQsetTraceFlags(input_conn input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-trace.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-64)

  Source: [fe-trace.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L62) · [libpq-fe.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1c5cd23286110e49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetTraceFlags](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQtrace`](../../docs/core_catalog/bindings/db.lm2#L23318)

  === in fe-trace.c ===

  **Call shape [`PQtrace`](../../docs/core_catalog/bindings/db.lm2#L23318):**

  ```lm2
  db\sql\postgresql_libpq\PQtrace(input_conn input_debug_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-trace.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-35)

  Source: [fe-trace.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L33) · [libpq-fe.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_9c441e6a6aa680d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQtrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L24085)

  Disable tracing

  **Call shape [`PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L24085):**

  ```lm2
  db\sql\postgresql_libpq\PQuntrace(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-trace.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-49)

  Source: [fe-trace.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L47) · [libpq-fe.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_b020f1a8a3c32deb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQuntrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26660)

  * CAPI3REF: Function Auxiliary Data * METHOD: sqlite3_context * * These functions may be used by (non-aggregate) SQL functions to * associate auxiliary data with argument values. If the same argument * value is passed to multiple invocations of the same SQL function during * query execution, under some circumstances the associated auxiliary data * might be preserved. An example of where this might be useful is in a * regular-expression matching function. The compiled version of the regular * expression can be stored as auxiliary data associated with the pattern * string. Then as long as the pattern string remains the same, * the compiled regular expression can be reused on multiple * invocations of the same function. * * ^The sqlite3_get_auxdata(C,N) interface returns a pointer to the auxiliary * data associated by the sqlite3_set_auxdata(C,N,P,X) function with the * Nth argument value to the application-defined function. ^N is zero * for the left-most function argument. ^If there is no auxiliary data * associated with the function argument, the sqlite3_get_auxdata(C,N) * interface returns a NULL pointer. * * ^The sqlite3_set_auxdata(C,N,P,X) interface saves P as auxiliary data for the * N-th argument of the application-defined function. ^Subsequent * calls to sqlite3_get_auxdata(C,N) return P from the most recent * sqlite3_set_auxdata(C,N,P,X) call if the auxiliary data is still valid or * NULL if the auxiliary data has been discarded. * ^After each call to sqlite3_set_auxdata(C,N,P,X) where X is not NULL, * SQLite will invoke the destructor function X with parameter P exactly * once, when the auxiliary data is discarded. * SQLite is free to discard the auxiliary data at any time, including: <ul> * <li> ^(when the corresponding function parameter changes)^, or * <li> ^(when [sqlite3_reset()] or [sqlite3_finalize()] is called for the * SQL statement)^, or * <li> ^(when sqlite3_set_auxdata() is invoked again on the same * parameter)^, or * <li> ^(during the original sqlite3_set_auxdata() call when a memory * allocation error occurs.)^ * <li> ^(during the original sqlite3_set_auxdata() call if the function * is evaluated during query planning instead of during query execution, * as sometimes happens with [SQLITE_ENABLE_STAT4].)^ </ul> * * Note the last two bullets in particular. The destructor X in * sqlite3_set_auxdata(C,N,P,X) might be called immediately, before the * sqlite3_set_auxdata() interface even returns. Hence sqlite3_set_auxdata() * should be called near the end of the function implementation and the * function implementation should not make any use of P after * sqlite3_set_auxdata() has been called. Furthermore, a call to * sqlite3_get_auxdata() that occurs immediately after a corresponding call * to sqlite3_set_auxdata() might still return NULL if an out-of-memory * condition occurred during the sqlite3_set_auxdata() call or if the * function is being evaluated during query planning rather than during * query execution. * * ^(In practice, auxiliary data is preserved between function calls for * function parameters that are compile-time constants, including literal * values and [parameters] and expressions composed from the same.)^ * * The value of the N parameter to these interfaces should be non-negative. * Future enhancements may make use of negative N values to define new * kinds of function caching behavior. * * These routines must be called from the same thread in which * the SQL function is running. * * See also: [sqlite3_get_clientdata()] and [sqlite3_set_clientdata()].

  **Call shape [`sqlite3_get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26660):**

  ```lm2
  db\sql\sqlite3\get_auxdata(input_arg1 input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94480)

  Source: [sqlite3.c:94470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94470) · [sqlite3.h:6332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c787e9bf28572eb1).

  **Further reading:** [DevDocs: sqlite3_get_auxdata](https://devdocs.io/sqlite/c3ref/get_auxdata) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_get_auxdata](https://www.sqlite.org/c3ref/get_auxdata.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L25712)

  * CAPI3REF: Database Connection Client Data * METHOD: sqlite3 * * These functions are used to associate one or more named pointers * with a [database connection]. * A call to sqlite3_set_clientdata(D,N,P,X) causes the pointer P * to be attached to [database connection] D using name N. Subsequent * calls to sqlite3_get_clientdata(D,N) will return a copy of pointer P * or a NULL pointer if there were no prior calls to * sqlite3_set_clientdata() with the same values of D and N. * Names are compared using strcmp() and are thus case sensitive. * It returns 0 on success and SQLITE_NOMEM on allocation failure. * * If P and X are both non-NULL, then the destructor X is invoked with * argument P on the first of the following occurrences: * <ul> * <li> An out-of-memory error occurs during the call to * sqlite3_set_clientdata() which attempts to register pointer P. * <li> A subsequent call to sqlite3_set_clientdata(D,N,P,X) is made * with the same D and N parameters. * <li> The database connection closes. SQLite does not make any guarantees * about the order in which destructors are called, only that all * destructors will be called exactly once at some point during the * database connection closing process. * </ul> * * SQLite does not do anything with client data other than invoke * destructors on the client data at the appropriate time. The intended * use for client data is to provide a mechanism for wrapper libraries * to store additional information about an SQLite database connection. * * There is no limit (other than available memory) on the number of different * client data pointers (with different names) that can be attached to a * single database connection. However, the current implementation stores * the content on a linked list. Insert and retrieval performance will * be proportional to the number of entries. The design use case, and * the use case for which the implementation is optimized, is * that an application will store only small number of client data names, * typically just one or two. This interface is not intended to be a * generalized key/value store for thousands or millions of keys. It * will work for that, but performance might be disappointing. * * There is no way to enumerate the client data pointers * associated with a database connection. The N parameter can be thought * of as a secret key such that only code that knows the secret key is able * to access the associated data. * * Security Warning: These interfaces should not be exposed in scripting * languages or in other circumstances where it might be possible for an * attacker to invoke them. Any agent that can invoke these interfaces * can probably also take control of the process. * * Database connection client data is only available for SQLite * version 3.44.0 ([dateof:3.44.0]) and later. * * See also: [sqlite3_set_auxdata()] and [sqlite3_get_auxdata()].

  **Call shape [`sqlite3_get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L25712):**

  ```lm2
  db\sql\sqlite3\get_clientdata(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192272)

  Source: [sqlite3.c:192269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192269) · [sqlite3.h:6402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6402)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_bee6be10fc6ea36e).

  **Further reading:** [DevDocs: sqlite3_get_clientdata](https://devdocs.io/sqlite/c3ref/get_clientdata) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_get_clientdata](https://www.sqlite.org/c3ref/get_clientdata.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L27528)

  * CAPI3REF: The pre-update hook. * METHOD: sqlite3 * * ^These interfaces are only available if SQLite is compiled using the * [SQLITE_ENABLE_PREUPDATE_HOOK] compile-time option. * * ^The [sqlite3_preupdate_hook()] interface registers a callback function * that is invoked prior to each [INSERT], [UPDATE], and [DELETE] operation * on a database table. * ^At most one preupdate hook may be registered at a time on a single * [database connection]; each call to [sqlite3_preupdate_hook()] overrides * the previous setting. * ^The preupdate hook is disabled by invoking [sqlite3_preupdate_hook()] * with a NULL pointer as the second parameter. * ^The third parameter to [sqlite3_preupdate_hook()] is passed through as * the first parameter to callbacks. * * ^The preupdate hook only fires for changes to real database tables; the * preupdate hook is not invoked for changes to [virtual tables] or to * system tables like sqlite_sequence or sqlite_stat1. * * ^The second parameter to the preupdate callback is a pointer to * the [database connection] that registered the preupdate hook. * ^The third parameter to the preupdate callback is one of the constants * [SQLITE_INSERT], [SQLITE_DELETE], or [SQLITE_UPDATE] to identify the * kind of update operation that is about to occur. * ^(The fourth parameter to the preupdate callback is the name of the * database within the database connection that is being modified. This * will be "main" for the main database or "temp" for TEMP tables or * the name given after the AS keyword in the [ATTACH] statement for attached * databases.)^ * ^The fifth parameter to the preupdate callback is the name of the * table that is being modified. * * For an UPDATE or DELETE operation on a [rowid table], the sixth * parameter passed to the preupdate callback is the initial [rowid] of the * row being modified or deleted. For an INSERT operation on a rowid table, * or any operation on a WITHOUT ROWID table, the value of the sixth * parameter is undefined. For an INSERT or UPDATE on a rowid table the * seventh parameter is the final rowid value of the row being inserted * or updated. The value of the seventh parameter passed to the callback * function is not defined for operations on WITHOUT ROWID tables, or for * DELETE operations on rowid tables. * * ^The sqlite3_preupdate_hook(D,C,P) function returns the P argument from * the previous call on the same [database connection] D, or NULL for * the first call on D. * * The [sqlite3_preupdate_old()], [sqlite3_preupdate_new()], * [sqlite3_preupdate_count()], and [sqlite3_preupdate_depth()] interfaces * provide additional information about a preupdate event. These routines * may only be called from within a preupdate callback. Invoking any of * these routines from outside of a preupdate callback or with a * [database connection] pointer that is different from the one supplied * to the preupdate callback results in undefined and probably undesirable * behavior. * * ^The [sqlite3_preupdate_count(D)] interface returns the number of columns * in the row that is being inserted, updated, or deleted. * * ^The [sqlite3_preupdate_old(D,N,P)] interface writes into P a pointer to * a [protected sqlite3_value] that contains the value of the Nth column of * the table row before it is updated. The N parameter must be between 0 * and one less than the number of columns or the behavior will be * undefined. This must only be used within SQLITE_UPDATE and SQLITE_DELETE * preupdate callbacks; if it is used by an SQLITE_INSERT callback then the * behavior is undefined. The [sqlite3_value] that P points to * will be destroyed when the preupdate callback returns. * * ^The [sqlite3_preupdate_new(D,N,P)] interface writes into P a pointer to * a [protected sqlite3_value] that contains the value of the Nth column of * the table row after it is updated. The N parameter must be between 0 * and one less than the number of columns or the behavior will be * undefined. This must only be used within SQLITE_INSERT and SQLITE_UPDATE * preupdate callbacks; if it is used by an SQLITE_DELETE callback then the * behavior is undefined. The [sqlite3_value] that P points to * will be destroyed when the preupdate callback returns. * * ^The [sqlite3_preupdate_depth(D)] interface returns 0 if the preupdate * callback was invoked as a result of a direct insert, update, or delete * operation; or 1 for inserts, updates, or deletes invoked by top-level * triggers; or 2 for changes resulting from triggers called by top-level * triggers; and so forth. * * When the [sqlite3_blob_write()] API is used to update a blob column, * the pre-update hook is invoked with SQLITE_DELETE, because * the new values are not yet available. In this case, when a * callback made with op==SQLITE_DELETE is actually a write using the * sqlite3_blob_write() API, the [sqlite3_preupdate_blobwrite()] returns * the index of the column being written. In other cases, where the * pre-update hook is being invoked for some other reason, including a * regular DELETE, sqlite3_preupdate_blobwrite() returns -1. * * See also: [sqlite3_update_hook()]

  **Call shape [`sqlite3_preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L27528):**

  ```lm2
  db\sql\sqlite3\preupdate_hook(input_db input_xPreUpdate input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190799)

  Source: [sqlite3.h:10890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10890) · [sqlite3.h:10987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10987)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_57b3f46da3dc78fe).

  **Further reading:** [DevDocs: sqlite3_preupdate_hook](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_preupdate_hook](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\profile`](../../docs/core_catalog/bindings/db.lm2#L27543)

  **Call shape [`sqlite3_profile`](../../docs/core_catalog/bindings/db.lm2#L27543):**

  ```lm2
  db\sql\sqlite3\profile(input_arg1 input_xProfile input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190693)

  Source: [sqlite3.h:3611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3611) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_145a7bd014926cf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\progress_handler`](../../docs/core_catalog/bindings/db.lm2#L27160)

  * CAPI3REF: Query Progress Callbacks * METHOD: sqlite3 * * ^The sqlite3_progress_handler(D,N,X,P) interface causes the callback * function X to be invoked periodically during long running calls to * [sqlite3_step()] and [sqlite3_prepare()] and similar for * database connection D. An example use for this * interface is to keep a GUI updated during a large query. * * ^The parameter P is passed through as the only parameter to the * callback function X. ^The parameter N is the approximate number of * [virtual machine instructions] that are evaluated between successive * invocations of the callback X. ^If N is less than one then the progress * handler is disabled. * * ^Only a single progress handler may be defined at one time per * [database connection]; setting a new progress handler cancels the * old one. ^Setting parameter X to NULL disables the progress handler. * ^The progress handler is also disabled by setting N to a value less * than 1. * * ^If the progress callback returns non-zero, the operation is * interrupted. This feature can be used to implement a * "Cancel" button on a GUI progress dialog box. * * The progress handler callback must not do anything that will modify * the database connection that invoked the progress handler. * Note that [sqlite3_prepare_v2()] and [sqlite3_step()] both modify their * database connections for the meaning of "modify" in this paragraph. * * The progress handler callback would originally only be invoked from the * bytecode engine. It still might be invoked during [sqlite3_prepare()] * and similar because those routines might force a reparse of the schema * which involves running the bytecode engine. However, beginning with * SQLite version 3.41.0, the progress handler callback might also be * invoked directly from [sqlite3_prepare()] while analyzing and generating * code for complex queries.

  **Call shape [`sqlite3_progress_handler`](../../docs/core_catalog/bindings/db.lm2#L27160):**

  ```lm2
  db\sql\sqlite3\progress_handler(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190196)

  Source: [sqlite3.c:190191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190191) · [sqlite3.h:3709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3709)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_1dcf9b2523cf7046).

  **Further reading:** [DevDocs: sqlite3_progress_handler](https://devdocs.io/sqlite/c3ref/progress_handler) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_progress_handler](https://www.sqlite.org/c3ref/progress_handler.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L26373)

  * Register a geometry callback named zGeom that can be used as part of an * R-Tree geometry query as follows: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zGeom(... params ...)

  **Call shape [`sqlite3_rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L26373):**

  ```lm2
  db\sql\sqlite3\rtree_geometry_callback(input_db input_zGeom input_xGeom input_pContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:226027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-226027)

  Source: [sqlite3.h:11503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11503) · [sqlite3.h:11509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e38ac8e358bae14f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L27576)

  * CAPI3REF: Compile-Time Authorization Callbacks * METHOD: sqlite3 * KEYWORDS: {authorizer callback} * * ^This routine registers an authorizer callback with a particular * [database connection], supplied in the first argument. * ^The authorizer callback is invoked as SQL statements are being compiled * by [sqlite3_prepare()] or its variants [sqlite3_prepare_v2()], * [sqlite3_prepare_v3()], [sqlite3_prepare16()], [sqlite3_prepare16_v2()], * and [sqlite3_prepare16_v3()]. ^At various * points during the compilation process, as logic is being created * to perform various actions, the authorizer callback is invoked to * see if those actions are allowed. ^The authorizer callback should * return [SQLITE_OK] to allow the action, [SQLITE_IGNORE] to disallow the * specific action but allow the SQL statement to continue to be * compiled, or [SQLITE_DENY] to cause the entire SQL statement to be * rejected with an error. ^If the authorizer callback returns * any value other than [SQLITE_IGNORE], [SQLITE_OK], or [SQLITE_DENY] * then the [sqlite3_prepare_v2()] or equivalent call that triggered * the authorizer will fail with an error message. * * When the callback returns [SQLITE_OK], that means the operation * requested is ok. ^When the callback returns [SQLITE_DENY], the * [sqlite3_prepare_v2()] or equivalent call that triggered the * authorizer will fail with an error message explaining that * access is denied. * * ^The first parameter to the authorizer callback is a copy of the third * parameter to the sqlite3_set_authorizer() interface. ^The second parameter * to the callback is an integer [SQLITE_READ | action code] that specifies * the particular action to be authorized. ^The third through sixth parameters * to the callback are either NULL pointers or zero-terminated strings * that contain additional details about the action to be authorized. * Applications must always be prepared to encounter a NULL pointer in any * of the third through the sixth parameters of the authorization callback. * * ^If the action code is [SQLITE_READ] * and the callback returns [SQLITE_IGNORE] then the * [prepared statement] statement is constructed to substitute * a NULL value in place of the table column that would have * been read if [SQLITE_OK] had been returned. The [SQLITE_IGNORE] * return can be used to deny an untrusted user access to individual * columns of a table. * ^When a table is referenced by a [SELECT] but no column values are * extracted from that table (for example in a query like * "SELECT count(*) FROM tab") then the [SQLITE_READ] authorizer callback * is invoked once for that table with a column name that is an empty string. * ^If the action code is [SQLITE_DELETE] and the callback returns * [SQLITE_IGNORE] then the [DELETE] operation proceeds but the * [truncate optimization] is disabled and all rows are deleted individually. * * An authorizer is used when [sqlite3_prepare | preparing] * SQL statements from an untrusted source, to ensure that the SQL statements * do not try to access data they are not allowed to see, or that they do not * try to execute malicious statements that damage the database. For * example, an application may allow a user to enter arbitrary * SQL queries for evaluation by a database. But the application does * not want the user to be able to make arbitrary changes to the * database. An authorizer could then be put in place while the * user-entered SQL is being [sqlite3_prepare | prepared] that * disallows everything except [SELECT] statements. * * Applications that need to process SQL from untrusted sources * might also consider lowering resource limits using [sqlite3_limit()] * and limiting database size using the [max_page_count] [PRAGMA] * in addition to using an authorizer. * * ^(Only a single authorizer can be in place on a database connection * at a time. Each call to sqlite3_set_authorizer overrides the * previous call.)^ ^Disable the authorizer by installing a NULL callback. * The authorizer is disabled by default. * * <h3>Limitations And Caveats</h3><ul> * * <li>The authorizer callback must not do anything that will modify * the database connection that invoked the authorizer callback. * Note that [sqlite3_prepare_v2()] and [sqlite3_step()] both modify their * database connections for the meaning of "modify" in this paragraph. * * <li>^When [sqlite3_prepare_v2()] is used to prepare a statement, the * statement might be re-prepared during [sqlite3_step()] due to a * schema change. Hence, the application should ensure that the * correct authorizer callback remains in place during the [sqlite3_step()]. * * <li>^The authorizer callback is invoked only during * [sqlite3_prepare()] or its variants. Authorization is not * performed during statement evaluation in [sqlite3_step()], unless * as stated in the previous paragraph, sqlite3_step() invokes * sqlite3_prepare_v2() to reprepare a statement after a schema change. * * <li>Authorizer callbacks for the expressions of a * [generated column] are invoked when the schema is parsed (and specifically * when the [CREATE TABLE] statement that contains the generated column is * parsed) not when the generated column is used in a DML statement. * This is deliberate, as one of the purposes of generated columns * is to give schema designers the ability to provide gated access * to privileged columns and/or functions. * * </ul>

  **Call shape [`sqlite3_set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L27576):**

  ```lm2
  db\sql\sqlite3\set_authorizer(input_arg1 input_xAuth input_pUserData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:126569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-126569)

  Source: [sqlite3.c:126524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L126524) · [sqlite3.h:3390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3390)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a63dd1bfb65d2ed0).

  **Further reading:** [DevDocs: sqlite3_set_authorizer](https://devdocs.io/sqlite/c3ref/set_authorizer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_set_authorizer](https://www.sqlite.org/c3ref/set_authorizer.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26725)

  * Set the auxiliary data pointer and delete function, for the iArg'th * argument to the user-function defined by pCtx. Any previous value is * deleted by calling the delete function specified when it was set. * * The left-most argument is 0. * * Undocumented behavior: If iArg is negative then make the data available * to all functions within the current prepared statement using iArg as an * access code.

  **Call shape [`sqlite3_set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26725):**

  ```lm2
  db\sql\sqlite3\set_auxdata(input_arg1 input_N input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94511)

  Source: [sqlite3.c:94500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94500) · [sqlite3.h:6400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_11a921a8d8fe752e).

  **Further reading:** [DevDocs: sqlite3_set_auxdata](https://devdocs.io/sqlite/c3ref/get_auxdata) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_set_auxdata](https://www.sqlite.org/c3ref/get_auxdata.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L26153)

  **Call shape [`sqlite3_set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L26153):**

  ```lm2
  db\sql\sqlite3\set_clientdata(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192295)

  Source: [sqlite3.h:6461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6461) · [sqlite3.c:192296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_56147eb3200577f2).

  **Further reading:** [DevDocs: sqlite3_set_clientdata](https://devdocs.io/sqlite/c3ref/get_clientdata) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_set_clientdata](https://www.sqlite.org/c3ref/get_clientdata.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\trace`](../../docs/core_catalog/bindings/db.lm2#L27595)

  * CAPI3REF: Deprecated Tracing And Profiling Functions * DEPRECATED * * These routines are deprecated. Use the [sqlite3_trace_v2()] interface * instead of the routines described here. * * These routines register callback functions that can be used for * tracing and profiling the execution of SQL statements. * * ^The callback function registered by sqlite3_trace() is invoked at * various times when an SQL statement is being run by [sqlite3_step()]. * ^The sqlite3_trace() callback is invoked with a UTF-8 rendering of the * SQL statement text as the statement first begins executing. * ^(Additional sqlite3_trace() callbacks might occur * as each triggered subprogram is entered. The callbacks for triggers * contain a UTF-8 SQL comment that identifies the trigger.)^ * * The [SQLITE_TRACE_SIZE_LIMIT] compile-time option can be used to limit * the length of [bound parameter] expansion in the output of sqlite3_trace(). * * ^The callback function registered by sqlite3_profile() is invoked * as each SQL statement finishes. ^The profile callback contains * the original statement text and an estimate of wall-clock time * of how long that statement took to run. ^The profile callback * time is in units of nanoseconds, however the current implementation * is only capable of millisecond resolution so the six least significant * digits in the time are meaningless. Future versions of SQLite * might provide greater resolution on the profiler callback. Invoking * either [sqlite3_trace()] or [sqlite3_trace_v2()] will cancel the * profile callback.

  **Call shape [`sqlite3_trace`](../../docs/core_catalog/bindings/db.lm2#L27595):**

  ```lm2
  db\sql\sqlite3\trace(input_arg1 input_xTrace input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190642)

  Source: [sqlite3.c:190633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190633) · [sqlite3.h:3577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3577)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_2f75708a205ba65e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\trace_v2`](../../docs/core_catalog/bindings/db.lm2#L28389)

  * CAPI3REF: SQL Trace Hook * METHOD: sqlite3 * * ^The sqlite3_trace_v2(D,M,X,P) interface registers a trace callback * function X against [database connection] D, using property mask M * and context pointer P. ^If the X callback is * NULL or if the M mask is zero, then tracing is disabled. The * M argument should be the bitwise OR-ed combination of * zero or more [SQLITE_TRACE] constants. * * ^Each call to either sqlite3_trace(D,X,P) or sqlite3_trace_v2(D,M,X,P) * overrides (cancels) all prior calls to sqlite3_trace(D,X,P) or * sqlite3_trace_v2(D,M,X,P) for the [database connection] D. Each * database connection may have at most one trace callback. * * ^The X callback is invoked whenever any of the events identified by * mask M occur. ^The integer return value from the callback is currently * ignored, though this may change in future releases. Callback * implementations should return zero to ensure future compatibility. * * ^A trace callback is invoked with four arguments: callback(T,C,P,X). * ^The T argument is one of the [SQLITE_TRACE] * constants to indicate why the callback was invoked. * ^The C argument is a copy of the context pointer. * The P and X arguments are pointers whose meanings depend on T. * * The sqlite3_trace_v2() interface is intended to replace the legacy * interfaces [sqlite3_trace()] and [sqlite3_profile()], both of which * are deprecated.

  **Call shape [`sqlite3_trace_v2`](../../docs/core_catalog/bindings/db.lm2#L28389):**

  ```lm2
  db\sql\sqlite3\trace_v2(input_arg1 input_uMask input_xCallback input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190663)

  Source: [sqlite3.h:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3671) · [sqlite3.h:3702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3702)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_81c77d997f16dfd1).

  **Further reading:** [DevDocs: sqlite3_trace_v2](https://devdocs.io/sqlite/c3ref/trace_v2) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_trace_v2](https://www.sqlite.org/c3ref/trace_v2.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L27613)

  * CAPI3REF: Unlock Notification * METHOD: sqlite3 * * ^When running in shared-cache mode, a database operation may fail with * an [SQLITE_LOCKED] error if the required locks on the shared-cache or * individual tables within the shared-cache cannot be obtained. See * [SQLite Shared-Cache Mode] for a description of shared-cache locking. * ^This API may be used to register a callback that SQLite will invoke * when the connection currently holding the required lock relinquishes it. * ^This API is only available if the library was compiled with the * [SQLITE_ENABLE_UNLOCK_NOTIFY] C-preprocessor symbol defined. * * See Also: [Using the SQLite Unlock Notification Feature]. * * ^Shared-cache locks are released when a database connection concludes * its current transaction, either by committing it or rolling it back. * * ^When a connection (known as the blocked connection) fails to obtain a * shared-cache lock and SQLITE_LOCKED is returned to the caller, the * identity of the database connection (the blocking connection) that * has locked the required resource is stored internally. ^After an * application receives an SQLITE_LOCKED error, it may call the * sqlite3_unlock_notify() method with the blocked connection handle as * the first argument to register for a callback that will be invoked * when the blocking connection's current transaction is concluded. ^The * callback is invoked from within the [sqlite3_step] or [sqlite3_close] * call that concludes the blocking connection's transaction. * * ^(If sqlite3_unlock_notify() is called in a multi-threaded application, * there is a chance that the blocking connection will have already * concluded its transaction by the time sqlite3_unlock_notify() is invoked. * If this happens, then the specified callback is invoked immediately, * from within the call to sqlite3_unlock_notify().)^ * * ^If the blocked connection is attempting to obtain a write-lock on a * shared-cache table, and more than one other connection currently holds * a read-lock on the same table, then SQLite arbitrarily selects one of * the other connections to use as the blocking connection. * * ^(There may be at most one unlock-notify callback registered by a * blocked connection. If sqlite3_unlock_notify() is called when the * blocked connection already has a registered unlock-notify callback, * then the new callback replaces the old.)^ ^If sqlite3_unlock_notify() is * called with a NULL pointer as its second argument, then any existing * unlock-notify callback is canceled. ^The blocked connection's * unlock-notify callback may also be canceled by closing the blocked * connection using [sqlite3_close()]. * * The unlock-notify callback is not reentrant. If an application invokes * any sqlite3_xxx API functions from within an unlock-notify callback, a * crash or deadlock may be the result. * * ^Unless deadlock is detected (see below), sqlite3_unlock_notify() always * returns SQLITE_OK. * * Callback Invocation Details * * When an unlock-notify callback is registered, the application provides a * single void* pointer that is passed to the callback when it is invoked. * However, the signature of the callback function allows SQLite to pass * it an array of void* context pointers. The first argument passed to * an unlock-notify callback is a pointer to an array of void* pointers, * and the second is the number of entries in the array. * * When a blocking connection's transaction is concluded, there may be * more than one blocked connection that has registered for an unlock-notify * callback. ^If two or more such blocked connections have specified the * same callback function, then instead of invoking the callback function * multiple times, it is invoked once with the set of void* context pointers * specified by the blocked connections bundled together into an array. * This gives the application an opportunity to prioritize any actions * related to the set of unblocked database connections. * * Deadlock Detection * * Assuming that after registering for an unlock-notify callback a * database waits for the callback to be issued before taking any further * action (a reasonable assumption), then using this API may cause the * application to deadlock. For example, if connection X is waiting for * connection Y's transaction to be concluded, and similarly connection * Y is waiting on connection X's transaction, then neither connection * will proceed and the system may remain deadlocked indefinitely. * * To avoid this scenario, the sqlite3_unlock_notify() performs deadlock * detection. ^If a given call to sqlite3_unlock_notify() would put the * system in a deadlocked state, then SQLITE_LOCKED is returned and no * unlock-notify callback is registered. The system is said to be in * a deadlocked state if connection A has registered for an unlock-notify * callback on the conclusion of connection B's transaction, and connection * B has itself registered for an unlock-notify callback when connection * A's transaction is concluded. ^Indirect deadlock is also detected, so * the system is also considered to be deadlocked if connection B has * registered for an unlock-notify callback on the conclusion of connection * C's transaction, where connection C is waiting on connection A. ^Any * number of levels of indirection are allowed. * * The "DROP TABLE" Exception * * When a call to [sqlite3_step()] returns SQLITE_LOCKED, it is almost * always appropriate to call sqlite3_unlock_notify(). There is however, * one exception. When executing a "DROP TABLE" or "DROP INDEX" statement, * SQLite checks if there are any currently executing SELECT statements * that belong to the same connection. If there are, SQLITE_LOCKED is * returned. In this case there is no "blocking connection", so invoking * sqlite3_unlock_notify() results in the unlock-notify callback being * invoked immediately. If the application then re-attempts the "DROP TABLE" * or "DROP INDEX" query, an infinite loop might be the result. * * One way around this problem is to check the extended error code returned * by an sqlite3_step() call. ^(If there is a blocking connection, then the * extended error code is set to SQLITE_LOCKED_SHAREDCACHE. Otherwise, in * the special "DROP TABLE/INDEX" case, the extended error code is just * SQLITE_LOCKED.)^

  **Call shape [`sqlite3_unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L27613):**

  ```lm2
  db\sql\sqlite3\unlock_notify(input_pBlocked input_xNotify input_pNotifyArg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:193775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193775)

  Source: [sqlite3.h:9847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9847) · [sqlite3.h:9962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9962)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fd4a7633271393c9).

  **Further reading:** [DevDocs: sqlite3_unlock_notify](https://devdocs.io/sqlite/c3ref/unlock_notify) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_unlock_notify](https://www.sqlite.org/c3ref/unlock_notify.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\update_hook`](../../docs/core_catalog/bindings/db.lm2#L27632)

  * CAPI3REF: Data Change Notification Callbacks * METHOD: sqlite3 * * ^The sqlite3_update_hook() interface registers a callback function * with the [database connection] identified by the first argument * to be invoked whenever a row is updated, inserted or deleted in * a [rowid table]. * ^Any callback set by a previous call to this function * for the same database connection is overridden. * * ^The second argument is a pointer to the function to invoke when a * row is updated, inserted or deleted in a rowid table. * ^The update hook is disabled by invoking sqlite3_update_hook() * with a NULL pointer as the second parameter. * ^The first argument to the callback is a copy of the third argument * to sqlite3_update_hook(). * ^The second callback argument is one of [SQLITE_INSERT], [SQLITE_DELETE], * or [SQLITE_UPDATE], depending on the operation that caused the callback * to be invoked. * ^The third and fourth arguments to the callback contain pointers to the * database and table name containing the affected row. * ^The final callback parameter is the [rowid] of the row. * ^In the case of an update, this is the [rowid] after the update takes place. * * ^(The update hook is not invoked when internal system tables are * modified (i.e. sqlite_sequence).)^ * ^The update hook is not invoked when [WITHOUT ROWID] tables are modified. * * ^In the current implementation, the update hook * is not invoked when conflicting rows are deleted because of an * [ON CONFLICT | ON CONFLICT REPLACE] clause. ^Nor is the update hook * invoked when rows are deleted using the [truncate optimization]. * The exceptions defined in this paragraph might change in a future * release of SQLite. * * Whether the update hook is invoked before or after the * corresponding change is currently unspecified and may differ * depending on the type of change. Do not rely on the order of the * hook call with regards to the final result of the operation which * triggers the hook. * * The update hook implementation must not do anything that will modify * the database connection that invoked the update hook. Any actions * to modify the database connection must be deferred until after the * completion of the [sqlite3_step()] call that triggered the update hook. * Note that [sqlite3_prepare_v2()] and [sqlite3_step()] both modify their * database connections for the meaning of "modify" in this paragraph. * * ^The sqlite3_update_hook(D,C,P) function * returns the P argument from the previous call * on the same [database connection] D, or NULL for * the first call on D. * * See also the [sqlite3_commit_hook()], [sqlite3_rollback_hook()], * and [sqlite3_preupdate_hook()] interfaces.

  **Call shape [`sqlite3_update_hook`](../../docs/core_catalog/bindings/db.lm2#L27632):**

  ```lm2
  db\sql\sqlite3\update_hook(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190748)

  Source: [sqlite3.h:7280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7280) · [sqlite3.h:7337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_91317f692dd5b388).

  **Further reading:** [DevDocs: sqlite3_update_hook](https://devdocs.io/sqlite/c3ref/update_hook) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_update_hook](https://www.sqlite.org/c3ref/update_hook.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\user_data`](../../docs/core_catalog/bindings/db.lm2#L29124)

  * CAPI3REF: User Data For Functions * METHOD: sqlite3_context * * ^The sqlite3_user_data() interface returns a copy of * the pointer that was the pUserData parameter (the 5th parameter) * of the [sqlite3_create_function()] * and [sqlite3_create_function16()] routines that originally * registered the application defined function. * * This routine must be called from the same thread in which * the application-defined function is running.

  **Call shape [`sqlite3_user_data`](../../docs/core_catalog/bindings/db.lm2#L29124):**

  ```lm2
  db\sql\sqlite3\user_data(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94278)

  Source: [sqlite3.c:94274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94274) · [sqlite3.h:6305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6305)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0f5215826561f752).

  **Further reading:** [DevDocs: sqlite3_user_data](https://devdocs.io/sqlite/c3ref/user_data) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_user_data](https://www.sqlite.org/c3ref/user_data.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Protocol, pipelines and transfer mode

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conn`, `res`, `field_num`, `buffer`, `nbytes`, `arg` | A connection and transfer mode; buffer/nbytes supplies a COPY chunk. res/field_num selects a result field to inspect its source table. |

- [`db\sql\PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L23923)

  PQendcopy After completing the data transfer portion of a copy in/out, the application must call this routine to finish the command protocol.

  **Result:** 0 on success
  1 on failure

  **Call shape [`PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L23923):**

  ```lm2
  db\sql\postgresql_libpq\PQendcopy(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2966)

  Source: [fe-exec.c:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2953) · [libpq-fe.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a9b3bd3df47a365c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQendcopy](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L23929)

  Routines for pipeline mode management

  **Call shape [`PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L23929):**

  ```lm2
  db\sql\postgresql_libpq\PQenterPipelineMode(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3073)

  Source: [fe-exec.c:3053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3053) · [libpq-fe.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_ffdc75db7ebfe1a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQenterPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L23935)

  PQexitPipelineMode End pipeline mode and return to normal command mode.

  **Call shape [`PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L23935):**

  ```lm2
  db\sql\postgresql_libpq\PQexitPipelineMode(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3104)

  Source: [fe-exec.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3093) · [libpq-fe.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_70379624e079ade6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexitPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftable`](../../docs/core_catalog/bindings/db.lm2#L23574)

  **Call shape [`PQftable`](../../docs/core_catalog/bindings/db.lm2#L23574):**

  ```lm2
  db\sql\postgresql_libpq\PQftable(input_res input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3717)

  Source: [libpq-fe.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_ab2114117f8cbff1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftable](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L23609)

  **Call shape [`PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L23609):**

  ```lm2
  db\sql\postgresql_libpq\PQftablecol(input_res input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3728)

  Source: [libpq-fe.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_2c16cd2c65ad2d13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftablecol](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24214)

  **Call shape [`PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24214):**

  ```lm2
  db\sql\postgresql_libpq\PQfullProtocolVersion(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7624)

  Source: [libpq-fe.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_020b185303706717).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfullProtocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L24220)

  return the blocking status of the database connection true == nonblocking, false == blocking

  **Call shape [`PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L24220):**

  ```lm2
  db\sql\postgresql_libpq\PQisnonblocking(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:4014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4014)

  Source: [fe-exec.c:4009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4009) · [libpq-fe.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a8465bd2557f87b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L23959)

  PQpipelineSync Send a Sync message as part of a pipeline, and flush to server

  **Call shape [`PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L23959):**

  ```lm2
  db\sql\postgresql_libpq\PQpipelineSync(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3303)

  Source: [fe-exec.c:3298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3298) · [libpq-fe.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6eba9f66de093279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L22972)

  PQputnbytes -- like PQputline, but buffer need not be null-terminated. Returns 0 if OK, EOF if not.

  **Call shape [`PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L22972):**

  ```lm2
  db\sql\postgresql_libpq\PQputnbytes(input_conn input_buffer input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2945)

  Source: [fe-exec.c:2940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2940) · [libpq-fe.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_bb0dc4c26c535b9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputnbytes](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L23984)

  PQsendPipelineSync Send a Sync message as part of a pipeline, without flushing to server

  **Call shape [`PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L23984):**

  ```lm2
  db\sql\postgresql_libpq\PQsendPipelineSync(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3313)

  Source: [fe-exec.c:3308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3308) · [libpq-fe.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_500ec2cf085a9f76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendPipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L23118)

  Set blocking/nonblocking connection to the backend

  **Call shape [`PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L23118):**

  ```lm2
  db\sql\postgresql_libpq\PQsetnonblocking(input_conn input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3975)

  Source: [fe-exec.c:3968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3968) · [libpq-fe.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_e2ff0b29dce9a641).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

### Serialization, files and transaction state

| Arguments | Meaning and use |
| --- | --- |
| `db` | The open database connection on which the operation runs. |
| `db`, `zSchema`, `type`, `zValue`, `mFlags`, `pData`, `szDb`, `szBuf` | Database schema and its byte representation. szDb is image size, szBuf buffer capacity and piSize receives serialized size; mFlags controls memory use. |

- [`db\sql\autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L27457)

  * CAPI3REF: Autovacuum Compaction Amount Callback * METHOD: sqlite3 * * ^The sqlite3_autovacuum_pages(D,C,P,X) interface registers a callback * function C that is invoked prior to each autovacuum of the database * file. ^The callback is passed a copy of the generic data pointer (P), * the schema-name of the attached database that is being autovacuumed, * the size of the database file in pages, the number of free pages, * and the number of bytes per page, respectively. The callback should * return the number of free pages that should be removed by the * autovacuum. ^If the callback returns zero, then no autovacuum happens. * ^If the value returned is greater than or equal to the number of * free pages, then a complete autovacuum happens. * * ^If there are multiple ATTACH-ed database files that are being * modified as part of a transaction commit, then the autovacuum pages * callback is invoked separately for each file. * * The callback is not reentrant. The callback function should * not attempt to invoke any other SQLite interface. If it does, bad * things may happen, including segmentation faults and corrupt database * files. The callback function should be a simple function that * does some arithmetic on its input parameters and returns a result. * * ^The X parameter to sqlite3_autovacuum_pages(D,C,P,X) is an optional * destructor for the P parameter. ^If X is not NULL, then X(P) is * invoked whenever the database connection closes or when the callback * is overwritten by another invocation of sqlite3_autovacuum_pages(). * * ^There is only one autovacuum pages callback per database connection. * ^Each call to the sqlite3_autovacuum_pages() interface overrides all * previous invocations for that database connection. ^If the callback * argument (C) to sqlite3_autovacuum_pages(D,C,P,X) is a NULL pointer, * then the autovacuum steps callback is canceled. The return value * from sqlite3_autovacuum_pages() is normally SQLITE_OK, but might * be some other error code if something goes wrong. The current * implementation will only return SQLITE_OK or SQLITE_MISUSE, but other * return codes might be added in future releases. * * If no autovacuum pages callback is specified (the usual case) or * a NULL pointer is provided for the callback, * then the default behavior is to vacuum all free pages. So, in other * words, the default behavior is the same as if the callback function * were something like this: * * * unsigned int demonstration_autovac_pages_callback( * void *pClientData, * const char *zSchema, * unsigned int nDbPage, * unsigned int nFreePage, * unsigned int nBytePerPage * ){ * return nFreePage; * } *

  **Call shape [`sqlite3_autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L27457):**

  ```lm2
  db\sql\sqlite3\autovacuum_pages(input_db input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:190825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190825)

  Source: [sqlite3.h:7214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7214) · [sqlite3.h:7272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7a0bd18455d85d0d).

  **Further reading:** [DevDocs: sqlite3_autovacuum_pages](https://devdocs.io/sqlite/c3ref/autovacuum_pages) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_autovacuum_pages](https://www.sqlite.org/c3ref/autovacuum_pages.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\database_file_object`](../../docs/core_catalog/bindings/db.lm2#L24716)

  * CAPI3REF: Database File Corresponding To A Journal * * ^If X is the name of a rollback or WAL-mode journal file that is * passed into the xOpen method of [sqlite3_vfs], then * sqlite3_database_file_object(X) returns a pointer to the [sqlite3_file] * object that represents the main database file. * * This routine is intended for use in custom [VFS] implementations * only. It is not a general-purpose interface. * The argument sqlite3_file_object(X) must be a filename pointer that * has been passed into [sqlite3_vfs].xOpen method where the * flags parameter to xOpen contains one of the bits * [SQLITE_OPEN_MAIN_JOURNAL] or [SQLITE_OPEN_WAL]. Any other use * of this routine results in undefined and probably undesirable * behavior.

  **Call shape [`sqlite3_database_file_object`](../../docs/core_catalog/bindings/db.lm2#L24716):**

  ```lm2
  db\sql\sqlite3\database_file_object(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:64111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-64111)

  Source: [sqlite3.c:64106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L64106) · [sqlite3.h:4144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3b728c6261415403).

  **Further reading:** [DevDocs: sqlite3_database_file_object](https://devdocs.io/sqlite/c3ref/database_file_object) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_database_file_object](https://www.sqlite.org/c3ref/database_file_object.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\deserialize`](../../docs/core_catalog/bindings/db.lm2#L26332)

  * CAPI3REF: Deserialize a database * * The sqlite3_deserialize(D,S,P,N,M,F) interface causes the * [database connection] D to disconnect from database S and then * reopen S as an in-memory database based on the serialization * contained in P. If S is a NULL pointer, the main database is * used. The serialized database P is N bytes in size. M is the size * of the buffer P, which might be larger than N. If M is larger than * N, and the SQLITE_DESERIALIZE_READONLY bit is not set in F, then * SQLite is permitted to add content to the in-memory database, in * page-sized chunks, as long as the total size does not exceed M bytes. * * The parameter M must be greater than or equal to N. Ideally, M * should have a value which is N+(512×K)+20 where K determines how * must extra space is available to hold new content as the database * grows. K can be 0 if the database is read-only. * * If the database content in P is malformed in a malicious way then * it is possible that SQLite might try to read a few more than N bytes * from P. If the veracity of the database content P is uncertain, * then applications are advised to allocate about 20 extra bytes on * the end of the P buffer to avoid a memory error. * * If the SQLITE_DESERIALIZE_FREEONCLOSE bit is set in F, then SQLite will * invoke sqlite3_free() on the serialization buffer when the database * connection closes. If the SQLITE_DESERIALIZE_RESIZEABLE bit is set, then * SQLite will try to increase the buffer size using sqlite3_realloc64() * if writes on the database cause it to grow larger than M bytes. * * Applications must not modify the buffer P or invalidate it before * the database connection D is closed. * * The sqlite3_deserialize() interface will fail with SQLITE_BUSY if the * database is currently in a read transaction or is involved in a backup * operation. * * It is not possible to deserialize into the TEMP database. If the * S argument to sqlite3_deserialize(D,S,P,N,M,F) is "temp" then the * function returns SQLITE_ERROR. * * The deserialized database should not be in [WAL mode]. If the database * is in WAL mode, then any attempt to use the database file will result * in an [SQLITE_CANTOPEN] error. The application can set the * [file format version numbers] (bytes 18 and 19) of the input database P * to 0x01 prior to invoking sqlite3_deserialize(D,S,P,N,M,F) to force the * database file into rollback mode and work around this limitation. * * If sqlite3_deserialize(D,S,P,N,M,F) fails for any reason and if the * SQLITE_DESERIALIZE_FREEONCLOSE bit is set in argument F, then * [sqlite3_free()] is invoked on argument P prior to returning. * * This interface is omitted if SQLite is compiled with the * [SQLITE_OMIT_DESERIALIZE] option.

  **Call shape [`sqlite3_deserialize`](../../docs/core_catalog/bindings/db.lm2#L26332):**

  ```lm2
  db\sql\sqlite3\deserialize(input_db input_zSchema input_pData input_szDb input_szBuf input_mFlags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:55460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-55460)

  Source: [sqlite3.h:11285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11285) · [sqlite3.h:11340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11340)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_255be25652faa9ad).

  **Further reading:** [DevDocs: sqlite3_deserialize](https://devdocs.io/sqlite/c3ref/deserialize) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_deserialize](https://www.sqlite.org/c3ref/deserialize.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\serialize`](../../docs/core_catalog/bindings/db.lm2#L26289)

  * CAPI3REF: Serialize a database * * The sqlite3_serialize(D,S,P,F) interface returns a pointer to * memory that is a serialization of the S database on * [database connection] D. If S is a NULL pointer, the main database is used. * If P is not a NULL pointer, then the size of the database in bytes * is written into *P. * * For an ordinary on-disk database file, the serialization is just a * copy of the disk file. For an in-memory database or a "TEMP" database, * the serialization is the same sequence of bytes which would be written * to disk if that database were backed up to disk. * * The usual case is that sqlite3_serialize() copies the serialization of * the database into memory obtained from [sqlite3_malloc64()] and returns * a pointer to that memory. The caller is responsible for freeing the * returned value to avoid a memory leak. However, if the F argument * contains the SQLITE_SERIALIZE_NOCOPY bit, then no memory allocations * are made, and the sqlite3_serialize() function will return a pointer * to the contiguous memory representation of the database that SQLite * is currently using for that database, or NULL if no such contiguous * memory representation of the database exists. A contiguous memory * representation of the database will usually only exist if there has * been a prior call to [sqlite3_deserialize(D,S,...)] with the same * values of D and S. * The size of the database is written into *P even if the * SQLITE_SERIALIZE_NOCOPY bit is set but no contiguous copy * of the database exists. * * After the call, if the SQLITE_SERIALIZE_NOCOPY bit had been set, * the returned buffer content will remain accessible and unchanged * until either the next write operation on the connection or when * the connection is closed, and applications must not modify the * buffer. If the bit had been clear, the returned buffer will not * be accessed by SQLite after the call. * * A call to sqlite3_serialize(D,S,P,F) might return NULL even if the * SQLITE_SERIALIZE_NOCOPY bit is omitted from argument F if a memory * allocation error occurs. * * This interface is omitted if SQLite is compiled with the * [SQLITE_OMIT_DESERIALIZE] option.

  **Call shape [`sqlite3_serialize`](../../docs/core_catalog/bindings/db.lm2#L26289):**

  ```lm2
  db\sql\sqlite3\serialize(input_db input_zSchema input_piSize input_mFlags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:55369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-55369)

  Source: [sqlite3.h:11218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11218) · [sqlite3.h:11262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_21963b4fe6f427d7).

  **Further reading:** [DevDocs: sqlite3_serialize](https://devdocs.io/sqlite/c3ref/serialize) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_serialize](https://www.sqlite.org/c3ref/serialize.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\txn_state`](../../docs/core_catalog/bindings/db.lm2#L25743)

  * CAPI3REF: Determine the transaction state of a database * METHOD: sqlite3 * * ^The sqlite3_txn_state(D,S) interface returns the current * [transaction state] of schema S in database connection D. ^If S is NULL, * then the highest transaction state of any schema on database connection D * is returned. Transaction states are (in order of lowest to highest): * <ol> * <li value="0"> SQLITE_TXN_NONE * <li value="1"> SQLITE_TXN_READ * <li value="2"> SQLITE_TXN_WRITE * </ol> * ^If the S argument to sqlite3_txn_state(D,S) is not the name of * a valid schema, then -1 is returned.

  **Call shape [`sqlite3_txn_state`](../../docs/core_catalog/bindings/db.lm2#L25743):**

  ```lm2
  db\sql\sqlite3\txn_state(input_arg1 input_zSchema)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:189700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189700)

  Source: [sqlite3.c:189696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189696) · [sqlite3.h:7097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7097)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_bb556cbb09b13990).

  **Further reading:** [DevDocs: sqlite3_txn_state](https://devdocs.io/sqlite/c3ref/txn_state) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_txn_state](https://www.sqlite.org/c3ref/txn_state.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L28591)

  * CAPI3REF: Win32 Specific Interface * * These interfaces are available only on Windows. The * [sqlite3_win32_set_directory] interface is used to set the value associated * with the [sqlite3_temp_directory] or [sqlite3_data_directory] variable, to * zValue, depending on the value of the type parameter. The zValue parameter * should be NULL to cause the previous value to be freed via [sqlite3_free]; * a non-NULL value will be copied into memory obtained from [sqlite3_malloc] * prior to being used. The [sqlite3_win32_set_directory] interface returns * [SQLITE_OK] to indicate success, [SQLITE_ERROR] if the type is unsupported, * or [SQLITE_NOMEM] if memory could not be allocated. The value of the * [sqlite3_data_directory] variable is intended to act as a replacement for * the current directory on the sub-platforms of Win32 where that concept is * not present, e.g. WinRT and UWP. The [sqlite3_win32_set_directory8] and * [sqlite3_win32_set_directory16] interfaces behave exactly the same as the * sqlite3_win32_set_directory interface except the string parameter must be * UTF-8 or UTF-16, respectively.

  **Call shape [`sqlite3_win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L28591):**

  ```lm2
  db\sql\sqlite3\win32_set_directory(input_type input_zValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:50669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-50669)

  Source: [sqlite3.h:6961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6961) · [sqlite3.h:6980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6980)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_da662ed5374069b1).

  **Further reading:** [DevDocs: sqlite3_win32_set_directory](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_win32_set_directory](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L28575)

  **Call shape [`sqlite3_win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L28575):**

  ```lm2
  db\sql\sqlite3\win32_set_directory16(input_type input_zValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:50647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-50647)

  Source: [sqlite3.h:6985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6985) · [sqlite3.c:50648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ce2543d7f21944af).

  **Further reading:** [DevDocs: sqlite3_win32_set_directory16](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_win32_set_directory16](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L28563)

  **Call shape [`sqlite3_win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L28563):**

  ```lm2
  db\sql\sqlite3\win32_set_directory8(input_type input_zValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:50603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-50603)

  Source: [sqlite3.h:6984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6984) · [sqlite3.c:50604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50604)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_244c77aa1bf150a4).

  **Further reading:** [DevDocs: sqlite3_win32_set_directory8](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_win32_set_directory8](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Passwords and TLS initialization

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `user`, `passwd`, `conn`, `algorithm`, `do_init` | User, password and algorithm for preparing a PostgreSQL password. PQinitSSL uses do_init to control library TLS initialization. |

- [`db\sql\PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L22894)

  PQchangePassword -- exported routine to change a password

  **Call shape [`PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L22894):**

  ```lm2
  db\sql\postgresql_libpq\PQchangePassword(input_conn input_user input_passwd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-auth.c:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1533)

  Source: [fe-auth.c:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1507) · [libpq-fe.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L812)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_e10be9994d432cd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQchangePassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L22306)

  PQencryptPassword -- exported routine to encrypt a password with MD5

  **Call shape [`PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L22306):**

  ```lm2
  db\sql\postgresql_libpq\PQencryptPassword(input_passwd input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-auth.c:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1365)

  Source: [fe-auth.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1356) · [libpq-fe.h:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L810)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_5023225378f32410).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQencryptPassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L22911)

  PQencryptPasswordConn -- exported routine to encrypt a password

  **Call shape [`PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L22911):**

  ```lm2
  db\sql\postgresql_libpq\PQencryptPasswordConn(input_conn input_passwd input_user input_algorithm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-auth.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1408)

  Source: [fe-auth.c:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1383) · [libpq-fe.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L811)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1d7460c4d5ff70c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQencryptPasswordConn](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L22338)

  Tell libpq whether it needs to initialize OpenSSL

  **Call shape [`PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L22338):**

  ```lm2
  db\sql\postgresql_libpq\PQinitSSL(input_do_init)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-secure.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-117)

  Source: [fe-secure.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L110) · [libpq-fe.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6c1fe25e5e449290).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinitSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

### Version, initialization and capabilities

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `arg1`, `arg2`, `arg3`, `op`, `N`, `P`, `zPassPhrase`, `iErrCode` | Operation-specific support arguments: sqlite3_randomness takes a byte count N and buffer P; keyword_check takes text and length; log takes an error code and format. |

- [`db\sql\PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L24189)

  **Call shape [`PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L24189):**

  ```lm2
  db\sql\postgresql_libpq\PQbackendPID(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:7680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7680)

  Source: [libpq-fe.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_5107febc49b524a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQbackendPID](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L23763)

  libpq is thread-safe?

  **Call shape [`PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L23763):**

  ```lm2
  db\sql\postgresql_libpq\PQisthreadsafe()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [fe-exec.c:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4023)

  Source: [fe-exec.c:4021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4021) · [libpq-fe.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_552ba7505e6ffeff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisthreadsafe](https://www.postgresql.org/docs/18/libpq-threading.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L23769)

  Get the version of the libpq library in use

  **Call shape [`PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L23769):**

  ```lm2
  db\sql\postgresql_libpq\PQlibVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [fe-misc.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-65)

  Source: [fe-misc.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L61) · [libpq-fe.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_51a6709113661bd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQlibVersion](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L23817)

  **Call shape [`PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L23817):**

  ```lm2
  db\sql\postgresql_libpq\PQregisterThreadLock(input_newhandler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-connect.c:8302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-8302)

  Source: [libpq-fe.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_972d55051d9c385c).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L21418)

  apr_dbd_get_driver: get the driver struct for a name

  **Result:** APR_SUCCESS for success
  APR_ENOTIMPL for no driver (when DSO not enabled)
  APR_EDSOOPEN if DSO driver file can't be opened
  APR_ESYMNOTFOUND if the driver file doesn't contain a driver

  **Call shape [`apr_dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L21418):**

  ```lm2
  db\sql\apr_util\dbd_get_driver(input_pool input_name input_driver)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-155)

  Source: [apr_dbd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L95) · [apr_dbd.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7b3340a9777762f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L21456)

  apr_dbd_get_name: get an entry name from a result set

  **Result:** name of the entry, or NULL if col is out of bounds.

  **Call shape [`apr_dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L21456):**

  ```lm2
  db\sql\apr_util\dbd_get_name(input_driver input_res input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-348)

  Source: [apr_dbd.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L333) · [apr_dbd.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_68a6a19f0d5a349b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_init`](../../docs/core_catalog/bindings/db.lm2#L21881)

  apr_dbd_init: perform once-only initialisation. Call once only.

  **Call shape [`apr_dbd_init`](../../docs/core_catalog/bindings/db.lm2#L21881):**

  ```lm2
  db\sql\apr_util\dbd_init(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-90)

  Source: [apr_dbd.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L89) · [apr_dbd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b5a20d7783e3a70d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_name`](../../docs/core_catalog/bindings/db.lm2#L21893)

  apr_dbd_name: get the name of the driver

  **Result:** - name

  **Call shape [`apr_dbd_name`](../../docs/core_catalog/bindings/db.lm2#L21893):**

  ```lm2
  db\sql\apr_util\dbd_name(input_driver)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-282)

  Source: [apr_dbd.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L170) · [apr_dbd.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ecdcc3ba5f672b2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L21519)

  apr_dbd_native_handle: get native database handle of the underlying db

  **Result:** - native handle

  **Call shape [`apr_dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L21519):**

  ```lm2
  db\sql\apr_util\dbd_native_handle(input_driver input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-287)

  Source: [apr_dbd.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L177) · [apr_dbd.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3913aa85c9090c39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L24776)

  * Specify the activation key for a CEROD database. Unless * activated, none of the CEROD routines will work.

  **Call shape [`sqlite3_activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L24776):**

  ```lm2
  db\sql\sqlite3\activate_cerod(input_zPassPhrase)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sqlite3.h:6831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6831) · [sqlite3.h:6835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6835)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_26bc3456e01e54cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\global_recover`](../../docs/core_catalog/bindings/db.lm2#L28618)

  * This function is now an anachronism. It used to be used to recover from a * malloc() failure, but SQLite now does this automatically.

  **Call shape [`sqlite3_global_recover`](../../docs/core_catalog/bindings/db.lm2#L28618):**

  ```lm2
  db\sql\sqlite3\global_recover()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:192343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192343)

  Source: [sqlite3.c:192339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192339) · [sqlite3.h:6055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6055)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_185bb9f6d8abe17a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\initialize`](../../docs/core_catalog/bindings/db.lm2#L28627)

  * CAPI3REF: Initialize The SQLite Library * * ^The sqlite3_initialize() routine initializes the * SQLite library. ^The sqlite3_shutdown() routine * deallocates any resources that were allocated by sqlite3_initialize(). * These routines are designed to aid in process initialization and * shutdown on embedded systems. Workstation applications using * SQLite normally do not need to invoke either of these routines. * * A call to sqlite3_initialize() is an "effective" call if it is * the first time sqlite3_initialize() is invoked during the lifetime of * the process, or if it is the first time sqlite3_initialize() is invoked * following a call to sqlite3_shutdown(). ^(Only an effective call * of sqlite3_initialize() does any initialization. All other calls * are harmless no-ops.)^ * * A call to sqlite3_shutdown() is an "effective" call if it is the first * call to sqlite3_shutdown() since the last sqlite3_initialize(). ^(Only * an effective call to sqlite3_shutdown() does any deinitialization. * All other valid calls to sqlite3_shutdown() are harmless no-ops.)^ * * The sqlite3_initialize() interface is threadsafe, but sqlite3_shutdown() * is not. The sqlite3_shutdown() interface must only be called from a * single thread. All open [database connections] must be closed and all * other SQLite resources must be deallocated prior to invoking * sqlite3_shutdown(). * * Among other things, ^sqlite3_initialize() will invoke * sqlite3_os_init(). Similarly, ^sqlite3_shutdown() * will invoke sqlite3_os_end(). * * ^The sqlite3_initialize() routine returns [SQLITE_OK] on success. * ^If for some reason, sqlite3_initialize() is unable to initialize * the library (perhaps it is unable to allocate a needed resource such * as a mutex) it returns an [error code] other than [SQLITE_OK]. * * ^The sqlite3_initialize() routine is called internally by many other * SQLite interfaces so that an application usually does not need to * invoke sqlite3_initialize() directly. For example, [sqlite3_open()] * calls sqlite3_initialize() so the SQLite library will be automatically * initialized when [sqlite3_open()] is called if it has not been initialized * already. ^However, if SQLite is compiled with the [SQLITE_OMIT_AUTOINIT] * compile-time option, then the automatic calls to sqlite3_initialize() * are omitted and the application must call sqlite3_initialize() directly * prior to using any other SQLite interface. For maximum portability, * it is recommended that applications always invoke sqlite3_initialize() * directly prior to using any other SQLite interface. Future releases * of SQLite may require this. In other words, the behavior exhibited * when SQLite is compiled with [SQLITE_OMIT_AUTOINIT] might become the * default behavior in some future release of SQLite. * * The sqlite3_os_init() routine does operating-system specific * initialization of the SQLite library. The sqlite3_os_end() * routine undoes the effect of sqlite3_os_init(). Typical tasks * performed by these routines include allocation or deallocation * of static resources, initialization of global variables, * setting up a default [sqlite3_vfs] module, or setting up * a default configuration using [sqlite3_config()]. * * The application should never invoke either sqlite3_os_init() * or sqlite3_os_end() directly. The application should only invoke * sqlite3_initialize() and sqlite3_shutdown(). The sqlite3_os_init() * interface is called automatically by sqlite3_initialize() and * sqlite3_os_end() is called by sqlite3_shutdown(). Appropriate * implementations for sqlite3_os_init() and sqlite3_os_end() * are built into SQLite when it is compiled for Unix, Windows, or OS/2. * When [custom builds | built for other platforms] * (using the [SQLITE_OS_OTHER=1] compile-time * option) the application must supply a suitable implementation for * sqlite3_os_init() and sqlite3_os_end(). An application-supplied * implementation of sqlite3_os_init() or sqlite3_os_end() * must return [SQLITE_OK] on success and some other [error code] upon * failure.

  **Call shape [`sqlite3_initialize`](../../docs/core_catalog/bindings/db.lm2#L28627):**

  ```lm2
  db\sql\sqlite3\initialize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:188711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188711)

  Source: [sqlite3.h:1614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1614) · [sqlite3.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1689)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_48d7b0e6e0f41b55).

  **Further reading:** [DevDocs: sqlite3_initialize](https://devdocs.io/sqlite/c3ref/initialize) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_initialize](https://www.sqlite.org/c3ref/initialize.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_check`](../../docs/core_catalog/bindings/db.lm2#L24985)

  **Call shape [`sqlite3_keyword_check`](../../docs/core_catalog/bindings/db.lm2#L24985):**

  ```lm2
  db\sql\sqlite3\keyword_check(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:187122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-187122)

  Source: [sqlite3.h:8829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8829) · [sqlite3.c:187122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L187122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_64d03244817062dc).

  **Further reading:** [DevDocs: sqlite3_keyword_check](https://devdocs.io/sqlite/c3ref/keyword_check) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_keyword_check](https://www.sqlite.org/c3ref/keyword_check.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_count`](../../docs/core_catalog/bindings/db.lm2#L28635)

  * CAPI3REF: SQL Keyword Checking * * These routines provide access to the set of SQL language keywords * recognized by SQLite. Applications can use these routines to determine * whether or not a specific identifier needs to be escaped (for example, * by enclosing in double-quotes) so as not to confuse the parser. * * The sqlite3_keyword_count() interface returns the number of distinct * keywords understood by SQLite. * * The sqlite3_keyword_name(N,Z,L) interface finds the 0-based N-th keyword and * makes *Z point to that keyword expressed as UTF8 and writes the number * of bytes in the keyword into *L. The string that *Z points to is not * zero-terminated. The sqlite3_keyword_name(N,Z,L) routine returns * SQLITE_OK if N is within bounds and SQLITE_ERROR if not. If either Z * or L are NULL or invalid pointers then calls to * sqlite3_keyword_name(N,Z,L) result in undefined behavior. * * The sqlite3_keyword_check(Z,L) interface checks to see whether or not * the L-byte UTF8 identifier that Z points to is a keyword, returning non-zero * if it is and zero if not. * * The parser used by SQLite is forgiving. It is often possible to use * a keyword as an identifier as long as such use does not result in a * parsing ambiguity. For example, the statement * "CREATE TABLE BEGIN(REPLACE,PRAGMA,END);" is accepted by SQLite, and * creates a new table named "BEGIN" with three columns named * "REPLACE", "PRAGMA", and "END". Nevertheless, best practice is to avoid * using keywords as identifiers. Common techniques used to avoid keyword * name collisions include: * <ul> * <li> Put all identifier names inside double-quotes. This is the official * SQL way to escape identifier names. * <li> Put identifier names inside [...]. This is not standard SQL, * but it is what SQL Server does and so lots of programmers use this * technique. * <li> Begin every identifier with the letter "Z" as no SQL keywords start * with "Z". * <li> Include a digit somewhere in every identifier name. * </ul> * * Note that the number of keywords understood by SQLite can depend on * compile-time options. For example, "VACUUM" is not a keyword if * SQLite is compiled with the [-DSQLITE_OMIT_VACUUM] option. Also, * new keywords may be added to future releases of SQLite.

  **Call shape [`sqlite3_keyword_count`](../../docs/core_catalog/bindings/db.lm2#L28635):**

  ```lm2
  db\sql\sqlite3\keyword_count()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:187121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-187121)

  Source: [sqlite3.h:8780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8780) · [sqlite3.h:8827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8827)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7ade3f57c6a7b376).

  **Further reading:** [DevDocs: sqlite3_keyword_count](https://devdocs.io/sqlite/c3ref/keyword_check) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_keyword_count](https://www.sqlite.org/c3ref/keyword_check.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_name`](../../docs/core_catalog/bindings/db.lm2#L25058)

  **Call shape [`sqlite3_keyword_name`](../../docs/core_catalog/bindings/db.lm2#L25058):**

  ```lm2
  db\sql\sqlite3\keyword_name(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:187114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-187114)

  Source: [sqlite3.h:8828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8828) · [sqlite3.c:187114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L187114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b196f5b13addebd0).

  **Further reading:** [DevDocs: sqlite3_keyword_name](https://devdocs.io/sqlite/c3ref/keyword_check) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_keyword_name](https://www.sqlite.org/c3ref/keyword_check.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\libversion`](../../docs/core_catalog/bindings/db.lm2#L28602)

  IMPLEMENTATION-OF: R-53536-42575 The sqlite3_libversion() function returns * a pointer to the to the sqlite3_version[] string constant.

  **Call shape [`sqlite3_libversion`](../../docs/core_catalog/bindings/db.lm2#L28602):**

  ```lm2
  db\sql\sqlite3\libversion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:188449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188449)

  Source: [sqlite3.c:188446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188446) · [sqlite3.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ddd759b981d420d6).

  **Further reading:** [DevDocs: sqlite3_libversion](https://devdocs.io/sqlite/c3ref/libversion) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_libversion](https://www.sqlite.org/c3ref/libversion.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\libversion_number`](../../docs/core_catalog/bindings/db.lm2#L28642)

  IMPLEMENTATION-OF: R-35210-63508 The sqlite3_libversion_number() function * returns an integer equal to SQLITE_VERSION_NUMBER.

  **LMX example:**

  ```lm2
  db\sql\sqlite3\libversion_number()
  ```

  Source-grounded example from the component help. Expected result: 3054001. Execution: NOT_RUN.

  **Call shape [`sqlite3_libversion_number`](../../docs/core_catalog/bindings/db.lm2#L28642):**

  ```lm2
  db\sql\sqlite3\libversion_number()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:188462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188462)

  Source: [sqlite3.c:188459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188459) · [sqlite3.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_606884d65faa1050).

  **Further reading:** [DevDocs: sqlite3_libversion_number](https://devdocs.io/sqlite/c3ref/libversion) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_libversion_number](https://www.sqlite.org/c3ref/libversion.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\log`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fa80c4e4839a61cb)

  * CAPI3REF: Error Logging Interface * * ^The [sqlite3_log()] interface writes a message into the [error log] * established by the [SQLITE_CONFIG_LOG] option to [sqlite3_config()]. * ^If logging is enabled, the zFormat string and subsequent arguments are * used with [sqlite3_snprintf()] to generate the final output string. * * The sqlite3_log() interface is intended for use by extensions such as * virtual tables, collating functions, and SQL functions. While there is * nothing to prevent an application from calling sqlite3_log(), doing so * is considered bad form. * * The zFormat string must not be NULL. * * To avoid deadlocks and other threading problems, the sqlite3_log() routine * will not use dynamically allocated memory. The log message is stored in * a fixed-length buffer on the stack. If the log message is longer than * a few hundred characters, it will be truncated to the length of the * buffer.

  **Call form `sqlite3_log`:** variadic arguments require a finite typed specialization

  **C implementation:** [sqlite3.c:34349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34349)

  Source: [sqlite3.h:10020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10020) · [sqlite3.h:10041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10041)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fa80c4e4839a61cb).

  **Further reading:** [DevDocs: sqlite3_log](https://devdocs.io/sqlite/c3ref/log) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_log](https://www.sqlite.org/c3ref/log.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\msize`](../../docs/core_catalog/bindings/db.lm2#L28711)

  **Call shape [`sqlite3_msize`](../../docs/core_catalog/bindings/db.lm2#L28711):**

  ```lm2
  db\sql\sqlite3\msize(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:32208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-32208)

  Source: [sqlite3.h:3339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3339) · [sqlite3.c:32208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e6a958b8348191a0).

  **Further reading:** [DevDocs: sqlite3_msize](https://devdocs.io/sqlite/c3ref/free) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_msize](https://www.sqlite.org/c3ref/free.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\os_end`](../../docs/core_catalog/bindings/db.lm2#L28649)

  * Shutdown the operating system interface. * * Some operating systems might need to do some cleanup in this routine, * to release dynamically allocated objects. But not on unix. * This routine is a no-op for unix.

  **Call shape [`sqlite3_os_end`](../../docs/core_catalog/bindings/db.lm2#L28649):**

  ```lm2
  db\sql\sqlite3\os_end()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [sqlite3.c:40642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-40642) · [sqlite3.c:49235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-49235) · [sqlite3.c:54609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-54609)

  Source: [sqlite3.c:49228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L49228) · [sqlite3.h:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ce974760397ae970).

  **Further reading:** [DevDocs: sqlite3_os_end](https://devdocs.io/sqlite/c3ref/initialize) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_os_end](https://www.sqlite.org/c3ref/initialize.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\os_init`](../../docs/core_catalog/bindings/db.lm2#L28654)

  **Call shape [`sqlite3_os_init`](../../docs/core_catalog/bindings/db.lm2#L28654):**

  ```lm2
  db\sql\sqlite3\os_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [sqlite3.c:40639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-40639) · [sqlite3.c:49105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-49105) · [sqlite3.c:54482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-54482)

  Source: [sqlite3.h:1691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1691)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d87f4e49e3926c30).

  **Further reading:** [DevDocs: sqlite3_os_init](https://devdocs.io/sqlite/c3ref/initialize) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_os_init](https://www.sqlite.org/c3ref/initialize.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L28876)

  * This function is called from within a pre-update callback to retrieve * the number of columns in the row being updated, deleted or inserted.

  **Call shape [`sqlite3_preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L28876):**

  ```lm2
  db\sql\sqlite3\preupdate_count(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95667)

  Source: [sqlite3.c:95663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95663) · [sqlite3.h:11001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11001)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_506c032abb7f761c).

  **Further reading:** [DevDocs: sqlite3_preupdate_count](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_preupdate_count](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L28886)

  * This function is designed to be called from within a pre-update callback * only. It returns zero if the change that caused the callback was made * immediately by a user SQL statement. Or, if the change was made by a * trigger program, it returns the number of trigger programs currently * on the stack (1 for a top-level trigger, 2 for a trigger fired by a * top-level trigger etc.). * * For the purposes of the previous paragraph, a foreign key CASCADE, SET NULL * or SET DEFAULT action is considered a trigger.

  **Call shape [`sqlite3_preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L28886):**

  ```lm2
  db\sql\sqlite3\preupdate_depth(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95690)

  Source: [sqlite3.c:95679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95679) · [sqlite3.h:11002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11002)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f6fce9a960dab316).

  **Further reading:** [DevDocs: sqlite3_preupdate_depth](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_preupdate_depth](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L27111)

  * This function is called from within a pre-update callback to retrieve * a field of the row currently being updated or inserted.

  **Call shape [`sqlite3_preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L27111):**

  ```lm2
  db\sql\sqlite3\preupdate_new(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95722)

  Source: [sqlite3.c:95718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95718) · [sqlite3.h:11003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11003)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_82bcf2d104be1615).

  **Further reading:** [DevDocs: sqlite3_preupdate_new](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_preupdate_new](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L27122)

  * This function is called from within a pre-update callback to retrieve * a field of the row currently being updated or deleted.

  **Call shape [`sqlite3_preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L27122):**

  ```lm2
  db\sql\sqlite3\preupdate_old(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95562)

  Source: [sqlite3.c:95558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95558) · [sqlite3.h:11000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11000)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5732b4aad6daf597).

  **Further reading:** [DevDocs: sqlite3_preupdate_old](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_preupdate_old](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\randomness`](../../docs/core_catalog/bindings/db.lm2#L25093)

  * CAPI3REF: Pseudo-Random Number Generator * * SQLite contains a high-quality pseudo-random number generator (PRNG) used to * select random [ROWID | ROWIDs] when inserting new records into a table that * already uses the largest possible [ROWID]. The PRNG is also used for * the built-in random() and randomblob() SQL functions. This interface allows * applications to access the same PRNG for other purposes. * * ^A call to this routine stores N bytes of randomness into buffer P. * ^The P parameter can be a NULL pointer. * * ^If this routine has not been previously called or if the previous * call had N less than one or a NULL pointer for P, then the PRNG is * seeded using randomness obtained from the xRandomness method of * the default [sqlite3_vfs] object. * ^If the previous call to this routine had an N of 1 or more and a * non-NULL P then the pseudo-randomness is generated * internally and without recourse to the [sqlite3_vfs] xRandomness * method.

  **Call shape [`sqlite3_randomness`](../../docs/core_catalog/bindings/db.lm2#L25093):**

  ```lm2
  db\sql\sqlite3\randomness(input_N input_P)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:35861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-35861)

  Source: [sqlite3.c:35858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L35858) · [sqlite3.h:3367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_94e8ae985ba712ca).

  **Further reading:** [DevDocs: sqlite3_randomness](https://devdocs.io/sqlite/c3ref/randomness) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_randomness](https://www.sqlite.org/c3ref/randomness.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\shutdown`](../../docs/core_catalog/bindings/db.lm2#L28663)

  * Undo the effects of sqlite3_initialize(). Must not be called while * there are outstanding database connections or memory allocations or * while any part of SQLite is otherwise in use in any thread. This * routine is not threadsafe. But it is safe to invoke this routine * on when SQLite is already shut down. If SQLite is already shut down * when this routine is invoked, then this routine is a harmless no-op.

  **Call shape [`sqlite3_shutdown`](../../docs/core_catalog/bindings/db.lm2#L28663):**

  ```lm2
  db\sql\sqlite3\shutdown()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:188740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188740)

  Source: [sqlite3.c:188732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188732) · [sqlite3.h:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1690)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a241bc744d048a90).

  **Further reading:** [DevDocs: sqlite3_shutdown](https://devdocs.io/sqlite/c3ref/initialize) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_shutdown](https://www.sqlite.org/c3ref/initialize.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sourceid`](../../docs/core_catalog/bindings/db.lm2#L28608)

  Return the source-id for this library

  **Call shape [`sqlite3_sourceid`](../../docs/core_catalog/bindings/db.lm2#L28608):**

  ```lm2
  db\sql\sqlite3\sourceid()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:271129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-271129)

  Source: [sqlite3.c:271128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L271128) · [sqlite3.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d1f41cb0d76adb67).

  **Further reading:** [DevDocs: sqlite3_sourceid](https://devdocs.io/sqlite/c3ref/libversion) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_sourceid](https://www.sqlite.org/c3ref/libversion.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\system_errno`](../../docs/core_catalog/bindings/db.lm2#L28895)

  * CAPI3REF: Low-level system error code * METHOD: sqlite3 * * ^Attempt to return the underlying operating system error code or error * number that caused the most recent I/O error or failure to open a file. * The return value is OS-dependent. For example, on unix systems, after * [sqlite3_open_v2()] returns [SQLITE_CANTOPEN], this interface could be * called to get back the underlying "errno" that caused the problem, such * as ENOSPC, EAUTH, EISDIR, and so forth.

  **Call shape [`sqlite3_system_errno`](../../docs/core_catalog/bindings/db.lm2#L28895):**

  ```lm2
  db\sql\sqlite3\system_errno(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:191235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191235)

  Source: [sqlite3.h:11007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11007) · [sqlite3.h:11018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11018)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_be40c48c9e581b5c).

  **Further reading:** [DevDocs: sqlite3_system_errno](https://devdocs.io/sqlite/c3ref/system_errno) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_system_errno](https://www.sqlite.org/c3ref/system_errno.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\test_control`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3621e8f42a778bb4)

  * CAPI3REF: Testing Interface * * ^The sqlite3_test_control() interface is used to read out internal * state of SQLite and to inject faults into SQLite for testing * purposes. ^The first parameter is an operation code that determines * the number, meaning, and operation of all subsequent parameters. * * This interface is not for use by applications. It exists solely * for verifying the correct operation of the SQLite library. Depending * on how the SQLite library is compiled, this interface might not exist. * * The details of the operation codes, their meanings, the parameters * they take, and what they do are all subject to change without notice. * Unlike most of the SQLite API, this function is not guaranteed to * operate consistently from one release to the next.

  **Call form `sqlite3_test_control`:** variadic arguments require a finite typed specialization

  **C implementation:** [sqlite3.c:192628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192628)

  Source: [sqlite3.h:8711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8711) · [sqlite3.h:8728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8728)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3621e8f42a778bb4).

  **Further reading:** [DevDocs: sqlite3_test_control](https://devdocs.io/sqlite/c3ref/test_control) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_test_control](https://www.sqlite.org/c3ref/test_control.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L28701)

  * This is a convenience routine that makes sure that all thread-specific * data for this thread has been deallocated. * * SQLite no longer uses thread-specific data so this routine is now a * no-op. It is retained for historical compatibility.

  **Call shape [`sqlite3_thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L28701):**

  ```lm2
  db\sql\sqlite3\thread_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:192423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192423)

  Source: [sqlite3.c:192416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192416) · [sqlite3.h:6056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6056)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7e5d7b46288fb594).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\threadsafe`](../../docs/core_catalog/bindings/db.lm2#L28672)

  * CAPI3REF: Test To See If The Library Is Threadsafe * * ^The sqlite3_threadsafe() function returns zero if and only if * SQLite was compiled with mutexing code omitted due to the * [SQLITE_THREADSAFE] compile-time option being set to 0. * * SQLite can be compiled with or without mutexes. When * the [SQLITE_THREADSAFE] C preprocessor macro is 1 or 2, mutexes * are enabled and SQLite is threadsafe. When the * [SQLITE_THREADSAFE] macro is 0, * the mutexes are omitted. Without the mutexes, it is not safe * to use SQLite concurrently from more than one thread. * * Enabling mutexes incurs a measurable performance penalty. * So if speed is of utmost importance, it makes sense to disable * the mutexes. But for maximum safety, mutexes should be enabled. * ^The default behavior is for mutexes to be enabled. * * This interface can be used by an application to make sure that the * version of SQLite that it is linking against was compiled with * the desired setting of the [SQLITE_THREADSAFE] macro. * * This interface only reports on the compile-time mutex setting * of the [SQLITE_THREADSAFE] flag. If SQLite is compiled with * SQLITE_THREADSAFE=1 or =2 then mutexes are enabled by default but * can be fully or partially disabled using a call to [sqlite3_config()] * with the verbs [SQLITE_CONFIG_SINGLETHREAD], [SQLITE_CONFIG_MULTITHREAD], * or [SQLITE_CONFIG_SERIALIZED]. ^(The return value of the * sqlite3_threadsafe() function shows only the compile-time setting of * thread safety, not any run-time changes to that setting made by * sqlite3_config(). In other words, the return value from sqlite3_threadsafe() * is unchanged by calls to sqlite3_config().)^ * * See the [threading mode] documentation for additional information.

  **Call shape [`sqlite3_threadsafe`](../../docs/core_catalog/bindings/db.lm2#L28672):**

  ```lm2
  db\sql\sqlite3\threadsafe()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [sqlite3.c:188468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188468)

  Source: [sqlite3.c:188464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188464) · [sqlite3.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a59156859c2773f6).

  **Further reading:** [DevDocs: sqlite3_threadsafe](https://devdocs.io/sqlite/c3ref/threadsafe) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_threadsafe](https://www.sqlite.org/c3ref/threadsafe.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

<a id="example-capi_606884d65faa1050"></a>
#### Example: `db\sql\libversion_number`

Read the exact version number of this SQLite snapshot.

```lm2
Examples:
    usage:
        return: int
        run:
            return: db\sql\libversion_number()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_sqlite3\Examples\usage\run()
```

The check expects the native result: `3054001`.

[LMX example](../../docs/core_catalog/bindings/base_sqlite3.help.lm2#L45) · [LMX test](../../docs/core_catalog/bindings/base_sqlite3.help.lm2#L57)

Test execution status: `NOT_RUN`.
