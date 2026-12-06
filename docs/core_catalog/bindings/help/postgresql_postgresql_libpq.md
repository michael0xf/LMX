# postgresql:postgresql-libpq — method reference

Pinned source version: `18.7`. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_5107febc49b524a0"></a>
## `PQbackendPID`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQbackendPID ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQbackendPID(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L416)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f8a2286951973cb0"></a>
## `PQbinaryTuples`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern int PQbinaryTuples ( const PGresult * res )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQbinaryTuples(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L591)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa9c4e69f0a819e8"></a>
## `PQcancel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancel` | `PGcancel *` | Parameter of the source C declaration. |
| `errbuf` | `char *` | Parameter of the source C declaration. |
| `errbufsize` | `int` | Parameter of the source C declaration. |

```c
extern int PQcancel ( PGcancel * cancel , char * errbuf , int errbufsize )
```

deprecated version of PQcancelBlocking, but one which is signal-safe

PQcancel: old, non-encrypted, but signal-safe way of requesting query cancel

The return value is true if the cancel request was successfully
dispatched, false if not (in which case an error message is available).
Note: successful dispatch is no guarantee that there will be any effect at
the backend.  The application must read the operation result as usual.

On failure, an error message is stored in *errbuf, which must be of size
errbufsize (recommended size is 256 bytes).  *errbuf is not changed on
success return.

CAUTION: we want this routine to be safely callable from a signal handler
(for example, an application might want to call it in a SIGINT handler).
This means we cannot use any C library routine that might be non-reentrant.
malloc/free are often non-reentrant, and anything that might call them is
just as dangerous.  We avoid sprintf here for that reason.  Building up
error messages with strcpy/strcat is tedious but should be quite safe.
We also save/restore errno in case the signal handler support doesn't.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancel(cancel := input_cancel; errbuf := input_errbuf; errbufsize := input_errbufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L527) · [libpq-fe.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L392) · [libpq-fe.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L393)


<a id="method-capi_70eae5f8c63379e6"></a>
## `PQcancelBlocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancelConn` | `PGcancelConn *` | Parameter of the source C declaration. |

```c
extern int PQcancelBlocking ( PGcancelConn * cancelConn )
```

issue a blocking cancel request

PQcancelBlocking

Send a cancellation request in a blocking fashion.
Returns 1 if successful 0 if not.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelBlocking(cancelConn := input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L183) · [libpq-fe.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L374) · [libpq-fe.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L375)


<a id="method-capi_9f97df9e67db915e"></a>
## `PQcancelCreate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern PGcancelConn * PQcancelCreate ( PGconn * conn )
```

Create a PGcancelConn that's used to cancel a query on the given PGconn

PQcancelCreate

Create and return a PGcancelConn, which can be used to securely cancel a
query on the given connection.

This requires either following the non-blocking flow through
PQcancelStart() and PQcancelPoll(), or the blocking PQcancelBlocking().

**Native result:** `PGcancelConn *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelCreate(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L58) · [libpq-fe.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L368) · [libpq-fe.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L369)


<a id="method-capi_c6fb27c4eff24317"></a>
## `PQcancelErrorMessage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancelConn` | `const PGcancelConn *` | Parameter of the source C declaration. |

```c
extern char * PQcancelErrorMessage ( const PGcancelConn * cancelConn )
```

PQcancelErrorMessage

Returns the error message most recently generated by an operation on the
cancel connection.

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelErrorMessage(cancelConn := input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L318) · [libpq-fe.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L381)


<a id="method-capi_3e0829bd7543e63f"></a>
## `PQcancelFinish`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancelConn` | `PGcancelConn *` | Parameter of the source C declaration. |

```c
extern void PQcancelFinish ( PGcancelConn * cancelConn )
```

PQcancelFinish

Closes and frees the cancel connection.

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelFinish(cancelConn := input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L347) · [libpq-fe.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L383)


<a id="method-capi_8994332913ba2743"></a>
## `PQcancelPoll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancelConn` | `PGcancelConn *` | Parameter of the source C declaration. |

```c
extern PostgresPollingStatusType PQcancelPoll ( PGcancelConn * cancelConn )
```

poll a non-blocking cancel request

PQcancelPoll

Poll a cancel connection. For usage details see PQconnectPoll.

**Native result:** `PostgresPollingStatusType`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelPoll(cancelConn := input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L220) · [libpq-fe.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L377) · [libpq-fe.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L378)


<a id="method-capi_607ebb38b6676160"></a>
## `PQcancelReset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancelConn` | `PGcancelConn *` | Parameter of the source C declaration. |

```c
extern void PQcancelReset ( PGcancelConn * cancelConn )
```

PQcancelReset

Resets the cancel connection, so it can be reused to send a new cancel
request.

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelReset(cancelConn := input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L330) · [libpq-fe.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L382)


<a id="method-capi_4968037a8dbc9cbd"></a>
## `PQcancelSocket`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancelConn` | `const PGcancelConn *` | Parameter of the source C declaration. |

```c
extern int PQcancelSocket ( const PGcancelConn * cancelConn )
```

PQcancelSocket

Get the socket of the cancel connection.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelSocket(cancelConn := input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L307) · [libpq-fe.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L380)


<a id="method-capi_fa5e0b3a6fa019d3"></a>
## `PQcancelStart`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancelConn` | `PGcancelConn *` | Parameter of the source C declaration. |

```c
extern int PQcancelStart ( PGcancelConn * cancelConn )
```

issue a cancel request in a non-blocking manner

PQcancelStart

Starts sending a cancellation request in a non-blocking fashion. Returns
1 if successful 0 if not.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelStart(cancelConn := input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L197) · [libpq-fe.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L371) · [libpq-fe.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L372)


<a id="method-capi_977960365a229020"></a>
## `PQcancelStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancelConn` | `const PGcancelConn *` | Parameter of the source C declaration. |

```c
extern ConnStatusType PQcancelStatus ( const PGcancelConn * cancelConn )
```

PQcancelStatus

Get the status of a cancel connection.

**Native result:** `ConnStatusType`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcancelStatus(cancelConn := input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L296) · [libpq-fe.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L379)


<a id="method-capi_e10be9994d432cd9"></a>
## `PQchangePassword`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `user` | `const char *` | Parameter of the source C declaration. |
| `passwd` | `const char *` | Parameter of the source C declaration. |

```c
extern PGresult * PQchangePassword ( PGconn * conn , const char * user , const char * passwd )
```

PQchangePassword -- exported routine to change a password

This is intended to be used by client applications that wish to
change the password for a user. The password is not sent in
cleartext because it is encrypted on the client side. This is
good because it ensures the cleartext password is never known by
the server, and therefore won't end up in logs, pg_stat displays,
etc. The password encryption is performed by PQencryptPasswordConn(),
which is passed a NULL for the algorithm argument. Hence encryption
is done according to the server's password_encryption
setting. We export the function so that clients won't be dependent
on the implementation specific details with respect to how the
server changes passwords.

Arguments are a connection object, the SQL name of the target user,
and the cleartext password.

Return value is the PGresult of the executed ALTER USER statement
or NULL if we never get there. The caller is responsible to PQclear()
the returned PGresult.

PQresultStatus() should be called to check the return value for errors,
and PQerrorMessage() used to get more information about such errors.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQchangePassword(conn := input_conn; user := input_user; passwd := input_passwd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-auth.c:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1507) · [libpq-fe.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L812)


<a id="method-capi_90fbffab2fd99ea4"></a>
## `PQclear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `PGresult *` | Parameter of the source C declaration. |

```c
extern void PQclear ( PGresult * res )
```

Delete a PGresult

PQclear -
free's the memory associated with a PGresult

**Native result:** `void`.

**Upstream usage excerpt:**

```c
res = PQexec(conn,
			 "SELECT pg_catalog.set_config('search_path', '', false)");
if (PQresultStatus(res) != PGRES_TUPLES_OK)
{
	fprintf(stderr, "SET failed: %s", PQerrorMessage(conn));
	PQclear(res);
	exit_nicely(conn);
}

/*
 * Should PQclear PGresult whenever it is no longer needed to avoid memory
 * leaks
 */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQclear(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L722) · [libpq-fe.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L622) · [libpq-fe.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L623) · [testlibpq.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L56)


<a id="method-capi_8dde6bdd53981b7c"></a>
## `PQclientEncoding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQclientEncoding ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQclientEncoding(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L421)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0999f2735e6cf5f"></a>
## `PQclosePortal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `portal` | `const char *` | Parameter of the source C declaration. |

```c
extern PGresult * PQclosePortal ( PGconn * conn , const char * portal )
```

PQclosePortal Close a previously created portal

This is exactly like PQclosePrepared, but for portals.  Note that at the
moment, libpq doesn't really expose portals to the client; but this can be
used with a portal created by a SQL DECLARE CURSOR command.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQclosePortal(conn := input_conn; portal := input_portal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2547) · [libpq-fe.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L618)


<a id="method-capi_7fb238ddd3fa4ec1"></a>
## `PQclosePrepared`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `stmt` | `const char *` | Parameter of the source C declaration. |

```c
extern PGresult * PQclosePrepared ( PGconn * conn , const char * stmt )
```

Close prepared statements and portals

PQclosePrepared
Close a previously prepared statement

If the query was not even sent, return NULL; conn->errorMessage is set to
a relevant message.
If the query was sent, a new PGresult is returned (which could indicate
either success or failure).  On success, the PGresult contains status
PGRES_COMMAND_OK. The user is responsible for freeing the PGresult via
PQclear() when done with it.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQclosePrepared(conn := input_conn; stmt := input_stmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2526) · [libpq-fe.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L616) · [libpq-fe.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L617)


<a id="method-capi_e34dd28f18bfbe2f"></a>
## `PQcmdStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `PGresult *` | Parameter of the source C declaration. |

```c
extern char * PQcmdStatus ( PGresult * res )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcmdStatus(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L600)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7847128c5218b21a"></a>
## `PQcmdTuples`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `PGresult *` | Parameter of the source C declaration. |

```c
extern char * PQcmdTuples ( PGresult * res )
```

PQcmdTuples - If the last command was INSERT/UPDATE/DELETE/MERGE/MOVE/FETCH/COPY, return a string containing the number of inserted/affected tuples. If not, return "".

XXX: this should probably return an int

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcmdTuples(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3844) · [libpq-fe.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L603)


<a id="method-capi_9a1e18835fd02f0a"></a>
## `PQconndefaults`

### Arguments

No arguments.

```c
extern PQconninfoOption * PQconndefaults ( void )
```

get info about connection options known to PQconnectdb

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

**Native result:** `PQconninfoOption *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconndefaults()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [fe-connect.c:2176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2176) · [libpq-fe.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L345) · [libpq-fe.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L346)


<a id="method-capi_40aedac9b316bbf2"></a>
## `PQconnectPoll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern PostgresPollingStatusType PQconnectPoll ( PGconn * conn )
```

---------------- PQconnectPoll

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

**Native result:** `PostgresPollingStatusType`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconnectPoll(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2880) · [libpq-fe.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L328)


<a id="method-capi_eef84ccdc21c5c80"></a>
## `PQconnectStart`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conninfo` | `const char *` | Parameter of the source C declaration. |

```c
extern PGconn * PQconnectStart ( const char * conninfo )
```

Asynchronous (non-blocking)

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

**Native result:** `PGconn *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconnectStart(conninfo := input_conninfo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L928) · [libpq-fe.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L324) · [libpq-fe.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L325)


<a id="method-capi_4b1e62b8ab47b6d0"></a>
## `PQconnectStartParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `keywords` | `const char * const *` | Parameter of the source C declaration. |
| `values` | `const char * const *` | Parameter of the source C declaration. |
| `expand_dbname` | `int` | Parameter of the source C declaration. |

