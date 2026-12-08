# postgresql:postgresql-libpq — method reference

Pinned source version: `18.7`. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_5107febc49b524a0"></a>
## `PQbackendPID`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQbackendPID ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQbackendPID`](../db.lm2#L24189):**

```lm2
db\sql\postgresql_libpq\PQbackendPID(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7680)

Source: [libpq-fe.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L416)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQbackendPID](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f8a2286951973cb0"></a>
## `PQbinaryTuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `int`.

```c
extern int PQbinaryTuples ( const PGresult * res )
```

**Native result:** `int`.

**Call shape [`PQbinaryTuples`](../db.lm2#L24319):**

```lm2
db\sql\postgresql_libpq\PQbinaryTuples(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3528)

Source: [libpq-fe.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L591)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQbinaryTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa9c4e69f0a819e8"></a>
## `PQcancel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancel` | `@PGcancel` | PostgreSQL request-cancellation handle. † |
| `errbuf` | `@char` | Destination for the error message if sending the query cancellation fails. † |
| `errbufsize` | `int` | Length or extent of the data referenced by `errbuf`. † |

**LMX result type:** `int`.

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

**Call shape [`PQcancel`](../db.lm2#L22533):**

```lm2
db\sql\postgresql_libpq\PQcancel(input_cancel input_errbuf input_errbufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-548)

Source: [fe-cancel.c:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L527) · [libpq-fe.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L392) · [libpq-fe.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L393)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_70eae5f8c63379e6"></a>
## `PQcancelBlocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `int`.

```c
extern int PQcancelBlocking ( PGcancelConn * cancelConn )
```

issue a blocking cancel request

PQcancelBlocking

Send a cancellation request in a blocking fashion.
Returns 1 if successful 0 if not.

**Native result:** `int`.

**Call shape [`PQcancelBlocking`](../db.lm2#L23858):**

```lm2
db\sql\postgresql_libpq\PQcancelBlocking(input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-190)

Source: [fe-cancel.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L183) · [libpq-fe.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L374) · [libpq-fe.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L375)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelBlocking](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9f97df9e67db915e"></a>
## `PQcancelCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PGcancelConn`.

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

**Call shape [`PQcancelCreate`](../db.lm2#L24033):**

```lm2
db\sql\postgresql_libpq\PQcancelCreate(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-68)

Source: [fe-cancel.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L58) · [libpq-fe.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L368) · [libpq-fe.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L369)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelCreate](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c6fb27c4eff24317"></a>
## `PQcancelErrorMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@const_PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `@char`.

```c
extern char * PQcancelErrorMessage ( const PGcancelConn * cancelConn )
```

PQcancelErrorMessage

Returns the error message most recently generated by an operation on the
cancel connection.

**Native result:** `char *`.

**Call shape [`PQcancelErrorMessage`](../db.lm2#L24152):**

```lm2
db\sql\postgresql_libpq\PQcancelErrorMessage(input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-325)

Source: [fe-cancel.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L318) · [libpq-fe.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L381)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelErrorMessage](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3e0829bd7543e63f"></a>
## `PQcancelFinish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

```c
extern void PQcancelFinish ( PGcancelConn * cancelConn )
```

PQcancelFinish

Closes and frees the cancel connection.

**Native result:** `void`.

**Call shape [`PQcancelFinish`](../db.lm2#L23873):**

```lm2
db\sql\postgresql_libpq\PQcancelFinish(input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-353)

Source: [fe-cancel.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L347) · [libpq-fe.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L383)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelFinish](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8994332913ba2743"></a>
## `PQcancelPoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQcancelPoll ( PGcancelConn * cancelConn )
```

poll a non-blocking cancel request

PQcancelPoll

Poll a cancel connection. For usage details see PQconnectPoll.

**Native result:** `PostgresPollingStatusType`.

**Call shape [`PQcancelPoll`](../db.lm2#L23848):**

```lm2
db\sql\postgresql_libpq\PQcancelPoll(input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-226)

Source: [fe-cancel.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L220) · [libpq-fe.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L377) · [libpq-fe.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L378)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelPoll](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_607ebb38b6676160"></a>
## `PQcancelReset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

```c
extern void PQcancelReset ( PGcancelConn * cancelConn )
```

PQcancelReset

Resets the cancel connection, so it can be reused to send a new cancel
request.

**Native result:** `void`.

**Call shape [`PQcancelReset`](../db.lm2#L23879):**

```lm2
db\sql\postgresql_libpq\PQcancelReset(input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-337)

Source: [fe-cancel.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L330) · [libpq-fe.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L382)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelReset](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4968037a8dbc9cbd"></a>
## `PQcancelSocket`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@const_PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `int`.

```c
extern int PQcancelSocket ( const PGcancelConn * cancelConn )
```

PQcancelSocket

Get the socket of the cancel connection.

**Native result:** `int`.

**Call shape [`PQcancelSocket`](../db.lm2#L24142):**

```lm2
db\sql\postgresql_libpq\PQcancelSocket(input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-313)

Source: [fe-cancel.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L307) · [libpq-fe.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L380)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelSocket](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa5e0b3a6fa019d3"></a>
## `PQcancelStart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `int`.

```c
extern int PQcancelStart ( PGcancelConn * cancelConn )
```

issue a cancel request in a non-blocking manner

PQcancelStart

Starts sending a cancellation request in a non-blocking fashion. Returns
1 if successful 0 if not.

**Native result:** `int`.

**Call shape [`PQcancelStart`](../db.lm2#L23864):**

```lm2
db\sql\postgresql_libpq\PQcancelStart(input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-204)

Source: [fe-cancel.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L197) · [libpq-fe.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L371) · [libpq-fe.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L372)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelStart](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_977960365a229020"></a>
## `PQcancelStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@const_PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `ConnStatusType`.

```c
extern ConnStatusType PQcancelStatus ( const PGcancelConn * cancelConn )
```

PQcancelStatus

Get the status of a cancel connection.

**Native result:** `ConnStatusType`.

**Call shape [`PQcancelStatus`](../db.lm2#L24132):**

```lm2
db\sql\postgresql_libpq\PQcancelStatus(input_cancelConn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-302)

Source: [fe-cancel.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L296) · [libpq-fe.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L379)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelStatus](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e10be9994d432cd9"></a>
## `PQchangePassword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `user` | `const_char_ptr` | PostgreSQL role/user name used for authentication or password processing. † |
| `passwd` | `const_char_ptr` | Password supplied to the authentication or key-derivation operation. † |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQchangePassword`](../db.lm2#L22894):**

```lm2
db\sql\postgresql_libpq\PQchangePassword(input_conn input_user input_passwd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-auth.c:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1533)

Source: [fe-auth.c:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1507) · [libpq-fe.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L812)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQchangePassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_90fbffab2fd99ea4"></a>
## `PQclear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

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

**Call shape [`PQclear`](../db.lm2#L24111):**

```lm2
db\sql\postgresql_libpq\PQclear(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-727)

Source: [fe-exec.c:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L722) · [libpq-fe.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L622) · [libpq-fe.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L623) · [testlibpq.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclear](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8dde6bdd53981b7c"></a>
## `PQclientEncoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQclientEncoding ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQclientEncoding`](../db.lm2#L24194):**

```lm2
db\sql\postgresql_libpq\PQclientEncoding(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7734)

Source: [libpq-fe.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L421)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a0999f2735e6cf5f"></a>
## `PQclosePortal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `portal` | `const_char_ptr` | Server portal name identifying an active query execution/cursor. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQclosePortal ( PGconn * conn , const char * portal )
```

PQclosePortal Close a previously created portal

This is exactly like PQclosePrepared, but for portals.  Note that at the
moment, libpq doesn't really expose portals to the client; but this can be
used with a portal created by a SQL DECLARE CURSOR command.

**Native result:** `PGresult *`.

**Call shape [`PQclosePortal`](../db.lm2#L22768):**

```lm2
db\sql\postgresql_libpq\PQclosePortal(input_conn input_portal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2556)

Source: [fe-exec.c:2547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2547) · [libpq-fe.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L618)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclosePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7fb238ddd3fa4ec1"></a>
## `PQclosePrepared`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmt` | `const_char_ptr` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQclosePrepared`](../db.lm2#L22834):**

```lm2
db\sql\postgresql_libpq\PQclosePrepared(input_conn input_stmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2538)

Source: [fe-exec.c:2526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2526) · [libpq-fe.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L616) · [libpq-fe.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L617)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclosePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e34dd28f18bfbe2f"></a>
## `PQcmdStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `@char`.

```c
extern char * PQcmdStatus ( PGresult * res )
```

**Native result:** `char *`.

**Call shape [`PQcmdStatus`](../db.lm2#L24095):**

```lm2
db\sql\postgresql_libpq\PQcmdStatus(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3783)

Source: [libpq-fe.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcmdStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7847128c5218b21a"></a>
## `PQcmdTuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `@char`.

```c
extern char * PQcmdTuples ( PGresult * res )
```

PQcmdTuples - If the last command was INSERT/UPDATE/DELETE/MERGE/MOVE/FETCH/COPY, return a string containing the number of inserted/affected tuples. If not, return "".

XXX: this should probably return an int

**Native result:** `char *`.

**Call shape [`PQcmdTuples`](../db.lm2#L24102):**

```lm2
db\sql\postgresql_libpq\PQcmdTuples(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3853)

Source: [fe-exec.c:3844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3844) · [libpq-fe.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L603)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcmdTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9a1e18835fd02f0a"></a>
## `PQconndefaults`

### Arguments

No arguments.

**LMX result type:** `@PQconninfoOption`.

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

**Call shape [`PQconndefaults`](../db.lm2#L23787):**

```lm2
db\sql\postgresql_libpq\PQconndefaults()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [fe-connect.c:2193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2193)

Source: [fe-connect.c:2176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2176) · [libpq-fe.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L345) · [libpq-fe.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconndefaults](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_40aedac9b316bbf2"></a>
## `PQconnectPoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `PostgresPollingStatusType`.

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

**Call shape [`PQconnectPoll`](../db.lm2#L23890):**

```lm2
db\sql\postgresql_libpq\PQconnectPoll(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:2908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2908)

Source: [fe-connect.c:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2880) · [libpq-fe.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L328)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_eef84ccdc21c5c80"></a>
## `PQconnectStart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conninfo` | `const_char_ptr` | Connection specification containing PostgreSQL connection keywords or a connection URI. † |

**LMX result type:** `@PGconn`.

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

**Call shape [`PQconnectStart`](../db.lm2#L22278):**

```lm2
db\sql\postgresql_libpq\PQconnectStart(input_conninfo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-948)

Source: [fe-connect.c:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L928) · [libpq-fe.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L324) · [libpq-fe.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L325)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4b1e62b8ab47b6d0"></a>
## `PQconnectStartParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | NULL-terminated array of PostgreSQL connection-option names. † |
| `values` | `const_char_ptr_const_ptr` | Connection-option values parallel to the keywords array. † |
| `expand_dbname` | `int` | Whether the first dbname value may itself expand into a connection string or URI. † |

**LMX result type:** `@PGconn`.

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

**Call shape [`PQconnectStartParams`](../db.lm2#L22410):**

```lm2
db\sql\postgresql_libpq\PQconnectStartParams(input_keywords input_values input_expand_dbname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-867)

Source: [fe-connect.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L847) · [libpq-fe.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L326)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectStartParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2ddfc3605fd1818d"></a>
## `PQconnectdb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conninfo` | `const_char_ptr` | Connection specification containing PostgreSQL connection keywords or a connection URI. † |

**LMX result type:** `@PGconn`.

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

**Call shape [`PQconnectdb`](../db.lm2#L22284):**

```lm2
db\sql\postgresql_libpq\PQconnectdb(input_conninfo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-820)

Source: [fe-connect.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L796) · [libpq-fe.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L330) · [libpq-fe.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L331) · [testlibpq.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L41)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectdb](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c898e74dc9435a92"></a>
## `PQconnectdbParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | NULL-terminated array of PostgreSQL connection-option names. † |
| `values` | `const_char_ptr_const_ptr` | Connection-option values parallel to the keywords array. † |
| `expand_dbname` | `int` | Whether the first dbname value may itself expand into a connection string or URI. † |

**LMX result type:** `@PGconn`.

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

**Call shape [`PQconnectdbParams`](../db.lm2#L22418):**

```lm2
db\sql\postgresql_libpq\PQconnectdbParams(input_keywords input_values input_expand_dbname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-765)

Source: [fe-connect.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L742) · [libpq-fe.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectdbParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c3a619e8250a7eeb"></a>
## `PQconnectionNeedsPassword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQconnectionNeedsPassword ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQconnectionNeedsPassword`](../db.lm2#L24199):**

```lm2
db\sql\postgresql_libpq\PQconnectionNeedsPassword(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7697)

Source: [libpq-fe.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L418)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionNeedsPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3567d8859dfc4107"></a>
## `PQconnectionUsedGSSAPI`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQconnectionUsedGSSAPI ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQconnectionUsedGSSAPI`](../db.lm2#L24204):**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedGSSAPI(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7723)

Source: [libpq-fe.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionUsedGSSAPI](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fd90d2e5a36024f0"></a>
## `PQconnectionUsedPassword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQconnectionUsedPassword ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQconnectionUsedPassword`](../db.lm2#L24209):**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedPassword(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7712)

Source: [libpq-fe.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L419)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionUsedPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6cf3398d17f83664"></a>
## `PQconninfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconninfo ( PGconn * conn )
```

return the connection options used by a live connection

Return the connection options used for the connection

**Native result:** `PQconninfoOption *`.

**Call shape [`PQconninfo`](../db.lm2#L24064):**

```lm2
db\sql\postgresql_libpq\PQconninfo(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7421)

Source: [fe-connect.c:7417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7417) · [libpq-fe.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L351) · [libpq-fe.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L352)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconninfo](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_52121c86e83cf04b"></a>
## `PQconninfoFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `connOptions` | `@PQconninfoOption` | Parsed connection-option array being released. † |

```c
extern void PQconninfoFree ( PQconninfoOption * connOptions )
```

free the data structure returned by PQconndefaults() or PQconninfoParse()

**Native result:** `void`.

**Call shape [`PQconninfoFree`](../db.lm2#L24121):**

```lm2
db\sql\postgresql_libpq\PQconninfoFree(input_connOptions)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7465)

Source: [libpq-fe.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L354) · [libpq-fe.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L355)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconninfoFree](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_40dd27759e00f603"></a>
## `PQconninfoParse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conninfo` | `const_char_ptr` | Connection specification containing PostgreSQL connection keywords or a connection URI. † |
| `errmsg` | `@@char` | Receives an allocated diagnostic when parsing the connection string fails. † |

**LMX result type:** `@PQconninfoOption`.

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

**Call shape [`PQconninfoParse`](../db.lm2#L22458):**

```lm2
db\sql\postgresql_libpq\PQconninfoParse(input_conninfo input_errmsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:6181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-6181)

Source: [fe-connect.c:6165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L6165) · [libpq-fe.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L348) · [libpq-fe.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L349)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconninfoParse](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_821206aeb06f01c3"></a>
## `PQconsumeInput`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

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

**Call shape [`PQconsumeInput`](../db.lm2#L23915):**

```lm2
db\sql\postgresql_libpq\PQconsumeInput(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2001)

Source: [fe-exec.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1995) · [libpq-fe.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L534) · [testlibpq2.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L132)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconsumeInput](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_22661bdf1b8e0445"></a>
## `PQcopyResult`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `flags` | `int` | Bit mask selecting which result contents to copy or which protocol trace details to include, as specified by this operation. † |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQcopyResult`](../db.lm2#L23656):**

```lm2
db\sql\postgresql_libpq\PQcopyResult(input_src input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-319)

Source: [fe-exec.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L294) · [libpq-fe.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L637)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcopyResult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_800110ccae66107f"></a>
## `PQdb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQdb ( const PGconn * conn )
```

Accessor functions for PGconn objects

=========== accessor functions for PGconn =========

**Native result:** `char *`.

**Call shape [`PQdb`](../db.lm2#L24248):**

```lm2
db\sql\postgresql_libpq\PQdb(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7478)

Source: [fe-connect.c:7476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7476) · [libpq-fe.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L398) · [libpq-fe.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L399)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQdb](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa7bfa6a51611c31"></a>
## `PQdefaultAuthDataHook`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `PGauthData` | Authentication-data request kind selecting the interpretation of data. † |
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `data` | `@` | Request-specific authentication data structure, interpreted according to type. † |

**LMX result type:** `int`.

```c
extern int PQdefaultAuthDataHook ( PGauthData type , PGconn * conn , void * data )
```

**Native result:** `int`.

**Call shape [`PQdefaultAuthDataHook`](../db.lm2#L22381):**

```lm2
db\sql\postgresql_libpq\PQdefaultAuthDataHook(input_type input_conn input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-auth.c:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1603)

Source: [libpq-fe.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L817)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1848d80ca12651af"></a>
## `PQdefaultSSLKeyPassHook_OpenSSL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination for the passphrase used to decrypt the TLS client private key. † |
| `size` | `int` | Capacity of the passphrase output buffer in bytes. † |
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQdefaultSSLKeyPassHook_OpenSSL ( char * buf , int size , PGconn * conn )
```

This is the default handler to return a client cert password from conn->sslpassword. Apps may install it explicitly if they want to prevent openssl from ever prompting on stdin.

**Native result:** `int`.

**Call shape [`PQdefaultSSLKeyPassHook_OpenSSL`](../db.lm2#L23497):**

```lm2
db\sql\postgresql_libpq\PQdefaultSSLKeyPassHook_OpenSSL(input_buf input_size input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fe-secure-openssl.c:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1936) · [fe-secure.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-497)

Source: [fe-secure-openssl.c:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure-openssl.c#L1930) · [libpq-fe.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L831)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_32b4f45076d1bcd4"></a>
## `PQdescribePortal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `portal` | `const_char_ptr` | Server portal name identifying an active query execution/cursor. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQdescribePortal ( PGconn * conn , const char * portal )
```

PQdescribePortal Obtain information about a previously created portal

This is much like PQdescribePrepared, except that no parameter info is
returned.  Note that at the moment, libpq doesn't really expose portals
to the client; but this can be used with a portal created by a SQL
DECLARE CURSOR command.

**Native result:** `PGresult *`.

**Call shape [`PQdescribePortal`](../db.lm2#L22775):**

```lm2
db\sql\postgresql_libpq\PQdescribePortal(input_conn input_portal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2491)

Source: [fe-exec.c:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2481) · [libpq-fe.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L612)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQdescribePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3017c31eab3c2758"></a>
## `PQdescribePrepared`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmt` | `const_char_ptr` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQdescribePrepared`](../db.lm2#L22841):**

```lm2
db\sql\postgresql_libpq\PQdescribePrepared(input_conn input_stmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2472)

Source: [fe-exec.c:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2458) · [libpq-fe.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L610) · [libpq-fe.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L611)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQdescribePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_edd8067cef09edd5"></a>
## `PQdisplayTuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `fp` | `@FILE` | where to send the output |
| `fillAlign` | `int` | pad the fields with spaces |
| `fieldSep` | `const_char_ptr` | field separator |
| `printHeader` | `int` | display headers? |
| `quiet` | `int` | Whether the legacy table printer suppresses the final query row-count message. † |

```c
extern void PQdisplayTuples ( const PGresult * res , FILE * fp , int fillAlign , const char * fieldSep , int printHeader , int quiet )
```

really old printing routines

**Native result:** `void`.

**Call shape [`PQdisplayTuples`](../db.lm2#L23713):**

```lm2
db\sql\postgresql_libpq\PQdisplayTuples(input_res input_fp input_fillAlign input_fieldSep input_printHeader input_quiet)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-print.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-605)

Source: [libpq-fe.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L668) · [libpq-fe.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L671) · [fe-print.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L608) · [fe-print.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L607) · [fe-print.c:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L606) · [fe-print.c:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L609)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_05556c4ba271a7d9"></a>
## `PQdsplen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Start of the encoded character whose byte length or display width is requested. † |
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `int`.

```c
extern int PQdsplen ( const char * s , int encoding )
```

Determine display length of multibyte encoded char at *s

Returns the display length of the character beginning at s, using the
specified encoding.

**Native result:** `int`.

**Call shape [`PQdsplen`](../db.lm2#L22431):**

```lm2
db\sql\postgresql_libpq\PQdsplen(input_s input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-misc.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1420)

Source: [fe-misc.c:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1415) · [libpq-fe.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L724) · [libpq-fe.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L725)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5023225378f32410"></a>
## `PQencryptPassword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `passwd` | `const_char_ptr` | Password supplied to the authentication or key-derivation operation. † |
| `user` | `const_char_ptr` | PostgreSQL role/user name used for authentication or password processing. † |

**LMX result type:** `@char`.

```c
extern char * PQencryptPassword ( const char * passwd , const char * user )
```

PQencryptPassword -- exported routine to encrypt a password with MD5

This function is equivalent to calling PQencryptPasswordConn with
"md5" as the encryption method, except that this doesn't require
a connection object.  This function is deprecated, use
PQencryptPasswordConn instead.

**Native result:** `char *`.

**Call shape [`PQencryptPassword`](../db.lm2#L22306):**

```lm2
db\sql\postgresql_libpq\PQencryptPassword(input_passwd input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-auth.c:1365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1365)

Source: [fe-auth.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1356) · [libpq-fe.h:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L810)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQencryptPassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1d7460c4d5ff70c6"></a>
## `PQencryptPasswordConn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `passwd` | `const_char_ptr` | Password supplied to the authentication or key-derivation operation. † |
| `user` | `const_char_ptr` | PostgreSQL role/user name used for authentication or password processing. † |
| `algorithm` | `const_char_ptr` | Password encryption algorithm requested for the PostgreSQL role. † |

**LMX result type:** `@char`.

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

**Call shape [`PQencryptPasswordConn`](../db.lm2#L22911):**

```lm2
db\sql\postgresql_libpq\PQencryptPasswordConn(input_conn input_passwd input_user input_algorithm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-auth.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1408)

Source: [fe-auth.c:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1383) · [libpq-fe.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L811)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQencryptPasswordConn](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a9b3bd3df47a365c"></a>
## `PQendcopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQendcopy ( PGconn * conn )
```

PQendcopy After completing the data transfer portion of a copy in/out, the application must call this routine to finish the command protocol.

This is deprecated; it's cleaner to use PQgetResult to get the transfer
status.

**Result:** 0 on success
1 on failure

**Call shape [`PQendcopy`](../db.lm2#L23923):**

```lm2
db\sql\postgresql_libpq\PQendcopy(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2966)

Source: [fe-exec.c:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2953) · [libpq-fe.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L556)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQendcopy](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ffdc75db7ebfe1a4"></a>
## `PQenterPipelineMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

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

**Call shape [`PQenterPipelineMode`](../db.lm2#L23929):**

```lm2
db\sql\postgresql_libpq\PQenterPipelineMode(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3073)

Source: [fe-exec.c:3053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3053) · [libpq-fe.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L536) · [libpq-fe.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L537)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQenterPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_420d04f9146dce18"></a>
## `PQenv2encoding`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
extern int PQenv2encoding ( void )
```

Get encoding id from environment variable PGCLIENTENCODING

Get encoding id from environment variable PGCLIENTENCODING.

**Native result:** `int`.

**Call shape [`PQenv2encoding`](../db.lm2#L23757):**

```lm2
db\sql\postgresql_libpq\PQenv2encoding()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [fe-misc.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1429)

Source: [fe-misc.c:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1425) · [libpq-fe.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L727) · [libpq-fe.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L728)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_54127c46fd5b2190"></a>
## `PQerrorMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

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

**Call shape [`PQerrorMessage`](../db.lm2#L24253):**

```lm2
db\sql\postgresql_libpq\PQerrorMessage(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7644)

Source: [libpq-fe.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L414) · [testlibpq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L46)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQerrorMessage](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4801a5bb6dee5f76"></a>
## `PQescapeBytea`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `const_uchar_ptr` | Source text or binary bytea contents to escape for an SQL representation. † |
| `from_length` | `size_t` | Length or extent of the data referenced by `from`. † |
| `to_length` | `@size_t` | Receives the length of the escaped bytea representation, including its terminator. † |

**LMX result type:** `@uchar`.

```c
extern unsigned char * PQescapeBytea ( const unsigned char * from , size_t from_length , size_t * to_length )
```

**Native result:** `unsigned char *`.

**Call shape [`PQescapeBytea`](../db.lm2#L22487):**

```lm2
db\sql\postgresql_libpq\PQescapeBytea(input_from input_from_length input_to_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4606)

Source: [libpq-fe.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L657)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2dcf6f0593c42d6d"></a>
## `PQescapeByteaConn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `from` | `const_uchar_ptr` | Source text or binary bytea contents to escape for an SQL representation. † |
| `from_length` | `size_t` | Length or extent of the data referenced by `from`. † |
| `to_length` | `@size_t` | Receives the length of the escaped bytea representation, including its terminator. † |

**LMX result type:** `@uchar`.

```c
extern unsigned char * PQescapeByteaConn ( PGconn * conn , const unsigned char * from , size_t from_length , size_t * to_length )
```

**Native result:** `unsigned char *`.

**Call shape [`PQescapeByteaConn`](../db.lm2#L23105):**

```lm2
db\sql\postgresql_libpq\PQescapeByteaConn(input_conn input_from input_from_length input_to_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4590)

Source: [libpq-fe.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L649)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeByteaConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fb072368b8ed0801"></a>
## `PQescapeIdentifier`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `len` | `size_t` | Length in bytes of the source text or binary value to escape. † |

**LMX result type:** `@char`.

```c
extern char * PQescapeIdentifier ( PGconn * conn , const char * str , size_t len )
```

**Native result:** `char *`.

**Call shape [`PQescapeIdentifier`](../db.lm2#L23082):**

```lm2
db\sql\postgresql_libpq\PQescapeIdentifier(input_conn input_str input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4419)

Source: [libpq-fe.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L648)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeIdentifier](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_755f7e79098d9688"></a>
## `PQescapeLiteral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `len` | `size_t` | Length in bytes of the source text or binary value to escape. † |

**LMX result type:** `@char`.

```c
extern char * PQescapeLiteral ( PGconn * conn , const char * str , size_t len )
```

**Native result:** `char *`.

**Call shape [`PQescapeLiteral`](../db.lm2#L23089):**

```lm2
db\sql\postgresql_libpq\PQescapeLiteral(input_conn input_str input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4413)

Source: [libpq-fe.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L647)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeLiteral](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_cb809d9831100d05"></a>
## `PQescapeString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `to` | `@char` | Destination buffer receiving the SQL-escaped text. † |
| `from` | `const_char_ptr` | Source text or binary bytea contents to escape for an SQL representation. † |
| `length` | `size_t` | Length in bytes of the source text or binary value to escape. † |

**LMX result type:** `size_t`.

```c
extern size_t PQescapeString ( char * to , const char * from , size_t length )
```

These forms are deprecated!

**Native result:** `size_t`.

**Call shape [`PQescapeString`](../db.lm2#L23481):**

```lm2
db\sql\postgresql_libpq\PQescapeString(input_to input_from input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4230)

Source: [libpq-fe.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L655) · [libpq-fe.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L656)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeString](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7a104d6b4d9c65ba"></a>
## `PQescapeStringConn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `to` | `@char` | Destination buffer receiving the SQL-escaped text. † |
| `from` | `const_char_ptr` | Source text or binary bytea contents to escape for an SQL representation. † |
| `length` | `size_t` | Length in bytes of the source text or binary value to escape. † |
| `error` | `@int` | Receives whether escaping encountered invalid input for the connection encoding. † |

**LMX result type:** `size_t`.

```c
extern size_t PQescapeStringConn ( PGconn * conn , char * to , const char * from , size_t length , int * error )
```

Quoting strings before inclusion in queries.

**Native result:** `size_t`.

**Call shape [`PQescapeStringConn`](../db.lm2#L23350):**

```lm2
db\sql\postgresql_libpq\PQescapeStringConn(input_conn input_to input_from input_length input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4208)

Source: [libpq-fe.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L643) · [libpq-fe.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L644)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeStringConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d8646e2ff435cf8c"></a>
## `PQexec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `query` | `const_char_ptr` | SQL command text sent to PostgreSQL for preparation or execution. † |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQexec`](../db.lm2#L22801):**

```lm2
db\sql\postgresql_libpq\PQexec(input_conn input_query)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2279)

Source: [fe-exec.c:2267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2267) · [libpq-fe.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L485) · [libpq-fe.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L486) · [testlibpq.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexec](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7cca44c86807a073"></a>
## `PQexecParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `command` | `const_char_ptr` | SQL command text sent to PostgreSQL for preparation or execution. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramTypes` | `@const_Oid` | Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it. † |
| `paramValues` | `const_char_ptr_const_ptr` | Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format. † |
| `paramLengths` | `const_int_ptr` | Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings. † |
| `paramFormats` | `const_int_ptr` | Per-parameter format codes: 0 for text and 1 for binary. † |
| `resultFormat` | `int` | Requested result-field format: 0 for text or 1 for binary. † |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQexecParams`](../db.lm2#L23068):**

```lm2
db\sql\postgresql_libpq\PQexecParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2293)

Source: [fe-exec.c:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2288) · [libpq-fe.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L487) · [testlibpq3.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L169)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexecParams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bb1789318fb9f97d"></a>
## `PQexecPrepared`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmtName` | `const_char_ptr` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramValues` | `const_char_ptr_const_ptr` | Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format. † |
| `paramLengths` | `const_int_ptr` | Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings. † |
| `paramFormats` | `const_int_ptr` | Per-parameter format codes: 0 for text and 1 for binary. † |
| `resultFormat` | `int` | Requested result-field format: 0 for text or 1 for binary. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQexecPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQexecPrepared Like PQexec, but execute a previously prepared statement, using extended query protocol so we can pass parameters

**Native result:** `PGresult *`.

**Call shape [`PQexecPrepared`](../db.lm2#L23019):**

```lm2
db\sql\postgresql_libpq\PQexecPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2340)

Source: [fe-exec.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2334) · [libpq-fe.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L498)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexecPrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_70379624e079ade6"></a>
## `PQexitPipelineMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQexitPipelineMode ( PGconn * conn )
```

PQexitPipelineMode End pipeline mode and return to normal command mode.

Returns 1 in success (pipeline mode successfully ended, or not in pipeline
mode).

Returns 0 if in pipeline mode and cannot be ended yet.  Error message will
be set.

**Native result:** `int`.

**Call shape [`PQexitPipelineMode`](../db.lm2#L23935):**

```lm2
db\sql\postgresql_libpq\PQexitPipelineMode(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3104)

Source: [fe-exec.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3093) · [libpq-fe.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L538)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexitPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a917453df7ad9830"></a>
## `PQfformat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQfformat ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape [`PQfformat`](../db.lm2#L23591):**

```lm2
db\sql\postgresql_libpq\PQfformat(input_res input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3739)

Source: [libpq-fe.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L596)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfformat](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_135fd64ce24116bc"></a>
## `PQfinish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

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

**Call shape [`PQfinish`](../db.lm2#L24073):**

```lm2
db\sql\postgresql_libpq\PQfinish(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:5307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5307)

Source: [fe-connect.c:5302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5302) · [libpq-fe.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L342) · [libpq-fe.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L343) · [testlibpq.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L16)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfinish](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_52ce87fc84ba364c"></a>
## `PQfireResultCreateEvents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `int`.

```c
extern int PQfireResultCreateEvents ( PGconn * conn , PGresult * res )
```

Fires RESULTCREATE events for an application-created PGresult.

Fire RESULTCREATE events for an application-created PGresult.

The conn argument can be NULL if event procedures won't use it.

**Native result:** `int`.

**Call shape [`PQfireResultCreateEvents`](../db.lm2#L23331):**

```lm2
db\sql\postgresql_libpq\PQfireResultCreateEvents(input_conn input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libpq-events.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-185)

Source: [libpq-events.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L179) · [libpq-events.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L87) · [libpq-events.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L88)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfireResultCreateEvents](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ce7407ccb78bc59e"></a>
## `PQflush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQflush ( PGconn * conn )
```

Force the write buffer to be written (or at least try)

try to force data out, really only useful for non-blocking users

**Native result:** `int`.

**Call shape [`PQflush`](../db.lm2#L23941):**

```lm2
db\sql\postgresql_libpq\PQflush(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4031)

Source: [fe-exec.c:4029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4029) · [libpq-fe.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L566) · [libpq-fe.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L567)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQflush](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_10e0f223877bcad8"></a>
## `PQfmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQfmod ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape [`PQfmod`](../db.lm2#L23597):**

```lm2
db\sql\postgresql_libpq\PQfmod(input_res input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3772)

Source: [libpq-fe.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L599)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfmod](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1ed84f44e7849762"></a>
## `PQfn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | backend connection |
| `fnid` | `int` | OID of function to be called |
| `result_buf` | `@int` | pointer to result buffer |
| `result_len` | `@int` | actual length of result is returned here |
| `result_is_int` | `int` | If the result is an integer, this must be 1, otherwise this should be 0 |
| `args` | `@const_PQArgBlock` | pointer to an array of function arguments (each has length, if integer, and value/pointer) |
| `nargs` | `int` | # of arguments in args array. |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQfn`](../db.lm2#L23291):**

```lm2
db\sql\postgresql_libpq\PQfn(input_conn input_fnid input_result_buf input_result_len input_result_is_int input_args input_nargs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2997)

Source: [fe-exec.c:2975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2975) · [libpq-fe.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L569) · [libpq-fe.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L573) · [fe-exec.c:2984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2984) · [fe-exec.c:2978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2978) · [fe-exec.c:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2979) · [fe-exec.c:2986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2986) · [fe-exec.c:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2980) · [fe-exec.c:2982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2982) · [fe-exec.c:2981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfn](https://www.postgresql.org/docs/18/libpq-fastpath.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_19121871f8b2c522"></a>
## `PQfname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `@char`.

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

**Call shape [`PQfname`](../db.lm2#L23621):**

```lm2
db\sql\postgresql_libpq\PQfname(input_res input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3598)

Source: [fe-exec.c:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3594) · [libpq-fe.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L592) · [testlibpq.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfname](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4678cef32a8d0a90"></a>
## `PQfnumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_name` | `const_char_ptr` | Result-column name whose index is requested. † |

**LMX result type:** `int`.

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

**Call shape [`PQfnumber`](../db.lm2#L23562):**

```lm2
db\sql\postgresql_libpq\PQfnumber(input_res input_field_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3620)

Source: [fe-exec.c:3608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3608) · [libpq-fe.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L593) · [testlibpq3.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfnumber](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_36b664606c5510c8"></a>
## `PQfreeCancel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancel` | `@PGcancel` | PostgreSQL request-cancellation handle. † |

```c
extern void PQfreeCancel ( PGcancel * cancel )
```

free a cancel structure

PQfreeCancel: free a cancel structure

**Native result:** `void`.

**Call shape [`PQfreeCancel`](../db.lm2#L23837):**

```lm2
db\sql\postgresql_libpq\PQfreeCancel(input_cancel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-502)

Source: [fe-cancel.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L500) · [libpq-fe.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L389) · [libpq-fe.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L390)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfreeCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0deeb3a8e58729c6"></a>
## `PQfreemem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Memory returned by libpq that is now being released. † |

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

**Call shape [`PQfreemem`](../db.lm2#L23827):**

```lm2
db\sql\postgresql_libpq\PQfreemem(input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4063)

Source: [fe-exec.c:4056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4056) · [libpq-fe.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L625) · [libpq-fe.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L626) · [testlibpq2.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfreemem](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_60d272bf93404955"></a>
## `PQfsize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQfsize ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape [`PQfsize`](../db.lm2#L23603):**

```lm2
db\sql\postgresql_libpq\PQfsize(input_res input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3761)

Source: [libpq-fe.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L598)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfsize](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ab2114117f8cbff1"></a>
## `PQftable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `Oid`.

```c
extern Oid PQftable ( const PGresult * res , int field_num )
```

**Native result:** `Oid`.

**Call shape [`PQftable`](../db.lm2#L23574):**

```lm2
db\sql\postgresql_libpq\PQftable(input_res input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3717)

Source: [libpq-fe.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L594)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftable](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2c16cd2c65ad2d13"></a>
## `PQftablecol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQftablecol ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape [`PQftablecol`](../db.lm2#L23609):**

```lm2
db\sql\postgresql_libpq\PQftablecol(input_res input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3728)

Source: [libpq-fe.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L595)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftablecol](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_14b0434ee9d70c48"></a>
## `PQftype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `Oid`.

```c
extern Oid PQftype ( const PGresult * res , int field_num )
```

**Native result:** `Oid`.

**Call shape [`PQftype`](../db.lm2#L23580):**

```lm2
db\sql\postgresql_libpq\PQftype(input_res input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3750)

Source: [libpq-fe.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L597)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_020b185303706717"></a>
## `PQfullProtocolVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQfullProtocolVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQfullProtocolVersion`](../db.lm2#L24214):**

```lm2
db\sql\postgresql_libpq\PQfullProtocolVersion(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7624)

Source: [libpq-fe.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L412)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfullProtocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_264f89bca91ebd31"></a>
## `PQgetAuthDataHook`

### Arguments

No arguments.

**LMX result type:** `PQauthDataHook_type`.

```c
extern PQauthDataHook_type PQgetAuthDataHook ( void )
```

**Native result:** `PQauthDataHook_type`.

**Call shape [`PQgetAuthDataHook`](../db.lm2#L23739):**

```lm2
db\sql\postgresql_libpq\PQgetAuthDataHook()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [fe-auth.c:1591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1591)

Source: [libpq-fe.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L816)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a1ffc3e6b9f7ebc7"></a>
## `PQgetCancel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PGcancel`.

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

**Call shape [`PQgetCancel`](../db.lm2#L24023):**

```lm2
db\sql\postgresql_libpq\PQgetCancel(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-368)

Source: [fe-cancel.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L358) · [libpq-fe.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L386) · [libpq-fe.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L387)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3454c7dc13dfc011"></a>
## `PQgetCopyData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `buffer` | `@@char` | Receives the next COPY data block returned by PostgreSQL. † |
| `async` | `int` | Whether to return immediately when no COPY data block is available. † |

**LMX result type:** `int`.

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

**Call shape [`PQgetCopyData`](../db.lm2#L23402):**

```lm2
db\sql\postgresql_libpq\PQgetCopyData(input_conn input_buffer input_async)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2833)

Source: [fe-exec.c:2822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2822) · [libpq-fe.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L549)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-RECEIVE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7d4abc4afccf6035"></a>
## `PQgetCurrentTimeUSec`

### Arguments

No arguments.

**LMX result type:** `pg_usec_time_t`.

```c
extern pg_usec_time_t PQgetCurrentTimeUSec ( void )
```

Get current time in the form PQsocketPoll wants

PQgetCurrentTimeUSec: get current time with microsecond precision

This provides a platform-independent way of producing a reference
value for PQsocketPoll's timeout parameter.

**Native result:** `pg_usec_time_t`.

**Call shape [`PQgetCurrentTimeUSec`](../db.lm2#L23778):**

```lm2
db\sql\postgresql_libpq\PQgetCurrentTimeUSec()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [fe-misc.c:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1379)

Source: [fe-misc.c:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1372) · [libpq-fe.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L715) · [libpq-fe.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L716)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCurrentTimeUSec](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9b5cc8aa80d5d156"></a>
## `PQgetResult`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQgetResult ( PGconn * conn )
```

PQgetResult Get the next PGresult produced by a query. Returns NULL if no query work remains or an error has occurred (e.g. out of memory).

In pipeline mode, once all the result of a query have been returned,
PQgetResult returns NULL to let the user know that the next
query is being processed.  At the end of the pipeline, returns a
result with PQresultStatus(result) == PGRES_PIPELINE_SYNC.

**Native result:** `PGresult *`.

**Call shape [`PQgetResult`](../db.lm2#L24054):**

```lm2
db\sql\postgresql_libpq\PQgetResult(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2079)

Source: [fe-exec.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2067) · [libpq-fe.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L530)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetResult](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1387c16ef3c109e8"></a>
## `PQgetSSLKeyPassHook_OpenSSL`

### Arguments

No arguments.

**LMX result type:** `PQsslKeyPassHook_OpenSSL_type`.

```c
extern PQsslKeyPassHook_OpenSSL_type PQgetSSLKeyPassHook_OpenSSL ( void )
```

Dummy versions of OpenSSL key password hook functions, when built without OpenSSL.

**Native result:** `PQsslKeyPassHook_OpenSSL_type`.

**Call shape [`PQgetSSLKeyPassHook_OpenSSL`](../db.lm2#L23748):**

```lm2
db\sql\postgresql_libpq\PQgetSSLKeyPassHook_OpenSSL()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [fe-secure-openssl.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1954) · [fe-secure.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-485)

Source: [fe-secure.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L478) · [libpq-fe.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L829)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7e52e6cdc3070775"></a>
## `PQgetgssctx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@`.

```c
extern void * PQgetgssctx ( PGconn * conn )
```

Returns GSSAPI context if GSSAPI is in use

**Native result:** `void *`.

**Call shape [`PQgetgssctx`](../db.lm2#L24006):**

```lm2
db\sql\postgresql_libpq\PQgetgssctx(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fe-secure-gssapi.c:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=en#line-766) · [fe-secure.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-507)

Source: [libpq-fe.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L443) · [libpq-fe.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L444)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_90da7a1ea658bc17"></a>
## `PQgetisnull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `tup_num` | `int` | Zero-based row index in the query result. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQgetisnull ( const PGresult * res , int tup_num , int field_num )
```

PQgetisnull: returns the null status of a field value.

**Native result:** `int`.

**Call shape [`PQgetisnull`](../db.lm2#L23671):**

```lm2
db\sql\postgresql_libpq\PQgetisnull(input_res input_tup_num input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3932)

Source: [fe-exec.c:3928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3928) · [libpq-fe.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L606)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetisnull](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7901027b43865f89"></a>
## `PQgetlength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `tup_num` | `int` | Zero-based row index in the query result. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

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

**Call shape [`PQgetlength`](../db.lm2#L23679):**

```lm2
db\sql\postgresql_libpq\PQgetlength(input_res input_tup_num input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3918)

Source: [fe-exec.c:3914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3914) · [libpq-fe.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L605) · [testlibpq3.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq3.c#L100)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetlength](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1b0657429fc20bba"></a>
## `PQgetline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `buffer` | `@char` | Destination buffer for text received from a COPY stream. † |
| `length` | `int` | Capacity of the COPY input destination buffer in bytes. † |

**LMX result type:** `int`.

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

**Call shape [`PQgetline`](../db.lm2#L23387):**

```lm2
db\sql\postgresql_libpq\PQgetline(input_conn input_buffer input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2871)

Source: [fe-exec.c:2847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2847) · [libpq-fe.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L551) · [libpq-fe.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L552)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d9e4b02283e316a6"></a>
## `PQgetlineAsync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `buffer` | `@char` | Destination buffer for text received from a COPY stream. † |
| `bufsize` | `int` | Capacity of the COPY input destination buffer in bytes. † |

**LMX result type:** `int`.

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

**Call shape [`PQgetlineAsync`](../db.lm2#L23370):**

```lm2
db\sql\postgresql_libpq\PQgetlineAsync(input_conn input_buffer input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2918)

Source: [fe-exec.c:2886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2886) · [libpq-fe.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L554)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetlineAsync](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_65f9a6d1b0e37570"></a>
## `PQgetssl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@`.

```c
extern void * PQgetssl ( PGconn * conn )
```

Get the OpenSSL structure associated with a connection. Returns NULL for unencrypted connections or if any other TLS library is in use.

**Native result:** `void *`.

**Call shape [`PQgetssl`](../db.lm2#L24013):**

```lm2
db\sql\postgresql_libpq\PQgetssl(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fe-secure-openssl.c:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1658) · [fe-secure.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-452)

Source: [libpq-fe.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L430) · [libpq-fe.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L432)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetssl](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_71f5881f91148b30"></a>
## `PQgetvalue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `tup_num` | `int` | Zero-based row index in the query result. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `@char`.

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

**Call shape [`PQgetvalue`](../db.lm2#L23693):**

```lm2
db\sql\postgresql_libpq\PQgetvalue(input_res input_tup_num input_field_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3907)

Source: [fe-exec.c:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3902) · [libpq-fe.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L604) · [testlibpq.c:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetvalue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_22504fbe18361486"></a>
## `PQgssEncInUse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQgssEncInUse ( PGconn * conn )
```

Return true if GSSAPI encryption is in use

Return true if GSSAPI encryption is in use.

**Native result:** `int`.

**Call shape [`PQgssEncInUse`](../db.lm2#L23947):**

```lm2
db\sql\postgresql_libpq\PQgssEncInUse(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fe-secure-gssapi.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=en#line-778) · [fe-secure.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-513)

Source: [fe-secure-gssapi.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure-gssapi.c#L774) · [libpq-fe.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L440) · [libpq-fe.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L441)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa1a70c2384010a5"></a>
## `PQhost`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQhost ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQhost`](../db.lm2#L24258):**

```lm2
db\sql\postgresql_libpq\PQhost(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7511)

Source: [libpq-fe.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L402)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQhost](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f345c1bfb592b769"></a>
## `PQhostaddr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQhostaddr ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQhostaddr`](../db.lm2#L24263):**

```lm2
db\sql\postgresql_libpq\PQhostaddr(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7534)

Source: [libpq-fe.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L403)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQhostaddr](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9a93daf5c6108986"></a>
## `PQinitOpenSSL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `do_ssl` | `int` | Whether libpq initializes the OpenSSL SSL subsystem. † |
| `do_crypto` | `int` | Whether libpq initializes the OpenSSL cryptography subsystem. † |

```c
extern void PQinitOpenSSL ( int do_ssl , int do_crypto )
```

More detailed way to tell libpq whether it needs to initialize OpenSSL

Exported function to allow application to tell us it's already initialized
OpenSSL.  Since OpenSSL 1.1.0 it is no longer required to explicitly
initialize libssl and libcrypto, so this is a no-op.  This function remains
for backwards API compatibility.

**Native result:** `void`.

**Call shape [`PQinitOpenSSL`](../db.lm2#L22349):**

```lm2
db\sql\postgresql_libpq\PQinitOpenSSL(input_do_ssl input_do_crypto)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-secure.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-129)

Source: [fe-secure.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L122) · [libpq-fe.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L437) · [libpq-fe.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L438)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinitOpenSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6c1fe25e5e449290"></a>
## `PQinitSSL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `do_init` | `int` | Whether libpq initializes the SSL library on behalf of the application. † |

```c
extern void PQinitSSL ( int do_init )
```

Tell libpq whether it needs to initialize OpenSSL

Exported function to allow application to tell us it's already initialized
OpenSSL.  Since OpenSSL 1.1.0 it is no longer required to explicitly
initialize libssl and libcrypto, so this is a no-op.  This function remains
for backwards API compatibility.

**Native result:** `void`.

**Call shape [`PQinitSSL`](../db.lm2#L22338):**

```lm2
db\sql\postgresql_libpq\PQinitSSL(input_do_init)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-secure.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-117)

Source: [fe-secure.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L110) · [libpq-fe.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L434) · [libpq-fe.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L435)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinitSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_93f307338fee5218"></a>
## `PQinstanceData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |
| `proc` | `PGEventProc` | Registered libpq event callback identifying the application-specific event state. † |

**LMX result type:** `@`.

```c
extern void * PQinstanceData ( const PGconn * conn , PGEventProc proc )
```

Gets the PGconn instance data for the provided proc.

Obtain the "instance data", if any, for the event.

**Native result:** `void *`.

**Call shape [`PQinstanceData`](../db.lm2#L23510):**

```lm2
db\sql\postgresql_libpq\PQinstanceData(input_conn input_proc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libpq-events.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-121)

Source: [libpq-events.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L117) · [libpq-events.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L78) · [libpq-events.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L79)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_eb9f0e6c4b851751"></a>
## `PQisBusy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQisBusy ( PGconn * conn )
```

Routines for managing an asynchronous query

PQisBusy
Return true if PQgetResult would block waiting for input.

**Native result:** `int`.

**Call shape [`PQisBusy`](../db.lm2#L23953):**

```lm2
db\sql\postgresql_libpq\PQisBusy(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2048)

Source: [fe-exec.c:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2042) · [libpq-fe.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L532) · [libpq-fe.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L533)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisBusy](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a8465bd2557f87b1"></a>
## `PQisnonblocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQisnonblocking ( const PGconn * conn )
```

return the blocking status of the database connection true == nonblocking, false == blocking

**Native result:** `int`.

**Call shape [`PQisnonblocking`](../db.lm2#L24220):**

```lm2
db\sql\postgresql_libpq\PQisnonblocking(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4014)

Source: [fe-exec.c:4009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4009) · [libpq-fe.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L560)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_552ba7505e6ffeff"></a>
## `PQisthreadsafe`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
extern int PQisthreadsafe ( void )
```

libpq is thread-safe?

**Native result:** `int`.

**Call shape [`PQisthreadsafe`](../db.lm2#L23763):**

```lm2
db\sql\postgresql_libpq\PQisthreadsafe()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [fe-exec.c:4023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4023)

Source: [fe-exec.c:4021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4021) · [libpq-fe.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L561)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisthreadsafe](https://www.postgresql.org/docs/18/libpq-threading.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_51a6709113661bd7"></a>
## `PQlibVersion`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
extern int PQlibVersion ( void )
```

Get the version of the libpq library in use

PQlibVersion: return the libpq version number

**Native result:** `int`.

**Call shape [`PQlibVersion`](../db.lm2#L23769):**

```lm2
db\sql\postgresql_libpq\PQlibVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [fe-misc.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-65)

Source: [fe-misc.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L61) · [libpq-fe.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L708) · [libpq-fe.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L709)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQlibVersion](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5efa0868403e3496"></a>
## `PQmakeEmptyPGresult`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `status` | `ExecStatusType` | Query execution status code represented by ExecStatusType. † |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQmakeEmptyPGresult`](../db.lm2#L22546):**

```lm2
db\sql\postgresql_libpq\PQmakeEmptyPGresult(input_conn input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-160)

Source: [fe-exec.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L149) · [libpq-fe.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L635) · [libpq-fe.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L636)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQmakeEmptyPGresult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_167abcbd36f69441"></a>
## `PQmblen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Start of the encoded character whose byte length or display width is requested. † |
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `int`.

```c
extern int PQmblen ( const char * s , int encoding )
```

Determine length of multibyte encoded char at *s

Like pg_encoding_mblen().  Use this in callers that want the
dynamically-linked libpq's stance on encodings, even if that means
different behavior in different startups of the executable.

**Native result:** `int`.

**Call shape [`PQmblen`](../db.lm2#L22438):**

```lm2
db\sql\postgresql_libpq\PQmblen(input_s input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-misc.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1399)

Source: [fe-misc.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1393) · [libpq-fe.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L718) · [libpq-fe.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L719)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4f8444466ea33269"></a>
## `PQmblenBounded`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Start of the encoded character whose byte length or display width is requested. † |
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `int`.

```c
extern int PQmblenBounded ( const char * s , int encoding )
```

Same, but not more than the distance to the end of string s

Like pg_encoding_mblen_bounded().  Use this in callers that want the
dynamically-linked libpq's stance on encodings, even if that means
different behavior in different startups of the executable.

**Native result:** `int`.

**Call shape [`PQmblenBounded`](../db.lm2#L22445):**

```lm2
db\sql\postgresql_libpq\PQmblenBounded(input_s input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-misc.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1410)

Source: [fe-misc.c:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1404) · [libpq-fe.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L721) · [libpq-fe.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L722)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8d25bcfd3a33d199"></a>
## `PQnfields`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `int`.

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

**Call shape [`PQnfields`](../db.lm2#L24324):**

```lm2
db\sql\postgresql_libpq\PQnfields(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3520)

Source: [libpq-fe.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L590) · [testlibpq.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnfields](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1c54b57dc0028e9e"></a>
## `PQnotifies`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PGnotify`.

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

**Call shape [`PQnotifies`](../db.lm2#L24043):**

```lm2
db\sql\postgresql_libpq\PQnotifies(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2684)

Source: [fe-exec.c:2670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2670) · [libpq-fe.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L543) · [libpq-fe.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L544) · [testlibpq2.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnotifies](https://www.postgresql.org/docs/18/libpq-notify.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a14ba45879f8d0ca"></a>
## `PQnparams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `int`.

```c
extern int PQnparams ( const PGresult * res )
```

PQnparams: returns the number of input parameters of a prepared statement.

**Native result:** `int`.

**Call shape [`PQnparams`](../db.lm2#L24330):**

```lm2
db\sql\postgresql_libpq\PQnparams(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3946)

Source: [fe-exec.c:3942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3942) · [libpq-fe.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L607)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnparams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_71abeabd8e94a5cd"></a>
## `PQntuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `int`.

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

**Call shape [`PQntuples`](../db.lm2#L24335):**

```lm2
db\sql\postgresql_libpq\PQntuples(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3512)

Source: [libpq-fe.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L589) · [testlibpq.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQntuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b9e0d4879b63ac42"></a>
## `PQoidStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `@char`.

```c
extern char * PQoidStatus ( const PGresult * res )
```

old and ugly

PQoidStatus -
if the last command was an INSERT, return the oid string
if not, return ""

**Native result:** `char *`.

**Call shape [`PQoidStatus`](../db.lm2#L24345):**

```lm2
db\sql\postgresql_libpq\PQoidStatus(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3796)

Source: [fe-exec.c:3790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3790) · [libpq-fe.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L601)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoidStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1b8dba7f43977f57"></a>
## `PQoidValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `Oid`.

```c
extern Oid PQoidValue ( const PGresult * res )
```

new and improved

PQoidValue -
a perhaps preferable form of the above which just returns
an Oid type

**Native result:** `Oid`.

**Call shape [`PQoidValue`](../db.lm2#L24310):**

```lm2
db\sql\postgresql_libpq\PQoidValue(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3824)

Source: [fe-exec.c:3818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3818) · [libpq-fe.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L602)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoidValue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_659cd3481e2a06ac"></a>
## `PQoptions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQoptions ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQoptions`](../db.lm2#L24268):**

```lm2
db\sql\postgresql_libpq\PQoptions(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7573)

Source: [libpq-fe.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L406)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoptions](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6a20c39eea6ac8ad"></a>
## `PQparameterStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |
| `paramName` | `const_char_ptr` | Server run-time parameter name whose reported value is requested. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * PQparameterStatus ( const PGconn * conn , const char * paramName )
```

**Native result:** `const char *`.

**Call shape [`PQparameterStatus`](../db.lm2#L23522):**

```lm2
db\sql\postgresql_libpq\PQparameterStatus(input_conn input_paramName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7599)

Source: [libpq-fe.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L409)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQparameterStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8b8b260757aca338"></a>
## `PQparamtype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `param_num` | `int` | Zero-based parameter index in the prepared-statement description. † |

**LMX result type:** `Oid`.

```c
extern Oid PQparamtype ( const PGresult * res , int param_num )
```

PQparamtype: returns type Oid of the specified statement parameter.

**Native result:** `Oid`.

**Call shape [`PQparamtype`](../db.lm2#L23644):**

```lm2
db\sql\postgresql_libpq\PQparamtype(input_res input_param_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3957)

Source: [fe-exec.c:3953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3953) · [libpq-fe.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L608)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQparamtype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fe7ea39cdccb8474"></a>
## `PQpass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQpass ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQpass`](../db.lm2#L24273):**

```lm2
db\sql\postgresql_libpq\PQpass(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7494)

Source: [libpq-fe.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L401)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpass](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6e2d3baf67cf8618"></a>
## `PQping`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conninfo` | `const_char_ptr` | Connection specification containing PostgreSQL connection keywords or a connection URI. † |

**LMX result type:** `PGPing`.

```c
extern PGPing PQping ( const char * conninfo )
```

PQping

check server status, accepting parameters identical to PQconnectdb

**Native result:** `PGPing`.

**Call shape [`PQping`](../db.lm2#L22268):**

```lm2
db\sql\postgresql_libpq\PQping(input_conninfo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-836)

Source: [fe-connect.c:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L830) · [libpq-fe.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L562)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQping](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f7efc3a945203fa4"></a>
## `PQpingParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | NULL-terminated array of PostgreSQL connection-option names. † |
| `values` | `const_char_ptr_const_ptr` | Connection-option values parallel to the keywords array. † |
| `expand_dbname` | `int` | Whether the first dbname value may itself expand into a connection string or URI. † |

**LMX result type:** `PGPing`.

```c
extern PGPing PQpingParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

PQpingParams

check server status, accepting parameters identical to PQconnectdbParams

**Native result:** `PGPing`.

**Call shape [`PQpingParams`](../db.lm2#L22396):**

```lm2
db\sql\postgresql_libpq\PQpingParams(input_keywords input_values input_expand_dbname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-783)

Source: [fe-connect.c:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L777) · [libpq-fe.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L563)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpingParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a1726c6d25f486d3"></a>
## `PQpipelineStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `PGpipelineStatus`.

```c
extern PGpipelineStatus PQpipelineStatus ( const PGconn * conn )
```

**Native result:** `PGpipelineStatus`.

**Call shape [`PQpipelineStatus`](../db.lm2#L24180):**

```lm2
db\sql\postgresql_libpq\PQpipelineStatus(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7688)

Source: [libpq-fe.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L417)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpipelineStatus](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6eba9f66de093279"></a>
## `PQpipelineSync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQpipelineSync ( PGconn * conn )
```

PQpipelineSync Send a Sync message as part of a pipeline, and flush to server

**Native result:** `int`.

**Call shape [`PQpipelineSync`](../db.lm2#L23959):**

```lm2
db\sql\postgresql_libpq\PQpipelineSync(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3303)

Source: [fe-exec.c:3298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3298) · [libpq-fe.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L539)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_608f8b8d54740278"></a>
## `PQport`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQport ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQport`](../db.lm2#L24278):**

```lm2
db\sql\postgresql_libpq\PQport(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7547)

Source: [libpq-fe.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L404)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQport](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bc7928d0325a346f"></a>
## `PQprepare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmtName` | `const_char_ptr` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |
| `query` | `const_char_ptr` | SQL command text sent to PostgreSQL for preparation or execution. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramTypes` | `@const_Oid` | Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it. † |

**LMX result type:** `@PGresult`.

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

**Call shape [`PQprepare`](../db.lm2#L22949):**

```lm2
db\sql\postgresql_libpq\PQprepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2323)

Source: [fe-exec.c:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2311) · [libpq-fe.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L495)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprepare](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2014a73354f65f9c"></a>
## `PQprint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fout` | `@FILE` | output stream |
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `po` | `@const_PQprintOpt` | Formatting options for the query-result table, including headers, field separators, alignment and output style. † |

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

**Call shape [`PQprint`](../db.lm2#L22518):**

```lm2
db\sql\postgresql_libpq\PQprint(input_fout input_res input_po)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-print.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-69)

Source: [fe-print.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L55) · [libpq-fe.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L662) · [libpq-fe.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L664)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprint](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_de477fb6bc7fe76f"></a>
## `PQprintTuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `fout` | `@FILE` | output stream |
| `PrintAttNames` | `int` | print attribute names or not |
| `TerseOutput` | `int` | delimiter bars or not? |
| `colWidth` | `int` | width of column, if 0, use variable width |

```c
extern void PQprintTuples ( const PGresult * res , FILE * fout , int PrintAttNames , int TerseOutput , int colWidth )
```

**Native result:** `void`.

**Call shape [`PQprintTuples`](../db.lm2#L23730):**

```lm2
db\sql\postgresql_libpq\PQprintTuples(input_res input_fout input_PrintAttNames input_TerseOutput input_colWidth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-print.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-702)

Source: [libpq-fe.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L678) · [fe-print.c:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L704) · [fe-print.c:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L705) · [fe-print.c:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L706) · [fe-print.c:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L703)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1536917162c64970"></a>
## `PQprotocolVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQprotocolVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQprotocolVersion`](../db.lm2#L24225):**

```lm2
db\sql\postgresql_libpq\PQprotocolVersion(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7614)

Source: [libpq-fe.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L411)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprotocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dc07b41fde6a582f"></a>
## `PQputCopyData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `buffer` | `const_char_ptr` | Source bytes to send in the COPY stream. † |
| `nbytes` | `int` | Amount of data measured in bytes. † |

**LMX result type:** `int`.

```c
extern int PQputCopyData ( PGconn * conn , const char * buffer , int nbytes )
```

Routines for copy in/out

PQputCopyData - send some data to the backend during COPY IN or COPY BOTH

Returns 1 if successful, 0 if data could not be sent (only possible
in nonblock mode), or -1 if an error occurs.

**Native result:** `int`.

**Call shape [`PQputCopyData`](../db.lm2#L22964):**

```lm2
db\sql\postgresql_libpq\PQputCopyData(input_conn input_buffer input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2712)

Source: [fe-exec.c:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2705) · [libpq-fe.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L546) · [libpq-fe.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L547)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d8bd8e97a94ab97e"></a>
## `PQputCopyEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `errormsg` | `const_char_ptr` | Error message to report when aborting COPY; absence indicates normal completion. † |

**LMX result type:** `int`.

```c
extern int PQputCopyEnd ( PGconn * conn , const char * errormsg )
```

PQputCopyEnd - send EOF indication to the backend during COPY IN

After calling this, use PQgetResult() to check command completion status.

Returns 1 if successful, or -1 if an error occurs.

**Native result:** `int`.

**Call shape [`PQputCopyEnd`](../db.lm2#L22723):**

```lm2
db\sql\postgresql_libpq\PQputCopyEnd(input_conn input_errormsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2766)

Source: [fe-exec.c:2758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2758) · [libpq-fe.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L548)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputCopyEnd](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8c4e46202d2e9589"></a>
## `PQputline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `string` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `int`.

```c
extern int PQputline ( PGconn * conn , const char * string )
```

PQputline -- sends a string to the backend during COPY IN. Returns 0 if OK, EOF if not.

This is deprecated primarily because the return convention doesn't allow
caller to tell the difference between a hard error and a nonblock-mode
send failure.

**Native result:** `int`.

**Call shape [`PQputline`](../db.lm2#L22853):**

```lm2
db\sql\postgresql_libpq\PQputline(input_conn input_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2935)

Source: [fe-exec.c:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2926) · [libpq-fe.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L553)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bb0dc4c26c535b9a"></a>
## `PQputnbytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `buffer` | `const_char_ptr` | Source bytes to send in the COPY stream. † |
| `nbytes` | `int` | Amount of data measured in bytes. † |

**LMX result type:** `int`.

```c
extern int PQputnbytes ( PGconn * conn , const char * buffer , int nbytes )
```

PQputnbytes -- like PQputline, but buffer need not be null-terminated. Returns 0 if OK, EOF if not.

**Native result:** `int`.

**Call shape [`PQputnbytes`](../db.lm2#L22972):**

```lm2
db\sql\postgresql_libpq\PQputnbytes(input_conn input_buffer input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2945)

Source: [fe-exec.c:2940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2940) · [libpq-fe.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L555)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputnbytes](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a6ab7031e747b0a8"></a>
## `PQregisterEventProc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `proc` | `PGEventProc` | Registered libpq event callback identifying the application-specific event state. † |
| `name` | `const_char_ptr` | Diagnostic name of the registered libpq event handler. † |
| `passThrough` | `@` | Application context passed to the registered libpq event handler. † |

**LMX result type:** `int`.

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

**Call shape [`PQregisterEventProc`](../db.lm2#L22631):**

```lm2
db\sql\postgresql_libpq\PQregisterEventProc(input_conn input_proc input_name input_passThrough)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libpq-events.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-40)

Source: [libpq-events.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L21) · [libpq-events.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L71) · [libpq-events.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L72)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQregisterEventProc](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_972d55051d9c385c"></a>
## `PQregisterThreadLock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newhandler` | `pgthreadlock_t` | Application lock/unlock callback used by libpq for shared thread-sensitive facilities. † |

**LMX result type:** `pgthreadlock_t`.

```c
extern pgthreadlock_t PQregisterThreadLock ( pgthreadlock_t newhandler )
```

**Native result:** `pgthreadlock_t`.

**Call shape [`PQregisterThreadLock`](../db.lm2#L23817):**

```lm2
db\sql\postgresql_libpq\PQregisterThreadLock(input_newhandler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:8302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-8302)

Source: [libpq-fe.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L470)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_24f9f58d02f19d73"></a>
## `PQrequestCancel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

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

**Call shape [`PQrequestCancel`](../db.lm2#L23965):**

```lm2
db\sql\postgresql_libpq\PQrequestCancel(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-cancel.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-752)

Source: [fe-cancel.c:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L739) · [libpq-fe.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L395) · [libpq-fe.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L396)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQrequestCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_531a7731b7f2a7e5"></a>
## `PQresStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `status` | `ExecStatusType` | Query execution status code represented by ExecStatusType. † |

**LMX result type:** `@char`.

```c
extern char * PQresStatus ( ExecStatusType status )
```

**Native result:** `char *`.

**Call shape [`PQresStatus`](../db.lm2#L21979):**

```lm2
db\sql\postgresql_libpq\PQresStatus(input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3450)

Source: [libpq-fe.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L583)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2a5e68a16c1c201c"></a>
## `PQreset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

```c
extern void PQreset ( PGconn * conn )
```

Synchronous (blocking)

PQreset: resets the connection to the backend by closing the
existing connection and creating a new one.

**Native result:** `void`.

**Call shape [`PQreset`](../db.lm2#L24079):**

```lm2
db\sql\postgresql_libpq\PQreset(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:5321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5321)

Source: [fe-connect.c:5316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5316) · [libpq-fe.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L365) · [libpq-fe.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L366)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQreset](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c1e3bbf5e177a551"></a>
## `PQresetPoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQresetPoll ( PGconn * conn )
```

PQresetPoll: resets the connection to the backend closes the existing connection and makes a new one

**Native result:** `PostgresPollingStatusType`.

**Call shape [`PQresetPoll`](../db.lm2#L23896):**

```lm2
db\sql\postgresql_libpq\PQresetPoll(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:5373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5373)

Source: [fe-connect.c:5367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5367) · [libpq-fe.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L363)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresetPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fb6b9afa7f627f9e"></a>
## `PQresetStart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQresetStart ( PGconn * conn )
```

Asynchronous (non-blocking)

PQresetStart:
resets the connection to the backend
closes the existing connection and makes a new one
Returns 1 on success, 0 on failure.

**Native result:** `int`.

**Call shape [`PQresetStart`](../db.lm2#L23971):**

```lm2
db\sql\postgresql_libpq\PQresetStart(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:5354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5354)

Source: [fe-connect.c:5347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5347) · [libpq-fe.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L361) · [libpq-fe.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L362)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresetStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6599626b902f959a"></a>
## `PQresultAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `nBytes` | `size_t` | Number of bytes to allocate with the lifetime of the result object. † |

**LMX result type:** `@`.

```c
extern void * PQresultAlloc ( PGresult * res , size_t nBytes )
```

pqResultAlloc - exported routine to allocate local storage in a PGresult.

We force all such allocations to be maxaligned, since we don't know
whether the value might be binary.

**Native result:** `void *`.

**Call shape [`PQresultAlloc`](../db.lm2#L23466):**

```lm2
db\sql\postgresql_libpq\PQresultAlloc(input_res input_nBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-544)

Source: [fe-exec.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L537) · [libpq-fe.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L639)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultAlloc](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_086dd6fd63d07323"></a>
## `PQresultErrorField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `fieldcode` | `int` | PG_DIAG_* code selecting a particular server error-diagnostic field. † |

**LMX result type:** `@char`.

```c
extern char * PQresultErrorField ( const PGresult * res , int fieldcode )
```

**Native result:** `char *`.

**Call shape [`PQresultErrorField`](../db.lm2#L23632):**

```lm2
db\sql\postgresql_libpq\PQresultErrorField(input_res input_fieldcode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3497)

Source: [libpq-fe.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L588)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultErrorField](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d426753168b4a60d"></a>
## `PQresultErrorMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `@char`.

```c
extern char * PQresultErrorMessage ( const PGresult * res )
```

**Native result:** `char *`.

**Call shape [`PQresultErrorMessage`](../db.lm2#L24350):**

```lm2
db\sql\postgresql_libpq\PQresultErrorMessage(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3458)

Source: [libpq-fe.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L584)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f33a274741a4c5ab"></a>
## `PQresultInstanceData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `proc` | `PGEventProc` | Registered libpq event callback identifying the application-specific event state. † |

**LMX result type:** `@`.

```c
extern void * PQresultInstanceData ( const PGresult * result , PGEventProc proc )
```

Gets the PGresult instance data for the provided proc.

Obtain the "instance data", if any, for the event.

**Native result:** `void *`.

**Call shape [`PQresultInstanceData`](../db.lm2#L23535):**

```lm2
db\sql\postgresql_libpq\PQresultInstanceData(input_result input_proc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libpq-events.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-165)

Source: [libpq-events.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L161) · [libpq-events.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L84) · [libpq-events.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L85)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0c74532658c20014"></a>
## `PQresultMemorySize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `size_t`.

```c
extern size_t PQresultMemorySize ( const PGresult * res )
```

PQresultMemorySize - Returns total space allocated for the PGresult.

**Native result:** `size_t`.

**Call shape [`PQresultMemorySize`](../db.lm2#L24360):**

```lm2
db\sql\postgresql_libpq\PQresultMemorySize(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-669)

Source: [fe-exec.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L664) · [libpq-fe.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L640)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultMemorySize](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_25ba80f8b21d591c"></a>
## `PQresultSetInstanceData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `proc` | `PGEventProc` | Registered libpq event callback identifying the application-specific event state. † |
| `data` | `@` | Application state associated with this connection/result and the specified event callback. † |

**LMX result type:** `int`.

```c
extern int PQresultSetInstanceData ( PGresult * result , PGEventProc proc , void * data )
```

Sets the PGresult instance data for the provided proc to data.

Set some "instance data" for an event within a PGresult.
Returns nonzero on success, zero on failure.

**Native result:** `int`.

**Call shape [`PQresultSetInstanceData`](../db.lm2#L23417):**

```lm2
db\sql\postgresql_libpq\PQresultSetInstanceData(input_result input_proc input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libpq-events.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-142)

Source: [libpq-events.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L137) · [libpq-events.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L81) · [libpq-events.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L82)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultSetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7caee68362a66b3e"></a>
## `PQresultStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `ExecStatusType`.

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

**Call shape [`PQresultStatus`](../db.lm2#L24300):**

```lm2
db\sql\postgresql_libpq\PQresultStatus(input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3442)

Source: [fe-exec.c:3439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3439) · [libpq-fe.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L581) · [libpq-fe.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L582) · [testlibpq.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_db30008ed106c43f"></a>
## `PQresultVerboseErrorMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@const_PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `verbosity` | `PGVerbosity` | Detail level used when formatting PostgreSQL error messages. † |
| `show_context` | `PGContextVisibility` | Policy controlling inclusion of PostgreSQL error-context details. † |

**LMX result type:** `@char`.

```c
extern char * PQresultVerboseErrorMessage ( const PGresult * res , PGVerbosity verbosity , PGContextVisibility show_context )
```

**Native result:** `char *`.

**Call shape [`PQresultVerboseErrorMessage`](../db.lm2#L23549):**

```lm2
db\sql\postgresql_libpq\PQresultVerboseErrorMessage(input_res input_verbosity input_show_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3466)

Source: [libpq-fe.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L585)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultVerboseErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1574e6bb85dda079"></a>
## `PQsendClosePortal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `portal` | `const_char_ptr` | Server portal name identifying an active query execution/cursor. † |

**LMX result type:** `int`.

```c
extern int PQsendClosePortal ( PGconn * conn , const char * portal )
```

PQsendClosePortal Submit a Close Portal command, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendClosePortal`](../db.lm2#L22748):**

```lm2
db\sql\postgresql_libpq\PQsendClosePortal(input_conn input_portal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2586)

Source: [fe-exec.c:2578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2578) · [libpq-fe.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L620)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendClosePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_18d98ab5b962c8d6"></a>
## `PQsendClosePrepared`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmt` | `const_char_ptr` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |

**LMX result type:** `int`.

```c
extern int PQsendClosePrepared ( PGconn * conn , const char * stmt )
```

PQsendClosePrepared Submit a Close Statement command, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendClosePrepared`](../db.lm2#L22814):**

```lm2
db\sql\postgresql_libpq\PQsendClosePrepared(input_conn input_stmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2573)

Source: [fe-exec.c:2565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2565) · [libpq-fe.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L619)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendClosePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5769a7bbf6a50c23"></a>
## `PQsendDescribePortal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `portal` | `const_char_ptr` | Server portal name identifying an active query execution/cursor. † |

**LMX result type:** `int`.

```c
extern int PQsendDescribePortal ( PGconn * conn , const char * portal )
```

PQsendDescribePortal Submit a Describe Portal command, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendDescribePortal`](../db.lm2#L22756):**

```lm2
db\sql\postgresql_libpq\PQsendDescribePortal(input_conn input_portal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2521)

Source: [fe-exec.c:2513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2513) · [libpq-fe.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L614)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendDescribePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_45aaef07403f834e"></a>
## `PQsendDescribePrepared`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmt` | `const_char_ptr` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |

**LMX result type:** `int`.

```c
extern int PQsendDescribePrepared ( PGconn * conn , const char * stmt )
```

PQsendDescribePrepared Submit a Describe Statement command, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendDescribePrepared`](../db.lm2#L22822):**

```lm2
db\sql\postgresql_libpq\PQsendDescribePrepared(input_conn input_stmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2508)

Source: [fe-exec.c:2500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2500) · [libpq-fe.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L613)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendDescribePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dc3d7031404d37d9"></a>
## `PQsendFlushRequest`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsendFlushRequest ( PGconn * conn )
```

PQsendFlushRequest Send request for server to flush its buffer. Useful in pipeline mode when a sync point is not desired.

**Native result:** `int`.

**Call shape [`PQsendFlushRequest`](../db.lm2#L23978):**

```lm2
db\sql\postgresql_libpq\PQsendFlushRequest(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3402)

Source: [fe-exec.c:3396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3396) · [libpq-fe.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L540)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendFlushRequest](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_500ec2cf085a9f76"></a>
## `PQsendPipelineSync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsendPipelineSync ( PGconn * conn )
```

PQsendPipelineSync Send a Sync message as part of a pipeline, without flushing to server

**Native result:** `int`.

**Call shape [`PQsendPipelineSync`](../db.lm2#L23984):**

```lm2
db\sql\postgresql_libpq\PQsendPipelineSync(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3313)

Source: [fe-exec.c:3308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3308) · [libpq-fe.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L541)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendPipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f7b62e287666405b"></a>
## `PQsendPrepare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmtName` | `const_char_ptr` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |
| `query` | `const_char_ptr` | SQL command text sent to PostgreSQL for preparation or execution. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramTypes` | `@const_Oid` | Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it. † |

**LMX result type:** `int`.

```c
extern int PQsendPrepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

PQsendPrepare Submit a Parse message, but don't wait for it to finish

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendPrepare`](../db.lm2#L22931):**

```lm2
db\sql\postgresql_libpq\PQsendPrepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1553)

Source: [fe-exec.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1545) · [libpq-fe.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L518)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendPrepare](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_21d3c3e6b8fb80da"></a>
## `PQsendQuery`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `query` | `const_char_ptr` | SQL command text sent to PostgreSQL for preparation or execution. † |

**LMX result type:** `int`.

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

**Call shape [`PQsendQuery`](../db.lm2#L22789):**

```lm2
db\sql\postgresql_libpq\PQsendQuery(input_conn input_query)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1433)

Source: [fe-exec.c:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1422) · [libpq-fe.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L506) · [libpq-fe.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L509)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQuery](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f666e02076d960fb"></a>
## `PQsendQueryParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `command` | `const_char_ptr` | SQL command text sent to PostgreSQL for preparation or execution. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramTypes` | `@const_Oid` | Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it. † |
| `paramValues` | `const_char_ptr_const_ptr` | Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format. † |
| `paramLengths` | `const_int_ptr` | Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings. † |
| `paramFormats` | `const_int_ptr` | Per-parameter format codes: 0 for text and 1 for binary. † |
| `resultFormat` | `int` | Requested result-field format: 0 for text or 1 for binary. † |

**LMX result type:** `int`.

```c
extern int PQsendQueryParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQsendQueryParams Like PQsendQuery, but use extended query protocol so we can pass parameters

**Native result:** `int`.

**Call shape [`PQsendQueryParams`](../db.lm2#L23044):**

```lm2
db\sql\postgresql_libpq\PQsendQueryParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:1509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1509)

Source: [fe-exec.c:1504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1504) · [libpq-fe.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L510)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQueryParams](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_58f09a7b71f4a2ea"></a>
## `PQsendQueryPrepared`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmtName` | `const_char_ptr` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramValues` | `const_char_ptr_const_ptr` | Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format. † |
| `paramLengths` | `const_int_ptr` | Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings. † |
| `paramFormats` | `const_int_ptr` | Per-parameter format codes: 0 for text and 1 for binary. † |
| `resultFormat` | `int` | Requested result-field format: 0 for text or 1 for binary. † |

**LMX result type:** `int`.

```c
extern int PQsendQueryPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

PQsendQueryPrepared Like PQsendQuery, but execute a previously prepared statement, using extended query protocol so we can pass parameters

**Native result:** `int`.

**Call shape [`PQsendQueryPrepared`](../db.lm2#L22996):**

```lm2
db\sql\postgresql_libpq\PQsendQueryPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1650)

Source: [fe-exec.c:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1644) · [libpq-fe.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L521)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQueryPrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_49d20a699dab8821"></a>
## `PQserverVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQserverVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQserverVersion`](../db.lm2#L24230):**

```lm2
db\sql\postgresql_libpq\PQserverVersion(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7634)

Source: [libpq-fe.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L413)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQserverVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4862c38c91fee26c"></a>
## `PQsetAuthDataHook`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hook` | `PQauthDataHook_type` | Application hook supplying additional authentication data, such as OAuth credentials. † |

```c
extern void PQsetAuthDataHook ( PQauthDataHook_type hook )
```

**Native result:** `void`.

**Call shape [`PQsetAuthDataHook`](../db.lm2#L22138):**

```lm2
db\sql\postgresql_libpq\PQsetAuthDataHook(input_hook)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-auth.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1597)

Source: [libpq-fe.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L815)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_27d2dc7177d1c7fd"></a>
## `PQsetChunkedRowsMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `chunkSize` | `int` | Maximum number of result rows returned together in each chunk. † |

**LMX result type:** `int`.

```c
extern int PQsetChunkedRowsMode ( PGconn * conn , int chunkSize )
```

Select chunked results processing mode

**Native result:** `int`.

**Call shape [`PQsetChunkedRowsMode`](../db.lm2#L23130):**

```lm2
db\sql\postgresql_libpq\PQsetChunkedRowsMode(input_conn input_chunkSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1982)

Source: [fe-exec.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1978) · [libpq-fe.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L529)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetChunkedRowsMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c0ec5f7560a1f09c"></a>
## `PQsetClientEncoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `encoding` | `const_char_ptr` | Name of the character encoding to use between the client and server. † |

**LMX result type:** `int`.

```c
extern int PQsetClientEncoding ( PGconn * conn , const char * encoding )
```

**Native result:** `int`.

**Call shape [`PQsetClientEncoding`](../db.lm2#L22711):**

```lm2
db\sql\postgresql_libpq\PQsetClientEncoding(input_conn input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7742)

Source: [libpq-fe.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L422)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetClientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d6ef48a0451aaa70"></a>
## `PQsetErrorContextVisibility`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `show_context` | `PGContextVisibility` | Policy controlling inclusion of PostgreSQL error-context details. † |

**LMX result type:** `PGContextVisibility`.

```c
extern PGContextVisibility PQsetErrorContextVisibility ( PGconn * conn , PGContextVisibility show_context )
```

Set CONTEXT visibility for PQerrorMessage and PQresultErrorMessage

**Native result:** `PGContextVisibility`.

**Call shape [`PQsetErrorContextVisibility`](../db.lm2#L22614):**

```lm2
db\sql\postgresql_libpq\PQsetErrorContextVisibility(input_conn input_show_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7796)

Source: [libpq-fe.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L449) · [libpq-fe.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L450)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetErrorContextVisibility](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_07be57f94f2e4840"></a>
## `PQsetErrorVerbosity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `verbosity` | `PGVerbosity` | Detail level used when formatting PostgreSQL error messages. † |

**LMX result type:** `PGVerbosity`.

```c
extern PGVerbosity PQsetErrorVerbosity ( PGconn * conn , PGVerbosity verbosity )
```

Set verbosity for PQerrorMessage and PQresultErrorMessage

**Native result:** `PGVerbosity`.

**Call shape [`PQsetErrorVerbosity`](../db.lm2#L22659):**

```lm2
db\sql\postgresql_libpq\PQsetErrorVerbosity(input_conn input_verbosity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7784)

Source: [libpq-fe.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L446) · [libpq-fe.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L447)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetErrorVerbosity](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dae8f0e0d686e8d4"></a>
## `PQsetInstanceData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `proc` | `PGEventProc` | Registered libpq event callback identifying the application-specific event state. † |
| `data` | `@` | Application state associated with this connection/result and the specified event callback. † |

**LMX result type:** `int`.

```c
extern int PQsetInstanceData ( PGconn * conn , PGEventProc proc , void * data )
```

Sets the PGconn instance data for the provided proc to data.

Set some "instance data" for an event within a PGconn.
Returns nonzero on success, zero on failure.

**Native result:** `int`.

**Call shape [`PQsetInstanceData`](../db.lm2#L22646):**

```lm2
db\sql\postgresql_libpq\PQsetInstanceData(input_conn input_proc input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libpq-events.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-98)

Source: [libpq-events.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L93) · [libpq-events.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L75) · [libpq-events.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9d0efff01db42379"></a>
## `PQsetNoticeProcessor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `proc` | `PQnoticeProcessor` | Application callback receiving PostgreSQL notices as text or a structured result. † |
| `arg` | `@` | Application context passed to the notice callback. † |

**LMX result type:** `PQnoticeProcessor`.

```c
extern PQnoticeProcessor PQsetNoticeProcessor ( PGconn * conn , PQnoticeProcessor proc , void * arg )
```

**Native result:** `PQnoticeProcessor`.

**Call shape [`PQsetNoticeProcessor`](../db.lm2#L22673):**

```lm2
db\sql\postgresql_libpq\PQsetNoticeProcessor(input_conn input_proc input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7825)

Source: [libpq-fe.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L457)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetNoticeProcessor](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7052b33d44523309"></a>
## `PQsetNoticeReceiver`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `proc` | `PQnoticeReceiver` | Application callback receiving PostgreSQL notices as text or a structured result. † |
| `arg` | `@` | Application context passed to the notice callback. † |

**LMX result type:** `PQnoticeReceiver`.

```c
extern PQnoticeReceiver PQsetNoticeReceiver ( PGconn * conn , PQnoticeReceiver proc , void * arg )
```

Override default notice handling routines

**Native result:** `PQnoticeReceiver`.

**Call shape [`PQsetNoticeReceiver`](../db.lm2#L22688):**

```lm2
db\sql\postgresql_libpq\PQsetNoticeReceiver(input_conn input_proc input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7808)

Source: [libpq-fe.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L453) · [libpq-fe.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L454)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetNoticeReceiver](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7d50885762e6316c"></a>
## `PQsetResultAttrs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `numAttributes` | `int` | Number of column descriptors supplied for the result. † |
| `attDescs` | `@PGresAttDesc` | Result-column descriptors carrying names, table/type identifiers, sizes and formats. † |

**LMX result type:** `int`.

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

**Call shape [`PQsetResultAttrs`](../db.lm2#L23453):**

```lm2
db\sql\postgresql_libpq\PQsetResultAttrs(input_res input_numAttributes input_attDescs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-250)

Source: [fe-exec.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L240) · [libpq-fe.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L638)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetResultAttrs](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_841abab3e29dbefb"></a>
## `PQsetSSLKeyPassHook_OpenSSL`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hook` | `PQsslKeyPassHook_OpenSSL_type` | Application hook providing the passphrase for an encrypted TLS private key. † |

```c
extern void PQsetSSLKeyPassHook_OpenSSL ( PQsslKeyPassHook_OpenSSL_type hook )
```

**Native result:** `void`.

**Call shape [`PQsetSSLKeyPassHook_OpenSSL`](../db.lm2#L22187):**

```lm2
db\sql\postgresql_libpq\PQsetSSLKeyPassHook_OpenSSL(input_hook)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fe-secure-openssl.c:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1960) · [fe-secure.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-491)

Source: [libpq-fe.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L830)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_08731f9fe29d51bf"></a>
## `PQsetSingleRowMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsetSingleRowMode ( PGconn * conn )
```

Select row-by-row processing mode

**Native result:** `int`.

**Call shape [`PQsetSingleRowMode`](../db.lm2#L23990):**

```lm2
db\sql\postgresql_libpq\PQsetSingleRowMode(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1965)

Source: [fe-exec.c:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1961) · [libpq-fe.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L528)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetSingleRowMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1c5cd23286110e49"></a>
## `PQsetTraceFlags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `flags` | `int` | Bit mask selecting which result contents to copy or which protocol trace details to include, as specified by this operation. † |

```c
extern void PQsetTraceFlags ( PGconn * conn , int flags )
```

redact portions of some messages, for testing frameworks

Set flags for current tracing session

**Native result:** `void`.

**Call shape [`PQsetTraceFlags`](../db.lm2#L23172):**

```lm2
db\sql\postgresql_libpq\PQsetTraceFlags(input_conn input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-trace.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-64)

Source: [fe-trace.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L62) · [libpq-fe.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L479) · [libpq-fe.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L481)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetTraceFlags](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_07cb86e3c1e643f5"></a>
## `PQsetdbLogin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pghost` | `const_char_ptr` | PostgreSQL server host name, address or Unix-domain socket directory. † |
| `pgport` | `const_char_ptr` | Server port number expressed as text. † |
| `pgoptions` | `const_char_ptr` | Server command-line options supplied when opening the PostgreSQL session. † |
| `pgtty` | `const_char_ptr` | Legacy tty connection parameter retained for API compatibility. † |
| `dbName` | `const_char_ptr` | Name of the PostgreSQL database to connect to. † |
| `login` | `const_char_ptr` | PostgreSQL role/user name used for authentication or password processing. † |
| `pwd` | `const_char_ptr` | Password used to authenticate the PostgreSQL connection. † |

**LMX result type:** `@PGconn`.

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

**Call shape [`PQsetdbLogin`](../db.lm2#L22328):**

```lm2
db\sql\postgresql_libpq\PQsetdbLogin(input_pghost input_pgport input_pgoptions input_pgtty input_dbName input_login input_pwd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2231)

Source: [fe-connect.c:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2218) · [libpq-fe.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L334)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetdbLogin](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e2ff0b29dce9a641"></a>
## `PQsetnonblocking`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `arg` | `int` | Whether to place the libpq connection in nonblocking mode. † |

**LMX result type:** `int`.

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

**Call shape [`PQsetnonblocking`](../db.lm2#L23118):**

```lm2
db\sql\postgresql_libpq\PQsetnonblocking(input_conn input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:3975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3975)

Source: [fe-exec.c:3968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3968) · [libpq-fe.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L558) · [libpq-fe.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L559)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a60a9700a3175403"></a>
## `PQsetvalue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `tup_num` | `int` | Zero-based row index in the query result. † |
| `field_num` | `int` | Zero-based column index in the query result. † |
| `value` | `@char` | New contents of the selected result cell; NULL denotes SQL NULL. † |
| `len` | `int` | Length in bytes of the supplied result-cell contents. † |

**LMX result type:** `int`.

```c
extern int PQsetvalue ( PGresult * res , int tup_num , int field_num , char * value , int len )
```

Sets the value for a tuple field. The tup_num must be less than or equal to PQntuples(res). If it is equal, a new tuple is created and added to the result. Returns a non-zero value for success and zero for failure. (On failure, we report the specific problem via pqInternalNotice.)

**Native result:** `int`.

**Call shape [`PQsetvalue`](../db.lm2#L23438):**

```lm2
db\sql\postgresql_libpq\PQsetvalue(input_res input_tup_num input_field_num input_value input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-453)

Source: [fe-exec.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L445) · [libpq-fe.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L641)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetvalue](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0973d5d1bdfcd4a4"></a>
## `PQsocket`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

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

**Call shape [`PQsocket`](../db.lm2#L24238):**

```lm2
db\sql\postgresql_libpq\PQsocket(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7670)

Source: [fe-connect.c:7660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7660) · [libpq-fe.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L415) · [testlibpq2.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq2.c#L117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsocket](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7c0046fbe1bb1c37"></a>
## `PQsocketPoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | Connection socket whose readiness is checked. † |
| `forRead` | `int` | Whether to wait for readable socket data. † |
| `forWrite` | `int` | Whether to wait for socket write readiness. † |
| `end_time` | `pg_usec_time_t` | Absolute timeout in the microsecond time representation returned by PQgetCurrentTimeUSec. † |

**LMX result type:** `int`.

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

**Call shape [`PQsocketPoll`](../db.lm2#L22504):**

```lm2
db\sql\postgresql_libpq\PQsocketPoll(input_sock input_forRead input_forWrite input_end_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-misc.c:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1285)

Source: [fe-misc.c:1273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1273) · [libpq-fe.h:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L711) · [libpq-fe.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L712)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsocketPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e13bce1f165db1d9"></a>
## `PQsslAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `attribute_name` | `const_char_ptr` | Name of the TLS connection attribute to retrieve. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * PQsslAttribute ( PGconn * conn , const char * attribute_name )
```

**Native result:** `const char *`.

**Call shape [`PQsslAttribute`](../db.lm2#L22700):**

```lm2
db\sql\postgresql_libpq\PQsslAttribute(input_conn input_attribute_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fe-secure-openssl.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1703) · [fe-secure.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-464)

Source: [libpq-fe.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L427)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslAttribute](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_168a90da81afb603"></a>
## `PQsslAttributeNames`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `const_char_ptr_const_ptr`.

```c
extern const char * const * PQsslAttributeNames ( PGconn * conn )
```

**Native result:** `const char * const *`.

**Call shape [`PQsslAttributeNames`](../db.lm2#L23905):**

```lm2
db\sql\postgresql_libpq\PQsslAttributeNames(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fe-secure-openssl.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1676) · [fe-secure.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-470)

Source: [libpq-fe.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslAttributeNames](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6437f8275ec19391"></a>
## `PQsslInUse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsslInUse ( PGconn * conn )
```

SSL information functions

**Native result:** `int`.

**Call shape [`PQsslInUse`](../db.lm2#L23996):**

```lm2
db\sql\postgresql_libpq\PQsslInUse(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-secure.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-103)

Source: [libpq-fe.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L424) · [libpq-fe.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L425)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslInUse](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ebbc602c948bdeef"></a>
## `PQsslStruct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `struct_name` | `const_char_ptr` | TLS implementation name selecting the backend-specific connection structure. † |

**LMX result type:** `@`.

```c
extern void * PQsslStruct ( PGconn * conn , const char * struct_name )
```

**Native result:** `void *`.

**Call shape [`PQsslStruct`](../db.lm2#L22864):**

```lm2
db\sql\postgresql_libpq\PQsslStruct(input_conn input_struct_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fe-secure-openssl.c:1666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1666) · [fe-secure.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-458)

Source: [libpq-fe.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L426)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslStruct](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9b2050117e282cc1"></a>
## `PQstatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `ConnStatusType`.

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

**Call shape [`PQstatus`](../db.lm2#L24162):**

```lm2
db\sql\postgresql_libpq\PQstatus(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7581)

Source: [libpq-fe.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L407) · [testlibpq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQstatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9c441e6a6aa680d9"></a>
## `PQtrace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `debug_port` | `@FILE` | C file stream used by the operation. † |

```c
extern void PQtrace ( PGconn * conn , FILE * debug_port )
```

=== in fe-trace.c ===

Enable tracing

**Native result:** `void`.

**Call shape [`PQtrace`](../db.lm2#L23318):**

```lm2
db\sql\postgresql_libpq\PQtrace(input_conn input_debug_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-trace.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-35)

Source: [fe-trace.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L33) · [libpq-fe.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L472) · [libpq-fe.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L473)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQtrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_aaca8b2eac1f832c"></a>
## `PQtransactionStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `PGTransactionStatusType`.

```c
extern PGTransactionStatusType PQtransactionStatus ( const PGconn * conn )
```

**Native result:** `PGTransactionStatusType`.

**Call shape [`PQtransactionStatus`](../db.lm2#L24171):**

```lm2
db\sql\postgresql_libpq\PQtransactionStatus(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7589)

Source: [libpq-fe.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQtransactionStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_accd3a7c7c3ee010"></a>
## `PQtty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQtty ( const PGconn * conn )
```

No longer does anything, but the function remains for API backwards compatibility.

**Native result:** `char *`.

**Call shape [`PQtty`](../db.lm2#L24284):**

```lm2
db\sql\postgresql_libpq\PQtty(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7565)

Source: [fe-connect.c:7560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7560) · [libpq-fe.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L405)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQtty](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6336daac7f012c89"></a>
## `PQunescapeBytea`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strtext` | `const_uchar_ptr` | SQL bytea text representation to decode into raw bytes. † |
| `retbuflen` | `@size_t` | Receives the number of decoded binary bytes. † |

**LMX result type:** `@uchar`.

```c
extern unsigned char * PQunescapeBytea ( const unsigned char * strtext , size_t * retbuflen )
```

PQunescapeBytea - converts the null terminated string representation of a bytea, strtext, into binary, filling a buffer. It returns a pointer to the buffer (or NULL on error), and the size of the buffer in retbuflen. The pointer may subsequently be used as an argument to the function PQfreemem.

The following transformations are made:
\\	 == ASCII 92 == \
== a byte whose value = ooo (ooo is an octal number)
== x (x is any character not matched by the above transformations)

**Native result:** `unsigned char *`.

**Call shape [`PQunescapeBytea`](../db.lm2#L22473):**

```lm2
db\sql\postgresql_libpq\PQunescapeBytea(input_strtext input_retbuflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-exec.c:4631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4631)

Source: [fe-exec.c:4618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4618) · [libpq-fe.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L652)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQunescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b020f1a8a3c32deb"></a>
## `PQuntrace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

```c
extern void PQuntrace ( PGconn * conn )
```

Disable tracing

**Native result:** `void`.

**Call shape [`PQuntrace`](../db.lm2#L24085):**

```lm2
db\sql\postgresql_libpq\PQuntrace(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-trace.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-49)

Source: [fe-trace.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L47) · [libpq-fe.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L474)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQuntrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d1d4ae74e15e059b"></a>
## `PQuser`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@const_PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQuser ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQuser`](../db.lm2#L24289):**

```lm2
db\sql\postgresql_libpq\PQuser(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-connect.c:7486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7486)

Source: [libpq-fe.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L400)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQuser](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b73d4797df732f6b"></a>
## `lo_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |

**LMX result type:** `int`.

```c
extern int lo_close ( PGconn * conn , int fd )
```

lo_close closes an existing large object

returns 0 upon success
returns -1 upon failure.

**Native result:** `int`.

**Call shape [`lo_close`](../db.lm2#L23142):**

```lm2
db\sql\postgresql_libpq\lo_close(input_conn input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-96)

Source: [fe-lobj.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L88) · [libpq-fe.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L690)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5d119dfa6bd9dafe"></a>
## `lo_creat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `mode` | `int` | Large-object access flags selecting read and/or write access. † |

**LMX result type:** `Oid`.

```c
extern Oid lo_creat ( PGconn * conn , int mode )
```

lo_creat create a new large object the mode is ignored (once upon a time it had a use)

returns the oid of the large object created or
InvalidOid upon failure

**Native result:** `Oid`.

**Call shape [`lo_creat`](../db.lm2#L23184):**

```lm2
db\sql\postgresql_libpq\lo_creat(input_conn input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-438)

Source: [fe-lobj.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L429) · [libpq-fe.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L695)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_be672b335b628e40"></a>
## `lo_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |

**LMX result type:** `Oid`.

```c
extern Oid lo_create ( PGconn * conn , Oid lobjId )
```

lo_create create a new large object if lobjId isn't InvalidOid, it specifies the OID to (attempt to) create

returns the oid of the large object created or
InvalidOid upon failure

**Native result:** `Oid`.

**Call shape [`lo_create`](../db.lm2#L22559):**

```lm2
db\sql\postgresql_libpq\lo_create(input_conn input_lobjId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-474)

Source: [fe-lobj.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L465) · [libpq-fe.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L696)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f215e8ad605065c6"></a>
## `lo_export`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
extern int lo_export ( PGconn * conn , Oid lobjId , const char * filename )
```

lo_export - exports an (inversion) large object. returns -1 upon failure, 1 if OK

**Native result:** `int`.

**Call shape [`lo_export`](../db.lm2#L22586):**

```lm2
db\sql\postgresql_libpq\lo_export(input_conn input_lobjId input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-748)

Source: [fe-lobj.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L742) · [libpq-fe.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L704)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1caf7baff5337260"></a>
## `lo_import`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `Oid`.

```c
extern Oid lo_import ( PGconn * conn , const char * filename )
```

lo_import - imports a file as an (inversion) large object.

returns the oid of that object upon success,
returns InvalidOid upon failure

**Native result:** `Oid`.

**Call shape [`lo_import`](../db.lm2#L22735):**

```lm2
db\sql\postgresql_libpq\lo_import(input_conn input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-626)

Source: [fe-lobj.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L617) · [libpq-fe.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L702)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6890e9f26bc40f9e"></a>
## `lo_import_with_oid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |

**LMX result type:** `Oid`.

```c
extern Oid lo_import_with_oid ( PGconn * conn , const char * filename , Oid lobjId )
```

lo_import_with_oid - imports a file as an (inversion) large object. large object id can be specified.

returns the oid of that object upon success,
returns InvalidOid upon failure

**Native result:** `Oid`.

**Call shape [`lo_import_with_oid`](../db.lm2#L22879):**

```lm2
db\sql\postgresql_libpq\lo_import_with_oid(input_conn input_filename input_lobjId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-641)

Source: [fe-lobj.c:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L631) · [libpq-fe.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L703)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_be303b7b603bdd67"></a>
## `lo_lseek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |
| `offset` | `int` | Byte displacement for repositioning the large-object cursor. † |
| `whence` | `int` | Reference point for the byte displacement: beginning, current position or end. † |

**LMX result type:** `int`.

```c
extern int lo_lseek ( PGconn * conn , int fd , int offset , int whence )
```

lo_lseek change the current read or write location on a large object

**Native result:** `int`.

**Call shape [`lo_lseek`](../db.lm2#L23250):**

```lm2
db\sql\postgresql_libpq\lo_lseek(input_conn input_fd input_offset input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-344)

Source: [fe-lobj.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L339) · [libpq-fe.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L693)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_cf15bec7a2e71bb0"></a>
## `lo_lseek64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |
| `offset` | `int64_t` | Byte displacement for repositioning the large-object cursor. † |
| `whence` | `int` | Reference point for the byte displacement: beginning, current position or end. † |

**LMX result type:** `int64_t`.

```c
extern int64_t lo_lseek64 ( PGconn * conn , int fd , int64_t offset , int whence )
```

lo_lseek64 change the current read or write location on a large object

**Native result:** `int64_t`.

**Call shape [`lo_lseek64`](../db.lm2#L23233):**

```lm2
db\sql\postgresql_libpq\lo_lseek64(input_conn input_fd input_offset input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-385)

Source: [fe-lobj.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L380) · [libpq-fe.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L694)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e564f94d327dea04"></a>
## `lo_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |
| `mode` | `int` | Large-object access flags selecting read and/or write access. † |

**LMX result type:** `int`.

```c
extern int lo_open ( PGconn * conn , Oid lobjId , int mode )
```

Large-object access routines

lo_open
opens an existing large object

returns the file descriptor for use in later lo_* calls
return -1 upon failure.

**Native result:** `int`.

**Call shape [`lo_open`](../db.lm2#L22601):**

```lm2
db\sql\postgresql_libpq\lo_open(input_conn input_lobjId input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-57)

Source: [fe-lobj.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L49) · [libpq-fe.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L688) · [libpq-fe.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L689)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_20788dcc76eaf198"></a>
## `lo_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |
| `buf` | `@char` | Destination for bytes read from the large object. † |
| `len` | `size_t` | Maximum number of bytes to transfer in this large-object read/write operation. † |

**LMX result type:** `int`.

```c
extern int lo_read ( PGconn * conn , int fd , char * buf , size_t len )
```

lo_read read len bytes of the large object into buf

returns the number of bytes read, or -1 on failure.
the CALLER must have allocated enough space to hold the result returned

**Native result:** `int`.

**Call shape [`lo_read`](../db.lm2#L23267):**

```lm2
db\sql\postgresql_libpq\lo_read(input_conn input_fd input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-245)

Source: [fe-lobj.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L236) · [libpq-fe.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L691)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_41757a893ccf2860"></a>
## `lo_tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |

**LMX result type:** `int`.

```c
extern int lo_tell ( PGconn * conn , int fd )
```

lo_tell returns the current seek location of the large object

**Native result:** `int`.

**Call shape [`lo_tell`](../db.lm2#L23149):**

```lm2
db\sql\postgresql_libpq\lo_tell(input_conn input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-515)

Source: [fe-lobj.c:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L510) · [libpq-fe.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L697)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_94e9269a9d49e41e"></a>
## `lo_tell64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |

**LMX result type:** `int64_t`.

```c
extern int64_t lo_tell64 ( PGconn * conn , int fd )
```

lo_tell64 returns the current seek location of the large object

**Native result:** `int64_t`.

**Call shape [`lo_tell64`](../db.lm2#L23161):**

```lm2
db\sql\postgresql_libpq\lo_tell64(input_conn input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-548)

Source: [fe-lobj.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L543) · [libpq-fe.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L698)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b63d35d389fbf0a3"></a>
## `lo_truncate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |
| `len` | `size_t` | New large-object length in bytes. † |

**LMX result type:** `int`.

```c
extern int lo_truncate ( PGconn * conn , int fd , size_t len )
```

lo_truncate truncates an existing large object to the given size

returns 0 upon success
returns -1 upon failure

**Native result:** `int`.

**Call shape [`lo_truncate`](../db.lm2#L23306):**

```lm2
db\sql\postgresql_libpq\lo_truncate(input_conn input_fd input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-131)

Source: [fe-lobj.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L123) · [libpq-fe.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L699)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4e08eab15b69b572"></a>
## `lo_truncate64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |
| `len` | `int64_t` | New large-object length in bytes. † |

**LMX result type:** `int`.

```c
extern int lo_truncate64 ( PGconn * conn , int fd , int64_t len )
```

lo_truncate64 truncates an existing large object to the given size

returns 0 upon success
returns -1 upon failure

**Native result:** `int`.

**Call shape [`lo_truncate64`](../db.lm2#L23216):**

```lm2
db\sql\postgresql_libpq\lo_truncate64(input_conn input_fd input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-195)

Source: [fe-lobj.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L187) · [libpq-fe.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L700)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a2ba3fefd354c8f1"></a>
## `lo_unlink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |

**LMX result type:** `int`.

```c
extern int lo_unlink ( PGconn * conn , Oid lobjId )
```

lo_unlink delete a file

**Native result:** `int`.

**Call shape [`lo_unlink`](../db.lm2#L22571):**

```lm2
db\sql\postgresql_libpq\lo_unlink(input_conn input_lobjId)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-589)

Source: [fe-lobj.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L583) · [libpq-fe.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L701)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5ee0d41b18ff9158"></a>
## `lo_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |
| `buf` | `const_char_ptr` | Source bytes to write to the large object. † |
| `len` | `size_t` | Maximum number of bytes to transfer in this large-object read/write operation. † |

**LMX result type:** `int`.

```c
extern int lo_write ( PGconn * conn , int fd , const char * buf , size_t len )
```

lo_write write len bytes of buf into the large object fd

returns the number of bytes written, or -1 on failure.

**Native result:** `int`.

**Call shape [`lo_write`](../db.lm2#L23201):**

```lm2
db\sql\postgresql_libpq\lo_write(input_conn input_fd input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fe-lobj.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-295)

Source: [fe-lobj.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L288) · [libpq-fe.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L692)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b00b64568a124534"></a>
## `pg_char_to_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | Character-encoding name to resolve to a PostgreSQL encoding identifier. † |

**LMX result type:** `int`.

```c
extern int pg_char_to_encoding ( const char * name )
```

=== in encnames.c ===

Search encoding by encoding name

Returns encoding ID, or -1 if not recognized

**Native result:** `int`.

**Call shape [`pg_char_to_encoding`](../db.lm2#L22294):**

```lm2
db\sql\postgresql_libpq\pg_char_to_encoding(input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encnames.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-552)

Source: [encnames.c:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/common/encnames.c#L546) · [libpq-fe.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L819) · [libpq-fe.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L821)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8efc0e1eb3dfa629"></a>
## `pg_encoding_to_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * pg_encoding_to_char ( int encoding )
```

**Native result:** `const char *`.

**Call shape [`pg_encoding_to_char`](../db.lm2#L22367):**

```lm2
db\sql\postgresql_libpq\pg_encoding_to_char(input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encnames.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-590)

Source: [libpq-fe.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L822)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3db551cead9666fa"></a>
## `pg_valid_server_encoding_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `int`.

```c
extern int pg_valid_server_encoding_id ( int encoding )
```

**Native result:** `int`.

**Call shape [`pg_valid_server_encoding_id`](../db.lm2#L22358):**

```lm2
db\sql\postgresql_libpq\pg_valid_server_encoding_id(input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encnames.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-516)

Source: [libpq-fe.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L823)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)
