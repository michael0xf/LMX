# postgresql:postgresql-libpq — method reference

Pinned source version: `18.7`. License: PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

<a id="example"></a>
## LMX example · `PQmblen`

A C string begins with the euro sign. Specify PostgreSQL encoding `PG_UTF8` (number 6) to measure its first character.

```lm2
FirstCharacter:
    const: @char: text
    return: int
    run:
        int: encoding := 6
        return: db\sql\postgresql_libpq\PQmblen(text encoding)
```

The euro sign occupies 3 bytes. Advance that far in a valid string to reach the next character.

[`PQmblen`](#method-capi_167abcbd36f69441)

## Practical examples

- [Validate PostgreSQL connection settings locally](#scenario-more_data_libpq_conninfo)

## Function examples

[`PQfullProtocolVersion`](#worked-capi_020b185303706717) · [`PQinitSSL`](#worked-capi_6c1fe25e5e449290) · [`PQnotifies`](#worked-capi_1c54b57dc0028e9e) · [`PQresultMemorySize`](#worked-capi_0c74532658c20014)

[`PQsendClosePortal`](#worked-capi_1574e6bb85dda079) · [`PQsendDescribePortal`](#worked-capi_5769a7bbf6a50c23) · [`PQsendQuery`](#worked-capi_21d3c3e6b8fb80da) · [`lo_tell`](#worked-capi_41757a893ccf2860)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_5107febc49b524a0"></a>
## `PQbackendPID`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQbackendPID ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQbackendPID`](../db.lm2#L24426):**

```lm2
db\sql\postgresql_libpq\PQbackendPID(input_conn)
```

**C implementation:** [fe-connect.c:7680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7680)

Source: [libpq-fe.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-416) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQbackendPID](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f8a2286951973cb0"></a>
## `PQbinaryTuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `int`.

```c
extern int PQbinaryTuples ( const PGresult * res )
```

**Native result:** `int`.

**Call shape [`PQbinaryTuples`](../db.lm2#L24556):**

```lm2
db\sql\postgresql_libpq\PQbinaryTuples(input_res)
```

**C implementation:** [fe-exec.c:3528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3528)

Source: [libpq-fe.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-591) · [LMX adapter: db.lm2:24551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24551)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQbinaryTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa9c4e69f0a819e8"></a>
## `PQcancel`

deprecated version of PQcancelBlocking, but one which is signal-safe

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

**Native result:** `int`.

**Call shape [`PQcancel`](../db.lm2#L22768):**

```lm2
db\sql\postgresql_libpq\PQcancel(input_cancel input_errbuf input_errbufsize)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-cancel.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-548)

Source: [fe-cancel.c:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-527) · [libpq-fe.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-392) · [LMX adapter: db.lm2:22758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22758) · [libpq-fe.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-393) · [LMX adapter: db.lm2:22758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22758)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_70eae5f8c63379e6"></a>
## `PQcancelBlocking`

issue a blocking cancel request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `int`.

```c
extern int PQcancelBlocking ( PGcancelConn * cancelConn )
```

**Native result:** `int`.

**Call shape [`PQcancelBlocking`](../db.lm2#L24095):**

```lm2
db\sql\postgresql_libpq\PQcancelBlocking(input_cancelConn)
```

<details>
<summary>Details from the library documentation</summary>

PQcancelBlocking

Send a cancellation request in a blocking fashion.
Returns 1 if successful 0 if not.

</details>

**C implementation:** [fe-cancel.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-190)

Source: [fe-cancel.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-183) · [libpq-fe.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-374) · [LMX adapter: db.lm2:24089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24089) · [libpq-fe.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-375) · [LMX adapter: db.lm2:24089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24089)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelBlocking](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9f97df9e67db915e"></a>
## `PQcancelCreate`

Create a PGcancelConn that's used to cancel a query on the given PGconn

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PGcancelConn`.

```c
extern PGcancelConn * PQcancelCreate ( PGconn * conn )
```

**Native result:** `PGcancelConn *`.

**Call shape [`PQcancelCreate`](../db.lm2#L24270):**

```lm2
db\sql\postgresql_libpq\PQcancelCreate(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

PQcancelCreate

Create and return a PGcancelConn, which can be used to securely cancel a
query on the given connection.

This requires either following the non-blocking flow through
PQcancelStart() and PQcancelPoll(), or the blocking PQcancelBlocking().

</details>

**C implementation:** [fe-cancel.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-68)

Source: [fe-cancel.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-58) · [libpq-fe.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-368) · [LMX adapter: db.lm2:24264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24264) · [libpq-fe.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-369) · [LMX adapter: db.lm2:24264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelCreate](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c6fb27c4eff24317"></a>
## `PQcancelErrorMessage`

PQcancelErrorMessage

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `const: @PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `@char`.

```c
extern char * PQcancelErrorMessage ( const PGcancelConn * cancelConn )
```

**Native result:** `char *`.

**Call shape [`PQcancelErrorMessage`](../db.lm2#L24389):**

```lm2
db\sql\postgresql_libpq\PQcancelErrorMessage(input_cancelConn)
```

<details>
<summary>Details from the library documentation</summary>

Returns the error message most recently generated by an operation on the
cancel connection.

</details>

**C implementation:** [fe-cancel.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-325)

Source: [fe-cancel.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-318) · [libpq-fe.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-381) · [LMX adapter: db.lm2:24383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24383)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelErrorMessage](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3e0829bd7543e63f"></a>
## `PQcancelFinish`

PQcancelFinish

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

```c
extern void PQcancelFinish ( PGcancelConn * cancelConn )
```

**Native result:** `void`.

**Call shape [`PQcancelFinish`](../db.lm2#L24110):**

```lm2
db\sql\postgresql_libpq\PQcancelFinish(input_cancelConn)
```

<details>
<summary>Details from the library documentation</summary>

Closes and frees the cancel connection.

</details>

**C implementation:** [fe-cancel.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-353)

Source: [fe-cancel.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-347) · [libpq-fe.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-383) · [LMX adapter: db.lm2:24105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelFinish](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8994332913ba2743"></a>
## `PQcancelPoll`

poll a non-blocking cancel request

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQcancelPoll ( PGcancelConn * cancelConn )
```

**Native result:** `PostgresPollingStatusType`.

**Call shape [`PQcancelPoll`](../db.lm2#L24085):**

```lm2
db\sql\postgresql_libpq\PQcancelPoll(input_cancelConn)
```

<details>
<summary>Details from the library documentation</summary>

PQcancelPoll

Poll a cancel connection. For usage details see PQconnectPoll.

</details>

**C implementation:** [fe-cancel.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-226)

Source: [fe-cancel.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-220) · [libpq-fe.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-377) · [LMX adapter: db.lm2:24079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24079) · [libpq-fe.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-378) · [LMX adapter: db.lm2:24079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24079)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelPoll](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_607ebb38b6676160"></a>
## `PQcancelReset`

PQcancelReset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

```c
extern void PQcancelReset ( PGcancelConn * cancelConn )
```

**Native result:** `void`.

**Call shape [`PQcancelReset`](../db.lm2#L24116):**

```lm2
db\sql\postgresql_libpq\PQcancelReset(input_cancelConn)
```

<details>
<summary>Details from the library documentation</summary>

Resets the cancel connection, so it can be reused to send a new cancel
request.

</details>

**C implementation:** [fe-cancel.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-337)

Source: [fe-cancel.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-330) · [libpq-fe.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-382) · [LMX adapter: db.lm2:24105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelReset](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4968037a8dbc9cbd"></a>
## `PQcancelSocket`

PQcancelSocket

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `const: @PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `int`.

```c
extern int PQcancelSocket ( const PGcancelConn * cancelConn )
```

**Native result:** `int`.

**Call shape [`PQcancelSocket`](../db.lm2#L24379):**

```lm2
db\sql\postgresql_libpq\PQcancelSocket(input_cancelConn)
```

<details>
<summary>Details from the library documentation</summary>

Get the socket of the cancel connection.

</details>

**C implementation:** [fe-cancel.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-313)

Source: [fe-cancel.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-307) · [libpq-fe.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-380) · [LMX adapter: db.lm2:24373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24373)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelSocket](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa5e0b3a6fa019d3"></a>
## `PQcancelStart`

issue a cancel request in a non-blocking manner

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `int`.

```c
extern int PQcancelStart ( PGcancelConn * cancelConn )
```

**Native result:** `int`.

**Call shape [`PQcancelStart`](../db.lm2#L24101):**

```lm2
db\sql\postgresql_libpq\PQcancelStart(input_cancelConn)
```

<details>
<summary>Details from the library documentation</summary>

PQcancelStart

Starts sending a cancellation request in a non-blocking fashion. Returns
1 if successful 0 if not.

</details>

**C implementation:** [fe-cancel.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-204)

Source: [fe-cancel.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-197) · [libpq-fe.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-371) · [LMX adapter: db.lm2:24089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24089) · [libpq-fe.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-372) · [LMX adapter: db.lm2:24089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24089)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelStart](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_977960365a229020"></a>
## `PQcancelStatus`

PQcancelStatus

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancelConn` | `const: @PGcancelConn` | PostgreSQL request-cancellation handle. † |

**LMX result type:** `ConnStatusType`.

```c
extern ConnStatusType PQcancelStatus ( const PGcancelConn * cancelConn )
```

**Native result:** `ConnStatusType`.

**Call shape [`PQcancelStatus`](../db.lm2#L24369):**

```lm2
db\sql\postgresql_libpq\PQcancelStatus(input_cancelConn)
```

<details>
<summary>Details from the library documentation</summary>

Get the status of a cancel connection.

</details>

**C implementation:** [fe-cancel.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-302)

Source: [fe-cancel.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-296) · [libpq-fe.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-379) · [LMX adapter: db.lm2:24363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24363)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcancelStatus](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e10be9994d432cd9"></a>
## `PQchangePassword`

PQchangePassword -- exported routine to change a password

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `user` | `const: @char` | PostgreSQL role/user name used for authentication or password processing. † |
| `passwd` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQchangePassword ( PGconn * conn , const char * user , const char * passwd )
```

**Native result:** `PGresult *`.

**Call shape [`PQchangePassword`](../db.lm2#L23128):**

```lm2
db\sql\postgresql_libpq\PQchangePassword(input_conn input_user input_passwd)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-auth.c:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1533)

Source: [fe-auth.c:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1507) · [libpq-fe.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-812) · [LMX adapter: db.lm2:23119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23119)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQchangePassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_90fbffab2fd99ea4"></a>
## `PQclear`

Delete a PGresult

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

```c
extern void PQclear ( PGresult * res )
```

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQclear`](../db.lm2#L24348):**

```lm2
db\sql\postgresql_libpq\PQclear(input_res)
```

<details>
<summary>Details from the library documentation</summary>

PQclear -
free's the memory associated with a PGresult

</details>

**C implementation:** [fe-exec.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-727)

Source: [fe-exec.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-722) · [libpq-fe.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-622) · [LMX adapter: db.lm2:24343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24343) · [libpq-fe.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-623) · [LMX adapter: db.lm2:24343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24343) · [testlibpq.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclear](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8dde6bdd53981b7c"></a>
## `PQclientEncoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQclientEncoding ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQclientEncoding`](../db.lm2#L24431):**

```lm2
db\sql\postgresql_libpq\PQclientEncoding(input_conn)
```

**C implementation:** [fe-connect.c:7734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7734)

Source: [libpq-fe.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-421) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a0999f2735e6cf5f"></a>
## `PQclosePortal`

PQclosePortal Close a previously created portal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `portal` | `const: @char` | Server portal name identifying an active query execution/cursor. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQclosePortal ( PGconn * conn , const char * portal )
```

**Native result:** `PGresult *`.

**Call shape [`PQclosePortal`](../db.lm2#L23003):**

```lm2
db\sql\postgresql_libpq\PQclosePortal(input_conn input_portal)
```

<details>
<summary>Details from the library documentation</summary>

This is exactly like PQclosePrepared, but for portals.  Note that at the
moment, libpq doesn't really expose portals to the client; but this can be
used with a portal created by a SQL DECLARE CURSOR command.

</details>

**C implementation:** [fe-exec.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2556)

Source: [fe-exec.c:2547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2547) · [libpq-fe.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-618) · [LMX adapter: db.lm2:22995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22995)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclosePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7fb238ddd3fa4ec1"></a>
## `PQclosePrepared`

Close prepared statements and portals

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmt` | `const: @char` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQclosePrepared ( PGconn * conn , const char * stmt )
```

**Native result:** `PGresult *`.

**Call shape [`PQclosePrepared`](../db.lm2#L23069):**

```lm2
db\sql\postgresql_libpq\PQclosePrepared(input_conn input_stmt)
```

<details>
<summary>Details from the library documentation</summary>

PQclosePrepared
Close a previously prepared statement

If the query was not even sent, return NULL; conn->errorMessage is set to
a relevant message.
If the query was sent, a new PGresult is returned (which could indicate
either success or failure).  On success, the PGresult contains status
PGRES_COMMAND_OK. The user is responsible for freeing the PGresult via
PQclear() when done with it.

</details>

**C implementation:** [fe-exec.c:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2538)

Source: [fe-exec.c:2526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2526) · [libpq-fe.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-616) · [LMX adapter: db.lm2:23061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23061) · [libpq-fe.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-617) · [LMX adapter: db.lm2:23061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23061)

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

**Call shape [`PQcmdStatus`](../db.lm2#L24332):**

```lm2
db\sql\postgresql_libpq\PQcmdStatus(input_res)
```

**C implementation:** [fe-exec.c:3783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3783)

Source: [libpq-fe.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-600) · [LMX adapter: db.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24327)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcmdStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7847128c5218b21a"></a>
## `PQcmdTuples`

PQcmdTuples - If the last command was INSERT/UPDATE/DELETE/MERGE/MOVE/FETCH/COPY, return a string containing the number of inserted/affected tuples. If not, return "".

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `@char`.

```c
extern char * PQcmdTuples ( PGresult * res )
```

**Native result:** `char *`.

**Call shape [`PQcmdTuples`](../db.lm2#L24339):**

```lm2
db\sql\postgresql_libpq\PQcmdTuples(input_res)
```

<details>
<summary>Details from the library documentation</summary>

XXX: this should probably return an int

</details>

**C implementation:** [fe-exec.c:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3853)

Source: [fe-exec.c:3844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3844) · [libpq-fe.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-603) · [LMX adapter: db.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24327)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcmdTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9a1e18835fd02f0a"></a>
## `PQconndefaults`

get info about connection options known to PQconnectdb

### Arguments

No arguments.

**LMX result type:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconndefaults ( void )
```

**Native result:** `PQconninfoOption *`.

**Call shape [`PQconndefaults`](../db.lm2#L24019):**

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

**C implementation:** [fe-connect.c:2193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2193)

Source: [fe-connect.c:2176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2176) · [libpq-fe.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-345) · [LMX adapter: db.lm2:24013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24013) · [libpq-fe.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-346) · [LMX adapter: db.lm2:24013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24013)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconndefaults](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_40aedac9b316bbf2"></a>
## `PQconnectPoll`

---------------- PQconnectPoll

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQconnectPoll ( PGconn * conn )
```

**Native result:** `PostgresPollingStatusType`.

**Call shape [`PQconnectPoll`](../db.lm2#L24127):**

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

**C implementation:** [fe-connect.c:2908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2908)

Source: [fe-connect.c:2880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2880) · [libpq-fe.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-328) · [LMX adapter: db.lm2:24121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_eef84ccdc21c5c80"></a>
## `PQconnectStart`

Asynchronous (non-blocking)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conninfo` | `const: @char` | Connection specification containing PostgreSQL connection keywords or a connection URI. † |

**LMX result type:** `@PGconn`.

```c
extern PGconn * PQconnectStart ( const char * conninfo )
```

**Native result:** `PGconn *`.

**Call shape [`PQconnectStart`](../db.lm2#L22521):**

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

**C implementation:** [fe-connect.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-948)

Source: [fe-connect.c:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-928) · [libpq-fe.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-324) · [LMX adapter: db.lm2:22514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22514) · [libpq-fe.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-325) · [LMX adapter: db.lm2:22514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22514)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4b1e62b8ab47b6d0"></a>
## `PQconnectStartParams`

PQconnectStartParams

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

**Native result:** `PGconn *`.

**Call shape [`PQconnectStartParams`](../db.lm2#L22644):**

```lm2
db\sql\postgresql_libpq\PQconnectStartParams(input_keywords input_values input_expand_dbname)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-connect.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-867)

Source: [fe-connect.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-847) · [libpq-fe.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-326) · [LMX adapter: db.lm2:22635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22635)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectStartParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2ddfc3605fd1818d"></a>
## `PQconnectdb`

Synchronous (blocking)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conninfo` | `const: @char` | Connection specification containing PostgreSQL connection keywords or a connection URI. † |

**LMX result type:** `@PGconn`.

```c
extern PGconn * PQconnectdb ( const char * conninfo )
```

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQconnectdb`](../db.lm2#L22528):**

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

**C implementation:** [fe-connect.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-820)

Source: [fe-connect.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-796) · [libpq-fe.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-330) · [LMX adapter: db.lm2:22514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22514) · [libpq-fe.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-331) · [LMX adapter: db.lm2:22514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22514) · [testlibpq.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-41)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectdb](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c898e74dc9435a92"></a>
## `PQconnectdbParams`

PQconnectdbParams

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

**Native result:** `PGconn *`.

**Call shape [`PQconnectdbParams`](../db.lm2#L22652):**

```lm2
db\sql\postgresql_libpq\PQconnectdbParams(input_keywords input_values input_expand_dbname)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-connect.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-765)

Source: [fe-connect.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-742) · [libpq-fe.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-332) · [LMX adapter: db.lm2:22635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22635)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectdbParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c3a619e8250a7eeb"></a>
## `PQconnectionNeedsPassword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQconnectionNeedsPassword ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQconnectionNeedsPassword`](../db.lm2#L24436):**

```lm2
db\sql\postgresql_libpq\PQconnectionNeedsPassword(input_conn)
```

**C implementation:** [fe-connect.c:7697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7697)

Source: [libpq-fe.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-418) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionNeedsPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3567d8859dfc4107"></a>
## `PQconnectionUsedGSSAPI`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQconnectionUsedGSSAPI ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQconnectionUsedGSSAPI`](../db.lm2#L24441):**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedGSSAPI(input_conn)
```

**C implementation:** [fe-connect.c:7723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7723)

Source: [libpq-fe.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-420) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionUsedGSSAPI](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fd90d2e5a36024f0"></a>
## `PQconnectionUsedPassword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQconnectionUsedPassword ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQconnectionUsedPassword`](../db.lm2#L24446):**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedPassword(input_conn)
```

**C implementation:** [fe-connect.c:7712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7712)

Source: [libpq-fe.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-419) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconnectionUsedPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6cf3398d17f83664"></a>
## `PQconninfo`

return the connection options used by a live connection

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconninfo ( PGconn * conn )
```

**Native result:** `PQconninfoOption *`.

**Call shape [`PQconninfo`](../db.lm2#L24301):**

```lm2
db\sql\postgresql_libpq\PQconninfo(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

Return the connection options used for the connection

</details>

**C implementation:** [fe-connect.c:7421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7421)

Source: [fe-connect.c:7417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7417) · [libpq-fe.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-351) · [LMX adapter: db.lm2:24295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24295) · [libpq-fe.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-352) · [LMX adapter: db.lm2:24295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24295)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconninfo](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_52121c86e83cf04b"></a>
## `PQconninfoFree`

free the data structure returned by PQconndefaults() or PQconninfoParse()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `connOptions` | `@PQconninfoOption` | Parsed connection-option array being released. † |

```c
extern void PQconninfoFree ( PQconninfoOption * connOptions )
```

**Native result:** `void`.

**Call shape [`PQconninfoFree`](../db.lm2#L24358):**

```lm2
db\sql\postgresql_libpq\PQconninfoFree(input_connOptions)
```

**C implementation:** [fe-connect.c:7465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7465)

Source: [libpq-fe.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-354) · [LMX adapter: db.lm2:24353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24353) · [libpq-fe.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-355) · [LMX adapter: db.lm2:24353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24353)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconninfoFree](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_40dd27759e00f603"></a>
## `PQconninfoParse`

parse connection options in same way as PQconnectdb

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conninfo` | `const: @char` | Connection specification containing PostgreSQL connection keywords or a connection URI. † |
| `errmsg` | `@@char` | Receives an allocated diagnostic when parsing the connection string fails. † |

**LMX result type:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconninfoParse ( const char * conninfo , char * * errmsg )
```

**Native result:** `PQconninfoOption *`.

**Call shape [`PQconninfoParse`](../db.lm2#L22693):**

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

**C implementation:** [fe-connect.c:6181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-6181)

Source: [fe-connect.c:6165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-6165) · [libpq-fe.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-348) · [LMX adapter: db.lm2:22684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22684) · [libpq-fe.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-349) · [LMX adapter: db.lm2:22684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22684)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libpq_conninfo.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libpq_conninfo.lm3&lang=en&ref=main#line-1)


<a id="method-capi_821206aeb06f01c3"></a>
## `PQconsumeInput`

Consume any available input from the backend 0 return: some kind of trouble 1 return: no problem

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQconsumeInput ( PGconn * conn )
```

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

Send four `NOTIFY TBL2` commands from another PostgreSQL client. The accompanying SQL file shows a rule-based variant. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQconsumeInput`](../db.lm2#L24152):**

```lm2
db\sql\postgresql_libpq\PQconsumeInput(input_conn)
```

**C implementation:** [fe-exec.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2001)

Source: [fe-exec.c:1995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1995) · [libpq-fe.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-534) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [testlibpq2.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq2.c&lang=en#line-132)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQconsumeInput](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_22661bdf1b8e0445"></a>
## `PQcopyResult`

PQcopyResult

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `flags` | `int` | Bit mask selecting which result contents to copy or which protocol trace details to include, as specified by this operation. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQcopyResult ( const PGresult * src , int flags )
```

**Native result:** `PGresult *`.

**Call shape [`PQcopyResult`](../db.lm2#L23893):**

```lm2
db\sql\postgresql_libpq\PQcopyResult(input_src input_flags)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-exec.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-319)

Source: [fe-exec.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-294) · [libpq-fe.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-637) · [LMX adapter: db.lm2:23884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23884)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcopyResult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_800110ccae66107f"></a>
## `PQdb`

Accessor functions for PGconn objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQdb ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQdb`](../db.lm2#L24485):**

```lm2
db\sql\postgresql_libpq\PQdb(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

=========== accessor functions for PGconn =========

</details>

**C implementation:** [fe-connect.c:7478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7478)

Source: [fe-connect.c:7476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7476) · [libpq-fe.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-398) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479) · [libpq-fe.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-399) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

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

**Call shape [`PQdefaultAuthDataHook`](../db.lm2#L22617):**

```lm2
db\sql\postgresql_libpq\PQdefaultAuthDataHook(input_type input_conn input_data)
```

**C implementation:** [fe-auth.c:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1603)

Source: [libpq-fe.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-817) · [LMX adapter: db.lm2:22608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22608)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1848d80ca12651af"></a>
## `PQdefaultSSLKeyPassHook_OpenSSL`

This is the default handler to return a client cert password from conn->sslpassword. Apps may install it explicitly if they want to prevent openssl from ever prompting on stdin.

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

**Native result:** `int`.

**Call shape [`PQdefaultSSLKeyPassHook_OpenSSL`](../db.lm2#L23733):**

```lm2
db\sql\postgresql_libpq\PQdefaultSSLKeyPassHook_OpenSSL(input_buf input_size input_conn)
```

**C implementation — source variants:** [fe-secure-openssl.c:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1936) · [fe-secure.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-497)

Source: [fe-secure-openssl.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1930) · [libpq-fe.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-831) · [LMX adapter: db.lm2:23722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23722)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_32b4f45076d1bcd4"></a>
## `PQdescribePortal`

PQdescribePortal Obtain information about a previously created portal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `portal` | `const: @char` | Server portal name identifying an active query execution/cursor. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQdescribePortal ( PGconn * conn , const char * portal )
```

**Native result:** `PGresult *`.

**Call shape [`PQdescribePortal`](../db.lm2#L23010):**

```lm2
db\sql\postgresql_libpq\PQdescribePortal(input_conn input_portal)
```

<details>
<summary>Details from the library documentation</summary>

This is much like PQdescribePrepared, except that no parameter info is
returned.  Note that at the moment, libpq doesn't really expose portals
to the client; but this can be used with a portal created by a SQL
DECLARE CURSOR command.

</details>

**C implementation:** [fe-exec.c:2491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2491)

Source: [fe-exec.c:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2481) · [libpq-fe.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-612) · [LMX adapter: db.lm2:22995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22995)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQdescribePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3017c31eab3c2758"></a>
## `PQdescribePrepared`

Describe prepared statements and portals

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmt` | `const: @char` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQdescribePrepared ( PGconn * conn , const char * stmt )
```

**Native result:** `PGresult *`.

**Call shape [`PQdescribePrepared`](../db.lm2#L23076):**

```lm2
db\sql\postgresql_libpq\PQdescribePrepared(input_conn input_stmt)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-exec.c:2472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2472)

Source: [fe-exec.c:2458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2458) · [libpq-fe.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-610) · [LMX adapter: db.lm2:23061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23061) · [libpq-fe.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-611) · [LMX adapter: db.lm2:23061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23061)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQdescribePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_edd8067cef09edd5"></a>
## `PQdisplayTuples`

really old printing routines

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `fp` | `@FILE` | where to send the output |
| `fillAlign` | `int` | pad the fields with spaces |
| `fieldSep` | `const: @char` | field separator |
| `printHeader` | `int` | display headers? |
| `quiet` | `int` | Whether the legacy table printer suppresses the final query row-count message. † |

```c
extern void PQdisplayTuples ( const PGresult * res , FILE * fp , int fillAlign , const char * fieldSep , int printHeader , int quiet )
```

**Native result:** `void`.

**Call shape [`PQdisplayTuples`](../db.lm2#L23947):**

```lm2
db\sql\postgresql_libpq\PQdisplayTuples(input_res input_fp input_fillAlign input_fieldSep input_printHeader input_quiet)
```

**C implementation:** [fe-print.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-605)

Source: [libpq-fe.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-668) · [LMX adapter: db.lm2:23933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23933) · [libpq-fe.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-671) · [LMX adapter: db.lm2:23933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23933) · [fe-print.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-608) · [fe-print.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-607) · [fe-print.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-606) · [fe-print.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-609)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_05556c4ba271a7d9"></a>
## `PQdsplen`

Determine display length of multibyte encoded char at *s

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Start of the encoded character whose byte length or display width is requested. † |
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `int`.

```c
extern int PQdsplen ( const char * s , int encoding )
```

**Native result:** `int`.

**Call shape [`PQdsplen`](../db.lm2#L22665):**

```lm2
db\sql\postgresql_libpq\PQdsplen(input_s input_encoding)
```

<details>
<summary>Details from the library documentation</summary>

Returns the display length of the character beginning at s, using the
specified encoding.

</details>

**C implementation:** [fe-misc.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1420)

Source: [fe-misc.c:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1415) · [libpq-fe.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-724) · [LMX adapter: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22657) · [libpq-fe.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-725) · [LMX adapter: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22657)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5023225378f32410"></a>
## `PQencryptPassword`

PQencryptPassword -- exported routine to encrypt a password with MD5

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `passwd` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |
| `user` | `const: @char` | PostgreSQL role/user name used for authentication or password processing. † |

**LMX result type:** `@char`.

```c
extern char * PQencryptPassword ( const char * passwd , const char * user )
```

**Native result:** `char *`.

**Call shape [`PQencryptPassword`](../db.lm2#L22549):**

```lm2
db\sql\postgresql_libpq\PQencryptPassword(input_passwd input_user)
```

<details>
<summary>Details from the library documentation</summary>

This function is equivalent to calling PQencryptPasswordConn with
"md5" as the encryption method, except that this doesn't require
a connection object.  This function is deprecated, use
PQencryptPasswordConn instead.

</details>

**C implementation:** [fe-auth.c:1365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1365)

Source: [fe-auth.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1356) · [libpq-fe.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-810) · [LMX adapter: db.lm2:22542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22542)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQencryptPassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1d7460c4d5ff70c6"></a>
## `PQencryptPasswordConn`

PQencryptPasswordConn -- exported routine to encrypt a password

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `passwd` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |
| `user` | `const: @char` | PostgreSQL role/user name used for authentication or password processing. † |
| `algorithm` | `const: @char` | Password encryption algorithm requested for the PostgreSQL role. † |

**LMX result type:** `@char`.

```c
extern char * PQencryptPasswordConn ( PGconn * conn , const char * passwd , const char * user , const char * algorithm )
```

**Native result:** `char *`.

**Call shape [`PQencryptPasswordConn`](../db.lm2#L23143):**

```lm2
db\sql\postgresql_libpq\PQencryptPasswordConn(input_conn input_passwd input_user input_algorithm)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-auth.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1408)

Source: [fe-auth.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1383) · [libpq-fe.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-811) · [LMX adapter: db.lm2:23133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQencryptPasswordConn](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a9b3bd3df47a365c"></a>
## `PQendcopy`

PQendcopy After completing the data transfer portion of a copy in/out, the application must call this routine to finish the command protocol.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQendcopy ( PGconn * conn )
```

**Result:** 0 on success
1 on failure

**Call shape [`PQendcopy`](../db.lm2#L24160):**

```lm2
db\sql\postgresql_libpq\PQendcopy(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

This is deprecated; it's cleaner to use PQgetResult to get the transfer
status.

</details>

**C implementation:** [fe-exec.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2966)

Source: [fe-exec.c:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2953) · [libpq-fe.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-556) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQendcopy](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ffdc75db7ebfe1a4"></a>
## `PQenterPipelineMode`

Routines for pipeline mode management

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQenterPipelineMode ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQenterPipelineMode`](../db.lm2#L24166):**

```lm2
db\sql\postgresql_libpq\PQenterPipelineMode(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-exec.c:3073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3073)

Source: [fe-exec.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3053) · [libpq-fe.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-536) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [libpq-fe.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-537) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQenterPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_420d04f9146dce18"></a>
## `PQenv2encoding`

Get encoding id from environment variable PGCLIENTENCODING

### Arguments

No arguments.

**LMX result type:** `int`.

```c
extern int PQenv2encoding ( void )
```

**Native result:** `int`.

**Call shape [`PQenv2encoding`](../db.lm2#L23989):**

```lm2
db\sql\postgresql_libpq\PQenv2encoding()
```

<details>
<summary>Details from the library documentation</summary>

Get encoding id from environment variable PGCLIENTENCODING.

</details>

**C implementation:** [fe-misc.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1429)

Source: [fe-misc.c:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1425) · [libpq-fe.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-727) · [LMX adapter: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23983) · [libpq-fe.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-728) · [LMX adapter: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23983)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_54127c46fd5b2190"></a>
## `PQerrorMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQerrorMessage`](../db.lm2#L24490):**

```lm2
db\sql\postgresql_libpq\PQerrorMessage(input_conn)
```

**C implementation:** [fe-connect.c:7644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7644)

Source: [libpq-fe.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-414) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479) · [testlibpq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-46)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQerrorMessage](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4801a5bb6dee5f76"></a>
## `PQescapeBytea`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `const: @uchar` | Source text or binary bytea contents to escape for an SQL representation. † |
| `from_length` | `size_t` | Length or extent of the data referenced by `from`. † |
| `to_length` | `@size_t` | Receives the length of the escaped bytea representation, including its terminator. † |

**LMX result type:** `@uchar`.

```c
extern unsigned char * PQescapeBytea ( const unsigned char * from , size_t from_length , size_t * to_length )
```

**Native result:** `unsigned char *`.

**Call shape [`PQescapeBytea`](../db.lm2#L22722):**

```lm2
db\sql\postgresql_libpq\PQescapeBytea(input_from input_from_length input_to_length)
```

**C implementation:** [fe-exec.c:4606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4606)

Source: [libpq-fe.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-657) · [LMX adapter: db.lm2:22713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22713)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2dcf6f0593c42d6d"></a>
## `PQescapeByteaConn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `from` | `const: @uchar` | Source text or binary bytea contents to escape for an SQL representation. † |
| `from_length` | `size_t` | Length or extent of the data referenced by `from`. † |
| `to_length` | `@size_t` | Receives the length of the escaped bytea representation, including its terminator. † |

**LMX result type:** `@uchar`.

```c
extern unsigned char * PQescapeByteaConn ( PGconn * conn , const unsigned char * from , size_t from_length , size_t * to_length )
```

**Native result:** `unsigned char *`.

**Call shape [`PQescapeByteaConn`](../db.lm2#L23343):**

```lm2
db\sql\postgresql_libpq\PQescapeByteaConn(input_conn input_from input_from_length input_to_length)
```

**C implementation:** [fe-exec.c:4590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4590)

Source: [libpq-fe.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-649) · [LMX adapter: db.lm2:23332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeByteaConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fb072368b8ed0801"></a>
## `PQescapeIdentifier`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `len` | `size_t` | Length in bytes of the source text or binary value to escape. † |

**LMX result type:** `@char`.

```c
extern char * PQescapeIdentifier ( PGconn * conn , const char * str , size_t len )
```

**Native result:** `char *`.

**Call shape [`PQescapeIdentifier`](../db.lm2#L23320):**

```lm2
db\sql\postgresql_libpq\PQescapeIdentifier(input_conn input_str input_len)
```

**C implementation:** [fe-exec.c:4419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4419)

Source: [libpq-fe.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-648) · [LMX adapter: db.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23311)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeIdentifier](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_755f7e79098d9688"></a>
## `PQescapeLiteral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `len` | `size_t` | Length in bytes of the source text or binary value to escape. † |

**LMX result type:** `@char`.

```c
extern char * PQescapeLiteral ( PGconn * conn , const char * str , size_t len )
```

**Native result:** `char *`.

**Call shape [`PQescapeLiteral`](../db.lm2#L23327):**

```lm2
db\sql\postgresql_libpq\PQescapeLiteral(input_conn input_str input_len)
```

**C implementation:** [fe-exec.c:4413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4413)

Source: [libpq-fe.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-647) · [LMX adapter: db.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23311)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeLiteral](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_cb809d9831100d05"></a>
## `PQescapeString`

These forms are deprecated!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `to` | `@char` | Destination buffer receiving the SQL-escaped text. † |
| `from` | `const: @char` | Source text or binary bytea contents to escape for an SQL representation. † |
| `length` | `size_t` | Length in bytes of the source text or binary value to escape. † |

**LMX result type:** `size_t`.

```c
extern size_t PQescapeString ( char * to , const char * from , size_t length )
```

**Native result:** `size_t`.

**Call shape [`PQescapeString`](../db.lm2#L23717):**

```lm2
db\sql\postgresql_libpq\PQescapeString(input_to input_from input_length)
```

**C implementation:** [fe-exec.c:4230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4230)

Source: [libpq-fe.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-655) · [LMX adapter: db.lm2:23707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23707) · [libpq-fe.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-656) · [LMX adapter: db.lm2:23707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23707)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeString](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7a104d6b4d9c65ba"></a>
## `PQescapeStringConn`

Quoting strings before inclusion in queries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `to` | `@char` | Destination buffer receiving the SQL-escaped text. † |
| `from` | `const: @char` | Source text or binary bytea contents to escape for an SQL representation. † |
| `length` | `size_t` | Length in bytes of the source text or binary value to escape. † |
| `error` | `@int` | Receives whether escaping encountered invalid input for the connection encoding. † |

**LMX result type:** `size_t`.

```c
extern size_t PQescapeStringConn ( PGconn * conn , char * to , const char * from , size_t length , int * error )
```

**Native result:** `size_t`.

**Call shape [`PQescapeStringConn`](../db.lm2#L23586):**

```lm2
db\sql\postgresql_libpq\PQescapeStringConn(input_conn input_to input_from input_length input_error)
```

**C implementation:** [fe-exec.c:4208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4208)

Source: [libpq-fe.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-643) · [LMX adapter: db.lm2:23572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23572) · [libpq-fe.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-644) · [LMX adapter: db.lm2:23572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23572)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQescapeStringConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d8646e2ff435cf8c"></a>
## `PQexec`

Simple synchronous query

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `query` | `const: @char` | SQL command text sent to PostgreSQL for preparation or execution. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQexec ( PGconn * conn , const char * query )
```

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQexec`](../db.lm2#L23036):**

```lm2
db\sql\postgresql_libpq\PQexec(input_conn input_query)
```

<details>
<summary>Details from the library documentation</summary>

PQexec
send a query to the backend and package up the result in a PGresult

If the query was not even sent, return NULL; conn->errorMessage is set to
a relevant message.
If the query was sent, a new PGresult is returned (which could indicate
either success or failure).
The user is responsible for freeing the PGresult via PQclear()
when done with it.

</details>

**C implementation:** [fe-exec.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2279)

Source: [fe-exec.c:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2267) · [libpq-fe.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-485) · [LMX adapter: db.lm2:23028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23028) · [libpq-fe.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-486) · [LMX adapter: db.lm2:23028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23028) · [testlibpq.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexec](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7cca44c86807a073"></a>
## `PQexecParams`

PQexecParams Like PQexec, but use extended query protocol so we can pass parameters

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `command` | `const: @char` | SQL command text sent to PostgreSQL for preparation or execution. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramTypes` | `const: @Oid` | Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it. † |
| `paramValues` | `const_char_ptr_const_ptr` | Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format. † |
| `paramLengths` | `const: @int` | Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings. † |
| `paramFormats` | `const: @int` | Per-parameter format codes: 0 for text and 1 for binary. † |
| `resultFormat` | `int` | Requested result-field format: 0 for text or 1 for binary. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQexecParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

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

Run the accompanying `testlibpq3.sql` in a separate PostgreSQL example database first. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQexecParams`](../db.lm2#L23306):**

```lm2
db\sql\postgresql_libpq\PQexecParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

**C implementation:** [fe-exec.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2293)

Source: [fe-exec.c:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2288) · [libpq-fe.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-487) · [LMX adapter: db.lm2:23284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23284) · [testlibpq3.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq3.c&lang=en#line-169)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexecParams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bb1789318fb9f97d"></a>
## `PQexecPrepared`

PQexecPrepared Like PQexec, but execute a previously prepared statement, using extended query protocol so we can pass parameters

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmtName` | `const: @char` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramValues` | `const_char_ptr_const_ptr` | Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format. † |
| `paramLengths` | `const: @int` | Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings. † |
| `paramFormats` | `const: @int` | Per-parameter format codes: 0 for text and 1 for binary. † |
| `resultFormat` | `int` | Requested result-field format: 0 for text or 1 for binary. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQexecPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

**Native result:** `PGresult *`.

**Call shape [`PQexecPrepared`](../db.lm2#L23253):**

```lm2
db\sql\postgresql_libpq\PQexecPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

**C implementation:** [fe-exec.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2340)

Source: [fe-exec.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2334) · [libpq-fe.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-498) · [LMX adapter: db.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23233)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexecPrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_70379624e079ade6"></a>
## `PQexitPipelineMode`

PQexitPipelineMode End pipeline mode and return to normal command mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQexitPipelineMode ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQexitPipelineMode`](../db.lm2#L24172):**

```lm2
db\sql\postgresql_libpq\PQexitPipelineMode(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

Returns 1 in success (pipeline mode successfully ended, or not in pipeline
mode).

Returns 0 if in pipeline mode and cannot be ended yet.  Error message will
be set.

</details>

**C implementation:** [fe-exec.c:3104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3104)

Source: [fe-exec.c:3093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3093) · [libpq-fe.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-538) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQexitPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a917453df7ad9830"></a>
## `PQfformat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQfformat ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape [`PQfformat`](../db.lm2#L23827):**

```lm2
db\sql\postgresql_libpq\PQfformat(input_res input_field_num)
```

**C implementation:** [fe-exec.c:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3739)

Source: [libpq-fe.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-596) · [LMX adapter: db.lm2:23820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23820)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfformat](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_135fd64ce24116bc"></a>
## `PQfinish`

close the current connection and free the PGconn data structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

```c
extern void PQfinish ( PGconn * conn )
```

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQfinish`](../db.lm2#L24310):**

```lm2
db\sql\postgresql_libpq\PQfinish(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

PQfinish: properly close a connection to the backend. Also frees
the PGconn data structure so it shouldn't be re-used after this.

</details>

**C implementation:** [fe-connect.c:5307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5307)

Source: [fe-connect.c:5302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5302) · [libpq-fe.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-342) · [LMX adapter: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24305) · [libpq-fe.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-343) · [LMX adapter: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24305) · [testlibpq.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-16)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfinish](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_52ce87fc84ba364c"></a>
## `PQfireResultCreateEvents`

Fires RESULTCREATE events for an application-created PGresult.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `int`.

```c
extern int PQfireResultCreateEvents ( PGconn * conn , PGresult * res )
```

**Native result:** `int`.

**Call shape [`PQfireResultCreateEvents`](../db.lm2#L23567):**

```lm2
db\sql\postgresql_libpq\PQfireResultCreateEvents(input_conn input_res)
```

<details>
<summary>Details from the library documentation</summary>

Fire RESULTCREATE events for an application-created PGresult.

The conn argument can be NULL if event procedures won't use it.

</details>

**C implementation:** [libpq-events.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-185)

Source: [libpq-events.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-179) · [libpq-events.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-87) · [LMX adapter: db.lm2:23559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23559) · [libpq-events.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-88) · [LMX adapter: db.lm2:23559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23559)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfireResultCreateEvents](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ce7407ccb78bc59e"></a>
## `PQflush`

Force the write buffer to be written (or at least try)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQflush ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQflush`](../db.lm2#L24178):**

```lm2
db\sql\postgresql_libpq\PQflush(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

try to force data out, really only useful for non-blocking users

</details>

**C implementation:** [fe-exec.c:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4031)

Source: [fe-exec.c:4029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4029) · [libpq-fe.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-566) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [libpq-fe.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-567) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQflush](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_10e0f223877bcad8"></a>
## `PQfmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQfmod ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape [`PQfmod`](../db.lm2#L23833):**

```lm2
db\sql\postgresql_libpq\PQfmod(input_res input_field_num)
```

**C implementation:** [fe-exec.c:3772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3772)

Source: [libpq-fe.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-599) · [LMX adapter: db.lm2:23820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23820)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfmod](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1ed84f44e7849762"></a>
## `PQfn`

"Fast path" interface --- not really recommended for application use

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | backend connection |
| `fnid` | `int` | OID of function to be called |
| `result_buf` | `@int` | pointer to result buffer |
| `result_len` | `@int` | actual length of result is returned here |
| `result_is_int` | `int` | If the result is an integer, this must be 1, otherwise this should be 0 |
| `args` | `const: @PQArgBlock` | pointer to an array of function arguments (each has length, if integer, and value/pointer) |
| `nargs` | `int` | # of arguments in args array. |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQfn ( PGconn * conn , int fnid , int * result_buf , int * result_len , int result_is_int , const PQArgBlock * args , int nargs )
```

**Native result:** `PGresult *`.

**Call shape [`PQfn`](../db.lm2#L23527):**

```lm2
db\sql\postgresql_libpq\PQfn(input_conn input_fnid input_result_buf input_result_len input_result_is_int input_args input_nargs)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-exec.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2997)

Source: [fe-exec.c:2975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2975) · [libpq-fe.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-569) · [LMX adapter: db.lm2:23509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23509) · [libpq-fe.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-573) · [LMX adapter: db.lm2:23509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23509) · [fe-exec.c:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2984) · [fe-exec.c:2978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2978) · [fe-exec.c:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2979) · [fe-exec.c:2986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2986) · [fe-exec.c:2980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2980) · [fe-exec.c:2982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2982) · [fe-exec.c:2981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2981)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfn](https://www.postgresql.org/docs/18/libpq-fastpath.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_19121871f8b2c522"></a>
## `PQfname`

returns NULL if the field_num is invalid

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `@char`.

```c
extern char * PQfname ( const PGresult * res , int field_num )
```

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQfname`](../db.lm2#L23857):**

```lm2
db\sql\postgresql_libpq\PQfname(input_res input_field_num)
```

**C implementation:** [fe-exec.c:3598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3598)

Source: [fe-exec.c:3594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3594) · [libpq-fe.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-592) · [LMX adapter: db.lm2:23849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23849) · [testlibpq.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfname](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4678cef32a8d0a90"></a>
## `PQfnumber`

PQfnumber: find column number given column name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_name` | `const: @char` | Result-column name whose index is requested. † |

**LMX result type:** `int`.

```c
extern int PQfnumber ( const PGresult * res , const char * field_name )
```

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

Run the accompanying `testlibpq3.sql` in a separate PostgreSQL example database first. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQfnumber`](../db.lm2#L23798):**

```lm2
db\sql\postgresql_libpq\PQfnumber(input_res input_field_name)
```

<details>
<summary>Details from the library documentation</summary>

The column name is parsed as if it were in a SQL statement, including
case-folding and double-quote processing.  But note a possible gotcha:
downcasing in the frontend might follow different locale rules than
downcasing in the backend...

Returns -1 if no match.  In the present backend it is also possible
to have multiple matches, in which case the first one is found.

</details>

**C implementation:** [fe-exec.c:3620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3620)

Source: [fe-exec.c:3608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3608) · [libpq-fe.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-593) · [LMX adapter: db.lm2:23790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23790) · [testlibpq3.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq3.c&lang=en#line-69)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfnumber](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_36b664606c5510c8"></a>
## `PQfreeCancel`

free a cancel structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cancel` | `@PGcancel` | PostgreSQL request-cancellation handle. † |

```c
extern void PQfreeCancel ( PGcancel * cancel )
```

**Native result:** `void`.

**Call shape [`PQfreeCancel`](../db.lm2#L24074):**

```lm2
db\sql\postgresql_libpq\PQfreeCancel(input_cancel)
```

<details>
<summary>Details from the library documentation</summary>

PQfreeCancel: free a cancel structure

</details>

**C implementation:** [fe-cancel.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-502)

Source: [fe-cancel.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-500) · [libpq-fe.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-389) · [LMX adapter: db.lm2:24069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24069) · [libpq-fe.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-390) · [LMX adapter: db.lm2:24069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24069)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfreeCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0deeb3a8e58729c6"></a>
## `PQfreemem`

For freeing other alloc'd results, such as PGnotify structs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Memory returned by libpq that is now being released. † |

```c
extern void PQfreemem ( void * ptr )
```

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

Send four `NOTIFY TBL2` commands from another PostgreSQL client. The accompanying SQL file shows a rule-based variant. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQfreemem`](../db.lm2#L24064):**

```lm2
db\sql\postgresql_libpq\PQfreemem(input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

PQfreemem - safely frees memory allocated

Needed mostly by Win32, unless multithreaded DLL (/MD in VC6)
Used for freeing memory from PQescapeBytea()/PQunescapeBytea()

</details>

**C implementation:** [fe-exec.c:4063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4063)

Source: [fe-exec.c:4056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4056) · [libpq-fe.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-625) · [LMX adapter: db.lm2:24059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24059) · [libpq-fe.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-626) · [LMX adapter: db.lm2:24059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24059) · [testlibpq2.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq2.c&lang=en#line-138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfreemem](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_60d272bf93404955"></a>
## `PQfsize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQfsize ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape [`PQfsize`](../db.lm2#L23839):**

```lm2
db\sql\postgresql_libpq\PQfsize(input_res input_field_num)
```

**C implementation:** [fe-exec.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3761)

Source: [libpq-fe.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-598) · [LMX adapter: db.lm2:23820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23820)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfsize](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ab2114117f8cbff1"></a>
## `PQftable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `Oid`.

```c
extern Oid PQftable ( const PGresult * res , int field_num )
```

**Native result:** `Oid`.

**Call shape [`PQftable`](../db.lm2#L23810):**

```lm2
db\sql\postgresql_libpq\PQftable(input_res input_field_num)
```

**C implementation:** [fe-exec.c:3717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3717)

Source: [libpq-fe.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-594) · [LMX adapter: db.lm2:23803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23803)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftable](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2c16cd2c65ad2d13"></a>
## `PQftablecol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQftablecol ( const PGresult * res , int field_num )
```

**Native result:** `int`.

**Call shape [`PQftablecol`](../db.lm2#L23845):**

```lm2
db\sql\postgresql_libpq\PQftablecol(input_res input_field_num)
```

**C implementation:** [fe-exec.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3728)

Source: [libpq-fe.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-595) · [LMX adapter: db.lm2:23820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23820)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftablecol](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_14b0434ee9d70c48"></a>
## `PQftype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `Oid`.

```c
extern Oid PQftype ( const PGresult * res , int field_num )
```

**Native result:** `Oid`.

**Call shape [`PQftype`](../db.lm2#L23816):**

```lm2
db\sql\postgresql_libpq\PQftype(input_res input_field_num)
```

**C implementation:** [fe-exec.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3750)

Source: [libpq-fe.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-597) · [LMX adapter: db.lm2:23803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23803)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_020b185303706717"></a>
## `PQfullProtocolVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQfullProtocolVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQfullProtocolVersion`](../db.lm2#L24451):**

```lm2
db\sql\postgresql_libpq\PQfullProtocolVersion(input_conn)
```

<a id="worked-capi_020b185303706717"></a>
**LMX example · `PQfullProtocolVersion`**

Compare the version number with a previously recorded `expectedVersion`.

```lm2
int:
    versionCode := db\sql\postgresql_libpq\PQfullProtocolVersion(conn)
    sameVersion := versionCode = expectedVersion
```

If they differ, both numbers remain available for display.

**C implementation:** [fe-connect.c:7624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7624)

Source: [libpq-fe.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-412) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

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

**Call shape [`PQgetAuthDataHook`](../db.lm2#L23971):**

```lm2
db\sql\postgresql_libpq\PQgetAuthDataHook()
```

**C implementation:** [fe-auth.c:1591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1591)

Source: [libpq-fe.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-816) · [LMX adapter: db.lm2:23966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23966)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a1ffc3e6b9f7ebc7"></a>
## `PQgetCancel`

request a cancel structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PGcancel`.

```c
extern PGcancel * PQgetCancel ( PGconn * conn )
```

**Native result:** `PGcancel *`.

**Call shape [`PQgetCancel`](../db.lm2#L24260):**

```lm2
db\sql\postgresql_libpq\PQgetCancel(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

PQgetCancel: get a PGcancel structure corresponding to a connection.

A copy is needed to be able to cancel a running query from a different
thread. If the same structure is used all structure members would have
to be individually locked (if the entire structure was locked, it would
be impossible to cancel a synchronous query because the structure would
have to stay locked for the duration of the query).

</details>

**C implementation:** [fe-cancel.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-368)

Source: [fe-cancel.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-358) · [libpq-fe.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-386) · [LMX adapter: db.lm2:24254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24254) · [libpq-fe.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-387) · [LMX adapter: db.lm2:24254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24254)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3454c7dc13dfc011"></a>
## `PQgetCopyData`

PQgetCopyData - read a row of data from the backend during COPY OUT or COPY BOTH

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

**Native result:** `int`.

**Call shape [`PQgetCopyData`](../db.lm2#L23638):**

```lm2
db\sql\postgresql_libpq\PQgetCopyData(input_conn input_buffer input_async)
```

<details>
<summary>Details from the library documentation</summary>

If successful, sets *buffer to point to a malloc'd row of data, and
returns row length (always > 0) as result.
Returns 0 if no row available yet (only possible if async is true),
-1 if end of copy (consult PQgetResult), or -2 if error (consult
PQerrorMessage).

</details>

**C implementation:** [fe-exec.c:2833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2833)

Source: [fe-exec.c:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2822) · [libpq-fe.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-549) · [LMX adapter: db.lm2:23628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23628)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-RECEIVE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7d4abc4afccf6035"></a>
## `PQgetCurrentTimeUSec`

Get current time in the form PQsocketPoll wants

### Arguments

No arguments.

**LMX result type:** `pg_usec_time_t`.

```c
extern pg_usec_time_t PQgetCurrentTimeUSec ( void )
```

**Native result:** `pg_usec_time_t`.

**Call shape [`PQgetCurrentTimeUSec`](../db.lm2#L24010):**

```lm2
db\sql\postgresql_libpq\PQgetCurrentTimeUSec()
```

<details>
<summary>Details from the library documentation</summary>

PQgetCurrentTimeUSec: get current time with microsecond precision

This provides a platform-independent way of producing a reference
value for PQsocketPoll's timeout parameter.

</details>

**C implementation:** [fe-misc.c:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1379)

Source: [fe-misc.c:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1372) · [libpq-fe.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-715) · [LMX adapter: db.lm2:24004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24004) · [libpq-fe.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-716) · [LMX adapter: db.lm2:24004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24004)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCurrentTimeUSec](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9b5cc8aa80d5d156"></a>
## `PQgetResult`

PQgetResult Get the next PGresult produced by a query. Returns NULL if no query work remains or an error has occurred (e.g. out of memory).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQgetResult ( PGconn * conn )
```

**Native result:** `PGresult *`.

**Call shape [`PQgetResult`](../db.lm2#L24291):**

```lm2
db\sql\postgresql_libpq\PQgetResult(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

In pipeline mode, once all the result of a query have been returned,
PQgetResult returns NULL to let the user know that the next
query is being processed.  At the end of the pipeline, returns a
result with PQresultStatus(result) == PGRES_PIPELINE_SYNC.

</details>

**C implementation:** [fe-exec.c:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2079)

Source: [fe-exec.c:2067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2067) · [libpq-fe.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-530) · [LMX adapter: db.lm2:24284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24284)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetResult](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1387c16ef3c109e8"></a>
## `PQgetSSLKeyPassHook_OpenSSL`

Dummy versions of OpenSSL key password hook functions, when built without OpenSSL.

### Arguments

No arguments.

**LMX result type:** `PQsslKeyPassHook_OpenSSL_type`.

```c
extern PQsslKeyPassHook_OpenSSL_type PQgetSSLKeyPassHook_OpenSSL ( void )
```

**Native result:** `PQsslKeyPassHook_OpenSSL_type`.

**Call shape [`PQgetSSLKeyPassHook_OpenSSL`](../db.lm2#L23980):**

```lm2
db\sql\postgresql_libpq\PQgetSSLKeyPassHook_OpenSSL()
```

**C implementation — source variants:** [fe-secure-openssl.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1954) · [fe-secure.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-485)

Source: [fe-secure.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-478) · [libpq-fe.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-829) · [LMX adapter: db.lm2:23974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23974)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7e52e6cdc3070775"></a>
## `PQgetgssctx`

Returns GSSAPI context if GSSAPI is in use

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@`.

```c
extern void * PQgetgssctx ( PGconn * conn )
```

**Native result:** `void *`.

**Call shape [`PQgetgssctx`](../db.lm2#L24243):**

```lm2
db\sql\postgresql_libpq\PQgetgssctx(input_conn)
```

**C implementation — source variants:** [fe-secure-gssapi.c:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=en#line-766) · [fe-secure.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-507)

Source: [libpq-fe.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-443) · [LMX adapter: db.lm2:24237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24237) · [libpq-fe.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-444) · [LMX adapter: db.lm2:24237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24237)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_90da7a1ea658bc17"></a>
## `PQgetisnull`

PQgetisnull: returns the null status of a field value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `tup_num` | `int` | Zero-based row index in the query result. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQgetisnull ( const PGresult * res , int tup_num , int field_num )
```

**Native result:** `int`.

**Call shape [`PQgetisnull`](../db.lm2#L23907):**

```lm2
db\sql\postgresql_libpq\PQgetisnull(input_res input_tup_num input_field_num)
```

**C implementation:** [fe-exec.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3932)

Source: [fe-exec.c:3928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3928) · [libpq-fe.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-606) · [LMX adapter: db.lm2:23898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23898)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetisnull](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7901027b43865f89"></a>
## `PQgetlength`

PQgetlength: returns the actual length of a field value in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `tup_num` | `int` | Zero-based row index in the query result. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `int`.

```c
extern int PQgetlength ( const PGresult * res , int tup_num , int field_num )
```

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

Run the accompanying `testlibpq3.sql` in a separate PostgreSQL example database first. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQgetlength`](../db.lm2#L23915):**

```lm2
db\sql\postgresql_libpq\PQgetlength(input_res input_tup_num input_field_num)
```

**C implementation:** [fe-exec.c:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3918)

Source: [fe-exec.c:3914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3914) · [libpq-fe.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-605) · [LMX adapter: db.lm2:23898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23898) · [testlibpq3.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq3.c&lang=en#line-100)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetlength](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1b0657429fc20bba"></a>
## `PQgetline`

Deprecated routines for copy in/out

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

**Result:** EOF if error (eg, invalid arguments are given)
0 if EOL is reached (i.e., \n has been read)
(this is required for backward-compatibility -- this
routine used to always return EOF or 0, assuming that
the line ended within `length` bytes.)
1 in other cases (i.e., the buffer was filled before \n is reached)

**Call shape [`PQgetline`](../db.lm2#L23623):**

```lm2
db\sql\postgresql_libpq\PQgetline(input_conn input_buffer input_length)
```

<details>
<summary>Details from the library documentation</summary>

PQgetline - gets a newline-terminated string from the backend.

Chiefly here so that applications can use "COPY <rel> to stdout"
and read the output string.  Returns a null-terminated string in `buffer`.

XXX this routine is now deprecated, because it can't handle binary data.
If called during a COPY BINARY we return EOF.

PQgetline reads up to `length`-1 characters (like fgets(3)) but strips
the terminating \n (like gets(3)).

CAUTION: the caller is responsible for detecting the end-of-copy signal
(a line containing just "\.") when using this routine.

</details>

**C implementation:** [fe-exec.c:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2871)

Source: [fe-exec.c:2847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2847) · [libpq-fe.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-551) · [LMX adapter: db.lm2:23610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23610) · [libpq-fe.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-552) · [LMX adapter: db.lm2:23610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23610)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d9e4b02283e316a6"></a>
## `PQgetlineAsync`

PQgetlineAsync - gets a COPY data row without blocking.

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

**Result:** -1    if the end-of-copy-data marker has been recognized
0	   if no data is available
>0    the number of bytes returned.

The data returned will not extend beyond a data-row boundary.  If possible
a whole row will be returned at one time.  But if the buffer offered by
the caller is too small to hold a row sent by the backend, then a partial
data row will be returned.  In text mode this can be detected by testing
whether the last returned byte is '\n' or not.

The returned data is *not* null-terminated.

**Call shape [`PQgetlineAsync`](../db.lm2#L23606):**

```lm2
db\sql\postgresql_libpq\PQgetlineAsync(input_conn input_buffer input_bufsize)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [fe-exec.c:2918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2918)

Source: [fe-exec.c:2886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2886) · [libpq-fe.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-554) · [LMX adapter: db.lm2:23591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23591)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetlineAsync](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_65f9a6d1b0e37570"></a>
## `PQgetssl`

Get the OpenSSL structure associated with a connection. Returns NULL for unencrypted connections or if any other TLS library is in use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@`.

```c
extern void * PQgetssl ( PGconn * conn )
```

**Native result:** `void *`.

**Call shape [`PQgetssl`](../db.lm2#L24250):**

```lm2
db\sql\postgresql_libpq\PQgetssl(input_conn)
```

**C implementation — source variants:** [fe-secure-openssl.c:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1658) · [fe-secure.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-452)

Source: [libpq-fe.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-430) · [LMX adapter: db.lm2:24237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24237) · [libpq-fe.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-432) · [LMX adapter: db.lm2:24237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24237)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetssl](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_71f5881f91148b30"></a>
## `PQgetvalue`

PQgetvalue: return the value of field 'field_num' of row 'tup_num'

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `tup_num` | `int` | Zero-based row index in the query result. † |
| `field_num` | `int` | Zero-based column index in the query result. † |

**LMX result type:** `@char`.

```c
extern char * PQgetvalue ( const PGresult * res , int tup_num , int field_num )
```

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQgetvalue`](../db.lm2#L23928):**

```lm2
db\sql\postgresql_libpq\PQgetvalue(input_res input_tup_num input_field_num)
```

**C implementation:** [fe-exec.c:3907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3907)

Source: [fe-exec.c:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3902) · [libpq-fe.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-604) · [LMX adapter: db.lm2:23919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23919) · [testlibpq.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetvalue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_22504fbe18361486"></a>
## `PQgssEncInUse`

Return true if GSSAPI encryption is in use

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQgssEncInUse ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQgssEncInUse`](../db.lm2#L24184):**

```lm2
db\sql\postgresql_libpq\PQgssEncInUse(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

Return true if GSSAPI encryption is in use.

</details>

**C implementation — source variants:** [fe-secure-gssapi.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=en#line-778) · [fe-secure.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-513)

Source: [fe-secure-gssapi.c:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=en#line-774) · [libpq-fe.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-440) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [libpq-fe.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-441) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa1a70c2384010a5"></a>
## `PQhost`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQhost ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQhost`](../db.lm2#L24495):**

```lm2
db\sql\postgresql_libpq\PQhost(input_conn)
```

**C implementation:** [fe-connect.c:7511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7511)

Source: [libpq-fe.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-402) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQhost](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f345c1bfb592b769"></a>
## `PQhostaddr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQhostaddr ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQhostaddr`](../db.lm2#L24500):**

```lm2
db\sql\postgresql_libpq\PQhostaddr(input_conn)
```

**C implementation:** [fe-connect.c:7534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7534)

Source: [libpq-fe.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-403) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQhostaddr](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9a93daf5c6108986"></a>
## `PQinitOpenSSL`

More detailed way to tell libpq whether it needs to initialize OpenSSL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `do_ssl` | `int` | Whether libpq initializes the OpenSSL SSL subsystem. † |
| `do_crypto` | `int` | Whether libpq initializes the OpenSSL cryptography subsystem. † |

```c
extern void PQinitOpenSSL ( int do_ssl , int do_crypto )
```

**Native result:** `void`.

**Call shape [`PQinitOpenSSL`](../db.lm2#L22585):**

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

**C implementation:** [fe-secure.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-129)

Source: [fe-secure.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-122) · [libpq-fe.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-437) · [LMX adapter: db.lm2:22579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22579) · [libpq-fe.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-438) · [LMX adapter: db.lm2:22579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22579)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinitOpenSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6c1fe25e5e449290"></a>
## `PQinitSSL`

Tell libpq whether it needs to initialize OpenSSL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `do_init` | `int` | Whether libpq initializes the SSL library on behalf of the application. † |

```c
extern void PQinitSSL ( int do_init )
```

**Native result:** `void`.

**Call shape [`PQinitSSL`](../db.lm2#L22575):**

```lm2
db\sql\postgresql_libpq\PQinitSSL(input_do_init)
```

<a id="worked-capi_6c1fe25e5e449290"></a>
**LMX example · `PQinitSSL`**

Call `PQinitSSL` only after a settings change.

```lm2
if: settingsChanged
    db\sql\postgresql_libpq\PQinitSSL(do_init)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

<details>
<summary>Details from the library documentation</summary>

Exported function to allow application to tell us it's already initialized
OpenSSL.  Since OpenSSL 1.1.0 it is no longer required to explicitly
initialize libssl and libcrypto, so this is a no-op.  This function remains
for backwards API compatibility.

</details>

**C implementation:** [fe-secure.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-117)

Source: [fe-secure.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-110) · [libpq-fe.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-434) · [LMX adapter: db.lm2:22570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22570) · [libpq-fe.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-435) · [LMX adapter: db.lm2:22570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22570)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinitSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_93f307338fee5218"></a>
## `PQinstanceData`

Gets the PGconn instance data for the provided proc.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |
| `proc` | `PGEventProc` | Registered libpq event callback identifying the application-specific event state. † |

**LMX result type:** `@`.

```c
extern void * PQinstanceData ( const PGconn * conn , PGEventProc proc )
```

**Native result:** `void *`.

**Call shape [`PQinstanceData`](../db.lm2#L23746):**

```lm2
db\sql\postgresql_libpq\PQinstanceData(input_conn input_proc)
```

<details>
<summary>Details from the library documentation</summary>

Obtain the "instance data", if any, for the event.

</details>

**C implementation:** [libpq-events.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-121)

Source: [libpq-events.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-117) · [libpq-events.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-78) · [LMX adapter: db.lm2:23738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23738) · [libpq-events.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-79) · [LMX adapter: db.lm2:23738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23738)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQinstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_eb9f0e6c4b851751"></a>
## `PQisBusy`

Routines for managing an asynchronous query

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQisBusy ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQisBusy`](../db.lm2#L24190):**

```lm2
db\sql\postgresql_libpq\PQisBusy(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

PQisBusy
Return true if PQgetResult would block waiting for input.

</details>

**C implementation:** [fe-exec.c:2048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2048)

Source: [fe-exec.c:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2042) · [libpq-fe.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-532) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [libpq-fe.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-533) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisBusy](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a8465bd2557f87b1"></a>
## `PQisnonblocking`

return the blocking status of the database connection true == nonblocking, false == blocking

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQisnonblocking ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQisnonblocking`](../db.lm2#L24457):**

```lm2
db\sql\postgresql_libpq\PQisnonblocking(input_conn)
```

**C implementation:** [fe-exec.c:4014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4014)

Source: [fe-exec.c:4009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4009) · [libpq-fe.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-560) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_552ba7505e6ffeff"></a>
## `PQisthreadsafe`

libpq is thread-safe?

### Arguments

No arguments.

**LMX result type:** `int`.

```c
extern int PQisthreadsafe ( void )
```

**Native result:** `int`.

**Call shape [`PQisthreadsafe`](../db.lm2#L23995):**

```lm2
db\sql\postgresql_libpq\PQisthreadsafe()
```

**C implementation:** [fe-exec.c:4023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4023)

Source: [fe-exec.c:4021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4021) · [libpq-fe.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-561) · [LMX adapter: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23983)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQisthreadsafe](https://www.postgresql.org/docs/18/libpq-threading.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_51a6709113661bd7"></a>
## `PQlibVersion`

Get the version of the libpq library in use

### Arguments

No arguments.

**LMX result type:** `int`.

```c
extern int PQlibVersion ( void )
```

**Native result:** `int`.

**Call shape [`PQlibVersion`](../db.lm2#L24001):**

```lm2
db\sql\postgresql_libpq\PQlibVersion()
```

<details>
<summary>Details from the library documentation</summary>

PQlibVersion: return the libpq version number

</details>

**C implementation:** [fe-misc.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-65)

Source: [fe-misc.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-61) · [libpq-fe.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-708) · [LMX adapter: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23983) · [libpq-fe.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-709) · [LMX adapter: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23983)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQlibVersion](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5efa0868403e3496"></a>
## `PQmakeEmptyPGresult`

Create and manipulate PGresults

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `status` | `ExecStatusType` | Query execution status code represented by ExecStatusType. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQmakeEmptyPGresult ( PGconn * conn , ExecStatusType status )
```

**Native result:** `PGresult *`.

**Call shape [`PQmakeEmptyPGresult`](../db.lm2#L22781):**

```lm2
db\sql\postgresql_libpq\PQmakeEmptyPGresult(input_conn input_status)
```

<details>
<summary>Details from the library documentation</summary>

PQmakeEmptyPGresult
returns a newly allocated, initialized PGresult with given status.
If conn is not NULL and status indicates an error, the conn's
errorMessage is copied.  Also, any PGEvents are copied from the conn.

Note: the logic to copy the conn's errorMessage is now vestigial;
no internal caller uses it.  However, that behavior is documented for
outside callers, so we'd better keep it.

</details>

**C implementation:** [fe-exec.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-160)

Source: [fe-exec.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-149) · [libpq-fe.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-635) · [LMX adapter: db.lm2:22773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22773) · [libpq-fe.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-636) · [LMX adapter: db.lm2:22773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22773)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQmakeEmptyPGresult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_167abcbd36f69441"></a>
## `PQmblen`

Determine length of multibyte encoded char at *s

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Start of the encoded character whose byte length or display width is requested. † |
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `int`.

```c
extern int PQmblen ( const char * s , int encoding )
```

**Native result:** `int`.

**Call shape [`PQmblen`](../db.lm2#L22672):**

```lm2
db\sql\postgresql_libpq\PQmblen(input_s input_encoding)
```

<details>
<summary>Details from the library documentation</summary>

Like pg_encoding_mblen().  Use this in callers that want the
dynamically-linked libpq's stance on encodings, even if that means
different behavior in different startups of the executable.

</details>

**C implementation:** [fe-misc.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1399)

Source: [fe-misc.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1393) · [libpq-fe.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-718) · [LMX adapter: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22657) · [libpq-fe.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-719) · [LMX adapter: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22657)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4f8444466ea33269"></a>
## `PQmblenBounded`

Same, but not more than the distance to the end of string s

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Start of the encoded character whose byte length or display width is requested. † |
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `int`.

```c
extern int PQmblenBounded ( const char * s , int encoding )
```

**Native result:** `int`.

**Call shape [`PQmblenBounded`](../db.lm2#L22679):**

```lm2
db\sql\postgresql_libpq\PQmblenBounded(input_s input_encoding)
```

<details>
<summary>Details from the library documentation</summary>

Like pg_encoding_mblen_bounded().  Use this in callers that want the
dynamically-linked libpq's stance on encodings, even if that means
different behavior in different startups of the executable.

</details>

**C implementation:** [fe-misc.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1410)

Source: [fe-misc.c:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1404) · [libpq-fe.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-721) · [LMX adapter: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22657) · [libpq-fe.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-722) · [LMX adapter: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22657)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8d25bcfd3a33d199"></a>
## `PQnfields`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQnfields`](../db.lm2#L24561):**

```lm2
db\sql\postgresql_libpq\PQnfields(input_res)
```

**C implementation:** [fe-exec.c:3520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3520)

Source: [libpq-fe.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-590) · [LMX adapter: db.lm2:24551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24551) · [testlibpq.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnfields](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1c54b57dc0028e9e"></a>
## `PQnotifies`

LISTEN/NOTIFY support

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@PGnotify`.

```c
extern PGnotify * PQnotifies ( PGconn * conn )
```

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

Send four `NOTIFY TBL2` commands from another PostgreSQL client. The accompanying SQL file shows a rule-based variant. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQnotifies`](../db.lm2#L24280):**

```lm2
db\sql\postgresql_libpq\PQnotifies(input_conn)
```

<a id="worked-capi_1c54b57dc0028e9e"></a>
**LMX example · `PQnotifies`**

Save the address returned by `PQnotifies` and check it before accessing the data.

```lm2
@db\sql\postgresql_libpq\PGnotify: address := db\sql\postgresql_libpq\PQnotifies(conn)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

PQnotifies
returns a PGnotify* structure of the latest async notification
that has not yet been handled

returns NULL, if there is currently
no unhandled async notification from the backend

the CALLER is responsible for FREE'ing the structure returned

Note that this function does not read any new data from the socket;
so usually, caller should call PQconsumeInput() first.

</details>

**C implementation:** [fe-exec.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2684)

Source: [fe-exec.c:2670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2670) · [libpq-fe.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-543) · [LMX adapter: db.lm2:24274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24274) · [libpq-fe.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-544) · [LMX adapter: db.lm2:24274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24274) · [testlibpq2.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq2.c&lang=en#line-133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnotifies](https://www.postgresql.org/docs/18/libpq-notify.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a14ba45879f8d0ca"></a>
## `PQnparams`

PQnparams: returns the number of input parameters of a prepared statement.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `int`.

```c
extern int PQnparams ( const PGresult * res )
```

**Native result:** `int`.

**Call shape [`PQnparams`](../db.lm2#L24567):**

```lm2
db\sql\postgresql_libpq\PQnparams(input_res)
```

**C implementation:** [fe-exec.c:3946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3946)

Source: [fe-exec.c:3942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3942) · [libpq-fe.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-607) · [LMX adapter: db.lm2:24551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24551)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnparams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_71abeabd8e94a5cd"></a>
## `PQntuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQntuples`](../db.lm2#L24572):**

```lm2
db\sql\postgresql_libpq\PQntuples(input_res)
```

**C implementation:** [fe-exec.c:3512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3512)

Source: [libpq-fe.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-589) · [LMX adapter: db.lm2:24551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24551) · [testlibpq.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQntuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b9e0d4879b63ac42"></a>
## `PQoidStatus`

old and ugly

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `@char`.

```c
extern char * PQoidStatus ( const PGresult * res )
```

**Native result:** `char *`.

**Call shape [`PQoidStatus`](../db.lm2#L24582):**

```lm2
db\sql\postgresql_libpq\PQoidStatus(input_res)
```

<details>
<summary>Details from the library documentation</summary>

PQoidStatus -
if the last command was an INSERT, return the oid string
if not, return ""

</details>

**C implementation:** [fe-exec.c:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3796)

Source: [fe-exec.c:3790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3790) · [libpq-fe.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-601) · [LMX adapter: db.lm2:24576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24576)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoidStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1b8dba7f43977f57"></a>
## `PQoidValue`

new and improved

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `Oid`.

```c
extern Oid PQoidValue ( const PGresult * res )
```

**Native result:** `Oid`.

**Call shape [`PQoidValue`](../db.lm2#L24547):**

```lm2
db\sql\postgresql_libpq\PQoidValue(input_res)
```

<details>
<summary>Details from the library documentation</summary>

PQoidValue -
a perhaps preferable form of the above which just returns
an Oid type

</details>

**C implementation:** [fe-exec.c:3824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3824)

Source: [fe-exec.c:3818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3818) · [libpq-fe.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-602) · [LMX adapter: db.lm2:24541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24541)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoidValue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_659cd3481e2a06ac"></a>
## `PQoptions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQoptions ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQoptions`](../db.lm2#L24505):**

```lm2
db\sql\postgresql_libpq\PQoptions(input_conn)
```

**C implementation:** [fe-connect.c:7573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7573)

Source: [libpq-fe.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-406) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoptions](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6a20c39eea6ac8ad"></a>
## `PQparameterStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |
| `paramName` | `const: @char` | Server run-time parameter name whose reported value is requested. † |

**LMX result type:** `const: @char`.

```c
extern const char * PQparameterStatus ( const PGconn * conn , const char * paramName )
```

**Native result:** `const char *`.

**Call shape [`PQparameterStatus`](../db.lm2#L23758):**

```lm2
db\sql\postgresql_libpq\PQparameterStatus(input_conn input_paramName)
```

**C implementation:** [fe-connect.c:7599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7599)

Source: [libpq-fe.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-409) · [LMX adapter: db.lm2:23751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23751)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQparameterStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8b8b260757aca338"></a>
## `PQparamtype`

PQparamtype: returns type Oid of the specified statement parameter.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `param_num` | `int` | Zero-based parameter index in the prepared-statement description. † |

**LMX result type:** `Oid`.

```c
extern Oid PQparamtype ( const PGresult * res , int param_num )
```

**Native result:** `Oid`.

**Call shape [`PQparamtype`](../db.lm2#L23880):**

```lm2
db\sql\postgresql_libpq\PQparamtype(input_res input_param_num)
```

**C implementation:** [fe-exec.c:3957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3957)

Source: [fe-exec.c:3953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3953) · [libpq-fe.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-608) · [LMX adapter: db.lm2:23872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23872)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQparamtype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fe7ea39cdccb8474"></a>
## `PQpass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQpass ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQpass`](../db.lm2#L24510):**

```lm2
db\sql\postgresql_libpq\PQpass(input_conn)
```

**C implementation:** [fe-connect.c:7494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7494)

Source: [libpq-fe.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-401) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpass](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6e2d3baf67cf8618"></a>
## `PQping`

PQping

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conninfo` | `const: @char` | Connection specification containing PostgreSQL connection keywords or a connection URI. † |

**LMX result type:** `PGPing`.

```c
extern PGPing PQping ( const char * conninfo )
```

**Native result:** `PGPing`.

**Call shape [`PQping`](../db.lm2#L22510):**

```lm2
db\sql\postgresql_libpq\PQping(input_conninfo)
```

<details>
<summary>Details from the library documentation</summary>

check server status, accepting parameters identical to PQconnectdb

</details>

**C implementation:** [fe-connect.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-836)

Source: [fe-connect.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-830) · [libpq-fe.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-562) · [LMX adapter: db.lm2:22503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22503)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQping](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f7efc3a945203fa4"></a>
## `PQpingParams`

PQpingParams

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

**Native result:** `PGPing`.

**Call shape [`PQpingParams`](../db.lm2#L22631):**

```lm2
db\sql\postgresql_libpq\PQpingParams(input_keywords input_values input_expand_dbname)
```

<details>
<summary>Details from the library documentation</summary>

check server status, accepting parameters identical to PQconnectdbParams

</details>

**C implementation:** [fe-connect.c:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-783)

Source: [fe-connect.c:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-777) · [libpq-fe.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-563) · [LMX adapter: db.lm2:22622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22622)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpingParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a1726c6d25f486d3"></a>
## `PQpipelineStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `PGpipelineStatus`.

```c
extern PGpipelineStatus PQpipelineStatus ( const PGconn * conn )
```

**Native result:** `PGpipelineStatus`.

**Call shape [`PQpipelineStatus`](../db.lm2#L24417):**

```lm2
db\sql\postgresql_libpq\PQpipelineStatus(input_conn)
```

**C implementation:** [fe-connect.c:7688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7688)

Source: [libpq-fe.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-417) · [LMX adapter: db.lm2:24412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24412)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpipelineStatus](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6eba9f66de093279"></a>
## `PQpipelineSync`

PQpipelineSync Send a Sync message as part of a pipeline, and flush to server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQpipelineSync ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQpipelineSync`](../db.lm2#L24196):**

```lm2
db\sql\postgresql_libpq\PQpipelineSync(input_conn)
```

**C implementation:** [fe-exec.c:3303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3303)

Source: [fe-exec.c:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3298) · [libpq-fe.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-539) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQpipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_608f8b8d54740278"></a>
## `PQport`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQport ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQport`](../db.lm2#L24515):**

```lm2
db\sql\postgresql_libpq\PQport(input_conn)
```

**C implementation:** [fe-connect.c:7547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7547)

Source: [libpq-fe.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-404) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQport](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bc7928d0325a346f"></a>
## `PQprepare`

PQprepare Creates a prepared statement by issuing a Parse message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmtName` | `const: @char` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |
| `query` | `const: @char` | SQL command text sent to PostgreSQL for preparation or execution. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramTypes` | `const: @Oid` | Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it. † |

**LMX result type:** `@PGresult`.

```c
extern PGresult * PQprepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

**Native result:** `PGresult *`.

**Call shape [`PQprepare`](../db.lm2#L23181):**

```lm2
db\sql\postgresql_libpq\PQprepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
```

<details>
<summary>Details from the library documentation</summary>

If the query was not even sent, return NULL; conn->errorMessage is set to
a relevant message.
If the query was sent, a new PGresult is returned (which could indicate
either success or failure).
The user is responsible for freeing the PGresult via PQclear()
when done with it.

</details>

**C implementation:** [fe-exec.c:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2323)

Source: [fe-exec.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2311) · [libpq-fe.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-495) · [LMX adapter: db.lm2:23167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23167)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprepare](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2014a73354f65f9c"></a>
## `PQprint`

=== in fe-print.c ===

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fout` | `@FILE` | output stream |
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `po` | `const: @PQprintOpt` | Formatting options for the query-result table, including headers, field separators, alignment and output style. † |

```c
extern void PQprint ( FILE * fout , const PGresult * res , const PQprintOpt * po )
```

**Native result:** `void`.

**Call shape [`PQprint`](../db.lm2#L22753):**

```lm2
db\sql\postgresql_libpq\PQprint(input_fout input_res input_po)
```

<details>
<summary>Details from the library documentation</summary>

PQprint()

Format results of a query for printing.

PQprintOpt is a typedef (structure) that contains
various flags and options. consult libpq-fe.h for
details

This function should probably be removed sometime since psql
doesn't use it anymore. It is unclear to what extent this is used
by external clients, however.

</details>

**C implementation:** [fe-print.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-69)

Source: [fe-print.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-55) · [libpq-fe.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-662) · [LMX adapter: db.lm2:22743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22743) · [libpq-fe.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-664) · [LMX adapter: db.lm2:22743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22743)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprint](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_de477fb6bc7fe76f"></a>
## `PQprintTuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `fout` | `@FILE` | output stream |
| `PrintAttNames` | `int` | print attribute names or not |
| `TerseOutput` | `int` | delimiter bars or not? |
| `colWidth` | `int` | width of column, if 0, use variable width |

```c
extern void PQprintTuples ( const PGresult * res , FILE * fout , int PrintAttNames , int TerseOutput , int colWidth )
```

**Native result:** `void`.

**Call shape [`PQprintTuples`](../db.lm2#L23962):**

```lm2
db\sql\postgresql_libpq\PQprintTuples(input_res input_fout input_PrintAttNames input_TerseOutput input_colWidth)
```

**C implementation:** [fe-print.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-702)

Source: [libpq-fe.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-678) · [LMX adapter: db.lm2:23952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23952) · [fe-print.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-704) · [fe-print.c:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-705) · [fe-print.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-706) · [fe-print.c:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=en#line-703)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1536917162c64970"></a>
## `PQprotocolVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQprotocolVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQprotocolVersion`](../db.lm2#L24462):**

```lm2
db\sql\postgresql_libpq\PQprotocolVersion(input_conn)
```

**C implementation:** [fe-connect.c:7614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7614)

Source: [libpq-fe.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-411) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQprotocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dc07b41fde6a582f"></a>
## `PQputCopyData`

Routines for copy in/out

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `buffer` | `const: @char` | Source bytes to send in the COPY stream. † |
| `nbytes` | `int` | Amount of data measured in bytes. † |

**LMX result type:** `int`.

```c
extern int PQputCopyData ( PGconn * conn , const char * buffer , int nbytes )
```

**Native result:** `int`.

**Call shape [`PQputCopyData`](../db.lm2#L23196):**

```lm2
db\sql\postgresql_libpq\PQputCopyData(input_conn input_buffer input_nbytes)
```

<details>
<summary>Details from the library documentation</summary>

PQputCopyData - send some data to the backend during COPY IN or COPY BOTH

Returns 1 if successful, 0 if data could not be sent (only possible
in nonblock mode), or -1 if an error occurs.

</details>

**C implementation:** [fe-exec.c:2712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2712)

Source: [fe-exec.c:2705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2705) · [libpq-fe.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-546) · [LMX adapter: db.lm2:23186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23186) · [libpq-fe.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-547) · [LMX adapter: db.lm2:23186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23186)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d8bd8e97a94ab97e"></a>
## `PQputCopyEnd`

PQputCopyEnd - send EOF indication to the backend during COPY IN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `errormsg` | `const: @char` | Error message to report when aborting COPY; absence indicates normal completion. † |

**LMX result type:** `int`.

```c
extern int PQputCopyEnd ( PGconn * conn , const char * errormsg )
```

**Native result:** `int`.

**Call shape [`PQputCopyEnd`](../db.lm2#L22958):**

```lm2
db\sql\postgresql_libpq\PQputCopyEnd(input_conn input_errormsg)
```

<details>
<summary>Details from the library documentation</summary>

After calling this, use PQgetResult() to check command completion status.

Returns 1 if successful, or -1 if an error occurs.

</details>

**C implementation:** [fe-exec.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2766)

Source: [fe-exec.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2758) · [libpq-fe.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-548) · [LMX adapter: db.lm2:22950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22950)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputCopyEnd](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8c4e46202d2e9589"></a>
## `PQputline`

PQputline -- sends a string to the backend during COPY IN. Returns 0 if OK, EOF if not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `string` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `int`.

```c
extern int PQputline ( PGconn * conn , const char * string )
```

**Native result:** `int`.

**Call shape [`PQputline`](../db.lm2#L23088):**

```lm2
db\sql\postgresql_libpq\PQputline(input_conn input_string)
```

<details>
<summary>Details from the library documentation</summary>

This is deprecated primarily because the return convention doesn't allow
caller to tell the difference between a hard error and a nonblock-mode
send failure.

</details>

**C implementation:** [fe-exec.c:2935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2935)

Source: [fe-exec.c:2926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2926) · [libpq-fe.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-553) · [LMX adapter: db.lm2:23080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23080)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bb0dc4c26c535b9a"></a>
## `PQputnbytes`

PQputnbytes -- like PQputline, but buffer need not be null-terminated. Returns 0 if OK, EOF if not.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `buffer` | `const: @char` | Source bytes to send in the COPY stream. † |
| `nbytes` | `int` | Amount of data measured in bytes. † |

**LMX result type:** `int`.

```c
extern int PQputnbytes ( PGconn * conn , const char * buffer , int nbytes )
```

**Native result:** `int`.

**Call shape [`PQputnbytes`](../db.lm2#L23204):**

```lm2
db\sql\postgresql_libpq\PQputnbytes(input_conn input_buffer input_nbytes)
```

**C implementation:** [fe-exec.c:2945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2945)

Source: [fe-exec.c:2940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2940) · [libpq-fe.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-555) · [LMX adapter: db.lm2:23186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23186)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQputnbytes](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a6ab7031e747b0a8"></a>
## `PQregisterEventProc`

Registers an event proc with the given PGconn.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `proc` | `PGEventProc` | Registered libpq event callback identifying the application-specific event state. † |
| `name` | `const: @char` | Diagnostic name of the registered libpq event handler. † |
| `passThrough` | `@` | Application context passed to the registered libpq event handler. † |

**LMX result type:** `int`.

```c
extern int PQregisterEventProc ( PGconn * conn , PGEventProc proc , const char * name , void * passThrough )
```

**Native result:** `int`.

**Call shape [`PQregisterEventProc`](../db.lm2#L22866):**

```lm2
db\sql\postgresql_libpq\PQregisterEventProc(input_conn input_proc input_name input_passThrough)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [libpq-events.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-40)

Source: [libpq-events.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-21) · [libpq-events.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-71) · [LMX adapter: db.lm2:22854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22854) · [libpq-events.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-72) · [LMX adapter: db.lm2:22854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22854)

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

**Call shape [`PQregisterThreadLock`](../db.lm2#L24054):**

```lm2
db\sql\postgresql_libpq\PQregisterThreadLock(input_newhandler)
```

**C implementation:** [fe-connect.c:8302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-8302)

Source: [libpq-fe.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-470) · [LMX adapter: db.lm2:24048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24048)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_24f9f58d02f19d73"></a>
## `PQrequestCancel`

deprecated version of PQcancel; not thread-safe

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQrequestCancel ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQrequestCancel`](../db.lm2#L24202):**

```lm2
db\sql\postgresql_libpq\PQrequestCancel(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

PQrequestCancel: old, not thread-safe function for requesting query cancel

Returns true if able to send the cancel request, false if not.

On failure, the error message is saved in conn->errorMessage; this means
that this can't be used when there might be other active operations on
the connection object.

NOTE: error messages will be cut off at the current size of the
error message buffer, since we dare not try to expand conn->errorMessage!

</details>

**C implementation:** [fe-cancel.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-752)

Source: [fe-cancel.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-739) · [libpq-fe.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-395) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [libpq-fe.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-396) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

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

**Call shape [`PQresStatus`](../db.lm2#L22214):**

```lm2
db\sql\postgresql_libpq\PQresStatus(input_status)
```

**C implementation:** [fe-exec.c:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3450)

Source: [libpq-fe.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-583) · [LMX adapter: db.lm2:22209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2a5e68a16c1c201c"></a>
## `PQreset`

Synchronous (blocking)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

```c
extern void PQreset ( PGconn * conn )
```

**Native result:** `void`.

**Call shape [`PQreset`](../db.lm2#L24316):**

```lm2
db\sql\postgresql_libpq\PQreset(input_conn)
```

<details>
<summary>Details from the library documentation</summary>

PQreset: resets the connection to the backend by closing the
existing connection and creating a new one.

</details>

**C implementation:** [fe-connect.c:5321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5321)

Source: [fe-connect.c:5316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5316) · [libpq-fe.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-365) · [LMX adapter: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24305) · [libpq-fe.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-366) · [LMX adapter: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24305)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQreset](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c1e3bbf5e177a551"></a>
## `PQresetPoll`

PQresetPoll: resets the connection to the backend closes the existing connection and makes a new one

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQresetPoll ( PGconn * conn )
```

**Native result:** `PostgresPollingStatusType`.

**Call shape [`PQresetPoll`](../db.lm2#L24133):**

```lm2
db\sql\postgresql_libpq\PQresetPoll(input_conn)
```

**C implementation:** [fe-connect.c:5373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5373)

Source: [fe-connect.c:5367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5367) · [libpq-fe.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-363) · [LMX adapter: db.lm2:24121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresetPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fb6b9afa7f627f9e"></a>
## `PQresetStart`

Asynchronous (non-blocking)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQresetStart ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQresetStart`](../db.lm2#L24208):**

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

**C implementation:** [fe-connect.c:5354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5354)

Source: [fe-connect.c:5347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-5347) · [libpq-fe.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-361) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [libpq-fe.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-362) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresetStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6599626b902f959a"></a>
## `PQresultAlloc`

pqResultAlloc - exported routine to allocate local storage in a PGresult.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `nBytes` | `size_t` | Number of bytes to allocate with the lifetime of the result object. † |

**LMX result type:** `@`.

```c
extern void * PQresultAlloc ( PGresult * res , size_t nBytes )
```

**Native result:** `void *`.

**Call shape [`PQresultAlloc`](../db.lm2#L23702):**

```lm2
db\sql\postgresql_libpq\PQresultAlloc(input_res input_nBytes)
```

<details>
<summary>Details from the library documentation</summary>

We force all such allocations to be maxaligned, since we don't know
whether the value might be binary.

</details>

**C implementation:** [fe-exec.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-544)

Source: [fe-exec.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-537) · [libpq-fe.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-639) · [LMX adapter: db.lm2:23694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23694)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultAlloc](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_086dd6fd63d07323"></a>
## `PQresultErrorField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `fieldcode` | `int` | PG_DIAG_* code selecting a particular server error-diagnostic field. † |

**LMX result type:** `@char`.

```c
extern char * PQresultErrorField ( const PGresult * res , int fieldcode )
```

**Native result:** `char *`.

**Call shape [`PQresultErrorField`](../db.lm2#L23868):**

```lm2
db\sql\postgresql_libpq\PQresultErrorField(input_res input_fieldcode)
```

**C implementation:** [fe-exec.c:3497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3497)

Source: [libpq-fe.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-588) · [LMX adapter: db.lm2:23861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23861)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultErrorField](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d426753168b4a60d"></a>
## `PQresultErrorMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `@char`.

```c
extern char * PQresultErrorMessage ( const PGresult * res )
```

**Native result:** `char *`.

**Call shape [`PQresultErrorMessage`](../db.lm2#L24587):**

```lm2
db\sql\postgresql_libpq\PQresultErrorMessage(input_res)
```

**C implementation:** [fe-exec.c:3458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3458)

Source: [libpq-fe.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-584) · [LMX adapter: db.lm2:24576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24576)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f33a274741a4c5ab"></a>
## `PQresultInstanceData`

Gets the PGresult instance data for the provided proc.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `proc` | `PGEventProc` | Registered libpq event callback identifying the application-specific event state. † |

**LMX result type:** `@`.

```c
extern void * PQresultInstanceData ( const PGresult * result , PGEventProc proc )
```

**Native result:** `void *`.

**Call shape [`PQresultInstanceData`](../db.lm2#L23771):**

```lm2
db\sql\postgresql_libpq\PQresultInstanceData(input_result input_proc)
```

<details>
<summary>Details from the library documentation</summary>

Obtain the "instance data", if any, for the event.

</details>

**C implementation:** [libpq-events.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-165)

Source: [libpq-events.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-161) · [libpq-events.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-84) · [LMX adapter: db.lm2:23763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23763) · [libpq-events.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-85) · [LMX adapter: db.lm2:23763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23763)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0c74532658c20014"></a>
## `PQresultMemorySize`

PQresultMemorySize - Returns total space allocated for the PGresult.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `size_t`.

```c
extern size_t PQresultMemorySize ( const PGresult * res )
```

**Native result:** `size_t`.

**Call shape [`PQresultMemorySize`](../db.lm2#L24597):**

```lm2
db\sql\postgresql_libpq\PQresultMemorySize(input_res)
```

<a id="worked-capi_0c74532658c20014"></a>
**LMX example · `PQresultMemorySize`**

Compare the result of `PQresultMemorySize` with a threshold of 16, including the boundary.

```lm2
size_t: measured := db\sql\postgresql_libpq\PQresultMemorySize(res)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [fe-exec.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-669)

Source: [fe-exec.c:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-664) · [libpq-fe.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-640) · [LMX adapter: db.lm2:24591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24591)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultMemorySize](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_25ba80f8b21d591c"></a>
## `PQresultSetInstanceData`

Sets the PGresult instance data for the provided proc to data.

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

**Native result:** `int`.

**Call shape [`PQresultSetInstanceData`](../db.lm2#L23653):**

```lm2
db\sql\postgresql_libpq\PQresultSetInstanceData(input_result input_proc input_data)
```

<details>
<summary>Details from the library documentation</summary>

Set some "instance data" for an event within a PGresult.
Returns nonzero on success, zero on failure.

</details>

**C implementation:** [libpq-events.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-142)

Source: [libpq-events.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-137) · [libpq-events.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-81) · [LMX adapter: db.lm2:23643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23643) · [libpq-events.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-82) · [LMX adapter: db.lm2:23643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23643)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultSetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7caee68362a66b3e"></a>
## `PQresultStatus`

Accessor functions for PGresult objects

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |

**LMX result type:** `ExecStatusType`.

```c
extern ExecStatusType PQresultStatus ( const PGresult * res )
```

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQresultStatus`](../db.lm2#L24537):**

```lm2
db\sql\postgresql_libpq\PQresultStatus(input_res)
```

<details>
<summary>Details from the library documentation</summary>

====== accessor funcs for PGresult ========

</details>

**C implementation:** [fe-exec.c:3442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3442)

Source: [fe-exec.c:3439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3439) · [libpq-fe.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-581) · [LMX adapter: db.lm2:24531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24531) · [libpq-fe.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-582) · [LMX adapter: db.lm2:24531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24531) · [testlibpq.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_db30008ed106c43f"></a>
## `PQresultVerboseErrorMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `const: @PGresult` | PostgreSQL command result, including status, column metadata and returned rows. † |
| `verbosity` | `PGVerbosity` | Detail level used when formatting PostgreSQL error messages. † |
| `show_context` | `PGContextVisibility` | Policy controlling inclusion of PostgreSQL error-context details. † |

**LMX result type:** `@char`.

```c
extern char * PQresultVerboseErrorMessage ( const PGresult * res , PGVerbosity verbosity , PGContextVisibility show_context )
```

**Native result:** `char *`.

**Call shape [`PQresultVerboseErrorMessage`](../db.lm2#L23785):**

```lm2
db\sql\postgresql_libpq\PQresultVerboseErrorMessage(input_res input_verbosity input_show_context)
```

**C implementation:** [fe-exec.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3466)

Source: [libpq-fe.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-585) · [LMX adapter: db.lm2:23776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23776)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultVerboseErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1574e6bb85dda079"></a>
## `PQsendClosePortal`

PQsendClosePortal Submit a Close Portal command, but don't wait for it to finish

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `portal` | `const: @char` | Server portal name identifying an active query execution/cursor. † |

**LMX result type:** `int`.

```c
extern int PQsendClosePortal ( PGconn * conn , const char * portal )
```

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendClosePortal`](../db.lm2#L22983):**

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

**C implementation:** [fe-exec.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2586)

Source: [fe-exec.c:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2578) · [libpq-fe.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-620) · [LMX adapter: db.lm2:22974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22974)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendClosePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_18d98ab5b962c8d6"></a>
## `PQsendClosePrepared`

PQsendClosePrepared Submit a Close Statement command, but don't wait for it to finish

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmt` | `const: @char` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |

**LMX result type:** `int`.

```c
extern int PQsendClosePrepared ( PGconn * conn , const char * stmt )
```

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendClosePrepared`](../db.lm2#L23049):**

```lm2
db\sql\postgresql_libpq\PQsendClosePrepared(input_conn input_stmt)
```

**C implementation:** [fe-exec.c:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2573)

Source: [fe-exec.c:2565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2565) · [libpq-fe.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-619) · [LMX adapter: db.lm2:23040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23040)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendClosePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5769a7bbf6a50c23"></a>
## `PQsendDescribePortal`

PQsendDescribePortal Submit a Describe Portal command, but don't wait for it to finish

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `portal` | `const: @char` | Server portal name identifying an active query execution/cursor. † |

**LMX result type:** `int`.

```c
extern int PQsendDescribePortal ( PGconn * conn , const char * portal )
```

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendDescribePortal`](../db.lm2#L22991):**

```lm2
db\sql\postgresql_libpq\PQsendDescribePortal(input_conn input_portal)
```

<a id="worked-capi_5769a7bbf6a50c23"></a>
**LMX example · `PQsendDescribePortal`**

Compare the result of `PQsendDescribePortal` with a reference value `expected` of the same type.

```lm2
int:
    observed := db\sql\postgresql_libpq\PQsendDescribePortal(conn portal)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [fe-exec.c:2521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2521)

Source: [fe-exec.c:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2513) · [libpq-fe.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-614) · [LMX adapter: db.lm2:22974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22974)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendDescribePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_45aaef07403f834e"></a>
## `PQsendDescribePrepared`

PQsendDescribePrepared Submit a Describe Statement command, but don't wait for it to finish

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmt` | `const: @char` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |

**LMX result type:** `int`.

```c
extern int PQsendDescribePrepared ( PGconn * conn , const char * stmt )
```

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendDescribePrepared`](../db.lm2#L23057):**

```lm2
db\sql\postgresql_libpq\PQsendDescribePrepared(input_conn input_stmt)
```

**C implementation:** [fe-exec.c:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2508)

Source: [fe-exec.c:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2500) · [libpq-fe.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-613) · [LMX adapter: db.lm2:23040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23040)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendDescribePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dc3d7031404d37d9"></a>
## `PQsendFlushRequest`

PQsendFlushRequest Send request for server to flush its buffer. Useful in pipeline mode when a sync point is not desired.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsendFlushRequest ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQsendFlushRequest`](../db.lm2#L24215):**

```lm2
db\sql\postgresql_libpq\PQsendFlushRequest(input_conn)
```

**C implementation:** [fe-exec.c:3402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3402)

Source: [fe-exec.c:3396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3396) · [libpq-fe.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-540) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendFlushRequest](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_500ec2cf085a9f76"></a>
## `PQsendPipelineSync`

PQsendPipelineSync Send a Sync message as part of a pipeline, without flushing to server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsendPipelineSync ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQsendPipelineSync`](../db.lm2#L24221):**

```lm2
db\sql\postgresql_libpq\PQsendPipelineSync(input_conn)
```

**C implementation:** [fe-exec.c:3313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3313)

Source: [fe-exec.c:3308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3308) · [libpq-fe.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-541) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendPipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f7b62e287666405b"></a>
## `PQsendPrepare`

PQsendPrepare Submit a Parse message, but don't wait for it to finish

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmtName` | `const: @char` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |
| `query` | `const: @char` | SQL command text sent to PostgreSQL for preparation or execution. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramTypes` | `const: @Oid` | Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it. † |

**LMX result type:** `int`.

```c
extern int PQsendPrepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

**Call shape [`PQsendPrepare`](../db.lm2#L23163):**

```lm2
db\sql\postgresql_libpq\PQsendPrepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
```

**C implementation:** [fe-exec.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1553)

Source: [fe-exec.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1545) · [libpq-fe.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-518) · [LMX adapter: db.lm2:23148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23148)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendPrepare](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_21d3c3e6b8fb80da"></a>
## `PQsendQuery`

Interface for multiple-result or asynchronous queries

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `query` | `const: @char` | SQL command text sent to PostgreSQL for preparation or execution. † |

**LMX result type:** `int`.

```c
extern int PQsendQuery ( PGconn * conn , const char * query )
```

**Result:** 1 if successfully submitted
0 if error (conn->errorMessage is set)

PQsendQueryContinue is a non-exported version that behaves identically
except that it doesn't reset conn->errorMessage.

**Call shape [`PQsendQuery`](../db.lm2#L23024):**

```lm2
db\sql\postgresql_libpq\PQsendQuery(input_conn input_query)
```

<a id="worked-capi_21d3c3e6b8fb80da"></a>
**LMX example · `PQsendQuery`**

Compare the result of `PQsendQuery` with a reference value `expected` of the same type.

```lm2
int:
    observed := db\sql\postgresql_libpq\PQsendQuery(conn query)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

PQsendQuery
Submit a query, but don't wait for it to finish

</details>

**C implementation:** [fe-exec.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1433)

Source: [fe-exec.c:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1422) · [libpq-fe.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-506) · [LMX adapter: db.lm2:23014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23014) · [libpq-fe.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-509) · [LMX adapter: db.lm2:23014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23014)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQuery](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f666e02076d960fb"></a>
## `PQsendQueryParams`

PQsendQueryParams Like PQsendQuery, but use extended query protocol so we can pass parameters

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `command` | `const: @char` | SQL command text sent to PostgreSQL for preparation or execution. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramTypes` | `const: @Oid` | Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it. † |
| `paramValues` | `const_char_ptr_const_ptr` | Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format. † |
| `paramLengths` | `const: @int` | Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings. † |
| `paramFormats` | `const: @int` | Per-parameter format codes: 0 for text and 1 for binary. † |
| `resultFormat` | `int` | Requested result-field format: 0 for text or 1 for binary. † |

**LMX result type:** `int`.

```c
extern int PQsendQueryParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

**Native result:** `int`.

**Call shape [`PQsendQueryParams`](../db.lm2#L23280):**

```lm2
db\sql\postgresql_libpq\PQsendQueryParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

**C implementation:** [fe-exec.c:1509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1509)

Source: [fe-exec.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1504) · [libpq-fe.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-510) · [LMX adapter: db.lm2:23258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23258)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQueryParams](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_58f09a7b71f4a2ea"></a>
## `PQsendQueryPrepared`

PQsendQueryPrepared Like PQsendQuery, but execute a previously prepared statement, using extended query protocol so we can pass parameters

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `stmtName` | `const: @char` | Server-side prepared-statement name; the empty name selects the unnamed statement. † |
| `nParams` | `int` | Number of SQL parameters described by the accompanying parameter arrays. † |
| `paramValues` | `const_char_ptr_const_ptr` | Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format. † |
| `paramLengths` | `const: @int` | Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings. † |
| `paramFormats` | `const: @int` | Per-parameter format codes: 0 for text and 1 for binary. † |
| `resultFormat` | `int` | Requested result-field format: 0 for text or 1 for binary. † |

**LMX result type:** `int`.

```c
extern int PQsendQueryPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

**Native result:** `int`.

**Call shape [`PQsendQueryPrepared`](../db.lm2#L23229):**

```lm2
db\sql\postgresql_libpq\PQsendQueryPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

**C implementation:** [fe-exec.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1650)

Source: [fe-exec.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1644) · [libpq-fe.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-521) · [LMX adapter: db.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Prepared statement](https://en.wikipedia.org/wiki/Prepared_statement) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsendQueryPrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_49d20a699dab8821"></a>
## `PQserverVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQserverVersion ( const PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQserverVersion`](../db.lm2#L24467):**

```lm2
db\sql\postgresql_libpq\PQserverVersion(input_conn)
```

**C implementation:** [fe-connect.c:7634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7634)

Source: [libpq-fe.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-413) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421)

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

**Call shape [`PQsetAuthDataHook`](../db.lm2#L22416):**

```lm2
db\sql\postgresql_libpq\PQsetAuthDataHook(input_hook)
```

**C implementation:** [fe-auth.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1597)

Source: [libpq-fe.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-815) · [LMX adapter: db.lm2:22411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22411)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_27d2dc7177d1c7fd"></a>
## `PQsetChunkedRowsMode`

Select chunked results processing mode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `chunkSize` | `int` | Maximum number of result rows returned together in each chunk. † |

**LMX result type:** `int`.

```c
extern int PQsetChunkedRowsMode ( PGconn * conn , int chunkSize )
```

**Native result:** `int`.

**Call shape [`PQsetChunkedRowsMode`](../db.lm2#L23368):**

```lm2
db\sql\postgresql_libpq\PQsetChunkedRowsMode(input_conn input_chunkSize)
```

**C implementation:** [fe-exec.c:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1982)

Source: [fe-exec.c:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1978) · [libpq-fe.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-529) · [LMX adapter: db.lm2:23360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23360)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetChunkedRowsMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c0ec5f7560a1f09c"></a>
## `PQsetClientEncoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `encoding` | `const: @char` | Name of the character encoding to use between the client and server. † |

**LMX result type:** `int`.

```c
extern int PQsetClientEncoding ( PGconn * conn , const char * encoding )
```

**Native result:** `int`.

**Call shape [`PQsetClientEncoding`](../db.lm2#L22946):**

```lm2
db\sql\postgresql_libpq\PQsetClientEncoding(input_conn input_encoding)
```

**C implementation:** [fe-connect.c:7742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7742)

Source: [libpq-fe.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-422) · [LMX adapter: db.lm2:22939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22939)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetClientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d6ef48a0451aaa70"></a>
## `PQsetErrorContextVisibility`

Set CONTEXT visibility for PQerrorMessage and PQresultErrorMessage

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `show_context` | `PGContextVisibility` | Policy controlling inclusion of PostgreSQL error-context details. † |

**LMX result type:** `PGContextVisibility`.

```c
extern PGContextVisibility PQsetErrorContextVisibility ( PGconn * conn , PGContextVisibility show_context )
```

**Native result:** `PGContextVisibility`.

**Call shape [`PQsetErrorContextVisibility`](../db.lm2#L22849):**

```lm2
db\sql\postgresql_libpq\PQsetErrorContextVisibility(input_conn input_show_context)
```

**C implementation:** [fe-connect.c:7796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7796)

Source: [libpq-fe.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-449) · [LMX adapter: db.lm2:22841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22841) · [libpq-fe.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-450) · [LMX adapter: db.lm2:22841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22841)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetErrorContextVisibility](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_07be57f94f2e4840"></a>
## `PQsetErrorVerbosity`

Set verbosity for PQerrorMessage and PQresultErrorMessage

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `verbosity` | `PGVerbosity` | Detail level used when formatting PostgreSQL error messages. † |

**LMX result type:** `PGVerbosity`.

```c
extern PGVerbosity PQsetErrorVerbosity ( PGconn * conn , PGVerbosity verbosity )
```

**Native result:** `PGVerbosity`.

**Call shape [`PQsetErrorVerbosity`](../db.lm2#L22894):**

```lm2
db\sql\postgresql_libpq\PQsetErrorVerbosity(input_conn input_verbosity)
```

**C implementation:** [fe-connect.c:7784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7784)

Source: [libpq-fe.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-446) · [LMX adapter: db.lm2:22886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22886) · [libpq-fe.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-447) · [LMX adapter: db.lm2:22886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22886)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetErrorVerbosity](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dae8f0e0d686e8d4"></a>
## `PQsetInstanceData`

Sets the PGconn instance data for the provided proc to data.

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

**Native result:** `int`.

**Call shape [`PQsetInstanceData`](../db.lm2#L22881):**

```lm2
db\sql\postgresql_libpq\PQsetInstanceData(input_conn input_proc input_data)
```

<details>
<summary>Details from the library documentation</summary>

Set some "instance data" for an event within a PGconn.
Returns nonzero on success, zero on failure.

</details>

**C implementation:** [libpq-events.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-98)

Source: [libpq-events.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-93) · [libpq-events.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-75) · [LMX adapter: db.lm2:22871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22871) · [libpq-events.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=en#line-76) · [LMX adapter: db.lm2:22871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22871)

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

**Call shape [`PQsetNoticeProcessor`](../db.lm2#L22908):**

```lm2
db\sql\postgresql_libpq\PQsetNoticeProcessor(input_conn input_proc input_arg)
```

**C implementation:** [fe-connect.c:7825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7825)

Source: [libpq-fe.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-457) · [LMX adapter: db.lm2:22899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22899)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetNoticeProcessor](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7052b33d44523309"></a>
## `PQsetNoticeReceiver`

Override default notice handling routines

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

**Native result:** `PQnoticeReceiver`.

**Call shape [`PQsetNoticeReceiver`](../db.lm2#L22923):**

```lm2
db\sql\postgresql_libpq\PQsetNoticeReceiver(input_conn input_proc input_arg)
```

**C implementation:** [fe-connect.c:7808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7808)

Source: [libpq-fe.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-453) · [LMX adapter: db.lm2:22913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22913) · [libpq-fe.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-454) · [LMX adapter: db.lm2:22913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22913)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetNoticeReceiver](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7d50885762e6316c"></a>
## `PQsetResultAttrs`

PQsetResultAttrs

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

**Native result:** `int`.

**Call shape [`PQsetResultAttrs`](../db.lm2#L23689):**

```lm2
db\sql\postgresql_libpq\PQsetResultAttrs(input_res input_numAttributes input_attDescs)
```

<details>
<summary>Details from the library documentation</summary>

Set the attributes for a given result.  This function fails if there are
already attributes contained in the provided result.  The call is
ignored if numAttributes is zero or attDescs is NULL.  If the
function fails, it returns zero.  If the function succeeds, it
returns a non-zero value.

</details>

**C implementation:** [fe-exec.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-250)

Source: [fe-exec.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-240) · [libpq-fe.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-638) · [LMX adapter: db.lm2:23678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23678)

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

**Call shape [`PQsetSSLKeyPassHook_OpenSSL`](../db.lm2#L22486):**

```lm2
db\sql\postgresql_libpq\PQsetSSLKeyPassHook_OpenSSL(input_hook)
```

**C implementation — source variants:** [fe-secure-openssl.c:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1960) · [fe-secure.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-491)

Source: [libpq-fe.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-830) · [LMX adapter: db.lm2:22481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22481)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_08731f9fe29d51bf"></a>
## `PQsetSingleRowMode`

Select row-by-row processing mode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsetSingleRowMode ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQsetSingleRowMode`](../db.lm2#L24227):**

```lm2
db\sql\postgresql_libpq\PQsetSingleRowMode(input_conn)
```

**C implementation:** [fe-exec.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1965)

Source: [fe-exec.c:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1961) · [libpq-fe.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-528) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetSingleRowMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1c5cd23286110e49"></a>
## `PQsetTraceFlags`

redact portions of some messages, for testing frameworks

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `flags` | `int` | Bit mask selecting which result contents to copy or which protocol trace details to include, as specified by this operation. † |

```c
extern void PQsetTraceFlags ( PGconn * conn , int flags )
```

**Native result:** `void`.

**Call shape [`PQsetTraceFlags`](../db.lm2#L23411):**

```lm2
db\sql\postgresql_libpq\PQsetTraceFlags(input_conn input_flags)
```

<details>
<summary>Details from the library documentation</summary>

Set flags for current tracing session

</details>

**C implementation:** [fe-trace.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-64)

Source: [fe-trace.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-62) · [libpq-fe.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-479) · [LMX adapter: db.lm2:23403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23403) · [libpq-fe.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-481) · [LMX adapter: db.lm2:23403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23403)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetTraceFlags](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_07cb86e3c1e643f5"></a>
## `PQsetdbLogin`

---------------- PQsetdbLogin

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pghost` | `const: @char` | PostgreSQL server host name, address or Unix-domain socket directory. † |
| `pgport` | `const: @char` | Server port number expressed as text. † |
| `pgoptions` | `const: @char` | Server command-line options supplied when opening the PostgreSQL session. † |
| `pgtty` | `const: @char` | Legacy tty connection parameter retained for API compatibility. † |
| `dbName` | `const: @char` | Name of the PostgreSQL database to connect to. † |
| `login` | `const: @char` | PostgreSQL role/user name used for authentication or password processing. † |
| `pwd` | `const: @char` | Password used to authenticate the PostgreSQL connection. † |

**LMX result type:** `@PGconn`.

```c
extern PGconn * PQsetdbLogin ( const char * pghost , const char * pgport , const char * pgoptions , const char * pgtty , const char * dbName , const char * login , const char * pwd )
```

**Native result:** `PGconn *`.

**Call shape [`PQsetdbLogin`](../db.lm2#L22565):**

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

**C implementation:** [fe-connect.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2231)

Source: [fe-connect.c:2218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-2218) · [libpq-fe.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-334) · [LMX adapter: db.lm2:22553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22553)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetdbLogin](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e2ff0b29dce9a641"></a>
## `PQsetnonblocking`

Set blocking/nonblocking connection to the backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `arg` | `int` | Whether to place the libpq connection in nonblocking mode. † |

**LMX result type:** `int`.

```c
extern int PQsetnonblocking ( PGconn * conn , int arg )
```

**Native result:** `int`.

**Call shape [`PQsetnonblocking`](../db.lm2#L23356):**

```lm2
db\sql\postgresql_libpq\PQsetnonblocking(input_conn input_arg)
```

<details>
<summary>Details from the library documentation</summary>

PQsetnonblocking:
sets the PGconn's database connection non-blocking if the arg is true
or makes it blocking if the arg is false, this will not protect
you from PQexec(), you'll only be safe when using the non-blocking API.
Needs to be called only on a connected database connection.

</details>

**C implementation:** [fe-exec.c:3975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3975)

Source: [fe-exec.c:3968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3968) · [libpq-fe.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-558) · [LMX adapter: db.lm2:23348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23348) · [libpq-fe.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-559) · [LMX adapter: db.lm2:23348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23348)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a60a9700a3175403"></a>
## `PQsetvalue`

Sets the value for a tuple field. The tup_num must be less than or equal to PQntuples(res). If it is equal, a new tuple is created and added to the result. Returns a non-zero value for success and zero for failure. (On failure, we report the specific problem via pqInternalNotice.)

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

**Native result:** `int`.

**Call shape [`PQsetvalue`](../db.lm2#L23673):**

```lm2
db\sql\postgresql_libpq\PQsetvalue(input_res input_tup_num input_field_num input_value input_len)
```

**C implementation:** [fe-exec.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-453)

Source: [fe-exec.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-445) · [libpq-fe.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-641) · [LMX adapter: db.lm2:23658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23658)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetvalue](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0973d5d1bdfcd4a4"></a>
## `PQsocket`

In Windows, socket values are unsigned, and an invalid socket value (INVALID_SOCKET) is ~0, which equals -1 in comparisons (with no compiler warning). Ideally we would return an unsigned value for PQsocket() on Windows, but that would cause the function's return value to differ from Unix, so we just return -1 for invalid sockets. http://msdn.microsoft.com/en-us/library/windows/desktop/cc507522%28v=vs.85%29.aspx http://stackoverflow.com/questions/10817252/why-is-invalid-socket-defined-as-0-in-winsock2-h-c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsocket ( const PGconn * conn )
```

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

Send four `NOTIFY TBL2` commands from another PostgreSQL client. The accompanying SQL file shows a rule-based variant. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQsocket`](../db.lm2#L24475):**

```lm2
db\sql\postgresql_libpq\PQsocket(input_conn)
```

**C implementation:** [fe-connect.c:7670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7670)

Source: [fe-connect.c:7660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7660) · [libpq-fe.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-415) · [LMX adapter: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24421) · [testlibpq2.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq2.c&lang=en#line-117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsocket](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7c0046fbe1bb1c37"></a>
## `PQsocketPoll`

Poll a socket for reading and/or writing with an optional timeout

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

**Native result:** `int`.

**Call shape [`PQsocketPoll`](../db.lm2#L22738):**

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

**C implementation:** [fe-misc.c:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1285)

Source: [fe-misc.c:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1273) · [libpq-fe.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-711) · [LMX adapter: db.lm2:22727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22727) · [libpq-fe.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-712) · [LMX adapter: db.lm2:22727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22727)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsocketPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e13bce1f165db1d9"></a>
## `PQsslAttribute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `attribute_name` | `const: @char` | Name of the TLS connection attribute to retrieve. † |

**LMX result type:** `const: @char`.

```c
extern const char * PQsslAttribute ( PGconn * conn , const char * attribute_name )
```

**Native result:** `const char *`.

**Call shape [`PQsslAttribute`](../db.lm2#L22935):**

```lm2
db\sql\postgresql_libpq\PQsslAttribute(input_conn input_attribute_name)
```

**C implementation — source variants:** [fe-secure-openssl.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1703) · [fe-secure.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-464)

Source: [libpq-fe.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-427) · [LMX adapter: db.lm2:22928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22928)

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

**Call shape [`PQsslAttributeNames`](../db.lm2#L24142):**

```lm2
db\sql\postgresql_libpq\PQsslAttributeNames(input_conn)
```

**C implementation — source variants:** [fe-secure-openssl.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1676) · [fe-secure.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-470)

Source: [libpq-fe.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-428) · [LMX adapter: db.lm2:24137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24137)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslAttributeNames](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6437f8275ec19391"></a>
## `PQsslInUse`

SSL information functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `int`.

```c
extern int PQsslInUse ( PGconn * conn )
```

**Native result:** `int`.

**Call shape [`PQsslInUse`](../db.lm2#L24233):**

```lm2
db\sql\postgresql_libpq\PQsslInUse(input_conn)
```

**C implementation:** [fe-secure.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-103)

Source: [libpq-fe.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-424) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146) · [libpq-fe.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-425) · [LMX adapter: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslInUse](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ebbc602c948bdeef"></a>
## `PQsslStruct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `struct_name` | `const: @char` | TLS implementation name selecting the backend-specific connection structure. † |

**LMX result type:** `@`.

```c
extern void * PQsslStruct ( PGconn * conn , const char * struct_name )
```

**Native result:** `void *`.

**Call shape [`PQsslStruct`](../db.lm2#L23099):**

```lm2
db\sql\postgresql_libpq\PQsslStruct(input_conn input_struct_name)
```

**C implementation — source variants:** [fe-secure-openssl.c:1666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1666) · [fe-secure.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-458)

Source: [libpq-fe.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-426) · [LMX adapter: db.lm2:23092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23092)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsslStruct](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9b2050117e282cc1"></a>
## `PQstatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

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

Supply PostgreSQL connection settings through arguments or PG* environment variables. The default database is postgres. Example license — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Call shape [`PQstatus`](../db.lm2#L24399):**

```lm2
db\sql\postgresql_libpq\PQstatus(input_conn)
```

**C implementation:** [fe-connect.c:7581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7581)

Source: [libpq-fe.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-407) · [LMX adapter: db.lm2:24394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24394) · [testlibpq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=en#line-44)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQstatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9c441e6a6aa680d9"></a>
## `PQtrace`

=== in fe-trace.c ===

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `debug_port` | `@FILE` | C file stream used by the operation. † |

```c
extern void PQtrace ( PGconn * conn , FILE * debug_port )
```

**Native result:** `void`.

**Call shape [`PQtrace`](../db.lm2#L23554):**

```lm2
db\sql\postgresql_libpq\PQtrace(input_conn input_debug_port)
```

<details>
<summary>Details from the library documentation</summary>

Enable tracing

</details>

**C implementation:** [fe-trace.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-35)

Source: [fe-trace.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-33) · [libpq-fe.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-472) · [LMX adapter: db.lm2:23547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23547) · [libpq-fe.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-473) · [LMX adapter: db.lm2:23547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23547)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQtrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_aaca8b2eac1f832c"></a>
## `PQtransactionStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `PGTransactionStatusType`.

```c
extern PGTransactionStatusType PQtransactionStatus ( const PGconn * conn )
```

**Native result:** `PGTransactionStatusType`.

**Call shape [`PQtransactionStatus`](../db.lm2#L24408):**

```lm2
db\sql\postgresql_libpq\PQtransactionStatus(input_conn)
```

**C implementation:** [fe-connect.c:7589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7589)

Source: [libpq-fe.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-408) · [LMX adapter: db.lm2:24403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24403)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Database transaction](https://en.wikipedia.org/wiki/Database_transaction) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQtransactionStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_accd3a7c7c3ee010"></a>
## `PQtty`

No longer does anything, but the function remains for API backwards compatibility.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQtty ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQtty`](../db.lm2#L24521):**

```lm2
db\sql\postgresql_libpq\PQtty(input_conn)
```

**C implementation:** [fe-connect.c:7565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7565)

Source: [fe-connect.c:7560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7560) · [libpq-fe.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-405) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQtty](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6336daac7f012c89"></a>
## `PQunescapeBytea`

PQunescapeBytea - converts the null terminated string representation of a bytea, strtext, into binary, filling a buffer. It returns a pointer to the buffer (or NULL on error), and the size of the buffer in retbuflen. The pointer may subsequently be used as an argument to the function PQfreemem.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `strtext` | `const: @uchar` | SQL bytea text representation to decode into raw bytes. † |
| `retbuflen` | `@size_t` | Receives the number of decoded binary bytes. † |

**LMX result type:** `@uchar`.

```c
extern unsigned char * PQunescapeBytea ( const unsigned char * strtext , size_t * retbuflen )
```

**Native result:** `unsigned char *`.

**Call shape [`PQunescapeBytea`](../db.lm2#L22708):**

```lm2
db\sql\postgresql_libpq\PQunescapeBytea(input_strtext input_retbuflen)
```

<details>
<summary>Details from the library documentation</summary>

The following transformations are made:
\\	 == ASCII 92 == \
== a byte whose value = ooo (ooo is an octal number)
== x (x is any character not matched by the above transformations)

</details>

**C implementation:** [fe-exec.c:4631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4631)

Source: [fe-exec.c:4618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-4618) · [libpq-fe.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-652) · [LMX adapter: db.lm2:22698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22698)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQunescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b020f1a8a3c32deb"></a>
## `PQuntrace`

Disable tracing

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |

```c
extern void PQuntrace ( PGconn * conn )
```

**Native result:** `void`.

**Call shape [`PQuntrace`](../db.lm2#L24322):**

```lm2
db\sql\postgresql_libpq\PQuntrace(input_conn)
```

**C implementation:** [fe-trace.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-49)

Source: [fe-trace.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=en#line-47) · [libpq-fe.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-474) · [LMX adapter: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24305)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQuntrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d1d4ae74e15e059b"></a>
## `PQuser`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `const: @PGconn` | PostgreSQL database connection and its protocol state. † |

**LMX result type:** `@char`.

```c
extern char * PQuser ( const PGconn * conn )
```

**Native result:** `char *`.

**Call shape [`PQuser`](../db.lm2#L24526):**

```lm2
db\sql\postgresql_libpq\PQuser(input_conn)
```

**C implementation:** [fe-connect.c:7486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=en#line-7486)

Source: [libpq-fe.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-400) · [LMX adapter: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQuser](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b73d4797df732f6b"></a>
## `lo_close`

lo_close closes an existing large object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |

**LMX result type:** `int`.

```c
extern int lo_close ( PGconn * conn , int fd )
```

**Native result:** `int`.

**Call shape [`lo_close`](../db.lm2#L23380):**

```lm2
db\sql\postgresql_libpq\lo_close(input_conn input_fd)
```

<details>
<summary>Details from the library documentation</summary>

returns 0 upon success
returns -1 upon failure.

</details>

**C implementation:** [fe-lobj.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-96)

Source: [fe-lobj.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-88) · [libpq-fe.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-690) · [LMX adapter: db.lm2:23372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23372)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5d119dfa6bd9dafe"></a>
## `lo_creat`

lo_creat create a new large object the mode is ignored (once upon a time it had a use)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `mode` | `int` | Large-object access flags selecting read and/or write access. † |

**LMX result type:** `Oid`.

```c
extern Oid lo_creat ( PGconn * conn , int mode )
```

**Native result:** `Oid`.

**Call shape [`lo_creat`](../db.lm2#L23423):**

```lm2
db\sql\postgresql_libpq\lo_creat(input_conn input_mode)
```

<details>
<summary>Details from the library documentation</summary>

returns the oid of the large object created or
InvalidOid upon failure

</details>

**C implementation:** [fe-lobj.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-438)

Source: [fe-lobj.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-429) · [libpq-fe.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-695) · [LMX adapter: db.lm2:23415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23415)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_be672b335b628e40"></a>
## `lo_create`

lo_create create a new large object if lobjId isn't InvalidOid, it specifies the OID to (attempt to) create

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |

**LMX result type:** `Oid`.

```c
extern Oid lo_create ( PGconn * conn , Oid lobjId )
```

**Native result:** `Oid`.

**Call shape [`lo_create`](../db.lm2#L22794):**

```lm2
db\sql\postgresql_libpq\lo_create(input_conn input_lobjId)
```

<details>
<summary>Details from the library documentation</summary>

returns the oid of the large object created or
InvalidOid upon failure

</details>

**C implementation:** [fe-lobj.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-474)

Source: [fe-lobj.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-465) · [libpq-fe.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-696) · [LMX adapter: db.lm2:22786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22786)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f215e8ad605065c6"></a>
## `lo_export`

lo_export - exports an (inversion) large object. returns -1 upon failure, 1 if OK

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
extern int lo_export ( PGconn * conn , Oid lobjId , const char * filename )
```

**Native result:** `int`.

**Call shape [`lo_export`](../db.lm2#L22821):**

```lm2
db\sql\postgresql_libpq\lo_export(input_conn input_lobjId input_filename)
```

**C implementation:** [fe-lobj.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-748)

Source: [fe-lobj.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-742) · [libpq-fe.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-704) · [LMX adapter: db.lm2:22811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22811)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1caf7baff5337260"></a>
## `lo_import`

lo_import - imports a file as an (inversion) large object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `Oid`.

```c
extern Oid lo_import ( PGconn * conn , const char * filename )
```

**Native result:** `Oid`.

**Call shape [`lo_import`](../db.lm2#L22970):**

```lm2
db\sql\postgresql_libpq\lo_import(input_conn input_filename)
```

<details>
<summary>Details from the library documentation</summary>

returns the oid of that object upon success,
returns InvalidOid upon failure

</details>

**C implementation:** [fe-lobj.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-626)

Source: [fe-lobj.c:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-617) · [libpq-fe.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-702) · [LMX adapter: db.lm2:22962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22962)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6890e9f26bc40f9e"></a>
## `lo_import_with_oid`

lo_import_with_oid - imports a file as an (inversion) large object. large object id can be specified.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |

**LMX result type:** `Oid`.

```c
extern Oid lo_import_with_oid ( PGconn * conn , const char * filename , Oid lobjId )
```

**Native result:** `Oid`.

**Call shape [`lo_import_with_oid`](../db.lm2#L23114):**

```lm2
db\sql\postgresql_libpq\lo_import_with_oid(input_conn input_filename input_lobjId)
```

<details>
<summary>Details from the library documentation</summary>

returns the oid of that object upon success,
returns InvalidOid upon failure

</details>

**C implementation:** [fe-lobj.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-641)

Source: [fe-lobj.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-631) · [libpq-fe.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-703) · [LMX adapter: db.lm2:23104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_be303b7b603bdd67"></a>
## `lo_lseek`

lo_lseek change the current read or write location on a large object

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

**Native result:** `int`.

**Call shape [`lo_lseek`](../db.lm2#L23487):**

```lm2
db\sql\postgresql_libpq\lo_lseek(input_conn input_fd input_offset input_whence)
```

**C implementation:** [fe-lobj.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-344)

Source: [fe-lobj.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-339) · [libpq-fe.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-693) · [LMX adapter: db.lm2:23477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23477)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_cf15bec7a2e71bb0"></a>
## `lo_lseek64`

lo_lseek64 change the current read or write location on a large object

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

**Native result:** `int64_t`.

**Call shape [`lo_lseek64`](../db.lm2#L23472):**

```lm2
db\sql\postgresql_libpq\lo_lseek64(input_conn input_fd input_offset input_whence)
```

**C implementation:** [fe-lobj.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-385)

Source: [fe-lobj.c:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-380) · [libpq-fe.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-694) · [LMX adapter: db.lm2:23460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23460)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e564f94d327dea04"></a>
## `lo_open`

Large-object access routines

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

**Native result:** `int`.

**Call shape [`lo_open`](../db.lm2#L22836):**

```lm2
db\sql\postgresql_libpq\lo_open(input_conn input_lobjId input_mode)
```

<details>
<summary>Details from the library documentation</summary>

lo_open
opens an existing large object

returns the file descriptor for use in later lo_* calls
return -1 upon failure.

</details>

**C implementation:** [fe-lobj.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-57)

Source: [fe-lobj.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-49) · [libpq-fe.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-688) · [LMX adapter: db.lm2:22826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22826) · [libpq-fe.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-689) · [LMX adapter: db.lm2:22826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22826)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_20788dcc76eaf198"></a>
## `lo_read`

lo_read read len bytes of the large object into buf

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

**Native result:** `int`.

**Call shape [`lo_read`](../db.lm2#L23504):**

```lm2
db\sql\postgresql_libpq\lo_read(input_conn input_fd input_buf input_len)
```

<details>
<summary>Details from the library documentation</summary>

returns the number of bytes read, or -1 on failure.
the CALLER must have allocated enough space to hold the result returned

</details>

**C implementation:** [fe-lobj.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-245)

Source: [fe-lobj.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-236) · [libpq-fe.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-691) · [LMX adapter: db.lm2:23492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23492)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_41757a893ccf2860"></a>
## `lo_tell`

lo_tell returns the current seek location of the large object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |

**LMX result type:** `int`.

```c
extern int lo_tell ( PGconn * conn , int fd )
```

**Native result:** `int`.

**Call shape [`lo_tell`](../db.lm2#L23387):**

```lm2
db\sql\postgresql_libpq\lo_tell(input_conn input_fd)
```

<a id="worked-capi_41757a893ccf2860"></a>
**LMX example · `lo_tell`**

Compare the result of `lo_tell` with a reference value `expected` of the same type.

```lm2
int: observed := db\sql\postgresql_libpq\lo_tell(conn fd), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [fe-lobj.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-515)

Source: [fe-lobj.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-510) · [libpq-fe.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-697) · [LMX adapter: db.lm2:23372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23372)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_94e9269a9d49e41e"></a>
## `lo_tell64`

lo_tell64 returns the current seek location of the large object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |

**LMX result type:** `int64_t`.

```c
extern int64_t lo_tell64 ( PGconn * conn , int fd )
```

**Native result:** `int64_t`.

**Call shape [`lo_tell64`](../db.lm2#L23399):**

```lm2
db\sql\postgresql_libpq\lo_tell64(input_conn input_fd)
```

**C implementation:** [fe-lobj.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-548)

Source: [fe-lobj.c:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-543) · [libpq-fe.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-698) · [LMX adapter: db.lm2:23391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23391)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b63d35d389fbf0a3"></a>
## `lo_truncate`

lo_truncate truncates an existing large object to the given size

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

**Native result:** `int`.

**Call shape [`lo_truncate`](../db.lm2#L23542):**

```lm2
db\sql\postgresql_libpq\lo_truncate(input_conn input_fd input_len)
```

<details>
<summary>Details from the library documentation</summary>

returns 0 upon success
returns -1 upon failure

</details>

**C implementation:** [fe-lobj.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-131)

Source: [fe-lobj.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-123) · [libpq-fe.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-699) · [LMX adapter: db.lm2:23532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23532)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4e08eab15b69b572"></a>
## `lo_truncate64`

lo_truncate64 truncates an existing large object to the given size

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

**Native result:** `int`.

**Call shape [`lo_truncate64`](../db.lm2#L23455):**

```lm2
db\sql\postgresql_libpq\lo_truncate64(input_conn input_fd input_len)
```

<details>
<summary>Details from the library documentation</summary>

returns 0 upon success
returns -1 upon failure

</details>

**C implementation:** [fe-lobj.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-195)

Source: [fe-lobj.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-187) · [libpq-fe.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-700) · [LMX adapter: db.lm2:23445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23445)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a2ba3fefd354c8f1"></a>
## `lo_unlink`

lo_unlink delete a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `lobjId` | `Oid` | OID identifying the PostgreSQL large object. † |

**LMX result type:** `int`.

```c
extern int lo_unlink ( PGconn * conn , Oid lobjId )
```

**Native result:** `int`.

**Call shape [`lo_unlink`](../db.lm2#L22806):**

```lm2
db\sql\postgresql_libpq\lo_unlink(input_conn input_lobjId)
```

**C implementation:** [fe-lobj.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-589)

Source: [fe-lobj.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-583) · [libpq-fe.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-701) · [LMX adapter: db.lm2:22798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5ee0d41b18ff9158"></a>
## `lo_write`

lo_write write len bytes of buf into the large object fd

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `@PGconn` | PostgreSQL database connection and its protocol state. † |
| `fd` | `int` | Open PostgreSQL large-object descriptor within the connection. † |
| `buf` | `const: @char` | Source bytes to write to the large object. † |
| `len` | `size_t` | Maximum number of bytes to transfer in this large-object read/write operation. † |

**LMX result type:** `int`.

```c
extern int lo_write ( PGconn * conn , int fd , const char * buf , size_t len )
```

**Native result:** `int`.

**Call shape [`lo_write`](../db.lm2#L23440):**

```lm2
db\sql\postgresql_libpq\lo_write(input_conn input_fd input_buf input_len)
```

<details>
<summary>Details from the library documentation</summary>

returns the number of bytes written, or -1 on failure.

</details>

**C implementation:** [fe-lobj.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-295)

Source: [fe-lobj.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=en#line-288) · [libpq-fe.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-692) · [LMX adapter: db.lm2:23428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-23428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b00b64568a124534"></a>
## `pg_char_to_encoding`

=== in encnames.c ===

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Character-encoding name to resolve to a PostgreSQL encoding identifier. † |

**LMX result type:** `int`.

```c
extern int pg_char_to_encoding ( const char * name )
```

**Native result:** `int`.

**Call shape [`pg_char_to_encoding`](../db.lm2#L22538):**

```lm2
db\sql\postgresql_libpq\pg_char_to_encoding(input_name)
```

<details>
<summary>Details from the library documentation</summary>

Search encoding by encoding name

Returns encoding ID, or -1 if not recognized

</details>

**C implementation:** [encnames.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-552)

Source: [encnames.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-546) · [libpq-fe.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-819) · [LMX adapter: db.lm2:22532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22532) · [libpq-fe.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-821) · [LMX adapter: db.lm2:22532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22532)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8efc0e1eb3dfa629"></a>
## `pg_encoding_to_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoding` | `int` | PostgreSQL character-encoding identifier used to interpret the text. † |

**LMX result type:** `const: @char`.

```c
extern const char * pg_encoding_to_char ( int encoding )
```

**Native result:** `const char *`.

**Call shape [`pg_encoding_to_char`](../db.lm2#L22603):**

```lm2
db\sql\postgresql_libpq\pg_encoding_to_char(input_encoding)
```

**C implementation:** [encnames.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-590)

Source: [libpq-fe.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-822) · [LMX adapter: db.lm2:22598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22598)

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

**Call shape [`pg_valid_server_encoding_id`](../db.lm2#L22594):**

```lm2
db\sql\postgresql_libpq\pg_valid_server_encoding_id(input_encoding)
```

**C implementation:** [encnames.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=en#line-516)

Source: [libpq-fe.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=en#line-823) · [LMX adapter: db.lm2:22589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-22589)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)