```c
extern PGconn * PQconnectStartParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

PQconnectStartParams

Begins the establishment of a connection to a postgres backend through the
postmaster using connection information in a struct.

See comment for PQconnectdbParams for the definition of the string format.

Returns a PGconn*.  If NULL is returned, a malloc error has occurred, and
you should not attempt to proceed with this connection.  If the status
field of the connection returned is CONNECTION_BAD, an error has
occurred. In this case you should call PQfinish on the result, (perhaps
inspecting the error message first).  Other fields of the structure may not
be valid if that occurs.  If the status field is not CONNECTION_BAD, then
this stage has succeeded - call PQconnectPoll, using select(2) to see when
this is necessary.

See PQconnectPoll for more info.

**Native result:** `PGconn *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconnectStartParams(keywords := input_keywords; values := input_values; expand_dbname := input_expand_dbname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L847) · [libpq-fe.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L326)


<a id="method-capi_2ddfc3605fd1818d"></a>
## `PQconnectdb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conninfo` | `const char *` | Parameter of the source C declaration. |

```c
extern PGconn * PQconnectdb ( const char * conninfo )
```

Synchronous (blocking)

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

**Native result:** `PGconn *`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconnectdb(conninfo := input_conninfo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L796) · [libpq-fe.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L330) · [libpq-fe.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L331) · [testlibpq.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L41)


<a id="method-capi_c898e74dc9435a92"></a>
## `PQconnectdbParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `keywords` | `const char * const *` | Parameter of the source C declaration. |
| `values` | `const char * const *` | Parameter of the source C declaration. |
| `expand_dbname` | `int` | Parameter of the source C declaration. |

```c
extern PGconn * PQconnectdbParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

PQconnectdbParams

establishes a connection to a postgres backend through the postmaster
using connection information in two arrays.

The keywords array is defined as

const char *params[] = {"option1", "option2", NULL}

The values array is defined as

const char *values[] = {"value1", "value2", NULL}

Returns a PGconn* which is needed for all subsequent libpq calls, or NULL
if a memory allocation failed.
If the status field of the connection returned is CONNECTION_BAD,
then some fields may be null'ed out instead of having valid values.

You should call PQfinish (if conn is not NULL) regardless of whether this
call succeeded.

**Native result:** `PGconn *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconnectdbParams(keywords := input_keywords; values := input_values; expand_dbname := input_expand_dbname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L742) · [libpq-fe.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L332)


<a id="method-capi_c3a619e8250a7eeb"></a>
## `PQconnectionNeedsPassword`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQconnectionNeedsPassword ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconnectionNeedsPassword(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L418)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3567d8859dfc4107"></a>
## `PQconnectionUsedGSSAPI`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQconnectionUsedGSSAPI ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedGSSAPI(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L420)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd90d2e5a36024f0"></a>
## `PQconnectionUsedPassword`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQconnectionUsedPassword ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedPassword(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L419)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6cf3398d17f83664"></a>
## `PQconninfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern PQconninfoOption * PQconninfo ( PGconn * conn )
```

return the connection options used by a live connection

Return the connection options used for the connection

**Native result:** `PQconninfoOption *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconninfo(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:7417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7417) · [libpq-fe.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L351) · [libpq-fe.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L352)


<a id="method-capi_52121c86e83cf04b"></a>
## `PQconninfoFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `connOptions` | `PQconninfoOption *` | Parameter of the source C declaration. |

```c
extern void PQconninfoFree ( PQconninfoOption * connOptions )
```

free the data structure returned by PQconndefaults() or PQconninfoParse()

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconninfoFree(connOptions := input_connOptions)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L354) · [libpq-fe.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L355)


<a id="method-capi_40dd27759e00f603"></a>
## `PQconninfoParse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conninfo` | `const char *` | Parameter of the source C declaration. |
| `errmsg` | `char * *` | Parameter of the source C declaration. |

```c
extern PQconninfoOption * PQconninfoParse ( const char * conninfo , char * * errmsg )
```

parse connection options in same way as PQconnectdb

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

**Native result:** `PQconninfoOption *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconninfoParse(conninfo := input_conninfo; errmsg := input_errmsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:6165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L6165) · [libpq-fe.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L348) · [libpq-fe.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L349)


<a id="method-capi_821206aeb06f01c3"></a>
## `PQconsumeInput`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQconsumeInput ( PGconn * conn )
```

Consume any available input from the backend 0 return: some kind of trouble 1 return: no problem

**Native result:** `int`.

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

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQconsumeInput(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1995) · [libpq-fe.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L534) · [testlibpq2.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L132)


<a id="method-capi_22661bdf1b8e0445"></a>
## `PQcopyResult`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const PGresult *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
extern PGresult * PQcopyResult ( const PGresult * src , int flags )
```

PQcopyResult

Returns a deep copy of the provided 'src' PGresult, which cannot be NULL.
The 'flags' argument controls which portions of the result will or will
NOT be copied.  The created result is always put into the
PGRES_TUPLES_OK status.  The source result error message is not copied,
although cmdStatus is.

To set custom attributes, use PQsetResultAttrs.  That function requires
that there are no attrs contained in the result, so to use that
function you cannot use the PG_COPYRES_ATTRS or PG_COPYRES_TUPLES
options with this function.

Options:
PG_COPYRES_ATTRS - Copy the source result's attributes

PG_COPYRES_TUPLES - Copy the source result's tuples.  This implies
copying the attrs, seeing how the attrs are needed by the tuples.

PG_COPYRES_EVENTS - Copy the source result's events.

PG_COPYRES_NOTICEHOOKS - Copy the source result's notice hooks.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQcopyResult(src := input_src; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L294) · [libpq-fe.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L637)


<a id="method-capi_800110ccae66107f"></a>
## `PQdb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQdb ( const PGconn * conn )
```

Accessor functions for PGconn objects

=========== accessor functions for PGconn =========

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQdb(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:7476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7476) · [libpq-fe.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L398) · [libpq-fe.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L399)


<a id="method-capi_fa7bfa6a51611c31"></a>
## `PQdefaultAuthDataHook`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `type` | `PGauthData` | Parameter of the source C declaration. |
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |

```c
extern int PQdefaultAuthDataHook ( PGauthData type , PGconn * conn , void * data )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQdefaultAuthDataHook(type := input_type; conn := input_conn; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L817)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1848d80ca12651af"></a>
## `PQdefaultSSLKeyPassHook_OpenSSL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buf` | `char *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQdefaultSSLKeyPassHook_OpenSSL ( char * buf , int size , PGconn * conn )
```

This is the default handler to return a client cert password from conn->sslpassword. Apps may install it explicitly if they want to prevent openssl from ever prompting on stdin.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQdefaultSSLKeyPassHook_OpenSSL(buf := input_buf; size := input_size; conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-secure-openssl.c:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure-openssl.c#L1930) · [libpq-fe.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L831)


<a id="method-capi_32b4f45076d1bcd4"></a>
## `PQdescribePortal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `portal` | `const char *` | Parameter of the source C declaration. |

```c
extern PGresult * PQdescribePortal ( PGconn * conn , const char * portal )
```

PQdescribePortal Obtain information about a previously created portal

This is much like PQdescribePrepared, except that no parameter info is
returned.  Note that at the moment, libpq doesn't really expose portals
to the client; but this can be used with a portal created by a SQL
DECLARE CURSOR command.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQdescribePortal(conn := input_conn; portal := input_portal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2481) · [libpq-fe.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L612)


<a id="method-capi_3017c31eab3c2758"></a>
## `PQdescribePrepared`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `stmt` | `const char *` | Parameter of the source C declaration. |

```c
extern PGresult * PQdescribePrepared ( PGconn * conn , const char * stmt )
```

Describe prepared statements and portals

PQdescribePrepared
Obtain information about a previously prepared statement

If the query was not even sent, return NULL; conn->errorMessage is set to
a relevant message.
If the query was sent, a new PGresult is returned (which could indicate
either success or failure).  On success, the PGresult contains status
PGRES_COMMAND_OK, and its parameter and column-heading fields describe
the statement's inputs and outputs respectively.
The user is responsible for freeing the PGresult via PQclear()
when done with it.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQdescribePrepared(conn := input_conn; stmt := input_stmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2458) · [libpq-fe.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L610) · [libpq-fe.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L611)


<a id="method-capi_edd8067cef09edd5"></a>
## `PQdisplayTuples`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `fillAlign` | `int` | Parameter of the source C declaration. |
| `fieldSep` | `const char *` | Parameter of the source C declaration. |
| `printHeader` | `int` | Parameter of the source C declaration. |
| `quiet` | `int` | Parameter of the source C declaration. |

```c
extern void PQdisplayTuples ( const PGresult * res , FILE * fp , int fillAlign , const char * fieldSep , int printHeader , int quiet )
```

really old printing routines

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQdisplayTuples(res := input_res; fp := input_fp; fillAlign := input_fillAlign; fieldSep := input_fieldSep; printHeader := input_printHeader; quiet := input_quiet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L668) · [libpq-fe.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L671)


<a id="method-capi_05556c4ba271a7d9"></a>
## `PQdsplen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `encoding` | `int` | Parameter of the source C declaration. |

```c
extern int PQdsplen ( const char * s , int encoding )
```

Determine display length of multibyte encoded char at *s

Returns the display length of the character beginning at s, using the
specified encoding.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQdsplen(s := input_s; encoding := input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-misc.c:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1415) · [libpq-fe.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L724) · [libpq-fe.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L725)


<a id="method-capi_5023225378f32410"></a>
## `PQencryptPassword`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `passwd` | `const char *` | Parameter of the source C declaration. |
| `user` | `const char *` | Parameter of the source C declaration. |

```c
extern char * PQencryptPassword ( const char * passwd , const char * user )
```

PQencryptPassword -- exported routine to encrypt a password with MD5

This function is equivalent to calling PQencryptPasswordConn with
"md5" as the encryption method, except that this doesn't require
a connection object.  This function is deprecated, use
PQencryptPasswordConn instead.

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQencryptPassword(passwd := input_passwd; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-auth.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1356) · [libpq-fe.h:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L810)


<a id="method-capi_1d7460c4d5ff70c6"></a>
## `PQencryptPasswordConn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `passwd` | `const char *` | Parameter of the source C declaration. |
| `user` | `const char *` | Parameter of the source C declaration. |
| `algorithm` | `const char *` | Parameter of the source C declaration. |

```c
extern char * PQencryptPasswordConn ( PGconn * conn , const char * passwd , const char * user , const char * algorithm )
```

PQencryptPasswordConn -- exported routine to encrypt a password

This is intended to be used by client applications that wish to send
commands like ALTER USER joe PASSWORD 'pwd'.  The password need not
be sent in cleartext if it is encrypted on the client side.  This is
good because it ensures the cleartext password won't end up in logs,
pg_stat displays, etc.  We export the function so that clients won't
be dependent on low-level details like whether the encryption is MD5
or something else.

Arguments are a connection object, the cleartext password, the SQL
name of the user it is for, and a string indicating the algorithm to
use for encrypting the password.  If algorithm is NULL, this queries
the server for the current 'password_encryption' value.  If you wish
to avoid that, e.g. to avoid blocking, you can execute
'show password_encryption' yourself before calling this function, and
pass it as the algorithm.

Return value is a malloc'd string.  The client may assume the string
doesn't contain any special characters that would require escaping.
On error, an error message is stored in the connection object, and
returns NULL.

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQencryptPasswordConn(conn := input_conn; passwd := input_passwd; user := input_user; algorithm := input_algorithm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-auth.c:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1383) · [libpq-fe.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L811)


