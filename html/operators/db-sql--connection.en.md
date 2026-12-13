# Connections and options

Connections and options — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_sqlite3.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L24937) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L21527) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) · [Example](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L22182) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-connection"></a>
## Connections and options

Open a connection with database options, then configure encoding, limits and callbacks. Close it after dependent statements and results have been released.

### Opening and closing connections

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `filename`, `ppDb`, `conninfo`, `params`, `flags`, `zVfs` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `arg1` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

- [`db\sql\PQclosePortal`](../../docs/core_catalog/bindings/db.lm2#L23003)

  PQclosePortal Close a previously created portal

  **Call shape [`PQclosePortal`](../../docs/core_catalog/bindings/db.lm2#L23003):**

  ```lm2
  db\sql\postgresql_libpq\PQclosePortal(input_conn input_portal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is exactly like PQclosePrepared, but for portals.  Note that at the
  moment, libpq doesn't really expose portals to the client; but this can be
  used with a portal created by a SQL DECLARE CURSOR command.

  </details>

  **C implementation:** [fe-exec.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2556)

  Source: [fe-exec.c:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2547) · [libpq-fe.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-618) · [LMX adapter: db.lm2:22995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22995)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a0999f2735e6cf5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclosePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectPoll`](../../docs/core_catalog/bindings/db.lm2#L24127)

  ---------------- PQconnectPoll

  **Call shape [`PQconnectPoll`](../../docs/core_catalog/bindings/db.lm2#L24127):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectPoll(input_conn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Poll an asynchronous connection.

  Returns a PostgresPollingStatusType.
  Before calling this function, use select(2) to determine when data
  has arrived..

  You must call PQfinish whether or not this fails.

  This function and PQconnectStart are intended to allow connections to be
  made without blocking the execution of your program on remote I/O. However,
  there are a number of caveats:

  o	If you call PQtrace, ensure that the stream object into which you trace
  will not block.
  o	If you do not supply an IP address for the remote host (i.e. you
  supply a host name instead) then PQconnectStart will block on
  getaddrinfo.  You will be fine if using Unix sockets (i.e. by
  supplying neither a host name nor a host address).
  o	If your backend wants to use Kerberos authentication then you must
  supply both a host name and a host address, otherwise this function
  may block on gethostname.

  ----------------

  </details>

  **C implementation:** [fe-connect.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2908)

  Source: [fe-connect.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2880) · [libpq-fe.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-328) · [LMX adapter: db.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24121)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_40aedac9b316bbf2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectStart`](../../docs/core_catalog/bindings/db.lm2#L22521)

  Asynchronous (non-blocking)

  **Call shape [`PQconnectStart`](../../docs/core_catalog/bindings/db.lm2#L22521):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectStart(input_conninfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PQconnectStart

  Begins the establishment of a connection to a postgres backend through the
  postmaster using connection information in a string.

  See comment for PQconnectdb for the definition of the string format.

  Returns a PGconn*.  If NULL is returned, a malloc error has occurred, and
  you should not attempt to proceed with this connection.  If the status
  field of the connection returned is CONNECTION_BAD, an error has
  occurred. In this case you should call PQfinish on the result, (perhaps
  inspecting the error message first).  Other fields of the structure may not
  be valid if that occurs.  If the status field is not CONNECTION_BAD, then
  this stage has succeeded - call PQconnectPoll, using select(2) to see when
  this is necessary.

  See PQconnectPoll for more info.

  </details>

  **C implementation:** [fe-connect.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-948)

  Source: [fe-connect.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-928) · [libpq-fe.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-324) · [LMX adapter: db.lm2:22514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22514)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_eef84ccdc21c5c80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectdb`](../../docs/core_catalog/bindings/db.lm2#L22528)

  Synchronous (blocking)

  **Upstream usage excerpt:**

  ```c
          conninfo = argv[1];
  else
          conninfo = "dbname = postgres";

  /* Make a connection to the database */
  conn = PQconnectdb(conninfo);

  /* Check to see that the backend connection was successfully made */
  if (PQstatus(conn) != CONNECTION_OK)
  {
          fprintf(stderr, "%s", PQerrorMessage(conn));
          exit_nicely(conn);
  }
  ```

  Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Call shape [`PQconnectdb`](../../docs/core_catalog/bindings/db.lm2#L22528):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectdb(input_conninfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PQconnectdb

  establishes a connection to a postgres backend through the postmaster
  using connection information in a string.

  The conninfo string is either a whitespace-separated list of

  option = value

  definitions or a URI (refer to the documentation for details.) Value
  might be a single value containing no whitespaces or a single quoted
  string. If a single quote should appear anywhere in the value, it must be
  escaped with a backslash like \'

  Returns a PGconn* which is needed for all subsequent libpq calls, or NULL
  if a memory allocation failed.
  If the status field of the connection returned is CONNECTION_BAD,
  then some fields may be null'ed out instead of having valid values.

  You should call PQfinish (if conn is not NULL) regardless of whether this
  call succeeded.

  </details>

  **C implementation:** [fe-connect.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-820)

  Source: [fe-connect.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-796) · [libpq-fe.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-330) · [LMX adapter: db.lm2:22514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22514)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_2ddfc3605fd1818d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectdb](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/db.lm2#L24436)

  **Call shape [`PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/db.lm2#L24436):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionNeedsPassword(input_conn)
  ```

  **C implementation:** [fe-connect.c:7697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7697)

  Source: [libpq-fe.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-418) · [LMX adapter: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_c3a619e8250a7eeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionNeedsPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/db.lm2#L24441)

  **Call shape [`PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/db.lm2#L24441):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionUsedGSSAPI(input_conn)
  ```

  **C implementation:** [fe-connect.c:7723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7723)

  Source: [libpq-fe.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-420) · [LMX adapter: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_3567d8859dfc4107).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionUsedGSSAPI](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionUsedPassword`](../../docs/core_catalog/bindings/db.lm2#L24446)

  **Call shape [`PQconnectionUsedPassword`](../../docs/core_catalog/bindings/db.lm2#L24446):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionUsedPassword(input_conn)
  ```

  **C implementation:** [fe-connect.c:7712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7712)

  Source: [libpq-fe.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-419) · [LMX adapter: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_fd90d2e5a36024f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionUsedPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23733)

  This is the default handler to return a client cert password from conn->sslpassword. Apps may install it explicitly if they want to prevent openssl from ever prompting on stdin.

  **Call shape [`PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23733):**

  ```lm2
  db\sql\postgresql_libpq\PQdefaultSSLKeyPassHook_OpenSSL(input_buf input_size input_conn)
  ```

  **C implementation — source variants:** [fe-secure-openssl.c:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1936) · [fe-secure.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-497)

  Source: [fe-secure-openssl.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1930) · [libpq-fe.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-831) · [LMX adapter: db.lm2:23722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23722)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1848d80ca12651af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfinish`](../../docs/core_catalog/bindings/db.lm2#L24310)

  close the current connection and free the PGconn data structure

  **Upstream usage excerpt:**

  ```c
  #include "libpq-fe.h"

  static void
  exit_nicely(PGconn *conn)
  {
          PQfinish(conn);
          exit(1);
  }

  int
  main(int argc, char **argv)
  {
          const char *conninfo;
  ```

  Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Call shape [`PQfinish`](../../docs/core_catalog/bindings/db.lm2#L24310):**

  ```lm2
  db\sql\postgresql_libpq\PQfinish(input_conn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PQfinish: properly close a connection to the backend. Also frees
  the PGconn data structure so it shouldn't be re-used after this.

  </details>

  **C implementation:** [fe-connect.c:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5307)

  Source: [fe-connect.c:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5302) · [libpq-fe.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-342) · [LMX adapter: db.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24305)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_135fd64ce24116bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfinish](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22585)

  More detailed way to tell libpq whether it needs to initialize OpenSSL

  **Call shape [`PQinitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22585):**

  ```lm2
  db\sql\postgresql_libpq\PQinitOpenSSL(input_do_ssl input_do_crypto)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Exported function to allow application to tell us it's already initialized
  OpenSSL.  Since OpenSSL 1.1.0 it is no longer required to explicitly
  initialize libssl and libcrypto, so this is a no-op.  This function remains
  for backwards API compatibility.

  </details>

  **C implementation:** [fe-secure.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-129)

  Source: [fe-secure.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-122) · [libpq-fe.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-437) · [LMX adapter: db.lm2:22579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22579)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_9a93daf5c6108986).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinitOpenSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQreset`](../../docs/core_catalog/bindings/db.lm2#L24316)

  Synchronous (blocking)

  **Call shape [`PQreset`](../../docs/core_catalog/bindings/db.lm2#L24316):**

  ```lm2
  db\sql\postgresql_libpq\PQreset(input_conn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PQreset: resets the connection to the backend by closing the
  existing connection and creating a new one.

  </details>

  **C implementation:** [fe-connect.c:5321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5321)

  Source: [fe-connect.c:5316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5316) · [libpq-fe.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-365) · [LMX adapter: db.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24305)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_2a5e68a16c1c201c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQreset](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresetPoll`](../../docs/core_catalog/bindings/db.lm2#L24133)

  PQresetPoll: resets the connection to the backend closes the existing connection and makes a new one

  **Call shape [`PQresetPoll`](../../docs/core_catalog/bindings/db.lm2#L24133):**

  ```lm2
  db\sql\postgresql_libpq\PQresetPoll(input_conn)
  ```

  **C implementation:** [fe-connect.c:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5373)

  Source: [fe-connect.c:5367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5367) · [libpq-fe.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-363) · [LMX adapter: db.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24121)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_c1e3bbf5e177a551).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresetPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresetStart`](../../docs/core_catalog/bindings/db.lm2#L24208)

  Asynchronous (non-blocking)

  **Call shape [`PQresetStart`](../../docs/core_catalog/bindings/db.lm2#L24208):**

  ```lm2
  db\sql\postgresql_libpq\PQresetStart(input_conn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PQresetStart:
  resets the connection to the backend
  closes the existing connection and makes a new one
  Returns 1 on success, 0 on failure.

  </details>

  **C implementation:** [fe-connect.c:5354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5354)

  Source: [fe-connect.c:5347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5347) · [libpq-fe.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-361) · [LMX adapter: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_fb6b9afa7f627f9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresetStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendClosePortal`](../../docs/core_catalog/bindings/db.lm2#L22983)

  PQsendClosePortal Submit a Close Portal command, but don't wait for it to finish

  **Result:** 1 if successfully submitted
  0 if error (conn->errorMessage is set)

  **Call shape [`PQsendClosePortal`](../../docs/core_catalog/bindings/db.lm2#L22983):**

  ```lm2
  db\sql\postgresql_libpq\PQsendClosePortal(input_conn input_portal)
  ```

  <a id="worked-capi_1574e6bb85dda079"></a>
  **LMX example · `PQsendClosePortal`**

  Compare the result of `PQsendClosePortal` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := db\sql\postgresql_libpq\PQsendClosePortal(conn portal)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [fe-exec.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2586)

  Source: [fe-exec.c:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2578) · [libpq-fe.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-620) · [LMX adapter: db.lm2:22974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22974)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1574e6bb85dda079).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendClosePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22486)

  **Call shape [`PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22486):**

  ```lm2
  db\sql\postgresql_libpq\PQsetSSLKeyPassHook_OpenSSL(input_hook)
  ```

  **C implementation — source variants:** [fe-secure-openssl.c:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1960) · [fe-secure.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-491)

  Source: [libpq-fe.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-830) · [LMX adapter: db.lm2:22481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22481)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_841abab3e29dbefb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_close`](../../docs/core_catalog/bindings/db.lm2#L21738)

  apr_dbd_close: close a connection to a backend

  **Result:** APR_SUCCESS for success or error status

  **Call shape [`apr_dbd_close`](../../docs/core_catalog/bindings/db.lm2#L21738):**

  ```lm2
  db\sql\apr_util\dbd_close(input_driver input_handle)
  ```

  **C implementation:** [apr_dbd.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-276)

  Source: [apr_dbd.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-159) · [LMX adapter: db.lm2:21729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21729) · [apr_dbd.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-165) · [LMX adapter: db.lm2:21729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21729)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a0419a6ef21d4ade).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_open`](../../docs/core_catalog/bindings/db.lm2#L21872)

  apr_dbd_open: open a connection to a backend

  **Result:** APR_SUCCESS for success
  APR_EGENERAL if driver exists but connection failed

  **Call shape [`apr_dbd_open`](../../docs/core_catalog/bindings/db.lm2#L21872):**

  ```lm2
  db\sql\apr_util\dbd_open(input_driver input_pool input_params input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_dbd_open_ex

  </details>

  **C implementation:** [apr_dbd.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-235)

  Source: [apr_dbd.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-145) · [LMX adapter: db.lm2:21859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21859) · [apr_dbd.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-155) · [LMX adapter: db.lm2:21859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1dc9920e6c348060).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_open_ex`](../../docs/core_catalog/bindings/db.lm2#L21854)

  apr_dbd_open_ex: open a connection to a backend

  **Result:** APR_SUCCESS for success
  APR_EGENERAL if driver exists but connection failed

  **Call shape [`apr_dbd_open_ex`](../../docs/core_catalog/bindings/db.lm2#L21854):**

  ```lm2
  db\sql\apr_util\dbd_open_ex(input_driver input_pool input_params input_handle input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PostgreSQL: the params is passed directly to the PQconnectdb()
  function (check PostgreSQL documentation for more details on the syntax). SQLite2: the params is split on a colon, with the first part used
  as the filename and second part converted to an integer and used as file
  mode. SQLite3: the params is passed directly to the sqlite3_open()
  function as a filename to be opened (check SQLite3 documentation for more
  details).

  Oracle: the params can have "user", "pass", "dbname" and "server"
  keys, each followed by an equal sign and a value. Such key/value pairs can
  be delimited by space, CR, LF, tab, semicolon, vertical bar or comma. MySQL: the params can have "host", "port", "user", "pass",
  "dbname", "sock", "flags" "fldsz", "group" and "reconnect" keys, each
  followed by an equal sign and a value.

  Such key/value pairs can be
  delimited by space, CR, LF, tab, semicolon, vertical bar or comma. For
  now, "flags" can only recognise CLIENT_FOUND_ROWS (check MySQL manual for
  details). The value associated with "fldsz" determines maximum amount of
  memory (in bytes) for each of the fields in the result set of prepared
  statements.

  By default, this value is 1 MB. The value associated with
  "group" determines which group from configuration file to use (see
  MYSQL_READ_DEFAULT_GROUP option of mysql_options() in MySQL manual). Reconnect is set to 1 by default (i.e. true).

  </details>

  **C implementation:** [apr_dbd.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-213)

  Source: [apr_dbd.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-108) · [LMX adapter: db.lm2:21839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21839) · [apr_dbd.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-140) · [LMX adapter: db.lm2:21839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21839)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_75d9368837832de1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\close`](../../docs/core_catalog/bindings/db.lm2#L29099)

  Closing A Database Connection

  **Call shape [`sqlite3_close`](../../docs/core_catalog/bindings/db.lm2#L29099):**

  ```lm2
  db\sql\sqlite3\close(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Closing A Database Connection

  The sqlite3_close() and sqlite3_close_v2() routines are destructors for the sqlite3 object. Calls to sqlite3_close() and sqlite3_close_v2() return `SQLITE_OK` if the sqlite3 object is successfully destroyed and all associated resources are deallocated.

  Ideally, applications should finalize (`sqlite3_finalize`) all prepared statements, close (`sqlite3_blob_close`) all BLOB handles, and finish (`sqlite3_backup_finish`) all `sqlite3_backup` objects associated with the sqlite3 object prior to attempting to close the object. If the database connection is associated with unfinalized prepared statements, BLOB handlers, and/or unfinished sqlite3_backup objects then sqlite3_close() will leave the database connection open and return `SQLITE_BUSY`.

  If sqlite3_close_v2() is called with unfinalized prepared statements, unclosed BLOB handlers, and/or unfinished sqlite3_backups, it returns `SQLITE_OK` regardless, but instead of deallocating the database connection immediately, it marks the database connection as an unusable "zombie" and makes arrangements to automatically deallocate the database connection after all prepared statements are finalized, all BLOB handles are closed, and all backups have finished.

  The sqlite3_close_v2() interface is intended for use with host languages that are garbage collected, and where the order in which destructors are called is arbitrary.

  If an sqlite3 object is destroyed while a transaction is open, the transaction is automatically rolled back.

  The C parameter to sqlite3_close(C) and sqlite3_close_v2(C) must be either a NULL pointer or an sqlite3 object pointer obtained from `sqlite3_open()`, `sqlite3_open16()`, or `sqlite3_open_v2()`, and not previously closed. Calling sqlite3_close() or sqlite3_close_v2() with a NULL pointer argument is a harmless no-op.

  Two variations on the public interface for closing a database
  * connection. The sqlite3_close() version returns SQLITE_BUSY and
  * leaves the connection open if there are unfinalized prepared
  * statements or unfinished sqlite3_backups.  The sqlite3_close_v2()
  * version forces the connection to become a zombie if there are
  * unclosed resources, and arranges for deallocation when the last
  * prepare statement or sqlite3_backup closes.

  </details>

  **C implementation:** [sqlite3.c:189735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189735)

  Source: [sqlite3.c:189726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189726) · [sqlite3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-318) · [LMX adapter: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_cb59b44b1ad13b08).

  **Further reading:** [DevDocs: sqlite3_close](https://devdocs.io/sqlite/c3ref/close) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_close](https://www.sqlite.org/c3ref/close.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\close_v2`](../../docs/core_catalog/bindings/db.lm2#L29105)

  **Call shape [`sqlite3_close_v2`](../../docs/core_catalog/bindings/db.lm2#L29105):**

  ```lm2
  db\sql\sqlite3\close_v2(input_arg1)
  ```

  **C implementation:** [sqlite3.c:189736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189736)

  Source: [sqlite3.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-357) · [LMX adapter: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29079) · [sqlite3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-262) · [LMX adapter: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f934fefe31fd494d).

  **Further reading:** [DevDocs: sqlite3_close_v2](https://devdocs.io/sqlite/c3ref/close) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_close_v2](https://www.sqlite.org/c3ref/close.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open`](../../docs/core_catalog/bindings/db.lm2#L25224)

  Opening A New Database Connection

  **Call shape [`sqlite3_open`](../../docs/core_catalog/bindings/db.lm2#L25224):**

  ```lm2
  db\sql\sqlite3\open(input_filename input_ppDb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Opening A New Database Connection

  These routines open an SQLite database file as specified by the filename argument. The filename argument is interpreted as UTF-8 for sqlite3_open() and sqlite3_open_v2() and as UTF-16 in the native byte order for sqlite3_open16(). A database connection handle is usually returned in *ppDb, even if an error occurs.

  The only exception is that if SQLite is unable to allocate memory to hold the sqlite3 object, a NULL will be written into *ppDb instead of a pointer to the sqlite3 object. If the database is opened (and/or created) successfully, then `SQLITE_OK` is returned. Otherwise an error code is returned.

  The `sqlite3_errmsg()` or `sqlite3_errmsg16()` routines can be used to obtain an English language description of the error following a failure of any of the sqlite3_open() routines.

  The default encoding will be UTF-8 for databases created using sqlite3_open() or sqlite3_open_v2(). The default encoding for databases created using sqlite3_open16() will be UTF-16 in the native byte order.

  Whether or not an error occurs when it is opened, resources associated with the database connection handle should be released by passing it to `sqlite3_close()` when it is no longer required.

  The sqlite3_open_v2() interface works like sqlite3_open() except that it accepts two additional parameters for additional control over the new database connection. The flags parameter to sqlite3_open_v2() must include, at a minimum, one of the following three flag combinations:

  #### `SQLITE_OPEN_READONLY`

  The database is opened in read-only mode. If the database does not already exist, an error is returned.

  #### `SQLITE_OPEN_READWRITE`

  The database is opened for reading and writing if possible, or reading only if the file is write protected by the operating system. In either case the database must already exist, otherwise an error is returned. For historical reasons, if opening in read-write mode fails due to OS-level permissions, an attempt is made to open it in read-only mode. `sqlite3_db_readonly()` can be used to determine whether the database is actually read-write.

  #### `SQLITE_OPEN_READWRITE` | `SQLITE_OPEN_CREATE`

  The database is opened for reading and writing, and is created if it does not already exist. This is the behavior that is always used for sqlite3_open() and sqlite3_open16().

  In addition to the required flags, the following optional flags are also supported:

  #### `SQLITE_OPEN_URI`

  The filename can be interpreted as a URI if this flag is set.

  #### `SQLITE_OPEN_MEMORY`

  The database will be opened as an in-memory database. The database is named by the "filename" argument for the purposes of cache-sharing, if shared cache mode is enabled, but the "filename" is otherwise ignored.

  #### `SQLITE_OPEN_NOMUTEX`

  The new database connection will use the "multi-thread" threading mode. This means that separate threads are allowed to use SQLite at the same time, as long as each thread is using a different database connection.

  #### `SQLITE_OPEN_FULLMUTEX`

  The new database connection will use the "serialized" threading mode. This means the multiple threads can safely attempt to use the same database connection at the same time. (Mutexes will block any actual concurrency, but in this mode there is no harm in trying.)

  #### `SQLITE_OPEN_SHAREDCACHE`

  The database is opened with shared cache enabled, overriding the default shared cache setting provided by `sqlite3_enable_shared_cache()`. The use of shared cache mode is discouraged and hence shared cache capabilities may be omitted from many builds of SQLite. In such cases, this option is a no-op.

  #### `SQLITE_OPEN_PRIVATECACHE`

  The database is opened with shared cache disabled, overriding the default shared cache setting provided by `sqlite3_enable_shared_cache()`.

  #### `SQLITE_OPEN_EXRESCODE`

  The database connection comes up in "extended result code mode". In other words, the database behaves as if sqlite3_extended_result_codes(db,1) were called on the database connection as soon as the connection is created. In addition to setting the extended result code mode, this flag also causes `sqlite3_open_v2()` to return an extended result code.

  #### `SQLITE_OPEN_NOFOLLOW`

  The database filename is not allowed to contain a symbolic link

  If the 3rd parameter to sqlite3_open_v2() is not one of the required combinations shown above optionally combined with other SQLITE_OPEN_* bits (`SQLITE_OPEN_READONLY`) then the behavior is undefined. Historic versions of SQLite have silently ignored surplus bits in the flags parameter to sqlite3_open_v2(), however that behavior might not be carried through into future versions of SQLite and so applications should not rely upon it. Note in particular that the SQLITE_OPEN_EXCLUSIVE flag is a no-op for sqlite3_open_v2().

  The SQLITE_OPEN_EXCLUSIVE does *not* cause the open to fail if the database already exists. The SQLITE_OPEN_EXCLUSIVE flag is intended for use by the VFS interface (`sqlite3_vfs`) only, and not by sqlite3_open_v2().

  The fourth parameter to sqlite3_open_v2() is the name of the `sqlite3_vfs` object that defines the operating system interface that the new database connection should use. If the fourth parameter is a NULL pointer then the default `sqlite3_vfs` object is used.

  If the filename is ":memory:", then a private, temporary in-memory database is created for the connection. This in-memory database will vanish when the database connection is closed. Future versions of SQLite might make use of additional special filenames that begin with the ":" character. It is recommended that when a database filename actually does begin with a ":" character you should prefix the filename with a pathname such as "./" to avoid ambiguity.

  If the filename is an empty string, then a private, temporary on-disk database will be created. This private database will be automatically deleted as soon as the database connection is closed.

  #### URI Filenames

  If URI filename interpretation is enabled, and the filename argument begins with "file:", then the filename is interpreted as a URI. URI filename interpretation is enabled if the `SQLITE_OPEN_URI` flag is set in the third argument to sqlite3_open_v2(), or if it has been enabled globally using the `SQLITE_CONFIG_URI` option with the `sqlite3_config()` method or by the `SQLITE_USE_URI` compile-time option. URI filename interpretation is turned off by default, but future releases of SQLite might enable URI filename interpretation by default. See "URI filenames" for additional information.

  URI filenames are parsed according to RFC 3986. If the URI contains an authority, then it must be either an empty string or the string "localhost". If the authority is not an empty string or "localhost", an error is returned to the caller. The fragment component of a URI, if present, is ignored.

  SQLite uses the path component of the URI as the name of the disk file which contains the database. If the path begins with a '/' character, then it is interpreted as an absolute path. If the path does not begin with a '/' (meaning that the authority section is omitted from the URI) then the path is interpreted as a relative path. On windows, the first component of an absolute path is a drive specification (e.g. "C:").

  The query component of a URI may contain parameters that are interpreted either by SQLite itself, or by a custom VFS implementation (`VFS`). SQLite and its built-in VFSes interpret the following query parameters:

  -  vfs : The "vfs" parameter may be used to specify the name of a VFS object that provides the operating system interface that should be used to access the database file on disk. If this option is set to an empty string the default VFS object is used. Specifying an unknown VFS is an error. If sqlite3_open_v2() is used and the vfs option is present, then the VFS specified by the option takes precedence over the value passed as the fourth parameter to sqlite3_open_v2().

  -  mode : The mode parameter may be set to either "ro", "rw", "rwc", or "memory". Attempting to set it to any other value is an error. If "ro" is specified, then the database is opened for read-only access, just as if the `SQLITE_OPEN_READONLY` flag had been set in the third argument to sqlite3_open_v2(). If the mode option is set to "rw", then the database is opened for read-write (but not create) access, as if SQLITE_OPEN_READWRITE (but not SQLITE_OPEN_CREATE) had been set. Value "rwc" is equivalent to setting both SQLITE_OPEN_READWRITE and SQLITE_OPEN_CREATE. If the mode option is set to "memory" then a pure in-memory database that never reads or writes from disk is used. It is an error to specify a value for the mode parameter that is less restrictive than that specified by the flags passed in the third parameter to sqlite3_open_v2().

  -  cache : The cache parameter may be set to either "shared" or "private". Setting it to "shared" is equivalent to setting the SQLITE_OPEN_SHAREDCACHE bit in the flags argument passed to sqlite3_open_v2(). Setting the cache parameter to "private" is equivalent to setting the SQLITE_OPEN_PRIVATECACHE bit. If sqlite3_open_v2() is used and the "cache" parameter is present in a URI filename, its value overrides any behavior requested by setting SQLITE_OPEN_PRIVATECACHE or SQLITE_OPEN_SHAREDCACHE flag.

  -  psow : The psow parameter indicates whether or not the powersafe overwrite property does or does not apply to the storage media on which the database file resides.

  -  nolock : The nolock parameter is a boolean query parameter which if set disables file locking in rollback journal modes. This is useful for accessing a database on a filesystem that does not support locking. Caution: Database corruption might result if two or more processes write to the same database and any one of those processes uses nolock=1.

  -  immutable : The immutable parameter is a boolean query parameter that indicates that the database file is stored on read-only media. When immutable is set, SQLite assumes that the database file cannot be changed, even by a process with higher privilege, and so the database is opened read-only and all locking and change detection is disabled. Caution: Setting the immutable property on a database file that does in fact change can result in incorrect query results and/or `SQLITE_CORRUPT` errors.

  See also: `SQLITE_IOCAP_IMMUTABLE`.

  Specifying an unknown parameter in the query component of a URI is not an error. Future versions of SQLite might understand additional query parameters. See "query parameters with special meaning to SQLite" for additional information.

  #### URI filename examples

  <table border="1" align=center cellpadding=5> <tr><th> URI filenames <th> Results <tr><td> file:data.db <td> Open the file "data.db" in the current directory. <tr><td> file:/home/fred/data.db file:///home/fred/data.db file://localhost/home/fred/data.db <td> Open the database file "/home/fred/data.db". <tr><td> file://darkstar/home/fred/data.db <td> An error. "darkstar" is not a recognized authority. <tr><td style="white-space:nowrap"> file:///C:/Documents%20and%20Settings/fred/Desktop/data.db <td> Windows only: Open the file "data.db" on fred's desktop on drive C:. Note that the %20 escaping in this example is not strictly necessary - space characters can be used literally in URI filenames. <tr><td> file:data.db?mode=ro&cache=private <td> Open file "data.db" in the current directory for read-only access. Regardless of whether or not shared-cache mode is enabled by default, use a private cache. <tr><td> file:/home/fred/data.db?vfs=unix-dotfile <td> Open file "/home/fred/data.db". Use the special VFS "unix-dotfile" that uses dot-files in place of posix advisory locking. <tr><td> file:data.db?mode=readonly <td> An error. "readonly" is not a valid option for the "mode" parameter. Use "ro" instead: "file:data.db?mode=ro". </table>

  URI hexadecimal escape sequences (%HH) are supported within the path and query components of a URI. A hexadecimal escape sequence consists of a percent sign - "%" - followed by exactly two hexadecimal digits specifying an octet value. Before the path or query components of a URI filename are interpreted, they are encoded using UTF-8 and all hexadecimal escape sequences replaced by a single byte containing the corresponding octet. If this process generates an invalid UTF-8 encoding, the results are undefined.

  Note to Windows users: The encoding used for the filename argument of sqlite3_open() and sqlite3_open_v2() must be UTF-8, not whatever codepage is currently defined. Filenames containing international characters must be converted to UTF-8 prior to passing them into sqlite3_open() or sqlite3_open_v2().

  Note to Windows Runtime users: The temporary directory must be set prior to calling sqlite3_open() or sqlite3_open_v2(). Otherwise, various features that require the use of temporary files may fail.

  See also: `sqlite3_temp_directory`

  Open a new database handle.

  </details>

  **C implementation:** [sqlite3.c:192104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192104)

  Source: [sqlite3.c:192101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192101) · [sqlite3.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-3750) · [LMX adapter: db.lm2:25212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b1344ff538ee4437).

  **Further reading:** [DevDocs: sqlite3_open](https://devdocs.io/sqlite/c3ref/open) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_open](https://www.sqlite.org/c3ref/open.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open16`](../../docs/core_catalog/bindings/db.lm2#L25266)

  * Open a new database handle.

  **Call shape [`sqlite3_open16`](../../docs/core_catalog/bindings/db.lm2#L25266):**

  ```lm2
  db\sql\sqlite3\open16(input_filename input_ppDb)
  ```

  **C implementation:** [sqlite3.c:192124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192124)

  Source: [sqlite3.c:192121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192121) · [sqlite3.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4032) · [LMX adapter: db.lm2:25258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25258)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f3f4e2577c4c258b).

  **Further reading:** [DevDocs: sqlite3_open16](https://devdocs.io/sqlite/c3ref/open) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_open16](https://www.sqlite.org/c3ref/open.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open_v2`](../../docs/core_catalog/bindings/db.lm2#L25240)

  **Call shape [`sqlite3_open_v2`](../../docs/core_catalog/bindings/db.lm2#L25240):**

  ```lm2
  db\sql\sqlite3\open_v2(input_filename input_ppDb input_flags input_zVfs)
  ```

  **C implementation:** [sqlite3.c:192111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192111)

  Source: [sqlite3.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4036) · [LMX adapter: db.lm2:25229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25229) · [sqlite3.c:4358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-4358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_bfa0ea99e1c243fe).

  **Further reading:** [DevDocs: sqlite3_open_v2](https://devdocs.io/sqlite/c3ref/open) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_open_v2](https://www.sqlite.org/c3ref/open.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Connection and access settings

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `conninfo`, `connOptions`, `flags` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `ms`, `varargs`, `encoding`, `op`, `N` | A timeout, encoding, option code or a particular database/file. For socket waiting, forRead/forWrite selects events and end_time sets the deadline. |
| `arg1`, `arg2`, `arg3` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

- [`db\sql\PQclientEncoding`](../../docs/core_catalog/bindings/db.lm2#L24431)

  **Call shape [`PQclientEncoding`](../../docs/core_catalog/bindings/db.lm2#L24431):**

  ```lm2
  db\sql\postgresql_libpq\PQclientEncoding(input_conn)
  ```

  **C implementation:** [fe-connect.c:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7734)

  Source: [libpq-fe.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-421) · [LMX adapter: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_8dde6bdd53981b7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfo`](../../docs/core_catalog/bindings/db.lm2#L24301)

  return the connection options used by a live connection

  **Call shape [`PQconninfo`](../../docs/core_catalog/bindings/db.lm2#L24301):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfo(input_conn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the connection options used for the connection

  </details>

  **C implementation:** [fe-connect.c:7421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7421)

  Source: [fe-connect.c:7417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7417) · [libpq-fe.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-351) · [LMX adapter: db.lm2:24295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24295)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6cf3398d17f83664).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconninfo](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfoFree`](../../docs/core_catalog/bindings/db.lm2#L24358)

  free the data structure returned by PQconndefaults() or PQconninfoParse()

  **Call shape [`PQconninfoFree`](../../docs/core_catalog/bindings/db.lm2#L24358):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfoFree(input_connOptions)
  ```

  **C implementation:** [fe-connect.c:7465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7465)

  Source: [libpq-fe.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-354) · [LMX adapter: db.lm2:24353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24353) · [libpq-fe.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-355) · [LMX adapter: db.lm2:24353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24353)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_52121c86e83cf04b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconninfoFree](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfoParse`](../../docs/core_catalog/bindings/db.lm2#L22693)

  parse connection options in same way as PQconnectdb

  **Call shape [`PQconninfoParse`](../../docs/core_catalog/bindings/db.lm2#L22693):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfoParse(input_conninfo input_errmsg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PQconninfoParse

  Parse a string like PQconnectdb() would do and return the
  resulting connection options array.  NULL is returned on failure.
  The result contains only options specified directly in the string,
  not any possible default values.

  If errmsg isn't NULL, *errmsg is set to NULL on success, or a malloc'd
  string on failure (use PQfreemem to free it).  In out-of-memory conditions
  both *errmsg and the result could be NULL.

  NOTE: the returned array is dynamically allocated and should
  be freed when no longer needed via PQconninfoFree().

  </details>

  **C implementation:** [fe-connect.c:6181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-6181)

  Source: [fe-connect.c:6165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-6165) · [libpq-fe.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-348) · [LMX adapter: db.lm2:22684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22684)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_40dd27759e00f603).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconninfoParse](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

  <a id="scenario-more_data_libpq_conninfo"></a>
  **Validate PostgreSQL connection settings locally**

  Parse PostgreSQL connection settings without contacting a server. PQconninfoParse returns an array of named options terminated by a null keyword.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/postgresql_postgresql_libpq.lm2"

  LibpqConninfo:
      return: int
      run:
          @char: error := 0
          @db\sql\postgresql_libpq\PQconninfoOption: options := db\sql\PQconninfoParse("host=localhost dbname=example user=reader", @error)
          int:
              databaseFound := 0
              userFound := 0
          Standard\assert(options != 0 && error = 0)
          @db\sql\postgresql_libpq\PQconninfoOption: option := options
          while: option\keyword != 0
              if: Standard\strcmp(option\keyword, "dbname") = 0
                  databaseFound := option\val != 0 && Standard\strcmp(option\val, "example") = 0
              if: Standard\strcmp(option\keyword, "user") = 0
                  userFound := option\val != 0 && Standard\strcmp(option\val, "reader") = 0
              option := LibpqNative\nextOption(option)
          Standard\assert(databaseFound && userFound)
          db\sql\PQconninfoFree(options)
          options := db\sql\PQconninfoParse("unknown_example_option=1", @error)
          Standard\assert(options = 0 && error != 0)
          db\sql\PQfreemem(error)
          Standard\puts("PostgreSQL settings: database example, user reader; invalid option rejected")
          return: 0
  ```

  Verify database example and user reader. An unknown option is rejected; libpq uses separate functions to free the error string and option array.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libpq_conninfo.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libpq_conninfo.lm3&lang=en&ref=main#line-1)

- [`db\sql\PQisBusy`](../../docs/core_catalog/bindings/db.lm2#L24190)

  Routines for managing an asynchronous query

  **Call shape [`PQisBusy`](../../docs/core_catalog/bindings/db.lm2#L24190):**

  ```lm2
  db\sql\postgresql_libpq\PQisBusy(input_conn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PQisBusy
  Return true if PQgetResult would block waiting for input.

  </details>

  **C implementation:** [fe-exec.c:2048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2048)

  Source: [fe-exec.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2042) · [libpq-fe.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-532) · [LMX adapter: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_eb9f0e6c4b851751).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisBusy](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoptions`](../../docs/core_catalog/bindings/db.lm2#L24505)

  **Call shape [`PQoptions`](../../docs/core_catalog/bindings/db.lm2#L24505):**

  ```lm2
  db\sql\postgresql_libpq\PQoptions(input_conn)
  ```

  **C implementation:** [fe-connect.c:7573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7573)

  Source: [libpq-fe.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-406) · [LMX adapter: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_659cd3481e2a06ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoptions](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetClientEncoding`](../../docs/core_catalog/bindings/db.lm2#L22946)

  **Call shape [`PQsetClientEncoding`](../../docs/core_catalog/bindings/db.lm2#L22946):**

  ```lm2
  db\sql\postgresql_libpq\PQsetClientEncoding(input_conn input_encoding)
  ```

  **C implementation:** [fe-connect.c:7742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7742)

  Source: [libpq-fe.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-422) · [LMX adapter: db.lm2:22939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22939)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_c0ec5f7560a1f09c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetClientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslAttribute`](../../docs/core_catalog/bindings/db.lm2#L22935)

  **Call shape [`PQsslAttribute`](../../docs/core_catalog/bindings/db.lm2#L22935):**

  ```lm2
  db\sql\postgresql_libpq\PQsslAttribute(input_conn input_attribute_name)
  ```

  **C implementation — source variants:** [fe-secure-openssl.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1703) · [fe-secure.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-464)

  Source: [libpq-fe.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-427) · [LMX adapter: db.lm2:22928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22928)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_e13bce1f165db1d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslAttribute](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslAttributeNames`](../../docs/core_catalog/bindings/db.lm2#L24142)

  **Call shape [`PQsslAttributeNames`](../../docs/core_catalog/bindings/db.lm2#L24142):**

  ```lm2
  db\sql\postgresql_libpq\PQsslAttributeNames(input_conn)
  ```

  **C implementation — source variants:** [fe-secure-openssl.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1676) · [fe-secure.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-470)

  Source: [libpq-fe.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-428) · [LMX adapter: db.lm2:24137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24137)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_168a90da81afb603).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslAttributeNames](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslInUse`](../../docs/core_catalog/bindings/db.lm2#L24233)

  SSL information functions

  **Call shape [`PQsslInUse`](../../docs/core_catalog/bindings/db.lm2#L24233):**

  ```lm2
  db\sql\postgresql_libpq\PQsslInUse(input_conn)
  ```

  **C implementation:** [fe-secure.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-103)

  Source: [libpq-fe.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-424) · [LMX adapter: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [libpq-fe.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-425) · [LMX adapter: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6437f8275ec19391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslInUse](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslStruct`](../../docs/core_catalog/bindings/db.lm2#L23099)

  **Call shape [`PQsslStruct`](../../docs/core_catalog/bindings/db.lm2#L23099):**

  ```lm2
  db\sql\postgresql_libpq\PQsslStruct(input_conn input_struct_name)
  ```

  **C implementation — source variants:** [fe-secure-openssl.c:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1666) · [fe-secure.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-458)

  Source: [libpq-fe.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-426) · [LMX adapter: db.lm2:23092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23092)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_ebbc602c948bdeef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslStruct](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\busy_handler`](../../docs/core_catalog/bindings/db.lm2#L27734)

  Register A Callback To Handle SQLITE_BUSY Errors

  **Call shape [`sqlite3_busy_handler`](../../docs/core_catalog/bindings/db.lm2#L27734):**

  ```lm2
  db\sql\sqlite3\busy_handler(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Register A Callback To Handle SQLITE_BUSY Errors

  The sqlite3_busy_handler(D,X,P) routine sets a callback function X that might be invoked with argument P whenever an attempt is made to access a database table associated with database connection D when another thread or process has the table locked. The sqlite3_busy_handler() interface is used to implement `sqlite3_busy_timeout()` and PRAGMA busy_timeout.

  If the busy callback is NULL, then `SQLITE_BUSY` is returned immediately upon encountering the lock. If the busy callback is not NULL, then the callback might be invoked with two arguments.

  The first argument to the busy handler is a copy of the void* pointer which is the third argument to sqlite3_busy_handler(). The second argument to the busy handler callback is the number of times that the busy handler has been invoked previously for the same locking event. If the busy callback returns 0, then no additional attempts are made to access the database and `SQLITE_BUSY` is returned to the application. If the callback returns non-zero, then another attempt is made to access the database and the cycle repeats.

  The presence of a busy handler does not guarantee that it will be invoked when there is lock contention. If SQLite determines that invoking the busy handler could result in a deadlock, it will go ahead and return `SQLITE_BUSY` to the application instead of invoking the busy handler. Consider a scenario where one process is holding a read lock that it is trying to promote to a reserved lock and a second process is holding a reserved lock that it is trying to promote to an exclusive lock.

  The first process cannot proceed because it is blocked by the second and the second process cannot proceed because it is blocked by the first. If both processes invoke the busy handlers, neither will make any progress. Therefore, SQLite returns `SQLITE_BUSY` for the first process, hoping that this will induce the first process to release its read lock and allow the second process to proceed.

  The default busy callback is NULL.

  There can only be a single busy handler defined for each database connection. Setting a new busy handler clears any previously set handler. Note that calling `sqlite3_busy_timeout()` or evaluating PRAGMA busy_timeout=N will change the busy handler and thus clear any previously set busy handler.

  The busy callback should not take any actions which modify the database connection that invoked the busy handler. In other words, the busy handler is not reentrant. Any such actions result in undefined behavior.

  A busy handler must not close the database connection or prepared statement that invoked the busy handler.

  This routine sets the busy callback for an Sqlite database to the
  * given callback function with the given argument.

  </details>

  **C implementation:** [sqlite3.c:190170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190170)

  Source: [sqlite3.c:190166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190166) · [sqlite3.h:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-3009) · [LMX adapter: db.lm2:27721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27721)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fe74d2bb7cd96f4d).

  **Further reading:** [DevDocs: sqlite3_busy_handler](https://devdocs.io/sqlite/c3ref/busy_handler) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_busy_handler](https://www.sqlite.org/c3ref/busy_handler.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L27123)

  Set A Busy Timeout

  **Call shape [`sqlite3_busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L27123):**

  ```lm2
  db\sql\sqlite3\busy_timeout(input_arg1 input_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set A Busy Timeout

  This routine sets a busy handler (`sqlite3_busy_handler`) that sleeps for a specified amount of time when a table is locked. The handler will sleep multiple times until at least "ms" milliseconds of sleeping have accumulated. After at least "ms" milliseconds of sleeping, the handler returns 0 which causes `sqlite3_step()` to return `SQLITE_BUSY`.

  Calling this routine with an argument less than or equal to zero turns off all busy handlers.

  There can only be a single busy handler for a particular database connection at any given moment. If another busy handler was defined (using `sqlite3_busy_handler()`) prior to calling this routine, that other busy handler is cleared.

  See also: PRAGMA busy_timeout

  This routine installs a default busy handler that waits for the
  * specified number of milliseconds before returning 0.

  </details>

  **C implementation:** [sqlite3.c:190227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190227)

  Source: [sqlite3.c:190223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190223) · [sqlite3.h:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-3070) · [LMX adapter: db.lm2:27111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_38df05db6916d7dd).

  **Further reading:** [DevDocs: sqlite3_busy_timeout](https://devdocs.io/sqlite/c3ref/busy_timeout) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_busy_timeout](https://www.sqlite.org/c3ref/busy_timeout.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L25058)

  * Return the N-th compile-time option string. If N is out of range, * return a NULL pointer.

  **Call shape [`sqlite3_compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L25058):**

  ```lm2
  db\sql\sqlite3\compileoption_get(input_N)
  ```

  <a id="worked-capi_5ef40bfcfae99a6b"></a>
  **LMX example · `sqlite3_compileoption_get`**

  Save the address returned by `compileoption_get` and check it before accessing the data.

  ```lm2
  const: @char: address := db\sql\sqlite3\compileoption_get(N)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [sqlite3.c:193615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193615)

  Source: [sqlite3.c:193611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193611) · [sqlite3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-217) · [LMX adapter: db.lm2:25052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25052)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5ef40bfcfae99a6b).

  **Further reading:** [DevDocs: sqlite3_compileoption_get](https://devdocs.io/sqlite/c3ref/compileoption_get) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_compileoption_get](https://www.sqlite.org/c3ref/compileoption_get.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L25013)

  Run-Time Library Compilation Options Diagnostics

  **Call shape [`sqlite3_compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L25013):**

  ```lm2
  db\sql\sqlite3\compileoption_used(input_zOptName)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Run-Time Library Compilation Options Diagnostics

  The sqlite3_compileoption_used() function returns 0 or 1 indicating whether the specified option was defined at compile time. The SQLITE_ prefix may be omitted from the option name passed to sqlite3_compileoption_used().

  The sqlite3_compileoption_get() function allows iterating over the list of options that were defined at compile time by returning the N-th compile time option string. If N is out of range, sqlite3_compileoption_get() returns a NULL pointer. The SQLITE_ prefix is omitted from any strings returned by sqlite3_compileoption_get().

  Support for the diagnostic functions sqlite3_compileoption_used() and sqlite3_compileoption_get() may be omitted by specifying the `SQLITE_OMIT_COMPILEOPTION_DIAGS` option at compile time.

  See also: SQL functions sqlite_compileoption_used() and sqlite_compileoption_get() and the compile_options pragma.

  Given the name of a compile-time option, return true if that option
  * was used and false if not.
  *
  * The name can optionally begin with "SQLITE_" but the "SQLITE_" prefix
  * is not required for a match.

  </details>

  **C implementation:** [sqlite3.c:193582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193582)

  Source: [sqlite3.c:193575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193575) · [sqlite3.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-193) · [LMX adapter: db.lm2:25004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25004)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_741f8af29f4db37b).

  **Further reading:** [DevDocs: sqlite3_compileoption_used](https://devdocs.io/sqlite/c3ref/compileoption_get) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_compileoption_used](https://www.sqlite.org/c3ref/compileoption_get.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ef68998fd2592423)

  Configuring The SQLite Library

  **Call form `sqlite3_config`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  Configuring The SQLite Library

  The sqlite3_config() interface is used to make global configuration changes to SQLite in order to tune SQLite to the specific needs of the application. The default configuration is recommended for most applications and so this routine is usually not necessary. It is provided to support rare applications with unusual needs.

  The sqlite3_config() interface is not threadsafe. The application must ensure that no other SQLite interfaces are invoked by other threads while sqlite3_config() is running.

  The first argument to sqlite3_config() is an integer configuration option that determines what property of SQLite is to be configured. Subsequent arguments vary depending on the configuration option in the first argument.

  For most configuration options, the sqlite3_config() interface may only be invoked prior to library initialization using `sqlite3_initialize()` or after shutdown by `sqlite3_shutdown()`. The exceptional configuration options that may be invoked at any time are called "anytime configuration options". If sqlite3_config() is called after `sqlite3_initialize()` and before `sqlite3_shutdown()` with a first argument that is not an anytime configuration option, then the sqlite3_config() call will return SQLITE_MISUSE. Note, however, that sqlite3_config() can be called as part of the implementation of an application-defined `sqlite3_os_init()`.

  When a configuration option is set, sqlite3_config() returns `SQLITE_OK`. If the option is unknown or SQLite is unable to set the option then this routine returns a non-zero error code.

  </details>

  **C implementation:** [sqlite3.c:188794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-188794)

  Source: [sqlite3.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-1694) · [LMX description: base_sqlite3.lmx:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=en#line-147) · [sqlite3.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-1729) · [LMX description: base_sqlite3.lmx:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=en#line-147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ef68998fd2592423).

  **Further reading:** [DevDocs: sqlite3_config](https://devdocs.io/sqlite/c3ref/config) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_config](https://www.sqlite.org/c3ref/config.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_807cf0845ec7fe13)

  Configure database connections

  **Call form `sqlite3_db_config`:** variadic arguments require a finite typed specialization

  <details>
  <summary>Details from the library documentation</summary>

  Configure database connections

  The sqlite3_db_config() interface is used to make configuration changes to a database connection. The interface is similar to `sqlite3_config()` except that the changes apply to a single database connection (specified in the first argument).

  The second argument to sqlite3_db_config(D,V,...) is the configuration verb (`SQLITE_DBCONFIG_LOOKASIDE`) - an integer code that indicates what aspect of the database connection is being configured. Subsequent arguments vary depending on the configuration verb.

  Calls to sqlite3_db_config() return SQLITE_OK if and only if the call is considered successful.

  </details>

  **C implementation:** [sqlite3.c:189318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189318)

  Source: [sqlite3.h:1731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-1731) · [LMX description: base_sqlite3.lmx:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=en#line-162) · [sqlite3.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-1748) · [LMX description: base_sqlite3.lmx:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=en#line-162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_807cf0845ec7fe13).

  **Further reading:** [DevDocs: sqlite3_db_config](https://devdocs.io/sqlite/c3ref/db_config) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_config](https://www.sqlite.org/c3ref/db_config.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L27240)

  Set the Setlk Timeout

  **Call shape [`sqlite3_setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L27240):**

  ```lm2
  db\sql\sqlite3\setlk_timeout(input_arg1 input_ms input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the Setlk Timeout

  This routine is only useful in SQLITE_ENABLE_SETLK_TIMEOUT builds. If the VFS supports blocking locks, it sets the timeout in ms used by eligible locks taken on wal mode databases by the specified database handle. In non-SQLITE_ENABLE_SETLK_TIMEOUT builds, or if the VFS does not support blocking locks, this function is a no-op.

  Passing 0 to this function disables blocking locks altogether. Passing -1 to this function requests that the VFS blocks for a long time - indefinitely if possible. The results of passing any other negative value are undefined.

  Internally, each SQLite database handle stores two timeout values - the busy-timeout (used for rollback mode databases, or if the VFS does not support blocking locks) and the setlk-timeout (used for blocking locks on wal-mode databases). The sqlite3_busy_timeout() method sets both values, this function sets only the setlk-timeout value. Therefore, to configure separate busy-timeout and setlk-timeout values for a single database handle, call sqlite3_busy_timeout() followed by this function.

  Whenever the number of connections to a wal mode database falls from 1 to 0, the last connection takes an exclusive lock on the database, then checkpoints and deletes the wal file. While it is doing this, any new connection that tries to read from the database fails with an SQLITE_BUSY error. Or, if the SQLITE_SETLK_BLOCK_ON_CONNECT flag is passed to this API, the new connection blocks until the exclusive lock has been released.

  Set the setlk timeout value.

  </details>

  **C implementation:** [sqlite3.c:190249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190249)

  Source: [sqlite3.c:190246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-190246) · [sqlite3.h:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-3093) · [LMX adapter: db.lm2:27227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27227)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e62820e6929cc853).

  **Further reading:** [DevDocs: sqlite3_setlk_timeout](https://devdocs.io/sqlite/c3ref/setlk_timeout) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_setlk_timeout](https://www.sqlite.org/c3ref/setlk_timeout.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Connection and resource information

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db`, `handle` | The open database connection on which the operation runs. |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `conninfo`, `pghost`, `pgport`, `dbName`, `login`, `pwd` | A SQLite path or libpq/APR connection settings. flags and zVfs select SQLite open mode/VFS; ppDb receives the connection. |
| `N`, `zDbName`, `op`, `zDatabase`, `zJournal`, `zWal`, `sock`, `forRead` | A timeout, encoding, option code or a particular database/file. For socket waiting, forRead/forWrite selects events and end_time sets the deadline. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For sqlite3_close, arg1 is the connection; sqlite3_busy_timeout takes the connection and milliseconds (arg1, ms). For db_config, arg1 is the connection and op determines the following arguments. |

- [`db\sql\PQconndefaults`](../../docs/core_catalog/bindings/db.lm2#L24019)

  get info about connection options known to PQconnectdb

  **Call shape [`PQconndefaults`](../../docs/core_catalog/bindings/db.lm2#L24019):**

  ```lm2
  db\sql\postgresql_libpq\PQconndefaults()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PQconndefaults

  Construct a default connection options array, which identifies all the
  available options and shows any default values that are available from the
  environment etc.  On error (eg out of memory), NULL is returned.

  Using this function, an application may determine all possible options
  and their current default values.

  NOTE: as of PostgreSQL 7.0, the returned array is dynamically allocated
  and should be freed when no longer needed via PQconninfoFree().  (In prior
  versions, the returned array was static, but that's not thread-safe.)
  Pre-7.0 applications that use this function will see a small memory leak
  until they are updated to call PQconninfoFree.

  </details>

  **C implementation:** [fe-connect.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2193)

  Source: [fe-connect.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2176) · [libpq-fe.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-345) · [LMX adapter: db.lm2:24013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24013)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_9a1e18835fd02f0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconndefaults](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdb`](../../docs/core_catalog/bindings/db.lm2#L24485)

  Accessor functions for PGconn objects

  **Call shape [`PQdb`](../../docs/core_catalog/bindings/db.lm2#L24485):**

  ```lm2
  db\sql\postgresql_libpq\PQdb(input_conn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  =========== accessor functions for PGconn =========

  </details>

  **C implementation:** [fe-connect.c:7478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7478)

  Source: [fe-connect.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7476) · [libpq-fe.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-398) · [LMX adapter: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_800110ccae66107f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQdb](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgssEncInUse`](../../docs/core_catalog/bindings/db.lm2#L24184)

  Return true if GSSAPI encryption is in use

  **Call shape [`PQgssEncInUse`](../../docs/core_catalog/bindings/db.lm2#L24184):**

  ```lm2
  db\sql\postgresql_libpq\PQgssEncInUse(input_conn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return true if GSSAPI encryption is in use.

  </details>

  **C implementation — source variants:** [fe-secure-gssapi.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=en#line-778) · [fe-secure.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-513)

  Source: [fe-secure-gssapi.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=en#line-774) · [libpq-fe.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-440) · [LMX adapter: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_22504fbe18361486).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQhost`](../../docs/core_catalog/bindings/db.lm2#L24495)

  **Call shape [`PQhost`](../../docs/core_catalog/bindings/db.lm2#L24495):**

  ```lm2
  db\sql\postgresql_libpq\PQhost(input_conn)
  ```

  **C implementation:** [fe-connect.c:7511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7511)

  Source: [libpq-fe.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-402) · [LMX adapter: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_fa1a70c2384010a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQhost](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQhostaddr`](../../docs/core_catalog/bindings/db.lm2#L24500)

  **Call shape [`PQhostaddr`](../../docs/core_catalog/bindings/db.lm2#L24500):**

  ```lm2
  db\sql\postgresql_libpq\PQhostaddr(input_conn)
  ```

  **C implementation:** [fe-connect.c:7534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7534)

  Source: [libpq-fe.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-403) · [LMX adapter: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_f345c1bfb592b769).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQhostaddr](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpass`](../../docs/core_catalog/bindings/db.lm2#L24510)

  **Call shape [`PQpass`](../../docs/core_catalog/bindings/db.lm2#L24510):**

  ```lm2
  db\sql\postgresql_libpq\PQpass(input_conn)
  ```

  **C implementation:** [fe-connect.c:7494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7494)

  Source: [libpq-fe.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-401) · [LMX adapter: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_fe7ea39cdccb8474).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpass](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQping`](../../docs/core_catalog/bindings/db.lm2#L22510)

  PQping

  **Call shape [`PQping`](../../docs/core_catalog/bindings/db.lm2#L22510):**

  ```lm2
  db\sql\postgresql_libpq\PQping(input_conninfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  check server status, accepting parameters identical to PQconnectdb

  </details>

  **C implementation:** [fe-connect.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-836)

  Source: [fe-connect.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-830) · [libpq-fe.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-562) · [LMX adapter: db.lm2:22503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22503)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6e2d3baf67cf8618).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQping](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQport`](../../docs/core_catalog/bindings/db.lm2#L24515)

  **Call shape [`PQport`](../../docs/core_catalog/bindings/db.lm2#L24515):**

  ```lm2
  db\sql\postgresql_libpq\PQport(input_conn)
  ```

  **C implementation:** [fe-connect.c:7547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7547)

  Source: [libpq-fe.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-404) · [LMX adapter: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_608f8b8d54740278).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQport](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprotocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24462)

  **Call shape [`PQprotocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24462):**

  ```lm2
  db\sql\postgresql_libpq\PQprotocolVersion(input_conn)
  ```

  **C implementation:** [fe-connect.c:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7614)

  Source: [libpq-fe.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-411) · [LMX adapter: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1536917162c64970).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprotocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQserverVersion`](../../docs/core_catalog/bindings/db.lm2#L24467)

  **Call shape [`PQserverVersion`](../../docs/core_catalog/bindings/db.lm2#L24467):**

  ```lm2
  db\sql\postgresql_libpq\PQserverVersion(input_conn)
  ```

  **C implementation:** [fe-connect.c:7634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7634)

  Source: [libpq-fe.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-413) · [LMX adapter: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_49d20a699dab8821).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQserverVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetdbLogin`](../../docs/core_catalog/bindings/db.lm2#L22565)

  ---------------- PQsetdbLogin

  **Call shape [`PQsetdbLogin`](../../docs/core_catalog/bindings/db.lm2#L22565):**

  ```lm2
  db\sql\postgresql_libpq\PQsetdbLogin(input_pghost input_pgport input_pgoptions input_pgtty input_dbName input_login input_pwd)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  establishes a connection to a postgres backend through the postmaster
  at the specified host and port.

  returns a PGconn* which is needed for all subsequent libpq calls

  if the status field of the connection returned is CONNECTION_BAD,
  then only the errorMessage is likely to be useful.
  ----------------

  </details>

  **C implementation:** [fe-connect.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2231)

  Source: [fe-connect.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2218) · [libpq-fe.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-334) · [LMX adapter: db.lm2:22553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22553)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_07cb86e3c1e643f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetdbLogin](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsocket`](../../docs/core_catalog/bindings/db.lm2#L24475)

  In Windows, socket values are unsigned, and an invalid socket value (INVALID_SOCKET) is ~0, which equals -1 in comparisons (with no compiler warning). Ideally we would return an unsigned value for PQsocket() on Windows, but that would cause the function's return value to differ from Unix, so we just return -1 for invalid sockets. http://msdn.microsoft.com/en-us/library/windows/desktop/cc507522%28v=vs.85%29.aspx http://stackoverflow.com/questions/10817252/why-is-invalid-socket-defined-as-0-in-winsock2-h-c

  **Upstream usage excerpt:**

  ```c
   * facilities.
   */
  int			sock;
  fd_set		input_mask;

  sock = PQsocket(conn);

  if (sock < 0)
          break;				/* shouldn't happen */

  FD_ZERO(&input_mask);
  FD_SET(sock, &input_mask);

  ```

  Send four `NOTIFY TBL2` commands from another PostgreSQL client. The accompanying SQL file shows a rule-based variant. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Call shape [`PQsocket`](../../docs/core_catalog/bindings/db.lm2#L24475):**

  ```lm2
  db\sql\postgresql_libpq\PQsocket(input_conn)
  ```

  **C implementation:** [fe-connect.c:7670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7670)

  Source: [fe-connect.c:7660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7660) · [libpq-fe.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-415) · [LMX adapter: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_0973d5d1bdfcd4a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsocket](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsocketPoll`](../../docs/core_catalog/bindings/db.lm2#L22738)

  Poll a socket for reading and/or writing with an optional timeout

  **Call shape [`PQsocketPoll`](../../docs/core_catalog/bindings/db.lm2#L22738):**

  ```lm2
  db\sql\postgresql_libpq\PQsocketPoll(input_sock input_forRead input_forWrite input_end_time)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check a file descriptor for read and/or write data, possibly waiting.
  If neither forRead nor forWrite are set, immediately return a timeout
  condition (without waiting).  Return >0 if condition is met, 0
  if a timeout occurred, -1 if an error or interrupt occurred.

  The timeout is specified by end_time, which is the int64 number of
  microseconds since the Unix epoch (that is, time_t times 1 million).
  Timeout is infinite if end_time is -1.  Timeout is immediate (no blocking)
  if end_time is 0 (or indeed, any time before now).

  </details>

  **C implementation:** [fe-misc.c:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1285)

  Source: [fe-misc.c:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1273) · [libpq-fe.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-711) · [LMX adapter: db.lm2:22727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22727)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7c0046fbe1bb1c37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsocketPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQstatus`](../../docs/core_catalog/bindings/db.lm2#L24399)

  **Upstream usage excerpt:**

  ```c

  /* Make a connection to the database */
  conn = PQconnectdb(conninfo);

  /* Check to see that the backend connection was successfully made */
  if (PQstatus(conn) != CONNECTION_OK)
  {
          fprintf(stderr, "%s", PQerrorMessage(conn));
          exit_nicely(conn);
  }

  /* Set always-secure search path, so malicious users can't take control. */
  res = PQexec(conn,
  ```

  Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Call shape [`PQstatus`](../../docs/core_catalog/bindings/db.lm2#L24399):**

  ```lm2
  db\sql\postgresql_libpq\PQstatus(input_conn)
  ```

  **C implementation:** [fe-connect.c:7581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7581)

  Source: [libpq-fe.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-407) · [LMX adapter: db.lm2:24394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24394) · [testlibpq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_9b2050117e282cc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQstatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQtty`](../../docs/core_catalog/bindings/db.lm2#L24521)

  No longer does anything, but the function remains for API backwards compatibility.

  **Call shape [`PQtty`](../../docs/core_catalog/bindings/db.lm2#L24521):**

  ```lm2
  db\sql\postgresql_libpq\PQtty(input_conn)
  ```

  **C implementation:** [fe-connect.c:7565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7565)

  Source: [fe-connect.c:7560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7560) · [libpq-fe.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-405) · [LMX adapter: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_accd3a7c7c3ee010).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQtty](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQuser`](../../docs/core_catalog/bindings/db.lm2#L24526)

  **Call shape [`PQuser`](../../docs/core_catalog/bindings/db.lm2#L24526):**

  ```lm2
  db\sql\postgresql_libpq\PQuser(input_conn)
  ```

  **C implementation:** [fe-connect.c:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7486)

  Source: [libpq-fe.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-400) · [LMX adapter: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_d1d4ae74e15e059b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQuser](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_check_conn`](../../docs/core_catalog/bindings/db.lm2#L21908)

  check_conn: check status of a database connection

  **Result:** APR_SUCCESS or error

  **Call shape [`apr_dbd_check_conn`](../../docs/core_catalog/bindings/db.lm2#L21908):**

  ```lm2
  db\sql\apr_util\dbd_check_conn(input_driver input_pool input_handle)
  ```

  **C implementation:** [apr_dbd.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-293)

  Source: [apr_dbd.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-186) · [LMX adapter: db.lm2:21897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21897) · [apr_dbd.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-193) · [LMX adapter: db.lm2:21897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21897)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ec09b7891bd18b77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_set_dbname`](../../docs/core_catalog/bindings/db.lm2#L21926)

  apr_dbd_set_dbname: select database name. May be a no-op if not supported.

  **Result:** 0 for success or error code

  **Call shape [`apr_dbd_set_dbname`](../../docs/core_catalog/bindings/db.lm2#L21926):**

  ```lm2
  db\sql\apr_util\dbd_set_dbname(input_driver input_pool input_handle input_name)
  ```

  **C implementation:** [apr_dbd.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-300)

  Source: [apr_dbd.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-196) · [LMX adapter: db.lm2:21913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21913) · [apr_dbd.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-204) · [LMX adapter: db.lm2:21913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21913)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_614a4ae39d730047).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29419)

  Database Connection For Functions

  **Call shape [`sqlite3_context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29419):**

  ```lm2
  db\sql\sqlite3\context_db_handle(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Database Connection For Functions

  The sqlite3_context_db_handle() interface returns a copy of the pointer to the database connection (the 1st parameter) of the `sqlite3_create_function()` and `sqlite3_create_function16()` routines that originally registered the application defined function.

  Extract the user data from a sqlite3_context structure and return a
  * pointer to it.
  *
  * IMPLEMENTATION-OF: R-46798-50301 The sqlite3_context_db_handle() interface
  * returns a copy of the pointer to the database connection (the 1st
  * parameter) of the sqlite3_create_function() and
  * sqlite3_create_function16() routines that originally registered the
  * application defined function.

  </details>

  **C implementation:** [sqlite3.c:94296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94296)

  Source: [sqlite3.c:94286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94286) · [sqlite3.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-6320) · [LMX adapter: db.lm2:29409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4e030dfc1904c4ae).

  **Further reading:** [DevDocs: sqlite3_context_db_handle](https://devdocs.io/sqlite/c3ref/context_db_handle) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_context_db_handle](https://www.sqlite.org/c3ref/context_db_handle.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_filename`](../../docs/core_catalog/bindings/db.lm2#L25168)

  Create and Destroy VFS Filenames

  **Call shape [`sqlite3_create_filename`](../../docs/core_catalog/bindings/db.lm2#L25168):**

  ```lm2
  db\sql\sqlite3\create_filename(input_zDatabase input_zJournal input_zWal input_nParam input_azParam)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create and Destroy VFS Filenames

  These interfaces are provided for use by VFS shim implementations and are not useful outside of that context.

  The sqlite3_create_filename(D,J,W,N,P) allocates memory to hold a version of database filename D with corresponding journal file J and WAL file W and an array P of N URI Key/Value pairs. The result from sqlite3_create_filename(D,J,W,N,P) is a pointer to a database filename that is safe to pass to routines like:

  -  `sqlite3_uri_parameter()`,
  -  `sqlite3_uri_boolean()`,
  -  `sqlite3_uri_int64()`,
  -  `sqlite3_uri_key()`,
  -  `sqlite3_filename_database()`,
  -  `sqlite3_filename_journal()`, or
  -  `sqlite3_filename_wal()`.

  If a memory allocation error occurs, sqlite3_create_filename() might return a NULL pointer. The memory obtained from sqlite3_create_filename(X) must be released by a corresponding call to sqlite3_free_filename(Y).

  The P parameter in sqlite3_create_filename(D,J,W,N,P) should be an array of 2*N pointers to strings. Each pair of pointers in this array corresponds to a key and value for a query parameter. The P parameter may be a NULL pointer if N is zero. None of the 2*N pointers in the P array may be NULL pointers and key pointers should not be empty strings. None of the D, J, or W parameters to sqlite3_create_filename(D,J,W,N,P) may be NULL pointers, though they can be empty strings.

  The sqlite3_free_filename(Y) routine releases a memory allocation previously obtained from sqlite3_create_filename(). Invoking sqlite3_free_filename(Y) where Y is a NULL pointer is a harmless no-op.

  If the Y parameter to sqlite3_free_filename(Y) is anything other than a NULL pointer or a pointer previously acquired from sqlite3_create_filename(), then bad things such as heap corruption or segfaults may occur. The value Y should not be used again after sqlite3_free_filename(Y) has been called. This means that if the sqlite3_vfs.xOpen() method of a VFS has been called using Y, then the corresponding [sqlite3_module.xClose() method should also be invoked prior to calling sqlite3_free_filename(Y).

  Allocate memory to hold names for a database, journal file, WAL file,
  * and query parameters.  The pointer returned is valid for use by
  * sqlite3_filename_database() and sqlite3_uri_parameter() and related
  * functions.
  *
  * Memory layout must be compatible with that generated by the pager
  * and expected by sqlite3_uri_parameter() and databaseName().

  </details>

  **C implementation:** [sqlite3.c:193243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193243)

  Source: [sqlite3.c:193234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193234) · [sqlite3.h:4163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4163) · [LMX adapter: db.lm2:25153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b0e2c4b8eee4cad2).

  **Further reading:** [DevDocs: sqlite3_create_filename](https://devdocs.io/sqlite/c3ref/create_filename) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_create_filename](https://www.sqlite.org/c3ref/create_filename.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L29115)

  Flush caches to disk mid-transaction

  **Call shape [`sqlite3_db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L29115):**

  ```lm2
  db\sql\sqlite3\db_cacheflush(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Flush caches to disk mid-transaction

  If a write-transaction is open on database connection D when the sqlite3_db_cacheflush(D) interface is invoked, any dirty pages in the pager-cache that are not currently in use are written out to disk. A dirty page may be in use if a database cursor created by an active SQL statement is reading from it, or if it is page 1 of a database file (page 1 is always "in use"). The sqlite3_db_cacheflush(D) interface flushes caches for all schemas - "main", "temp", and any attached databases.

  If this function needs to obtain extra database locks before dirty pages can be flushed to disk, it does so. If those locks cannot be obtained immediately and there is a busy-handler callback configured, it is invoked in the usual manner. If the required lock still cannot be obtained, then the database is skipped and an attempt made to flush any dirty pages belonging to the next (if any) database. If any databases are skipped because locks cannot be obtained, but no other error occurs, this function returns SQLITE_BUSY.

  If any other error occurs while flushing dirty pages to disk (for example an IO error or out-of-memory condition), then processing is abandoned and an SQLite error code is returned to the caller immediately.

  Otherwise, if no error occurs, `sqlite3_db_cacheflush()` returns SQLITE_OK.

  This function does not set the database handle error code or message returned by the `sqlite3_errcode()` and `sqlite3_errmsg()` functions.

  Flush any dirty pages in the pager-cache for any attached database
  * to disk.

  </details>

  **C implementation:** [sqlite3.c:189289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189289)

  Source: [sqlite3.c:189285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189285) · [sqlite3.h:10857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-10857) · [LMX adapter: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ff01cf500b14c235).

  **Further reading:** [DevDocs: sqlite3_db_cacheflush](https://devdocs.io/sqlite/c3ref/db_cacheflush) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_cacheflush](https://www.sqlite.org/c3ref/db_cacheflush.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_filename`](../../docs/core_catalog/bindings/db.lm2#L25990)

  Return The Filename For A Database Connection

  **Call shape [`sqlite3_db_filename`](../../docs/core_catalog/bindings/db.lm2#L25990):**

  ```lm2
  db\sql\sqlite3\db_filename(input_db input_zDbName)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return The Filename For A Database Connection

  The sqlite3_db_filename(D,N) interface returns a pointer to the filename associated with database N of connection D. If there is no attached database N on the database connection D, or if database N is a temporary or in-memory database, then this function will return either a NULL pointer or an empty string.

  The string value returned by this routine is owned and managed by the database connection. The value will be valid until the database N is DETACH-ed or until the database connection closes.

  The filename returned by this function is the output of the xFullPathname method of the VFS. In other words, the filename will be an absolute pathname, even if the filename used to open the database originally was a URI or relative pathname.

  If the filename pointer returned by this routine is not NULL, then it can be used as the filename input parameter to these routines:

  -  `sqlite3_uri_parameter()`
  -  `sqlite3_uri_boolean()`
  -  `sqlite3_uri_int64()`
  -  `sqlite3_filename_database()`
  -  `sqlite3_filename_journal()`
  -  `sqlite3_filename_wal()`

  Return the filename of the database associated with a database
  * connection.

  </details>

  **C implementation:** [sqlite3.c:193409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193409)

  Source: [sqlite3.c:193405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193405) · [sqlite3.h:7055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7055) · [LMX adapter: db.lm2:25978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25978)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8fbf4fc0ef0a09ef).

  **Further reading:** [DevDocs: sqlite3_db_filename](https://devdocs.io/sqlite/c3ref/db_filename) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_filename](https://www.sqlite.org/c3ref/db_filename.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_handle`](../../docs/core_catalog/bindings/db.lm2#L29672)

  Find The Database Handle Of A Prepared Statement

  **Call shape [`sqlite3_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29672):**

  ```lm2
  db\sql\sqlite3\db_handle(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find The Database Handle Of A Prepared Statement

  The sqlite3_db_handle interface returns the database connection handle to which a prepared statement belongs. The database connection returned by sqlite3_db_handle is the same database connection that was the first argument to the `sqlite3_prepare_v2()` call (or its variants) that was used to create the statement in the first place.

  Return the sqlite3* database handle to which the prepared statement given
  * in the argument belongs.  This is the same database handle that was
  * the first argument to the sqlite3_prepare() that was used to create
  * the statement in the first place.

  </details>

  **C implementation:** [sqlite3.c:95368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95368)

  Source: [sqlite3.c:95362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95362) · [sqlite3.h:7020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7020) · [LMX adapter: db.lm2:29662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29662)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ee27609a8233fe47).

  **Further reading:** [DevDocs: sqlite3_db_handle](https://devdocs.io/sqlite/c3ref/db_handle) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_handle](https://www.sqlite.org/c3ref/db_handle.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_mutex`](../../docs/core_catalog/bindings/db.lm2#L29208)

  Retrieve the mutex for a database connection

  **Call shape [`sqlite3_db_mutex`](../../docs/core_catalog/bindings/db.lm2#L29208):**

  ```lm2
  db\sql\sqlite3\db_mutex(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Retrieve the mutex for a database connection

  This interface returns a pointer to the `sqlite3_mutex` object that serializes access to the database connection given in the argument when the threading mode is Serialized. If the threading mode is Single-thread or Multi-thread then this routine returns a NULL pointer.

  Return the mutex associated with a database connection.

  </details>

  **C implementation:** [sqlite3.c:189251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189251)

  Source: [sqlite3.c:189248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189248) · [sqlite3.h:8656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-8656) · [LMX adapter: db.lm2:29199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8467ada5f9df7b03).

  **Further reading:** [DevDocs: sqlite3_db_mutex](https://devdocs.io/sqlite/c3ref/db_mutex) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_mutex](https://www.sqlite.org/c3ref/db_mutex.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_name`](../../docs/core_catalog/bindings/db.lm2#L27155)

  Return The Schema Name For A Database Connection

  **Call shape [`sqlite3_db_name`](../../docs/core_catalog/bindings/db.lm2#L27155):**

  ```lm2
  db\sql\sqlite3\db_name(input_db input_N)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return The Schema Name For A Database Connection

  The sqlite3_db_name(D,N) interface returns a pointer to the schema name for the N-th database on database connection D, or a NULL pointer if N is out of range. An N value of 0 means the main database file. An N of 1 is the "temp" schema. Larger values of N correspond to various ATTACH-ed databases.

  Space to hold the string that is returned by sqlite3_db_name() is managed by SQLite itself. The string might be deallocated by any operation that changes the schema, including ATTACH or DETACH or calls to `sqlite3_serialize()` or `sqlite3_deserialize()`, even operations that occur on a different thread. Applications that need to remember the string long-term should make their own copy. Applications that are accessing the same database connection simultaneously on multiple threads should mutex-protect calls to this API and should make their own private copy of the result prior to releasing the mutex.

  Return the name of the N-th database schema.  Return NULL if N is out
  * of range.

  </details>

  **C implementation:** [sqlite3.c:193389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193389)

  Source: [sqlite3.c:193385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193385) · [sqlite3.h:7033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7033) · [LMX adapter: db.lm2:27143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_053651a828523ed2).

  **Further reading:** [DevDocs: sqlite3_db_name](https://devdocs.io/sqlite/c3ref/db_name) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_name](https://www.sqlite.org/c3ref/db_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_readonly`](../../docs/core_catalog/bindings/db.lm2#L25974)

  Determine if a database is read-only

  **Call shape [`sqlite3_db_readonly`](../../docs/core_catalog/bindings/db.lm2#L25974):**

  ```lm2
  db\sql\sqlite3\db_readonly(input_db input_zDbName)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Determine if a database is read-only

  The sqlite3_db_readonly(D,N) interface returns 1 if the database N of connection D is read-only, 0 if it is read/write, or -1 if N is not the name of a database on connection D.

  Return 1 if database is read-only or 0 if read/write.  Return -1 if
  * no such database exists.

  </details>

  **C implementation:** [sqlite3.c:193425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193425)

  Source: [sqlite3.c:193421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193421) · [sqlite3.h:7087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7087) · [LMX adapter: db.lm2:25963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25963)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_cd46868aab6f2840).

  **Further reading:** [DevDocs: sqlite3_db_readonly](https://devdocs.io/sqlite/c3ref/db_readonly) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_readonly](https://www.sqlite.org/c3ref/db_readonly.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L29125)

  Free Memory Used By A Database Connection

  **Call shape [`sqlite3_db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L29125):**

  ```lm2
  db\sql\sqlite3\db_release_memory(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free Memory Used By A Database Connection

  The sqlite3_db_release_memory(D) interface attempts to free as much heap memory as possible from database connection D. Unlike the `sqlite3_release_memory()` interface, this interface is in effect even when the `SQLITE_ENABLE_MEMORY_MANAGEMENT` compile-time option is omitted.

  See also: `sqlite3_release_memory()`

  Free up as much memory as we can from the given database
  * connection.

  </details>

  **C implementation:** [sqlite3.c:189265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189265)

  Source: [sqlite3.c:189261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189261) · [sqlite3.h:7405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7405) · [LMX adapter: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b467eea7e8963018).

  **Further reading:** [DevDocs: sqlite3_db_release_memory](https://devdocs.io/sqlite/c3ref/db_release_memory) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_release_memory](https://www.sqlite.org/c3ref/db_release_memory.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_status`](../../docs/core_catalog/bindings/db.lm2#L27342)

  Database Connection Status

  **Call shape [`sqlite3_db_status`](../../docs/core_catalog/bindings/db.lm2#L27342):**

  ```lm2
  db\sql\sqlite3\db_status(input_arg1 input_op input_pCur input_pHiwtr input_resetFlg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Database Connection Status

  This interface is used to retrieve runtime status information about a single database connection. The first argument is the database connection object to be interrogated. The second argument is an integer constant, taken from the set of SQLITE_DBSTATUS options, that determines the parameter to interrogate. The set of SQLITE_DBSTATUS options is likely to grow in future releases of SQLite.

  The current value of the requested parameter is written into *pCur and the highest instantaneous value is written into *pHiwtr. If the resetFlg is true, then the highest instantaneous value is reset back down to the current value.

  The sqlite3_db_status() routine returns SQLITE_OK on success and a non-zero error code on failure.

  The sqlite3_db_status64(D,O,C,H,R) routine works exactly the same way as sqlite3_db_status(D,O,C,H,R) routine except that the C and H parameters are pointer to 64-bit integers (type: sqlite3_int64) instead of pointers to 32-bit integers, which allows larger status values to be returned. If a status value exceeds 2,147,483,647 then sqlite3_db_status() will truncate the value whereas sqlite3_db_status64() will return the full value.

  See also: `sqlite3_status()` and `sqlite3_stmt_status()`.

  </details>

  **C implementation:** [sqlite3.c:25734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-25734)

  Source: [sqlite3.h:9120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-9120) · [LMX adapter: db.lm2:27327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27327) · [sqlite3.h:9151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-9151) · [LMX adapter: db.lm2:27327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27327)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3a057499e65c4bea).

  **Further reading:** [DevDocs: sqlite3_db_status](https://devdocs.io/sqlite/c3ref/db_status) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_status](https://www.sqlite.org/c3ref/db_status.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_status64`](../../docs/core_catalog/bindings/db.lm2#L27388)

  **Call shape [`sqlite3_db_status64`](../../docs/core_catalog/bindings/db.lm2#L27388):**

  ```lm2
  db\sql\sqlite3\db_status64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [sqlite3.c:25511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-25511)

  Source: [sqlite3.h:9152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-9152) · [LMX adapter: db.lm2:27376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27376) · [sqlite3.c:25512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-25512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0c0ccfdab8d73ac1).

  **Further reading:** [DevDocs: sqlite3_db_status64](https://devdocs.io/sqlite/c3ref/db_status) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_db_status64](https://www.sqlite.org/c3ref/db_status.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L25082)

  Enable Or Disable Shared Pager Cache

  **Call shape [`sqlite3_enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L25082):**

  ```lm2
  db\sql\sqlite3\enable_shared_cache(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Enable Or Disable Shared Pager Cache

  This routine enables or disables the sharing of the database cache and schema data structures between connections (`database connection`) to the same database. Sharing is enabled if the argument is true and disabled if the argument is false.

  This interface is omitted if SQLite is compiled with [-DSQLITE_OMIT_SHARED_CACHE]. The [-DSQLITE_OMIT_SHARED_CACHE] compile-time option is recommended because the use of shared cache mode is discouraged.

  Cache sharing is enabled and disabled for an entire process. This is a change as of SQLite version 3.5.0 (dateof:3.5.0). In prior versions of SQLite, sharing was enabled or disabled for each thread separately.

  The cache sharing mode set by this interface effects all subsequent calls to `sqlite3_open()`, `sqlite3_open_v2()`, and `sqlite3_open16()`. Existing database connections continue to use the sharing mode that was in effect at the time they were opened.

  This routine returns `SQLITE_OK` if shared cache was enabled or disabled successfully. An error code is returned otherwise.

  Shared cache is disabled by default. It is recommended that it stay that way. In other words, do not use this routine. This interface continues to be provided for historical compatibility, but its use is discouraged. Any use of shared cache is discouraged. If shared cache must be used, it is recommended that shared cache only be enabled for individual database connections using the `sqlite3_open_v2()` interface with the `SQLITE_OPEN_SHAREDCACHE` flag.

  Note: This method is disabled on MacOS X 10.7 and iOS version 5.0 and will always return SQLITE_MISUSE. On those systems, shared cache mode should be enabled per-database connection via `sqlite3_open_v2()` with `SQLITE_OPEN_SHAREDCACHE`.

  This interface is threadsafe on processors where writing a 32-bit integer is atomic.

  See Also: SQLite Shared-Cache Mode

  Enable or disable the shared pager and schema features.
  *
  * This routine has no effect on existing database connections.
  * The shared cache setting effects only future calls to
  * sqlite3_open(), sqlite3_open16(), or sqlite3_open_v2().

  </details>

  **C implementation:** [sqlite3.c:72826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-72826)

  Source: [sqlite3.c:72819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-72819) · [sqlite3.h:7343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7343) · [LMX adapter: db.lm2:25073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25073)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a5f8e0423f9f73ca).

  **Further reading:** [DevDocs: sqlite3_enable_shared_cache](https://devdocs.io/sqlite/c3ref/enable_shared_cache) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_enable_shared_cache](https://www.sqlite.org/c3ref/enable_shared_cache.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_database`](../../docs/core_catalog/bindings/db.lm2#L30579)

  Translate filenames

  **Call shape [`sqlite3_filename_database`](../../docs/core_catalog/bindings/db.lm2#L30579):**

  ```lm2
  db\sql\sqlite3\filename_database(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Translate filenames

  These routines are available to custom VFS implementations (`VFS`) for translating filenames between the main database file, the journal file, and the WAL file.

  If F is the name of an sqlite database file, journal file, or WAL file passed by the SQLite core into the VFS, then sqlite3_filename_database(F) returns the name of the corresponding database file.

  If F is the name of an sqlite database file, journal file, or WAL file passed by the SQLite core into the VFS, or if F is a database filename obtained from `sqlite3_db_filename()`, then sqlite3_filename_journal(F) returns the name of the corresponding rollback journal file.

  If F is the name of an sqlite database file, journal file, or WAL file that was passed by the SQLite core into the VFS, or if F is a database filename obtained from `sqlite3_db_filename()`, then sqlite3_filename_wal(F) returns the name of the corresponding WAL file.

  In all of the above, if F is not the name of a database, journal or WAL filename passed into the VFS from the SQLite core and F is not the return value from `sqlite3_db_filename()`, then the result is undefined and is likely a memory access violation.

  </details>

  **C implementation:** [sqlite3.c:193352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193352)

  Source: [sqlite3.h:4113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4113) · [LMX adapter: db.lm2:30570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-30570) · [sqlite3.h:4140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4140) · [LMX adapter: db.lm2:30570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-30570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3105247726da05c6).

  **Further reading:** [DevDocs: sqlite3_filename_database](https://devdocs.io/sqlite/c3ref/filename_database) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_filename_database](https://www.sqlite.org/c3ref/filename_database.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_journal`](../../docs/core_catalog/bindings/db.lm2#L30585)

  **Call shape [`sqlite3_filename_journal`](../../docs/core_catalog/bindings/db.lm2#L30585):**

  ```lm2
  db\sql\sqlite3\filename_journal(input_arg1)
  ```

  **C implementation:** [sqlite3.c:193356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193356)

  Source: [sqlite3.h:4141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4141) · [LMX adapter: db.lm2:30570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-30570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7a44ff40296cf362).

  **Further reading:** [DevDocs: sqlite3_filename_journal](https://devdocs.io/sqlite/c3ref/filename_database) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_filename_journal](https://www.sqlite.org/c3ref/filename_database.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_wal`](../../docs/core_catalog/bindings/db.lm2#L30591)

  **Call shape [`sqlite3_filename_wal`](../../docs/core_catalog/bindings/db.lm2#L30591):**

  ```lm2
  db\sql\sqlite3\filename_wal(input_arg1)
  ```

  <a id="worked-capi_81d7b9ac367ec0c9"></a>
  **LMX example · `sqlite3_filename_wal`**

  Save the address returned by `filename_wal` and check it before accessing the data.

  ```lm2
  const: @char: address := db\sql\sqlite3\filename_wal(inputSqlite3Filename1)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [sqlite3.c:193366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193366)

  Source: [sqlite3.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4142) · [LMX adapter: db.lm2:30570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-30570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_81d7b9ac367ec0c9).

  **Further reading:** [DevDocs: sqlite3_filename_wal](https://devdocs.io/sqlite/c3ref/filename_database) · [Wikipedia: Write-ahead logging](https://en.wikipedia.org/wiki/Write-ahead_logging) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_filename_wal](https://www.sqlite.org/c3ref/filename_database.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\free_filename`](../../docs/core_catalog/bindings/db.lm2#L30600)

  **Call shape [`sqlite3_free_filename`](../../docs/core_catalog/bindings/db.lm2#L30600):**

  ```lm2
  db\sql\sqlite3\free_filename(input_arg1)
  ```

  **C implementation:** [sqlite3.c:193279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193279)

  Source: [sqlite3.h:4215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4215) · [LMX adapter: db.lm2:30595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-30595)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_1ec15449ce437cb1).

  **Further reading:** [DevDocs: sqlite3_free_filename](https://devdocs.io/sqlite/c3ref/create_filename) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_free_filename](https://www.sqlite.org/c3ref/create_filename.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30638)

  * Set the hard heap-size limit for the library. An argument of zero * disables the hard heap limit. A negative argument is a no-op used * to obtain the return value without affecting the hard heap limit. * * The return value is the value of the hard heap limit just prior to * calling this interface. * * Setting the hard heap limit will also activate the soft heap limit * and constrain the soft heap limit to be no more than the hard heap * limit.

  **Call shape [`sqlite3_hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30638):**

  ```lm2
  db\sql\sqlite3\hard_heap_limit64(input_N)
  ```

  **C implementation:** [sqlite3.c:31963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-31963)

  Source: [sqlite3.c:31951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-31951) · [sqlite3.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7484) · [LMX adapter: db.lm2:30629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-30629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_96addae727b9c47b).

  **Further reading:** [DevDocs: sqlite3_hard_heap_limit64](https://devdocs.io/sqlite/c3ref/hard_heap_limit64) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_hard_heap_limit64](https://www.sqlite.org/c3ref/hard_heap_limit64.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\limit`](../../docs/core_catalog/bindings/db.lm2#L27223)

  Run-time Limits

  **Call shape [`sqlite3_limit`](../../docs/core_catalog/bindings/db.lm2#L27223):**

  ```lm2
  db\sql\sqlite3\limit(input_arg1 input_id input_newVal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Run-time Limits

  This interface allows the size of various constructs to be limited on a connection by connection basis. The first parameter is the database connection whose limit is to be set or queried. The second parameter is one of the limit categories that define a class of constructs to be size limited. The third parameter is the new limit for that construct.

  If the new limit is a negative number, the limit is unchanged. For each limit category SQLITE_LIMIT_<i>NAME</i> there is a hard upper bound (`limits`) set at compile-time by a C preprocessor macro called SQLITE_MAX_<i>NAME</i> (`limits`). (The "_LIMIT_" in the name is changed to "_MAX_".) Attempts to increase a limit above its hard upper bound are silently truncated to the hard upper bound.

  Regardless of whether or not the limit was changed, the `sqlite3_limit()` interface returns the prior value of the limit. Hence, to find the current value of a limit without changing it, simply invoke this interface with the third parameter set to -1.

  Run-time limits are intended for use in applications that manage both their own internal database and also databases that are controlled by untrusted external sources. An example application might be a web browser that has its own databases for storing history and separate databases controlled by JavaScript applications downloaded off the Internet. The internal databases can be given the large, default limits.

  Databases managed by external sources can be given much smaller limits designed to prevent a denial of service attack. Developers might also want to use the `sqlite3_set_authorizer()` interface to further control untrusted SQL. The size of the database created by an untrusted script can be contained using the max_page_count PRAGMA.

  New run-time limit categories may be added in future releases.

  Change the value of a limit.  Report the old value.
  * If an invalid limit index is supplied, report -1.
  * Make no changes but still report the old value if the
  * new limit is negative.
  *
  * A new lower limit does not shrink existing constructs.
  * It merely prevents new constructs that exceed the limit
  * from forming.

  </details>

  **C implementation:** [sqlite3.c:191407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191407)

  Source: [sqlite3.c:191397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-191397) · [sqlite3.h:4342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4342) · [LMX adapter: db.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_55cb1f20c8f9f1e2).

  **Further reading:** [DevDocs: sqlite3_limit](https://devdocs.io/sqlite/c3ref/limit) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_limit](https://www.sqlite.org/c3ref/limit.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L25069)

  Deprecated Soft Heap Limit Interface DEPRECATED

  **Call shape [`sqlite3_soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L25069):**

  ```lm2
  db\sql\sqlite3\soft_heap_limit(input_N)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Deprecated Soft Heap Limit Interface DEPRECATED

  This is a deprecated version of the `sqlite3_soft_heap_limit64()` interface. This routine is provided for historical compatibility only. All new applications should use the `sqlite3_soft_heap_limit64()` interface rather than this one.

  </details>

  **C implementation:** [sqlite3.c:31946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-31946)

  Source: [sqlite3.h:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7486) · [LMX adapter: db.lm2:25062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25062) · [sqlite3.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7495) · [LMX adapter: db.lm2:25062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25062)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_51f30e3e2f6cc9a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30647)

  Impose A Limit On Heap Size

  **Call shape [`sqlite3_soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30647):**

  ```lm2
  db\sql\sqlite3\soft_heap_limit64(input_N)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Impose A Limit On Heap Size

  These interfaces impose limits on the amount of heap memory that will be used by all database connections within a single process.

  The sqlite3_soft_heap_limit64() interface sets and/or queries the soft limit on the amount of heap memory that may be allocated by SQLite. SQLite strives to keep heap memory utilization below the soft heap limit by reducing the number of pages held in the page cache as heap memory usages approaches the limit. The soft heap limit is "soft" because even though SQLite strives to stay below the limit, it will exceed the limit rather than generate an `SQLITE_NOMEM` error. In other words, the soft heap limit is advisory only.

  The sqlite3_hard_heap_limit64(N) interface sets a hard upper bound of N bytes on the amount of memory that will be allocated. The sqlite3_hard_heap_limit64(N) interface is similar to sqlite3_soft_heap_limit64(N) except that memory allocations will fail when the hard heap limit is reached.

  The return value from both sqlite3_soft_heap_limit64() and sqlite3_hard_heap_limit64() is the size of the heap limit prior to the call, or negative in the case of an error. If the argument N is negative then no change is made to the heap limit. Hence, the current size of heap limits can be determined by invoking sqlite3_soft_heap_limit64(-1) or sqlite3_hard_heap_limit(-1).

  Setting the heap limits to zero disables the heap limiter mechanism.

  The soft heap limit may not be greater than the hard heap limit. If the hard heap limit is enabled and if sqlite3_soft_heap_limit(N) is invoked with a value of N that is greater than the hard heap limit, the soft heap limit is set to the value of the hard heap limit. The soft heap limit is automatically enabled whenever the hard heap limit is enabled. When sqlite3_hard_heap_limit64(N) is invoked and the soft heap limit is outside the range of 1..N, then the soft heap limit is set to N. Invoking sqlite3_soft_heap_limit64(0) when the hard heap limit is enabled makes the soft heap limit equal to the hard heap limit.

  The memory allocation limits can also be adjusted using PRAGMA soft_heap_limit and PRAGMA hard_heap_limit.

  The heap limits are not enforced in the current implementation if one or more of following conditions are true:

  -  The limit value is set to zero.
  -  Memory accounting is disabled using a combination of the `sqlite3_config`(`SQLITE_CONFIG_MEMSTATUS`,...) start-time option and the `SQLITE_DEFAULT_MEMSTATUS` compile-time option.
  -  An alternative page cache implementation is specified using `sqlite3_config`(`SQLITE_CONFIG_PCACHE2`,...).
  -  The page cache allocates from its own memory pool supplied by `sqlite3_config`(`SQLITE_CONFIG_PAGECACHE`,...) rather than from the heap.

  The circumstances under which SQLite will enforce the heap limits may change in future releases of SQLite.

  Set the soft heap-size limit for the library.  An argument of
  * zero disables the limit.  A negative argument is a no-op used to
  * obtain the return value.
  *
  * The return value is the value of the heap limit just before this
  * interface was called.
  *
  * If the hard heap limit is enabled, then the soft heap limit cannot
  * be disabled nor raised above the hard heap limit.

  </details>

  **C implementation:** [sqlite3.c:31921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-31921)

  Source: [sqlite3.c:31910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-31910) · [sqlite3.h:7419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-7419) · [LMX adapter: db.lm2:30629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-30629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f5f0c1e1305103c7).

  **Further reading:** [DevDocs: sqlite3_soft_heap_limit64](https://devdocs.io/sqlite/c3ref/hard_heap_limit64) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_soft_heap_limit64](https://www.sqlite.org/c3ref/hard_heap_limit64.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L28745)

  **Call shape [`sqlite3_uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L28745):**

  ```lm2
  db\sql\sqlite3\uri_boolean(input_z input_zParam input_bDefault)
  ```

  **C implementation:** [sqlite3.c:193320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193320)

  Source: [sqlite3.h:4109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4109) · [LMX adapter: db.lm2:28735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-28735)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5900abc2d7735c9b).

  **Further reading:** [DevDocs: sqlite3_uri_boolean](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_uri_boolean](https://www.sqlite.org/c3ref/uri_boolean.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_int64`](../../docs/core_catalog/bindings/db.lm2#L28761)

  **Call shape [`sqlite3_uri_int64`](../../docs/core_catalog/bindings/db.lm2#L28761):**

  ```lm2
  db\sql\sqlite3\uri_int64(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [sqlite3.c:193329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193329)

  Source: [sqlite3.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4110) · [LMX adapter: db.lm2:28750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-28750)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fb2baf64b4c94840).

  **Further reading:** [DevDocs: sqlite3_uri_int64](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_uri_int64](https://www.sqlite.org/c3ref/uri_boolean.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_key`](../../docs/core_catalog/bindings/db.lm2#L28774)

  **Call shape [`sqlite3_uri_key`](../../docs/core_catalog/bindings/db.lm2#L28774):**

  ```lm2
  db\sql\sqlite3\uri_key(input_z input_N)
  ```

  **C implementation:** [sqlite3.c:193306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-193306)

  Source: [sqlite3.h:4111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=en#line-4111) · [LMX adapter: db.lm2:28766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-28766)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f8e6219babec8ef6).

  **Further reading:** [DevDocs: sqlite3_uri_key](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_uri_key](https://www.sqlite.org/c3ref/uri_boolean.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