<a id="method-capi_a9b3bd3df47a365c"></a>
## `PQendcopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQendcopy ( PGconn * conn )
```

PQendcopy After completing the data transfer portion of a copy in/out, the application must call this routine to finish the command protocol.

This is deprecated; it's cleaner to use PQgetResult to get the transfer
status.

**Result:** 0 on success
1 on failure

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQendcopy(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2953) · [libpq-fe.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L556)


<a id="method-capi_ffdc75db7ebfe1a4"></a>
## `PQenterPipelineMode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQenterPipelineMode ( PGconn * conn )
```

Routines for pipeline mode management

PQenterPipelineMode
Put an idle connection in pipeline mode.

Returns 1 on success. On failure, errorMessage is set and 0 is returned.

Commands submitted after this can be pipelined on the connection;
there's no requirement to wait for one to finish before the next is
dispatched.

Queuing of a new query or syncing during COPY is not allowed.

A set of commands is terminated by a PQpipelineSync.  Multiple sync
points can be established while in pipeline mode.  Pipeline mode can
be exited by calling PQexitPipelineMode() once all results are processed.

This doesn't actually send anything on the wire, it just puts libpq
into a state where it can pipeline work.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQenterPipelineMode(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3053) · [libpq-fe.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L536) · [libpq-fe.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L537)


<a id="method-capi_420d04f9146dce18"></a>
## `PQenv2encoding`

### Arguments

No arguments.

```c
extern int PQenv2encoding ( void )
```

Get encoding id from environment variable PGCLIENTENCODING

Get encoding id from environment variable PGCLIENTENCODING.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQenv2encoding()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [fe-misc.c:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1425) · [libpq-fe.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L727) · [libpq-fe.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L728)


<a id="method-capi_54127c46fd5b2190"></a>
## `PQerrorMessage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQerrorMessage ( const PGconn * conn )
```

**Native result:** `char *`.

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

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQerrorMessage(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L414) · [testlibpq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4801a5bb6dee5f76"></a>
## `PQescapeBytea`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `from` | `const unsigned char *` | Parameter of the source C declaration. |
| `from_length` | `size_t` | Parameter of the source C declaration. |
| `to_length` | `size_t *` | Parameter of the source C declaration. |

```c
extern unsigned char * PQescapeBytea ( const unsigned char * from , size_t from_length , size_t * to_length )
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQescapeBytea(from := input_from; from_length := input_from_length; to_length := input_to_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L657)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2dcf6f0593c42d6d"></a>
## `PQescapeByteaConn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `from` | `const unsigned char *` | Parameter of the source C declaration. |
| `from_length` | `size_t` | Parameter of the source C declaration. |
| `to_length` | `size_t *` | Parameter of the source C declaration. |

```c
extern unsigned char * PQescapeByteaConn ( PGconn * conn , const unsigned char * from , size_t from_length , size_t * to_length )
```

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQescapeByteaConn(conn := input_conn; from := input_from; from_length := input_from_length; to_length := input_to_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L649)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb072368b8ed0801"></a>
## `PQescapeIdentifier`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `str` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
extern char * PQescapeIdentifier ( PGconn * conn , const char * str , size_t len )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQescapeIdentifier(conn := input_conn; str := input_str; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L648)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_755f7e79098d9688"></a>
## `PQescapeLiteral`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `str` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
extern char * PQescapeLiteral ( PGconn * conn , const char * str , size_t len )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQescapeLiteral(conn := input_conn; str := input_str; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L647)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cb809d9831100d05"></a>
## `PQescapeString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `to` | `char *` | Parameter of the source C declaration. |
| `from` | `const char *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |

```c
extern size_t PQescapeString ( char * to , const char * from , size_t length )
```

These forms are deprecated!

**Native result:** `size_t`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQescapeString(to := input_to; from := input_from; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L655) · [libpq-fe.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L656)


<a id="method-capi_7a104d6b4d9c65ba"></a>
## `PQescapeStringConn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `to` | `char *` | Parameter of the source C declaration. |
| `from` | `const char *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `error` | `int *` | Parameter of the source C declaration. |

```c
extern size_t PQescapeStringConn ( PGconn * conn , char * to , const char * from , size_t length , int * error )
```

Quoting strings before inclusion in queries.

**Native result:** `size_t`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQescapeStringConn(conn := input_conn; to := input_to; from := input_from; length := input_length; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L643) · [libpq-fe.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L644)


<a id="method-capi_d8646e2ff435cf8c"></a>
## `PQexec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `query` | `const char *` | Parameter of the source C declaration. |

```c
extern PGresult * PQexec ( PGconn * conn , const char * query )
```

Simple synchronous query

PQexec
send a query to the backend and package up the result in a PGresult

If the query was not even sent, return NULL; conn->errorMessage is set to
a relevant message.
If the query was sent, a new PGresult is returned (which could indicate
either success or failure).
The user is responsible for freeing the PGresult via PQclear()
when done with it.

**Native result:** `PGresult *`.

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

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQexec(conn := input_conn; query := input_query)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2267) · [libpq-fe.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L485) · [libpq-fe.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L486) · [testlibpq.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L51)


<a id="method-capi_7cca44c86807a073"></a>
## `PQexecParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `command` | `const char *` | Parameter of the source C declaration. |
| `nParams` | `int` | Parameter of the source C declaration. |
| `paramTypes` | `const Oid *` | Parameter of the source C declaration. |
| `paramValues` | `const char * const *` | Parameter of the source C declaration. |
| `paramLengths` | `const int *` | Parameter of the source C declaration. |
| `paramFormats` | `const int *` | Parameter of the source C declaration. |
| `resultFormat` | `int` | Parameter of the source C declaration. |

```c
extern PGresult * PQexecParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQexecParams Like PQexec, but use extended query protocol so we can pass parameters

**Native result:** `PGresult *`.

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

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQexecParams(conn := input_conn; command := input_command; nParams := input_nParams; paramTypes := input_paramTypes; paramValues := input_paramValues; paramLengths := input_paramLengths; paramFormats := input_paramFormats; resultFormat := input_resultFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2288) · [libpq-fe.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L487) · [testlibpq3.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L169)


<a id="method-capi_bb1789318fb9f97d"></a>
## `PQexecPrepared`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `stmtName` | `const char *` | Parameter of the source C declaration. |
| `nParams` | `int` | Parameter of the source C declaration. |
| `paramValues` | `const char * const *` | Parameter of the source C declaration. |
| `paramLengths` | `const int *` | Parameter of the source C declaration. |
| `paramFormats` | `const int *` | Parameter of the source C declaration. |
| `resultFormat` | `int` | Parameter of the source C declaration. |

```c
extern PGresult * PQexecPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQexecPrepared Like PQexec, but execute a previously prepared statement, using extended query protocol so we can pass parameters

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQexecPrepared(conn := input_conn; stmtName := input_stmtName; nParams := input_nParams; paramValues := input_paramValues; paramLengths := input_paramLengths; paramFormats := input_paramFormats; resultFormat := input_resultFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2334) · [libpq-fe.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L498)


<a id="method-capi_70379624e079ade6"></a>
## `PQexitPipelineMode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQexitPipelineMode ( PGconn * conn )
```

PQexitPipelineMode End pipeline mode and return to normal command mode.

Returns 1 in success (pipeline mode successfully ended, or not in pipeline
mode).

Returns 0 if in pipeline mode and cannot be ended yet.  Error message will
be set.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQexitPipelineMode(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3093) · [libpq-fe.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L538)


<a id="method-capi_a917453df7ad9830"></a>
## `PQfformat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern int PQfformat ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfformat(res := input_res; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L596)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_135fd64ce24116bc"></a>
## `PQfinish`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern void PQfinish ( PGconn * conn )
```

close the current connection and free the PGconn data structure

PQfinish: properly close a connection to the backend. Also frees
the PGconn data structure so it shouldn't be re-used after this.

**Native result:** `void`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfinish(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:5302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5302) · [libpq-fe.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L342) · [libpq-fe.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L343) · [testlibpq.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L16)


<a id="method-capi_52ce87fc84ba364c"></a>
## `PQfireResultCreateEvents`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `res` | `PGresult *` | Parameter of the source C declaration. |

```c
extern int PQfireResultCreateEvents ( PGconn * conn , PGresult * res )
```

Fires RESULTCREATE events for an application-created PGresult.

Fire RESULTCREATE events for an application-created PGresult.

The conn argument can be NULL if event procedures won't use it.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfireResultCreateEvents(conn := input_conn; res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-events.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L179) · [libpq-events.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L87) · [libpq-events.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L88)


<a id="method-capi_ce7407ccb78bc59e"></a>
## `PQflush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQflush ( PGconn * conn )
```

Force the write buffer to be written (or at least try)

try to force data out, really only useful for non-blocking users

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQflush(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:4029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4029) · [libpq-fe.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L566) · [libpq-fe.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L567)


<a id="method-capi_10e0f223877bcad8"></a>
## `PQfmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern int PQfmod ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfmod(res := input_res; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L599)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ed84f44e7849762"></a>
## `PQfn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fnid` | `int` | Parameter of the source C declaration. |
| `result_buf` | `int *` | Parameter of the source C declaration. |
| `result_len` | `int *` | Parameter of the source C declaration. |
| `result_is_int` | `int` | Parameter of the source C declaration. |
| `args` | `const PQArgBlock *` | Parameter of the source C declaration. |
| `nargs` | `int` | Parameter of the source C declaration. |

```c
extern PGresult * PQfn ( PGconn * conn , int fnid , int * result_buf , int * result_len , int result_is_int , const PQArgBlock * args , int nargs )
```

"Fast path" interface --- not really recommended for application use

----------------
PQfn -	Send a function call to the POSTGRES backend.

otherwise this should be 0
(each has length, if integer, and value/pointer)

RETURNS
PGresult with status = PGRES_COMMAND_OK if successful.
*result_len is > 0 if there is a return value, 0 if not.
PGresult with status = PGRES_FATAL_ERROR if backend returns an error.
NULL on communications failure.  conn->errorMessage will be set.
----------------

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfn(conn := input_conn; fnid := input_fnid; result_buf := input_result_buf; result_len := input_result_len; result_is_int := input_result_is_int; args := input_args; nargs := input_nargs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2975) · [libpq-fe.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L569) · [libpq-fe.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L573)


<a id="method-capi_19121871f8b2c522"></a>
## `PQfname`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern char * PQfname ( const PGresult * res , int field_num )
```

returns NULL if the field_num is invalid

**Native result:** `char *`.

**Upstream usage excerpt:**

```c
}

/* first, print out the attribute names */
nFields = PQnfields(res);
for (i = 0; i < nFields; i++)
	printf("%-15s", PQfname(res, i));
printf("\n\n");

/* next, print out the rows */
for (i = 0; i < PQntuples(res); i++)
{
	for (j = 0; j < nFields; j++)
		printf("%-15s", PQgetvalue(res, i, j));
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfname(res := input_res; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3594) · [libpq-fe.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L592) · [testlibpq.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L106)


<a id="method-capi_4678cef32a8d0a90"></a>
## `PQfnumber`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `field_name` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQfnumber ( const PGresult * res , const char * field_name )
```

PQfnumber: find column number given column name

The column name is parsed as if it were in a SQL statement, including
case-folding and double-quote processing.  But note a possible gotcha:
downcasing in the frontend might follow different locale rules than
downcasing in the backend...

Returns -1 if no match.  In the present backend it is also possible
to have multiple matches, in which case the first one is found.

**Native result:** `int`.

**Upstream usage excerpt:**

```c
int			i_fnum,
			t_fnum,
			b_fnum;

/* Use PQfnumber to avoid assumptions about field order in result */
i_fnum = PQfnumber(res, "i");
t_fnum = PQfnumber(res, "t");
b_fnum = PQfnumber(res, "b");

for (i = 0; i < PQntuples(res); i++)
{
	char	   *iptr;
	char	   *tptr;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL; сначала выполнить соседний testlibpq3.sql в отдельной тестовой БД.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfnumber(res := input_res; field_name := input_field_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3608) · [libpq-fe.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L593) · [testlibpq3.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L69)


<a id="method-capi_36b664606c5510c8"></a>
## `PQfreeCancel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cancel` | `PGcancel *` | Parameter of the source C declaration. |

```c
extern void PQfreeCancel ( PGcancel * cancel )
```

free a cancel structure

PQfreeCancel: free a cancel structure

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfreeCancel(cancel := input_cancel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L500) · [libpq-fe.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L389) · [libpq-fe.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L390)


<a id="method-capi_0deeb3a8e58729c6"></a>
## `PQfreemem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |

```c
extern void PQfreemem ( void * ptr )
```

For freeing other alloc'd results, such as PGnotify structs

PQfreemem - safely frees memory allocated

Needed mostly by Win32, unless multithreaded DLL (/MD in VC6)
Used for freeing memory from PQescapeBytea()/PQunescapeBytea()

**Native result:** `void`.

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

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfreemem(ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:4056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4056) · [libpq-fe.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L625) · [libpq-fe.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L626) · [testlibpq2.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L138)


<a id="method-capi_60d272bf93404955"></a>
## `PQfsize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern int PQfsize ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfsize(res := input_res; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L598)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ab2114117f8cbff1"></a>
## `PQftable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern Oid PQftable ( const PGresult * res , int field_num )
```

**Native result:** `Oid`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQftable(res := input_res; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L594)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c16cd2c65ad2d13"></a>
## `PQftablecol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern int PQftablecol ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQftablecol(res := input_res; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L595)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14b0434ee9d70c48"></a>
## `PQftype`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern Oid PQftype ( const PGresult * res , int field_num )
```

**Native result:** `Oid`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQftype(res := input_res; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L597)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_020b185303706717"></a>
## `PQfullProtocolVersion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQfullProtocolVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQfullProtocolVersion(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L412)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_264f89bca91ebd31"></a>
## `PQgetAuthDataHook`

### Arguments

No arguments.

```c
extern PQauthDataHook_type PQgetAuthDataHook ( void )
```

**Native result:** `PQauthDataHook_type`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetAuthDataHook()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [libpq-fe.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L816)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1ffc3e6b9f7ebc7"></a>
## `PQgetCancel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern PGcancel * PQgetCancel ( PGconn * conn )
```

request a cancel structure

PQgetCancel: get a PGcancel structure corresponding to a connection.

A copy is needed to be able to cancel a running query from a different
thread. If the same structure is used all structure members would have
to be individually locked (if the entire structure was locked, it would
be impossible to cancel a synchronous query because the structure would
have to stay locked for the duration of the query).

**Native result:** `PGcancel *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetCancel(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L358) · [libpq-fe.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L386) · [libpq-fe.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L387)


<a id="method-capi_3454c7dc13dfc011"></a>
## `PQgetCopyData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `buffer` | `char * *` | Parameter of the source C declaration. |
| `async` | `int` | Parameter of the source C declaration. |

```c
extern int PQgetCopyData ( PGconn * conn , char * * buffer , int async )
```

PQgetCopyData - read a row of data from the backend during COPY OUT or COPY BOTH

If successful, sets *buffer to point to a malloc'd row of data, and
returns row length (always > 0) as result.
Returns 0 if no row available yet (only possible if async is true),
-1 if end of copy (consult PQgetResult), or -2 if error (consult
PQerrorMessage).

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetCopyData(conn := input_conn; buffer := input_buffer; async := input_async)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2822) · [libpq-fe.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L549)


<a id="method-capi_7d4abc4afccf6035"></a>
## `PQgetCurrentTimeUSec`

### Arguments

No arguments.

```c
extern pg_usec_time_t PQgetCurrentTimeUSec ( void )
```

Get current time in the form PQsocketPoll wants

PQgetCurrentTimeUSec: get current time with microsecond precision

This provides a platform-independent way of producing a reference
value for PQsocketPoll's timeout parameter.

**Native result:** `pg_usec_time_t`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetCurrentTimeUSec()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [fe-misc.c:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1372) · [libpq-fe.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L715) · [libpq-fe.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L716)


<a id="method-capi_9b5cc8aa80d5d156"></a>
## `PQgetResult`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern PGresult * PQgetResult ( PGconn * conn )
```

PQgetResult Get the next PGresult produced by a query. Returns NULL if no query work remains or an error has occurred (e.g. out of memory).

In pipeline mode, once all the result of a query have been returned,
PQgetResult returns NULL to let the user know that the next
query is being processed.  At the end of the pipeline, returns a
result with PQresultStatus(result) == PGRES_PIPELINE_SYNC.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetResult(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2067) · [libpq-fe.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L530)


<a id="method-capi_1387c16ef3c109e8"></a>
## `PQgetSSLKeyPassHook_OpenSSL`

### Arguments

No arguments.

```c
extern PQsslKeyPassHook_OpenSSL_type PQgetSSLKeyPassHook_OpenSSL ( void )
```

Dummy versions of OpenSSL key password hook functions, when built without OpenSSL.

**Native result:** `PQsslKeyPassHook_OpenSSL_type`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetSSLKeyPassHook_OpenSSL()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [fe-secure.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L478) · [libpq-fe.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L829)


<a id="method-capi_7e52e6cdc3070775"></a>
## `PQgetgssctx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern void * PQgetgssctx ( PGconn * conn )
```

Returns GSSAPI context if GSSAPI is in use

**Native result:** `void *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetgssctx(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L443) · [libpq-fe.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L444)


<a id="method-capi_90da7a1ea658bc17"></a>
## `PQgetisnull`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `tup_num` | `int` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern int PQgetisnull ( const PGresult * res , int tup_num , int field_num )
```

PQgetisnull: returns the null status of a field value.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetisnull(res := input_res; tup_num := input_tup_num; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3928) · [libpq-fe.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L606)


<a id="method-capi_7901027b43865f89"></a>
## `PQgetlength`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `tup_num` | `int` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern int PQgetlength ( const PGresult * res , int tup_num , int field_num )
```

PQgetlength: returns the actual length of a field value in bytes.

**Native result:** `int`.

**Upstream usage excerpt:**

```c
 * as a C string.
 *
 * The binary representation of BYTEA is a bunch of bytes, which could
 * include embedded nulls so we have to pay attention to field length.
 */
blen = PQgetlength(res, i, b_fnum);

printf("tuple %d: got\n", i);
printf(" i = (%d bytes) %d\n",
	   PQgetlength(res, i, i_fnum), ival);
printf(" t = (%d bytes) '%s'\n",
	   PQgetlength(res, i, t_fnum), tptr);
printf(" b = (%d bytes) ", blen);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL; сначала выполнить соседний testlibpq3.sql в отдельной тестовой БД.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetlength(res := input_res; tup_num := input_tup_num; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3914) · [libpq-fe.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L605) · [testlibpq3.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L100)


<a id="method-capi_1b0657429fc20bba"></a>
## `PQgetline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `length` | `int` | Parameter of the source C declaration. |

```c
extern int PQgetline ( PGconn * conn , char * buffer , int length )
```

Deprecated routines for copy in/out

PQgetline - gets a newline-terminated string from the backend.

Chiefly here so that applications can use "COPY <rel> to stdout"
and read the output string.  Returns a null-terminated string in `buffer`.

XXX this routine is now deprecated, because it can't handle binary data.
If called during a COPY BINARY we return EOF.

PQgetline reads up to `length`-1 characters (like fgets(3)) but strips
the terminating \n (like gets(3)).

CAUTION: the caller is responsible for detecting the end-of-copy signal
(a line containing just "\.") when using this routine.

**Result:** EOF if error (eg, invalid arguments are given)
0 if EOL is reached (i.e., \n has been read)
(this is required for backward-compatibility -- this
routine used to always return EOF or 0, assuming that
the line ended within `length` bytes.)
1 in other cases (i.e., the buffer was filled before \n is reached)

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetline(conn := input_conn; buffer := input_buffer; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2847) · [libpq-fe.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L551) · [libpq-fe.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L552)


<a id="method-capi_d9e4b02283e316a6"></a>
## `PQgetlineAsync`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `bufsize` | `int` | Parameter of the source C declaration. |

```c
extern int PQgetlineAsync ( PGconn * conn , char * buffer , int bufsize )
```

PQgetlineAsync - gets a COPY data row without blocking.

This routine is for applications that want to do "COPY <rel> to stdout"
asynchronously, that is without blocking.  Having issued the COPY command
and gotten a PGRES_COPY_OUT response, the app should call PQconsumeInput
and this routine until the end-of-data signal is detected.  Unlike
PQgetline, this routine takes responsibility for detecting end-of-data.

On each call, PQgetlineAsync will return data if a complete data row
is available in libpq's input buffer.  Otherwise, no data is returned
until the rest of the row arrives.

If -1 is returned, the end-of-data signal has been recognized (and removed
from libpq's input buffer).  The caller *must* next call PQendcopy and
then return to normal processing.

**Result:** -1    if the end-of-copy-data marker has been recognized
0	   if no data is available
>0    the number of bytes returned.

The data returned will not extend beyond a data-row boundary.  If possible
a whole row will be returned at one time.  But if the buffer offered by
the caller is too small to hold a row sent by the backend, then a partial
data row will be returned.  In text mode this can be detected by testing
whether the last returned byte is '\n' or not.

The returned data is *not* null-terminated.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetlineAsync(conn := input_conn; buffer := input_buffer; bufsize := input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2886) · [libpq-fe.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L554)


<a id="method-capi_65f9a6d1b0e37570"></a>
## `PQgetssl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern void * PQgetssl ( PGconn * conn )
```

Get the OpenSSL structure associated with a connection. Returns NULL for unencrypted connections or if any other TLS library is in use.

**Native result:** `void *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetssl(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L430) · [libpq-fe.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L432)


<a id="method-capi_71f5881f91148b30"></a>
## `PQgetvalue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `tup_num` | `int` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |

```c
extern char * PQgetvalue ( const PGresult * res , int tup_num , int field_num )
```

PQgetvalue: return the value of field 'field_num' of row 'tup_num'

**Native result:** `char *`.

**Upstream usage excerpt:**

```c

/* next, print out the rows */
for (i = 0; i < PQntuples(res); i++)
{
	for (j = 0; j < nFields; j++)
		printf("%-15s", PQgetvalue(res, i, j));
	printf("\n");
}

PQclear(res);

/* close the portal ... we don't bother to check for errors ... */
res = PQexec(conn, "CLOSE myportal");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgetvalue(res := input_res; tup_num := input_tup_num; field_num := input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3902) · [libpq-fe.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L604) · [testlibpq.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L113)


<a id="method-capi_22504fbe18361486"></a>
## `PQgssEncInUse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQgssEncInUse ( PGconn * conn )
```

Return true if GSSAPI encryption is in use

Return true if GSSAPI encryption is in use.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQgssEncInUse(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-secure-gssapi.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure-gssapi.c#L774) · [libpq-fe.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L440) · [libpq-fe.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L441)


<a id="method-capi_fa1a70c2384010a5"></a>
## `PQhost`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQhost ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQhost(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L402)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f345c1bfb592b769"></a>
## `PQhostaddr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQhostaddr ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQhostaddr(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L403)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a93daf5c6108986"></a>
## `PQinitOpenSSL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `do_ssl` | `int` | Parameter of the source C declaration. |
| `do_crypto` | `int` | Parameter of the source C declaration. |

```c
extern void PQinitOpenSSL ( int do_ssl , int do_crypto )
```

More detailed way to tell libpq whether it needs to initialize OpenSSL

Exported function to allow application to tell us it's already initialized
OpenSSL.  Since OpenSSL 1.1.0 it is no longer required to explicitly
initialize libssl and libcrypto, so this is a no-op.  This function remains
for backwards API compatibility.

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQinitOpenSSL(do_ssl := input_do_ssl; do_crypto := input_do_crypto)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-secure.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L122) · [libpq-fe.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L437) · [libpq-fe.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L438)


<a id="method-capi_6c1fe25e5e449290"></a>
## `PQinitSSL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `do_init` | `int` | Parameter of the source C declaration. |

```c
extern void PQinitSSL ( int do_init )
```

Tell libpq whether it needs to initialize OpenSSL

Exported function to allow application to tell us it's already initialized
OpenSSL.  Since OpenSSL 1.1.0 it is no longer required to explicitly
initialize libssl and libcrypto, so this is a no-op.  This function remains
for backwards API compatibility.

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQinitSSL(do_init := input_do_init)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-secure.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L110) · [libpq-fe.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L434) · [libpq-fe.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L435)


<a id="method-capi_93f307338fee5218"></a>
## `PQinstanceData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |
| `proc` | `PGEventProc` | Parameter of the source C declaration. |

```c
extern void * PQinstanceData ( const PGconn * conn , PGEventProc proc )
```

Gets the PGconn instance data for the provided proc.

Obtain the "instance data", if any, for the event.

**Native result:** `void *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQinstanceData(conn := input_conn; proc := input_proc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-events.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L117) · [libpq-events.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L78) · [libpq-events.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L79)


<a id="method-capi_eb9f0e6c4b851751"></a>
## `PQisBusy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQisBusy ( PGconn * conn )
```

Routines for managing an asynchronous query

PQisBusy
Return true if PQgetResult would block waiting for input.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQisBusy(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2042) · [libpq-fe.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L532) · [libpq-fe.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L533)


<a id="method-capi_a8465bd2557f87b1"></a>
## `PQisnonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQisnonblocking ( const PGconn * conn )
```

return the blocking status of the database connection true == nonblocking, false == blocking

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQisnonblocking(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:4009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4009) · [libpq-fe.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L560)


<a id="method-capi_552ba7505e6ffeff"></a>
## `PQisthreadsafe`

### Arguments

No arguments.

```c
extern int PQisthreadsafe ( void )
```

libpq is thread-safe?

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQisthreadsafe()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [fe-exec.c:4021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4021) · [libpq-fe.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L561)


<a id="method-capi_51a6709113661bd7"></a>
## `PQlibVersion`

### Arguments

No arguments.

```c
extern int PQlibVersion ( void )
```

Get the version of the libpq library in use

PQlibVersion: return the libpq version number

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQlibVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [fe-misc.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L61) · [libpq-fe.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L708) · [libpq-fe.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L709)


<a id="method-capi_5efa0868403e3496"></a>
## `PQmakeEmptyPGresult`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `status` | `ExecStatusType` | Parameter of the source C declaration. |

```c
extern PGresult * PQmakeEmptyPGresult ( PGconn * conn , ExecStatusType status )
```

Create and manipulate PGresults

PQmakeEmptyPGresult
returns a newly allocated, initialized PGresult with given status.
If conn is not NULL and status indicates an error, the conn's
errorMessage is copied.  Also, any PGEvents are copied from the conn.

Note: the logic to copy the conn's errorMessage is now vestigial;
no internal caller uses it.  However, that behavior is documented for
outside callers, so we'd better keep it.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQmakeEmptyPGresult(conn := input_conn; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L149) · [libpq-fe.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L635) · [libpq-fe.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L636)


<a id="method-capi_167abcbd36f69441"></a>
## `PQmblen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `encoding` | `int` | Parameter of the source C declaration. |

```c
extern int PQmblen ( const char * s , int encoding )
```

Determine length of multibyte encoded char at *s

Like pg_encoding_mblen().  Use this in callers that want the
dynamically-linked libpq's stance on encodings, even if that means
different behavior in different startups of the executable.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQmblen(s := input_s; encoding := input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-misc.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1393) · [libpq-fe.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L718) · [libpq-fe.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L719)


<a id="method-capi_4f8444466ea33269"></a>
## `PQmblenBounded`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `encoding` | `int` | Parameter of the source C declaration. |

```c
extern int PQmblenBounded ( const char * s , int encoding )
```

Same, but not more than the distance to the end of string s

Like pg_encoding_mblen_bounded().  Use this in callers that want the
dynamically-linked libpq's stance on encodings, even if that means
different behavior in different startups of the executable.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQmblenBounded(s := input_s; encoding := input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-misc.c:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1404) · [libpq-fe.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L721) · [libpq-fe.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L722)


<a id="method-capi_8d25bcfd3a33d199"></a>
## `PQnfields`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern int PQnfields ( const PGresult * res )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
	PQclear(res);
	exit_nicely(conn);
}

/* first, print out the attribute names */
nFields = PQnfields(res);
for (i = 0; i < nFields; i++)
	printf("%-15s", PQfname(res, i));
printf("\n\n");

/* next, print out the rows */
for (i = 0; i < PQntuples(res); i++)
{
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQnfields(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L590) · [testlibpq.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c54b57dc0028e9e"></a>
## `PQnotifies`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern PGnotify * PQnotifies ( PGconn * conn )
```

LISTEN/NOTIFY support

PQnotifies
returns a PGnotify* structure of the latest async notification
that has not yet been handled

returns NULL, if there is currently
no unhandled async notification from the backend

the CALLER is responsible for FREE'ing the structure returned

Note that this function does not read any new data from the socket;
so usually, caller should call PQconsumeInput() first.

**Native result:** `PGnotify *`.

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

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQnotifies(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2670) · [libpq-fe.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L543) · [libpq-fe.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L544) · [testlibpq2.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L133)


<a id="method-capi_a14ba45879f8d0ca"></a>
## `PQnparams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern int PQnparams ( const PGresult * res )
```

PQnparams: returns the number of input parameters of a prepared statement.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQnparams(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3942) · [libpq-fe.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L607)


<a id="method-capi_71abeabd8e94a5cd"></a>
## `PQntuples`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern int PQntuples ( const PGresult * res )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
for (i = 0; i < nFields; i++)
	printf("%-15s", PQfname(res, i));
printf("\n\n");

/* next, print out the rows */
for (i = 0; i < PQntuples(res); i++)
{
	for (j = 0; j < nFields; j++)
		printf("%-15s", PQgetvalue(res, i, j));
	printf("\n");
}

PQclear(res);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQntuples(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L589) · [testlibpq.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9e0d4879b63ac42"></a>
## `PQoidStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern char * PQoidStatus ( const PGresult * res )
```

old and ugly

PQoidStatus -
if the last command was an INSERT, return the oid string
if not, return ""

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQoidStatus(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3790) · [libpq-fe.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L601) · [libpq-fe.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L601)


<a id="method-capi_1b8dba7f43977f57"></a>
## `PQoidValue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern Oid PQoidValue ( const PGresult * res )
```

new and improved

PQoidValue -
a perhaps preferable form of the above which just returns
an Oid type

**Native result:** `Oid`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQoidValue(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3818) · [libpq-fe.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L602) · [libpq-fe.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L602)


<a id="method-capi_659cd3481e2a06ac"></a>
## `PQoptions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQoptions ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQoptions(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L406)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a20c39eea6ac8ad"></a>
## `PQparameterStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |
| `paramName` | `const char *` | Parameter of the source C declaration. |

```c
extern const char * PQparameterStatus ( const PGconn * conn , const char * paramName )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQparameterStatus(conn := input_conn; paramName := input_paramName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L409)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b8b260757aca338"></a>
## `PQparamtype`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `param_num` | `int` | Parameter of the source C declaration. |

```c
extern Oid PQparamtype ( const PGresult * res , int param_num )
```

PQparamtype: returns type Oid of the specified statement parameter.

**Native result:** `Oid`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQparamtype(res := input_res; param_num := input_param_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3953) · [libpq-fe.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L608)


<a id="method-capi_fe7ea39cdccb8474"></a>
## `PQpass`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQpass ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQpass(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L401)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e2d3baf67cf8618"></a>
## `PQping`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conninfo` | `const char *` | Parameter of the source C declaration. |

```c
extern PGPing PQping ( const char * conninfo )
```

PQping

check server status, accepting parameters identical to PQconnectdb

**Native result:** `PGPing`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQping(conninfo := input_conninfo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L830) · [libpq-fe.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L562)


<a id="method-capi_f7efc3a945203fa4"></a>
## `PQpingParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `keywords` | `const char * const *` | Parameter of the source C declaration. |
| `values` | `const char * const *` | Parameter of the source C declaration. |
| `expand_dbname` | `int` | Parameter of the source C declaration. |

```c
extern PGPing PQpingParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

PQpingParams

check server status, accepting parameters identical to PQconnectdbParams

**Native result:** `PGPing`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQpingParams(keywords := input_keywords; values := input_values; expand_dbname := input_expand_dbname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L777) · [libpq-fe.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L563)


<a id="method-capi_a1726c6d25f486d3"></a>
## `PQpipelineStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern PGpipelineStatus PQpipelineStatus ( const PGconn * conn )
```

**Native result:** `PGpipelineStatus`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQpipelineStatus(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L417)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6eba9f66de093279"></a>
## `PQpipelineSync`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQpipelineSync ( PGconn * conn )
```

PQpipelineSync Send a Sync message as part of a pipeline, and flush to server

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQpipelineSync(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3298) · [libpq-fe.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L539)


<a id="method-capi_608f8b8d54740278"></a>
## `PQport`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQport ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQport(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L404)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc7928d0325a346f"></a>
## `PQprepare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `stmtName` | `const char *` | Parameter of the source C declaration. |
| `query` | `const char *` | Parameter of the source C declaration. |
| `nParams` | `int` | Parameter of the source C declaration. |
| `paramTypes` | `const Oid *` | Parameter of the source C declaration. |

```c
extern PGresult * PQprepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

PQprepare Creates a prepared statement by issuing a Parse message.

If the query was not even sent, return NULL; conn->errorMessage is set to
a relevant message.
If the query was sent, a new PGresult is returned (which could indicate
either success or failure).
The user is responsible for freeing the PGresult via PQclear()
when done with it.

**Native result:** `PGresult *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQprepare(conn := input_conn; stmtName := input_stmtName; query := input_query; nParams := input_nParams; paramTypes := input_paramTypes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2311) · [libpq-fe.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L495)


<a id="method-capi_2014a73354f65f9c"></a>
## `PQprint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fout` | `FILE *` | Parameter of the source C declaration. |
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `po` | `const PQprintOpt *` | Parameter of the source C declaration. |

```c
extern void PQprint ( FILE * fout , const PGresult * res , const PQprintOpt * po )
```

=== in fe-print.c ===

PQprint()

Format results of a query for printing.

PQprintOpt is a typedef (structure) that contains
various flags and options. consult libpq-fe.h for
details

This function should probably be removed sometime since psql
doesn't use it anymore. It is unclear to what extent this is used
by external clients, however.

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQprint(fout := input_fout; res := input_res; po := input_po)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-print.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L55) · [libpq-fe.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L662) · [libpq-fe.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L664)


<a id="method-capi_de477fb6bc7fe76f"></a>
## `PQprintTuples`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `fout` | `FILE *` | Parameter of the source C declaration. |
| `PrintAttNames` | `int` | Parameter of the source C declaration. |
| `TerseOutput` | `int` | Parameter of the source C declaration. |
| `colWidth` | `int` | Parameter of the source C declaration. |

```c
extern void PQprintTuples ( const PGresult * res , FILE * fout , int PrintAttNames , int TerseOutput , int colWidth )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQprintTuples(res := input_res; fout := input_fout; PrintAttNames := input_PrintAttNames; TerseOutput := input_TerseOutput; colWidth := input_colWidth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L678)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1536917162c64970"></a>
## `PQprotocolVersion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQprotocolVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQprotocolVersion(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L411)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc07b41fde6a582f"></a>
## `PQputCopyData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `nbytes` | `int` | Parameter of the source C declaration. |

```c
extern int PQputCopyData ( PGconn * conn , const char * buffer , int nbytes )
```

Routines for copy in/out

PQputCopyData - send some data to the backend during COPY IN or COPY BOTH

Returns 1 if successful, 0 if data could not be sent (only possible
in nonblock mode), or -1 if an error occurs.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQputCopyData(conn := input_conn; buffer := input_buffer; nbytes := input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2705) · [libpq-fe.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L546) · [libpq-fe.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L547)


<a id="method-capi_d8bd8e97a94ab97e"></a>
## `PQputCopyEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `errormsg` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQputCopyEnd ( PGconn * conn , const char * errormsg )
```

PQputCopyEnd - send EOF indication to the backend during COPY IN

After calling this, use PQgetResult() to check command completion status.

Returns 1 if successful, or -1 if an error occurs.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQputCopyEnd(conn := input_conn; errormsg := input_errormsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2758) · [libpq-fe.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L548)


<a id="method-capi_8c4e46202d2e9589"></a>
## `PQputline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `string` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQputline ( PGconn * conn , const char * string )
```

PQputline -- sends a string to the backend during COPY IN. Returns 0 if OK, EOF if not.

This is deprecated primarily because the return convention doesn't allow
caller to tell the difference between a hard error and a nonblock-mode
send failure.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQputline(conn := input_conn; string := input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2926) · [libpq-fe.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L553)


<a id="method-capi_bb0dc4c26c535b9a"></a>
## `PQputnbytes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `nbytes` | `int` | Parameter of the source C declaration. |

```c
extern int PQputnbytes ( PGconn * conn , const char * buffer , int nbytes )
```

PQputnbytes -- like PQputline, but buffer need not be null-terminated. Returns 0 if OK, EOF if not.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQputnbytes(conn := input_conn; buffer := input_buffer; nbytes := input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2940) · [libpq-fe.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L555)


<a id="method-capi_a6ab7031e747b0a8"></a>
## `PQregisterEventProc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `proc` | `PGEventProc` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `passThrough` | `void *` | Parameter of the source C declaration. |

```c
extern int PQregisterEventProc ( PGconn * conn , PGEventProc proc , const char * name , void * passThrough )
```

Registers an event proc with the given PGconn.

Registers an event proc with the given PGconn.

The same proc can't be registered more than once in a PGconn.  This
restriction is required because we use the proc address to identify
the event for purposes such as PQinstanceData().

The name argument is used within error messages to aid in debugging.
A name must be supplied, but it needn't be unique.  The string is
copied, so the passed value needn't be long-lived.

The passThrough argument is an application specific pointer and can be set
to NULL if not required.  It is passed through to the event proc whenever
the event proc is called, and is not otherwise touched by libpq.

The function returns a non-zero if successful.  If the function fails,
zero is returned.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQregisterEventProc(conn := input_conn; proc := input_proc; name := input_name; passThrough := input_passThrough)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-events.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L21) · [libpq-events.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L71) · [libpq-events.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L72)


<a id="method-capi_972d55051d9c385c"></a>
## `PQregisterThreadLock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `newhandler` | `pgthreadlock_t` | Parameter of the source C declaration. |

```c
extern pgthreadlock_t PQregisterThreadLock ( pgthreadlock_t newhandler )
```

**Native result:** `pgthreadlock_t`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQregisterThreadLock(newhandler := input_newhandler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24f9f58d02f19d73"></a>
## `PQrequestCancel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQrequestCancel ( PGconn * conn )
```

deprecated version of PQcancel; not thread-safe

PQrequestCancel: old, not thread-safe function for requesting query cancel

Returns true if able to send the cancel request, false if not.

On failure, the error message is saved in conn->errorMessage; this means
that this can't be used when there might be other active operations on
the connection object.

NOTE: error messages will be cut off at the current size of the
error message buffer, since we dare not try to expand conn->errorMessage!

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQrequestCancel(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-cancel.c:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L739) · [libpq-fe.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L395) · [libpq-fe.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L396)


<a id="method-capi_531a7731b7f2a7e5"></a>
## `PQresStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `status` | `ExecStatusType` | Parameter of the source C declaration. |

```c
extern char * PQresStatus ( ExecStatusType status )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresStatus(status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L583)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a5e68a16c1c201c"></a>
## `PQreset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern void PQreset ( PGconn * conn )
```

Synchronous (blocking)

PQreset: resets the connection to the backend by closing the
existing connection and creating a new one.

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQreset(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:5316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5316) · [libpq-fe.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L365) · [libpq-fe.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L366)


<a id="method-capi_c1e3bbf5e177a551"></a>
## `PQresetPoll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern PostgresPollingStatusType PQresetPoll ( PGconn * conn )
```

PQresetPoll: resets the connection to the backend closes the existing connection and makes a new one

**Native result:** `PostgresPollingStatusType`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresetPoll(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:5367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5367) · [libpq-fe.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L363)


<a id="method-capi_fb6b9afa7f627f9e"></a>
## `PQresetStart`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQresetStart ( PGconn * conn )
```

Asynchronous (non-blocking)

PQresetStart:
resets the connection to the backend
closes the existing connection and makes a new one
Returns 1 on success, 0 on failure.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresetStart(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:5347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5347) · [libpq-fe.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L361) · [libpq-fe.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L362)


<a id="method-capi_6599626b902f959a"></a>
## `PQresultAlloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `PGresult *` | Parameter of the source C declaration. |
| `nBytes` | `size_t` | Parameter of the source C declaration. |

```c
extern void * PQresultAlloc ( PGresult * res , size_t nBytes )
```

pqResultAlloc - exported routine to allocate local storage in a PGresult.

We force all such allocations to be maxaligned, since we don't know
whether the value might be binary.

**Native result:** `void *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresultAlloc(res := input_res; nBytes := input_nBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L537) · [libpq-fe.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L639)


<a id="method-capi_086dd6fd63d07323"></a>
## `PQresultErrorField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `fieldcode` | `int` | Parameter of the source C declaration. |

```c
extern char * PQresultErrorField ( const PGresult * res , int fieldcode )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresultErrorField(res := input_res; fieldcode := input_fieldcode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L588)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d426753168b4a60d"></a>
## `PQresultErrorMessage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern char * PQresultErrorMessage ( const PGresult * res )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresultErrorMessage(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L584)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f33a274741a4c5ab"></a>
## `PQresultInstanceData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `const PGresult *` | Parameter of the source C declaration. |
| `proc` | `PGEventProc` | Parameter of the source C declaration. |

```c
extern void * PQresultInstanceData ( const PGresult * result , PGEventProc proc )
```

Gets the PGresult instance data for the provided proc.

Obtain the "instance data", if any, for the event.

**Native result:** `void *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresultInstanceData(result := input_result; proc := input_proc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-events.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L161) · [libpq-events.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L84) · [libpq-events.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L85)


<a id="method-capi_0c74532658c20014"></a>
## `PQresultMemorySize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern size_t PQresultMemorySize ( const PGresult * res )
```

PQresultMemorySize - Returns total space allocated for the PGresult.

**Native result:** `size_t`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresultMemorySize(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L664) · [libpq-fe.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L640)


<a id="method-capi_25ba80f8b21d591c"></a>
## `PQresultSetInstanceData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `PGresult *` | Parameter of the source C declaration. |
| `proc` | `PGEventProc` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |

```c
extern int PQresultSetInstanceData ( PGresult * result , PGEventProc proc , void * data )
```

Sets the PGresult instance data for the provided proc to data.

Set some "instance data" for an event within a PGresult.
Returns nonzero on success, zero on failure.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresultSetInstanceData(result := input_result; proc := input_proc; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-events.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L137) · [libpq-events.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L81) · [libpq-events.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L82)


<a id="method-capi_7caee68362a66b3e"></a>
## `PQresultStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |

```c
extern ExecStatusType PQresultStatus ( const PGresult * res )
```

Accessor functions for PGresult objects

====== accessor funcs for PGresult ========

**Native result:** `ExecStatusType`.

**Upstream usage excerpt:**

```c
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

/*
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresultStatus(res := input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3439) · [libpq-fe.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L581) · [libpq-fe.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L582) · [testlibpq.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L53)


<a id="method-capi_db30008ed106c43f"></a>
## `PQresultVerboseErrorMessage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `const PGresult *` | Parameter of the source C declaration. |
| `verbosity` | `PGVerbosity` | Parameter of the source C declaration. |
| `show_context` | `PGContextVisibility` | Parameter of the source C declaration. |

```c
extern char * PQresultVerboseErrorMessage ( const PGresult * res , PGVerbosity verbosity , PGContextVisibility show_context )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQresultVerboseErrorMessage(res := input_res; verbosity := input_verbosity; show_context := input_show_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L585)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1574e6bb85dda079"></a>
## `PQsendClosePortal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `portal` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQsendClosePortal ( PGconn * conn , const char * portal )
```

PQsendClosePortal Submit a Close Portal command, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendClosePortal(conn := input_conn; portal := input_portal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2578) · [libpq-fe.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L620)


<a id="method-capi_18d98ab5b962c8d6"></a>
## `PQsendClosePrepared`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `stmt` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQsendClosePrepared ( PGconn * conn , const char * stmt )
```

PQsendClosePrepared Submit a Close Statement command, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendClosePrepared(conn := input_conn; stmt := input_stmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2565) · [libpq-fe.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L619)


<a id="method-capi_5769a7bbf6a50c23"></a>
## `PQsendDescribePortal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `portal` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQsendDescribePortal ( PGconn * conn , const char * portal )
```

PQsendDescribePortal Submit a Describe Portal command, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendDescribePortal(conn := input_conn; portal := input_portal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2513) · [libpq-fe.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L614)


<a id="method-capi_45aaef07403f834e"></a>
## `PQsendDescribePrepared`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `stmt` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQsendDescribePrepared ( PGconn * conn , const char * stmt )
```

PQsendDescribePrepared Submit a Describe Statement command, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendDescribePrepared(conn := input_conn; stmt := input_stmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:2500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2500) · [libpq-fe.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L613)


<a id="method-capi_dc3d7031404d37d9"></a>
## `PQsendFlushRequest`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQsendFlushRequest ( PGconn * conn )
```

PQsendFlushRequest Send request for server to flush its buffer. Useful in pipeline mode when a sync point is not desired.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendFlushRequest(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3396) · [libpq-fe.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L540)


<a id="method-capi_500ec2cf085a9f76"></a>
## `PQsendPipelineSync`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQsendPipelineSync ( PGconn * conn )
```

PQsendPipelineSync Send a Sync message as part of a pipeline, without flushing to server

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendPipelineSync(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3308) · [libpq-fe.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L541)


<a id="method-capi_f7b62e287666405b"></a>
## `PQsendPrepare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `stmtName` | `const char *` | Parameter of the source C declaration. |
| `query` | `const char *` | Parameter of the source C declaration. |
| `nParams` | `int` | Parameter of the source C declaration. |
| `paramTypes` | `const Oid *` | Parameter of the source C declaration. |

```c
extern int PQsendPrepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

PQsendPrepare Submit a Parse message, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendPrepare(conn := input_conn; stmtName := input_stmtName; query := input_query; nParams := input_nParams; paramTypes := input_paramTypes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1545) · [libpq-fe.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L518)


<a id="method-capi_21d3c3e6b8fb80da"></a>
## `PQsendQuery`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `query` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQsendQuery ( PGconn * conn , const char * query )
```

Interface for multiple-result or asynchronous queries

PQsendQuery
Submit a query, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

PQsendQueryContinue is a non-exported version that behaves identically
except that it doesn't reset conn->errorMessage.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendQuery(conn := input_conn; query := input_query)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1422) · [libpq-fe.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L506) · [libpq-fe.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L509)


<a id="method-capi_f666e02076d960fb"></a>
## `PQsendQueryParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `command` | `const char *` | Parameter of the source C declaration. |
| `nParams` | `int` | Parameter of the source C declaration. |
| `paramTypes` | `const Oid *` | Parameter of the source C declaration. |
| `paramValues` | `const char * const *` | Parameter of the source C declaration. |
| `paramLengths` | `const int *` | Parameter of the source C declaration. |
| `paramFormats` | `const int *` | Parameter of the source C declaration. |
| `resultFormat` | `int` | Parameter of the source C declaration. |

```c
extern int PQsendQueryParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQsendQueryParams Like PQsendQuery, but use extended query protocol so we can pass parameters

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendQueryParams(conn := input_conn; command := input_command; nParams := input_nParams; paramTypes := input_paramTypes; paramValues := input_paramValues; paramLengths := input_paramLengths; paramFormats := input_paramFormats; resultFormat := input_resultFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:1504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1504) · [libpq-fe.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L510)


<a id="method-capi_58f09a7b71f4a2ea"></a>
## `PQsendQueryPrepared`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `stmtName` | `const char *` | Parameter of the source C declaration. |
| `nParams` | `int` | Parameter of the source C declaration. |
| `paramValues` | `const char * const *` | Parameter of the source C declaration. |
| `paramLengths` | `const int *` | Parameter of the source C declaration. |
| `paramFormats` | `const int *` | Parameter of the source C declaration. |
| `resultFormat` | `int` | Parameter of the source C declaration. |

```c
extern int PQsendQueryPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQsendQueryPrepared Like PQsendQuery, but execute a previously prepared statement, using extended query protocol so we can pass parameters

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsendQueryPrepared(conn := input_conn; stmtName := input_stmtName; nParams := input_nParams; paramValues := input_paramValues; paramLengths := input_paramLengths; paramFormats := input_paramFormats; resultFormat := input_resultFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1644) · [libpq-fe.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L521)


<a id="method-capi_49d20a699dab8821"></a>
## `PQserverVersion`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQserverVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQserverVersion(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L413)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4862c38c91fee26c"></a>
## `PQsetAuthDataHook`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hook` | `PQauthDataHook_type` | Parameter of the source C declaration. |

```c
extern void PQsetAuthDataHook ( PQauthDataHook_type hook )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetAuthDataHook(hook := input_hook)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L815)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27d2dc7177d1c7fd"></a>
## `PQsetChunkedRowsMode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `chunkSize` | `int` | Parameter of the source C declaration. |

```c
extern int PQsetChunkedRowsMode ( PGconn * conn , int chunkSize )
```

Select chunked results processing mode

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetChunkedRowsMode(conn := input_conn; chunkSize := input_chunkSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1978) · [libpq-fe.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L529)


<a id="method-capi_c0ec5f7560a1f09c"></a>
## `PQsetClientEncoding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `encoding` | `const char *` | Parameter of the source C declaration. |

```c
extern int PQsetClientEncoding ( PGconn * conn , const char * encoding )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetClientEncoding(conn := input_conn; encoding := input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L422)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6ef48a0451aaa70"></a>
## `PQsetErrorContextVisibility`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `show_context` | `PGContextVisibility` | Parameter of the source C declaration. |

```c
extern PGContextVisibility PQsetErrorContextVisibility ( PGconn * conn , PGContextVisibility show_context )
```

Set CONTEXT visibility for PQerrorMessage and PQresultErrorMessage

**Native result:** `PGContextVisibility`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetErrorContextVisibility(conn := input_conn; show_context := input_show_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L449) · [libpq-fe.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L450)


<a id="method-capi_07be57f94f2e4840"></a>
## `PQsetErrorVerbosity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `verbosity` | `PGVerbosity` | Parameter of the source C declaration. |

```c
extern PGVerbosity PQsetErrorVerbosity ( PGconn * conn , PGVerbosity verbosity )
```

Set verbosity for PQerrorMessage and PQresultErrorMessage

**Native result:** `PGVerbosity`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetErrorVerbosity(conn := input_conn; verbosity := input_verbosity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L446) · [libpq-fe.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L447)


<a id="method-capi_dae8f0e0d686e8d4"></a>
## `PQsetInstanceData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `proc` | `PGEventProc` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |

```c
extern int PQsetInstanceData ( PGconn * conn , PGEventProc proc , void * data )
```

Sets the PGconn instance data for the provided proc to data.

Set some "instance data" for an event within a PGconn.
Returns nonzero on success, zero on failure.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetInstanceData(conn := input_conn; proc := input_proc; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-events.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L93) · [libpq-events.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L75) · [libpq-events.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L76)


<a id="method-capi_9d0efff01db42379"></a>
## `PQsetNoticeProcessor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `proc` | `PQnoticeProcessor` | Parameter of the source C declaration. |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
extern PQnoticeProcessor PQsetNoticeProcessor ( PGconn * conn , PQnoticeProcessor proc , void * arg )
```

**Native result:** `PQnoticeProcessor`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetNoticeProcessor(conn := input_conn; proc := input_proc; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L457)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7052b33d44523309"></a>
## `PQsetNoticeReceiver`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `proc` | `PQnoticeReceiver` | Parameter of the source C declaration. |
| `arg` | `void *` | Parameter of the source C declaration. |

```c
extern PQnoticeReceiver PQsetNoticeReceiver ( PGconn * conn , PQnoticeReceiver proc , void * arg )
```

Override default notice handling routines

**Native result:** `PQnoticeReceiver`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetNoticeReceiver(conn := input_conn; proc := input_proc; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L453) · [libpq-fe.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L454)


<a id="method-capi_7d50885762e6316c"></a>
## `PQsetResultAttrs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `PGresult *` | Parameter of the source C declaration. |
| `numAttributes` | `int` | Parameter of the source C declaration. |
| `attDescs` | `PGresAttDesc *` | Parameter of the source C declaration. |

```c
extern int PQsetResultAttrs ( PGresult * res , int numAttributes , PGresAttDesc * attDescs )
```

PQsetResultAttrs

Set the attributes for a given result.  This function fails if there are
already attributes contained in the provided result.  The call is
ignored if numAttributes is zero or attDescs is NULL.  If the
function fails, it returns zero.  If the function succeeds, it
returns a non-zero value.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetResultAttrs(res := input_res; numAttributes := input_numAttributes; attDescs := input_attDescs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L240) · [libpq-fe.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L638)


<a id="method-capi_841abab3e29dbefb"></a>
## `PQsetSSLKeyPassHook_OpenSSL`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hook` | `PQsslKeyPassHook_OpenSSL_type` | Parameter of the source C declaration. |

```c
extern void PQsetSSLKeyPassHook_OpenSSL ( PQsslKeyPassHook_OpenSSL_type hook )
```

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetSSLKeyPassHook_OpenSSL(hook := input_hook)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L830)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08731f9fe29d51bf"></a>
## `PQsetSingleRowMode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQsetSingleRowMode ( PGconn * conn )
```

Select row-by-row processing mode

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetSingleRowMode(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1961) · [libpq-fe.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L528)


<a id="method-capi_1c5cd23286110e49"></a>
## `PQsetTraceFlags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
extern void PQsetTraceFlags ( PGconn * conn , int flags )
```

redact portions of some messages, for testing frameworks

Set flags for current tracing session

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetTraceFlags(conn := input_conn; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-trace.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L62) · [libpq-fe.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L479) · [libpq-fe.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L481)


<a id="method-capi_07cb86e3c1e643f5"></a>
## `PQsetdbLogin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pghost` | `const char *` | Parameter of the source C declaration. |
| `pgport` | `const char *` | Parameter of the source C declaration. |
| `pgoptions` | `const char *` | Parameter of the source C declaration. |
| `pgtty` | `const char *` | Parameter of the source C declaration. |
| `dbName` | `const char *` | Parameter of the source C declaration. |
| `login` | `const char *` | Parameter of the source C declaration. |
| `pwd` | `const char *` | Parameter of the source C declaration. |

```c
extern PGconn * PQsetdbLogin ( const char * pghost , const char * pgport , const char * pgoptions , const char * pgtty , const char * dbName , const char * login , const char * pwd )
```

---------------- PQsetdbLogin

establishes a connection to a postgres backend through the postmaster
at the specified host and port.

returns a PGconn* which is needed for all subsequent libpq calls

if the status field of the connection returned is CONNECTION_BAD,
then only the errorMessage is likely to be useful.
----------------

**Native result:** `PGconn *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetdbLogin(pghost := input_pghost; pgport := input_pgport; pgoptions := input_pgoptions; pgtty := input_pgtty; dbName := input_dbName; login := input_login; pwd := input_pwd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2218) · [libpq-fe.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L334)


<a id="method-capi_e2ff0b29dce9a641"></a>
## `PQsetnonblocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `arg` | `int` | Parameter of the source C declaration. |

```c
extern int PQsetnonblocking ( PGconn * conn , int arg )
```

Set blocking/nonblocking connection to the backend

PQsetnonblocking:
sets the PGconn's database connection non-blocking if the arg is true
or makes it blocking if the arg is false, this will not protect
you from PQexec(), you'll only be safe when using the non-blocking API.
Needs to be called only on a connected database connection.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetnonblocking(conn := input_conn; arg := input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:3968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3968) · [libpq-fe.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L558) · [libpq-fe.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L559)


<a id="method-capi_a60a9700a3175403"></a>
## `PQsetvalue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `PGresult *` | Parameter of the source C declaration. |
| `tup_num` | `int` | Parameter of the source C declaration. |
| `field_num` | `int` | Parameter of the source C declaration. |
| `value` | `char *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |

```c
extern int PQsetvalue ( PGresult * res , int tup_num , int field_num , char * value , int len )
```

Sets the value for a tuple field. The tup_num must be less than or equal to PQntuples(res). If it is equal, a new tuple is created and added to the result. Returns a non-zero value for success and zero for failure. (On failure, we report the specific problem via pqInternalNotice.)

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsetvalue(res := input_res; tup_num := input_tup_num; field_num := input_field_num; value := input_value; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L445) · [libpq-fe.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L641)


<a id="method-capi_0973d5d1bdfcd4a4"></a>
## `PQsocket`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern int PQsocket ( const PGconn * conn )
```

In Windows, socket values are unsigned, and an invalid socket value (INVALID_SOCKET) is ~0, which equals -1 in comparisons (with no compiler warning). Ideally we would return an unsigned value for PQsocket() on Windows, but that would cause the function's return value to differ from Unix, so we just return -1 for invalid sockets. http://msdn.microsoft.com/en-us/library/windows/desktop/cc507522%28v=vs.85%29.aspx http://stackoverflow.com/questions/10817252/why-is-invalid-socket-defined-as-0-in-winsock2-h-c

**Native result:** `int`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и четыре NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsocket(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:7660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7660) · [libpq-fe.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L415) · [testlibpq2.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L117)


<a id="method-capi_7c0046fbe1bb1c37"></a>
## `PQsocketPoll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `forRead` | `int` | Parameter of the source C declaration. |
| `forWrite` | `int` | Parameter of the source C declaration. |
| `end_time` | `pg_usec_time_t` | Parameter of the source C declaration. |

```c
extern int PQsocketPoll ( int sock , int forRead , int forWrite , pg_usec_time_t end_time )
```

Poll a socket for reading and/or writing with an optional timeout

Check a file descriptor for read and/or write data, possibly waiting.
If neither forRead nor forWrite are set, immediately return a timeout
condition (without waiting).  Return >0 if condition is met, 0
if a timeout occurred, -1 if an error or interrupt occurred.

The timeout is specified by end_time, which is the int64 number of
microseconds since the Unix epoch (that is, time_t times 1 million).
Timeout is infinite if end_time is -1.  Timeout is immediate (no blocking)
if end_time is 0 (or indeed, any time before now).

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsocketPoll(sock := input_sock; forRead := input_forRead; forWrite := input_forWrite; end_time := input_end_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-misc.c:1273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1273) · [libpq-fe.h:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L711) · [libpq-fe.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L712)


<a id="method-capi_e13bce1f165db1d9"></a>
## `PQsslAttribute`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `attribute_name` | `const char *` | Parameter of the source C declaration. |

```c
extern const char * PQsslAttribute ( PGconn * conn , const char * attribute_name )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsslAttribute(conn := input_conn; attribute_name := input_attribute_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L427)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_168a90da81afb603"></a>
## `PQsslAttributeNames`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern const char * const * PQsslAttributeNames ( PGconn * conn )
```

**Native result:** `const char * const *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsslAttributeNames(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L428)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6437f8275ec19391"></a>
## `PQsslInUse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern int PQsslInUse ( PGconn * conn )
```

SSL information functions

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsslInUse(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L424) · [libpq-fe.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L425)


<a id="method-capi_ebbc602c948bdeef"></a>
## `PQsslStruct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `struct_name` | `const char *` | Parameter of the source C declaration. |

```c
extern void * PQsslStruct ( PGconn * conn , const char * struct_name )
```

**Native result:** `void *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQsslStruct(conn := input_conn; struct_name := input_struct_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L426)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9b2050117e282cc1"></a>
## `PQstatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern ConnStatusType PQstatus ( const PGconn * conn )
```

**Native result:** `ConnStatusType`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp). Execution: NOT_RUN. Source prerequisites: PostgreSQL и conninfo в argv либо PG* environment; по умолчанию dbname=postgres.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQstatus(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L407) · [testlibpq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c441e6a6aa680d9"></a>
## `PQtrace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `debug_port` | `FILE *` | Parameter of the source C declaration. |

```c
extern void PQtrace ( PGconn * conn , FILE * debug_port )
```

=== in fe-trace.c ===

Enable tracing

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQtrace(conn := input_conn; debug_port := input_debug_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-trace.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L33) · [libpq-fe.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L472) · [libpq-fe.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L473)


<a id="method-capi_aaca8b2eac1f832c"></a>
## `PQtransactionStatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern PGTransactionStatusType PQtransactionStatus ( const PGconn * conn )
```

**Native result:** `PGTransactionStatusType`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQtransactionStatus(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L408)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_accd3a7c7c3ee010"></a>
## `PQtty`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQtty ( const PGconn * conn )
```

No longer does anything, but the function remains for API backwards compatibility.

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQtty(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-connect.c:7560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7560) · [libpq-fe.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L405)


<a id="method-capi_6336daac7f012c89"></a>
## `PQunescapeBytea`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `strtext` | `const unsigned char *` | Parameter of the source C declaration. |
| `retbuflen` | `size_t *` | Parameter of the source C declaration. |

```c
extern unsigned char * PQunescapeBytea ( const unsigned char * strtext , size_t * retbuflen )
```

PQunescapeBytea - converts the null terminated string representation of a bytea, strtext, into binary, filling a buffer. It returns a pointer to the buffer (or NULL on error), and the size of the buffer in retbuflen. The pointer may subsequently be used as an argument to the function PQfreemem.

The following transformations are made:
\\	 == ASCII 92 == \
== a byte whose value = ooo (ooo is an octal number)
== x (x is any character not matched by the above transformations)

**Native result:** `unsigned char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQunescapeBytea(strtext := input_strtext; retbuflen := input_retbuflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-exec.c:4618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4618) · [libpq-fe.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L652)


<a id="method-capi_b020f1a8a3c32deb"></a>
## `PQuntrace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |

```c
extern void PQuntrace ( PGconn * conn )
```

Disable tracing

**Native result:** `void`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQuntrace(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-trace.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L47) · [libpq-fe.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L474)


<a id="method-capi_d1d4ae74e15e059b"></a>
## `PQuser`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `const PGconn *` | Parameter of the source C declaration. |

```c
extern char * PQuser ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\PQuser(conn := input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L400)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b73d4797df732f6b"></a>
## `lo_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |

```c
extern int lo_close ( PGconn * conn , int fd )
```

lo_close closes an existing large object

returns 0 upon success
returns -1 upon failure.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_close(conn := input_conn; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L88) · [libpq-fe.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L690)


<a id="method-capi_5d119dfa6bd9dafe"></a>
## `lo_creat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
extern Oid lo_creat ( PGconn * conn , int mode )
```

lo_creat create a new large object the mode is ignored (once upon a time it had a use)

returns the oid of the large object created or
InvalidOid upon failure

**Native result:** `Oid`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_creat(conn := input_conn; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L429) · [libpq-fe.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L695)


<a id="method-capi_be672b335b628e40"></a>
## `lo_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `lobjId` | `Oid` | Parameter of the source C declaration. |

```c
extern Oid lo_create ( PGconn * conn , Oid lobjId )
```

lo_create create a new large object if lobjId isn't InvalidOid, it specifies the OID to (attempt to) create

returns the oid of the large object created or
InvalidOid upon failure

**Native result:** `Oid`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_create(conn := input_conn; lobjId := input_lobjId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L465) · [libpq-fe.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L696)


<a id="method-capi_f215e8ad605065c6"></a>
## `lo_export`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `lobjId` | `Oid` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |

```c
extern int lo_export ( PGconn * conn , Oid lobjId , const char * filename )
```

lo_export - exports an (inversion) large object. returns -1 upon failure, 1 if OK

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_export(conn := input_conn; lobjId := input_lobjId; filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L742) · [libpq-fe.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L704)


<a id="method-capi_1caf7baff5337260"></a>
## `lo_import`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |

```c
extern Oid lo_import ( PGconn * conn , const char * filename )
```

lo_import - imports a file as an (inversion) large object.

returns the oid of that object upon success,
returns InvalidOid upon failure

**Native result:** `Oid`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_import(conn := input_conn; filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L617) · [libpq-fe.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L702)


<a id="method-capi_6890e9f26bc40f9e"></a>
## `lo_import_with_oid`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `lobjId` | `Oid` | Parameter of the source C declaration. |

```c
extern Oid lo_import_with_oid ( PGconn * conn , const char * filename , Oid lobjId )
```

lo_import_with_oid - imports a file as an (inversion) large object. large object id can be specified.

returns the oid of that object upon success,
returns InvalidOid upon failure

**Native result:** `Oid`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_import_with_oid(conn := input_conn; filename := input_filename; lobjId := input_lobjId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L631) · [libpq-fe.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L703)


<a id="method-capi_be303b7b603bdd67"></a>
## `lo_lseek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `offset` | `int` | Parameter of the source C declaration. |
| `whence` | `int` | Parameter of the source C declaration. |

```c
extern int lo_lseek ( PGconn * conn , int fd , int offset , int whence )
```

lo_lseek change the current read or write location on a large object

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_lseek(conn := input_conn; fd := input_fd; offset := input_offset; whence := input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L339) · [libpq-fe.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L693)


<a id="method-capi_cf15bec7a2e71bb0"></a>
## `lo_lseek64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `offset` | `int64_t` | Parameter of the source C declaration. |
| `whence` | `int` | Parameter of the source C declaration. |

```c
extern int64_t lo_lseek64 ( PGconn * conn , int fd , int64_t offset , int whence )
```

lo_lseek64 change the current read or write location on a large object

**Native result:** `int64_t`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_lseek64(conn := input_conn; fd := input_fd; offset := input_offset; whence := input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L380) · [libpq-fe.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L694)


<a id="method-capi_e564f94d327dea04"></a>
## `lo_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `lobjId` | `Oid` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
extern int lo_open ( PGconn * conn , Oid lobjId , int mode )
```

Large-object access routines

lo_open
opens an existing large object

returns the file descriptor for use in later lo_* calls
return -1 upon failure.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_open(conn := input_conn; lobjId := input_lobjId; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L49) · [libpq-fe.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L688) · [libpq-fe.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L689)


<a id="method-capi_20788dcc76eaf198"></a>
## `lo_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `buf` | `char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
extern int lo_read ( PGconn * conn , int fd , char * buf , size_t len )
```

lo_read read len bytes of the large object into buf

returns the number of bytes read, or -1 on failure.
the CALLER must have allocated enough space to hold the result returned

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_read(conn := input_conn; fd := input_fd; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L236) · [libpq-fe.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L691)


<a id="method-capi_41757a893ccf2860"></a>
## `lo_tell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |

```c
extern int lo_tell ( PGconn * conn , int fd )
```

lo_tell returns the current seek location of the large object

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_tell(conn := input_conn; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L510) · [libpq-fe.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L697)


<a id="method-capi_94e9269a9d49e41e"></a>
## `lo_tell64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |

```c
extern int64_t lo_tell64 ( PGconn * conn , int fd )
```

lo_tell64 returns the current seek location of the large object

**Native result:** `int64_t`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_tell64(conn := input_conn; fd := input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L543) · [libpq-fe.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L698)


<a id="method-capi_b63d35d389fbf0a3"></a>
## `lo_truncate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
extern int lo_truncate ( PGconn * conn , int fd , size_t len )
```

lo_truncate truncates an existing large object to the given size

returns 0 upon success
returns -1 upon failure

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_truncate(conn := input_conn; fd := input_fd; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L123) · [libpq-fe.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L699)


<a id="method-capi_4e08eab15b69b572"></a>
## `lo_truncate64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `len` | `int64_t` | Parameter of the source C declaration. |

```c
extern int lo_truncate64 ( PGconn * conn , int fd , int64_t len )
```

lo_truncate64 truncates an existing large object to the given size

returns 0 upon success
returns -1 upon failure

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_truncate64(conn := input_conn; fd := input_fd; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L187) · [libpq-fe.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L700)


<a id="method-capi_a2ba3fefd354c8f1"></a>
## `lo_unlink`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `lobjId` | `Oid` | Parameter of the source C declaration. |

```c
extern int lo_unlink ( PGconn * conn , Oid lobjId )
```

lo_unlink delete a file

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_unlink(conn := input_conn; lobjId := input_lobjId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L583) · [libpq-fe.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L701)


<a id="method-capi_5ee0d41b18ff9158"></a>
## `lo_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conn` | `PGconn *` | Parameter of the source C declaration. |
| `fd` | `int` | Parameter of the source C declaration. |
| `buf` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
extern int lo_write ( PGconn * conn , int fd , const char * buf , size_t len )
```

lo_write write len bytes of buf into the large object fd

returns the number of bytes written, or -1 on failure.

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\lo_write(conn := input_conn; fd := input_fd; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fe-lobj.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L288) · [libpq-fe.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L692)


<a id="method-capi_b00b64568a124534"></a>
## `pg_char_to_encoding`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `name` | `const char *` | Parameter of the source C declaration. |

```c
extern int pg_char_to_encoding ( const char * name )
```

=== in encnames.c ===

Search encoding by encoding name

Returns encoding ID, or -1 if not recognized

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\pg_char_to_encoding(name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [encnames.c:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/common/encnames.c#L546) · [libpq-fe.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L819) · [libpq-fe.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L821)


<a id="method-capi_8efc0e1eb3dfa629"></a>
## `pg_encoding_to_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `encoding` | `int` | Parameter of the source C declaration. |

```c
extern const char * pg_encoding_to_char ( int encoding )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\pg_encoding_to_char(encoding := input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L822)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3db551cead9666fa"></a>
## `pg_valid_server_encoding_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `encoding` | `int` | Parameter of the source C declaration. |

```c
extern int pg_valid_server_encoding_id ( int encoding )
```

**Native result:** `int`.

**Call shape:**

```lm2
db\sql\postgresql_libpq\pg_valid_server_encoding_id(encoding := input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libpq-fe.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L823)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
