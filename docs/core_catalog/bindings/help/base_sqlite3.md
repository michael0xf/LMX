# base:sqlite3 — method reference

Pinned source version: `3.54.1`. License: Public-Domain.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_26bc3456e01e54cb"></a>
## `sqlite3_activate_cerod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zPassPhrase` | `const_char_ptr` | Activation phrase |

```c
SQLITE_API void sqlite3_activate_cerod ( const char * zPassPhrase )
```

* Specify the activation key for a CEROD database. Unless * activated, none of the CEROD routines will work.

**Native result:** `void`.

**Call shape [`sqlite3_activate_cerod`](../db.lm2#L24776):**

```lm2
db\sql\sqlite3\activate_cerod(input_zPassPhrase)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6831) · [sqlite3.h:6835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6835) · [sqlite3.c:7157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7157)


<a id="method-capi_e1cc24bef5c63f33"></a>
## `sqlite3_aggregate_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `nBytes` | `int` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_aggregate_context ( sqlite3_context * , int nBytes )
```

* CAPI3REF: Obtain Aggregate Function Context * METHOD: sqlite3_context * * Implementations of aggregate SQL functions use this * routine to allocate memory for storing their state. * * ^The first time the sqlite3_aggregate_context(C,N) routine is called * for a particular aggregate function, SQLite allocates * N bytes of memory, zeroes out that memory, and returns a pointer * to the new memory. ^On second and subsequent calls to * sqlite3_aggregate_context() for the same aggregate function instance, * the same buffer is returned. Sqlite3_aggregate_context() is normally * called once for each invocation of the xStep callback and then one * last time when the xFinal callback is invoked. ^(When no rows match * an aggregate query, the xStep() callback of the aggregate function * implementation is never called and xFinal() is called exactly once. * In those cases, sqlite3_aggregate_context() might be called for the * first time from within xFinal().)^ * * ^The sqlite3_aggregate_context(C,N) routine returns a NULL pointer * when first called if N is less than or equal to zero or if a memory * allocation error occurs. * * ^(The amount of space allocated by sqlite3_aggregate_context(C,N) is * determined by the N parameter on the first successful call. Changing the * value of N in any subsequent call to sqlite3_aggregate_context() within * the same aggregate function instance will not resize the memory * allocation.)^ Within the xFinal callback, it is customary to set * N=0 in calls to sqlite3_aggregate_context(C,N) so that no * pointless memory allocations occur. * * ^SQLite automatically frees the memory allocated by * sqlite3_aggregate_context() when the aggregate query concludes. * * The first parameter must be a copy of the * [sqlite3_context | SQL function context] that is the first parameter * to the xStep or xFinal callback routine that implements the aggregate * function. * * This routine must be called from the same thread in which * the aggregate SQL function is running.

* Allocate or return the aggregate context for a user function.  A new
* context is allocated on the first call.  Subsequent calls return the
* same context that was returned on prior calls.

**Native result:** `void *`.

**Call shape [`sqlite3_aggregate_context`](../db.lm2#L26694):**

```lm2
db\sql\sqlite3\aggregate_context(input_arg1 input_nBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94454) · [sqlite3.h:6260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6260) · [sqlite3.h:6303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6303) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_56b29468625ce303"></a>
## `sqlite3_aggregate_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |

**LMX result type:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_aggregate_count ( sqlite3_context * )
```

* CAPI3REF: Deprecated Functions * DEPRECATED * * These functions are [deprecated]. In order to maintain * backwards compatibility with older code, these functions continue * to be supported. However, new applications should avoid * the use of these functions. To encourage programmers to avoid * these functions, we will not explain what they do.

* Return the number of times the Step function of an aggregate has been
* called.
*
* This function is deprecated.  Do not use it for new code.  It is
* provide only to avoid breaking legacy code.  New aggregate function
* implementations should keep their own counts within their aggregate
* context.

**Native result:** `int`.

**Call shape [`sqlite3_aggregate_count`](../db.lm2#L29101):**

```lm2
db\sql\sqlite3\aggregate_count(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94559) · [sqlite3.h:6041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6041) · [sqlite3.h:6052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6052) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_c30f9febd05f0729"></a>
## `sqlite3_auto_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xEntryPoint` | `sqlite3_auto_extension_xEntryPoint_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_auto_extension ( void ( * xEntryPoint ) ( void ) )
```

* CAPI3REF: Automatically Load Statically Linked Extensions * * ^This interface causes the xEntryPoint() function to be invoked for * each new [database connection] that is created. The idea here is that * xEntryPoint() is the entry point for a statically linked [SQLite extension] * that is to be automatically loaded into all new database connections. * * ^(Even though the function prototype shows that xEntryPoint() takes * no arguments and returns void, SQLite invokes xEntryPoint() with three * arguments and expects an integer result as if the signature of the * entry point were as follows: * * * int xEntryPoint( * sqlite3 *db, * char **pzErrMsg, * const struct sqlite3_api_routines *pThunk * ); * )^ * * If the xEntryPoint routine encounters an error, it should make *pzErrMsg * point to an appropriate error message (obtained from [sqlite3_mprintf()]) * and return an appropriate [error code]. ^SQLite ensures that *pzErrMsg * is NULL before calling the xEntryPoint(). ^SQLite will invoke * [sqlite3_free()] on *pzErrMsg after xEntryPoint() returns. ^If any * xEntryPoint() returns an error, the [sqlite3_open()], [sqlite3_open16()], * or [sqlite3_open_v2()] call that provoked the xEntryPoint() will fail. * * ^Calling sqlite3_auto_extension(X) with an entry point X that is already * on the list of automatic extensions is a harmless no-op. ^No entry point * will be called more than once for each database connection that is opened. * * See also: [sqlite3_reset_auto_extension()] * and [sqlite3_cancel_auto_extension()]

* Register a statically linked extension that is automatically
* loaded by every new database connection.

**Native result:** `int`.

**Call shape [`sqlite3_auto_extension`](../db.lm2#L29748):**

```lm2
db\sql\sqlite3\auto_extension(input_xEntryPoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:144508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144508) · [sqlite3.h:7657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7657) · [sqlite3.h:7693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7693)


<a id="method-capi_7a0bd18455d85d0d"></a>
## `sqlite3_autovacuum_pages`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `sqlite3_autovacuum_pages_arg2_callback` | — |
| `arg3` | `@` | — |
| `arg4` | `sqlite3_autovacuum_pages_arg4_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_autovacuum_pages ( sqlite3 * db , unsigned int ( * ) ( void * , const char * , unsigned int , unsigned int , unsigned int ) , void * , void ( * ) ( void * ) )
```

* CAPI3REF: Autovacuum Compaction Amount Callback * METHOD: sqlite3 * * ^The sqlite3_autovacuum_pages(D,C,P,X) interface registers a callback * function C that is invoked prior to each autovacuum of the database * file. ^The callback is passed a copy of the generic data pointer (P), * the schema-name of the attached database that is being autovacuumed, * the size of the database file in pages, the number of free pages, * and the number of bytes per page, respectively. The callback should * return the number of free pages that should be removed by the * autovacuum. ^If the callback returns zero, then no autovacuum happens. * ^If the value returned is greater than or equal to the number of * free pages, then a complete autovacuum happens. * * ^If there are multiple ATTACH-ed database files that are being * modified as part of a transaction commit, then the autovacuum pages * callback is invoked separately for each file. * * The callback is not reentrant. The callback function should * not attempt to invoke any other SQLite interface. If it does, bad * things may happen, including segmentation faults and corrupt database * files. The callback function should be a simple function that * does some arithmetic on its input parameters and returns a result. * * ^The X parameter to sqlite3_autovacuum_pages(D,C,P,X) is an optional * destructor for the P parameter. ^If X is not NULL, then X(P) is * invoked whenever the database connection closes or when the callback * is overwritten by another invocation of sqlite3_autovacuum_pages(). * * ^There is only one autovacuum pages callback per database connection. * ^Each call to the sqlite3_autovacuum_pages() interface overrides all * previous invocations for that database connection. ^If the callback * argument (C) to sqlite3_autovacuum_pages(D,C,P,X) is a NULL pointer, * then the autovacuum steps callback is canceled. The return value * from sqlite3_autovacuum_pages() is normally SQLITE_OK, but might * be some other error code if something goes wrong. The current * implementation will only return SQLITE_OK or SQLITE_MISUSE, but other * return codes might be added in future releases. * * If no autovacuum pages callback is specified (the usual case) or * a NULL pointer is provided for the callback, * then the default behavior is to vacuum all free pages. So, in other * words, the default behavior is the same as if the callback function * were something like this: * * * unsigned int demonstration_autovac_pages_callback( * void *pClientData, * const char *zSchema, * unsigned int nDbPage, * unsigned int nFreePage, * unsigned int nBytePerPage * ){ * return nFreePage; * } *

**Native result:** `int`.

**Call shape [`sqlite3_autovacuum_pages`](../db.lm2#L27457):**

```lm2
db\sql\sqlite3\autovacuum_pages(input_db input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:7214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7214) · [sqlite3.h:7272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7272) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_848f9f2442847981"></a>
## `sqlite3_backup_finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@sqlite3_backup` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_backup_finish ( sqlite3_backup * p )
```

* Release all resources associated with an sqlite3_backup* handle.

**Native result:** `int`.

**Call shape [`sqlite3_backup_finish`](../db.lm2#L29019):**

```lm2
db\sql\sqlite3\backup_finish(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:84983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L84983) · [sqlite3.h:9843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9843)


<a id="method-capi_47dbd8a055218cee"></a>
## `sqlite3_backup_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDest` | `@sqlite3` | Destination database handle |
| `zDestName` | `const_char_ptr` | Destination database name |
| `pSource` | `@sqlite3` | Source database handle |
| `zSourceName` | `const_char_ptr` | Source database name |

**LMX result type:** `@sqlite3_backup`.

```c
SQLITE_API sqlite3_backup * sqlite3_backup_init ( sqlite3 * pDest , const char * zDestName , sqlite3 * pSource , const char * zSourceName )
```

* CAPI3REF: Online Backup API. * * The backup API copies the content of one database into another. * It is useful either for creating backups of databases or * for copying in-memory databases to or from persistent files. * * See Also: [Using the SQLite Online Backup API] * * ^SQLite holds a write transaction open on the destination database file * for the duration of the backup operation. * ^The source database is read-locked only while it is being read; * it is not locked continuously for the entire backup operation. * ^Thus, the backup may be performed on a live source database without * preventing other database connections from * reading or writing to the source database while the backup is underway. * * ^(To perform a backup operation: * <ol> * <li> sqlite3_backup_init() is called once to initialize the * backup, * <li> sqlite3_backup_step() is called one or more times to transfer * the data between the two databases, and finally * <li> sqlite3_backup_finish() is called to release all resources * associated with the backup operation. * </ol>)^ * There should be exactly one call to sqlite3_backup_finish() for each * successful call to sqlite3_backup_init(). * * [[sqlite3_backup_init()]] sqlite3_backup_init() * * ^The D and N arguments to sqlite3_backup_init(D,N,S,M) are the * [database connection] associated with the destination database * and the database name, respectively. * ^The database name is "main" for the main database, "temp" for the * temporary database, or the name specified after the AS keyword in * an [ATTACH] statement for an attached database. * ^The S and M arguments passed to * sqlite3_backup_init(D,N,S,M) identify the [database connection] * and database name of the source database, respectively. * ^The source and destination [database connections] (parameters S and D) * must be different or else sqlite3_backup_init(D,N,S,M) will fail with * an error. * * ^A call to sqlite3_backup_init() will fail, returning NULL, if * there is already a read or read-write transaction open on the * destination database. * * ^If an error occurs within sqlite3_backup_init(D,N,S,M), then NULL is * returned and an error code and error message are stored in the * destination [database connection] D. * ^The error code and message for the failed call to sqlite3_backup_init() * can be retrieved using the [sqlite3_errcode()], [sqlite3_errmsg()], and/or * [sqlite3_errmsg16()] functions. * ^A successful call to sqlite3_backup_init() returns a pointer to an * [sqlite3_backup] object. * ^The [sqlite3_backup] object may be used with the sqlite3_backup_step() and * sqlite3_backup_finish() functions to perform the specified backup * operation. * * [[sqlite3_backup_step()]] sqlite3_backup_step() * * ^Function sqlite3_backup_step(B,N) will copy up to N pages between * the source and destination databases specified by [sqlite3_backup] object B. * ^If N is negative, all remaining source pages are copied. * ^If sqlite3_backup_step(B,N) successfully copies N pages and there * are still more pages to be copied, then the function returns [SQLITE_OK]. * ^If sqlite3_backup_step(B,N) successfully finishes copying all pages * from source to destination, then it returns [SQLITE_DONE]. * ^If an error occurs while running sqlite3_backup_step(B,N), * then an [error code] is returned. ^As well as [SQLITE_OK] and * [SQLITE_DONE], a call to sqlite3_backup_step() may return [SQLITE_READONLY], * [SQLITE_NOMEM], [SQLITE_BUSY], [SQLITE_LOCKED], or an * [SQLITE_IOERR_ACCESS | SQLITE_IOERR_XXX] extended error code. * * ^(The sqlite3_backup_step() might return [SQLITE_READONLY] if * <ol> * <li> the destination database was opened read-only, or * <li> the destination database is using write-ahead-log journaling * and the destination and source page sizes differ, or * <li> the destination database is an in-memory database and the * destination and source page sizes differ. * </ol>)^ * * ^If sqlite3_backup_step() cannot obtain a required file-system lock, then * the [sqlite3_busy_handler | busy-handler function] * is invoked (if one is specified). ^If the * busy-handler returns non-zero before the lock is available, then * [SQLITE_BUSY] is returned to the caller. ^In this case the call to * sqlite3_backup_step() can be retried later. ^If the source * [database connection] * is being used to write to the source database when sqlite3_backup_step() * is called, then [SQLITE_LOCKED] is returned immediately. ^Again, in this * case the call to sqlite3_backup_step() can be retried later on. ^(If * [SQLITE_IOERR_ACCESS | SQLITE_IOERR_XXX], [SQLITE_NOMEM], or * [SQLITE_READONLY] is returned, then * there is no point in retrying the call to sqlite3_backup_step(). These * errors are considered fatal.)^ The application must accept * that the backup operation has failed and pass the backup operation handle * to the sqlite3_backup_finish() to release associated resources. * * ^The first call to sqlite3_backup_step() obtains an exclusive lock * on the destination file. ^The exclusive lock is not released until either * sqlite3_backup_finish() is called or the backup operation is complete * and sqlite3_backup_step() returns [SQLITE_DONE]. ^Every call to * sqlite3_backup_step() obtains a [shared lock] on the source database that * lasts for the duration of the sqlite3_backup_step() call. * ^Because the source database is not locked between calls to * sqlite3_backup_step(), the source database may be modified mid-way * through the backup process. ^If the source database is modified by an * external process or via a database connection other than the one being * used by the backup operation, then the backup will be automatically * restarted by the next call to sqlite3_backup_step(). ^If the source * database is modified by using the same database connection as is used * by the backup operation, then the backup database is automatically * updated at the same time. * * [[sqlite3_backup_finish()]] sqlite3_backup_finish() * * When sqlite3_backup_step() has returned [SQLITE_DONE], or when the * application wishes to abandon the backup operation, the application * should destroy the [sqlite3_backup] by passing it to sqlite3_backup_finish(). * ^The sqlite3_backup_finish() interfaces releases all * resources associated with the [sqlite3_backup] object. * ^If sqlite3_backup_step() has not yet returned [SQLITE_DONE], then any * active write-transaction on the destination database is rolled back. * The [sqlite3_backup] object is invalid * and may not be used following a call to sqlite3_backup_finish(). * * ^The value returned by sqlite3_backup_finish is [SQLITE_OK] if no * sqlite3_backup_step() errors occurred, regardless of whether or not * sqlite3_backup_step() completed. * ^If an out-of-memory condition or IO error occurred during any prior * sqlite3_backup_step() call on the same [sqlite3_backup] object, then * sqlite3_backup_finish() returns the corresponding [error code]. * * ^A return of [SQLITE_BUSY] or [SQLITE_LOCKED] from sqlite3_backup_step() * is not a permanent error and does not affect the return value of * sqlite3_backup_finish(). * * [[sqlite3_backup_remaining()]] [[sqlite3_backup_pagecount()]] * sqlite3_backup_remaining() and sqlite3_backup_pagecount() * * ^The sqlite3_backup_remaining() routine returns the number of pages still * to be backed up at the conclusion of the most recent sqlite3_backup_step(). * ^The sqlite3_backup_pagecount() routine returns the total number of pages * in the source database at the conclusion of the most recent * sqlite3_backup_step(). * ^(The values returned by these functions are only updated by * sqlite3_backup_step(). If the source database is modified in a way that * changes the size of the source database or the number of pages remaining, * those changes are not reflected in the output of sqlite3_backup_pagecount() * and sqlite3_backup_remaining() until after the next * sqlite3_backup_step().)^ * * Concurrent Usage of Database Handles * * ^The source [database connection] may be used by the application for other * purposes while a backup operation is underway or being initialized. * ^If SQLite is compiled and configured to support threadsafe database * connections, then the source database connection may be used concurrently * from within other threads. * * However, the application must guarantee that the destination * [database connection] is not passed to any other API (by any thread) after * sqlite3_backup_init() is called and before the corresponding call to * sqlite3_backup_finish(). SQLite does not currently check to see * if the application incorrectly accesses the destination [database connection] * and so no error code is reported, but the operations may malfunction * nevertheless. Use of the destination database connection while a * backup is in progress might also cause a mutex deadlock. * * If running in [shared cache mode], the application must * guarantee that the shared cache used by the destination database * is not accessed while the backup is running. In practice this means * that the application must guarantee that the disk file being * backed up to is not accessed by any connection within the process, * not just the specific connection that was passed to sqlite3_backup_init(). * * The [sqlite3_backup] object itself is partially threadsafe. Multiple * threads may safely make multiple concurrent calls to sqlite3_backup_step(). * However, the sqlite3_backup_remaining() and sqlite3_backup_pagecount() * APIs are not strictly speaking threadsafe. If they are invoked at the * same time as another thread is invoking sqlite3_backup_step() it is * possible that they return invalid values. * * Alternatives To Using The Backup API * * Other techniques for safely creating a consistent backup of an SQLite * database include: * * <ul> * <li> The [VACUUM INTO] command. * <li> The [sqlite3_rsync] utility program. * </ul>

**Native result:** `sqlite3_backup *`.

**Call shape [`sqlite3_backup_init`](../db.lm2#L26270):**

```lm2
db\sql\sqlite3\backup_init(input_pDest input_zDestName input_pSource input_zSourceName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:9640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9640) · [sqlite3.h:9836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9836) · [sqlite3.c:10158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10158) · [sqlite3.c:10160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10160) · [sqlite3.c:10159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10159) · [sqlite3.c:10161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10161)


<a id="method-capi_634eb57b6bb82d58"></a>
## `sqlite3_backup_pagecount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@sqlite3_backup` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_backup_pagecount ( sqlite3_backup * p )
```

* Return the total number of pages in the source database as of the most * recent call to sqlite3_backup_step().

**Native result:** `int`.

**Call shape [`sqlite3_backup_pagecount`](../db.lm2#L29025):**

```lm2
db\sql\sqlite3\backup_pagecount(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:85052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L85052) · [sqlite3.h:9845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9845)


<a id="method-capi_8e71cdc34bef7cba"></a>
## `sqlite3_backup_remaining`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@sqlite3_backup` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_backup_remaining ( sqlite3_backup * p )
```

* Return the number of pages still to be backed up as of the most recent * call to sqlite3_backup_step().

**Native result:** `int`.

**Call shape [`sqlite3_backup_remaining`](../db.lm2#L29031):**

```lm2
db\sql\sqlite3\backup_remaining(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:85038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L85038) · [sqlite3.h:9844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9844)


<a id="method-capi_2b921eceea567b06"></a>
## `sqlite3_backup_step`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@sqlite3_backup` | — |
| `nPage` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_backup_step ( sqlite3_backup * p , int nPage )
```

* Copy nPage pages from the source b-tree to the destination.

**Native result:** `int`.

**Call shape [`sqlite3_backup_step`](../db.lm2#L25291):**

```lm2
db\sql\sqlite3\backup_step(input_p input_nPage)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:84710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L84710) · [sqlite3.h:9842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9842)


<a id="method-capi_4b88e6185656bda2"></a>
## `sqlite3_bind_blob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `const_void_ptr` | — |
| `n` | `int` | — |
| `arg5` | `sqlite3_bind_blob_arg5_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_blob ( sqlite3_stmt * , int , const void * , int n , void ( * ) ( void * ) )
```

* CAPI3REF: Binding Values To Prepared Statements * KEYWORDS: {host parameter} {host parameters} {host parameter name} * KEYWORDS: {SQL parameter} {SQL parameters} {parameter binding} * METHOD: sqlite3_stmt * * ^(In the SQL statement text input to [sqlite3_prepare_v2()] and its variants, * literals may be replaced by a [parameter] that matches one of the following * templates: * * <ul> * <li> ? * <li> ?NNN * <li> :VVV * <li> @VVV * <li> $VVV * </ul> * * In the templates above, NNN represents an integer literal, * and VVV represents an alphanumeric identifier.)^ ^The values of these * parameters (also called "host parameter names" or "SQL parameters") * can be set using the sqlite3_bind_*() routines defined here. * * ^The first argument to the sqlite3_bind_*() routines is always * a pointer to the [sqlite3_stmt] object returned from * [sqlite3_prepare_v2()] or its variants. * * ^The second argument is the index of the SQL parameter to be set. * ^The leftmost SQL parameter has an index of 1. ^When the same named * SQL parameter is used more than once, second and subsequent * occurrences have the same index as the first occurrence. * ^The index for named parameters can be looked up using the * [sqlite3_bind_parameter_index()] API if desired. ^The index * for "?NNN" parameters is the value of NNN. * ^The NNN value must be between 1 and the [sqlite3_limit()] * parameter [SQLITE_LIMIT_VARIABLE_NUMBER] (default value: 32766). * * ^The third argument is the value to bind to the parameter. * ^If the third parameter to sqlite3_bind_text() or sqlite3_bind_text16() * or sqlite3_bind_blob() is a NULL pointer then the fourth parameter * is ignored and the end result is the same as sqlite3_bind_null(). * ^If the third parameter to sqlite3_bind_text() is not NULL, then * it should be a pointer to well-formed UTF8 text. * ^If the third parameter to sqlite3_bind_text16() is not NULL, then * it should be a pointer to well-formed UTF16 text. * ^If the third parameter to sqlite3_bind_text64() is not NULL, then * it should be a pointer to a well-formed unicode string that is * either UTF8 if the sixth parameter is SQLITE_UTF8 or SQLITE_UTF8_ZT, * or UTF16 otherwise. * * [[byte-order determination rules]] ^The byte-order of * UTF16 input text is determined by the byte-order mark (BOM, U+FEFF) * found in the first character, which is removed, or in the absence of a BOM * the byte order is the native byte order of the host * machine for sqlite3_bind_text16() or the byte order specified in * the 6th parameter for sqlite3_bind_text64().)^ * ^If UTF16 input text contains invalid unicode * characters, then SQLite might change those invalid characters * into the unicode replacement character: U+FFFD. * * ^(In those routines that have a fourth argument, its value is the * number of bytes in the parameter. To be clear: the value is the * number of <u>bytes</u> in the value, not the number of characters.)^ * ^If the fourth parameter to sqlite3_bind_text() or sqlite3_bind_text16() * is negative, then the length of the string is * the number of bytes up to the first zero terminator. * If the fourth parameter to sqlite3_bind_blob() is negative, then * the behavior is undefined. * If a non-negative fourth parameter is provided to sqlite3_bind_text() * or sqlite3_bind_text16() or sqlite3_bind_text64() then * that parameter must be the byte offset * where the NUL terminator would occur assuming the string were NUL * terminated. If any NUL characters occur at byte offsets less than * the value of the fourth parameter then the resulting string value will * contain embedded NULs. The result of expressions involving strings * with embedded NULs is undefined. * * ^The fifth argument to the BLOB and string binding interfaces controls * or indicates the lifetime of the object referenced by the third parameter. * These three options exist: * ^ (1) A destructor to dispose of the BLOB or string after SQLite has finished * with it may be passed. ^It is called to dispose of the BLOB or string even * if the call to the bind API fails, except the destructor is not called if * the third parameter is a NULL pointer or the fourth parameter is negative. * ^ (2) The special constant, [SQLITE_STATIC], may be passed to indicate that * the application remains responsible for disposing of the object. ^In this * case, the object and the provided pointer to it must remain valid until * either the prepared statement is finalized or the same SQL parameter is * bound to something else, whichever occurs sooner. * ^ (3) The constant, [SQLITE_TRANSIENT], may be passed to indicate that the * object is to be copied prior to the return from sqlite3_bind_*(). ^The * object and pointer to it must remain valid until then. ^SQLite will then * manage the lifetime of its private copy. * * ^The sixth argument (the E argument) * to sqlite3_bind_text64(S,K,Z,N,D,E) must be one of * [SQLITE_UTF8], [SQLITE_UTF8_ZT], [SQLITE_UTF16], [SQLITE_UTF16BE], * or [SQLITE_UTF16LE] to specify the encoding of the text in the * third parameter, Z. The special value [SQLITE_UTF8_ZT] means that the * string argument is both UTF-8 encoded and is zero-terminated. In other * words, SQLITE_UTF8_ZT means that the Z array is allocated to hold at * least N+1 bytes and that the Z[N] byte is zero. If * the E argument to sqlite3_bind_text64(S,K,Z,N,D,E) is not one of the * allowed values shown above, or if the text encoding is different * from the encoding specified by the sixth parameter, then the behavior * is undefined. * * ^The sqlite3_bind_zeroblob() routine binds a BLOB of length N that * is filled with zeroes. ^A zeroblob uses a fixed amount of memory * (just an integer to hold its size) while it is being processed. * Zeroblobs are intended to serve as placeholders for BLOBs whose * content is later written using * [sqlite3_blob_open | incremental BLOB I/O] routines. * ^A negative value for the zeroblob results in a zero-length BLOB. * * ^The sqlite3_bind_pointer(S,I,P,T,D) routine causes the I-th parameter in * [prepared statement] S to have an SQL value of NULL, but to also be * associated with the pointer P of type T. ^D is either a NULL pointer or * a pointer to a destructor function for P. ^SQLite will invoke the * destructor D with a single argument of P when it is finished using * P, even if the call to sqlite3_bind_pointer() fails. Due to a * historical design quirk, results are undefined if D is * SQLITE_TRANSIENT. The T parameter should be a static string, * preferably a string literal. The sqlite3_bind_pointer() routine is * part of the [pointer passing interface] added for SQLite 3.20.0. * * ^If any of the sqlite3_bind_*() routines are called with a NULL pointer * for the [prepared statement] or with a prepared statement for which * [sqlite3_step()] has been called more recently than [sqlite3_reset()], * then the call will return [SQLITE_MISUSE]. If any sqlite3_bind_() * routine is passed a [prepared statement] that has been finalized, the * result is undefined and probably harmful. * * ^Bindings are not cleared by the [sqlite3_reset()] routine. * ^Unbound parameters are interpreted as NULL. * * ^The sqlite3_bind_* routines return [SQLITE_OK] on success or an * [error code] if anything goes wrong. * ^[SQLITE_TOOBIG] might be returned if the size of a string or BLOB * exceeds limits imposed by [sqlite3_limit]([SQLITE_LIMIT_LENGTH]) or * [SQLITE_MAX_LENGTH]. * ^[SQLITE_RANGE] is returned if the parameter * index is out of range. ^[SQLITE_NOMEM] is returned if malloc() fails. * * See also: [sqlite3_bind_parameter_count()], * [sqlite3_bind_parameter_name()], and [sqlite3_bind_parameter_index()].

* Bind a blob value to an SQL statement variable.

**Native result:** `int`.

**Call shape [`sqlite3_bind_blob`](../db.lm2#L28052):**

```lm2
db\sql\sqlite3\bind_blob(input_arg1 input_arg2 input_arg3 input_n input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95068) · [sqlite3.h:4911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4911) · [sqlite3.h:5058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5058) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_2a6bd9ac6654fef6"></a>
## `sqlite3_bind_blob64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `const_void_ptr` | — |
| `arg4` | `sqlite3_uint64` | — |
| `arg5` | `sqlite3_bind_blob64_arg5_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_blob64 ( sqlite3_stmt * , int , const void * , sqlite3_uint64 , void ( * ) ( void * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_blob64`](../db.lm2#L28090):**

```lm2
db\sql\sqlite3\bind_blob64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5059) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_5fceffb6a8c90c8d"></a>
## `sqlite3_bind_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `double` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_double ( sqlite3_stmt * , int , double )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_double`](../db.lm2#L28105):**

```lm2
db\sql\sqlite3\bind_double(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5061) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_de6428445d4f8c48"></a>
## `sqlite3_bind_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_int ( sqlite3_stmt * , int , int )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_int`](../db.lm2#L28120):**

```lm2
db\sql\sqlite3\bind_int(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5062) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3dd3e1520f137066"></a>
## `sqlite3_bind_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `sqlite3_int64` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_int64 ( sqlite3_stmt * , int , sqlite3_int64 )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_int64`](../db.lm2#L28288):**

```lm2
db\sql\sqlite3\bind_int64(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5063) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_fa82b371cd451190"></a>
## `sqlite3_bind_null`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_null ( sqlite3_stmt * , int )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_null`](../db.lm2#L27871):**

```lm2
db\sql\sqlite3\bind_null(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5064) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_579dfd6c2576c7ba"></a>
## `sqlite3_bind_parameter_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_parameter_count ( sqlite3_stmt * )
```

* CAPI3REF: Number Of SQL Parameters * METHOD: sqlite3_stmt * * ^This routine can be used to find the number of [SQL parameters] * in a [prepared statement]. SQL parameters are tokens of the * form "?", "?NNN", ":AAA", "$AAA", or "@AAA" that serve as * placeholders for values that are [sqlite3_bind_blob | bound] * to the parameters at a later time. * * ^(This routine actually returns the index of the largest (rightmost) * parameter. For all forms except ?NNN, this will correspond to the * number of unique parameters. If parameters of the ?NNN form are used, * there may be gaps in the list.)^ * * See also: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_name()], and * [sqlite3_bind_parameter_index()].

* Return the number of wildcards that can be potentially bound to.
* This routine is added to support DBD::SQLite.

**Native result:** `int`.

**Call shape [`sqlite3_bind_parameter_count`](../db.lm2#L29338):**

```lm2
db\sql\sqlite3\bind_parameter_count(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95280) · [sqlite3.h:5074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5074) · [sqlite3.h:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5093) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_23a68b4083209536"></a>
## `sqlite3_bind_parameter_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `zName` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_parameter_index ( sqlite3_stmt * , const char * zName )
```

* CAPI3REF: Index Of A Parameter With A Given Name * METHOD: sqlite3_stmt * * ^Return the index of an SQL parameter given its name. ^The * index value returned is suitable for use as the second * parameter to [sqlite3_bind_blob|sqlite3_bind()]. ^A zero * is returned if no matching parameter is found. ^The parameter * name must be given in UTF-8 even if the original statement * was prepared from UTF-16 text using [sqlite3_prepare16_v2()] or * [sqlite3_prepare16_v3()]. * * See also: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_count()], and * [sqlite3_bind_parameter_name()].

**Native result:** `int`.

**Call shape [`sqlite3_bind_parameter_index`](../db.lm2#L27742):**

```lm2
db\sql\sqlite3\bind_parameter_index(input_arg1 input_zName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5123) · [sqlite3.h:5139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5139) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_ed30168210232fa0"></a>
## `sqlite3_bind_parameter_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_bind_parameter_name ( sqlite3_stmt * , int )
```

* CAPI3REF: Name Of A Host Parameter * METHOD: sqlite3_stmt * * ^The sqlite3_bind_parameter_name(P,N) interface returns * the name of the N-th [SQL parameter] in the [prepared statement] P. * ^(SQL parameters of the form "?NNN" or ":AAA" or "@AAA" or "$AAA" * have a name which is the string "?NNN" or ":AAA" or "@AAA" or "$AAA" * respectively. * In other words, the initial ":" or "$" or "@" or "?" * is included as part of the name.)^ * ^Parameters of the form "?" without a following integer have no name * and are referred to as "nameless" or "anonymous parameters". * * ^The first host parameter has an index of 1, not 0. * * ^If the value N is out of range or if the N-th parameter is * nameless, then NULL is returned. ^The returned string is * always in UTF-8 encoding even if the named parameter was * originally specified as UTF-16 in [sqlite3_prepare16()], * [sqlite3_prepare16_v2()], or [sqlite3_prepare16_v3()]. * * See also: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_count()], and * [sqlite3_bind_parameter_index()].

* Return the name of a wildcard parameter.  Return NULL if the index
* is out of range or if the wildcard is unnamed.
*
* The result is always UTF-8.

**Native result:** `const char *`.

**Call shape [`sqlite3_bind_parameter_name`](../db.lm2#L27786):**

```lm2
db\sql\sqlite3\bind_parameter_name(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95289) · [sqlite3.h:5095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5095) · [sqlite3.h:5121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5121) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_5ef09556ab33e07e"></a>
## `sqlite3_bind_pointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `@` | — |
| `arg4` | `const_char_ptr` | — |
| `arg5` | `sqlite3_bind_pointer_arg5_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_pointer ( sqlite3_stmt * , int , void * , const char * , void ( * ) ( void * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_pointer`](../db.lm2#L28209):**

```lm2
db\sql\sqlite3\bind_pointer(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5070) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_adf86a231048feef"></a>
## `sqlite3_bind_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `int` | — |
| `arg5` | `sqlite3_bind_text_arg5_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_text ( sqlite3_stmt * , int , const char * , int , void ( * ) ( void * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_text`](../db.lm2#L28009):**

```lm2
db\sql\sqlite3\bind_text(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5065) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_269f6b394356755f"></a>
## `sqlite3_bind_text16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `const_void_ptr` | — |
| `arg4` | `int` | — |
| `arg5` | `sqlite3_bind_text16_arg5_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_text16 ( sqlite3_stmt * , int , const void * , int , void ( * ) ( void * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_text16`](../db.lm2#L28071):**

```lm2
db\sql\sqlite3\bind_text16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5066) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_957927c1345f2728"></a>
## `sqlite3_bind_text64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `sqlite3_uint64` | — |
| `arg5` | `sqlite3_bind_text64_arg5_callback` | — |
| `encoding` | `uchar` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_text64 ( sqlite3_stmt * , int , const char * , sqlite3_uint64 , void ( * ) ( void * ) , unsigned char encoding )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_text64`](../db.lm2#L28030):**

```lm2
db\sql\sqlite3\bind_text64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5067) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_959cec1556151451"></a>
## `sqlite3_bind_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `@const_sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_value ( sqlite3_stmt * , int , const sqlite3_value * )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_value`](../db.lm2#L28273):**

```lm2
db\sql\sqlite3\bind_value(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5069) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_69d4ddcff1e0cbd0"></a>
## `sqlite3_bind_zeroblob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `n` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_zeroblob ( sqlite3_stmt * , int , int n )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_zeroblob`](../db.lm2#L28134):**

```lm2
db\sql\sqlite3\bind_zeroblob(input_arg1 input_arg2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5071) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3efae8bf0a97287c"></a>
## `sqlite3_bind_zeroblob64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |
| `arg3` | `sqlite3_uint64` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_bind_zeroblob64 ( sqlite3_stmt * , int , sqlite3_uint64 )
```

**Native result:** `int`.

**Call shape [`sqlite3_bind_zeroblob64`](../db.lm2#L28303):**

```lm2
db\sql\sqlite3\bind_zeroblob64(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5072) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_d1176af1cb7e4ccb"></a>
## `sqlite3_blob_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_blob_bytes ( sqlite3_blob * )
```

* CAPI3REF: Return The Size Of An Open BLOB * METHOD: sqlite3_blob * * ^Returns the size in bytes of the BLOB accessible via the * successfully opened [BLOB handle] in its only argument. ^The * incremental blob I/O routines can only read or overwrite existing * blob content; they cannot change the size of a blob. * * This routine only works on a [BLOB handle] which has been created * by a prior successful call to [sqlite3_blob_open()] and which has not * been closed by [sqlite3_blob_close()]. Passing any other pointer in * to this routine results in undefined and probably undesirable behavior.

* Query a blob handle for the size of the data.
*
* The Incrblob.nByte field is fixed for the lifetime of the Incrblob
* so no mutex is required for access.

**Native result:** `int`.

**Call shape [`sqlite3_blob_bytes`](../db.lm2#L29045):**

```lm2
db\sql\sqlite3\blob_bytes(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:106335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106335) · [sqlite3.h:8278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8278) · [sqlite3.h:8292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8292)


<a id="method-capi_6b6977c05caba9d1"></a>
## `sqlite3_blob_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_blob_close ( sqlite3_blob * )
```

* CAPI3REF: Close A BLOB Handle * DESTRUCTOR: sqlite3_blob * * ^This function closes an open [BLOB handle]. ^(The BLOB handle is closed * unconditionally. Even if this routine returns an error code, the * handle is still closed.)^ * * ^If the blob handle being closed was opened for read-write access, and if * the database is in auto-commit mode and there are no other open read-write * blob handles or active write statements, the current transaction is * committed. ^If an error occurs while committing the transaction, an error * code is returned and the transaction rolled back. * * Calling this function with an argument that is not a NULL pointer or an * open blob handle results in undefined behavior. ^Calling this routine * with a null pointer (such as would be returned by a failed call to * [sqlite3_blob_open()]) is a harmless no-op. ^Otherwise, if this function * is passed a valid open blob handle, the values returned by the * sqlite3_errcode() and sqlite3_errmsg() functions are set before returning.

* Close a blob handle that was previously created using
* sqlite3_blob_open().

**Native result:** `int`.

**Call shape [`sqlite3_blob_close`](../db.lm2#L29053):**

```lm2
db\sql\sqlite3\blob_close(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:106209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106209) · [sqlite3.h:8255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8255) · [sqlite3.h:8276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8276)


<a id="method-capi_26bbe51009b5a8bb"></a>
## `sqlite3_blob_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zDb` | `const_char_ptr` | — |
| `zTable` | `const_char_ptr` | — |
| `zColumn` | `const_char_ptr` | — |
| `iRow` | `sqlite3_int64` | — |
| `flags` | `int` | — |
| `ppBlob` | `@@sqlite3_blob` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_blob_open ( sqlite3 * , const char * zDb , const char * zTable , const char * zColumn , sqlite3_int64 iRow , int flags , sqlite3_blob * * ppBlob )
```

* CAPI3REF: Open A BLOB For Incremental I/O * METHOD: sqlite3 * CONSTRUCTOR: sqlite3_blob * * ^(This interfaces opens a [BLOB handle | handle] to the BLOB located * in row iRow, column zColumn, table zTable in database zDb; * in other words, the same BLOB that would be selected by: * * * SELECT zColumn FROM zDb.zTable WHERE [rowid] = iRow; * )^ * * ^(Parameter zDb is not the filename that contains the database, but * rather the symbolic name of the database. For attached databases, this is * the name that appears after the AS keyword in the [ATTACH] statement. * For the main database file, the database name is "main". For TEMP * tables, the database name is "temp".)^ * * ^If the flags parameter is non-zero, then the BLOB is opened for read * and write access. ^If the flags parameter is zero, the BLOB is opened for * read-only access. * * ^(On success, [SQLITE_OK] is returned and the new [BLOB handle] is stored * in *ppBlob. Otherwise an [error code] is returned and, unless the error * code is SQLITE_MISUSE, *ppBlob is set to NULL.)^ ^This means that, provided * the API is not misused, it is always safe to call [sqlite3_blob_close()] * on *ppBlob after this function returns. * * This function fails with SQLITE_ERROR if any of the following are true: * <ul> * <li> ^(Database zDb does not exist)^, * <li> ^(Table zTable does not exist within database zDb)^, * <li> ^(Table zTable is a WITHOUT ROWID table)^, * <li> ^(Column zColumn does not exist)^, * <li> ^(Row iRow is not present in the table)^, * <li> ^(The specified column of row iRow contains a value that is not * a TEXT or BLOB value)^, * <li> ^(Column zColumn is part of an index, PRIMARY KEY or UNIQUE * constraint and the blob is being opened for read/write access)^, * <li> ^([foreign key constraints | Foreign key constraints] are enabled, * column zColumn is part of a [child key] definition and the blob is * being opened for read/write access)^. * </ul> * * ^Unless it returns SQLITE_MISUSE, this function sets the * [database connection] error code and message accessible via * [sqlite3_errcode()] and [sqlite3_errmsg()] and related functions. * * A BLOB referenced by sqlite3_blob_open() may be read using the * [sqlite3_blob_read()] interface and modified by using * [sqlite3_blob_write()]. The [BLOB handle] can be moved to a * different row of the same table using the [sqlite3_blob_reopen()] * interface. However, the column, table, or database of a [BLOB handle] * cannot be changed after the [BLOB handle] is opened. * * ^(If the row that a BLOB handle points to is modified by an * [UPDATE], [DELETE], or by [ON CONFLICT] side-effects * then the BLOB handle is marked as "expired". * This is true if any column of the row is changed, even a column * other than the one the BLOB handle is open on.)^ * ^Calls to [sqlite3_blob_read()] and [sqlite3_blob_write()] for * an expired BLOB handle fail with a return code of [SQLITE_ABORT]. * ^(Changes written into a BLOB prior to the BLOB expiring are not * rolled back by the expiration of the BLOB. Such changes will eventually * commit if the transaction continues to completion.)^ * * ^Use the [sqlite3_blob_bytes()] interface to determine the size of * the opened blob. ^The size of a blob may not be changed by this * interface. Use the [UPDATE] SQL command to change the size of a * blob. * * ^The [sqlite3_bind_zeroblob()] and [sqlite3_result_zeroblob()] interfaces * and the built-in [zeroblob] SQL function may be used to create a * zero-filled blob to read or write using the incremental-blob interface. * * To avoid a resource leak, every open [BLOB handle] should eventually * be released by a call to [sqlite3_blob_close()]. * * See also: [sqlite3_blob_close()], * [sqlite3_blob_reopen()], [sqlite3_blob_read()], * [sqlite3_blob_bytes()], [sqlite3_blob_write()].

**Native result:** `int`.

**Call shape [`sqlite3_blob_open`](../db.lm2#L25858):**

```lm2
db\sql\sqlite3\blob_open(input_arg1 input_zDb input_zTable input_zColumn input_iRow input_flags input_ppBlob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:8137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8137) · [sqlite3.h:8220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8220) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_01a859bea9f72ea4"></a>
## `sqlite3_blob_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |
| `Z` | `@` | — |
| `N` | `int` | — |
| `iOffset` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_blob_read ( sqlite3_blob * , void * Z , int N , int iOffset )
```

* CAPI3REF: Read Data From A BLOB Incrementally * METHOD: sqlite3_blob * * ^(This function is used to read data from an open [BLOB handle] into a * caller-supplied buffer. N bytes of data are copied into buffer Z * from the open BLOB, starting at offset iOffset.)^ * * ^If offset iOffset is less than N bytes from the end of the BLOB, * [SQLITE_ERROR] is returned and no data is read. ^If N or iOffset is * less than zero, [SQLITE_ERROR] is returned and no data is read. * ^The size of the blob (and hence the maximum value of N+iOffset) * can be determined using the [sqlite3_blob_bytes()] interface. * * ^An attempt to read from an expired [BLOB handle] fails with an * error code of [SQLITE_ABORT]. * * ^(On success, sqlite3_blob_read() returns SQLITE_OK. * Otherwise, an [error code] or an [extended error code] is returned.)^ * * This routine only works on a [BLOB handle] which has been created * by a prior successful call to [sqlite3_blob_open()] and which has not * been closed by [sqlite3_blob_close()]. Passing any other pointer in * to this routine results in undefined and probably undesirable behavior. * * See also: [sqlite3_blob_write()].

* Read data from a blob handle.

**Native result:** `int`.

**Call shape [`sqlite3_blob_read`](../db.lm2#L25330):**

```lm2
db\sql\sqlite3\blob_read(input_arg1 input_Z input_N input_iOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:106321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106321) · [sqlite3.h:8294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8294) · [sqlite3.h:8321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8321)


<a id="method-capi_880ee2c404ece78f"></a>
## `sqlite3_blob_reopen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |
| `arg2` | `sqlite3_int64` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_blob_reopen ( sqlite3_blob * , sqlite3_int64 )
```

* CAPI3REF: Move a BLOB Handle to a New Row * METHOD: sqlite3_blob * * ^This function is used to move an existing [BLOB handle] so that it points * to a different row of the same database table. ^The new row is identified * by the rowid value passed as the second argument. Only the row can be * changed. ^The database, table and column on which the blob handle is open * remain the same. Moving an existing [BLOB handle] to a new row is * faster than closing the existing handle and opening a new one. * * ^(The new row must meet the same criteria as for [sqlite3_blob_open()] - * it must exist and there must be either a blob or text value stored in * the nominated column.)^ ^If the new row is not present in the table, or if * it does not contain a blob or text value, or if another error occurs, an * SQLite error code is returned and the blob handle is considered aborted. * ^All subsequent calls to [sqlite3_blob_read()], [sqlite3_blob_write()] or * [sqlite3_blob_reopen()] on an aborted blob handle immediately return * SQLITE_ABORT. ^Calling [sqlite3_blob_bytes()] on an aborted blob handle * always returns zero. * * ^This function sets the database handle error code and message.

* Move an existing blob handle to point to a different row of the same
* database table.
*
* If an error occurs, or if the specified row does not exist or does not
* contain a blob or text value, then an error code is returned and the
* database handle error code and message set. If this happens, then all
* subsequent calls to sqlite3_blob_xxx() functions (except blob_close())
* immediately return SQLITE_ABORT.

**Native result:** `int`.

**Call shape [`sqlite3_blob_reopen`](../db.lm2#L25346):**

```lm2
db\sql\sqlite3\blob_reopen(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:106346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106346) · [sqlite3.h:8230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8230) · [sqlite3.h:8253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8253)


<a id="method-capi_415e9e9544fde71e"></a>
## `sqlite3_blob_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_blob` | — |
| `z` | `const_void_ptr` | — |
| `n` | `int` | — |
| `iOffset` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_blob_write ( sqlite3_blob * , const void * z , int n , int iOffset )
```

* CAPI3REF: Write Data Into A BLOB Incrementally * METHOD: sqlite3_blob * * ^(This function is used to write data into an open [BLOB handle] from a * caller-supplied buffer. N bytes of data are copied from the buffer Z * into the open BLOB, starting at offset iOffset.)^ * * ^(On success, sqlite3_blob_write() returns SQLITE_OK. * Otherwise, an [error code] or an [extended error code] is returned.)^ * ^Unless SQLITE_MISUSE is returned, this function sets the * [database connection] error code and message accessible via * [sqlite3_errcode()] and [sqlite3_errmsg()] and related functions. * * ^If the [BLOB handle] passed as the first argument was not opened for * writing (the flags parameter to [sqlite3_blob_open()] was zero), * this function returns [SQLITE_READONLY]. * * This function may only modify the contents of the BLOB; it is * not possible to increase the size of a BLOB using this API. * ^If offset iOffset is less than N bytes from the end of the BLOB, * [SQLITE_ERROR] is returned and no data is written. The size of the * BLOB (and hence the maximum value of N+iOffset) can be determined * using the [sqlite3_blob_bytes()] interface. ^If N or iOffset are less * than zero [SQLITE_ERROR] is returned and no data is written. * * ^An attempt to write to an expired [BLOB handle] fails with an * error code of [SQLITE_ABORT]. ^Writes to the BLOB that occurred * before the [BLOB handle] expired are not rolled back by the * expiration of the handle, though of course those changes might * have been overwritten by the statement that expired the BLOB handle * or by other independent statements. * * This routine only works on a [BLOB handle] which has been created * by a prior successful call to [sqlite3_blob_open()] and which has not * been closed by [sqlite3_blob_close()]. Passing any other pointer in * to this routine results in undefined and probably undesirable behavior. * * See also: [sqlite3_blob_read()].

* Write data to a blob handle.

**Native result:** `int`.

**Call shape [`sqlite3_blob_write`](../db.lm2#L25310):**

```lm2
db\sql\sqlite3\blob_write(input_arg1 input_z input_n input_iOffset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:106328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106328) · [sqlite3.h:8323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8323) · [sqlite3.h:8363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8363)


<a id="method-capi_fe74d2bb7cd96f4d"></a>
## `sqlite3_busy_handler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `sqlite3_busy_handler_arg2_callback` | — |
| `arg3` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_busy_handler ( sqlite3 * , int ( * ) ( void * , int ) , void * )
```

* CAPI3REF: Register A Callback To Handle SQLITE_BUSY Errors * KEYWORDS: {busy-handler callback} {busy handler} * METHOD: sqlite3 * * ^The sqlite3_busy_handler(D,X,P) routine sets a callback function X * that might be invoked with argument P whenever * an attempt is made to access a database table associated with * [database connection] D when another thread * or process has the table locked. * The sqlite3_busy_handler() interface is used to implement * [sqlite3_busy_timeout()] and [PRAGMA busy_timeout]. * * ^If the busy callback is NULL, then [SQLITE_BUSY] * is returned immediately upon encountering the lock. ^If the busy callback * is not NULL, then the callback might be invoked with two arguments. * * ^The first argument to the busy handler is a copy of the void* pointer which * is the third argument to sqlite3_busy_handler(). ^The second argument to * the busy handler callback is the number of times that the busy handler has * been invoked previously for the same locking event. ^If the * busy callback returns 0, then no additional attempts are made to * access the database and [SQLITE_BUSY] is returned * to the application. * ^If the callback returns non-zero, then another attempt * is made to access the database and the cycle repeats. * * The presence of a busy handler does not guarantee that it will be invoked * when there is lock contention. ^If SQLite determines that invoking the busy * handler could result in a deadlock, it will go ahead and return [SQLITE_BUSY] * to the application instead of invoking the * busy handler. * Consider a scenario where one process is holding a read lock that * it is trying to promote to a reserved lock and * a second process is holding a reserved lock that it is trying * to promote to an exclusive lock. The first process cannot proceed * because it is blocked by the second and the second process cannot * proceed because it is blocked by the first. If both processes * invoke the busy handlers, neither will make any progress. Therefore, * SQLite returns [SQLITE_BUSY] for the first process, hoping that this * will induce the first process to release its read lock and allow * the second process to proceed. * * ^The default busy callback is NULL. * * ^(There can only be a single busy handler defined for each * [database connection]. Setting a new busy handler clears any * previously set handler.)^ ^Note that calling [sqlite3_busy_timeout()] * or evaluating [PRAGMA busy_timeout=N] will change the * busy handler and thus clear any previously set busy handler. * * The busy callback should not take any actions which modify the * database connection that invoked the busy handler. In other words, * the busy handler is not reentrant. Any such actions * result in undefined behavior. * * A busy handler must not close the database connection * or [prepared statement] that invoked the busy handler.

* This routine sets the busy callback for an Sqlite database to the
* given callback function with the given argument.

**Native result:** `int`.

**Call shape [`sqlite3_busy_handler`](../db.lm2#L27475):**

```lm2
db\sql\sqlite3\busy_handler(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190166) · [sqlite3.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3009) · [sqlite3.h:3068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3068) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_38df05db6916d7dd"></a>
## `sqlite3_busy_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `ms` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_busy_timeout ( sqlite3 * , int ms )
```

* CAPI3REF: Set A Busy Timeout * METHOD: sqlite3 * * ^This routine sets a [sqlite3_busy_handler | busy handler] that sleeps * for a specified amount of time when a table is locked. ^The handler * will sleep multiple times until at least "ms" milliseconds of sleeping * have accumulated. ^After at least "ms" milliseconds of sleeping, * the handler returns 0 which causes [sqlite3_step()] to return * [SQLITE_BUSY]. * * ^Calling this routine with an argument less than or equal to zero * turns off all busy handlers. * * ^(There can only be a single busy handler for a particular * [database connection] at any given moment. If another busy handler * was defined (using [sqlite3_busy_handler()]) prior to calling * this routine, that other busy handler is cleared.)^ * * See also: [PRAGMA busy_timeout]

* This routine installs a default busy handler that waits for the
* specified number of milliseconds before returning 0.

**Native result:** `int`.

**Call shape [`sqlite3_busy_timeout`](../db.lm2#L26879):**

```lm2
db\sql\sqlite3\busy_timeout(input_arg1 input_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190223) · [sqlite3.h:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3070) · [sqlite3.h:3091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3091) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_7fdfdaa979aac69c"></a>
## `sqlite3_cancel_auto_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xEntryPoint` | `sqlite3_cancel_auto_extension_xEntryPoint_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_cancel_auto_extension ( void ( * xEntryPoint ) ( void ) )
```

* CAPI3REF: Cancel Automatic Extension Loading * * ^The [sqlite3_cancel_auto_extension(X)] interface unregisters the * initialization routine X that was registered using a prior call to * [sqlite3_auto_extension(X)]. ^The [sqlite3_cancel_auto_extension(X)] * routine returns 1 if initialization routine X was successfully * unregistered and it returns 0 if X was not on the list of initialization * routines.

* Cancel a prior call to sqlite3_auto_extension.  Remove xInit from the
* set of routines that is invoked for each new database connection, if it
* is currently on the list.  If xInit is not on the list, then this
* routine is a no-op.
*
* Return 1 if xInit was found on the list and removed.  Return 0 if xInit
* was not on the list.

**Native result:** `int`.

**Call shape [`sqlite3_cancel_auto_extension`](../db.lm2#L29882):**

```lm2
db\sql\sqlite3\cancel_auto_extension(input_xEntryPoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:144553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144553) · [sqlite3.h:7695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7695) · [sqlite3.h:7705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7705)


<a id="method-capi_02e74ddf4bf8b466"></a>
## `sqlite3_carray_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Statement to be bound |
| `i` | `int` | Parameter index |
| `aData` | `@` | Pointer to array data |
| `nData` | `int` | Number of data elements |
| `mFlags` | `int` | CARRAY flags |
| `xDel` | `sqlite3_carray_bind_xDel_callback` | Destructor for aData |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_carray_bind ( sqlite3_stmt * pStmt , int i , void * aData , int nData , int mFlags , void ( * xDel ) ( void * ) )
```

* Invoke this interface in order to bind to the single-argument * version of CARRAY(). Same as sqlite3_carray_bind_v2() with the * pDestroy parameter set to NULL.

**Native result:** `int`.

**Call shape [`sqlite3_carray_bind`](../db.lm2#L28257):**

```lm2
db\sql\sqlite3\carray_bind(input_pStmt input_i input_aData input_nData input_mFlags input_xDel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:235028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L235028) · [sqlite3.h:11413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11413) · [sqlite3.c:11737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11737) · [sqlite3.c:11736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11736) · [sqlite3.c:11739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11739) · [sqlite3.c:11738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11738) · [sqlite3.c:11735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11735) · [sqlite3.c:11740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11740)


<a id="method-capi_2e2b77e247af4594"></a>
## `sqlite3_carray_bind_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Statement to be bound |
| `i` | `int` | Parameter index |
| `aData` | `@` | Pointer to array data |
| `nData` | `int` | Number of data elements |
| `mFlags` | `int` | CARRAY flags |
| `xDel` | `sqlite3_carray_bind_v2_xDel_callback` | Destructor for aData |
| `pDel` | `@` | Optional argument to xDel() |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_carray_bind_v2 ( sqlite3_stmt * pStmt , int i , void * aData , int nData , int mFlags , void ( * xDel ) ( void * ) , void * pDel )
```

* CAPI3REF: Bind array values to the CARRAY table-valued function * * The sqlite3_carray_bind_v2(S,I,P,N,F,X,D) interface binds an array value to * parameter that is the first argument of the [carray() table-valued function]. * The S parameter is a pointer to the [prepared statement] that uses the * carray() functions. I is the parameter index to be bound. I must be the * index of the parameter that is the first argument to the carray() * table-valued function. P is a pointer to the array to be bound, and N * is the number of elements in the array. The F argument is one of * constants [SQLITE_CARRAY_INT32], [SQLITE_CARRAY_INT64], * [SQLITE_CARRAY_DOUBLE], [SQLITE_CARRAY_TEXT], * or [SQLITE_CARRAY_BLOB] to indicate the datatype of the array P. * * If the X argument is not a NULL pointer or one of the special * values [SQLITE_STATIC] or [SQLITE_TRANSIENT], then SQLite will invoke * the function X with argument D when it is finished using the data in P. * The call to X(D) is a destructor for the array P. The destructor X(D) * is invoked even if the call to sqlite3_carray_bind_v2() fails. If the X * parameter is the special-case value [SQLITE_STATIC], then SQLite assumes * that the data static and the destructor is never invoked. If the X * parameter is the special-case value [SQLITE_TRANSIENT], then * sqlite3_carray_bind_v2() makes its own private copy of the data prior * to returning and never invokes the destructor X. * * The sqlite3_carray_bind() function works the same as sqlite3_carray_bind_v2() * with a D parameter set to P. In other words, * sqlite3_carray_bind(S,I,P,N,F,X) is same as * sqlite3_carray_bind_v2(S,I,P,N,F,X,P).

* Invoke this interface in order to bind to the single-argument
* version of CARRAY().
*
*    pStmt        The prepared statement to which to bind
*    idx          The index of the parameter of pStmt to which to bind
*    aData        The data to be bound
*    nData        The number of elements in aData
*    mFlags       One of SQLITE_CARRAY_xxxx indicating datatype of aData
*    xDestroy     Destructor for pDestroy or aData if pDestroy==NULL.
*    pDestroy     Invoke xDestroy on this pointer if not NULL
*
* The destructor is called pDestroy if pDestroy!=NULL, or against
* aData if pDestroy==NULL.

**Native result:** `int`.

**Call shape [`sqlite3_carray_bind_v2`](../db.lm2#L28235):**

```lm2
db\sql\sqlite3\carray_bind_v2(input_pStmt input_i input_aData input_nData input_mFlags input_xDel input_pDel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:234913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L234913) · [sqlite3.h:11374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11374) · [sqlite3.h:11404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11404) · [sqlite3.c:11728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11728) · [sqlite3.c:11727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11727) · [sqlite3.c:11730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11730) · [sqlite3.c:11729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11729) · [sqlite3.c:11732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11732) · [sqlite3.c:11726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11726) · [sqlite3.c:11731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11731)


<a id="method-capi_4665cd5c4b862c8b"></a>
## `sqlite3_changes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_changes ( sqlite3 * )
```

* CAPI3REF: Count The Number Of Rows Modified * METHOD: sqlite3 * * ^These functions return the number of rows modified, inserted or * deleted by the most recently completed INSERT, UPDATE or DELETE * statement on the database connection specified by the only parameter. * The two functions are identical except for the type of the return value * and that if the number of rows modified by the most recent INSERT, UPDATE, * or DELETE is greater than the maximum value supported by type "int", then * the return value of sqlite3_changes() is undefined. ^Executing any other * type of SQL statement does not modify the value returned by these functions. * For the purposes of this interface, a CREATE TABLE AS SELECT statement * does not count as an INSERT, UPDATE or DELETE statement and hence the rows * added to the new table by the CREATE TABLE AS SELECT statement are not * counted. * * ^Only changes made directly by the INSERT, UPDATE or DELETE statement are * considered - auxiliary changes caused by [CREATE TRIGGER | triggers], * [foreign key actions] or [REPLACE] constraint resolution are not counted. * * Changes to a view that are intercepted by * [INSTEAD OF trigger | INSTEAD OF triggers] are not counted. ^The value * returned by sqlite3_changes() immediately after an INSERT, UPDATE or * DELETE statement run on a view is always zero. Only changes made to real * tables are counted. * * Things are more complicated if the sqlite3_changes() function is * executed while a trigger program is running. This may happen if the * program uses the [changes() SQL function], or if some other callback * function invokes sqlite3_changes() directly. Essentially: * * <ul> * <li> ^(Before entering a trigger program the value returned by * sqlite3_changes() function is saved. After the trigger program * has finished, the original value is restored.)^ * * <li> ^(Within a trigger program each INSERT, UPDATE and DELETE * statement sets the value returned by sqlite3_changes() * upon completion as normal. Of course, this value will not include * any changes performed by sub-triggers, as the sqlite3_changes() * value will be saved and restored after each sub-trigger has run.)^ * </ul> * * ^This means that if the changes() SQL function (or similar) is used * by the first INSERT, UPDATE or DELETE statement within a trigger, it * returns the value as set when the calling statement began executing. * ^If it is used by the second or subsequent such statement within a trigger * program, the value returned reflects the number of rows modified by the * previous INSERT, UPDATE or DELETE statement within the same trigger. * * If a separate thread makes changes on the same database connection * while [sqlite3_changes()] is running then the value returned * is unpredictable and not meaningful. * * See also: * <ul> * <li> the [sqlite3_total_changes()] interface * <li> the [count_changes pragma] * <li> the [changes() SQL function] * <li> the [data_version pragma] * </ul>

**Native result:** `int`.

**Call shape [`sqlite3_changes`](../db.lm2#L28808):**

```lm2
db\sql\sqlite3\changes(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2807) · [sqlite3.h:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2870) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_1a440178baf1549a"></a>
## `sqlite3_changes64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_changes64 ( sqlite3 * )
```

* Return the number of changes in the most recently executed DML * statement.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_changes64`](../db.lm2#L28952):**

```lm2
db\sql\sqlite3\changes64(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189513) · [sqlite3.h:2871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2871) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_128f9e8b5fcf0c29"></a>
## `sqlite3_clear_bindings`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_clear_bindings ( sqlite3_stmt * )
```

* CAPI3REF: Reset All Bindings On A Prepared Statement * METHOD: sqlite3_stmt * * ^Contrary to the intuition of many, [sqlite3_reset()] does not reset * the [sqlite3_bind_blob | bindings] on a [prepared statement]. * ^Use this routine to reset all host parameters to NULL.

* Set all the parameters in the compiled SQL statement to NULL.

**Native result:** `int`.

**Call shape [`sqlite3_clear_bindings`](../db.lm2#L29347):**

```lm2
db\sql\sqlite3\clear_bindings(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93396) · [sqlite3.h:5141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5141) · [sqlite3.h:5149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5149) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_cb59b44b1ad13b08"></a>
## `sqlite3_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_close ( sqlite3 * )
```

* CAPI3REF: Closing A Database Connection * DESTRUCTOR: sqlite3 * * ^The sqlite3_close() and sqlite3_close_v2() routines are destructors * for the [sqlite3] object. * ^Calls to sqlite3_close() and sqlite3_close_v2() return [SQLITE_OK] if * the [sqlite3] object is successfully destroyed and all associated * resources are deallocated. * * Ideally, applications should [sqlite3_finalize | finalize] all * [prepared statements], [sqlite3_blob_close | close] all [BLOB handles], and * [sqlite3_backup_finish | finish] all [sqlite3_backup] objects associated * with the [sqlite3] object prior to attempting to close the object. * ^If the database connection is associated with unfinalized prepared * statements, BLOB handlers, and/or unfinished sqlite3_backup objects then * sqlite3_close() will leave the database connection open and return * [SQLITE_BUSY]. ^If sqlite3_close_v2() is called with unfinalized prepared * statements, unclosed BLOB handlers, and/or unfinished sqlite3_backups, * it returns [SQLITE_OK] regardless, but instead of deallocating the database * connection immediately, it marks the database connection as an unusable * "zombie" and makes arrangements to automatically deallocate the database * connection after all prepared statements are finalized, all BLOB handles * are closed, and all backups have finished. The sqlite3_close_v2() interface * is intended for use with host languages that are garbage collected, and * where the order in which destructors are called is arbitrary. * * ^If an [sqlite3] object is destroyed while a transaction is open, * the transaction is automatically rolled back. * * The C parameter to [sqlite3_close(C)] and [sqlite3_close_v2(C)] * must be either a NULL * pointer or an [sqlite3] object pointer obtained * from [sqlite3_open()], [sqlite3_open16()], or * [sqlite3_open_v2()], and not previously closed. * ^Calling sqlite3_close() or sqlite3_close_v2() with a NULL pointer * argument is a harmless no-op.

* Two variations on the public interface for closing a database
* connection. The sqlite3_close() version returns SQLITE_BUSY and
* leaves the connection open if there are unfinalized prepared
* statements or unfinished sqlite3_backups.  The sqlite3_close_v2()
* version forces the connection to become a zombie if there are
* unclosed resources, and arranges for deallocation when the last
* prepare statement or sqlite3_backup closes.

**Native result:** `int`.

**Call shape [`sqlite3_close`](../db.lm2#L28818):**

```lm2
db\sql\sqlite3\close(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189726) · [sqlite3.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L318) · [sqlite3.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L356) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f934fefe31fd494d"></a>
## `sqlite3_close_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_close_v2 ( sqlite3 * )
```

**Native result:** `int`.

**Call shape [`sqlite3_close_v2`](../db.lm2#L28824):**

```lm2
db\sql\sqlite3\close_v2(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L357) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_9424d673e14467f2"></a>
## `sqlite3_collation_needed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `@` | — |
| `arg3` | `sqlite3_collation_needed_arg3_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_collation_needed ( sqlite3 * , void * , void ( * ) ( void * , sqlite3 * , int eTextRep , const char * ) )
```

* CAPI3REF: Collation Needed Callbacks * METHOD: sqlite3 * * ^To avoid having to register all collation sequences before a database * can be used, a single callback function may be registered with the * [database connection] to be invoked whenever an undefined collation * sequence is required. * * ^If the function is registered using the sqlite3_collation_needed() API, * then it is passed the names of undefined collation sequences as strings * encoded in UTF-8. ^If sqlite3_collation_needed16() is used, * the names are passed as UTF-16 in machine native byte order. * ^A call to either function replaces the existing collation-needed callback. * * ^(When the callback is invoked, the first argument passed is a copy * of the second argument to sqlite3_collation_needed() or * sqlite3_collation_needed16(). The second argument is the database * connection. The third argument is one of [SQLITE_UTF8], [SQLITE_UTF16BE], * or [SQLITE_UTF16LE], indicating the most desirable form of the collation * sequence function required. The fourth parameter is the name of the * required collation sequence.)^ * * The callback function should register the desired collation using * [sqlite3_create_collation()], [sqlite3_create_collation16()], or * [sqlite3_create_collation_v2()].

* Register a collation sequence factory callback with the database handle
* db. Replace any previously installed collation sequence factory.

**Native result:** `int`.

**Call shape [`sqlite3_collation_needed`](../db.lm2#L27254):**

```lm2
db\sql\sqlite3\collation_needed(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192227) · [sqlite3.h:6792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6792) · [sqlite3.h:6819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6819) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_d044925e89887ca6"></a>
## `sqlite3_collation_needed16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `@` | — |
| `arg3` | `sqlite3_collation_needed16_arg3_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_collation_needed16 ( sqlite3 * , void * , void ( * ) ( void * , sqlite3 * , int eTextRep , const void * ) )
```

* Register a collation sequence factory callback with the database handle * db. Replace any previously installed collation sequence factory.

**Native result:** `int`.

**Call shape [`sqlite3_collation_needed16`](../db.lm2#L27235):**

```lm2
db\sql\sqlite3\collation_needed16(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192248) · [sqlite3.h:6824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6824) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_72d4037724e2cd70"></a>
## `sqlite3_column_blob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_blob ( sqlite3_stmt * , int iCol )
```

* CAPI3REF: Result Values From A Query * KEYWORDS: {column access functions} * METHOD: sqlite3_stmt * * Summary: * <table border=0 cellpadding=0 cellspacing=0> * <tr><td> sqlite3_column_blob <td>→<td>BLOB result * <tr><td> sqlite3_column_double <td>→<td>REAL result * <tr><td> sqlite3_column_int <td>→<td>32-bit INTEGER result * <tr><td> sqlite3_column_int64 <td>→<td>64-bit INTEGER result * <tr><td> sqlite3_column_text <td>→<td>UTF-8 TEXT result * <tr><td> sqlite3_column_text16 <td>→<td>UTF-16 TEXT result * <tr><td> sqlite3_column_value <td>→<td>The result as an * [sqlite3_value|unprotected sqlite3_value] object. * <tr><td> <td> <td> * <tr><td> sqlite3_column_bytes <td>→<td>Size of a BLOB * or a UTF-8 TEXT result in bytes * <tr><td> sqlite3_column_bytes16 * <td>→ <td>Size of UTF-16 * TEXT in bytes * <tr><td> sqlite3_column_type <td>→<td>Default * datatype of the result * </table> * * Details: * * ^These routines return information about a single column of the current * result row of a query. ^In every case the first argument is a pointer * to the [prepared statement] that is being evaluated (the [sqlite3_stmt*] * that was returned from [sqlite3_prepare_v2()] or one of its variants) * and the second argument is the index of the column for which information * should be returned. ^The leftmost column of the result set has the index 0. * ^The number of columns in the result can be determined using * [sqlite3_column_count()]. * * If the SQL statement does not currently point to a valid row, or if the * column index is out of range, the result is undefined. * These routines may only be called when the most recent call to * [sqlite3_step()] has returned [SQLITE_ROW] and neither * [sqlite3_reset()] nor [sqlite3_finalize()] have been called subsequently. * If any of these routines are called after [sqlite3_reset()] or * [sqlite3_finalize()] or after [sqlite3_step()] has returned * something other than [SQLITE_ROW], the results are undefined. * If [sqlite3_step()] or [sqlite3_reset()] or [sqlite3_finalize()] * are called from a different thread while any of these routines * are pending, then the results are undefined. * * The first six interfaces (_blob, _double, _int, _int64, _text, and _text16) * each return the value of a result column in a specific data format. If * the result column is not initially in the requested format (for example, * if the query returns an integer but the sqlite3_column_text() interface * is used to extract the value) then an automatic type conversion is performed. * * ^The sqlite3_column_type() routine returns the * [SQLITE_INTEGER | datatype code] for the initial data type * of the result column. ^The returned value is one of [SQLITE_INTEGER], * [SQLITE_FLOAT], [SQLITE_TEXT], [SQLITE_BLOB], or [SQLITE_NULL]. * The return value of sqlite3_column_type() can be used to decide which * of the first six interface should be used to extract the column value. * The value returned by sqlite3_column_type() is only meaningful if no * automatic type conversions have occurred for the value in question. * After a type conversion, the result of calling sqlite3_column_type() * is undefined, though harmless. Future * versions of SQLite may change the behavior of sqlite3_column_type() * following a type conversion. * * If the result is a BLOB or a TEXT string, then the sqlite3_column_bytes() * or sqlite3_column_bytes16() interfaces can be used to determine the size * of that BLOB or string. * * ^If the result is a BLOB or UTF-8 string then the sqlite3_column_bytes() * routine returns the number of bytes in that BLOB or string. * ^If the result is a UTF-16 string, then sqlite3_column_bytes() converts * the string to UTF-8 and then returns the number of bytes. * ^If the result is a numeric value then sqlite3_column_bytes() uses * [sqlite3_snprintf()] to convert that value to a UTF-8 string and returns * the number of bytes in that string. * ^If the result is NULL, then sqlite3_column_bytes() returns zero. * * ^If the result is a BLOB or UTF-16 string then the sqlite3_column_bytes16() * routine returns the number of bytes in that BLOB or string. * ^If the result is a UTF-8 string, then sqlite3_column_bytes16() converts * the string to UTF-16 and then returns the number of bytes. * ^If the result is a numeric value then sqlite3_column_bytes16() uses * [sqlite3_snprintf()] to convert that value to a UTF-16 string and returns * the number of bytes in that string. * ^If the result is NULL, then sqlite3_column_bytes16() returns zero. * * ^The values returned by [sqlite3_column_bytes()] and * [sqlite3_column_bytes16()] do not include the zero terminators at the end * of the string. ^For clarity: the values returned by * [sqlite3_column_bytes()] and [sqlite3_column_bytes16()] are the number of * bytes in the string, not the number of characters. * * ^Strings returned by sqlite3_column_text() and sqlite3_column_text16(), * even empty strings, are always zero-terminated. ^The return * value from sqlite3_column_blob() for a zero-length BLOB is a NULL pointer. * * ^Strings returned by sqlite3_column_text16() always have the endianness * which is native to the platform, regardless of the text encoding set * for the database. * * Warning: ^The object returned by [sqlite3_column_value()] is an * [unprotected sqlite3_value] object. In a multithreaded environment, * an unprotected sqlite3_value object may only be used safely with * [sqlite3_bind_value()] and [sqlite3_result_value()]. * If the [unprotected sqlite3_value] object returned by * [sqlite3_column_value()] is used in any other way, including calls * to routines like [sqlite3_value_int()], [sqlite3_value_text()], * or [sqlite3_value_bytes()], the behavior is not threadsafe. * Hence, the sqlite3_column_value() interface * is normally only useful within the implementation of * [application-defined SQL functions] or [virtual tables], not within * top-level application code. * * These routines may attempt to convert the datatype of the result. * ^For example, if the internal representation is FLOAT and a text result * is requested, [sqlite3_snprintf()] is used internally to perform the * conversion automatically. ^(The following table details the conversions * that are applied: * * * <table border="1"> * <tr><th> Internal Type <th> Requested Type <th> Conversion * * <tr><td> NULL <td> INTEGER <td> Result is 0 * <tr><td> NULL <td> FLOAT <td> Result is 0.0 * <tr><td> NULL <td> TEXT <td> Result is a NULL pointer * <tr><td> NULL <td> BLOB <td> Result is a NULL pointer * <tr><td> INTEGER <td> FLOAT <td> Convert from integer to float * <tr><td> INTEGER <td> TEXT <td> ASCII rendering of the integer * <tr><td> INTEGER <td> BLOB <td> Same as INTEGER->TEXT * <tr><td> FLOAT <td> INTEGER <td> [CAST] to INTEGER * <tr><td> FLOAT <td> TEXT <td> ASCII rendering of the float * <tr><td> FLOAT <td> BLOB <td> [CAST] to BLOB * <tr><td> TEXT <td> INTEGER <td> [CAST] to INTEGER * <tr><td> TEXT <td> FLOAT <td> [CAST] to REAL * <tr><td> TEXT <td> BLOB <td> No change * <tr><td> BLOB <td> INTEGER <td> [CAST] to INTEGER * <tr><td> BLOB <td> FLOAT <td> [CAST] to REAL * <tr><td> BLOB <td> TEXT <td> [CAST] to TEXT, ensure zero terminator * </table> * )^ * * Note that when type conversions occur, pointers returned by prior * calls to sqlite3_column_blob(), sqlite3_column_text(), and/or * sqlite3_column_text16() may be invalidated. * Type conversions and pointer invalidations might occur * in the following cases: * * <ul> * <li> The initial content is a BLOB and sqlite3_column_text() or * sqlite3_column_text16() is called. A zero-terminator might * need to be added to the string.</li> * <li> The initial content is UTF-8 text and sqlite3_column_bytes16() or * sqlite3_column_text16() is called. The content must be converted * to UTF-16.</li> * <li> The initial content is UTF-16 text and sqlite3_column_bytes() or * sqlite3_column_text() is called. The content must be converted * to UTF-8.</li> * </ul> * * ^Conversions between UTF-16be and UTF-16le are always done in place and do * not invalidate a prior pointer, though of course the content of the buffer * that the prior pointer references will have been modified. Other kinds * of conversion are done in place when it is possible, but sometimes they * are not possible and in those cases prior pointers are invalidated. * * The safest policy is to invoke these routines * in one of the following ways: * * <ul> * <li>sqlite3_column_text() followed by sqlite3_column_bytes()</li> * <li>sqlite3_column_blob() followed by sqlite3_column_bytes()</li> * <li>sqlite3_column_text16() followed by sqlite3_column_bytes16()</li> * </ul> * * In other words, you should call sqlite3_column_text(), * sqlite3_column_blob(), or sqlite3_column_text16() first to force the result * into the desired format, then invoke sqlite3_column_bytes() or * sqlite3_column_bytes16() to find the size of the result. Do not mix calls * to sqlite3_column_text() or sqlite3_column_blob() with calls to * sqlite3_column_bytes16(), and do not mix calls to sqlite3_column_text16() * with calls to sqlite3_column_bytes(). * * ^The pointers returned are valid until a type conversion occurs as * described above, or until [sqlite3_step()] or [sqlite3_reset()] or * [sqlite3_finalize()] is called. ^The memory space used to hold strings * and BLOBs is freed automatically. Do not pass the pointers returned * from [sqlite3_column_blob()], [sqlite3_column_text()], etc. into * [sqlite3_free()]. * * As long as the input parameters are correct, these routines will only * fail if an out-of-memory error occurs during a format conversion. * Only the following subset of interfaces are subject to out-of-memory * errors: * * <ul> * <li> sqlite3_column_blob() * <li> sqlite3_column_text() * <li> sqlite3_column_text16() * <li> sqlite3_column_bytes() * <li> sqlite3_column_bytes16() * </ul> * * If an out-of-memory error occurs, then the return value from these * routines is the same as if the column had contained an SQL NULL value. * Valid SQL NULL returns can be distinguished from out-of-memory errors * by invoking the [sqlite3_errcode()] immediately after the suspect * return value is obtained and before any * other SQLite interface is called on the same [database connection].

************************* sqlite3_column_  *******************************
* The following routines are used to access elements of the current row
* in the result set.

**Native result:** `const void *`.

**Call shape [`sqlite3_column_blob`](../db.lm2#L27898):**

```lm2
db\sql\sqlite3\column_blob(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94688) · [sqlite3.h:5416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5416) · [sqlite3.h:5629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5629) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_47549e91edd3301f"></a>
## `sqlite3_column_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_column_bytes ( sqlite3_stmt * , int iCol )
```

**Native result:** `int`.

**Call shape [`sqlite3_column_bytes`](../db.lm2#L27929):**

```lm2
db\sql\sqlite3\column_bytes(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5636) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3ca2f579b2a1b6dd"></a>
## `sqlite3_column_bytes16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_column_bytes16 ( sqlite3_stmt * , int iCol )
```

**Native result:** `int`.

**Call shape [`sqlite3_column_bytes16`](../db.lm2#L27936):**

```lm2
db\sql\sqlite3\column_bytes16(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5637) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_ffb29a2550f6ac79"></a>
## `sqlite3_column_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_column_count ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Number Of Columns In A Result Set * METHOD: sqlite3_stmt * * ^Return the number of columns in the result set returned by the * [prepared statement]. ^If this routine returns 0, that means the * [prepared statement] returns no data (for example an [UPDATE]). * ^However, just because this routine returns a positive number does not * mean that one or more rows of data will be returned. ^A SELECT statement * will always have a positive sqlite3_column_count() but depending on the * WHERE clause constraints and the table content, it might return no rows. * * See also: [sqlite3_data_count()]

* Return the number of columns in the result set for the statement pStmt.

**Native result:** `int`.

**Call shape [`sqlite3_column_count`](../db.lm2#L29438):**

```lm2
db\sql\sqlite3\column_count(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94574) · [sqlite3.h:5151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5151) · [sqlite3.h:5165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5165) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_80834bdae9546cd0"></a>
## `sqlite3_column_database_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_database_name ( sqlite3_stmt * , int )
```

* CAPI3REF: Source Of Data In A Query Result * METHOD: sqlite3_stmt * * ^These routines provide a means to determine the database, table, and * table column that is the origin of a particular result column in a * [SELECT] statement. * ^The name of the database or table or column can be returned as * either a UTF-8 or UTF-16 string. ^The _database_ routines return * the database name, the _table_ routines return the table name, and * the origin_ routines return the column name. * ^The returned string is valid until the [prepared statement] is destroyed * using [sqlite3_finalize()] or until the statement is automatically * reprepared by the first call to [sqlite3_step()] for a particular run * or until the same information is requested * again in a different encoding. * * ^The names returned are the original un-aliased names of the * database, table, and column. * * ^The first argument to these interfaces is a [prepared statement]. * ^These functions return information about the Nth result column returned by * the statement, where N is the second function argument. * ^The left-most column is column 0 for these routines. * * ^If the Nth column returned by the statement is an expression or * subquery and is not a column value, then all of these functions return * NULL. ^These routines might also return NULL if a memory allocation error * occurs. ^Otherwise, they return the name of the attached database, table, * or column that query result column was extracted from. * * ^As with all other SQLite APIs, those whose names end with "16" return * UTF-16 encoded strings and the other functions return UTF-8. * * ^These APIs are only available if the library was compiled with the * [SQLITE_ENABLE_COLUMN_METADATA] C-preprocessor symbol. * * If two or more threads call one or more * [sqlite3_column_database_name | column metadata interfaces] * for the same [prepared statement] and result column * at the same time then the results are undefined.

* Return the name of the database from which a result column derives.
* NULL is returned if the result column is an expression or constant or
* anything else which is not an unambiguous reference to a database column.

**Native result:** `const char *`.

**Call shape [`sqlite3_column_database_name`](../db.lm2#L27797):**

```lm2
db\sql\sqlite3\column_database_name(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94895) · [sqlite3.h:5197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5197) · [sqlite3.h:5239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5239) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_f46bbc5c8435d8e3"></a>
## `sqlite3_column_database_name16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_database_name16 ( sqlite3_stmt * , int )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_column_database_name16`](../db.lm2#L27838):**

```lm2
db\sql\sqlite3\column_database_name16(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5240) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_cc85dc3763be6b5b"></a>
## `sqlite3_column_decltype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_decltype ( sqlite3_stmt * , int )
```

* CAPI3REF: Declared Datatype Of A Query Result * METHOD: sqlite3_stmt * * ^(The first parameter is a [prepared statement]. * If this statement is a [SELECT] statement and the Nth column of the * returned result set of that [SELECT] is a table column (not an * expression or subquery) then the declared type of the table * column is returned.)^ ^If the Nth column of the result set is an * expression or subquery, then a NULL pointer is returned. * ^The returned string is always UTF-8 encoded. * * ^(For example, given the database schema: * * CREATE TABLE t1(c1 VARIANT); * * and the following statement to be compiled: * * SELECT c1 + 1, c1 FROM t1; * * this routine would return the string "VARIANT" for the second result * column (i==1), and a NULL pointer for the first result column (i==0).)^ * * ^SQLite uses dynamic run-time typing. ^So just because a column * is declared to contain a particular type does not mean that the * data stored in that column is of the declared type. SQLite is * strongly typed, but the typing is dynamic not static. ^Type * is associated with individual values, not with the containers * used to hold those values.

* Return the column declaration type (if applicable) of the 'i'th column
* of the result set of SQL statement pStmt.

**Native result:** `const char *`.

**Call shape [`sqlite3_column_decltype`](../db.lm2#L27807):**

```lm2
db\sql\sqlite3\column_decltype(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94880) · [sqlite3.h:5246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5246) · [sqlite3.h:5276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5276) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_636d869264849513"></a>
## `sqlite3_column_decltype16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_decltype16 ( sqlite3_stmt * , int )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_column_decltype16`](../db.lm2#L27845):**

```lm2
db\sql\sqlite3\column_decltype16(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5277) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_57cbf18afd047b90"></a>
## `sqlite3_column_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `double`.

```c
SQLITE_API double sqlite3_column_double ( sqlite3_stmt * , int iCol )
```

**Native result:** `double`.

**Call shape [`sqlite3_column_double`](../db.lm2#L27917):**

```lm2
db\sql\sqlite3\column_double(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5630) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_61418369c7dc0b0e"></a>
## `sqlite3_column_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_column_int ( sqlite3_stmt * , int iCol )
```

**Native result:** `int`.

**Call shape [`sqlite3_column_int`](../db.lm2#L27943):**

```lm2
db\sql\sqlite3\column_int(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5631) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_e0efa67849c4d3f5"></a>
## `sqlite3_column_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_column_int64 ( sqlite3_stmt * , int iCol )
```

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_column_int64`](../db.lm2#L27974):**

```lm2
db\sql\sqlite3\column_int64(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5632) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_b7a814dfb32052f7"></a>
## `sqlite3_column_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `N` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_name ( sqlite3_stmt * , int N )
```

* CAPI3REF: Column Names In A Result Set * METHOD: sqlite3_stmt * * ^These routines return the name assigned to a particular column * in the result set of a [SELECT] statement. ^The sqlite3_column_name() * interface returns a pointer to a zero-terminated UTF-8 string * and sqlite3_column_name16() returns a pointer to a zero-terminated * UTF-16 string. ^The first parameter is the [prepared statement] * that implements the [SELECT] statement. ^The second parameter is the * column number. ^The leftmost column is number 0. * * ^The returned string pointer is valid until either the [prepared statement] * is destroyed by [sqlite3_finalize()] or until the statement is automatically * reprepared by the first call to [sqlite3_step()] for a particular run * or until the next call to * sqlite3_column_name() or sqlite3_column_name16() on the same column. * * ^If sqlite3_malloc() fails during the processing of either routine * (for example during a conversion from UTF-8 to UTF-16) then a * NULL pointer is returned. * * ^The name of a result column is the value of the "AS" clause for * that column, if there is an AS clause. If there is no AS clause * then the name of the column is unspecified and may change from * one release of SQLite to the next.

* Return the name of the Nth column of the result set returned by SQL
* statement pStmt.

**Native result:** `const char *`.

**Call shape [`sqlite3_column_name`](../db.lm2#L27759):**

```lm2
db\sql\sqlite3\column_name(input_arg1 input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94857) · [sqlite3.h:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5167) · [sqlite3.h:5194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5194) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_0990cd1c1bfae190"></a>
## `sqlite3_column_name16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `N` | `int` | — |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_name16 ( sqlite3_stmt * , int N )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_column_name16`](../db.lm2#L27771):**

```lm2
db\sql\sqlite3\column_name16(input_arg1 input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5195) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_6b89285cac853d1b"></a>
## `sqlite3_column_origin_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_origin_name ( sqlite3_stmt * , int )
```

* Return the name of the table column from which a result column derives. * NULL is returned if the result column is an expression or constant or * anything else which is not an unambiguous reference to a database column.

**Native result:** `const char *`.

**Call shape [`sqlite3_column_origin_name`](../db.lm2#L27817):**

```lm2
db\sql\sqlite3\column_origin_name(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94923) · [sqlite3.h:5243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5243) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3b6eb13f739f0b31"></a>
## `sqlite3_column_origin_name16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_origin_name16 ( sqlite3_stmt * , int )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_column_origin_name16`](../db.lm2#L27852):**

```lm2
db\sql\sqlite3\column_origin_name16(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5244) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_0c950e0eba145f54"></a>
## `sqlite3_column_table_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_column_table_name ( sqlite3_stmt * , int )
```

* Return the name of the table from which a result column derives. * NULL is returned if the result column is an expression or constant or * anything else which is not an unambiguous reference to a database column.

**Native result:** `const char *`.

**Call shape [`sqlite3_column_table_name`](../db.lm2#L27826):**

```lm2
db\sql\sqlite3\column_table_name(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94909) · [sqlite3.h:5241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5241) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_06d442d90f15b0a0"></a>
## `sqlite3_column_table_name16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `int` | — |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_table_name16 ( sqlite3_stmt * , int )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_column_table_name16`](../db.lm2#L27859):**

```lm2
db\sql\sqlite3\column_table_name16(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5242) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_e7c2168a0941e6f9"></a>
## `sqlite3_column_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `const_uchar_ptr`.

```c
SQLITE_API const unsigned char * sqlite3_column_text ( sqlite3_stmt * , int iCol )
```

**Native result:** `const unsigned char *`.

**Call shape [`sqlite3_column_text`](../db.lm2#L27883):**

```lm2
db\sql\sqlite3\column_text(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5633) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_84d4fe72f863306f"></a>
## `sqlite3_column_text16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_column_text16 ( sqlite3_stmt * , int iCol )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_column_text16`](../db.lm2#L27905):**

```lm2
db\sql\sqlite3\column_text16(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5634) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_752d4f8105100099"></a>
## `sqlite3_column_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_column_type ( sqlite3_stmt * , int iCol )
```

**Native result:** `int`.

**Call shape [`sqlite3_column_type`](../db.lm2#L27950):**

```lm2
db\sql\sqlite3\column_type(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5638) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_d7c6ba696860c3e9"></a>
## `sqlite3_column_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `iCol` | `int` | — |

**LMX result type:** `@sqlite3_value`.

```c
SQLITE_API sqlite3_value * sqlite3_column_value ( sqlite3_stmt * , int iCol )
```

**Native result:** `sqlite3_value *`.

**Call shape [`sqlite3_column_value`](../db.lm2#L27962):**

```lm2
db\sql\sqlite3\column_value(input_arg1 input_iCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5635) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_18b9c5930973fb5a"></a>
## `sqlite3_commit_hook`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | Attach the hook to this database |
| `arg2` | `sqlite3_commit_hook_arg2_callback` | Function to invoke on each commit |
| `arg3` | `@` | Argument to the function |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_commit_hook ( sqlite3 * , int ( * ) ( void * ) , void * )
```

* CAPI3REF: Commit And Rollback Notification Callbacks * METHOD: sqlite3 * * ^The sqlite3_commit_hook() interface registers a callback * function to be invoked whenever a transaction is [COMMIT | committed]. * ^Any callback set by a previous call to sqlite3_commit_hook() * for the same database connection is overridden. * ^The sqlite3_rollback_hook() interface registers a callback * function to be invoked whenever a transaction is [ROLLBACK | rolled back]. * ^Any callback set by a previous call to sqlite3_rollback_hook() * for the same database connection is overridden. * ^The pArg argument is passed through to the callback. * ^If the callback on a commit hook function returns non-zero, * then the commit is converted into a rollback. * * ^The sqlite3_commit_hook(D,C,P) and sqlite3_rollback_hook(D,C,P) functions * return the P argument from the previous call of the same function * on the same [database connection] D, or NULL for * the first call for each function on D. * * The commit and rollback hook callbacks are not reentrant. * The callback implementation must not do anything that will modify * the database connection that invoked the callback. Any actions * to modify the database connection must be deferred until after the * completion of the [sqlite3_step()] call that triggered the commit * or rollback hook in the first place. * Note that running any other SQL statements, including SELECT statements, * or merely calling [sqlite3_prepare_v2()] and [sqlite3_step()] will modify * the database connections for the meaning of "modify" in this paragraph. * * ^Registering a NULL function disables the callback. * * ^When the commit hook callback routine returns zero, the [COMMIT] * operation is allowed to continue normally. ^If the commit hook * returns non-zero, then the [COMMIT] is converted into a [ROLLBACK]. * ^The rollback hook is invoked on a rollback that results from a commit * hook returning non-zero, just as it would be with any other rollback. * * ^For the purposes of this API, a transaction is said to have been * rolled back if an explicit "ROLLBACK" statement is executed, or * an error or constraint causes an implicit rollback to occur. * ^The rollback callback is not invoked if a transaction is * automatically rolled back because the database connection is closed. * * See also the [sqlite3_update_hook()] interface.

**Native result:** `void *`.

**Call shape [`sqlite3_commit_hook`](../db.lm2#L27493):**

```lm2
db\sql\sqlite3\commit_hook(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:7164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7164) · [sqlite3.h:7211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7211) · [sqlite3.c:190724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190724) · [sqlite3.c:190725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190725) · [sqlite3.c:190726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190726)


<a id="method-capi_5ef40bfcfae99a6b"></a>
## `sqlite3_compileoption_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_compileoption_get ( int N )
```

* Return the N-th compile-time option string. If N is out of range, * return a NULL pointer.

**Native result:** `const char *`.

**Call shape [`sqlite3_compileoption_get`](../db.lm2#L24832):**

```lm2
db\sql\sqlite3\compileoption_get(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193611) · [sqlite3.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L217)


<a id="method-capi_741f8af29f4db37b"></a>
## `sqlite3_compileoption_used`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zOptName` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_compileoption_used ( const char * zOptName )
```

* CAPI3REF: Run-Time Library Compilation Options Diagnostics * * ^The sqlite3_compileoption_used() function returns 0 or 1 * indicating whether the specified option was defined at * compile time. ^The SQLITE_ prefix may be omitted from the * option name passed to sqlite3_compileoption_used(). * * ^The sqlite3_compileoption_get() function allows iterating * over the list of options that were defined at compile time by * returning the N-th compile time option string. ^If N is out of range, * sqlite3_compileoption_get() returns a NULL pointer. ^The SQLITE_ * prefix is omitted from any strings returned by * sqlite3_compileoption_get(). * * ^Support for the diagnostic functions sqlite3_compileoption_used() * and sqlite3_compileoption_get() may be omitted by specifying the * [SQLITE_OMIT_COMPILEOPTION_DIAGS] option at compile time. * * See also: SQL functions [sqlite_compileoption_used()] and * [sqlite_compileoption_get()] and the [compile_options pragma].

* Given the name of a compile-time option, return true if that option
* was used and false if not.
*
* The name can optionally begin with "SQLITE_" but the "SQLITE_" prefix
* is not required for a match.

**Native result:** `int`.

**Call shape [`sqlite3_compileoption_used`](../db.lm2#L24767):**

```lm2
db\sql\sqlite3\compileoption_used(input_zOptName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193575) · [sqlite3.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L193) · [sqlite3.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L216)


<a id="method-capi_a5057cd117b3f1fc"></a>
## `sqlite3_complete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sql` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_complete ( const char * sql )
```

* CAPI3REF: Determine If An SQL Statement Is Complete * * These routines are useful during command-line input to determine if the * currently entered text seems to form a complete SQL statement or * if additional input is needed before sending the text into * SQLite for parsing. ^The sqlite3_complete(X) and sqlite3_complete16(X) * routines return 1 if the input string X appears to be a complete SQL * statement. ^A statement is judged to be * complete if it ends with a semicolon token and is not a prefix of a * well-formed CREATE TRIGGER statement. ^Semicolons that are embedded within * string literals or quoted identifier names or comments are not * independent tokens (they are part of the token in which they are * embedded) and thus do not count as a statement terminator. ^Whitespace * and comments that follow the final semicolon are ignored. * * ^The sqlite3_complete(X) and sqlite3_complete16(X) routines return 0 * if the statement is incomplete. ^If a memory allocation fails, then * SQLITE_NOMEM is returned. * * The [sqlite3_incomplete(X)] routine is similar to [sqlite3_complete(X)] * except that sqlite3_incomplete(X) returns SQLITE_OK if the input X is * complete, SQLITE_EMPTY if input X consists entirely of whitespace and/or * comments, SQLITE_MISUSE if X is a NULL pointer, and some other non-zero * value if X is incomplete. The non-zero return from * sqlite3_incomplete(X) contains additional information about what is * needed to complete the input X. See the header comment on the * implemenation of the sqlite3_incomplete() routine for a full description * of its non-zero return values. The sqlite3_incomplete(X) interface * is only available for UTF-8 text. * * ^None of these routines do a full parse the SQL statements and thus * will not detect syntactically incorrect SQL. They only determine if * input text has properly terminated comments, string literals, and * quoted identifiers, and if the statement ends with a semicolon. * * ^(If SQLite has not been initialized using [sqlite3_initialize()] prior * to invoking sqlite3_complete16() then sqlite3_initialize() is invoked * automatically by sqlite3_complete16(). If that initialization fails, * then the return value from sqlite3_complete16() will be non-zero * regardless of whether or not the input SQL is complete.)^ * * The X input to [sqlite3_complete(X)] and [sqlite3_incomplete(X)] * must be a zero-terminated UTF-8 string. * * The input to [sqlite3_complete16()] must be a zero-terminated * UTF-16 string in native byte order.

**Native result:** `int`.

**Call shape [`sqlite3_complete`](../db.lm2#L24729):**

```lm2
db\sql\sqlite3\complete(input_sql)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:2957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2957) · [sqlite3.h:3005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3005)


<a id="method-capi_45f24887f6ed43a0"></a>
## `sqlite3_complete16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sql` | `const_void_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_complete16 ( const void * sql )
```

* This routine is the same as the sqlite3_complete() routine described * above, except that the parameter is required to be UTF-16 encoded, not * UTF-8.

**Native result:** `int`.

**Call shape [`sqlite3_complete16`](../db.lm2#L24821):**

```lm2
db\sql\sqlite3\complete16(input_sql)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:188228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188228) · [sqlite3.h:3006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3006)


<a id="method-capi_ef68998fd2592423"></a>
## `sqlite3_config`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_config ( int , ... )
```

* CAPI3REF: Configuring The SQLite Library * * The sqlite3_config() interface is used to make global configuration * changes to SQLite in order to tune SQLite to the specific needs of * the application. The default configuration is recommended for most * applications and so this routine is usually not necessary. It is * provided to support rare applications with unusual needs. * * The sqlite3_config() interface is not threadsafe. The application * must ensure that no other SQLite interfaces are invoked by other * threads while sqlite3_config() is running. * * The first argument to sqlite3_config() is an integer * [configuration option] that determines * what property of SQLite is to be configured. Subsequent arguments * vary depending on the [configuration option] * in the first argument. * * For most configuration options, the sqlite3_config() interface * may only be invoked prior to library initialization using * [sqlite3_initialize()] or after shutdown by [sqlite3_shutdown()]. * The exceptional configuration options that may be invoked at any time * are called "anytime configuration options". * ^If sqlite3_config() is called after [sqlite3_initialize()] and before * [sqlite3_shutdown()] with a first argument that is not an anytime * configuration option, then the sqlite3_config() call will * return SQLITE_MISUSE. * Note, however, that ^sqlite3_config() can be called as part of the * implementation of an application-defined [sqlite3_os_init()]. * * ^When a configuration option is set, sqlite3_config() returns [SQLITE_OK]. * ^If the option is unknown or SQLite is unable to set the option * then this routine returns a non-zero [error code].

**Native result:** `int`.

**Call form `sqlite3_config`:** variadic arguments require a finite typed specialization

Source: [sqlite3.h:1694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1694) · [sqlite3.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1729)


<a id="method-capi_4e030dfc1904c4ae"></a>
## `sqlite3_context_db_handle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |

**LMX result type:** `@sqlite3`.

```c
SQLITE_API sqlite3 * sqlite3_context_db_handle ( sqlite3_context * )
```

* CAPI3REF: Database Connection For Functions * METHOD: sqlite3_context * * ^The sqlite3_context_db_handle() interface returns a copy of * the pointer to the [database connection] (the 1st parameter) * of the [sqlite3_create_function()] * and [sqlite3_create_function16()] routines that originally * registered the application defined function.

* Extract the user data from a sqlite3_context structure and return a
* pointer to it.
*
* IMPLEMENTATION-OF: R-46798-50301 The sqlite3_context_db_handle() interface
* returns a copy of the pointer to the database connection (the 1st
* parameter) of the sqlite3_create_function() and
* sqlite3_create_function16() routines that originally registered the
* application defined function.

**Native result:** `sqlite3 *`.

**Call shape [`sqlite3_context_db_handle`](../db.lm2#L29138):**

```lm2
db\sql\sqlite3\context_db_handle(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94286) · [sqlite3.h:6320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6320) · [sqlite3.h:6330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6330) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_f6c428424784cdee"></a>
## `sqlite3_create_collation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zName` | `const_char_ptr` | — |
| `eTextRep` | `int` | — |
| `pArg` | `@` | — |
| `xCompare` | `sqlite3_create_collation_xCompare_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_collation ( sqlite3 * , const char * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) )
```

* CAPI3REF: Define New Collating Sequences * METHOD: sqlite3 * * ^These functions add, remove, or modify a [collation] associated * with the [database connection] specified as the first argument. * * ^The name of the collation is a UTF-8 string * for sqlite3_create_collation() and sqlite3_create_collation_v2() * and a UTF-16 string in native byte order for sqlite3_create_collation16(). * ^Collation names that compare equal according to [sqlite3_strnicmp()] are * considered to be the same name. * * ^(The third argument (eTextRep) must be one of the constants: * <ul> * <li> [SQLITE_UTF8], * <li> [SQLITE_UTF16LE], * <li> [SQLITE_UTF16BE], * <li> [SQLITE_UTF16], or * <li> [SQLITE_UTF16_ALIGNED]. * </ul>)^ * ^The eTextRep argument determines the encoding of strings passed * to the collating function callback, xCompare. * ^The [SQLITE_UTF16] and [SQLITE_UTF16_ALIGNED] values for eTextRep * force strings to be UTF16 with native byte order. * ^The [SQLITE_UTF16_ALIGNED] value for eTextRep forces strings to begin * on an even byte address. * * ^The fourth argument, pArg, is an application data pointer that is passed * through as the first argument to the collating function callback. * * ^The fifth argument, xCompare, is a pointer to the collating function. * ^Multiple collating functions can be registered using the same name but * with different eTextRep parameters and SQLite will use whichever * function requires the least amount of data transformation. * ^If the xCompare argument is NULL then the collating function is * deleted. ^When all collating functions having the same name are deleted, * that collation is no longer usable. * * ^The collating function callback is invoked with a copy of the pArg * application data pointer and with two strings in the encoding specified * by the eTextRep argument. The two integer parameters to the collating * function callback are the length of the two strings, in bytes. The collating * function must return an integer that is negative, zero, or positive * if the first string is less than, equal to, or greater than the second, * respectively. A collating function must always return the same answer * given the same inputs. If two or more collating functions are registered * to the same collation name (using different eTextRep values) then all * must give an equivalent answer when invoked with equivalent strings. * The collating function must obey the following properties for all * strings A, B, and C: * * <ol> * <li> If A==B then B==A. * <li> If A==B and B==C then A==C. * <li> If A<B THEN B>A. * <li> If A<B and B<C then A<C. * </ol> * * If a collating function fails any of the above constraints and that * collating function is registered and used, then the behavior of SQLite * is undefined. * * ^The sqlite3_create_collation_v2() works like sqlite3_create_collation() * with the addition that the xDestroy callback is invoked on pArg when * the collating function is deleted. * ^Collating functions are deleted when they are overridden by later * calls to the collation creation functions or when the * [database connection] is closed using [sqlite3_close()]. * * ^The xDestroy callback is <u>not</u> called if the * sqlite3_create_collation_v2() function fails. Applications that invoke * sqlite3_create_collation_v2() with a non-NULL xDestroy argument should * check the return code and dispose of the application data pointer * themselves rather than expecting SQLite to deal with it for them. * This is different from every other SQLite interface. The inconsistency * is unfortunate but cannot be changed without breaking backwards * compatibility. * * See also: [sqlite3_collation_needed()] and [sqlite3_collation_needed16()].

* Register a new collation sequence with the database handle db.

**Native result:** `int`.

**Call shape [`sqlite3_create_collation`](../db.lm2#L26048):**

```lm2
db\sql\sqlite3\create_collation(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192160) · [sqlite3.h:6688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6688) · [sqlite3.h:6769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6769) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_3a8d729435fd0530"></a>
## `sqlite3_create_collation16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zName` | `const_void_ptr` | — |
| `eTextRep` | `int` | — |
| `pArg` | `@` | — |
| `xCompare` | `sqlite3_create_collation16_xCompare_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_collation16 ( sqlite3 * , const void * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) )
```

* Register a new collation sequence with the database handle db.

**Native result:** `int`.

**Call shape [`sqlite3_create_collation16`](../db.lm2#L26438):**

```lm2
db\sql\sqlite3\create_collation16(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192198) · [sqlite3.h:6784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6784) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_5682692c21a93532"></a>
## `sqlite3_create_collation_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zName` | `const_char_ptr` | — |
| `eTextRep` | `int` | — |
| `pArg` | `@` | — |
| `xCompare` | `sqlite3_create_collation_v2_xCompare_callback` | — |
| `xDestroy` | `sqlite3_create_collation_v2_xDestroy_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_collation_v2 ( sqlite3 * , const char * zName , int eTextRep , void * pArg , int ( * xCompare ) ( void * , int , const void * , int , const void * ) , void ( * xDestroy ) ( void * ) )
```

* Register a new collation sequence with the database handle db.

**Native result:** `int`.

**Call shape [`sqlite3_create_collation_v2`](../db.lm2#L26025):**

```lm2
db\sql\sqlite3\create_collation_v2(input_arg1 input_zName input_eTextRep input_pArg input_xCompare input_xDestroy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192173) · [sqlite3.h:6776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6776) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_b0e2c4b8eee4cad2"></a>
## `sqlite3_create_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zDatabase` | `const_char_ptr` | — |
| `zJournal` | `const_char_ptr` | — |
| `zWal` | `const_char_ptr` | — |
| `nParam` | `int` | — |
| `azParam` | `const_char_ptr_ptr` | — |

**LMX result type:** `sqlite3_filename`.

```c
SQLITE_API sqlite3_filename sqlite3_create_filename ( const char * zDatabase , const char * zJournal , const char * zWal , int nParam , const char * * azParam )
```

* CAPI3REF: Create and Destroy VFS Filenames * * These interfaces are provided for use by [VFS shim] implementations and * are not useful outside of that context. * * The sqlite3_create_filename(D,J,W,N,P) allocates memory to hold a version of * database filename D with corresponding journal file J and WAL file W and * an array P of N URI Key/Value pairs. The result from * sqlite3_create_filename(D,J,W,N,P) is a pointer to a database filename that * is safe to pass to routines like: * <ul> * <li> [sqlite3_uri_parameter()], * <li> [sqlite3_uri_boolean()], * <li> [sqlite3_uri_int64()], * <li> [sqlite3_uri_key()], * <li> [sqlite3_filename_database()], * <li> [sqlite3_filename_journal()], or * <li> [sqlite3_filename_wal()]. * </ul> * If a memory allocation error occurs, sqlite3_create_filename() might * return a NULL pointer. The memory obtained from sqlite3_create_filename(X) * must be released by a corresponding call to sqlite3_free_filename(Y). * * The P parameter in sqlite3_create_filename(D,J,W,N,P) should be an array * of 2*N pointers to strings. Each pair of pointers in this array corresponds * to a key and value for a query parameter. The P parameter may be a NULL * pointer if N is zero. None of the 2*N pointers in the P array may be * NULL pointers and key pointers should not be empty strings. * None of the D, J, or W parameters to sqlite3_create_filename(D,J,W,N,P) may * be NULL pointers, though they can be empty strings. * * The sqlite3_free_filename(Y) routine releases a memory allocation * previously obtained from sqlite3_create_filename(). Invoking * sqlite3_free_filename(Y) where Y is a NULL pointer is a harmless no-op. * * If the Y parameter to sqlite3_free_filename(Y) is anything other * than a NULL pointer or a pointer previously acquired from * sqlite3_create_filename(), then bad things such as heap * corruption or segfaults may occur. The value Y should not be * used again after sqlite3_free_filename(Y) has been called. This means * that if the [sqlite3_vfs.xOpen()] method of a VFS has been called using Y, * then the corresponding [sqlite3_module.xClose() method should also be * invoked prior to calling sqlite3_free_filename(Y).

* Allocate memory to hold names for a database, journal file, WAL file,
* and query parameters.  The pointer returned is valid for use by
* sqlite3_filename_database() and sqlite3_uri_parameter() and related
* functions.
*
* Memory layout must be compatible with that generated by the pager
* and expected by sqlite3_uri_parameter() and databaseName().

**Native result:** `sqlite3_filename`.

**Call shape [`sqlite3_create_filename`](../db.lm2#L24944):**

```lm2
db\sql\sqlite3\create_filename(input_zDatabase input_zJournal input_zWal input_nParam input_azParam)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193234) · [sqlite3.h:4163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4163) · [sqlite3.h:4208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4208)


<a id="method-capi_d132d1088f54f0e9"></a>
## `sqlite3_create_function`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zFunctionName` | `const_char_ptr` | — |
| `nArg` | `int` | — |
| `eTextRep` | `int` | — |
| `pApp` | `@` | — |
| `xFunc` | `sqlite3_create_function_xFunc_callback` | — |
| `xStep` | `sqlite3_create_function_xStep_callback` | — |
| `xFinal` | `sqlite3_create_function_xFinal_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_function ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) )
```

* CAPI3REF: Create Or Redefine SQL Functions * KEYWORDS: {function creation routines} * METHOD: sqlite3 * * ^These functions (collectively known as "function creation routines") * are used to add SQL functions or aggregates or to redefine the behavior * of existing SQL functions or aggregates. The only differences between * the three "sqlite3_create_function*" routines are the text encoding * expected for the second parameter (the name of the function being * created) and the presence or absence of a destructor callback for * the application data pointer. Function sqlite3_create_window_function() * is similar, but allows the user to supply the extra callback functions * needed by [aggregate window functions]. * * ^The first parameter is the [database connection] to which the SQL * function is to be added. ^If an application uses more than one database * connection then application-defined SQL functions must be added * to each database connection separately. * * ^The second parameter is the name of the SQL function to be created or * redefined. ^The length of the name is limited to 255 bytes in a UTF-8 * representation, exclusive of the zero-terminator. ^Note that the name * length limit is in UTF-8 bytes, not characters nor UTF-16 bytes. * ^Any attempt to create a function with a longer name * will result in [SQLITE_MISUSE] being returned. * * ^The third parameter (nArg) * is the number of arguments that the SQL function or * aggregate takes. ^If this parameter is -1, then the SQL function or * aggregate may take any number of arguments between 0 and the limit * set by [sqlite3_limit]([SQLITE_LIMIT_FUNCTION_ARG]). If the third * parameter is less than -1 or greater than 127 then the behavior is * undefined. * * ^The fourth parameter, eTextRep, specifies what * [SQLITE_UTF8 | text encoding] this SQL function prefers for * its parameters. The application should set this parameter to * [SQLITE_UTF16LE] if the function implementation invokes * [sqlite3_value_text16le()] on an input, or [SQLITE_UTF16BE] if the * implementation invokes [sqlite3_value_text16be()] on an input, or * [SQLITE_UTF16] if [sqlite3_value_text16()] is used, or [SQLITE_UTF8] * otherwise. ^The same SQL function may be registered multiple times using * different preferred text encodings, with different implementations for * each encoding. * ^When multiple implementations of the same function are available, SQLite * will pick the one that involves the least amount of data conversion. * * ^The fourth parameter may optionally be ORed with [SQLITE_DETERMINISTIC] * to signal that the function will always return the same result given * the same inputs within a single SQL statement. Most SQL functions are * deterministic. The built-in [random()] SQL function is an example of a * function that is not deterministic. The SQLite query planner is able to * perform additional optimizations on deterministic functions, so use * of the [SQLITE_DETERMINISTIC] flag is recommended where possible. * * ^The fourth parameter may also optionally include the [SQLITE_DIRECTONLY] * flag, which if present prevents the function from being invoked from * within VIEWs, TRIGGERs, CHECK constraints, generated column expressions, * index expressions, or the WHERE clause of partial indexes. * * For best security, the [SQLITE_DIRECTONLY] flag is recommended for * all application-defined SQL functions that do not need to be * used inside of triggers, views, CHECK constraints, or other elements of * the database schema. This flag is especially recommended for SQL * functions that have side effects or reveal internal application state. * Without this flag, an attacker might be able to modify the schema of * a database file to include invocations of the function with parameters * chosen by the attacker, which the application will then execute when * the database file is opened and read. * * ^(The fifth parameter is an arbitrary pointer. The implementation of the * function can gain access to this pointer using [sqlite3_user_data()].)^ * * ^The sixth, seventh and eighth parameters passed to the three * "sqlite3_create_function*" functions, xFunc, xStep and xFinal, are * pointers to C-language functions that implement the SQL function or * aggregate. ^A scalar SQL function requires an implementation of the xFunc * callback only; NULL pointers must be passed as the xStep and xFinal * parameters. ^An aggregate SQL function requires an implementation of xStep * and xFinal and NULL pointer must be passed for xFunc. ^To delete an existing * SQL function or aggregate, pass NULL pointers for all three function * callbacks. * * ^The sixth, seventh, eighth and ninth parameters (xStep, xFinal, xValue * and xInverse) passed to sqlite3_create_window_function are pointers to * C-language callbacks that implement the new function. xStep and xFinal * must both be non-NULL. xValue and xInverse may either both be NULL, in * which case a regular aggregate function is created, or must both be * non-NULL, in which case the new function may be used as either an aggregate * or aggregate window function. More details regarding the implementation * of aggregate window functions are * [user-defined window functions|available here]. * * ^(If the final parameter to sqlite3_create_function_v2() or * sqlite3_create_window_function() is not NULL, then it is the destructor for * the application data pointer. The destructor is invoked when the function * is deleted, either by being overloaded or when the database connection * closes.)^ ^The destructor is also invoked if the call to * sqlite3_create_function_v2() fails. ^When the destructor callback is * invoked, it is passed a single argument which is a copy of the application * data pointer which was the fifth parameter to sqlite3_create_function_v2(). * * ^It is permitted to register multiple implementations of the same * functions with the same name but with either differing numbers of * arguments or differing preferred text encodings. ^SQLite will use * the implementation that most closely matches the way in which the * SQL function is used. ^A function implementation with a non-negative * nArg parameter is a better match than a function implementation with * a negative nArg. ^A function where the preferred text encoding * matches the database encoding is a better * match than a function where the encoding is different. * ^A function where the encoding difference is between UTF16le and UTF16be * is a closer match than a function where the encoding difference is * between UTF8 and UTF16. * * ^Built-in functions may be overloaded by new application-defined functions. * * ^An application-defined function is permitted to call other * SQLite interfaces. However, such calls must not * close the database connection nor finalize or reset the prepared * statement in which the function is running.

* Create new user functions.

**Native result:** `int`.

**Call shape [`sqlite3_create_function`](../db.lm2#L25953):**

```lm2
db\sql\sqlite3\create_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190500) · [sqlite3.h:5708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5708) · [sqlite3.h:5831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5831) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_cb1c3cb3c8181415"></a>
## `sqlite3_create_function16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zFunctionName` | `const_void_ptr` | — |
| `nArg` | `int` | — |
| `eTextRep` | `int` | — |
| `pApp` | `@` | — |
| `xFunc` | `sqlite3_create_function16_xFunc_callback` | — |
| `xStep` | `sqlite3_create_function16_xStep_callback` | — |
| `xFinal` | `sqlite3_create_function16_xFinal_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_function16 ( sqlite3 * db , const void * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_create_function16`](../db.lm2#L26418):**

```lm2
db\sql\sqlite3\create_function16(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5841) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a454d992d93140a2"></a>
## `sqlite3_create_function_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zFunctionName` | `const_char_ptr` | — |
| `nArg` | `int` | — |
| `eTextRep` | `int` | — |
| `pApp` | `@` | — |
| `xFunc` | `sqlite3_create_function_v2_xFunc_callback` | — |
| `xStep` | `sqlite3_create_function_v2_xStep_callback` | — |
| `xFinal` | `sqlite3_create_function_v2_xFinal_callback` | — |
| `xDestroy` | `sqlite3_create_function_v2_xDestroy_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_function_v2 ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xFunc ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) , void ( * xDestroy ) ( void * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_create_function_v2`](../db.lm2#L25924):**

```lm2
db\sql\sqlite3\create_function_v2(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal input_xDestroy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5851) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_33f58545b6168db9"></a>
## `sqlite3_create_module`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection to register module with |
| `zName` | `const_char_ptr` | Name of the module |
| `p` | `@const_sqlite3_module` | Methods for the module |
| `pClientData` | `@` | Client data for xCreate/xConnect |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_module ( sqlite3 * db , const char * zName , const sqlite3_module * p , void * pClientData )
```

* CAPI3REF: Register A Virtual Table Implementation * METHOD: sqlite3 * * ^These routines are used to register a new [virtual table module] name. * ^Module names must be registered before * creating a new [virtual table] using the module and before using a * preexisting [virtual table] for the module. * * ^The module name is registered on the [database connection] specified * by the first parameter. ^The name of the module is given by the * second parameter. ^The third parameter is a pointer to * the implementation of the [virtual table module]. ^The fourth * parameter is an arbitrary client data pointer that is passed through * into the [xCreate] and [xConnect] methods of the virtual table module * when a new virtual table is being created or reinitialized. * * ^The sqlite3_create_module_v2() interface has a fifth parameter which * is a pointer to a destructor for the pClientData. ^SQLite will * invoke the destructor function (if it is not NULL) when SQLite * no longer needs the pClientData pointer. ^The destructor will also * be invoked if the call to sqlite3_create_module_v2() fails. * ^The sqlite3_create_module() * interface is equivalent to sqlite3_create_module_v2() with a NULL * destructor. * * ^If the third parameter (the pointer to the sqlite3_module object) is * NULL then no new module is created and any existing modules with the * same name are dropped. * * See also: [sqlite3_drop_modules()]

**Native result:** `int`.

**Call shape [`sqlite3_create_module`](../db.lm2#L26172):**

```lm2
db\sql\sqlite3\create_module(input_db input_zName input_p input_pClientData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:7984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7984) · [sqlite3.h:8016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8016) · [sqlite3.c:8338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8338) · [sqlite3.c:8340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8340) · [sqlite3.c:8341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8341) · [sqlite3.c:8339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8339)


<a id="method-capi_9eb114e65b7ef038"></a>
## `sqlite3_create_module_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection to register module with |
| `zName` | `const_char_ptr` | Name of the module |
| `p` | `@const_sqlite3_module` | Methods for the module |
| `pClientData` | `@` | Client data for xCreate/xConnect |
| `xDestroy` | `sqlite3_create_module_v2_xDestroy_callback` | Module destructor function |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_module_v2 ( sqlite3 * db , const char * zName , const sqlite3_module * p , void * pClientData , void ( * xDestroy ) ( void * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_create_module_v2`](../db.lm2#L26190):**

```lm2
db\sql\sqlite3\create_module_v2(input_db input_zName input_p input_pClientData input_xDestroy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:8022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8022) · [sqlite3.c:8344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8344) · [sqlite3.c:8346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8346) · [sqlite3.c:8347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8347) · [sqlite3.c:8348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8348) · [sqlite3.c:8345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8345)


<a id="method-capi_4b7674e6e82f4ae7"></a>
## `sqlite3_create_window_function`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zFunctionName` | `const_char_ptr` | — |
| `nArg` | `int` | — |
| `eTextRep` | `int` | — |
| `pApp` | `@` | — |
| `xStep` | `sqlite3_create_window_function_xStep_callback` | — |
| `xFinal` | `sqlite3_create_window_function_xFinal_callback` | — |
| `xValue` | `sqlite3_create_window_function_xValue_callback` | — |
| `xInverse` | `sqlite3_create_window_function_xInverse_callback` | — |
| `xDestroy` | `sqlite3_create_window_function_xDestroy_callback` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_create_window_function ( sqlite3 * db , const char * zFunctionName , int nArg , int eTextRep , void * pApp , void ( * xStep ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xFinal ) ( sqlite3_context * ) , void ( * xValue ) ( sqlite3_context * ) , void ( * xInverse ) ( sqlite3_context * , int , sqlite3_value * * ) , void ( * xDestroy ) ( void * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_create_window_function`](../db.lm2#L25982):**

```lm2
db\sql\sqlite3\create_window_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xStep input_xFinal input_xValue input_xInverse input_xDestroy)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:5862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5862) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a92a59cf42644af1"></a>
## `sqlite3_data_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_data_count ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Number of columns in a result set * METHOD: sqlite3_stmt * * ^The sqlite3_data_count(P) interface returns the number of columns in the * current row of the result set of [prepared statement] P. * ^If prepared statement P does not have results ready to return * (via calls to the [sqlite3_column_int | sqlite3_column()] family of * interfaces) then sqlite3_data_count(P) returns 0. * ^The sqlite3_data_count(P) routine also returns 0 if P is a NULL pointer. * ^The sqlite3_data_count(P) routine returns 0 if the previous call to * [sqlite3_step](P) returned [SQLITE_DONE]. ^The sqlite3_data_count(P) * will return non-zero if previous call to [sqlite3_step](P) returned * [SQLITE_ROW], except in the case of the [PRAGMA incremental_vacuum] * where it always returns zero since each step of that multi-step * pragma returns 0 columns of data. * * See also: [sqlite3_column_count()]

* Return the number of values available from the current row of the
* currently executing statement pStmt.

**Native result:** `int`.

**Call shape [`sqlite3_data_count`](../db.lm2#L29447):**

```lm2
db\sql\sqlite3\data_count(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94583) · [sqlite3.h:5363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5363) · [sqlite3.h:5382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5382) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_3b728c6261415403"></a>
## `sqlite3_database_file_object`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | — |

**LMX result type:** `@sqlite3_file`.

```c
SQLITE_API sqlite3_file * sqlite3_database_file_object ( const char * )
```

* CAPI3REF: Database File Corresponding To A Journal * * ^If X is the name of a rollback or WAL-mode journal file that is * passed into the xOpen method of [sqlite3_vfs], then * sqlite3_database_file_object(X) returns a pointer to the [sqlite3_file] * object that represents the main database file. * * This routine is intended for use in custom [VFS] implementations * only. It is not a general-purpose interface. * The argument sqlite3_file_object(X) must be a filename pointer that * has been passed into [sqlite3_vfs].xOpen method where the * flags parameter to xOpen contains one of the bits * [SQLITE_OPEN_MAIN_JOURNAL] or [SQLITE_OPEN_WAL]. Any other use * of this routine results in undefined and probably undesirable * behavior.

* Return the sqlite3_file for the main database given the name
* of the corresponding WAL or Journal name as passed into
* xOpen.

**Native result:** `sqlite3_file *`.

**Call shape [`sqlite3_database_file_object`](../db.lm2#L24716):**

```lm2
db\sql\sqlite3\database_file_object(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:64106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L64106) · [sqlite3.h:4144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4144) · [sqlite3.h:4161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4161)


<a id="method-capi_ff01cf500b14c235"></a>
## `sqlite3_db_cacheflush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_db_cacheflush ( sqlite3 * )
```

* CAPI3REF: Flush caches to disk mid-transaction * METHOD: sqlite3 * * ^If a write-transaction is open on [database connection] D when the * [sqlite3_db_cacheflush(D)] interface is invoked, any dirty * pages in the pager-cache that are not currently in use are written out * to disk. A dirty page may be in use if a database cursor created by an * active SQL statement is reading from it, or if it is page 1 of a database * file (page 1 is always "in use"). ^The [sqlite3_db_cacheflush(D)] * interface flushes caches for all schemas - "main", "temp", and * any [attached] databases. * * ^If this function needs to obtain extra database locks before dirty pages * can be flushed to disk, it does so. ^If those locks cannot be obtained * immediately and there is a busy-handler callback configured, it is invoked * in the usual manner. ^If the required lock still cannot be obtained, then * the database is skipped and an attempt made to flush any dirty pages * belonging to the next (if any) database. ^If any databases are skipped * because locks cannot be obtained, but no other error occurs, this * function returns SQLITE_BUSY. * * ^If any other error occurs while flushing dirty pages to disk (for * example an IO error or out-of-memory condition), then processing is * abandoned and an SQLite [error code] is returned to the caller immediately. * * ^Otherwise, if no error occurs, [sqlite3_db_cacheflush()] returns SQLITE_OK. * * ^This function does not set the database handle error code or message * returned by the [sqlite3_errcode()] and [sqlite3_errmsg()] functions.

* Flush any dirty pages in the pager-cache for any attached database
* to disk.

**Native result:** `int`.

**Call shape [`sqlite3_db_cacheflush`](../db.lm2#L28834):**

```lm2
db\sql\sqlite3\db_cacheflush(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189285) · [sqlite3.h:10857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10857) · [sqlite3.h:10888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10888) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_807cf0845ec7fe13"></a>
## `sqlite3_db_config`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `op` | `int` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_db_config ( sqlite3 * , int op , ... )
```

* CAPI3REF: Configure database connections * METHOD: sqlite3 * * The sqlite3_db_config() interface is used to make configuration * changes to a [database connection]. The interface is similar to * [sqlite3_config()] except that the changes apply to a single * [database connection] (specified in the first argument). * * The second argument to sqlite3_db_config(D,V,...) is the * [SQLITE_DBCONFIG_LOOKASIDE | configuration verb] - an integer code * that indicates what aspect of the [database connection] is being configured. * Subsequent arguments vary depending on the configuration verb. * * ^Calls to sqlite3_db_config() return SQLITE_OK if and only if * the call is considered successful.

**Native result:** `int`.

**Call form `sqlite3_db_config`:** variadic arguments require a finite typed specialization

Source: [sqlite3.h:1731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1731) · [sqlite3.h:1748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1748) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_8fbf4fc0ef0a09ef"></a>
## `sqlite3_db_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zDbName` | `const_char_ptr` | — |

**LMX result type:** `sqlite3_filename`.

```c
SQLITE_API sqlite3_filename sqlite3_db_filename ( sqlite3 * db , const char * zDbName )
```

* CAPI3REF: Return The Filename For A Database Connection * METHOD: sqlite3 * * ^The sqlite3_db_filename(D,N) interface returns a pointer to the filename * associated with database N of connection D. * ^If there is no attached database N on the database * connection D, or if database N is a temporary or in-memory database, then * this function will return either a NULL pointer or an empty string. * * ^The string value returned by this routine is owned and managed by * the database connection. ^The value will be valid until the database N * is [DETACH]-ed or until the database connection closes. * * ^The filename returned by this function is the output of the * xFullPathname method of the [VFS]. ^In other words, the filename * will be an absolute pathname, even if the filename used * to open the database originally was a URI or relative pathname. * * If the filename pointer returned by this routine is not NULL, then it * can be used as the filename input parameter to these routines: * <ul> * <li> [sqlite3_uri_parameter()] * <li> [sqlite3_uri_boolean()] * <li> [sqlite3_uri_int64()] * <li> [sqlite3_filename_database()] * <li> [sqlite3_filename_journal()] * <li> [sqlite3_filename_wal()] * </ul>

* Return the filename of the database associated with a database
* connection.

**Native result:** `sqlite3_filename`.

**Call shape [`sqlite3_db_filename`](../db.lm2#L25774):**

```lm2
db\sql\sqlite3\db_filename(input_db input_zDbName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193405) · [sqlite3.h:7055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7055) · [sqlite3.h:7085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7085) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_ee27609a8233fe47"></a>
## `sqlite3_db_handle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `@sqlite3`.

```c
SQLITE_API sqlite3 * sqlite3_db_handle ( sqlite3_stmt * )
```

* CAPI3REF: Find The Database Handle Of A Prepared Statement * METHOD: sqlite3_stmt * * ^The sqlite3_db_handle interface returns the [database connection] handle * to which a [prepared statement] belongs. ^The [database connection] * returned by sqlite3_db_handle is the same [database connection] * that was the first argument * to the [sqlite3_prepare_v2()] call (or its variants) that was used to * create the statement in the first place.

* Return the sqlite3* database handle to which the prepared statement given
* in the argument belongs.  This is the same database handle that was
* the first argument to the sqlite3_prepare() that was used to create
* the statement in the first place.

**Native result:** `sqlite3 *`.

**Call shape [`sqlite3_db_handle`](../db.lm2#L29391):**

```lm2
db\sql\sqlite3\db_handle(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95362) · [sqlite3.h:7020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7020) · [sqlite3.h:7031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7031) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_8467ada5f9df7b03"></a>
## `sqlite3_db_mutex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `@sqlite3_mutex`.

```c
SQLITE_API sqlite3_mutex * sqlite3_db_mutex ( sqlite3 * )
```

* CAPI3REF: Retrieve the mutex for a database connection * METHOD: sqlite3 * * ^This interface returns a pointer to the [sqlite3_mutex] object that * serializes access to the [database connection] given in the argument * when the [threading mode] is Serialized. * ^If the [threading mode] is Single-thread or Multi-thread then this * routine returns a NULL pointer.

* Return the mutex associated with a database connection.

**Native result:** `sqlite3_mutex *`.

**Call shape [`sqlite3_db_mutex`](../db.lm2#L28927):**

```lm2
db\sql\sqlite3\db_mutex(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189248) · [sqlite3.h:8656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8656) · [sqlite3.h:8666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8666) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_053651a828523ed2"></a>
## `sqlite3_db_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `N` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_db_name ( sqlite3 * db , int N )
```

* CAPI3REF: Return The Schema Name For A Database Connection * METHOD: sqlite3 * * ^The sqlite3_db_name(D,N) interface returns a pointer to the schema name * for the N-th database on database connection D, or a NULL pointer if N is * out of range. An N value of 0 means the main database file. An N of 1 is * the "temp" schema. Larger values of N correspond to various ATTACH-ed * databases. * * Space to hold the string that is returned by sqlite3_db_name() is managed * by SQLite itself. The string might be deallocated by any operation that * changes the schema, including [ATTACH] or [DETACH] or calls to * [sqlite3_serialize()] or [sqlite3_deserialize()], even operations that * occur on a different thread. Applications that need to * remember the string long-term should make their own copy. Applications that * are accessing the same database connection simultaneously on multiple * threads should mutex-protect calls to this API and should make their own * private copy of the result prior to releasing the mutex.

* Return the name of the N-th database schema.  Return NULL if N is out
* of range.

**Native result:** `const char *`.

**Call shape [`sqlite3_db_name`](../db.lm2#L26910):**

```lm2
db\sql\sqlite3\db_name(input_db input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193385) · [sqlite3.h:7033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7033) · [sqlite3.h:7053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7053) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_cd46868aab6f2840"></a>
## `sqlite3_db_readonly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zDbName` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_db_readonly ( sqlite3 * db , const char * zDbName )
```

* CAPI3REF: Determine if a database is read-only * METHOD: sqlite3 * * ^The sqlite3_db_readonly(D,N) interface returns 1 if the database N * of connection D is read-only, 0 if it is read/write, or -1 if N is not * the name of a database on connection D.

* Return 1 if database is read-only or 0 if read/write.  Return -1 if
* no such database exists.

**Native result:** `int`.

**Call shape [`sqlite3_db_readonly`](../db.lm2#L25758):**

```lm2
db\sql\sqlite3\db_readonly(input_db input_zDbName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193421) · [sqlite3.h:7087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7087) · [sqlite3.h:7095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7095) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_b467eea7e8963018"></a>
## `sqlite3_db_release_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_db_release_memory ( sqlite3 * )
```

* CAPI3REF: Free Memory Used By A Database Connection * METHOD: sqlite3 * * ^The sqlite3_db_release_memory(D) interface attempts to free as much heap * memory as possible from database connection D. Unlike the * [sqlite3_release_memory()] interface, this interface is in effect even * when the [SQLITE_ENABLE_MEMORY_MANAGEMENT] compile-time option is * omitted. * * See also: [sqlite3_release_memory()]

* Free up as much memory as we can from the given database
* connection.

**Native result:** `int`.

**Call shape [`sqlite3_db_release_memory`](../db.lm2#L28844):**

```lm2
db\sql\sqlite3\db_release_memory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189261) · [sqlite3.h:7405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7405) · [sqlite3.h:7417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7417) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_3a057499e65c4bea"></a>
## `sqlite3_db_status`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | The database connection whose status is desired |
| `op` | `int` | Status verb |
| `pCur` | `@int` | Write current value here |
| `pHiwtr` | `@int` | Write high-water mark here |
| `resetFlg` | `int` | Reset high-water mark if true |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_db_status ( sqlite3 * , int op , int * pCur , int * pHiwtr , int resetFlg )
```

* CAPI3REF: Database Connection Status * METHOD: sqlite3 * * ^This interface is used to retrieve runtime status information * about a single [database connection]. ^The first argument is the * database connection object to be interrogated. ^The second argument * is an integer constant, taken from the set of * [SQLITE_DBSTATUS options], that * determines the parameter to interrogate. The set of * [SQLITE_DBSTATUS options] is likely * to grow in future releases of SQLite. * * ^The current value of the requested parameter is written into *pCur * and the highest instantaneous value is written into *pHiwtr. ^If * the resetFlg is true, then the highest instantaneous value is * reset back down to the current value. * * ^The sqlite3_db_status() routine returns SQLITE_OK on success and a * non-zero [error code] on failure. * * ^The sqlite3_db_status64(D,O,C,H,R) routine works exactly the same * way as sqlite3_db_status(D,O,C,H,R) routine except that the C and H * parameters are pointer to 64-bit integers (type: sqlite3_int64) instead * of pointers to 32-bit integers, which allows larger status values * to be returned. If a status value exceeds 2,147,483,647 then * sqlite3_db_status() will truncate the value whereas sqlite3_db_status64() * will return the full value. * * See also: [sqlite3_status()] and [sqlite3_stmt_status()].

**Native result:** `int`.

**Call shape [`sqlite3_db_status`](../db.lm2#L27093):**

```lm2
db\sql\sqlite3\db_status(input_arg1 input_op input_pCur input_pHiwtr input_resetFlg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:9120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9120) · [sqlite3.h:9151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9151) · [sqlite3.c:25735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25735) · [sqlite3.c:25736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25736) · [sqlite3.c:25737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25737) · [sqlite3.c:25738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25738) · [sqlite3.c:25739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25739)


<a id="method-capi_0c0ccfdab8d73ac1"></a>
## `sqlite3_db_status64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | The database connection whose status is desired |
| `arg2` | `int` | Status verb |
| `arg3` | `@sqlite3_int64` | Write current value here |
| `arg4` | `@sqlite3_int64` | Write high-water mark here |
| `arg5` | `int` | Reset high-water mark if true |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_db_status64 ( sqlite3 * , int , sqlite3_int64 * , sqlite3_int64 * , int )
```

**Native result:** `int`.

**Call shape [`sqlite3_db_status64`](../db.lm2#L27140):**

```lm2
db\sql\sqlite3\db_status64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:9152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9152) · [sqlite3.c:25512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25512) · [sqlite3.c:25513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25513) · [sqlite3.c:25514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25514) · [sqlite3.c:25515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25515) · [sqlite3.c:25516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25516)


<a id="method-capi_9bec26b758685e98"></a>
## `sqlite3_declare_vtab`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zSQL` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_declare_vtab ( sqlite3 * , const char * zSQL )
```

* CAPI3REF: Declare The Schema Of A Virtual Table * * ^The [xCreate] and [xConnect] methods of a * [virtual table module] call this interface * to declare the format (the names and datatypes of the columns) of * the virtual tables they implement.

* This function is used to set the schema of a virtual table.  It is only
* valid to call this function from within the xCreate() or xConnect() of a
* virtual table module.

**Native result:** `int`.

**Call shape [`sqlite3_declare_vtab`](../db.lm2#L25727):**

```lm2
db\sql\sqlite3\declare_vtab(input_arg1 input_zSQL)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:163414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L163414) · [sqlite3.h:8094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8094) · [sqlite3.h:8102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8102) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_255be25652faa9ad"></a>
## `sqlite3_deserialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | The database connection |
| `zSchema` | `const_char_ptr` | Which DB to reopen with the deserialization |
| `pData` | `@uchar` | The serialized database content |
| `szDb` | `sqlite3_int64` | Number of bytes in the deserialization |
| `szBuf` | `sqlite3_int64` | Total size of buffer pData[] |
| `mFlags` | `uint` | Zero or more SQLITE_DESERIALIZE_* flags |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_deserialize ( sqlite3 * db , const char * zSchema , unsigned char * pData , sqlite3_int64 szDb , sqlite3_int64 szBuf , unsigned mFlags )
```

* CAPI3REF: Deserialize a database * * The sqlite3_deserialize(D,S,P,N,M,F) interface causes the * [database connection] D to disconnect from database S and then * reopen S as an in-memory database based on the serialization * contained in P. If S is a NULL pointer, the main database is * used. The serialized database P is N bytes in size. M is the size * of the buffer P, which might be larger than N. If M is larger than * N, and the SQLITE_DESERIALIZE_READONLY bit is not set in F, then * SQLite is permitted to add content to the in-memory database, in * page-sized chunks, as long as the total size does not exceed M bytes. * * The parameter M must be greater than or equal to N. Ideally, M * should have a value which is N+(512×K)+20 where K determines how * must extra space is available to hold new content as the database * grows. K can be 0 if the database is read-only. * * If the database content in P is malformed in a malicious way then * it is possible that SQLite might try to read a few more than N bytes * from P. If the veracity of the database content P is uncertain, * then applications are advised to allocate about 20 extra bytes on * the end of the P buffer to avoid a memory error. * * If the SQLITE_DESERIALIZE_FREEONCLOSE bit is set in F, then SQLite will * invoke sqlite3_free() on the serialization buffer when the database * connection closes. If the SQLITE_DESERIALIZE_RESIZEABLE bit is set, then * SQLite will try to increase the buffer size using sqlite3_realloc64() * if writes on the database cause it to grow larger than M bytes. * * Applications must not modify the buffer P or invalidate it before * the database connection D is closed. * * The sqlite3_deserialize() interface will fail with SQLITE_BUSY if the * database is currently in a read transaction or is involved in a backup * operation. * * It is not possible to deserialize into the TEMP database. If the * S argument to sqlite3_deserialize(D,S,P,N,M,F) is "temp" then the * function returns SQLITE_ERROR. * * The deserialized database should not be in [WAL mode]. If the database * is in WAL mode, then any attempt to use the database file will result * in an [SQLITE_CANTOPEN] error. The application can set the * [file format version numbers] (bytes 18 and 19) of the input database P * to 0x01 prior to invoking sqlite3_deserialize(D,S,P,N,M,F) to force the * database file into rollback mode and work around this limitation. * * If sqlite3_deserialize(D,S,P,N,M,F) fails for any reason and if the * SQLITE_DESERIALIZE_FREEONCLOSE bit is set in argument F, then * [sqlite3_free()] is invoked on argument P prior to returning. * * This interface is omitted if SQLite is compiled with the * [SQLITE_OMIT_DESERIALIZE] option.

**Native result:** `int`.

**Call shape [`sqlite3_deserialize`](../db.lm2#L26332):**

```lm2
db\sql\sqlite3\deserialize(input_db input_zSchema input_pData input_szDb input_szBuf input_mFlags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11285) · [sqlite3.h:11340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11340) · [sqlite3.c:11662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11662) · [sqlite3.c:11667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11667) · [sqlite3.c:11664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11664) · [sqlite3.c:11666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11666) · [sqlite3.c:11665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11665) · [sqlite3.c:11663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11663)


<a id="method-capi_72642a09848bf6db"></a>
## `sqlite3_drop_modules`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Remove modules from this connection |
| `azKeep` | `const_char_ptr_ptr` | Except, do not remove the ones named here |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_drop_modules ( sqlite3 * db , const char * * azKeep )
```

* CAPI3REF: Remove Unnecessary Virtual Table Implementations * METHOD: sqlite3 * * ^The sqlite3_drop_modules(D,L) interface removes all virtual * table modules from database connection D except those named on list L. * The L parameter must be either NULL or a pointer to an array of pointers * to strings where the array is terminated by a single NULL pointer. * ^If the L parameter is NULL, then all virtual table modules are removed. * * See also: [sqlite3_create_module()]

* External API to drop all virtual-table modules, except those named
* on the azNames list.

**Native result:** `int`.

**Call shape [`sqlite3_drop_modules`](../db.lm2#L26137):**

```lm2
db\sql\sqlite3\drop_modules(input_db input_azKeep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:162740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L162740) · [sqlite3.h:8030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8030) · [sqlite3.h:8042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8042) · [sqlite3.c:8365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8365) · [sqlite3.c:8364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8364)


<a id="method-capi_765210a3574f3ad4"></a>
## `sqlite3_enable_load_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `onoff` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_enable_load_extension ( sqlite3 * db , int onoff )
```

* CAPI3REF: Enable Or Disable Extension Loading * METHOD: sqlite3 * * ^So as not to open security holes in older applications that are * unprepared to deal with [extension loading], and as a means of disabling * [extension loading] while evaluating user-entered SQL, the following API * is provided to turn the [sqlite3_load_extension()] mechanism on and off. * * ^Extension loading is off by default. * ^Call the sqlite3_enable_load_extension() routine with onoff==1 * to turn extension loading on and call it with onoff==0 to turn * it back off again. * * ^This interface enables or disables both the C-API * [sqlite3_load_extension()] and the SQL function [load_extension()]. * ^(Use [sqlite3_db_config](db,[SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION],..) * to enable or disable only the C-API.)^ * * Security warning: It is recommended that extension loading * be enabled using the [SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION] method * rather than this interface, so the [load_extension()] SQL function * remains disabled. This will prevent SQL injections from giving attackers * access to extension loading capabilities.

* Enable or disable extension loading.  Extension loading is disabled by
* default so as not to open security holes in older applications.

**Native result:** `int`.

**Call shape [`sqlite3_enable_load_extension`](../db.lm2#L26941):**

```lm2
db\sql\sqlite3\enable_load_extension(input_db input_onoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:144459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144459) · [sqlite3.h:7630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7630) · [sqlite3.h:7655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7655) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a5f8e0423f9f73ca"></a>
## `sqlite3_enable_shared_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_enable_shared_cache ( int )
```

* CAPI3REF: Enable Or Disable Shared Pager Cache * * ^(This routine enables or disables the sharing of the database cache * and schema data structures between [database connection | connections] * to the same database. Sharing is enabled if the argument is true * and disabled if the argument is false.)^ * * This interface is omitted if SQLite is compiled with * [-DSQLITE_OMIT_SHARED_CACHE]. The [-DSQLITE_OMIT_SHARED_CACHE] * compile-time option is recommended because the * [use of shared cache mode is discouraged]. * * ^Cache sharing is enabled and disabled for an entire process. * This is a change as of SQLite [version 3.5.0] ([dateof:3.5.0]). * In prior versions of SQLite, * sharing was enabled or disabled for each thread separately. * * ^(The cache sharing mode set by this interface effects all subsequent * calls to [sqlite3_open()], [sqlite3_open_v2()], and [sqlite3_open16()]. * Existing database connections continue to use the sharing mode * that was in effect at the time they were opened.)^ * * ^(This routine returns [SQLITE_OK] if shared cache was enabled or disabled * successfully. An [error code] is returned otherwise.)^ * * ^Shared cache is disabled by default. It is recommended that it stay * that way. In other words, do not use this routine. This interface * continues to be provided for historical compatibility, but its use is * discouraged. Any use of shared cache is discouraged. If shared cache * must be used, it is recommended that shared cache only be enabled for * individual database connections using the [sqlite3_open_v2()] interface * with the [SQLITE_OPEN_SHAREDCACHE] flag. * * Note: This method is disabled on MacOS X 10.7 and iOS version 5.0 * and will always return SQLITE_MISUSE. On those systems, * shared cache mode should be enabled per-database connection via * [sqlite3_open_v2()] with [SQLITE_OPEN_SHAREDCACHE]. * * This interface is threadsafe on processors where writing a * 32-bit integer is atomic. * * See Also: [SQLite Shared-Cache Mode]

* Enable or disable the shared pager and schema features.
*
* This routine has no effect on existing database connections.
* The shared cache setting effects only future calls to
* sqlite3_open(), sqlite3_open16(), or sqlite3_open_v2().

**Native result:** `int`.

**Call shape [`sqlite3_enable_shared_cache`](../db.lm2#L24856):**

```lm2
db\sql\sqlite3\enable_shared_cache(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:72819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L72819) · [sqlite3.h:7343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7343) · [sqlite3.h:7387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7387)


<a id="method-capi_3a41c2c7a2bb8ef4"></a>
## `sqlite3_errcode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_errcode ( sqlite3 * db )
```

* CAPI3REF: Error Codes And Messages * METHOD: sqlite3 * * ^If the most recent sqlite3_* API call associated with * [database connection] D failed, then the sqlite3_errcode(D) interface * returns the numeric [result code] or [extended result code] for that * API call. * ^The sqlite3_extended_errcode() * interface is the same except that it always returns the * [extended result code] even when extended result codes are * disabled. * * The values returned by sqlite3_errcode() and/or * sqlite3_extended_errcode() might change with each API call. * Except, there are some interfaces that are guaranteed to never * change the value of the error code. The error-code preserving * interfaces include the following: * * <ul> * <li> sqlite3_errcode() * <li> sqlite3_extended_errcode() * <li> sqlite3_errmsg() * <li> sqlite3_errmsg16() * <li> sqlite3_error_offset() * <li> sqlite3_db_handle() * </ul> * * ^The sqlite3_errmsg() and sqlite3_errmsg16() return English-language * text that describes the error, as either UTF-8 or UTF-16 respectively, * or NULL if no error message is available. * (See how SQLite handles [invalid UTF] for exceptions to this rule.) * ^(Memory to hold the error message string is managed internally. * The application does not need to worry about freeing the result. * However, the error string might be overwritten or deallocated by * subsequent calls to other SQLite interface functions.)^ * * ^The sqlite3_errstr(E) interface returns the English-language text * that describes the [result code] E, as UTF-8, or NULL if E is not a * result code for which a text error message is available. * ^(Memory to hold the error message string is managed internally * and must not be freed by the application)^. * * ^If the most recent error references a specific token in the input * SQL, the sqlite3_error_offset() interface returns the byte offset * of the start of that token. ^The byte offset returned by * sqlite3_error_offset() assumes that the input SQL is UTF-8. * ^If the most recent error does not reference a specific token in the input * SQL, then the sqlite3_error_offset() function returns -1. * * When the serialized [threading mode] is in use, it might be the * case that a second error occurs on a separate thread in between * the time of the first error and the call to these interfaces. * When that happens, the second error will be reported since these * interfaces always report the most recent result. To avoid * this, each thread can obtain exclusive use of the [database connection] D * by invoking [sqlite3_mutex_enter]([sqlite3_db_mutex](D)) before beginning * to use D and invoking [sqlite3_mutex_leave]([sqlite3_db_mutex](D)) after * all calls to the interfaces listed here are completed. * * If an interface fails with SQLITE_MISUSE, that means the interface * was invoked incorrectly by the application. In that case, the * error code and message may or may not be set.

* Return the most recent error code generated by an SQLite routine. If NULL is
* passed to this function, we assume a malloc() failed during sqlite3_open().

**Native result:** `int`.

**Call shape [`sqlite3_errcode`](../db.lm2#L28995):**

```lm2
db\sql\sqlite3\errcode(input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:191201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191201) · [sqlite3.h:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4217) · [sqlite3.h:4281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4281) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_47f0e635e097b535"></a>
## `sqlite3_errmsg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_errmsg ( sqlite3 * )
```

* Return UTF-8 encoded English language explanation of the most recent * error.

**Native result:** `const char *`.

**Call shape [`sqlite3_errmsg`](../db.lm2#L28783):**

```lm2
db\sql\sqlite3\errmsg(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:191093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191093) · [sqlite3.h:4283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4283) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_d3234185f038b2b5"></a>
## `sqlite3_errmsg16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_errmsg16 ( sqlite3 * )
```

* Return UTF-16 encoded English language explanation of the most recent * error.

**Native result:** `const void *`.

**Call shape [`sqlite3_errmsg16`](../db.lm2#L28794):**

```lm2
db\sql\sqlite3\errmsg16(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:191159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191159) · [sqlite3.h:4284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4284) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f81c9edd8e5ea845"></a>
## `sqlite3_error_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_error_offset ( sqlite3 * db )
```

* Return the byte offset of the most recent error

**Native result:** `int`.

**Call shape [`sqlite3_error_offset`](../db.lm2#L29002):**

```lm2
db\sql\sqlite3\error_offset(input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:191143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191143) · [sqlite3.h:4286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4286) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_bc0dd4055d49cc95"></a>
## `sqlite3_errstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_errstr ( int )
```

* Return a string that describes the kind of error specified in the * argument. For now, this simply calls the internal sqlite3ErrStr() * function.

**Native result:** `const char *`.

**Call shape [`sqlite3_errstr`](../db.lm2#L24885):**

```lm2
db\sql\sqlite3\errstr(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:191245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191245) · [sqlite3.h:4285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4285)


<a id="method-capi_d4598a6a337d4a98"></a>
## `sqlite3_exec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | An open database |
| `sql` | `const_char_ptr` | SQL to be evaluated |
| `callback` | `sqlite3_exec_callback_callback` | Callback function |
| `arg4` | `@` | 1st argument to callback |
| `errmsg` | `@@char` | Error msg written here |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_exec ( sqlite3 * , const char * sql , int ( * callback ) ( void * , int , char * * , char * * ) , void * , char * * errmsg )
```

* CAPI3REF: One-Step Query Execution Interface * METHOD: sqlite3 * * The sqlite3_exec() interface is a convenience wrapper around * [sqlite3_prepare_v2()], [sqlite3_step()], and [sqlite3_finalize()], * that allows an application to run multiple statements of SQL * without having to use a lot of C code. * * ^The sqlite3_exec() interface runs zero or more UTF-8 encoded, * semicolon-separated SQL statements passed into its 2nd argument, * in the context of the [database connection] passed in as its 1st * argument. ^If the callback function of the 3rd argument to * sqlite3_exec() is not NULL, then it is invoked for each result row * coming out of the evaluated SQL statements. ^The 4th argument to * sqlite3_exec() is relayed through to the 1st argument of each * callback invocation. ^If the callback pointer to sqlite3_exec() * is NULL, then no callback is ever invoked and result rows are * ignored. * * ^If an error occurs while evaluating the SQL statements passed into * sqlite3_exec(), then execution of the current statement stops and * subsequent statements are skipped. ^If the 5th parameter to sqlite3_exec() * is not NULL then any error message is written into memory obtained * from [sqlite3_malloc()] and passed back through the 5th parameter. * To avoid memory leaks, the application should invoke [sqlite3_free()] * on error message strings returned through the 5th parameter of * sqlite3_exec() after the error message string is no longer needed. * ^If the 5th parameter to sqlite3_exec() is not NULL and no errors * occur, then sqlite3_exec() sets the pointer in its 5th parameter to * NULL before returning. * * ^If an sqlite3_exec() callback returns non-zero, the sqlite3_exec() * routine returns SQLITE_ABORT without invoking the callback again and * without running any subsequent SQL statements. * * ^The 2nd argument to the sqlite3_exec() callback function is the * number of columns in the result. ^The 3rd argument to the sqlite3_exec() * callback is an array of pointers to strings obtained as if from * [sqlite3_column_text()], one for each column. ^If an element of a * result row is NULL then the corresponding string pointer for the * sqlite3_exec() callback is a NULL pointer. ^The 4th argument to the * sqlite3_exec() callback is an array of pointers to strings where each * entry represents the name of a corresponding result column as obtained * from [sqlite3_column_name()]. * * ^If the 2nd parameter to sqlite3_exec() is a NULL pointer, a pointer * to an empty string, or a pointer that contains only whitespace and/or * SQL comments, then no SQL statements are evaluated and the database * is not changed. * * Restrictions: * * <ul> * <li> The application must ensure that the 1st parameter to sqlite3_exec() * is a valid and open [database connection]. * <li> The application must not close the [database connection] specified by * the 1st parameter to sqlite3_exec() while sqlite3_exec() is running. * <li> The application must not modify the SQL statement text passed into * the 2nd parameter of sqlite3_exec() while sqlite3_exec() is running. * <li> The application must not dereference the arrays or string pointers * passed as the 3rd and 4th callback parameters after it returns. * </ul>

**Native result:** `int`.

**Call shape [`sqlite3_exec`](../db.lm2#L26354):**

```lm2
db\sql\sqlite3\exec(input_arg1 input_sql input_callback input_arg4 input_errmsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L366) · [sqlite3.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L430) · [sqlite3.c:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L752) · [sqlite3.c:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L755) · [sqlite3.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L754) · [sqlite3.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L756) · [sqlite3.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L753)


<a id="method-capi_feeaf216fc5af292"></a>
## `sqlite3_expanded_sql`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `@char`.

```c
SQLITE_API char * sqlite3_expanded_sql ( sqlite3_stmt * pStmt )
```

* Return the SQL associated with a prepared statement with * bound parameters expanded. Space to hold the returned string is * obtained from sqlite3_malloc(). The caller is responsible for * freeing the returned string by passing it to sqlite3_free(). * * The SQLITE_TRACE_SIZE_LIMIT puts an upper bound on the size of * expanded bound parameters.

**Native result:** `char *`.

**Call shape [`sqlite3_expanded_sql`](../db.lm2#L29501):**

```lm2
db\sql\sqlite3\expanded_sql(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95496) · [sqlite3.h:4731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4731) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_9ef8928b7940590f"></a>
## `sqlite3_expired`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_expired ( sqlite3_stmt * )
```

* Return TRUE (non-zero) of the statement supplied as an argument needs * to be recompiled. A statement needs to be recompiled whenever the * execution environment changes in a way that would alter the program * that sqlite3_prepare() generates. For example, if new functions or * collating sequences are registered or if an authorizer function is * added or changed.

**Native result:** `int`.

**Call shape [`sqlite3_expired`](../db.lm2#L29357):**

```lm2
db\sql\sqlite3\expired(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93265) · [sqlite3.h:6053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6053) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_185486f46934c531"></a>
## `sqlite3_extended_errcode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_extended_errcode ( sqlite3 * db )
```

**Native result:** `int`.

**Call shape [`sqlite3_extended_errcode`](../db.lm2#L29008):**

```lm2
db\sql\sqlite3\extended_errcode(input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4282) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_42322fc334fe8ea4"></a>
## `sqlite3_extended_result_codes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `onoff` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_extended_result_codes ( sqlite3 * , int onoff )
```

* CAPI3REF: Enable Or Disable Extended Result Codes * METHOD: sqlite3 * * ^The sqlite3_extended_result_codes() routine enables or disables the * [extended result codes] feature of SQLite. ^The extended result * codes are disabled by default for historical compatibility.

* Enable or disable the extended result codes.

**Native result:** `int`.

**Call shape [`sqlite3_extended_result_codes`](../db.lm2#L26894):**

```lm2
db\sql\sqlite3\extended_result_codes(input_arg1 input_onoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192559) · [sqlite3.h:2725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2725) · [sqlite3.h:2733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2733) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_7a475eb64559b47d"></a>
## `sqlite3_file_control`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zDbName` | `const_char_ptr` | — |
| `op` | `int` | — |
| `arg4` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_file_control ( sqlite3 * , const char * zDbName , int op , void * )
```

* CAPI3REF: Low-Level Control Of Database Files * METHOD: sqlite3 * KEYWORDS: {file control} * * ^The [sqlite3_file_control()] interface makes a direct call to the * xFileControl method for the [sqlite3_io_methods] object associated * with a particular database identified by the second argument. ^The * name of the database is "main" for the main database or "temp" for the * TEMP database, or the name that appears after the AS keyword for * databases that are added using the [ATTACH] SQL command. * ^A NULL pointer can be used in place of "main" to refer to the * main database file. * ^The third and fourth parameters to this routine * are passed directly through to the second and third parameters of * the xFileControl method. ^The return value of the xFileControl * method becomes the return value of this routine. * * A few opcodes for [sqlite3_file_control()] are handled directly * by the SQLite core and never invoke the * sqlite3_io_methods.xFileControl method. * ^The [SQLITE_FCNTL_FILE_POINTER] value for the op parameter causes * a pointer to the underlying [sqlite3_file] object to be written into * the space pointed to by the 4th parameter. The * [SQLITE_FCNTL_JOURNAL_POINTER] works similarly except that it returns * the [sqlite3_file] object associated with the journal file instead of * the main database. The [SQLITE_FCNTL_VFS_POINTER] opcode returns * a pointer to the underlying [sqlite3_vfs] object for the file. * The [SQLITE_FCNTL_DATA_VERSION] returns the data version counter * from the pager. * * ^If the second parameter (zDbName) does not match the name of any * open database file, then SQLITE_ERROR is returned. ^This error * code is not remembered and will not be recalled by [sqlite3_errcode()] * or [sqlite3_errmsg()]. The underlying xFileControl method might * also return SQLITE_ERROR. There is no way to distinguish between * an incorrect zDbName and an SQLITE_ERROR return from the underlying * xFileControl method. * * See also: [file control opcodes]

* Invoke the xFileControl method on a particular database.

**Native result:** `int`.

**Call shape [`sqlite3_file_control`](../db.lm2#L26003):**

```lm2
db\sql\sqlite3\file_control(input_arg1 input_zDbName input_op input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192572) · [sqlite3.h:8668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8668) · [sqlite3.h:8709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8709) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_3105247726da05c6"></a>
## `sqlite3_filename_database`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_filename_database ( sqlite3_filename )
```

* CAPI3REF: Translate filenames * * These routines are available to [VFS|custom VFS implementations] for * translating filenames between the main database file, the journal file, * and the WAL file. * * If F is the name of an sqlite database file, journal file, or WAL file * passed by the SQLite core into the VFS, then sqlite3_filename_database(F) * returns the name of the corresponding database file. * * If F is the name of an sqlite database file, journal file, or WAL file * passed by the SQLite core into the VFS, or if F is a database filename * obtained from [sqlite3_db_filename()], then sqlite3_filename_journal(F) * returns the name of the corresponding rollback journal file. * * If F is the name of an sqlite database file, journal file, or WAL file * that was passed by the SQLite core into the VFS, or if F is a database * filename obtained from [sqlite3_db_filename()], then * sqlite3_filename_wal(F) returns the name of the corresponding * WAL file. * * In all of the above, if F is not the name of a database, journal or WAL * filename passed into the VFS from the SQLite core and F is not the * return value from [sqlite3_db_filename()], then the result is * undefined and is likely a memory access violation.

**Native result:** `const char *`.

**Call shape [`sqlite3_filename_database`](../db.lm2#L30205):**

```lm2
db\sql\sqlite3\filename_database(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4113) · [sqlite3.h:4140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4140)


<a id="method-capi_7a44ff40296cf362"></a>
## `sqlite3_filename_journal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_filename_journal ( sqlite3_filename )
```

**Native result:** `const char *`.

**Call shape [`sqlite3_filename_journal`](../db.lm2#L30210):**

```lm2
db\sql\sqlite3\filename_journal(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4141)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_81d7b9ac367ec0c9"></a>
## `sqlite3_filename_wal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_filename_wal ( sqlite3_filename )
```

**Native result:** `const char *`.

**Call shape [`sqlite3_filename_wal`](../db.lm2#L30215):**

```lm2
db\sql\sqlite3\filename_wal(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8067b64f25a36e2b"></a>
## `sqlite3_finalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_finalize ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Destroy A Prepared Statement Object * DESTRUCTOR: sqlite3_stmt * * ^The sqlite3_finalize() function is called to delete a [prepared statement]. * ^If the most recent evaluation of the statement encountered no errors * or if the statement has never been evaluated, then sqlite3_finalize() returns * SQLITE_OK. ^If the most recent evaluation of statement S failed, then * sqlite3_finalize(S) returns the appropriate [error code] or * [extended error code]. * * ^The sqlite3_finalize(S) routine can be called at any point during * the life cycle of [prepared statement] S: * before statement S is ever evaluated, after * one or more calls to [sqlite3_reset()], or after any call * to [sqlite3_step()] regardless of whether or not the statement has * completed execution. * * ^Invoking sqlite3_finalize() on a NULL pointer is a harmless no-op. * * The application must finalize every [prepared statement] in order to avoid * resource leaks. It is a grievous error for the application to try to use * a prepared statement after it has been finalized. Any use of a prepared * statement after it has been finalized can result in undefined and * undesirable behavior such as segfaults and heap corruption.

* The following routine destroys a virtual machine that is created by
* the sqlite3_compile() routine. The integer returned is an SQLITE_
* success/failure code that describes the result of executing the virtual
* machine.
*
* This routine sets the error code and string returned by
* sqlite3_errcode(), sqlite3_errmsg() and sqlite3_errmsg16().

**Native result:** `int`.

**Call shape [`sqlite3_finalize`](../db.lm2#L29457):**

```lm2
db\sql\sqlite3\finalize(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93340) · [sqlite3.h:5640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5640) · [sqlite3.h:5666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5666) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_5fa4c9e1cc5ba41b"></a>
## `sqlite3_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |

```c
SQLITE_API void sqlite3_free ( void * )
```

* Free memory previously obtained from sqlite3Malloc().

**Native result:** `void`.

**Call shape [`sqlite3_free`](../db.lm2#L28720):**

```lm2
db\sql\sqlite3\free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:32214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32214) · [sqlite3.h:3338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3338)


<a id="method-capi_1ec15449ce437cb1"></a>
## `sqlite3_free_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |

```c
SQLITE_API void sqlite3_free_filename ( sqlite3_filename )
```

**Native result:** `void`.

**Call shape [`sqlite3_free_filename`](../db.lm2#L30223):**

```lm2
db\sql\sqlite3\free_filename(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4215)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0008331f4a3a97e8"></a>
## `sqlite3_free_table`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@@char` | Result returned from sqlite3_get_table() |

```c
SQLITE_API void sqlite3_free_table ( char * * result )
```

**Native result:** `void`.

**Call shape [`sqlite3_free_table`](../db.lm2#L28744):**

```lm2
db\sql\sqlite3\free_table(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:3212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3212) · [sqlite3.c:158863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L158863)


<a id="method-capi_1c39635259c472c1"></a>
## `sqlite3_get_autocommit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_get_autocommit ( sqlite3 * )
```

* CAPI3REF: Test For Auto-Commit Mode * KEYWORDS: {autocommit mode} * METHOD: sqlite3 * * ^The sqlite3_get_autocommit() interface returns non-zero or * zero if the given database connection is or is not in autocommit mode, * respectively. ^Autocommit mode is on by default. * ^Autocommit mode is disabled by a [BEGIN] statement. * ^Autocommit mode is re-enabled by a [COMMIT] or [ROLLBACK]. * * If certain kinds of errors occur on a statement within a multi-statement * transaction (errors including [SQLITE_FULL], [SQLITE_IOERR], * [SQLITE_NOMEM], [SQLITE_BUSY], and [SQLITE_INTERRUPT]) then the * transaction might be rolled back automatically. The only way to * find out whether SQLite automatically rolled back the transaction after * an error is to use this function. * * If another thread changes the autocommit status of the database * connection while this routine is running, then the return value * is undefined.

* Test to see whether or not the database connection is in autocommit
* mode.  Return TRUE if it is and FALSE if not.  Autocommit mode is on
* by default.  Autocommit is disabled by a BEGIN statement and reenabled
* by the next COMMIT or ROLLBACK.

**Native result:** `int`.

**Call shape [`sqlite3_get_autocommit`](../db.lm2#L28854):**

```lm2
db\sql\sqlite3\get_autocommit(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192348) · [sqlite3.h:6996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6996) · [sqlite3.h:7018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7018) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_c787e9bf28572eb1"></a>
## `sqlite3_get_auxdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `N` | `int` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_get_auxdata ( sqlite3_context * , int N )
```

* CAPI3REF: Function Auxiliary Data * METHOD: sqlite3_context * * These functions may be used by (non-aggregate) SQL functions to * associate auxiliary data with argument values. If the same argument * value is passed to multiple invocations of the same SQL function during * query execution, under some circumstances the associated auxiliary data * might be preserved. An example of where this might be useful is in a * regular-expression matching function. The compiled version of the regular * expression can be stored as auxiliary data associated with the pattern * string. Then as long as the pattern string remains the same, * the compiled regular expression can be reused on multiple * invocations of the same function. * * ^The sqlite3_get_auxdata(C,N) interface returns a pointer to the auxiliary * data associated by the sqlite3_set_auxdata(C,N,P,X) function with the * Nth argument value to the application-defined function. ^N is zero * for the left-most function argument. ^If there is no auxiliary data * associated with the function argument, the sqlite3_get_auxdata(C,N) * interface returns a NULL pointer. * * ^The sqlite3_set_auxdata(C,N,P,X) interface saves P as auxiliary data for the * N-th argument of the application-defined function. ^Subsequent * calls to sqlite3_get_auxdata(C,N) return P from the most recent * sqlite3_set_auxdata(C,N,P,X) call if the auxiliary data is still valid or * NULL if the auxiliary data has been discarded. * ^After each call to sqlite3_set_auxdata(C,N,P,X) where X is not NULL, * SQLite will invoke the destructor function X with parameter P exactly * once, when the auxiliary data is discarded. * SQLite is free to discard the auxiliary data at any time, including: <ul> * <li> ^(when the corresponding function parameter changes)^, or * <li> ^(when [sqlite3_reset()] or [sqlite3_finalize()] is called for the * SQL statement)^, or * <li> ^(when sqlite3_set_auxdata() is invoked again on the same * parameter)^, or * <li> ^(during the original sqlite3_set_auxdata() call when a memory * allocation error occurs.)^ * <li> ^(during the original sqlite3_set_auxdata() call if the function * is evaluated during query planning instead of during query execution, * as sometimes happens with [SQLITE_ENABLE_STAT4].)^ </ul> * * Note the last two bullets in particular. The destructor X in * sqlite3_set_auxdata(C,N,P,X) might be called immediately, before the * sqlite3_set_auxdata() interface even returns. Hence sqlite3_set_auxdata() * should be called near the end of the function implementation and the * function implementation should not make any use of P after * sqlite3_set_auxdata() has been called. Furthermore, a call to * sqlite3_get_auxdata() that occurs immediately after a corresponding call * to sqlite3_set_auxdata() might still return NULL if an out-of-memory * condition occurred during the sqlite3_set_auxdata() call or if the * function is being evaluated during query planning rather than during * query execution. * * ^(In practice, auxiliary data is preserved between function calls for * function parameters that are compile-time constants, including literal * values and [parameters] and expressions composed from the same.)^ * * The value of the N parameter to these interfaces should be non-negative. * Future enhancements may make use of negative N values to define new * kinds of function caching behavior. * * These routines must be called from the same thread in which * the SQL function is running. * * See also: [sqlite3_get_clientdata()] and [sqlite3_set_clientdata()].

* Return the auxiliary data pointer, if any, for the iArg'th argument to
* the user-function defined by pCtx.
*
* The left-most argument is 0.
*
* Undocumented behavior:  If iArg is negative then access a cache of
* auxiliary data pointers that is available to all functions within a
* single prepared statement.  The iArg values must match.

**Native result:** `void *`.

**Call shape [`sqlite3_get_auxdata`](../db.lm2#L26660):**

```lm2
db\sql\sqlite3\get_auxdata(input_arg1 input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94470) · [sqlite3.h:6332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6332) · [sqlite3.h:6399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6399) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_bee6be10fc6ea36e"></a>
## `sqlite3_get_clientdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `const_char_ptr` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_get_clientdata ( sqlite3 * , const char * )
```

* CAPI3REF: Database Connection Client Data * METHOD: sqlite3 * * These functions are used to associate one or more named pointers * with a [database connection]. * A call to sqlite3_set_clientdata(D,N,P,X) causes the pointer P * to be attached to [database connection] D using name N. Subsequent * calls to sqlite3_get_clientdata(D,N) will return a copy of pointer P * or a NULL pointer if there were no prior calls to * sqlite3_set_clientdata() with the same values of D and N. * Names are compared using strcmp() and are thus case sensitive. * It returns 0 on success and SQLITE_NOMEM on allocation failure. * * If P and X are both non-NULL, then the destructor X is invoked with * argument P on the first of the following occurrences: * <ul> * <li> An out-of-memory error occurs during the call to * sqlite3_set_clientdata() which attempts to register pointer P. * <li> A subsequent call to sqlite3_set_clientdata(D,N,P,X) is made * with the same D and N parameters. * <li> The database connection closes. SQLite does not make any guarantees * about the order in which destructors are called, only that all * destructors will be called exactly once at some point during the * database connection closing process. * </ul> * * SQLite does not do anything with client data other than invoke * destructors on the client data at the appropriate time. The intended * use for client data is to provide a mechanism for wrapper libraries * to store additional information about an SQLite database connection. * * There is no limit (other than available memory) on the number of different * client data pointers (with different names) that can be attached to a * single database connection. However, the current implementation stores * the content on a linked list. Insert and retrieval performance will * be proportional to the number of entries. The design use case, and * the use case for which the implementation is optimized, is * that an application will store only small number of client data names, * typically just one or two. This interface is not intended to be a * generalized key/value store for thousands or millions of keys. It * will work for that, but performance might be disappointing. * * There is no way to enumerate the client data pointers * associated with a database connection. The N parameter can be thought * of as a secret key such that only code that knows the secret key is able * to access the associated data. * * Security Warning: These interfaces should not be exposed in scripting * languages or in other circumstances where it might be possible for an * attacker to invoke them. Any agent that can invoke these interfaces * can probably also take control of the process. * * Database connection client data is only available for SQLite * version 3.44.0 ([dateof:3.44.0]) and later. * * See also: [sqlite3_set_auxdata()] and [sqlite3_get_auxdata()].

* Find existing client data.

**Native result:** `void *`.

**Call shape [`sqlite3_get_clientdata`](../db.lm2#L25712):**

```lm2
db\sql\sqlite3\get_clientdata(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192269) · [sqlite3.h:6402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6402) · [sqlite3.h:6460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6460) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_5e720f9210298225"></a>
## `sqlite3_get_table`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | An open database |
| `zSql` | `const_char_ptr` | SQL to be evaluated |
| `pazResult` | `@@@char` | Results of the query |
| `pnRow` | `@int` | Number of result rows written here |
| `pnColumn` | `@int` | Number of result columns written here |
| `pzErrmsg` | `@@char` | Error msg written here |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_get_table ( sqlite3 * db , const char * zSql , char * * * pazResult , int * pnRow , int * pnColumn , char * * pzErrmsg )
```

* CAPI3REF: Convenience Routines For Running Queries * METHOD: sqlite3 * * This is a legacy interface that is preserved for backwards compatibility. * Use of this interface is not recommended. * * Definition: A result table is a memory data structure created by the * [sqlite3_get_table()] interface. A result table records the * complete query results from one or more queries. * * The table conceptually has a number of rows and columns. But * these numbers are not part of the result table itself. These * numbers are obtained separately. Let N be the number of rows * and M be the number of columns. * * A result table is an array of pointers to zero-terminated UTF-8 strings. * There are (N+1)*M elements in the array. The first M pointers point * to zero-terminated strings that contain the names of the columns. * The remaining entries all point to query results. NULL values result * in NULL pointers. All other values are in their UTF-8 zero-terminated * string representation as returned by [sqlite3_column_text()]. * * A result table might consist of one or more memory allocations. * It is not safe to pass a result table directly to [sqlite3_free()]. * A result table should be deallocated using [sqlite3_free_table()]. * * ^(As an example of the result table format, suppose a query result * is as follows: * * * Name | Age * ----------------------- * Alice | 43 * Bob | 28 * Cindy | 21 * * * There are two columns (M==2) and three rows (N==3). Thus the * result table has 8 entries. Suppose the result table is stored * in an array named azResult. Then azResult holds this content: * * * azResult[0] = "Name"; * azResult[1] = "Age"; * azResult[2] = "Alice"; * azResult[3] = "43"; * azResult[4] = "Bob"; * azResult[5] = "28"; * azResult[6] = "Cindy"; * azResult[7] = "21"; * )^ * * ^The sqlite3_get_table() function evaluates one or more * semicolon-separated SQL statements in the zero-terminated UTF-8 * string of its 2nd parameter and returns a result table to the * pointer given in its 3rd parameter. * * After the application has finished with the result from sqlite3_get_table(), * it must pass the result table pointer to sqlite3_free_table() in order to * release the memory that was malloced. Because of the way the * [sqlite3_malloc()] happens within sqlite3_get_table(), the calling * function must not try to call [sqlite3_free()] directly. Only * [sqlite3_free_table()] is able to release the memory properly and safely. * * The sqlite3_get_table() interface is implemented as a wrapper around * [sqlite3_exec()]. The sqlite3_get_table() routine does not have access * to any internal data structures of SQLite. It uses only the public * interface defined here. As a consequence, errors that occur in the * wrapper layer outside of the internal [sqlite3_exec()] call are not * reflected in subsequent calls to [sqlite3_errcode()] or * [sqlite3_errmsg()].

**Native result:** `int`.

**Call shape [`sqlite3_get_table`](../db.lm2#L26214):**

```lm2
db\sql\sqlite3\get_table(input_db input_zSql input_pazResult input_pnRow input_pnColumn input_pzErrmsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:3131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3131) · [sqlite3.h:3204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3204) · [sqlite3.c:3526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3526) · [sqlite3.c:3528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3528) · [sqlite3.c:3530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3530) · [sqlite3.c:3529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3529) · [sqlite3.c:3531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3531) · [sqlite3.c:3527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L3527)


<a id="method-capi_185bb9f6d8abe17a"></a>
## `sqlite3_global_recover`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_global_recover ( void )
```

* This function is now an anachronism. It used to be used to recover from a * malloc() failure, but SQLite now does this automatically.

**Native result:** `int`.

**Call shape [`sqlite3_global_recover`](../db.lm2#L28618):**

```lm2
db\sql\sqlite3\global_recover()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:192339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192339) · [sqlite3.h:6055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6055)


<a id="method-capi_96addae727b9c47b"></a>
## `sqlite3_hard_heap_limit64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `sqlite3_int64` | — |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_hard_heap_limit64 ( sqlite3_int64 N )
```

* Set the hard heap-size limit for the library. An argument of zero * disables the hard heap limit. A negative argument is a no-op used * to obtain the return value without affecting the hard heap limit. * * The return value is the value of the hard heap limit just prior to * calling this interface. * * Setting the hard heap limit will also activate the soft heap limit * and constrain the soft heap limit to be no more than the hard heap * limit.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_hard_heap_limit64`](../db.lm2#L30257):**

```lm2
db\sql\sqlite3\hard_heap_limit64(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:31951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31951) · [sqlite3.h:7484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7484)


<a id="method-capi_bf38139f7645ccb5"></a>
## `sqlite3_incomplete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sql` | `const_char_ptr` | — |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_incomplete ( const char * sql )
```

* Return zero if the given SQL string is complete - if all comments, * string and blob literals, and quoted identifiers have been closed and * if the entire string ends with ";" and possibly with ";END;" if the * string is a CREATE TRIGGER statement. A non-zero return indicates * that the string is empty or incomplete. Bits of the return value * indicate what is missing and is needed to close out the statement. * * Special handling is require for CREATE TRIGGER statements. * Whenever the CREATE TRIGGER keywords are seen, the statement * must end with ";END;". * * Let the return code be a value R. R is split up into various * subfields, at byte boundaries: * * R = 0xwwwwwwww00xxyyzz * * In other words, zz is the least significant byte, yy is the next * most significant byte, xx is the third byte, wwwwwwww is the upper * four bytes of the return value. * * zz == SQLITE_OK Input is complete * zz == SQLITE_ERROR Input is incomplete * zz == SQLITE_EMPTY Input contains only whitespace * zz == SQLITE_MISUSE Input is a NULL pointer * zz != 0 New values for zz may be added in the future * * yy == 0x01 Need a semicolon at the end * yy == 0x02 Need "END" and a semicolon * yy == 0x03 Need semicolon, "END", and semicolon * yy != 0 New values for yy may be added in the future * * xx == '\'' Incomplete string or blob literal * xx == '"' Incomplete quoted identifier * xx == '`' Incompelte MySQL-style quoted identifier * xx == ']' Incomplete SQLServer-style quoted identifer * xx == '-' Incomplete SQL-style comment * xx == '/' Incomplete C-style comment * xx != 0 New values of xx may be added in the future * * wwwwwwww Interpret as a signed integer, the number * of unmatched "(". Negative means there are * more ")" and "(". * * ((R>>24)&0xff)!=0 New uses for the 4th byte may be added * in the future * * This implementation uses a state machine with 8 states: * * (0) NOTHING We have not yet seen a non-whitespace character. * * (1) START At the beginning or end of an SQL statement. This routine * returns 1 if it ends in the START state and 0 if it ends * in any other state. * * (2) NORMAL We are in the middle of statement which ends with a single * semicolon. * * (3) EXPLAIN The keyword EXPLAIN has been seen at the beginning of * a statement. * * (4) CREATE The keyword CREATE has been seen at the beginning of a * statement, possibly preceded by EXPLAIN and/or followed by * TEMP or TEMPORARY * * (5) TRIGGER We are in the middle of a trigger definition that must be * ended by a semicolon, the keyword END, and another semicolon. * * (6) SEMI We've seen the first semicolon in the ";END;" that occurs at * the end of a trigger definition. * * (7) END We've seen the ";END" of the ";END;" that occurs at the end * of a trigger definition. * * Transitions between states above are determined by tokens extracted * from the input. The following tokens are significant: * * (0) tkSEMI A semicolon. * (1) tkWS Whitespace. * (2) tkOTHER Any other SQL token. * (3) tkEXPLAIN The "explain" keyword. * (4) tkCREATE The "create" keyword. * (5) tkTEMP The "temp" or "temporary" keyword. * (6) tkTRIGGER The "trigger" keyword. * (7) tkEND The "end" keyword. * * Whitespace never causes a state transition and is always ignored. * This means that a SQL string of all whitespace is invalid. * * If we compile with SQLITE_OMIT_TRIGGER, all of the computation needed * to recognize the end of a trigger can be omitted. All we have to do * is look for a semicolon that is not part of an string or comment.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_incomplete`](../db.lm2#L24742):**

```lm2
db\sql\sqlite3\incomplete(input_sql)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:187932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L187932) · [sqlite3.h:3007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3007)


<a id="method-capi_48d7b0e6e0f41b55"></a>
## `sqlite3_initialize`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_initialize ( void )
```

* CAPI3REF: Initialize The SQLite Library * * ^The sqlite3_initialize() routine initializes the * SQLite library. ^The sqlite3_shutdown() routine * deallocates any resources that were allocated by sqlite3_initialize(). * These routines are designed to aid in process initialization and * shutdown on embedded systems. Workstation applications using * SQLite normally do not need to invoke either of these routines. * * A call to sqlite3_initialize() is an "effective" call if it is * the first time sqlite3_initialize() is invoked during the lifetime of * the process, or if it is the first time sqlite3_initialize() is invoked * following a call to sqlite3_shutdown(). ^(Only an effective call * of sqlite3_initialize() does any initialization. All other calls * are harmless no-ops.)^ * * A call to sqlite3_shutdown() is an "effective" call if it is the first * call to sqlite3_shutdown() since the last sqlite3_initialize(). ^(Only * an effective call to sqlite3_shutdown() does any deinitialization. * All other valid calls to sqlite3_shutdown() are harmless no-ops.)^ * * The sqlite3_initialize() interface is threadsafe, but sqlite3_shutdown() * is not. The sqlite3_shutdown() interface must only be called from a * single thread. All open [database connections] must be closed and all * other SQLite resources must be deallocated prior to invoking * sqlite3_shutdown(). * * Among other things, ^sqlite3_initialize() will invoke * sqlite3_os_init(). Similarly, ^sqlite3_shutdown() * will invoke sqlite3_os_end(). * * ^The sqlite3_initialize() routine returns [SQLITE_OK] on success. * ^If for some reason, sqlite3_initialize() is unable to initialize * the library (perhaps it is unable to allocate a needed resource such * as a mutex) it returns an [error code] other than [SQLITE_OK]. * * ^The sqlite3_initialize() routine is called internally by many other * SQLite interfaces so that an application usually does not need to * invoke sqlite3_initialize() directly. For example, [sqlite3_open()] * calls sqlite3_initialize() so the SQLite library will be automatically * initialized when [sqlite3_open()] is called if it has not been initialized * already. ^However, if SQLite is compiled with the [SQLITE_OMIT_AUTOINIT] * compile-time option, then the automatic calls to sqlite3_initialize() * are omitted and the application must call sqlite3_initialize() directly * prior to using any other SQLite interface. For maximum portability, * it is recommended that applications always invoke sqlite3_initialize() * directly prior to using any other SQLite interface. Future releases * of SQLite may require this. In other words, the behavior exhibited * when SQLite is compiled with [SQLITE_OMIT_AUTOINIT] might become the * default behavior in some future release of SQLite. * * The sqlite3_os_init() routine does operating-system specific * initialization of the SQLite library. The sqlite3_os_end() * routine undoes the effect of sqlite3_os_init(). Typical tasks * performed by these routines include allocation or deallocation * of static resources, initialization of global variables, * setting up a default [sqlite3_vfs] module, or setting up * a default configuration using [sqlite3_config()]. * * The application should never invoke either sqlite3_os_init() * or sqlite3_os_end() directly. The application should only invoke * sqlite3_initialize() and sqlite3_shutdown(). The sqlite3_os_init() * interface is called automatically by sqlite3_initialize() and * sqlite3_os_end() is called by sqlite3_shutdown(). Appropriate * implementations for sqlite3_os_init() and sqlite3_os_end() * are built into SQLite when it is compiled for Unix, Windows, or OS/2. * When [custom builds | built for other platforms] * (using the [SQLITE_OS_OTHER=1] compile-time * option) the application must supply a suitable implementation for * sqlite3_os_init() and sqlite3_os_end(). An application-supplied * implementation of sqlite3_os_init() or sqlite3_os_end() * must return [SQLITE_OK] on success and some other [error code] upon * failure.

**Native result:** `int`.

**Call shape [`sqlite3_initialize`](../db.lm2#L28627):**

```lm2
db\sql\sqlite3\initialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.h:1614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1614) · [sqlite3.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1689)


<a id="method-capi_e23d23fe7429275d"></a>
## `sqlite3_interrupt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

```c
SQLITE_API void sqlite3_interrupt ( sqlite3 * )
```

* CAPI3REF: Interrupt A Long-Running Query * METHOD: sqlite3 * * ^This function causes any pending database operation to abort and * return at its earliest opportunity. This routine is typically * called in response to a user action such as pressing "Cancel" * or Ctrl-C where the user wants a long query operation to halt * immediately. * * ^It is safe to call this routine from a thread different from the * thread that is currently running the database operation. But it * is not safe to call this routine with a [database connection] that * is closed or might close before sqlite3_interrupt() returns. * * ^If an SQL operation is very nearly finished at the time when * sqlite3_interrupt() is called, then it might not have an opportunity * to be interrupted and might continue to completion. * * ^An SQL operation that is interrupted will return [SQLITE_INTERRUPT]. * ^If the interrupted SQL operation is an INSERT, UPDATE, or DELETE * that is inside an explicit transaction, then the entire transaction * will be rolled back automatically. * * ^The sqlite3_interrupt(D) call is in effect until all currently running * SQL statements on [database connection] D complete. ^Any new SQL statements * that are started after the sqlite3_interrupt() call and before the * running statement count reaches zero are interrupted as if they had been * running prior to the sqlite3_interrupt() call. ^New SQL statements * that are started after the running statement count reaches zero are * not effected by the sqlite3_interrupt(). * ^A call to sqlite3_interrupt(D) that occurs when there are no running * SQL statements is a no-op and has no effect on SQL statements * that are started after the sqlite3_interrupt() call returns. * * ^The [sqlite3_is_interrupted(D)] interface can be used to determine whether * or not an interrupt is currently in effect for [database connection] D. * It returns 1 if an interrupt is currently in effect, or 0 otherwise.

* Cause any pending operation to stop at its earliest opportunity.

**Native result:** `void`.

**Call shape [`sqlite3_interrupt`](../db.lm2#L28981):**

```lm2
db\sql\sqlite3\interrupt(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190280) · [sqlite3.h:2915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2915) · [sqlite3.h:2954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2954) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f89fc10dad26500b"></a>
## `sqlite3_is_interrupted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_is_interrupted ( sqlite3 * )
```

* Return true or false depending on whether or not an interrupt is * pending on connection db.

**Native result:** `int`.

**Call shape [`sqlite3_is_interrupted`](../db.lm2#L28861):**

```lm2
db\sql\sqlite3\is_interrupted(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190295) · [sqlite3.h:2955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2955) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_64d03244817062dc"></a>
## `sqlite3_keyword_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_keyword_check ( const char * , int )
```

**Native result:** `int`.

**Call shape [`sqlite3_keyword_check`](../db.lm2#L24985):**

```lm2
db\sql\sqlite3\keyword_check(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:8829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8829)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7ade3f57c6a7b376"></a>
## `sqlite3_keyword_count`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_keyword_count ( void )
```

* CAPI3REF: SQL Keyword Checking * * These routines provide access to the set of SQL language keywords * recognized by SQLite. Applications can use these routines to determine * whether or not a specific identifier needs to be escaped (for example, * by enclosing in double-quotes) so as not to confuse the parser. * * The sqlite3_keyword_count() interface returns the number of distinct * keywords understood by SQLite. * * The sqlite3_keyword_name(N,Z,L) interface finds the 0-based N-th keyword and * makes *Z point to that keyword expressed as UTF8 and writes the number * of bytes in the keyword into *L. The string that *Z points to is not * zero-terminated. The sqlite3_keyword_name(N,Z,L) routine returns * SQLITE_OK if N is within bounds and SQLITE_ERROR if not. If either Z * or L are NULL or invalid pointers then calls to * sqlite3_keyword_name(N,Z,L) result in undefined behavior. * * The sqlite3_keyword_check(Z,L) interface checks to see whether or not * the L-byte UTF8 identifier that Z points to is a keyword, returning non-zero * if it is and zero if not. * * The parser used by SQLite is forgiving. It is often possible to use * a keyword as an identifier as long as such use does not result in a * parsing ambiguity. For example, the statement * "CREATE TABLE BEGIN(REPLACE,PRAGMA,END);" is accepted by SQLite, and * creates a new table named "BEGIN" with three columns named * "REPLACE", "PRAGMA", and "END". Nevertheless, best practice is to avoid * using keywords as identifiers. Common techniques used to avoid keyword * name collisions include: * <ul> * <li> Put all identifier names inside double-quotes. This is the official * SQL way to escape identifier names. * <li> Put identifier names inside [...]. This is not standard SQL, * but it is what SQL Server does and so lots of programmers use this * technique. * <li> Begin every identifier with the letter "Z" as no SQL keywords start * with "Z". * <li> Include a digit somewhere in every identifier name. * </ul> * * Note that the number of keywords understood by SQLite can depend on * compile-time options. For example, "VACUUM" is not a keyword if * SQLite is compiled with the [-DSQLITE_OMIT_VACUUM] option. Also, * new keywords may be added to future releases of SQLite.

**Native result:** `int`.

**Call shape [`sqlite3_keyword_count`](../db.lm2#L28635):**

```lm2
db\sql\sqlite3\keyword_count()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.h:8780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8780) · [sqlite3.h:8827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8827)


<a id="method-capi_b196f5b13addebd0"></a>
## `sqlite3_keyword_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |
| `arg2` | `const_char_ptr_ptr` | — |
| `arg3` | `@int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_keyword_name ( int , const char * * , int * )
```

**Native result:** `int`.

**Call shape [`sqlite3_keyword_name`](../db.lm2#L25058):**

```lm2
db\sql\sqlite3\keyword_name(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:8828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8828)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02f9f96f8b777502"></a>
## `sqlite3_last_insert_rowid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_last_insert_rowid ( sqlite3 * )
```

* CAPI3REF: Last Insert Rowid * METHOD: sqlite3 * * ^Each entry in most SQLite tables (except for [WITHOUT ROWID] tables) * has a unique 64-bit signed * integer key called the [ROWID | "rowid"]. ^The rowid is always available * as an undeclared column named ROWID, OID, or _ROWID_ as long as those * names are not also used by explicitly declared columns. ^If * the table has a column of type [INTEGER PRIMARY KEY] then that column * is another alias for the rowid. * * ^The sqlite3_last_insert_rowid(D) interface usually returns the [rowid] of * the most recent successful [INSERT] into a rowid table or [virtual table] * on database connection D. ^Inserts into [WITHOUT ROWID] tables are not * recorded. ^If no successful [INSERT]s into rowid tables have ever occurred * on the database connection D, then sqlite3_last_insert_rowid(D) returns * zero. * * As well as being set automatically as rows are inserted into database * tables, the value returned by this function may be set explicitly by * [sqlite3_set_last_insert_rowid()] * * Some virtual table implementations may INSERT rows into rowid tables as * part of committing a transaction (e.g. to flush data accumulated in memory * to disk). In this case subsequent calls to this function return the rowid * associated with these internal INSERT operations, which leads to * unintuitive results. Virtual table implementations that do write to rowid * tables in this way can avoid this problem by restoring the original * rowid value using [sqlite3_set_last_insert_rowid()] before returning * control to the user. * * ^(If an [INSERT] occurs within a trigger then this routine will * return the [rowid] of the inserted row as long as the trigger is * running. Once the trigger program ends, the value returned * by this routine reverts to what it was before the trigger was fired.)^ * * ^An [INSERT] that fails due to a constraint violation is not a * successful [INSERT] and does not change the value returned by this * routine. ^Thus INSERT OR FAIL, INSERT OR IGNORE, INSERT OR ROLLBACK, * and INSERT OR ABORT make no changes to the return value of this * routine when their insertion fails. ^(When INSERT OR REPLACE * encounters a constraint violation, it does not fail. The * INSERT continues to completion after deleting rows that caused * the constraint problem so INSERT OR REPLACE will always change * the return value of this interface.)^ * * ^For the purposes of this routine, an [INSERT] is considered to * be successful even if it is subsequently rolled back. * * This function is accessible to SQL statements via the * [last_insert_rowid() SQL function]. * * If a separate thread performs a new [INSERT] on the same * database connection while the [sqlite3_last_insert_rowid()] * function is running and thus changes the last insert [rowid], * then the value returned by [sqlite3_last_insert_rowid()] is * unpredictable and might not equal either the old or the new * last insert [rowid].

* Return the ROWID of the most recent insert

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_last_insert_rowid`](../db.lm2#L28962):**

```lm2
db\sql\sqlite3\last_insert_rowid(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189481) · [sqlite3.h:2735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2735) · [sqlite3.h:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2795) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_ddd759b981d420d6"></a>
## `sqlite3_libversion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_libversion ( void )
```

IMPLEMENTATION-OF: R-53536-42575 The sqlite3_libversion() function returns * a pointer to the to the sqlite3_version[] string constant.

**Native result:** `const char *`.

**Call shape [`sqlite3_libversion`](../db.lm2#L28602):**

```lm2
db\sql\sqlite3\libversion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:188446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188446) · [sqlite3.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L189)


<a id="method-capi_606884d65faa1050"></a>
## `sqlite3_libversion_number`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_libversion_number ( void )
```

IMPLEMENTATION-OF: R-35210-63508 The sqlite3_libversion_number() function * returns an integer equal to SQLITE_VERSION_NUMBER.

**Native result:** `int`.

**LMX example:**

```lm2
db\sql\sqlite3\libversion_number()
```

Source-grounded example from the component help. Expected result: 3054001. Execution: NOT_RUN.

**Call shape [`sqlite3_libversion_number`](../db.lm2#L28642):**

```lm2
db\sql\sqlite3\libversion_number()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:188459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188459) · [sqlite3.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L191)


<a id="method-capi_55cb1f20c8f9f1e2"></a>
## `sqlite3_limit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `id` | `int` | — |
| `newVal` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_limit ( sqlite3 * , int id , int newVal )
```

* CAPI3REF: Run-time Limits * METHOD: sqlite3 * * ^(This interface allows the size of various constructs to be limited * on a connection by connection basis. The first parameter is the * [database connection] whose limit is to be set or queried. The * second parameter is one of the [limit categories] that define a * class of constructs to be size limited. The third parameter is the * new limit for that construct.)^ * * ^If the new limit is a negative number, the limit is unchanged. * ^(For each limit category SQLITE_LIMIT_<i>NAME</i> there is a * [limits | hard upper bound] * set at compile-time by a C preprocessor macro called * [limits | SQLITE_MAX_<i>NAME</i>]. * (The "_LIMIT_" in the name is changed to "_MAX_".))^ * ^Attempts to increase a limit above its hard upper bound are * silently truncated to the hard upper bound. * * ^Regardless of whether or not the limit was changed, the * [sqlite3_limit()] interface returns the prior value of the limit. * ^Hence, to find the current value of a limit without changing it, * simply invoke this interface with the third parameter set to -1. * * Run-time limits are intended for use in applications that manage * both their own internal database and also databases that are controlled * by untrusted external sources. An example application might be a * web browser that has its own databases for storing history and * separate databases controlled by JavaScript applications downloaded * off the Internet. The internal databases can be given the * large, default limits. Databases managed by external sources can * be given much smaller limits designed to prevent a denial of service * attack. Developers might also want to use the [sqlite3_set_authorizer()] * interface to further control untrusted SQL. The size of the database * created by an untrusted script can be contained using the * [max_page_count] [PRAGMA]. * * New run-time limit categories may be added in future releases.

* Change the value of a limit.  Report the old value.
* If an invalid limit index is supplied, report -1.
* Make no changes but still report the old value if the
* new limit is negative.
*
* A new lower limit does not shrink existing constructs.
* It merely prevents new constructs that exceed the limit
* from forming.

**Native result:** `int`.

**Call shape [`sqlite3_limit`](../db.lm2#L26978):**

```lm2
db\sql\sqlite3\limit(input_arg1 input_id input_newVal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:191397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191397) · [sqlite3.h:4342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4342) · [sqlite3.h:4382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4382) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_1b542938561bb8be"></a>
## `sqlite3_load_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Load the extension into this database connection |
| `zFile` | `const_char_ptr` | Name of the shared library containing extension |
| `zProc` | `const_char_ptr` | Entry point. Derived from zFile if 0 |
| `pzErrMsg` | `@@char` | Put error message here if not 0 |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_load_extension ( sqlite3 * db , const char * zFile , const char * zProc , char * * pzErrMsg )
```

* CAPI3REF: Load An Extension * METHOD: sqlite3 * * ^This interface loads an SQLite extension library from the named file. * * ^The sqlite3_load_extension() interface attempts to load an * [SQLite extension] library contained in the file zFile. If * the file cannot be loaded directly, attempts are made to load * with various operating-system specific filename extensions added. * So for example, if "samplelib" cannot be loaded, then names like * "samplelib.so" or "samplelib.dylib" or "samplelib.dll" might * be tried also. * * ^The entry point is zProc. * ^(zProc may be 0, in which case SQLite will try to come up with an * entry point name on its own. It first tries "sqlite3_extension_init". * If that does not work, it tries names of the form "sqlite3_X_init" * where X consists of the lower-case equivalent of all ASCII alphabetic * characters or all ASCII alphanumeric characters in the filename from * the last "/" to the first following "." and omitting any initial "lib".)^ * ^The sqlite3_load_extension() interface returns * [SQLITE_OK] on success and [SQLITE_ERROR] if something goes wrong. * ^If an error occurs and pzErrMsg is not 0, then the * [sqlite3_load_extension()] interface shall attempt to * fill *pzErrMsg with error message text stored in memory * obtained from [sqlite3_malloc()]. The calling function * should free this memory by calling [sqlite3_free()]. * * ^Extension loading must be enabled using * [sqlite3_enable_load_extension()] or * [sqlite3_db_config](db,[SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION],1,NULL) * prior to calling this API, * otherwise an error will be returned. * * Security warning: It is recommended that the * [SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION] method be used to enable only this * interface. The use of the [sqlite3_enable_load_extension()] interface * should be avoided. This will keep the SQL function [load_extension()] * disabled and prevent SQL injections from giving attackers * access to extension loading capabilities. * * See also the [load_extension() SQL function].

**Native result:** `int`.

**Call shape [`sqlite3_load_extension`](../db.lm2#L25878):**

```lm2
db\sql\sqlite3\load_extension(input_db input_zFile input_zProc input_pzErrMsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:7579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7579) · [sqlite3.h:7623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7623) · [sqlite3.c:7945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7945) · [sqlite3.c:7948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7948) · [sqlite3.c:7946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7946) · [sqlite3.c:7947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7947)


<a id="method-capi_fa80c4e4839a61cb"></a>
## `sqlite3_log`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iErrCode` | `int` | — |
| `zFormat` | `const_char_ptr` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
SQLITE_API void sqlite3_log ( int iErrCode , const char * zFormat , ... )
```

* CAPI3REF: Error Logging Interface * * ^The [sqlite3_log()] interface writes a message into the [error log] * established by the [SQLITE_CONFIG_LOG] option to [sqlite3_config()]. * ^If logging is enabled, the zFormat string and subsequent arguments are * used with [sqlite3_snprintf()] to generate the final output string. * * The sqlite3_log() interface is intended for use by extensions such as * virtual tables, collating functions, and SQL functions. While there is * nothing to prevent an application from calling sqlite3_log(), doing so * is considered bad form. * * The zFormat string must not be NULL. * * To avoid deadlocks and other threading problems, the sqlite3_log() routine * will not use dynamically allocated memory. The log message is stored in * a fixed-length buffer on the stack. If the log message is longer than * a few hundred characters, it will be truncated to the length of the * buffer.

**Native result:** `void`.

**Call form `sqlite3_log`:** variadic arguments require a finite typed specialization

Source: [sqlite3.h:10020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10020) · [sqlite3.h:10041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10041)


<a id="method-capi_05fedbb2254059fa"></a>
## `sqlite3_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_malloc ( int )
```

* CAPI3REF: Memory Allocation Subsystem * * The SQLite core uses these three routines for all of its own * internal memory allocation needs. "Core" in the previous sentence * does not include operating-system specific [VFS] implementation. The * Windows VFS uses native malloc() and free() for some operations. * * ^The sqlite3_malloc() routine returns a pointer to a block * of memory at least N bytes in length, where N is the parameter. * ^If sqlite3_malloc() is unable to obtain sufficient free * memory, it returns a NULL pointer. ^If the parameter N to * sqlite3_malloc() is zero or negative then sqlite3_malloc() returns * a NULL pointer. * * ^The sqlite3_malloc64(N) routine works just like * sqlite3_malloc(N) except that N is an unsigned 64-bit integer instead * of a signed 32-bit integer. * * ^Calling sqlite3_free() with a pointer previously returned * by sqlite3_malloc() or sqlite3_realloc() releases that memory so * that it might be reused. ^The sqlite3_free() routine is * a no-op if it is called with a NULL pointer. Passing a NULL pointer * to sqlite3_free() is harmless. After being freed, memory * should neither be read nor written. Even reading previously freed * memory might result in a segmentation fault or other severe error. * Memory corruption, a segmentation fault, or other severe error * might result if sqlite3_free() is called with a non-NULL pointer that * was not obtained from sqlite3_malloc() or sqlite3_realloc(). * * ^The sqlite3_realloc(X,N) interface attempts to resize a * prior memory allocation X to be at least N bytes. * ^If the X parameter to sqlite3_realloc(X,N) * is a NULL pointer then its behavior is identical to calling * sqlite3_malloc(N). * ^If the N parameter to sqlite3_realloc(X,N) is zero or * negative then the behavior is exactly the same as calling * sqlite3_free(X). * ^sqlite3_realloc(X,N) returns a pointer to a memory allocation * of at least N bytes in size or NULL if insufficient memory is available. * ^If M is the size of the prior allocation, then min(N,M) bytes of the * prior allocation are copied into the beginning of the buffer returned * by sqlite3_realloc(X,N) and the prior allocation is freed. * ^If sqlite3_realloc(X,N) returns NULL and N is positive, then the * prior allocation is not freed. * * ^The sqlite3_realloc64(X,N) interface works the same as * sqlite3_realloc(X,N) except that N is a 64-bit unsigned integer instead * of a 32-bit signed integer. * * ^If X is a memory allocation previously obtained from sqlite3_malloc(), * sqlite3_malloc64(), sqlite3_realloc(), or sqlite3_realloc64(), then * sqlite3_msize(X) returns the size of that memory allocation in bytes. * ^The value returned by sqlite3_msize(X) might be larger than the number * of bytes requested when X was allocated. ^If X is a NULL pointer then * sqlite3_msize(X) returns zero. If X points to something that is not * the beginning of memory allocation, or if it points to a formerly * valid memory allocation that has now been freed, then the behavior * of sqlite3_msize(X) is undefined and possibly harmful. * * ^The memory returned by sqlite3_malloc(), sqlite3_realloc(), * sqlite3_malloc64(), and sqlite3_realloc64() * is always aligned to at least an 8 byte boundary, or to a * 4 byte boundary if the [SQLITE_4_BYTE_ALIGNED_MALLOC] compile-time * option is used. * * The pointer arguments to [sqlite3_free()] and [sqlite3_realloc()] * must be either NULL or else pointers obtained from a prior * invocation of [sqlite3_malloc()] or [sqlite3_realloc()] that have * not yet been released. * * The application must not read or write any part of * a block of memory after it has been released using * [sqlite3_free()] or [sqlite3_realloc()].

* This version of the memory allocation is for use by the application.
* First make sure the memory subsystem is initialized, then do the
* allocation.

**Native result:** `void *`.

**Call shape [`sqlite3_malloc`](../db.lm2#L24898):**

```lm2
db\sql\sqlite3\malloc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:32137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32137) · [sqlite3.h:3259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3259) · [sqlite3.h:3334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3334)


<a id="method-capi_956c26367beba6a0"></a>
## `sqlite3_malloc64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `sqlite3_uint64` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_malloc64 ( sqlite3_uint64 )
```

**Native result:** `void *`.

**Call shape [`sqlite3_malloc64`](../db.lm2#L30556):**

```lm2
db\sql\sqlite3\malloc64(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:3335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3335)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f3044ac5f1062a1"></a>
## `sqlite3_memory_alarm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `sqlite3_memory_alarm_arg1_callback` | — |
| `arg2` | `@` | — |
| `arg3` | `sqlite3_int64` | — |

**LMX result type:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_memory_alarm ( void ( * ) ( void * , sqlite3_int64 , int ) , void * , sqlite3_int64 )
```

**Native result:** `int`.

**Call shape [`sqlite3_memory_alarm`](../db.lm2#L28513):**

```lm2
db\sql\sqlite3\memory_alarm(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6057)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0b8d7127c8a2e91e"></a>
## `sqlite3_memory_highwater`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `resetFlag` | `int` | — |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_memory_highwater ( int resetFlag )
```

* Return the maximum amount of memory that has ever been * checked out since either the beginning of this process * or since the most recent reset.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_memory_highwater`](../db.lm2#L24922):**

```lm2
db\sql\sqlite3\memory_highwater(input_resetFlag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:32029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32029) · [sqlite3.h:3365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3365)


<a id="method-capi_18e4c749ed01b616"></a>
## `sqlite3_memory_used`

### Arguments

No arguments.

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_memory_used ( void )
```

* CAPI3REF: Memory Allocator Statistics * * SQLite provides these two interfaces for reporting on the status * of the [sqlite3_malloc()], [sqlite3_free()], and [sqlite3_realloc()] * routines, which form the built-in memory allocation subsystem. * * ^The [sqlite3_memory_used()] routine returns the number of bytes * of memory currently outstanding (malloced but not freed). * ^The [sqlite3_memory_highwater()] routine returns the maximum * value of [sqlite3_memory_used()] since the high-water mark * was last reset. ^The values returned by [sqlite3_memory_used()] and * [sqlite3_memory_highwater()] include any overhead * added by SQLite in its implementation of [sqlite3_malloc()], * but not overhead added by any underlying system library * routines that [sqlite3_malloc()] may call. * * ^The memory high-water mark is reset to the current value of * [sqlite3_memory_used()] if and only if the parameter to * [sqlite3_memory_highwater()] is true. ^The value returned * by [sqlite3_memory_highwater(1)] is the high-water mark * prior to the reset.

* Return the amount of memory currently checked out.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_memory_used`](../db.lm2#L28684):**

```lm2
db\sql\sqlite3\memory_used()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:32020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32020) · [sqlite3.h:3341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3341) · [sqlite3.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3364)


<a id="method-capi_4f38b9ae2f16c987"></a>
## `sqlite3_mprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
SQLITE_API char * sqlite3_mprintf ( const char * , ... )
```

* CAPI3REF: Formatted String Printing Functions * * These routines are work-alikes of the "printf()" family of functions * from the standard C library. * These routines understand most of the common formatting options from * the standard library printf() * plus some additional non-standard formats ([%q], [%Q], [%w], and [%z]). * See the [built-in printf()] documentation for details. * * ^The sqlite3_mprintf() and sqlite3_vmprintf() routines write their * results into memory obtained from [sqlite3_malloc64()]. * The strings returned by these two routines should be * released by [sqlite3_free()]. ^Both routines return a * NULL pointer if [sqlite3_malloc64()] is unable to allocate enough * memory to hold the resulting string. * * ^(The sqlite3_snprintf() routine is similar to "snprintf()" from * the standard C library. The result is written into the * buffer supplied as the second parameter whose size is given by * the first parameter. Note that the order of the * first two parameters is reversed from snprintf().)^ This is an * historical accident that cannot be fixed without breaking * backwards compatibility. ^(Note also that sqlite3_snprintf() * returns a pointer to its buffer instead of the number of * characters actually written into the buffer.)^ We admit that * the number of characters written would be a more useful return * value but we cannot change the implementation of sqlite3_snprintf() * now without breaking compatibility. * * ^As long as the buffer size is greater than zero, sqlite3_snprintf() * guarantees that the buffer is always zero-terminated. ^The first * parameter "n" is the total size of the buffer, including space for * the zero terminator. So the longest string that can be completely * written will be n-1 characters. * * ^The sqlite3_vsnprintf() routine is a varargs version of sqlite3_snprintf(). * * See also: [built-in printf()], [printf() SQL function]

**Native result:** `char *`.

**Call form `sqlite3_mprintf`:** variadic arguments require a finite typed specialization

Source: [sqlite3.h:3214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3214) · [sqlite3.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3254)


<a id="method-capi_e6a958b8348191a0"></a>
## `sqlite3_msize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |

**LMX result type:** `sqlite3_uint64`.

```c
SQLITE_API sqlite3_uint64 sqlite3_msize ( void * )
```

**Native result:** `sqlite3_uint64`.

**Call shape [`sqlite3_msize`](../db.lm2#L28711):**

```lm2
db\sql\sqlite3\msize(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:3339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3339)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07e943bfa74782ac"></a>
## `sqlite3_mutex_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |

**LMX result type:** `@sqlite3_mutex`.

```c
SQLITE_API sqlite3_mutex * sqlite3_mutex_alloc ( int )
```

* CAPI3REF: Mutexes * * The SQLite core uses these routines for thread * synchronization. Though they are intended for internal * use by SQLite, code that links against SQLite is * permitted to use any of these routines. * * The SQLite source code contains multiple implementations * of these mutex routines. An appropriate implementation * is selected automatically at compile-time. The following * implementations are available in the SQLite core: * * <ul> * <li> SQLITE_MUTEX_PTHREADS * <li> SQLITE_MUTEX_W32 * <li> SQLITE_MUTEX_NOOP * </ul> * * The SQLITE_MUTEX_NOOP implementation is a set of routines * that does no real locking and is appropriate for use in * a single-threaded application. The SQLITE_MUTEX_PTHREADS and * SQLITE_MUTEX_W32 implementations are appropriate for use on Unix * and Windows. * * * ^The sqlite3_mutex_alloc() routine allocates a new * mutex and returns a pointer to it. ^The sqlite3_mutex_alloc() * routine returns NULL if it is unable to allocate the requested * mutex. The argument to sqlite3_mutex_alloc() must be one of these * integer constants: * * <ul> * <li> SQLITE_MUTEX_FAST * <li> SQLITE_MUTEX_RECURSIVE * <li> SQLITE_MUTEX_STATIC_MAIN * <li> SQLITE_MUTEX_STATIC_MEM * <li> SQLITE_MUTEX_STATIC_OPEN * <li> SQLITE_MUTEX_STATIC_PRNG * <li> SQLITE_MUTEX_STATIC_LRU * <li> SQLITE_MUTEX_STATIC_PMEM * <li> SQLITE_MUTEX_STATIC_APP1 * <li> SQLITE_MUTEX_STATIC_APP2 * <li> SQLITE_MUTEX_STATIC_APP3 * <li> SQLITE_MUTEX_STATIC_VFS1 * <li> SQLITE_MUTEX_STATIC_VFS2 * <li> SQLITE_MUTEX_STATIC_VFS3 * </ul> * * ^The first two constants (SQLITE_MUTEX_FAST and SQLITE_MUTEX_RECURSIVE) * cause sqlite3_mutex_alloc() to create * a new mutex. ^The new mutex is recursive when SQLITE_MUTEX_RECURSIVE * is used but not necessarily so when SQLITE_MUTEX_FAST is used. * The mutex implementation does not need to make a distinction * between SQLITE_MUTEX_RECURSIVE and SQLITE_MUTEX_FAST if it does * not want to. SQLite will only request a recursive mutex in * cases where it really needs one. If a faster non-recursive mutex * implementation is available on the host platform, the mutex subsystem * might return such a mutex in response to SQLITE_MUTEX_FAST. * * ^The other allowed parameters to sqlite3_mutex_alloc() (anything other * than SQLITE_MUTEX_FAST and SQLITE_MUTEX_RECURSIVE) each return * a pointer to a static preexisting mutex. ^Nine static mutexes are * used by the current version of SQLite. Future versions of SQLite * may add additional static mutexes. Static mutexes are for internal * use by SQLite only. Applications that use SQLite mutexes should * use only the dynamic mutexes returned by SQLITE_MUTEX_FAST or * SQLITE_MUTEX_RECURSIVE. * * ^Note that if one of the dynamic mutex parameters (SQLITE_MUTEX_FAST * or SQLITE_MUTEX_RECURSIVE) is used then sqlite3_mutex_alloc() * returns a different mutex on every call. ^For the static * mutex types, the same mutex is returned on every call that has * the same type number. * * ^The sqlite3_mutex_free() routine deallocates a previously * allocated dynamic mutex. Attempting to deallocate a static * mutex results in undefined behavior. * * ^The sqlite3_mutex_enter() and sqlite3_mutex_try() routines attempt * to enter a mutex. ^If another thread is already within the mutex, * sqlite3_mutex_enter() will block and sqlite3_mutex_try() will return * SQLITE_BUSY. ^The sqlite3_mutex_try() interface returns [SQLITE_OK] * upon successful entry. ^(Mutexes created using * SQLITE_MUTEX_RECURSIVE can be entered multiple times by the same thread. * In such cases, the * mutex must be exited an equal number of times before another thread * can enter.)^ If the same thread tries to enter any mutex other * than an SQLITE_MUTEX_RECURSIVE more than once, the behavior is undefined. * * ^(Some systems (for example, Windows 95) do not support the operation * implemented by sqlite3_mutex_try(). On those systems, sqlite3_mutex_try() * will always return SQLITE_BUSY. In most cases the SQLite core only uses * sqlite3_mutex_try() as an optimization, so this is acceptable * behavior. The exceptions are unix builds that set the * SQLITE_ENABLE_SETLK_TIMEOUT build option. In that case a working * sqlite3_mutex_try() is required.)^ * * ^The sqlite3_mutex_leave() routine exits a mutex that was * previously entered by the same thread. The behavior * is undefined if the mutex is not currently entered by the * calling thread or is not currently allocated. * * ^If the argument to sqlite3_mutex_enter(), sqlite3_mutex_try(), * sqlite3_mutex_leave(), or sqlite3_mutex_free() is a NULL pointer, * then any of the four routines behaves as a no-op. * * See also: [sqlite3_mutex_held()] and [sqlite3_mutex_notheld()].

* Retrieve a pointer to a static mutex or allocate a new dynamic one.

**Native result:** `sqlite3_mutex *`.

**Call shape [`sqlite3_mutex_alloc`](../db.lm2#L24911):**

```lm2
db\sql\sqlite3\mutex_alloc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:30657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30657) · [sqlite3.h:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8398) · [sqlite3.h:8507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8507)


<a id="method-capi_525e7e1d3ff5956c"></a>
## `sqlite3_mutex_enter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

```c
SQLITE_API void sqlite3_mutex_enter ( sqlite3_mutex * )
```

* Obtain the mutex p. If some other thread already has the mutex, block * until it can be obtained.

**Native result:** `void`.

**Call shape [`sqlite3_mutex_enter`](../db.lm2#L29208):**

```lm2
db\sql\sqlite3\mutex_enter(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:30688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30688) · [sqlite3.h:8509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8509)


<a id="method-capi_d944ff9d9ec14f13"></a>
## `sqlite3_mutex_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

```c
SQLITE_API void sqlite3_mutex_free ( sqlite3_mutex * )
```

* Free a dynamic mutex.

**Native result:** `void`.

**Call shape [`sqlite3_mutex_free`](../db.lm2#L29214):**

```lm2
db\sql\sqlite3\mutex_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:30678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30678) · [sqlite3.h:8508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8508)


<a id="method-capi_33262f6be9ec88ef"></a>
## `sqlite3_mutex_held`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_mutex_held ( sqlite3_mutex * )
```

* CAPI3REF: Mutex Verification Routines * * The sqlite3_mutex_held() and sqlite3_mutex_notheld() routines * are intended for use inside assert() statements. The SQLite core * never uses these routines except inside an assert() and applications * are advised to follow the lead of the core. The SQLite core only * provides implementations for these routines when it is compiled * with the SQLITE_DEBUG flag. External mutex implementations * are only required to provide these routines if SQLITE_DEBUG is * defined and if NDEBUG is not defined. * * These routines should return true if the mutex in their argument * is held or not held, respectively, by the calling thread. * * The implementation is not required to provide versions of these * routines that actually work. If the implementation does not provide working * versions of these routines, it should at least provide stubs that always * return true so that one does not get spurious assertion failures. * * If the argument to sqlite3_mutex_held() is a NULL pointer then * the routine should return 1. This seems counter-intuitive since * clearly the mutex cannot be held if it does not exist. But * the reason the mutex does not exist is because the build is not * using mutexes. And we do not want the assert() containing the * call to sqlite3_mutex_held() to fail, so a non-zero return is * the appropriate thing to do. The sqlite3_mutex_notheld() * interface should also return 1 when given a NULL pointer.

* The sqlite3_mutex_held() and sqlite3_mutex_notheld() routine are
* intended for use inside assert() statements.
*
* Because these routines raise false-positive alerts in TSAN, disable
* them (make them always return 1) when compiling with TSAN.

**Native result:** `int`.

**Call shape [`sqlite3_mutex_held`](../db.lm2#L29187):**

```lm2
db\sql\sqlite3\mutex_held(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:30726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30726) · [sqlite3.h:8591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8591) · [sqlite3.h:8621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8621)


<a id="method-capi_4c739c9ac7f9538e"></a>
## `sqlite3_mutex_leave`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

```c
SQLITE_API void sqlite3_mutex_leave ( sqlite3_mutex * )
```

* The sqlite3_mutex_leave() routine exits a mutex that was previously * entered by the same thread. The behavior is undefined if the mutex * is not currently entered. If a NULL pointer is passed as an argument * this function is a no-op.

**Native result:** `void`.

**Call shape [`sqlite3_mutex_leave`](../db.lm2#L29222):**

```lm2
db\sql\sqlite3\mutex_leave(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:30712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30712) · [sqlite3.h:8511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8511)


<a id="method-capi_f43ff774c78bd957"></a>
## `sqlite3_mutex_notheld`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_mutex_notheld ( sqlite3_mutex * )
```

**Native result:** `int`.

**Call shape [`sqlite3_mutex_notheld`](../db.lm2#L29192):**

```lm2
db\sql\sqlite3\mutex_notheld(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:8622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8622)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ef1e98e3456d537"></a>
## `sqlite3_mutex_try`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_mutex` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_mutex_try ( sqlite3_mutex * )
```

* Obtain the mutex p. If successful, return SQLITE_OK. Otherwise, if another * thread holds the mutex and it cannot be obtained, return SQLITE_BUSY.

**Native result:** `int`.

**Call shape [`sqlite3_mutex_try`](../db.lm2#L29199):**

```lm2
db\sql\sqlite3\mutex_try(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:30699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30699) · [sqlite3.h:8510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8510)


<a id="method-capi_c7cbab6993113a77"></a>
## `sqlite3_next_stmt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pDb` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `@sqlite3_stmt`.

```c
SQLITE_API sqlite3_stmt * sqlite3_next_stmt ( sqlite3 * pDb , sqlite3_stmt * pStmt )
```

* CAPI3REF: Find the next prepared statement * METHOD: sqlite3 * * ^This interface returns a pointer to the next [prepared statement] after * pStmt associated with the [database connection] pDb. ^If pStmt is NULL * then this interface returns a pointer to the first prepared statement * associated with the database connection pDb. ^If no prepared statement * satisfies the conditions of this routine, it returns NULL. * * The [database connection] pointer D in a call to * [sqlite3_next_stmt(D,S)] must refer to an open database * connection and in particular must not be a NULL pointer.

* Return a pointer to the next prepared statement after pStmt associated
* with database connection pDb.  If pStmt is NULL, return the first
* prepared statement for the database connection.  Return NULL if there
* are no more.

**Native result:** `sqlite3_stmt *`.

**Call shape [`sqlite3_next_stmt`](../db.lm2#L27272):**

```lm2
db\sql\sqlite3\next_stmt(input_pDb input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95432) · [sqlite3.h:7148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7148) · [sqlite3.h:7162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7162) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_9915dad03d3c7fbb"></a>
## `sqlite3_normalized_sql`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_normalized_sql ( sqlite3_stmt * pStmt )
```

* Return the normalized SQL associated with a prepared statement.

**Native result:** `const char *`.

**Call shape [`sqlite3_normalized_sql`](../db.lm2#L29414):**

```lm2
db\sql\sqlite3\normalized_sql(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95522) · [sqlite3.h:4733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4733) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_b1344ff538ee4437"></a>
## `sqlite3_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | — |
| `ppDb` | `@@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_open ( const char * filename , sqlite3 * * ppDb )
```

* CAPI3REF: Opening A New Database Connection * CONSTRUCTOR: sqlite3 * * ^These routines open an SQLite database file as specified by the * filename argument. ^The filename argument is interpreted as UTF-8 for * sqlite3_open() and sqlite3_open_v2() and as UTF-16 in the native byte * order for sqlite3_open16(). ^(A [database connection] handle is usually * returned in *ppDb, even if an error occurs. The only exception is that * if SQLite is unable to allocate memory to hold the [sqlite3] object, * a NULL will be written into *ppDb instead of a pointer to the [sqlite3] * object.)^ ^(If the database is opened (and/or created) successfully, then * [SQLITE_OK] is returned. Otherwise an [error code] is returned.)^ ^The * [sqlite3_errmsg()] or [sqlite3_errmsg16()] routines can be used to obtain * an English language description of the error following a failure of any * of the sqlite3_open() routines. * * ^The default encoding will be UTF-8 for databases created using * sqlite3_open() or sqlite3_open_v2(). ^The default encoding for databases * created using sqlite3_open16() will be UTF-16 in the native byte order. * * Whether or not an error occurs when it is opened, resources * associated with the [database connection] handle should be released by * passing it to [sqlite3_close()] when it is no longer required. * * The sqlite3_open_v2() interface works like sqlite3_open() * except that it accepts two additional parameters for additional control * over the new database connection. ^(The flags parameter to * sqlite3_open_v2() must include, at a minimum, one of the following * three flag combinations:)^ * * <dl> * ^(<dt>[SQLITE_OPEN_READONLY]</dt> * <dd>The database is opened in read-only mode. If the database does * not already exist, an error is returned.</dd>)^ * * ^(<dt>[SQLITE_OPEN_READWRITE]</dt> * <dd>The database is opened for reading and writing if possible, or * reading only if the file is write protected by the operating * system. In either case the database must already exist, otherwise * an error is returned. For historical reasons, if opening in * read-write mode fails due to OS-level permissions, an attempt is * made to open it in read-only mode. [sqlite3_db_readonly()] can be * used to determine whether the database is actually * read-write.</dd>)^ * * ^(<dt>[SQLITE_OPEN_READWRITE] | [SQLITE_OPEN_CREATE]</dt> * <dd>The database is opened for reading and writing, and is created if * it does not already exist. This is the behavior that is always used for * sqlite3_open() and sqlite3_open16().</dd>)^ * </dl> * * In addition to the required flags, the following optional flags are * also supported: * * <dl> * ^(<dt>[SQLITE_OPEN_URI]</dt> * <dd>The filename can be interpreted as a URI if this flag is set.</dd>)^ * * ^(<dt>[SQLITE_OPEN_MEMORY]</dt> * <dd>The database will be opened as an in-memory database. The database * is named by the "filename" argument for the purposes of cache-sharing, * if shared cache mode is enabled, but the "filename" is otherwise ignored. * </dd>)^ * * ^(<dt>[SQLITE_OPEN_NOMUTEX]</dt> * <dd>The new database connection will use the "multi-thread" * [threading mode].)^ This means that separate threads are allowed * to use SQLite at the same time, as long as each thread is using * a different [database connection]. * * ^(<dt>[SQLITE_OPEN_FULLMUTEX]</dt> * <dd>The new database connection will use the "serialized" * [threading mode].)^ This means the multiple threads can safely * attempt to use the same database connection at the same time. * (Mutexes will block any actual concurrency, but in this mode * there is no harm in trying.) * * ^(<dt>[SQLITE_OPEN_SHAREDCACHE]</dt> * <dd>The database is opened with [shared cache] enabled, overriding * the default shared cache setting provided by * [sqlite3_enable_shared_cache()].)^ * The [use of shared cache mode is discouraged] and hence shared cache * capabilities may be omitted from many builds of SQLite. In such cases, * this option is a no-op. * * ^(<dt>[SQLITE_OPEN_PRIVATECACHE]</dt> * <dd>The database is opened with [shared cache] disabled, overriding * the default shared cache setting provided by * [sqlite3_enable_shared_cache()].)^ * * [[OPEN_EXRESCODE]] ^(<dt>[SQLITE_OPEN_EXRESCODE]</dt> * <dd>The database connection comes up in "extended result code mode". * In other words, the database behaves as if * [sqlite3_extended_result_codes(db,1)] were called on the database * connection as soon as the connection is created. In addition to setting * the extended result code mode, this flag also causes [sqlite3_open_v2()] * to return an extended result code.</dd> * * [[OPEN_NOFOLLOW]] ^(<dt>[SQLITE_OPEN_NOFOLLOW]</dt> * <dd>The database filename is not allowed to contain a symbolic link</dd> * </dl>)^ * * If the 3rd parameter to sqlite3_open_v2() is not one of the * required combinations shown above optionally combined with other * [SQLITE_OPEN_READONLY | SQLITE_OPEN_* bits] * then the behavior is undefined. Historic versions of SQLite * have silently ignored surplus bits in the flags parameter to * sqlite3_open_v2(), however that behavior might not be carried through * into future versions of SQLite and so applications should not rely * upon it. Note in particular that the SQLITE_OPEN_EXCLUSIVE flag is a no-op * for sqlite3_open_v2(). The SQLITE_OPEN_EXCLUSIVE does *not* cause * the open to fail if the database already exists. The SQLITE_OPEN_EXCLUSIVE * flag is intended for use by the [sqlite3_vfs|VFS interface] only, and not * by sqlite3_open_v2(). * * ^The fourth parameter to sqlite3_open_v2() is the name of the * [sqlite3_vfs] object that defines the operating system interface that * the new database connection should use. ^If the fourth parameter is * a NULL pointer then the default [sqlite3_vfs] object is used. * * ^If the filename is ":memory:", then a private, temporary in-memory database * is created for the connection. ^This in-memory database will vanish when * the database connection is closed. Future versions of SQLite might * make use of additional special filenames that begin with the ":" character. * It is recommended that when a database filename actually does begin with * a ":" character you should prefix the filename with a pathname such as * "./" to avoid ambiguity. * * ^If the filename is an empty string, then a private, temporary * on-disk database will be created. ^This private database will be * automatically deleted as soon as the database connection is closed. * * [[URI filenames in sqlite3_open()]] <h3>URI Filenames</h3> * * ^If [URI filename] interpretation is enabled, and the filename argument * begins with "file:", then the filename is interpreted as a URI. ^URI * filename interpretation is enabled if the [SQLITE_OPEN_URI] flag is * set in the third argument to sqlite3_open_v2(), or if it has * been enabled globally using the [SQLITE_CONFIG_URI] option with the * [sqlite3_config()] method or by the [SQLITE_USE_URI] compile-time option. * URI filename interpretation is turned off * by default, but future releases of SQLite might enable URI filename * interpretation by default. See "[URI filenames]" for additional * information. * * URI filenames are parsed according to RFC 3986. ^If the URI contains an * authority, then it must be either an empty string or the string * "localhost". ^If the authority is not an empty string or "localhost", an * error is returned to the caller. ^The fragment component of a URI, if * present, is ignored. * * ^SQLite uses the path component of the URI as the name of the disk file * which contains the database. ^If the path begins with a '/' character, * then it is interpreted as an absolute path. ^If the path does not begin * with a '/' (meaning that the authority section is omitted from the URI) * then the path is interpreted as a relative path. * ^(On windows, the first component of an absolute path * is a drive specification (e.g. "C:").)^ * * [[core URI query parameters]] * The query component of a URI may contain parameters that are interpreted * either by SQLite itself, or by a [VFS | custom VFS implementation]. * SQLite and its built-in [VFSes] interpret the * following query parameters: * * <ul> * <li> vfs : ^The "vfs" parameter may be used to specify the name of * a VFS object that provides the operating system interface that should * be used to access the database file on disk. ^If this option is set to * an empty string the default VFS object is used. ^Specifying an unknown * VFS is an error. ^If sqlite3_open_v2() is used and the vfs option is * present, then the VFS specified by the option takes precedence over * the value passed as the fourth parameter to sqlite3_open_v2(). * * <li> mode : ^(The mode parameter may be set to either "ro", "rw", * "rwc", or "memory". Attempting to set it to any other value is * an error)^. * ^If "ro" is specified, then the database is opened for read-only * access, just as if the [SQLITE_OPEN_READONLY] flag had been set in the * third argument to sqlite3_open_v2(). ^If the mode option is set to * "rw", then the database is opened for read-write (but not create) * access, as if SQLITE_OPEN_READWRITE (but not SQLITE_OPEN_CREATE) had * been set. ^Value "rwc" is equivalent to setting both * SQLITE_OPEN_READWRITE and SQLITE_OPEN_CREATE. ^If the mode option is * set to "memory" then a pure [in-memory database] that never reads * or writes from disk is used. ^It is an error to specify a value for * the mode parameter that is less restrictive than that specified by * the flags passed in the third parameter to sqlite3_open_v2(). * * <li> cache : ^The cache parameter may be set to either "shared" or * "private". ^Setting it to "shared" is equivalent to setting the * SQLITE_OPEN_SHAREDCACHE bit in the flags argument passed to * sqlite3_open_v2(). ^Setting the cache parameter to "private" is * equivalent to setting the SQLITE_OPEN_PRIVATECACHE bit. * ^If sqlite3_open_v2() is used and the "cache" parameter is present in * a URI filename, its value overrides any behavior requested by setting * SQLITE_OPEN_PRIVATECACHE or SQLITE_OPEN_SHAREDCACHE flag. * * <li> psow : ^The psow parameter indicates whether or not the * [powersafe overwrite] property does or does not apply to the * storage media on which the database file resides. * * <li> nolock : ^The nolock parameter is a boolean query parameter * which if set disables file locking in rollback journal modes. This * is useful for accessing a database on a filesystem that does not * support locking. Caution: Database corruption might result if two * or more processes write to the same database and any one of those * processes uses nolock=1. * * <li> immutable : ^The immutable parameter is a boolean query * parameter that indicates that the database file is stored on * read-only media. ^When immutable is set, SQLite assumes that the * database file cannot be changed, even by a process with higher * privilege, and so the database is opened read-only and all locking * and change detection is disabled. Caution: Setting the immutable * property on a database file that does in fact change can result * in incorrect query results and/or [SQLITE_CORRUPT] errors. * See also: [SQLITE_IOCAP_IMMUTABLE]. * * </ul> * * ^Specifying an unknown parameter in the query component of a URI is not an * error. Future versions of SQLite might understand additional query * parameters. See "[query parameters with special meaning to SQLite]" for * additional information. * * [[URI filename examples]] <h3>URI filename examples</h3> * * <table border="1" align=center cellpadding=5> * <tr><th> URI filenames <th> Results * <tr><td> file:data.db <td> * Open the file "data.db" in the current directory. * <tr><td> file:/home/fred/data.db * file:///home/fred/data.db * file://localhost/home/fred/data.db <td> * Open the database file "/home/fred/data.db". * <tr><td> file://darkstar/home/fred/data.db <td> * An error. "darkstar" is not a recognized authority. * <tr><td style="white-space:nowrap"> * file:///C:/Documents%20and%20Settings/fred/Desktop/data.db * <td> Windows only: Open the file "data.db" on fred's desktop on drive * C:. Note that the %20 escaping in this example is not strictly * necessary - space characters can be used literally * in URI filenames. * <tr><td> file:data.db?mode=ro&cache=private <td> * Open file "data.db" in the current directory for read-only access. * Regardless of whether or not shared-cache mode is enabled by * default, use a private cache. * <tr><td> file:/home/fred/data.db?vfs=unix-dotfile <td> * Open file "/home/fred/data.db". Use the special VFS "unix-dotfile" * that uses dot-files in place of posix advisory locking. * <tr><td> file:data.db?mode=readonly <td> * An error. "readonly" is not a valid option for the "mode" parameter. * Use "ro" instead: "file:data.db?mode=ro". * </table> * * ^URI hexadecimal escape sequences (%HH) are supported within the path and * query components of a URI. A hexadecimal escape sequence consists of a * percent sign - "%" - followed by exactly two hexadecimal digits * specifying an octet value. ^Before the path or query components of a * URI filename are interpreted, they are encoded using UTF-8 and all * hexadecimal escape sequences replaced by a single byte containing the * corresponding octet. If this process generates an invalid UTF-8 encoding, * the results are undefined. * * Note to Windows users: The encoding used for the filename argument * of sqlite3_open() and sqlite3_open_v2() must be UTF-8, not whatever * codepage is currently defined. Filenames containing international * characters must be converted to UTF-8 prior to passing them into * sqlite3_open() or sqlite3_open_v2(). * * Note to Windows Runtime users: The temporary directory must be set * prior to calling sqlite3_open() or sqlite3_open_v2(). Otherwise, various * features that require the use of temporary files may fail. * * See also: [sqlite3_temp_directory]

* Open a new database handle.

**Native result:** `int`.

**Call shape [`sqlite3_open`](../db.lm2#L25002):**

```lm2
db\sql\sqlite3\open(input_filename input_ppDb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192101) · [sqlite3.h:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3750) · [sqlite3.h:4028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4028) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f3f4e2577c4c258b"></a>
## `sqlite3_open16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_void_ptr` | Database filename (UTF-16) |
| `ppDb` | `@@sqlite3` | [out] SQLite db handle |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_open16 ( const void * filename , sqlite3 * * ppDb )
```

* Open a new database handle.

**Native result:** `int`.

**Call shape [`sqlite3_open16`](../db.lm2#L25044):**

```lm2
db\sql\sqlite3\open16(input_filename input_ppDb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192121) · [sqlite3.h:4032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4032) · [sqlite3.c:4354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4354) · [sqlite3.c:4355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4355)


<a id="method-capi_bfa0ea99e1c243fe"></a>
## `sqlite3_open_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Database filename (UTF-8) |
| `ppDb` | `@@sqlite3` | [out] SQLite db handle |
| `flags` | `int` | Flags |
| `zVfs` | `const_char_ptr` | Name of VFS module to use |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_open_v2 ( const char * filename , sqlite3 * * ppDb , int flags , const char * zVfs )
```

**Native result:** `int`.

**Call shape [`sqlite3_open_v2`](../db.lm2#L25018):**

```lm2
db\sql\sqlite3\open_v2(input_filename input_ppDb input_flags input_zVfs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4036) · [sqlite3.c:4358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4358) · [sqlite3.c:4360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4360) · [sqlite3.c:4359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4359) · [sqlite3.c:4361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4361)


<a id="method-capi_ce974760397ae970"></a>
## `sqlite3_os_end`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_os_end ( void )
```

* Shutdown the operating system interface. * * Some operating systems might need to do some cleanup in this routine, * to release dynamically allocated objects. But not on unix. * This routine is a no-op for unix.

**Native result:** `int`.

**Call shape [`sqlite3_os_end`](../db.lm2#L28649):**

```lm2
db\sql\sqlite3\os_end()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:49228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L49228) · [sqlite3.h:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1692)


<a id="method-capi_d87f4e49e3926c30"></a>
## `sqlite3_os_init`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_os_init ( void )
```

**Native result:** `int`.

**Call shape [`sqlite3_os_init`](../db.lm2#L28654):**

```lm2
db\sql\sqlite3\os_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.h:1691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1691)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc94764d6cfe1520"></a>
## `sqlite3_overload_function`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zFuncName` | `const_char_ptr` | — |
| `nArg` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_overload_function ( sqlite3 * , const char * zFuncName , int nArg )
```

* CAPI3REF: Overload A Function For A Virtual Table * METHOD: sqlite3 * * ^(Virtual tables can provide alternative implementations of functions * using the [xFindFunction] method of the [virtual table module]. * But global versions of those functions * must exist in order to be overloaded.)^ * * ^(This API makes sure a global version of a function with a particular * name and number of parameters exists. If no such function exists * before this API is called, a new function is created.)^ ^The implementation * of the new function always causes an exception to be thrown. So * the new function is not good for anything by itself. Its only * purpose is to be a placeholder function that can be overloaded * by a [virtual table].

* Declare that a function has been overloaded by a virtual table.
*
* If the function already exists as a regular global function, then
* this routine is a no-op.  If the function does not exist, then create
* a new one that always throws a run-time error.
*
* When virtual tables intend to provide an overloaded function, they
* should call this routine to make sure the global function exists.
* A global function must exist in order for name resolution to work
* properly.

**Native result:** `int`.

**Call shape [`sqlite3_overload_function`](../db.lm2#L25897):**

```lm2
db\sql\sqlite3\overload_function(input_arg1 input_zFuncName input_nArg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190597) · [sqlite3.h:8104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8104) · [sqlite3.h:8121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8121) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_c53574f474aa4a74"></a>
## `sqlite3_prepare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Database handle. |
| `zSql` | `const_char_ptr` | UTF-8 encoded SQL statement. |
| `nByte` | `int` | Length of zSql in bytes. |
| `ppStmt` | `@@sqlite3_stmt` | [out] A pointer to the prepared statement |
| `pzTail` | `const_char_ptr_ptr` | [out] End of parsed string |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_prepare ( sqlite3 * db , const char * zSql , int nByte , sqlite3_stmt * * ppStmt , const char * * pzTail )
```

* CAPI3REF: Compiling An SQL Statement * KEYWORDS: {SQL statement compiler} * METHOD: sqlite3 * CONSTRUCTOR: sqlite3_stmt * * To execute an SQL statement, it must first be compiled into a byte-code * program using one of these routines. Or, in other words, these routines * are constructors for the [prepared statement] object. * * The preferred routine to use is [sqlite3_prepare_v2()]. The * [sqlite3_prepare()] interface is legacy and should be avoided. * [sqlite3_prepare_v3()] has an extra * [SQLITE_PREPARE_FROM_DDL|"prepFlags" option] that is sometimes * needed for special purpose or to pass along security restrictions. * * The use of the UTF-8 interfaces is preferred, as SQLite currently * does all parsing using UTF-8. The UTF-16 interfaces are provided * as a convenience. The UTF-16 interfaces work by converting the * input text into UTF-8, then invoking the corresponding UTF-8 interface. * * The first argument, "db", is a [database connection] obtained from a * prior successful call to [sqlite3_open()], [sqlite3_open_v2()] or * [sqlite3_open16()]. The database connection must not have been closed. * * The second argument, "zSql", is the statement to be compiled, encoded * as either UTF-8 or UTF-16. The sqlite3_prepare(), sqlite3_prepare_v2(), * and sqlite3_prepare_v3() * interfaces use UTF-8, and sqlite3_prepare16(), sqlite3_prepare16_v2(), * and sqlite3_prepare16_v3() use UTF-16. * * ^If the nByte argument is negative, then zSql is read up to the * first zero terminator. ^If nByte is positive, then it is the maximum * number of bytes read from zSql. When nByte is positive, zSql is read * up to the first zero terminator or until the nByte bytes have been read, * whichever comes first. ^If nByte is zero, then no prepared * statement is generated. * If the caller knows that the supplied string is nul-terminated, then * there is a small performance advantage to passing an nByte parameter that * is the number of bytes in the input string <i>including</i> * the nul-terminator. * Note that nByte measures the length of the input in bytes, not * characters, even for the UTF-16 interfaces. * For the sqlite3_prepare16() and sqlite3_prepare16_v2() interfaces, * the nByte value must be even or undefined behavior can result. * * ^If pzTail is not NULL then *pzTail is made to point to the first byte * past the end of the first SQL statement in zSql. These routines only * compile the first statement in zSql, so *pzTail is left pointing to * what remains uncompiled. * * ^*ppStmt is left pointing to a compiled [prepared statement] that can be * executed using [sqlite3_step()]. ^If there is an error, *ppStmt is set * to NULL. ^If the input text contains no SQL (if the input is an empty * string or a comment) then *ppStmt is set to NULL. * The calling procedure is responsible for deleting the compiled * SQL statement using [sqlite3_finalize()] after it has finished with it. * ppStmt may not be NULL. * * ^On success, the sqlite3_prepare() family of routines return [SQLITE_OK]; * otherwise an [error code] is returned. * * The sqlite3_prepare_v2(), sqlite3_prepare_v3(), sqlite3_prepare16_v2(), * and sqlite3_prepare16_v3() interfaces are recommended for all new programs. * The older interfaces (sqlite3_prepare() and sqlite3_prepare16()) * are retained for backwards compatibility, but their use is discouraged. * ^In the "vX" interfaces, the prepared statement * that is returned (the [sqlite3_stmt] object) contains a copy of the * original SQL text. This causes the [sqlite3_step()] interface to * behave differently in three ways: * * <ol> * <li> * ^If the database schema changes, instead of returning [SQLITE_SCHEMA] as it * always used to do, [sqlite3_step()] will automatically recompile the SQL * statement and try to run it again. As many as [SQLITE_MAX_SCHEMA_RETRY] * retries will occur before sqlite3_step() gives up and returns an error. * </li> * * <li> * ^When an error occurs, [sqlite3_step()] will return one of the detailed * [error codes] or [extended error codes]. ^The legacy behavior was that * [sqlite3_step()] would only return a generic [SQLITE_ERROR] result code * and the application would have to make a second call to [sqlite3_reset()] * in order to find the underlying cause of the problem. With the "v2" prepare * interfaces, the underlying reason for the error is returned immediately. * </li> * * <li> * ^If the specific value bound to a [parameter | host parameter] in the * WHERE clause might influence the choice of query plan for a statement, * then the statement will be automatically recompiled, as if there had been * a schema change, on the first [sqlite3_step()] call following any change * to the [sqlite3_bind_text | bindings] of that [parameter]. * ^The specific value of a WHERE-clause [parameter] might influence the * choice of query plan if the parameter is the left-hand side of a [LIKE] * or [GLOB] operator or if the parameter is compared to an indexed column * and the [SQLITE_ENABLE_STAT4] compile-time option is enabled. * </li> * </ol> * * ^sqlite3_prepare_v3() differs from sqlite3_prepare_v2() only in having * the extra prepFlags parameter, which is a bit array consisting of zero or * more of the [SQLITE_PREPARE_PERSISTENT|SQLITE_PREPARE_*] flags. ^The * sqlite3_prepare_v2() interface works exactly the same as * sqlite3_prepare_v3() with a zero prepFlags parameter.

**Native result:** `int`.

**Call shape [`sqlite3_prepare`](../db.lm2#L26092):**

```lm2
db\sql\sqlite3\prepare(input_db input_zSql input_nByte input_ppStmt input_pzTail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4537) · [sqlite3.h:4644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4644) · [sqlite3.c:149377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149377) · [sqlite3.c:149379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149379) · [sqlite3.c:149380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149380) · [sqlite3.c:149381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149381) · [sqlite3.c:149378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L149378)


<a id="method-capi_82c2148ebd0bdb9f"></a>
## `sqlite3_prepare16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Database handle |
| `zSql` | `const_void_ptr` | SQL statement, UTF-16 encoded |
| `nByte` | `int` | Maximum length of zSql in bytes. |
| `ppStmt` | `@@sqlite3_stmt` | [out] Statement handle |
| `pzTail` | `const_void_ptr_ptr` | [out] Pointer to unused portion of zSql |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_prepare16 ( sqlite3 * db , const void * zSql , int nByte , sqlite3_stmt * * ppStmt , const void * * pzTail )
```

**Native result:** `int`.

**Call shape [`sqlite3_prepare16`](../db.lm2#L26456):**

```lm2
db\sql\sqlite3\prepare16(input_db input_zSql input_nByte input_ppStmt input_pzTail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4666) · [sqlite3.c:4988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4988) · [sqlite3.c:4990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4990) · [sqlite3.c:4991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4991) · [sqlite3.c:4992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4992) · [sqlite3.c:4989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4989)


<a id="method-capi_a0f38d1799dc3709"></a>
## `sqlite3_prepare16_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Database handle |
| `zSql` | `const_void_ptr` | SQL statement, UTF-16 encoded |
| `nByte` | `int` | Maximum length of zSql in bytes. |
| `ppStmt` | `@@sqlite3_stmt` | [out] Statement handle |
| `pzTail` | `const_void_ptr_ptr` | [out] Pointer to unused portion of zSql |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_prepare16_v2 ( sqlite3 * db , const void * zSql , int nByte , sqlite3_stmt * * ppStmt , const void * * pzTail )
```

**Native result:** `int`.

**Call shape [`sqlite3_prepare16_v2`](../db.lm2#L26465):**

```lm2
db\sql\sqlite3\prepare16_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4673) · [sqlite3.c:4995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4995) · [sqlite3.c:4997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4997) · [sqlite3.c:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4998) · [sqlite3.c:4999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4999) · [sqlite3.c:4996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4996)


<a id="method-capi_504403d036672ca8"></a>
## `sqlite3_prepare16_v3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Database handle |
| `zSql` | `const_void_ptr` | SQL statement, UTF-16 encoded |
| `nByte` | `int` | Maximum length of zSql in bytes. |
| `prepFlags` | `uint` | Zero or more SQLITE_PREPARE_ flags |
| `ppStmt` | `@@sqlite3_stmt` | [out] Statement handle |
| `pzTail` | `const_void_ptr_ptr` | [out] Pointer to unused portion of zSql |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_prepare16_v3 ( sqlite3 * db , const void * zSql , int nByte , unsigned int prepFlags , sqlite3_stmt * * ppStmt , const void * * pzTail )
```

**Native result:** `int`.

**Call shape [`sqlite3_prepare16_v3`](../db.lm2#L26485):**

```lm2
db\sql\sqlite3\prepare16_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4680) · [sqlite3.c:5002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5002) · [sqlite3.c:5004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5004) · [sqlite3.c:5006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5006) · [sqlite3.c:5005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5005) · [sqlite3.c:5007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5007) · [sqlite3.c:5003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5003)


<a id="method-capi_21c8419b9f214b37"></a>
## `sqlite3_prepare_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Database handle |
| `zSql` | `const_char_ptr` | SQL statement, UTF-8 encoded |
| `nByte` | `int` | Maximum length of zSql in bytes. |
| `ppStmt` | `@@sqlite3_stmt` | [out] Statement handle |
| `pzTail` | `const_char_ptr_ptr` | [out] Pointer to unused portion of zSql |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_prepare_v2 ( sqlite3 * db , const char * zSql , int nByte , sqlite3_stmt * * ppStmt , const char * * pzTail )
```

**Native result:** `int`.

**Call shape [`sqlite3_prepare_v2`](../db.lm2#L26101):**

```lm2
db\sql\sqlite3\prepare_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4651) · [sqlite3.c:4973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4973) · [sqlite3.c:4975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4975) · [sqlite3.c:4976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4976) · [sqlite3.c:4977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4977) · [sqlite3.c:4974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4974)


<a id="method-capi_807b9b2c6ae18481"></a>
## `sqlite3_prepare_v3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Database handle |
| `zSql` | `const_char_ptr` | SQL statement, UTF-8 encoded |
| `nByte` | `int` | Maximum length of zSql in bytes. |
| `prepFlags` | `uint` | Zero or more SQLITE_PREPARE_ flags |
| `ppStmt` | `@@sqlite3_stmt` | [out] Statement handle |
| `pzTail` | `const_char_ptr_ptr` | [out] Pointer to unused portion of zSql |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_prepare_v3 ( sqlite3 * db , const char * zSql , int nByte , unsigned int prepFlags , sqlite3_stmt * * ppStmt , const char * * pzTail )
```

**Native result:** `int`.

**Call shape [`sqlite3_prepare_v3`](../db.lm2#L26121):**

```lm2
db\sql\sqlite3\prepare_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4658) · [sqlite3.c:4980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4980) · [sqlite3.c:4982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4982) · [sqlite3.c:4984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4984) · [sqlite3.c:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4983) · [sqlite3.c:4985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4985) · [sqlite3.c:4981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4981)


<a id="method-capi_ddfbf9f3d5b9cbc2"></a>
## `sqlite3_preupdate_blobwrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_preupdate_blobwrite ( sqlite3 * )
```

* This function is designed to be called from within a pre-update callback * only.

**Native result:** `int`.

**Call shape [`sqlite3_preupdate_blobwrite`](../db.lm2#L28868):**

```lm2
db\sql\sqlite3\preupdate_blobwrite(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95702) · [sqlite3.h:11004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11004) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_506c032abb7f761c"></a>
## `sqlite3_preupdate_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_preupdate_count ( sqlite3 * )
```

* This function is called from within a pre-update callback to retrieve * the number of columns in the row being updated, deleted or inserted.

**Native result:** `int`.

**Call shape [`sqlite3_preupdate_count`](../db.lm2#L28876):**

```lm2
db\sql\sqlite3\preupdate_count(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95663) · [sqlite3.h:11001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11001) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_f6fce9a960dab316"></a>
## `sqlite3_preupdate_depth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_preupdate_depth ( sqlite3 * )
```

* This function is designed to be called from within a pre-update callback * only. It returns zero if the change that caused the callback was made * immediately by a user SQL statement. Or, if the change was made by a * trigger program, it returns the number of trigger programs currently * on the stack (1 for a top-level trigger, 2 for a trigger fired by a * top-level trigger etc.). * * For the purposes of the previous paragraph, a foreign key CASCADE, SET NULL * or SET DEFAULT action is considered a trigger.

**Native result:** `int`.

**Call shape [`sqlite3_preupdate_depth`](../db.lm2#L28886):**

```lm2
db\sql\sqlite3\preupdate_depth(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95679) · [sqlite3.h:11002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11002) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_57b3f46da3dc78fe"></a>
## `sqlite3_preupdate_hook`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `xPreUpdate` | `sqlite3_preupdate_hook_xPreUpdate_callback` | — |
| `arg3` | `@` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_preupdate_hook ( sqlite3 * db , void ( * xPreUpdate ) ( void * pCtx , sqlite3 * db , int op , char const * zDb , char const * zName , sqlite3_int64 iKey1 , sqlite3_int64 iKey2 ) , void * )
```

* CAPI3REF: The pre-update hook. * METHOD: sqlite3 * * ^These interfaces are only available if SQLite is compiled using the * [SQLITE_ENABLE_PREUPDATE_HOOK] compile-time option. * * ^The [sqlite3_preupdate_hook()] interface registers a callback function * that is invoked prior to each [INSERT], [UPDATE], and [DELETE] operation * on a database table. * ^At most one preupdate hook may be registered at a time on a single * [database connection]; each call to [sqlite3_preupdate_hook()] overrides * the previous setting. * ^The preupdate hook is disabled by invoking [sqlite3_preupdate_hook()] * with a NULL pointer as the second parameter. * ^The third parameter to [sqlite3_preupdate_hook()] is passed through as * the first parameter to callbacks. * * ^The preupdate hook only fires for changes to real database tables; the * preupdate hook is not invoked for changes to [virtual tables] or to * system tables like sqlite_sequence or sqlite_stat1. * * ^The second parameter to the preupdate callback is a pointer to * the [database connection] that registered the preupdate hook. * ^The third parameter to the preupdate callback is one of the constants * [SQLITE_INSERT], [SQLITE_DELETE], or [SQLITE_UPDATE] to identify the * kind of update operation that is about to occur. * ^(The fourth parameter to the preupdate callback is the name of the * database within the database connection that is being modified. This * will be "main" for the main database or "temp" for TEMP tables or * the name given after the AS keyword in the [ATTACH] statement for attached * databases.)^ * ^The fifth parameter to the preupdate callback is the name of the * table that is being modified. * * For an UPDATE or DELETE operation on a [rowid table], the sixth * parameter passed to the preupdate callback is the initial [rowid] of the * row being modified or deleted. For an INSERT operation on a rowid table, * or any operation on a WITHOUT ROWID table, the value of the sixth * parameter is undefined. For an INSERT or UPDATE on a rowid table the * seventh parameter is the final rowid value of the row being inserted * or updated. The value of the seventh parameter passed to the callback * function is not defined for operations on WITHOUT ROWID tables, or for * DELETE operations on rowid tables. * * ^The sqlite3_preupdate_hook(D,C,P) function returns the P argument from * the previous call on the same [database connection] D, or NULL for * the first call on D. * * The [sqlite3_preupdate_old()], [sqlite3_preupdate_new()], * [sqlite3_preupdate_count()], and [sqlite3_preupdate_depth()] interfaces * provide additional information about a preupdate event. These routines * may only be called from within a preupdate callback. Invoking any of * these routines from outside of a preupdate callback or with a * [database connection] pointer that is different from the one supplied * to the preupdate callback results in undefined and probably undesirable * behavior. * * ^The [sqlite3_preupdate_count(D)] interface returns the number of columns * in the row that is being inserted, updated, or deleted. * * ^The [sqlite3_preupdate_old(D,N,P)] interface writes into P a pointer to * a [protected sqlite3_value] that contains the value of the Nth column of * the table row before it is updated. The N parameter must be between 0 * and one less than the number of columns or the behavior will be * undefined. This must only be used within SQLITE_UPDATE and SQLITE_DELETE * preupdate callbacks; if it is used by an SQLITE_INSERT callback then the * behavior is undefined. The [sqlite3_value] that P points to * will be destroyed when the preupdate callback returns. * * ^The [sqlite3_preupdate_new(D,N,P)] interface writes into P a pointer to * a [protected sqlite3_value] that contains the value of the Nth column of * the table row after it is updated. The N parameter must be between 0 * and one less than the number of columns or the behavior will be * undefined. This must only be used within SQLITE_INSERT and SQLITE_UPDATE * preupdate callbacks; if it is used by an SQLITE_DELETE callback then the * behavior is undefined. The [sqlite3_value] that P points to * will be destroyed when the preupdate callback returns. * * ^The [sqlite3_preupdate_depth(D)] interface returns 0 if the preupdate * callback was invoked as a result of a direct insert, update, or delete * operation; or 1 for inserts, updates, or deletes invoked by top-level * triggers; or 2 for changes resulting from triggers called by top-level * triggers; and so forth. * * When the [sqlite3_blob_write()] API is used to update a blob column, * the pre-update hook is invoked with SQLITE_DELETE, because * the new values are not yet available. In this case, when a * callback made with op==SQLITE_DELETE is actually a write using the * sqlite3_blob_write() API, the [sqlite3_preupdate_blobwrite()] returns * the index of the column being written. In other cases, where the * pre-update hook is being invoked for some other reason, including a * regular DELETE, sqlite3_preupdate_blobwrite() returns -1. * * See also: [sqlite3_update_hook()]

**Native result:** `void *`.

**Call shape [`sqlite3_preupdate_hook`](../db.lm2#L27528):**

```lm2
db\sql\sqlite3\preupdate_hook(input_db input_xPreUpdate input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:10890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10890) · [sqlite3.h:10987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10987) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_82bcf2d104be1615"></a>
## `sqlite3_preupdate_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `int` | — |
| `arg3` | `@@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_preupdate_new ( sqlite3 * , int , sqlite3_value * * )
```

* This function is called from within a pre-update callback to retrieve * a field of the row currently being updated or inserted.

**Native result:** `int`.

**Call shape [`sqlite3_preupdate_new`](../db.lm2#L27111):**

```lm2
db\sql\sqlite3\preupdate_new(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95718) · [sqlite3.h:11003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11003) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_5732b4aad6daf597"></a>
## `sqlite3_preupdate_old`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `int` | — |
| `arg3` | `@@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_preupdate_old ( sqlite3 * , int , sqlite3_value * * )
```

* This function is called from within a pre-update callback to retrieve * a field of the row currently being updated or deleted.

**Native result:** `int`.

**Call shape [`sqlite3_preupdate_old`](../db.lm2#L27122):**

```lm2
db\sql\sqlite3\preupdate_old(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95558) · [sqlite3.h:11000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11000) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_145a7bd014926cf6"></a>
## `sqlite3_profile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `xProfile` | `sqlite3_profile_xProfile_callback` | — |
| `arg3` | `@` | — |

**LMX result type:** `@`.

```c
SQLITE_API SQLITE_DEPRECATED void * sqlite3_profile ( sqlite3 * , void ( * xProfile ) ( void * , const char * , sqlite3_uint64 ) , void * )
```

**Native result:** `void *`.

**Call shape [`sqlite3_profile`](../db.lm2#L27543):**

```lm2
db\sql\sqlite3\profile(input_arg1 input_xProfile input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:3611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3611) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_1dcf9b2523cf7046"></a>
## `sqlite3_progress_handler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `int` | — |
| `arg3` | `sqlite3_progress_handler_arg3_callback` | — |
| `arg4` | `@` | — |

```c
SQLITE_API void sqlite3_progress_handler ( sqlite3 * , int , int ( * ) ( void * ) , void * )
```

* CAPI3REF: Query Progress Callbacks * METHOD: sqlite3 * * ^The sqlite3_progress_handler(D,N,X,P) interface causes the callback * function X to be invoked periodically during long running calls to * [sqlite3_step()] and [sqlite3_prepare()] and similar for * database connection D. An example use for this * interface is to keep a GUI updated during a large query. * * ^The parameter P is passed through as the only parameter to the * callback function X. ^The parameter N is the approximate number of * [virtual machine instructions] that are evaluated between successive * invocations of the callback X. ^If N is less than one then the progress * handler is disabled. * * ^Only a single progress handler may be defined at one time per * [database connection]; setting a new progress handler cancels the * old one. ^Setting parameter X to NULL disables the progress handler. * ^The progress handler is also disabled by setting N to a value less * than 1. * * ^If the progress callback returns non-zero, the operation is * interrupted. This feature can be used to implement a * "Cancel" button on a GUI progress dialog box. * * The progress handler callback must not do anything that will modify * the database connection that invoked the progress handler. * Note that [sqlite3_prepare_v2()] and [sqlite3_step()] both modify their * database connections for the meaning of "modify" in this paragraph. * * The progress handler callback would originally only be invoked from the * bytecode engine. It still might be invoked during [sqlite3_prepare()] * and similar because those routines might force a reparse of the schema * which involves running the bytecode engine. However, beginning with * SQLite version 3.41.0, the progress handler callback might also be * invoked directly from [sqlite3_prepare()] while analyzing and generating * code for complex queries.

* This routine sets the progress callback for an Sqlite database to the
* given callback function with the given argument. The progress callback will
* be invoked every nOps opcodes.

**Native result:** `void`.

**Call shape [`sqlite3_progress_handler`](../db.lm2#L27160):**

```lm2
db\sql\sqlite3\progress_handler(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190191) · [sqlite3.h:3709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3709) · [sqlite3.h:3748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3748) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_94e8ae985ba712ca"></a>
## `sqlite3_randomness`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | — |
| `P` | `@` | — |

```c
SQLITE_API void sqlite3_randomness ( int N , void * P )
```

* CAPI3REF: Pseudo-Random Number Generator * * SQLite contains a high-quality pseudo-random number generator (PRNG) used to * select random [ROWID | ROWIDs] when inserting new records into a table that * already uses the largest possible [ROWID]. The PRNG is also used for * the built-in random() and randomblob() SQL functions. This interface allows * applications to access the same PRNG for other purposes. * * ^A call to this routine stores N bytes of randomness into buffer P. * ^The P parameter can be a NULL pointer. * * ^If this routine has not been previously called or if the previous * call had N less than one or a NULL pointer for P, then the PRNG is * seeded using randomness obtained from the xRandomness method of * the default [sqlite3_vfs] object. * ^If the previous call to this routine had an N of 1 or more and a * non-NULL P then the pseudo-randomness is generated * internally and without recourse to the [sqlite3_vfs] xRandomness * method.

* Return N random bytes.

**Native result:** `void`.

**Call shape [`sqlite3_randomness`](../db.lm2#L25093):**

```lm2
db\sql\sqlite3\randomness(input_N input_P)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:35858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L35858) · [sqlite3.h:3367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3367) · [sqlite3.h:3388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3388)


<a id="method-capi_5f9bd8c04dbb2111"></a>
## `sqlite3_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |
| `arg2` | `int` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_realloc ( void * , int )
```

* The public interface to sqlite3Realloc. Make sure that the memory * subsystem is initialized prior to invoking sqliteRealloc.

**Native result:** `void *`.

**Call shape [`sqlite3_realloc`](../db.lm2#L25202):**

```lm2
db\sql\sqlite3\realloc(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:32384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32384) · [sqlite3.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3336)


<a id="method-capi_26a3861a95beba40"></a>
## `sqlite3_realloc64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | — |
| `arg2` | `sqlite3_uint64` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_realloc64 ( void * , sqlite3_uint64 )
```

**Native result:** `void *`.

**Call shape [`sqlite3_realloc64`](../db.lm2#L25214):**

```lm2
db\sql\sqlite3\realloc64(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:3337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3337)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6078821d134b391c"></a>
## `sqlite3_release_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_release_memory ( int )
```

* CAPI3REF: Attempt To Free Heap Memory * * ^The sqlite3_release_memory() interface attempts to free N bytes * of heap memory by deallocating non-essential memory allocations * held by the database library. Memory used to cache database * pages to improve performance is an example of non-essential memory. * ^sqlite3_release_memory() returns the number of bytes actually freed, * which might be more or less than the amount requested. * ^The sqlite3_release_memory() routine is a no-op returning zero * if SQLite is not compiled with [SQLITE_ENABLE_MEMORY_MANAGEMENT]. * * See also: [sqlite3_db_release_memory()]

* Attempt to release up to n bytes of non-essential memory currently
* held by SQLite. An example of non-essential memory is memory used to
* cache database pages that are not currently in use.

**Native result:** `int`.

**Call shape [`sqlite3_release_memory`](../db.lm2#L24865):**

```lm2
db\sql\sqlite3\release_memory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:31844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31844) · [sqlite3.h:7389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7389) · [sqlite3.h:7403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7403)


<a id="method-capi_6a126a5f3df0195c"></a>
## `sqlite3_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_reset ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Reset A Prepared Statement Object * METHOD: sqlite3_stmt * * The sqlite3_reset() function is called to reset a [prepared statement] * object back to its initial state, ready to be re-executed. * ^Any SQL statement variables that had values bound to them using * the [sqlite3_bind_blob | sqlite3_bind_*() API] retain their values. * Use [sqlite3_clear_bindings()] to reset the bindings. * * ^The [sqlite3_reset(S)] interface resets the [prepared statement] S * back to the beginning of its program. * * ^The return code from [sqlite3_reset(S)] indicates whether or not * the previous evaluation of prepared statement S completed successfully. * ^If [sqlite3_step(S)] has never before been called on S or if * [sqlite3_step(S)] has not been called since the previous call * to [sqlite3_reset(S)], then [sqlite3_reset(S)] will return * [SQLITE_OK]. * * ^If the most recent call to [sqlite3_step(S)] for the * [prepared statement] S indicated an error, then * [sqlite3_reset(S)] returns an appropriate [error code]. * ^The [sqlite3_reset(S)] interface might also return an [error code] * if there were no prior errors but the process of resetting * the prepared statement caused a new error. ^For example, if an * [INSERT] statement with a [RETURNING] clause is only stepped one time, * that one call to [sqlite3_step(S)] might return SQLITE_ROW but * the overall statement might still fail and the [sqlite3_reset(S)] call * might return SQLITE_BUSY if locking constraints prevent the * database change from committing. Therefore, it is important that * applications check the return code from [sqlite3_reset(S)] even if * no prior call to [sqlite3_step(S)] indicated a problem. * * ^The [sqlite3_reset(S)] interface does not change the values * of any [sqlite3_bind_blob|bindings] on the [prepared statement] S.

* Terminate the current execution of an SQL statement and reset it
* back to its starting state so that it can be reused. A success code from
* the prior execution is returned.
*
* This routine sets the error code and string returned by
* sqlite3_errcode(), sqlite3_errmsg() and sqlite3_errmsg16().

**Native result:** `int`.

**Call shape [`sqlite3_reset`](../db.lm2#L29467):**

```lm2
db\sql\sqlite3\reset(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93370) · [sqlite3.h:5668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5668) · [sqlite3.h:5705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5705) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_ecd28999897e73ab"></a>
## `sqlite3_reset_auto_extension`

### Arguments

No arguments.

```c
SQLITE_API void sqlite3_reset_auto_extension ( void )
```

* CAPI3REF: Reset Automatic Extension Loading * * ^This interface disables all automatic extensions previously * registered using [sqlite3_auto_extension()].

* Reset the automatic extension loading mechanism.

**Native result:** `void`.

**Call shape [`sqlite3_reset_auto_extension`](../db.lm2#L28693):**

```lm2
db\sql\sqlite3\reset_auto_extension()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:144587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144587) · [sqlite3.h:7707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7707) · [sqlite3.h:7713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7713)


<a id="method-capi_97b75aca47855b00"></a>
## `sqlite3_result_blob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_blob_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_blob ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )
```

* CAPI3REF: Setting The Result Of An SQL Function * METHOD: sqlite3_context * * These routines are used by the xFunc or xFinal callbacks that * implement SQL functions and aggregates. See * [sqlite3_create_function()] and [sqlite3_create_function16()] * for additional information. * * These functions work very much like the [parameter binding] family of * functions used to bind values to host parameters in prepared statements. * Refer to the [SQL parameter] documentation for additional information. * * ^The sqlite3_result_blob() interface sets the result from * an application-defined function to be the BLOB whose content is pointed * to by the second parameter and which is N bytes long where N is the * third parameter. * * ^The sqlite3_result_zeroblob(C,N) and sqlite3_result_zeroblob64(C,N) * interfaces set the result of the application-defined function to be * a BLOB containing all zero bytes and N bytes in size. The * zeroblob64(C,N) interface returns a [result code], which is normally * [SQLITE_OK] but might be some other value if the requested operation * could not be complete, for example if insufficient memory is available * or if the value of N is out of range. * * ^The sqlite3_result_double() interface sets the result from * an application-defined function to be a floating point value specified * by its 2nd argument. * * ^The sqlite3_result_error() and sqlite3_result_error16() functions * cause the implemented SQL function to throw an exception. * ^SQLite uses the string pointed to by the * 2nd parameter of sqlite3_result_error() or sqlite3_result_error16() * as the text of an error message. ^SQLite interprets the error * message string from sqlite3_result_error() as UTF-8. ^SQLite * interprets the string from sqlite3_result_error16() as UTF-16 using * the same [byte-order determination rules] as [sqlite3_bind_text16()]. * ^If the third parameter to sqlite3_result_error() * or sqlite3_result_error16() is negative then SQLite takes as the error * message all text up through the first zero character. * ^If the third parameter to sqlite3_result_error() or * sqlite3_result_error16() is non-negative then SQLite takes that many * bytes (not characters) from the 2nd parameter as the error message. * ^The sqlite3_result_error() and sqlite3_result_error16() * routines make a private copy of the error message text before * they return. Hence, the calling function can deallocate or * modify the text after they return without harm. * ^The sqlite3_result_error_code() function changes the error code * returned by SQLite as a result of an error in a function. ^By default, * the error code is SQLITE_ERROR. ^A subsequent call to sqlite3_result_error() * or sqlite3_result_error16() resets the error code to SQLITE_ERROR. * * ^The sqlite3_result_error_toobig() interface causes SQLite to throw an * error indicating that a string or BLOB is too long to represent. * * ^The sqlite3_result_error_nomem() interface causes SQLite to throw an * error indicating that a memory allocation failed. * * ^The sqlite3_result_int() interface sets the return value * of the application-defined function to be the 32-bit signed integer * value given in the 2nd argument. * ^The sqlite3_result_int64() interface sets the return value * of the application-defined function to be the 64-bit signed integer * value given in the 2nd argument. * * ^The sqlite3_result_null() interface sets the return value * of the application-defined function to be NULL. * * ^The sqlite3_result_text(), sqlite3_result_text16(), * sqlite3_result_text16le(), and sqlite3_result_text16be() interfaces * set the return value of the application-defined function to be * a text string which is represented as UTF-8, UTF-16 native byte order, * UTF-16 little endian, or UTF-16 big endian, respectively. * ^The sqlite3_result_text64(C,Z,N,D,E) interface sets the return value of an * application-defined function to be a text string in an encoding * specified the E parameter, which must be one * of [SQLITE_UTF8], [SQLITE_UTF8_ZT], [SQLITE_UTF16], [SQLITE_UTF16BE], * or [SQLITE_UTF16LE]. ^The special value [SQLITE_UTF8_ZT] means that * the result text is both UTF-8 and zero-terminated. In other words, * SQLITE_UTF8_ZT means that the Z array holds at least N+1 bytes and that * the Z[N] is zero. * ^SQLite takes the text result from the application from * the 2nd parameter of the sqlite3_result_text* interfaces. * ^If the 3rd parameter to any of the sqlite3_result_text* interfaces * other than sqlite3_result_text64() is negative, then SQLite computes * the string length itself by searching the 2nd parameter for the first * zero character. * ^If the 3rd parameter to the sqlite3_result_text* interfaces * is non-negative, then as many bytes (not characters) of the text * pointed to by the 2nd parameter are taken as the application-defined * function result. If the 3rd parameter is non-negative, then it * must be the byte offset into the string where the NUL terminator would * appear if the string were NUL terminated. If any NUL characters occur * in the string at a byte offset that is less than the value of the 3rd * parameter, then the resulting string will contain embedded NULs and the * result of expressions operating on strings with embedded NULs is undefined. * ^If the 4th parameter to the sqlite3_result_text* interfaces * or sqlite3_result_blob is a non-NULL pointer, then SQLite calls that * function as the destructor on the text or BLOB result when it has * finished using that result. * ^If the 4th parameter to the sqlite3_result_text* interfaces or to * sqlite3_result_blob is the special constant SQLITE_STATIC, then SQLite * assumes that the text or BLOB result is in constant space and does not * copy the content of the parameter nor call a destructor on the content * when it has finished using that result. * ^If the 4th parameter to the sqlite3_result_text* interfaces * or sqlite3_result_blob is the special constant SQLITE_TRANSIENT * then SQLite makes a copy of the result into space obtained * from [sqlite3_malloc()] before it returns. * * ^For the sqlite3_result_text16(), sqlite3_result_text16le(), and * sqlite3_result_text16be() routines, and for sqlite3_result_text64() * when the encoding is not UTF8, if the input UTF16 begins with a * byte-order mark (BOM, U+FEFF) then the BOM is removed from the * string and the rest of the string is interpreted according to the * byte-order specified by the BOM. ^The byte-order specified by * the BOM at the beginning of the text overrides the byte-order * specified by the interface procedure. ^So, for example, if * sqlite3_result_text16le() is invoked with text that begins * with bytes 0xfe, 0xff (a big-endian byte-order mark) then the * first two bytes of input are skipped and the remaining input * is interpreted as UTF16BE text. * * ^For UTF16 input text to the sqlite3_result_text16(), * sqlite3_result_text16be(), sqlite3_result_text16le(), and * sqlite3_result_text64() routines, if the text contains invalid * UTF16 characters, the invalid characters might be converted * into the unicode replacement character, U+FFFD. * * ^The sqlite3_result_value() interface sets the result of * the application-defined function to be a copy of the * [unprotected sqlite3_value] object specified by the 2nd parameter. ^The * sqlite3_result_value() interface makes a copy of the [sqlite3_value] * so that the [sqlite3_value] specified in the parameter may change or * be deallocated after sqlite3_result_value() returns without harm. * ^A [protected sqlite3_value] object may always be used where an * [unprotected sqlite3_value] object is required, so either * kind of [sqlite3_value] object can be used with this interface. * * ^The sqlite3_result_pointer(C,P,T,D) interface sets the result to an * SQL NULL value, just like [sqlite3_result_null(C)], except that it * also associates the host-language pointer P or type T with that * NULL value such that the pointer can be retrieved within an * [application-defined SQL function] using [sqlite3_value_pointer()]. * ^If the D parameter is not NULL, then it is a pointer to a destructor * for the P parameter. ^SQLite invokes D with P as its only argument * when SQLite is finished with P. The T parameter should be a static * string and preferably a string literal. The sqlite3_result_pointer() * routine is part of the [pointer passing interface] added for SQLite 3.20.0. * * If these routines are called from within a different thread * than the one containing the application-defined function that received * the [sqlite3_context] pointer, the results are undefined.

**Native result:** `void`.

**Call shape [`sqlite3_result_blob`](../db.lm2#L26567):**

```lm2
db\sql\sqlite3\result_blob(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6481) · [sqlite3.h:6636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6636) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_c4dc7955837f23dd"></a>
## `sqlite3_result_blob64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `sqlite3_uint64` | — |
| `arg4` | `sqlite3_result_blob64_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_blob64 ( sqlite3_context * , const void * , sqlite3_uint64 , void ( * ) ( void * ) )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_blob64`](../db.lm2#L26631):**

```lm2
db\sql\sqlite3\result_blob64(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6637) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_e80c9462b33f7e85"></a>
## `sqlite3_result_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `double` | — |

```c
SQLITE_API void sqlite3_result_double ( sqlite3_context * , double )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_double`](../db.lm2#L26643):**

```lm2
db\sql\sqlite3\result_double(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6639) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_eb92d97ee242a7e3"></a>
## `sqlite3_result_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |

```c
SQLITE_API void sqlite3_result_error ( sqlite3_context * , const char * , int )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_error`](../db.lm2#L26499):**

```lm2
db\sql\sqlite3\result_error(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6640) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_815b51400445b5c3"></a>
## `sqlite3_result_error16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |

```c
SQLITE_API void sqlite3_result_error16 ( sqlite3_context * , const void * , int )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_error16`](../db.lm2#L26547):**

```lm2
db\sql\sqlite3\result_error16(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6641) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_91c316ac1b1f8588"></a>
## `sqlite3_result_error_code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `int` | — |

```c
SQLITE_API void sqlite3_result_error_code ( sqlite3_context * , int )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_error_code`](../db.lm2#L26671):**

```lm2
db\sql\sqlite3\result_error_code(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6644) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_e95fc2f7a48d9282"></a>
## `sqlite3_result_error_nomem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |

```c
SQLITE_API void sqlite3_result_error_nomem ( sqlite3_context * )
```

Cause the SQL function to raise an SQLITE_NOMEM error.

**Native result:** `void`.

**Call shape [`sqlite3_result_error_nomem`](../db.lm2#L29148):**

```lm2
db\sql\sqlite3\result_error_nomem(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93962) · [sqlite3.h:6643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6643) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_2b8baec4749031d4"></a>
## `sqlite3_result_error_toobig`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |

```c
SQLITE_API void sqlite3_result_error_toobig ( sqlite3_context * )
```

Cause the SQL function to raise an SQLITE_TOOBIG error.

**Native result:** `void`.

**Call shape [`sqlite3_result_error_toobig`](../db.lm2#L29155):**

```lm2
db\sql\sqlite3\result_error_toobig(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93951) · [sqlite3.h:6642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6642) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_d9f2317a210f83df"></a>
## `sqlite3_result_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `int` | — |

```c
SQLITE_API void sqlite3_result_int ( sqlite3_context * , int )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_int`](../db.lm2#L26678):**

```lm2
db\sql\sqlite3\result_int(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6645) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_eefb2f9a65d30cdd"></a>
## `sqlite3_result_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `sqlite3_int64` | — |

```c
SQLITE_API void sqlite3_result_int64 ( sqlite3_context * , sqlite3_int64 )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_int64`](../db.lm2#L26783):**

```lm2
db\sql\sqlite3\result_int64(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6646) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_fb631344c350c435"></a>
## `sqlite3_result_null`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |

```c
SQLITE_API void sqlite3_result_null ( sqlite3_context * )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_null`](../db.lm2#L29161):**

```lm2
db\sql\sqlite3\result_null(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6647) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_e1dbb4c8e0ebc9d5"></a>
## `sqlite3_result_pointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `@` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `sqlite3_result_pointer_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_pointer ( sqlite3_context * , void * , const char * , void ( * ) ( void * ) )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_pointer`](../db.lm2#L26741):**

```lm2
db\sql\sqlite3\result_pointer(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6655) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_60e6226144e2e614"></a>
## `sqlite3_result_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `@sqlite3_str` | — |
| `arg3` | `int` | — |

```c
SQLITE_API void sqlite3_result_str ( sqlite3_context * , sqlite3_str * , int )
```

* CAPI3REF: Return A Dynamic String From an SQL Function * * The [sqlite3_result_str(C,S,F)] interface causes the * [sqlite3_str|dynamic string] S to become the return value for the * application-defined function or virtual table that uses * [sqlite3_context] C. The F flag can be one of [SQLITE_COPY] * or [SQLITE_XFER] or [SQLITE_FINISH]. * * If the dynamic string is invalid or incomplete due to an out-of-memory * or string-too-large error, then this routine transfers that error * over to the SQL function. * * If the F argument is SQLITE_COPY, then a copy of the dynamic string * content is made and the dynamic string object is unchanged. * If the F argument is SQLITE_XFER, then ownership of the content * in the dynamic is transferred to the SQL function (via a pointer copy * rather than a string copy) and the dynamic string is reset to an * empty string. The SQLITE_FINISH value for F works like SQLITE_RESET * except that it also invokes the [sqlite3_str_free(S)] destructor * on the dynamic string object.

Make the return value of the SQL function or virtual table pCtx
* be the content of the sqlite3_str object pStr.  The eOwn flag
* determines ownership of the sqlite3_str object and its content.
*
*    eOwn             Ownership transfer
*    -------------    ------------------------------------------------
*
*    SQLITE_COPY      The SQL function returns a copy the sqlite3_str
*                     content and leaves the sqlite3_str object itself
*                     unchanged.
*
*    SQLITE_XFER      The content of the sqlite3_str is transferred to
*                     the SQL function and the SQL function takes
*                     responsibility for freeing that content when it is
*                     no longer needed.  The sqlite3_str object is reset
*                     to an empty string.
*
*    SQLITE_FINISH    Like SQLITE_XFER except that the pStr is also
*                     freed using sqlite3_str_free().

**Native result:** `void`.

**Call shape [`sqlite3_result_str`](../db.lm2#L26758):**

```lm2
db\sql\sqlite3\result_str(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93973) · [sqlite3.h:8896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8896) · [sqlite3.h:8918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8918) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_3c72d569345577f0"></a>
## `sqlite3_result_subtype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `uint` | — |

```c
SQLITE_API void sqlite3_result_subtype ( sqlite3_context * , unsigned int )
```

* CAPI3REF: Setting The Subtype Of An SQL Function * METHOD: sqlite3_context * * The sqlite3_result_subtype(C,T) function causes the subtype of * the result from the [application-defined SQL function] with * [sqlite3_context] C to be the value T. Only the lower 8 bits * of the subtype T are preserved in current versions of SQLite; * higher order bits are discarded. * The number of subtype bytes preserved by SQLite might increase * in future releases of SQLite. * * Every [application-defined SQL function] that invokes this interface * should include the [SQLITE_RESULT_SUBTYPE] property in its * text encoding argument when the SQL function is * [sqlite3_create_function|registered]. If the [SQLITE_RESULT_SUBTYPE] * property is omitted from the function that invokes sqlite3_result_subtype(), * then in some cases the sqlite3_result_subtype() might fail to set * the result subtype. * * If SQLite is compiled with -DSQLITE_STRICT_SUBTYPE=1, then any * SQL function that invokes the sqlite3_result_subtype() interface * and that does not have the SQLITE_RESULT_SUBTYPE property will raise * an error. Future versions of SQLite might enable -DSQLITE_STRICT_SUBTYPE=1 * by default.

**Native result:** `void`.

**Call shape [`sqlite3_result_subtype`](../db.lm2#L26811):**

```lm2
db\sql\sqlite3\result_subtype(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6660) · [sqlite3.h:6686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6686) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_5993a485730327d5"></a>
## `sqlite3_result_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_text_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_text ( sqlite3_context * , const char * , int , void ( * ) ( void * ) )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_text`](../db.lm2#L26515):**

```lm2
db\sql\sqlite3\result_text(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6648) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_b6044a90577f927a"></a>
## `sqlite3_result_text16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_text16_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_text16 ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_text16`](../db.lm2#L26583):**

```lm2
db\sql\sqlite3\result_text16(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6651) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_8bfd08efd7f91f57"></a>
## `sqlite3_result_text16be`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_text16be_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_text16be ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_text16be`](../db.lm2#L26599):**

```lm2
db\sql\sqlite3\result_text16be(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6653) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_26242570c46250e7"></a>
## `sqlite3_result_text16le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `const_void_ptr` | — |
| `arg3` | `int` | — |
| `arg4` | `sqlite3_result_text16le_arg4_callback` | — |

```c
SQLITE_API void sqlite3_result_text16le ( sqlite3_context * , const void * , int , void ( * ) ( void * ) )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_text16le`](../db.lm2#L26615):**

```lm2
db\sql\sqlite3\result_text16le(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6652) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_ed09d4166cbbe12d"></a>
## `sqlite3_result_text64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `z` | `const_char_ptr` | — |
| `n` | `sqlite3_uint64` | — |
| `arg4` | `sqlite3_result_text64_arg4_callback` | — |
| `encoding` | `uchar` | — |

```c
SQLITE_API void sqlite3_result_text64 ( sqlite3_context * , const char * z , sqlite3_uint64 n , void ( * ) ( void * ) , unsigned char encoding )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_text64`](../db.lm2#L26533):**

```lm2
db\sql\sqlite3\result_text64(input_arg1 input_z input_n input_arg4 input_encoding)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6649) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_75620c0757c9efb1"></a>
## `sqlite3_result_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `arg2` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

```c
SQLITE_API void sqlite3_result_value ( sqlite3_context * , sqlite3_value * )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_value`](../db.lm2#L26771):**

```lm2
db\sql\sqlite3\result_value(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6654) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_54f85e86632c5950"></a>
## `sqlite3_result_zeroblob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `n` | `int` | — |

```c
SQLITE_API void sqlite3_result_zeroblob ( sqlite3_context * , int n )
```

**Native result:** `void`.

**Call shape [`sqlite3_result_zeroblob`](../db.lm2#L26705):**

```lm2
db\sql\sqlite3\result_zeroblob(input_arg1 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6656) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_85a128e7395bffbf"></a>
## `sqlite3_result_zeroblob64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `n` | `sqlite3_uint64` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_result_zeroblob64 ( sqlite3_context * , sqlite3_uint64 n )
```

**Native result:** `int`.

**Call shape [`sqlite3_result_zeroblob64`](../db.lm2#L26796):**

```lm2
db\sql\sqlite3\result_zeroblob64(input_arg1 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6657) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_8541dc0d6cda2251"></a>
## `sqlite3_rollback_hook`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | Attach the hook to this database |
| `arg2` | `sqlite3_rollback_hook_arg2_callback` | Callback function |
| `arg3` | `@` | Argument to the function |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_rollback_hook ( sqlite3 * , void ( * ) ( void * ) , void * )
```

**Native result:** `void *`.

**Call shape [`sqlite3_rollback_hook`](../db.lm2#L27557):**

```lm2
db\sql\sqlite3\rollback_hook(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:7212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7212) · [sqlite3.c:190774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190774) · [sqlite3.c:190775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190775) · [sqlite3.c:190776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190776)


<a id="method-capi_e38ac8e358bae14f"></a>
## `sqlite3_rtree_geometry_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zGeom` | `const_char_ptr` | — |
| `xGeom` | `sqlite3_rtree_geometry_callback_xGeom_callback` | — |
| `pContext` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_rtree_geometry_callback ( sqlite3 * db , const char * zGeom , int ( * xGeom ) ( sqlite3_rtree_geometry * , int , sqlite3_rtree_dbl * , int * ) , void * pContext )
```

* Register a geometry callback named zGeom that can be used as part of an * R-Tree geometry query as follows: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zGeom(... params ...)

**Native result:** `int`.

**Call shape [`sqlite3_rtree_geometry_callback`](../db.lm2#L26373):**

```lm2
db\sql\sqlite3\rtree_geometry_callback(input_db input_zGeom input_xGeom input_pContext)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11503) · [sqlite3.h:11509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11509) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_89cd9c108036fa3e"></a>
## `sqlite3_rtree_query_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Register SQL function on this connection |
| `zQueryFunc` | `const_char_ptr` | Name of new SQL function |
| `xQueryFunc` | `sqlite3_rtree_query_callback_xQueryFunc_callback` | Callback |
| `pContext` | `@` | Extra data passed into the callback |
| `xDestructor` | `sqlite3_rtree_query_callback_xDestructor_callback` | Destructor for the extra data |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_rtree_query_callback ( sqlite3 * db , const char * zQueryFunc , int ( * xQueryFunc ) ( sqlite3_rtree_query_info * ) , void * pContext , void ( * xDestructor ) ( void * ) )
```

* Register a 2nd-generation geometry callback named zScore that can be * used as part of an R-Tree geometry query as follows: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zQueryFunc(... params ...)

**Native result:** `int`.

**Call shape [`sqlite3_rtree_query_callback`](../db.lm2#L26393):**

```lm2
db\sql\sqlite3\rtree_query_callback(input_db input_zQueryFunc input_xQueryFunc input_pContext input_xDestructor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11529) · [sqlite3.h:11535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11535) · [sqlite3.c:226052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226052) · [sqlite3.c:226055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226055) · [sqlite3.c:226056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226056) · [sqlite3.c:226054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226054) · [sqlite3.c:226053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L226053)


<a id="method-capi_21963b4fe6f427d7"></a>
## `sqlite3_serialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | The database connection |
| `zSchema` | `const_char_ptr` | Which DB to serialize. ex: "main", "temp", ... |
| `piSize` | `@sqlite3_int64` | Write size of the DB here, if not NULL |
| `mFlags` | `uint` | Zero or more SQLITE_SERIALIZE_* flags |

**LMX result type:** `@uchar`.

```c
SQLITE_API unsigned char * sqlite3_serialize ( sqlite3 * db , const char * zSchema , sqlite3_int64 * piSize , unsigned int mFlags )
```

* CAPI3REF: Serialize a database * * The sqlite3_serialize(D,S,P,F) interface returns a pointer to * memory that is a serialization of the S database on * [database connection] D. If S is a NULL pointer, the main database is used. * If P is not a NULL pointer, then the size of the database in bytes * is written into *P. * * For an ordinary on-disk database file, the serialization is just a * copy of the disk file. For an in-memory database or a "TEMP" database, * the serialization is the same sequence of bytes which would be written * to disk if that database were backed up to disk. * * The usual case is that sqlite3_serialize() copies the serialization of * the database into memory obtained from [sqlite3_malloc64()] and returns * a pointer to that memory. The caller is responsible for freeing the * returned value to avoid a memory leak. However, if the F argument * contains the SQLITE_SERIALIZE_NOCOPY bit, then no memory allocations * are made, and the sqlite3_serialize() function will return a pointer * to the contiguous memory representation of the database that SQLite * is currently using for that database, or NULL if no such contiguous * memory representation of the database exists. A contiguous memory * representation of the database will usually only exist if there has * been a prior call to [sqlite3_deserialize(D,S,...)] with the same * values of D and S. * The size of the database is written into *P even if the * SQLITE_SERIALIZE_NOCOPY bit is set but no contiguous copy * of the database exists. * * After the call, if the SQLITE_SERIALIZE_NOCOPY bit had been set, * the returned buffer content will remain accessible and unchanged * until either the next write operation on the connection or when * the connection is closed, and applications must not modify the * buffer. If the bit had been clear, the returned buffer will not * be accessed by SQLite after the call. * * A call to sqlite3_serialize(D,S,P,F) might return NULL even if the * SQLITE_SERIALIZE_NOCOPY bit is omitted from argument F if a memory * allocation error occurs. * * This interface is omitted if SQLite is compiled with the * [SQLITE_OMIT_DESERIALIZE] option.

**Native result:** `unsigned char *`.

**Call shape [`sqlite3_serialize`](../db.lm2#L26289):**

```lm2
db\sql\sqlite3\serialize(input_db input_zSchema input_piSize input_mFlags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11218) · [sqlite3.h:11262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11262) · [sqlite3.c:11584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11584) · [sqlite3.c:11587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11587) · [sqlite3.c:11586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11586) · [sqlite3.c:11585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11585)


<a id="method-capi_a63dd1bfb65d2ed0"></a>
## `sqlite3_set_authorizer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `xAuth` | `sqlite3_set_authorizer_xAuth_callback` | — |
| `pUserData` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_set_authorizer ( sqlite3 * , int ( * xAuth ) ( void * , int , const char * , const char * , const char * , const char * ) , void * pUserData )
```

* CAPI3REF: Compile-Time Authorization Callbacks * METHOD: sqlite3 * KEYWORDS: {authorizer callback} * * ^This routine registers an authorizer callback with a particular * [database connection], supplied in the first argument. * ^The authorizer callback is invoked as SQL statements are being compiled * by [sqlite3_prepare()] or its variants [sqlite3_prepare_v2()], * [sqlite3_prepare_v3()], [sqlite3_prepare16()], [sqlite3_prepare16_v2()], * and [sqlite3_prepare16_v3()]. ^At various * points during the compilation process, as logic is being created * to perform various actions, the authorizer callback is invoked to * see if those actions are allowed. ^The authorizer callback should * return [SQLITE_OK] to allow the action, [SQLITE_IGNORE] to disallow the * specific action but allow the SQL statement to continue to be * compiled, or [SQLITE_DENY] to cause the entire SQL statement to be * rejected with an error. ^If the authorizer callback returns * any value other than [SQLITE_IGNORE], [SQLITE_OK], or [SQLITE_DENY] * then the [sqlite3_prepare_v2()] or equivalent call that triggered * the authorizer will fail with an error message. * * When the callback returns [SQLITE_OK], that means the operation * requested is ok. ^When the callback returns [SQLITE_DENY], the * [sqlite3_prepare_v2()] or equivalent call that triggered the * authorizer will fail with an error message explaining that * access is denied. * * ^The first parameter to the authorizer callback is a copy of the third * parameter to the sqlite3_set_authorizer() interface. ^The second parameter * to the callback is an integer [SQLITE_READ | action code] that specifies * the particular action to be authorized. ^The third through sixth parameters * to the callback are either NULL pointers or zero-terminated strings * that contain additional details about the action to be authorized. * Applications must always be prepared to encounter a NULL pointer in any * of the third through the sixth parameters of the authorization callback. * * ^If the action code is [SQLITE_READ] * and the callback returns [SQLITE_IGNORE] then the * [prepared statement] statement is constructed to substitute * a NULL value in place of the table column that would have * been read if [SQLITE_OK] had been returned. The [SQLITE_IGNORE] * return can be used to deny an untrusted user access to individual * columns of a table. * ^When a table is referenced by a [SELECT] but no column values are * extracted from that table (for example in a query like * "SELECT count(*) FROM tab") then the [SQLITE_READ] authorizer callback * is invoked once for that table with a column name that is an empty string. * ^If the action code is [SQLITE_DELETE] and the callback returns * [SQLITE_IGNORE] then the [DELETE] operation proceeds but the * [truncate optimization] is disabled and all rows are deleted individually. * * An authorizer is used when [sqlite3_prepare | preparing] * SQL statements from an untrusted source, to ensure that the SQL statements * do not try to access data they are not allowed to see, or that they do not * try to execute malicious statements that damage the database. For * example, an application may allow a user to enter arbitrary * SQL queries for evaluation by a database. But the application does * not want the user to be able to make arbitrary changes to the * database. An authorizer could then be put in place while the * user-entered SQL is being [sqlite3_prepare | prepared] that * disallows everything except [SELECT] statements. * * Applications that need to process SQL from untrusted sources * might also consider lowering resource limits using [sqlite3_limit()] * and limiting database size using the [max_page_count] [PRAGMA] * in addition to using an authorizer. * * ^(Only a single authorizer can be in place on a database connection * at a time. Each call to sqlite3_set_authorizer overrides the * previous call.)^ ^Disable the authorizer by installing a NULL callback. * The authorizer is disabled by default. * * <h3>Limitations And Caveats</h3><ul> * * <li>The authorizer callback must not do anything that will modify * the database connection that invoked the authorizer callback. * Note that [sqlite3_prepare_v2()] and [sqlite3_step()] both modify their * database connections for the meaning of "modify" in this paragraph. * * <li>^When [sqlite3_prepare_v2()] is used to prepare a statement, the * statement might be re-prepared during [sqlite3_step()] due to a * schema change. Hence, the application should ensure that the * correct authorizer callback remains in place during the [sqlite3_step()]. * * <li>^The authorizer callback is invoked only during * [sqlite3_prepare()] or its variants. Authorization is not * performed during statement evaluation in [sqlite3_step()], unless * as stated in the previous paragraph, sqlite3_step() invokes * sqlite3_prepare_v2() to reprepare a statement after a schema change. * * <li>Authorizer callbacks for the expressions of a * [generated column] are invoked when the schema is parsed (and specifically * when the [CREATE TABLE] statement that contains the generated column is * parsed) not when the generated column is used in a DML statement. * This is deliberate, as one of the purposes of generated columns * is to give schema designers the ability to provide gated access * to privileged columns and/or functions. * * </ul>

* Set or clear the access authorization function.
*
* The access authorization function is be called during the compilation
* phase to verify that the user has read and/or write access permission on
* various fields of the database.  The first argument to the auth function
* is a copy of the 3rd argument to this routine.  The second argument
* to the auth function is one of these constants:
*
*       SQLITE_CREATE_INDEX
*       SQLITE_CREATE_TABLE
*       SQLITE_CREATE_TEMP_INDEX
*       SQLITE_CREATE_TEMP_TABLE
*       SQLITE_CREATE_TEMP_TRIGGER
*       SQLITE_CREATE_TEMP_VIEW
*       SQLITE_CREATE_TRIGGER
*       SQLITE_CREATE_VIEW
*       SQLITE_DELETE
*       SQLITE_DROP_INDEX
*       SQLITE_DROP_TABLE
*       SQLITE_DROP_TEMP_INDEX
*       SQLITE_DROP_TEMP_TABLE
*       SQLITE_DROP_TEMP_TRIGGER
*       SQLITE_DROP_TEMP_VIEW
*       SQLITE_DROP_TRIGGER
*       SQLITE_DROP_VIEW
*       SQLITE_INSERT
*       SQLITE_PRAGMA
*       SQLITE_READ
*       SQLITE_SELECT
*       SQLITE_TRANSACTION
*       SQLITE_UPDATE
*
* The third and fourth arguments to the auth function are the name of
* the table and the column that are being accessed.  The auth function
* should return either SQLITE_OK, SQLITE_DENY, or SQLITE_IGNORE.  If
* SQLITE_OK is returned, it means that access is allowed.  SQLITE_DENY
* means that the SQL statement will never-run - the sqlite3_exec() call
* will return with an error.  SQLITE_IGNORE means that the SQL statement
* should run but attempts to read the specified column will return NULL
* and attempts to write the column will be ignored.
*
* Setting the auth function to NULL disables this hook.  The default
* setting of the auth function is NULL.

**Native result:** `int`.

**Call shape [`sqlite3_set_authorizer`](../db.lm2#L27576):**

```lm2
db\sql\sqlite3\set_authorizer(input_arg1 input_xAuth input_pUserData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:126524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L126524) · [sqlite3.h:3390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3390) · [sqlite3.h:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3491) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_11a921a8d8fe752e"></a>
## `sqlite3_set_auxdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |
| `N` | `int` | — |
| `arg3` | `@` | — |
| `arg4` | `sqlite3_set_auxdata_arg4_callback` | — |

```c
SQLITE_API void sqlite3_set_auxdata ( sqlite3_context * , int N , void * , void ( * ) ( void * ) )
```

* Set the auxiliary data pointer and delete function, for the iArg'th * argument to the user-function defined by pCtx. Any previous value is * deleted by calling the delete function specified when it was set. * * The left-most argument is 0. * * Undocumented behavior: If iArg is negative then make the data available * to all functions within the current prepared statement using iArg as an * access code.

**Native result:** `void`.

**Call shape [`sqlite3_set_auxdata`](../db.lm2#L26725):**

```lm2
db\sql\sqlite3\set_auxdata(input_arg1 input_N input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94500) · [sqlite3.h:6400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6400) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_56147eb3200577f2"></a>
## `sqlite3_set_clientdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | Attach client data to this connection |
| `arg2` | `const_char_ptr` | Name of the client data |
| `arg3` | `@` | The client data itself |
| `arg4` | `sqlite3_set_clientdata_arg4_callback` | Destructor |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_set_clientdata ( sqlite3 * , const char * , void * , void ( * ) ( void * ) )
```

**Native result:** `int`.

**Call shape [`sqlite3_set_clientdata`](../db.lm2#L26153):**

```lm2
db\sql\sqlite3\set_clientdata(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6461) · [sqlite3.c:192296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192296) · [sqlite3.c:192297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192297) · [sqlite3.c:192298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192298) · [sqlite3.c:192299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192299)


<a id="method-capi_203900cc7807ae42"></a>
## `sqlite3_set_errmsg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `errcode` | `int` | — |
| `zErrMsg` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_set_errmsg ( sqlite3 * db , int errcode , const char * zErrMsg )
```

* CAPI3REF: Set Error Code And Message * METHOD: sqlite3 * * Set the error code of the database handle passed as the first argument * to errcode, and the error message to a copy of nul-terminated string * zErrMsg. If zErrMsg is passed NULL, then the error message is set to * the default message associated with the supplied error code. Subsequent * calls to [sqlite3_errcode()] and [sqlite3_errmsg()] and similar will * return the values set by this routine in place of what was previously * set by SQLite itself. * * This function returns SQLITE_OK if the error code and error message are * successfully set, SQLITE_NOMEM if an OOM occurs, and SQLITE_MISUSE if * the database handle is NULL or invalid. * * The error code and message set by this routine remains in effect until * they are changed, either by another call to this routine or until they are * changed to by SQLite itself to reflect the result of some subsquent * API call. * * This function is intended for use by SQLite extensions or wrappers. The * idea is that an extension or wrapper can use this routine to set error * messages and error codes and thus behave more like a core SQLite * feature from the point of view of an application.

* Set the error code and error message associated with the database handle.
*
* This routine is intended to be called by outside extensions (ex: the
* Session extension). Internal logic should invoke sqlite3Error() or
* sqlite3ErrorWithMsg() directly.

**Native result:** `int`.

**Call shape [`sqlite3_set_errmsg`](../db.lm2#L26960):**

```lm2
db\sql\sqlite3\set_errmsg(input_db input_errcode input_zErrMsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:191120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191120) · [sqlite3.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4288) · [sqlite3.h:4314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4314) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_d88ef21591525e84"></a>
## `sqlite3_set_last_insert_rowid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `sqlite3_int64` | — |

```c
SQLITE_API void sqlite3_set_last_insert_rowid ( sqlite3 * , sqlite3_int64 )
```

* CAPI3REF: Set the Last Insert Rowid value. * METHOD: sqlite3 * * The sqlite3_set_last_insert_rowid(D, R) method allows the application to * set the value returned by calling sqlite3_last_insert_rowid(D) to R * without inserting a row into the database.

* Set the value returned by the sqlite3_last_insert_rowid() API function.

**Native result:** `void`.

**Call shape [`sqlite3_set_last_insert_rowid`](../db.lm2#L27508):**

```lm2
db\sql\sqlite3\set_last_insert_rowid(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189498) · [sqlite3.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2797) · [sqlite3.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2805) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_e62820e6929cc853"></a>
## `sqlite3_setlk_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `ms` | `int` | — |
| `flags` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_setlk_timeout ( sqlite3 * , int ms , int flags )
```

* CAPI3REF: Set the Setlk Timeout * METHOD: sqlite3 * * This routine is only useful in SQLITE_ENABLE_SETLK_TIMEOUT builds. If * the VFS supports blocking locks, it sets the timeout in ms used by * eligible locks taken on wal mode databases by the specified database * handle. In non-SQLITE_ENABLE_SETLK_TIMEOUT builds, or if the VFS does * not support blocking locks, this function is a no-op. * * Passing 0 to this function disables blocking locks altogether. Passing * -1 to this function requests that the VFS blocks for a long time - * indefinitely if possible. The results of passing any other negative value * are undefined. * * Internally, each SQLite database handle stores two timeout values - the * busy-timeout (used for rollback mode databases, or if the VFS does not * support blocking locks) and the setlk-timeout (used for blocking locks * on wal-mode databases). The sqlite3_busy_timeout() method sets both * values, this function sets only the setlk-timeout value. Therefore, * to configure separate busy-timeout and setlk-timeout values for a single * database handle, call sqlite3_busy_timeout() followed by this function. * * Whenever the number of connections to a wal mode database falls from * 1 to 0, the last connection takes an exclusive lock on the database, * then checkpoints and deletes the wal file. While it is doing this, any * new connection that tries to read from the database fails with an * SQLITE_BUSY error. Or, if the SQLITE_SETLK_BLOCK_ON_CONNECT flag is * passed to this API, the new connection blocks until the exclusive lock * has been released.

* Set the setlk timeout value.

**Native result:** `int`.

**Call shape [`sqlite3_setlk_timeout`](../db.lm2#L26996):**

```lm2
db\sql\sqlite3\setlk_timeout(input_arg1 input_ms input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190246) · [sqlite3.h:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3093) · [sqlite3.h:3124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3124) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a241bc744d048a90"></a>
## `sqlite3_shutdown`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_shutdown ( void )
```

* Undo the effects of sqlite3_initialize(). Must not be called while * there are outstanding database connections or memory allocations or * while any part of SQLite is otherwise in use in any thread. This * routine is not threadsafe. But it is safe to invoke this routine * on when SQLite is already shut down. If SQLite is already shut down * when this routine is invoked, then this routine is a harmless no-op.

**Native result:** `int`.

**Call shape [`sqlite3_shutdown`](../db.lm2#L28663):**

```lm2
db\sql\sqlite3\shutdown()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:188732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188732) · [sqlite3.h:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1690)


<a id="method-capi_b45cd7caf11ab39b"></a>
## `sqlite3_sleep`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_sleep ( int )
```

* CAPI3REF: Suspend Execution For A Short Time * * The sqlite3_sleep() function causes the current thread to suspend execution * for at least a number of milliseconds specified in its parameter. * * If the operating system does not support sleep requests with * millisecond time resolution, then the time will be rounded up to * the nearest second. The number of milliseconds of sleep actually * requested from the operating system is returned. * * ^SQLite implements this interface by calling the xSleep() * method of the default [sqlite3_vfs] object. If the xSleep() method * of the default VFS is not implemented correctly, or not implemented at * all, then the behavior of sqlite3_sleep() may deviate from the description * in the previous paragraphs. * * If a negative argument is passed to sqlite3_sleep() the results vary by * VFS and operating system. Some system treat a negative argument as an * instruction to sleep forever. Others understand it to mean do not sleep * at all. ^In SQLite version 3.42.0 and later, a negative * argument passed into sqlite3_sleep() is changed to zero before it is relayed * down into the xSleep method of the VFS.

* Sleep for a little while.  Return the amount of time slept.

**Native result:** `int`.

**Call shape [`sqlite3_sleep`](../db.lm2#L24874):**

```lm2
db\sql\sqlite3\sleep(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:192543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192543) · [sqlite3.h:6840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6840) · [sqlite3.h:6864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6864)


<a id="method-capi_cad4b378a2cf8565"></a>
## `sqlite3_snapshot_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p1` | `@sqlite3_snapshot` | — |
| `p2` | `@sqlite3_snapshot` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_snapshot_cmp ( sqlite3_snapshot * p1 , sqlite3_snapshot * p2 )
```

* CAPI3REF: Compare the ages of two snapshot handles. * METHOD: sqlite3_snapshot * * The sqlite3_snapshot_cmp(P1, P2) interface is used to compare the ages * of two valid snapshot handles. * * If the two snapshot handles are not associated with the same database * file, the result of the comparison is undefined. * * Additionally, the result of the comparison is only valid if both of the * snapshot handles were obtained by calling sqlite3_snapshot_get() since the * last time the wal file was deleted. The wal file is deleted when the * database is changed back to rollback mode or when the number of database * clients drops to zero. If either snapshot handle was obtained before the * wal file was last deleted, the value returned by this function * is undefined. * * Otherwise, this API returns a negative value if P1 refers to an older * snapshot than P2, zero if the two handles refer to the same database * snapshot, and a positive value if P1 is a newer snapshot than P2. * * This interface is only available if SQLite is compiled with the * [SQLITE_ENABLE_SNAPSHOT] option.

* Return a +ve value if snapshot p1 is newer than p2. A -ve value if
* p1 is older than p2 and zero if p1 and p2 are the same snapshot.

**Native result:** `int`.

**Call shape [`sqlite3_snapshot_cmp`](../db.lm2#L29306):**

```lm2
db\sql\sqlite3\snapshot_cmp(input_p1 input_p2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:71527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L71527) · [sqlite3.h:11163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11163) · [sqlite3.h:11188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11188)


<a id="method-capi_36de700cd1d32470"></a>
## `sqlite3_snapshot_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_snapshot` | — |

```c
SQLITE_API void sqlite3_snapshot_free ( sqlite3_snapshot * )
```

* CAPI3REF: Destroy a snapshot * DESTRUCTOR: sqlite3_snapshot * * ^The [sqlite3_snapshot_free(P)] interface destroys [sqlite3_snapshot] P. * The application must eventually free every [sqlite3_snapshot] object * using this routine to avoid a memory leak. * * The [sqlite3_snapshot_free()] interface is only available when the * [SQLITE_ENABLE_SNAPSHOT] compile-time option is used.

* Free a snapshot handle obtained from sqlite3_snapshot_get().

**Native result:** `void`.

**Call shape [`sqlite3_snapshot_free`](../db.lm2#L29291):**

```lm2
db\sql\sqlite3\snapshot_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193566) · [sqlite3.h:11150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11150) · [sqlite3.h:11161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11161)


<a id="method-capi_d304c51f744ac869"></a>
## `sqlite3_snapshot_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zSchema` | `const_char_ptr` | — |
| `ppSnapshot` | `@@sqlite3_snapshot` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_snapshot_get ( sqlite3 * db , const char * zSchema , sqlite3_snapshot * * ppSnapshot )
```

* CAPI3REF: Record A Database Snapshot * CONSTRUCTOR: sqlite3_snapshot * * ^The [sqlite3_snapshot_get(D,S,P)] interface attempts to make a * new [sqlite3_snapshot] object that records the current state of * schema S in database connection D. ^On success, the * [sqlite3_snapshot_get(D,S,P)] interface writes a pointer to the newly * created [sqlite3_snapshot] object into *P and returns SQLITE_OK. * If there is not already a read-transaction open on schema S when * this function is called, one is opened automatically. * * If a read-transaction is opened by this function, then it is guaranteed * that the returned snapshot object may not be invalidated by a database * writer or checkpointer until after the read-transaction is closed. This * is not guaranteed if a read-transaction is already open when this * function is called. In that case, any subsequent write or checkpoint * operation on the database may invalidate the returned snapshot handle, * even while the read-transaction remains open. * * The following must be true for this function to succeed. If any of * the following statements are false when sqlite3_snapshot_get() is * called, SQLITE_ERROR is returned. The final value of *P is undefined * in this case. * * <ul> * <li> The database handle must not be in [autocommit mode]. * * <li> Schema S of [database connection] D must be a [WAL mode] database. * * <li> There must not be a write transaction open on schema S of database * connection D. * * <li> One or more transactions must have been written to the current wal * file since it was created on disk (by any connection). This means * that a snapshot cannot be taken on a wal mode database with no wal * file immediately after it is first opened. At least one transaction * must be written to it first. * </ul> * * This function may also return SQLITE_NOMEM. If it is called with the * database handle in autocommit mode but fails for some other reason, * whether or not a read transaction is opened on schema S is undefined. * * The [sqlite3_snapshot] object returned from a successful call to * [sqlite3_snapshot_get()] must be freed using [sqlite3_snapshot_free()] * to avoid a memory leak. * * The [sqlite3_snapshot_get()] interface is only available when the * [SQLITE_ENABLE_SNAPSHOT] compile-time option is used.

* Obtain a snapshot handle for the snapshot of database zDb currently
* being read by handle db.

**Native result:** `int`.

**Call shape [`sqlite3_snapshot_get`](../db.lm2#L26250):**

```lm2
db\sql\sqlite3\snapshot_get(input_db input_zSchema input_ppSnapshot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193438) · [sqlite3.h:11044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11044) · [sqlite3.h:11095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11095) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_9c09a16711476334"></a>
## `sqlite3_snapshot_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zSchema` | `const_char_ptr` | — |
| `pSnapshot` | `@sqlite3_snapshot` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_snapshot_open ( sqlite3 * db , const char * zSchema , sqlite3_snapshot * pSnapshot )
```

* CAPI3REF: Start a read transaction on an historical snapshot * METHOD: sqlite3_snapshot * * ^The [sqlite3_snapshot_open(D,S,P)] interface either starts a new read * transaction or upgrades an existing one for schema S of * [database connection] D such that the read transaction refers to * historical [snapshot] P, rather than the most recent change to the * database. ^The [sqlite3_snapshot_open()] interface returns SQLITE_OK * on success or an appropriate [error code] if it fails. * * ^In order to succeed, the database connection must not be in * [autocommit mode] when [sqlite3_snapshot_open(D,S,P)] is called. If there * is already a read transaction open on schema S, then the database handle * must have no active statements (SELECT statements that have been passed * to sqlite3_step() but not sqlite3_reset() or sqlite3_finalize()). * SQLITE_ERROR is returned if either of these conditions is violated, or * if schema S does not exist, or if the snapshot object is invalid. * * ^A call to sqlite3_snapshot_open() will fail to open if the specified * snapshot has been overwritten by a [checkpoint]. In this case * SQLITE_ERROR_SNAPSHOT is returned. * * If there is already a read transaction open when this function is * invoked, then the same read transaction remains open (on the same * database snapshot) if SQLITE_ERROR, SQLITE_BUSY or SQLITE_ERROR_SNAPSHOT * is returned. If another error code - for example SQLITE_PROTOCOL or an * SQLITE_IOERR error code - is returned, then the final state of the * read transaction is undefined. If SQLITE_OK is returned, then the * read transaction is now open on database snapshot P. * * ^(A call to [sqlite3_snapshot_open(D,S,P)] will fail if the * database connection D does not know that the database file for * schema S is in [WAL mode]. A database connection might not know * that the database file is in [WAL mode] if there has been no prior * I/O on that database connection, or if the database entered [WAL mode] * after the most recent I/O on the database connection.)^ * (Hint: Run "[PRAGMA application_id]" against a newly opened * database connection in order to make it ready to use snapshots.) * * The [sqlite3_snapshot_open()] interface is only available when the * [SQLITE_ENABLE_SNAPSHOT] compile-time option is used.

* Open a read-transaction on the snapshot identified by pSnapshot.

**Native result:** `int`.

**Call shape [`sqlite3_snapshot_open`](../db.lm2#L26308):**

```lm2
db\sql\sqlite3\snapshot_open(input_db input_zSchema input_pSnapshot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193479) · [sqlite3.h:11101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11101) · [sqlite3.h:11144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11144) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_7f77e63380f1b9c3"></a>
## `sqlite3_snapshot_recover`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zDb` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_snapshot_recover ( sqlite3 * db , const char * zDb )
```

* CAPI3REF: Recover snapshots from a wal file * METHOD: sqlite3_snapshot * * If a [WAL file] remains on disk after all database connections close * (either through the use of the [SQLITE_FCNTL_PERSIST_WAL] [file control] * or because the last process to have the database opened exited without * calling [sqlite3_close()]) and a new connection is subsequently opened * on that database and [WAL file], the [sqlite3_snapshot_open()] interface * will only be able to open the last transaction added to the WAL file * even though the WAL file contains other valid transactions. * * This function attempts to scan the WAL file associated with database zDb * of database handle db and make all valid snapshots available to * sqlite3_snapshot_open(). It is an error if there is already a read * transaction open on the database, or if the database is not a WAL mode * database. * * SQLITE_OK is returned if successful, or an SQLite error code otherwise. * * This interface is only available if SQLite is compiled with the * [SQLITE_ENABLE_SNAPSHOT] option.

* Recover as many snapshots as possible from the wal file associated with
* schema zDb of database db.

**Native result:** `int`.

**Call shape [`sqlite3_snapshot_recover`](../db.lm2#L25790):**

```lm2
db\sql\sqlite3\snapshot_recover(input_db input_zDb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:193534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193534) · [sqlite3.h:11193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11193) · [sqlite3.h:11216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11216) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_24d6f413dadf776f"></a>
## `sqlite3_snprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |
| `arg2` | `@char` | — |
| `arg3` | `const_char_ptr` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
SQLITE_API char * sqlite3_snprintf ( int , char * , const char * , ... )
```

**Native result:** `char *`.

**Call form `sqlite3_snprintf`:** variadic arguments require a finite typed specialization

Source: [sqlite3.h:3256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3256)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51f30e3e2f6cc9a5"></a>
## `sqlite3_soft_heap_limit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | — |

```c
SQLITE_API SQLITE_DEPRECATED void sqlite3_soft_heap_limit ( int N )
```

* CAPI3REF: Deprecated Soft Heap Limit Interface * DEPRECATED * * This is a deprecated version of the [sqlite3_soft_heap_limit64()] * interface. This routine is provided for historical compatibility * only. All new applications should use the * [sqlite3_soft_heap_limit64()] interface rather than this one.

**Native result:** `void`.

**Call shape [`sqlite3_soft_heap_limit`](../db.lm2#L24843):**

```lm2
db\sql\sqlite3\soft_heap_limit(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:7486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7486) · [sqlite3.h:7495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7495)


<a id="method-capi_f5f0c1e1305103c7"></a>
## `sqlite3_soft_heap_limit64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `sqlite3_int64` | — |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_soft_heap_limit64 ( sqlite3_int64 N )
```

* CAPI3REF: Impose A Limit On Heap Size * * These interfaces impose limits on the amount of heap memory that will be * used by all database connections within a single process. * * ^The sqlite3_soft_heap_limit64() interface sets and/or queries the * soft limit on the amount of heap memory that may be allocated by SQLite. * ^SQLite strives to keep heap memory utilization below the soft heap * limit by reducing the number of pages held in the page cache * as heap memory usages approaches the limit. * ^The soft heap limit is "soft" because even though SQLite strives to stay * below the limit, it will exceed the limit rather than generate * an [SQLITE_NOMEM] error. In other words, the soft heap limit * is advisory only. * * ^The sqlite3_hard_heap_limit64(N) interface sets a hard upper bound of * N bytes on the amount of memory that will be allocated. ^The * sqlite3_hard_heap_limit64(N) interface is similar to * sqlite3_soft_heap_limit64(N) except that memory allocations will fail * when the hard heap limit is reached. * * ^The return value from both sqlite3_soft_heap_limit64() and * sqlite3_hard_heap_limit64() is the size of * the heap limit prior to the call, or negative in the case of an * error. ^If the argument N is negative * then no change is made to the heap limit. Hence, the current * size of heap limits can be determined by invoking * sqlite3_soft_heap_limit64(-1) or sqlite3_hard_heap_limit(-1). * * ^Setting the heap limits to zero disables the heap limiter mechanism. * * ^The soft heap limit may not be greater than the hard heap limit. * ^If the hard heap limit is enabled and if sqlite3_soft_heap_limit(N) * is invoked with a value of N that is greater than the hard heap limit, * the soft heap limit is set to the value of the hard heap limit. * ^The soft heap limit is automatically enabled whenever the hard heap * limit is enabled. ^When sqlite3_hard_heap_limit64(N) is invoked and * the soft heap limit is outside the range of 1..N, then the soft heap * limit is set to N. ^Invoking sqlite3_soft_heap_limit64(0) when the * hard heap limit is enabled makes the soft heap limit equal to the * hard heap limit. * * The memory allocation limits can also be adjusted using * [PRAGMA soft_heap_limit] and [PRAGMA hard_heap_limit]. * * ^(The heap limits are not enforced in the current implementation * if one or more of following conditions are true: * * <ul> * <li> The limit value is set to zero. * <li> Memory accounting is disabled using a combination of the * [sqlite3_config]([SQLITE_CONFIG_MEMSTATUS],...) start-time option and * the [SQLITE_DEFAULT_MEMSTATUS] compile-time option. * <li> An alternative page cache implementation is specified using * [sqlite3_config]([SQLITE_CONFIG_PCACHE2],...). * <li> The page cache allocates from its own memory pool supplied * by [sqlite3_config]([SQLITE_CONFIG_PAGECACHE],...) rather than * from the heap. * </ul>)^ * * The circumstances under which SQLite will enforce the heap limits may * change in future releases of SQLite.

* Set the soft heap-size limit for the library.  An argument of
* zero disables the limit.  A negative argument is a no-op used to
* obtain the return value.
*
* The return value is the value of the heap limit just before this
* interface was called.
*
* If the hard heap limit is enabled, then the soft heap limit cannot
* be disabled nor raised above the hard heap limit.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_soft_heap_limit64`](../db.lm2#L30266):**

```lm2
db\sql\sqlite3\soft_heap_limit64(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:31910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31910) · [sqlite3.h:7419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7419) · [sqlite3.h:7483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7483)


<a id="method-capi_d1f41cb0d76adb67"></a>
## `sqlite3_sourceid`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_sourceid ( void )
```

Return the source-id for this library

**Native result:** `const char *`.

**Call shape [`sqlite3_sourceid`](../db.lm2#L28608):**

```lm2
db\sql\sqlite3\sourceid()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:271128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L271128) · [sqlite3.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L190)


<a id="method-capi_63ca093592dff3fb"></a>
## `sqlite3_sql`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_sql ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Retrieving Statement SQL * METHOD: sqlite3_stmt * * ^The sqlite3_sql(P) interface returns a pointer to a copy of the UTF-8 * SQL text used to create [prepared statement] P if P was * created by [sqlite3_prepare_v2()], [sqlite3_prepare_v3()], * [sqlite3_prepare16_v2()], or [sqlite3_prepare16_v3()]. * ^The sqlite3_expanded_sql(P) interface returns a pointer to a UTF-8 * string containing the SQL text of prepared statement P with * [bound parameters] expanded. * ^The sqlite3_normalized_sql(P) interface returns a pointer to a UTF-8 * string containing the normalized SQL text of prepared statement P. The * semantics used to normalize a SQL statement are unspecified and subject * to change. At a minimum, literal values will be replaced with suitable * placeholders. * * ^(For example, if a prepared statement is created using the SQL * text "SELECT $abc,:xyz" and if parameter $abc is bound to integer 2345 * and parameter :xyz is unbound, then sqlite3_sql() will return * the original string, "SELECT $abc,:xyz" but sqlite3_expanded_sql() * will return "SELECT 2345,NULL".)^ * * ^The sqlite3_expanded_sql() interface returns NULL if insufficient memory * is available to hold the result, or if the result would exceed the * maximum string length determined by the [SQLITE_LIMIT_LENGTH]. * * ^The [SQLITE_TRACE_SIZE_LIMIT] compile-time option limits the size of * bound parameter expansions. ^The [SQLITE_OMIT_TRACE] compile-time * option causes sqlite3_expanded_sql() to always return NULL. * * ^The strings returned by sqlite3_sql(P) and sqlite3_normalized_sql(P) * are managed by SQLite and are automatically freed when the prepared * statement is finalized. * ^The string returned by sqlite3_expanded_sql(P), on the other hand, * is obtained from [sqlite3_malloc()] and must be freed by the application * by passing it to [sqlite3_free()]. * * ^The sqlite3_normalized_sql() interface is only available if * the [SQLITE_ENABLE_NORMALIZE] compile-time option is defined.

* Return the SQL associated with a prepared statement

**Native result:** `const char *`.

**Call shape [`sqlite3_sql`](../db.lm2#L29424):**

```lm2
db\sql\sqlite3\sql(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95488) · [sqlite3.h:4689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4689) · [sqlite3.h:4730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4730) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_38a71dea6fe37e55"></a>
## `sqlite3_status`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `op` | `int` | — |
| `pCurrent` | `@int` | — |
| `pHighwater` | `@int` | — |
| `resetFlag` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_status ( int op , int * pCurrent , int * pHighwater , int resetFlag )
```

* CAPI3REF: SQLite Runtime Status * * ^These interfaces are used to retrieve runtime status information * about the performance of SQLite, and optionally to reset various * highwater marks. ^The first argument is an integer code for * the specific parameter to measure. ^(Recognized integer codes * are of the form [status parameters | SQLITE_STATUS_...].)^ * ^The current value of the parameter is returned into *pCurrent. * ^The highest recorded value is returned in *pHighwater. ^If the * resetFlag is true, then the highest record value is reset after * *pHighwater is written. ^(Some parameters do not record the highest * value. For those parameters * nothing is written into *pHighwater and the resetFlag is ignored.)^ * ^(Other parameters record only the highwater mark and not the current * value. For these latter parameters nothing is written into *pCurrent.)^ * * ^The sqlite3_status() and sqlite3_status64() routines return * SQLITE_OK on success and a non-zero [error code] on failure. * * If either the current value or the highwater mark is too large to * be represented by a 32-bit integer, then the values returned by * sqlite3_status() are undefined. * * See also: [sqlite3_db_status()]

**Native result:** `int`.

**Call shape [`sqlite3_status`](../db.lm2#L25171):**

```lm2
db\sql\sqlite3\status(input_op input_pCurrent input_pHighwater input_resetFlag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:9007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9007) · [sqlite3.h:9033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9033)


<a id="method-capi_4bdc0b2d47500fa6"></a>
## `sqlite3_status64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `op` | `int` | — |
| `pCurrent` | `@sqlite3_int64` | — |
| `pHighwater` | `@sqlite3_int64` | — |
| `resetFlag` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_status64 ( int op , sqlite3_int64 * pCurrent , sqlite3_int64 * pHighwater , int resetFlag )
```

* Query status information.

**Native result:** `int`.

**Call shape [`sqlite3_status64`](../db.lm2#L25188):**

```lm2
db\sql\sqlite3\status64(input_op input_pCurrent input_pHighwater input_resetFlag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:25439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25439) · [sqlite3.h:9034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9034)


<a id="method-capi_a529e58f3c6fcc32"></a>
## `sqlite3_step`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_step ( sqlite3_stmt * )
```

* CAPI3REF: Evaluate An SQL Statement * METHOD: sqlite3_stmt * * After a [prepared statement] has been prepared using any of * [sqlite3_prepare_v2()], [sqlite3_prepare_v3()], [sqlite3_prepare16_v2()], * or [sqlite3_prepare16_v3()] or one of the legacy * interfaces [sqlite3_prepare()] or [sqlite3_prepare16()], this function * must be called one or more times to evaluate the statement. * * The details of the behavior of the sqlite3_step() interface depend * on whether the statement was prepared using the newer "vX" interfaces * [sqlite3_prepare_v3()], [sqlite3_prepare_v2()], [sqlite3_prepare16_v3()], * [sqlite3_prepare16_v2()] or the older legacy * interfaces [sqlite3_prepare()] and [sqlite3_prepare16()]. The use of the * new "vX" interface is recommended for new applications but the legacy * interface will continue to be supported. * * ^In the legacy interface, the return value will be either [SQLITE_BUSY], * [SQLITE_DONE], [SQLITE_ROW], [SQLITE_ERROR], or [SQLITE_MISUSE]. * ^With the "v2" interface, any of the other [result codes] or * [extended result codes] might be returned as well. * * ^[SQLITE_BUSY] means that the database engine was unable to acquire the * database locks it needs to do its job. ^If the statement is a [COMMIT] * or occurs outside of an explicit transaction, then you can retry the * statement. If the statement is not a [COMMIT] and occurs within an * explicit transaction then you should rollback the transaction before * continuing. * * ^[SQLITE_DONE] means that the statement has finished executing * successfully. sqlite3_step() should not be called again on this virtual * machine without first calling [sqlite3_reset()] to reset the virtual * machine back to its initial state. * * ^If the SQL statement being executed returns any data, then [SQLITE_ROW] * is returned each time a new row of data is ready for processing by the * caller. The values may be accessed using the [column access functions]. * sqlite3_step() is called again to retrieve the next row of data. * * ^[SQLITE_ERROR] means that a run-time error (such as a constraint * violation) has occurred. sqlite3_step() should not be called again on * the VM. More information may be found by calling [sqlite3_errmsg()]. * ^With the legacy interface, a more specific error code (for example, * [SQLITE_INTERRUPT], [SQLITE_SCHEMA], [SQLITE_CORRUPT], and so forth) * can be obtained by calling [sqlite3_reset()] on the * [prepared statement]. ^In the "v2" interface, * the more specific error code is returned directly by sqlite3_step(). * * [SQLITE_MISUSE] means that this routine was called inappropriately. * Perhaps it was called on a [prepared statement] that has * already been [sqlite3_finalize | finalized] or on one that had * previously returned [SQLITE_ERROR] or [SQLITE_DONE]. Or it could * be the case that the same database connection is being used by two or * more threads at the same moment in time. * * For all versions of SQLite up to and including 3.6.23.1, a call to * [sqlite3_reset()] was required after sqlite3_step() returned anything * other than [SQLITE_ROW] before any subsequent invocation of * sqlite3_step(). Failure to reset the prepared statement using * [sqlite3_reset()] would result in an [SQLITE_MISUSE] return from * sqlite3_step(). But after [version 3.6.23.1] ([dateof:3.6.23.1]), * sqlite3_step() began * calling [sqlite3_reset()] automatically in this circumstance rather * than returning [SQLITE_MISUSE]. This is not considered a compatibility * break because any application that ever receives an SQLITE_MISUSE error * is broken by definition. The [SQLITE_OMIT_AUTORESET] compile-time option * can be used to restore the legacy behavior. * * Goofy Interface Alert: In the legacy interface, the sqlite3_step() * API always returns a generic error code, [SQLITE_ERROR], following any * error other than [SQLITE_BUSY] and [SQLITE_MISUSE]. You must call * [sqlite3_reset()] or [sqlite3_finalize()] in order to find one of the * specific [error codes] that better describes the error. * We admit that this is a goofy design. The problem has been fixed * with the "v2" interface. If you prepare all of your SQL statements * using [sqlite3_prepare_v3()] or [sqlite3_prepare_v2()] * or [sqlite3_prepare16_v2()] or [sqlite3_prepare16_v3()] instead * of the legacy [sqlite3_prepare()] and [sqlite3_prepare16()] interfaces, * then the more specific [error codes] are returned directly * by sqlite3_step(). The use of the "vX" interfaces is recommended.

* This is the top-level implementation of sqlite3_step().  Call
* sqlite3Step() to do most of the work.  If a schema error occurs,
* call sqlite3Reprepare() and try again.

**Native result:** `int`.

**Call shape [`sqlite3_step`](../db.lm2#L29367):**

```lm2
db\sql\sqlite3\step(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94219) · [sqlite3.h:5279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5279) · [sqlite3.h:5361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5361) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_5dff6ca0edcdafbe"></a>
## `sqlite3_stmt_busy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_stmt_busy ( sqlite3_stmt * )
```

* CAPI3REF: Determine If A Prepared Statement Has Been Reset * METHOD: sqlite3_stmt * * ^The sqlite3_stmt_busy(S) interface returns true (non-zero) if the * [prepared statement] S has been stepped at least once using * [sqlite3_step(S)] but has neither run to completion (returned * [SQLITE_DONE] from [sqlite3_step(S)]) nor * been reset using [sqlite3_reset(S)]. ^The sqlite3_stmt_busy(S) * interface returns false if S is a NULL pointer. If S is not a * NULL pointer and is not a pointer to a valid [prepared statement] * object, then the behavior is undefined and probably undesirable. * * This interface can be used in combination [sqlite3_next_stmt()] * to locate all prepared statements associated with a database * connection that are in need of being reset. This can be used, * for example, in diagnostic routines to search for prepared * statements that are holding a transaction open.

* Return true if the prepared statement is in need of being reset.

**Native result:** `int`.

**Call shape [`sqlite3_stmt_busy`](../db.lm2#L29377):**

```lm2
db\sql\sqlite3\stmt_busy(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95424) · [sqlite3.h:4832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4832) · [sqlite3.h:4851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4851) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_51056f5c6cb36146"></a>
## `sqlite3_stmt_explain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `eMode` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_stmt_explain ( sqlite3_stmt * pStmt , int eMode )
```

* CAPI3REF: Change The EXPLAIN Setting For A Prepared Statement * METHOD: sqlite3_stmt * * The sqlite3_stmt_explain(S,E) interface changes the EXPLAIN * setting for [prepared statement] S. If E is zero, then S becomes * a normal prepared statement. If E is 1, then S behaves as if * its SQL text began with "[EXPLAIN]". If E is 2, then S behaves as if * its SQL text began with "[EXPLAIN QUERY PLAN]". * * Calling sqlite3_stmt_explain(S,E) might cause S to be reprepared. * SQLite tries to avoid a reprepare, but a reprepare might be necessary * on the first transition into EXPLAIN or EXPLAIN QUERY PLAN mode. * * Because of the potential need to reprepare, a call to * sqlite3_stmt_explain(S,E) will fail with SQLITE_ERROR if S cannot be * reprepared because it was created using [sqlite3_prepare()] instead of * the newer [sqlite3_prepare_v2()] or [sqlite3_prepare_v3()] interfaces and * hence has no saved SQL text with which to reprepare. * * Changing the explain setting for a prepared statement does not change * the original SQL text for the statement. Hence, if the SQL text originally * began with EXPLAIN or EXPLAIN QUERY PLAN, but sqlite3_stmt_explain(S,0) * is called to convert the statement into an ordinary statement, the EXPLAIN * or EXPLAIN QUERY PLAN keywords will still appear in the sqlite3_sql(S) * output, even though the statement now acts like a normal SQL statement. * * This routine returns SQLITE_OK if the explain mode is successfully * changed, or an error code if the explain mode could not be changed. * The explain mode cannot be changed while a statement is active. * Hence, it is good practice to call [sqlite3_reset(S)] * immediately prior to calling sqlite3_stmt_explain(S,E).

* Set the explain mode for a statement.

**Native result:** `int`.

**Call shape [`sqlite3_stmt_explain`](../db.lm2#L27990):**

```lm2
db\sql\sqlite3\stmt_explain(input_pStmt input_eMode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95388) · [sqlite3.h:4797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4797) · [sqlite3.h:4830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4830) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_e478cab2baf1cc8c"></a>
## `sqlite3_stmt_isexplain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_stmt_isexplain ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Query The EXPLAIN Setting For A Prepared Statement * METHOD: sqlite3_stmt * * ^The sqlite3_stmt_isexplain(S) interface returns 1 if the * prepared statement S is an EXPLAIN statement, or 2 if the * statement S is an EXPLAIN QUERY PLAN. * ^The sqlite3_stmt_isexplain(S) interface returns 0 if S is * an ordinary statement or a NULL pointer.

* Return 1 if the statement is an EXPLAIN and return 2 if the
* statement is an EXPLAIN QUERY PLAN

**Native result:** `int`.

**Call shape [`sqlite3_stmt_isexplain`](../db.lm2#L29477):**

```lm2
db\sql\sqlite3\stmt_isexplain(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95380) · [sqlite3.h:4785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4785) · [sqlite3.h:4795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4795) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_c1ea8e4fa8c2fa9e"></a>
## `sqlite3_stmt_readonly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_stmt_readonly ( sqlite3_stmt * pStmt )
```

* CAPI3REF: Determine If An SQL Statement Writes The Database * METHOD: sqlite3_stmt * * ^The sqlite3_stmt_readonly(X) interface returns true (non-zero) if * and only if the [prepared statement] X makes no direct changes to * the content of the database file. * * Note that [application-defined SQL functions] or * [virtual tables] might change the database indirectly as a side effect. * ^(For example, if an application defines a function "eval()" that * calls [sqlite3_exec()], then the following SQL statement would * change the database file through side-effects: * * * SELECT eval('DELETE FROM t1') FROM t2; * * * But because the [SELECT] statement does not change the database file * directly, sqlite3_stmt_readonly() would still return true.)^ * * ^Transaction control statements such as [BEGIN], [COMMIT], [ROLLBACK], * [SAVEPOINT], and [RELEASE] cause sqlite3_stmt_readonly() to return true, * since the statements themselves do not actually modify the database but * rather they control the timing of when other statements modify the * database. ^The [ATTACH] and [DETACH] statements also cause * sqlite3_stmt_readonly() to return true since, while those statements * change the configuration of a database connection, they do not make * changes to the content of the database files on disk. * ^The sqlite3_stmt_readonly() interface returns true for [BEGIN] since * [BEGIN] merely sets internal flags, but the [BEGIN|BEGIN IMMEDIATE] and * [BEGIN|BEGIN EXCLUSIVE] commands do touch the database and so * sqlite3_stmt_readonly() returns false for those commands. * * ^This routine returns false if there is any possibility that the * statement might change the database file. ^A false return does * not guarantee that the statement will change the database file. * ^For example, an UPDATE statement might have a WHERE clause that * makes it a no-op, but the sqlite3_stmt_readonly() result would still * be false. ^Similarly, a CREATE TABLE IF NOT EXISTS statement is a * read-only no-op if the table already exists, but * sqlite3_stmt_readonly() still returns false for such a statement. * * ^If prepared statement X is an [EXPLAIN] or [EXPLAIN QUERY PLAN] * statement, then sqlite3_stmt_readonly(X) returns the same value as * if the EXPLAIN or EXPLAIN QUERY PLAN prefix were omitted.

* Return true if the prepared statement is guaranteed to not modify the
* database.

**Native result:** `int`.

**Call shape [`sqlite3_stmt_readonly`](../db.lm2#L29487):**

```lm2
db\sql\sqlite3\stmt_readonly(input_pStmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95372) · [sqlite3.h:4736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4736) · [sqlite3.h:4783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4783) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_c112a505449d3779"></a>
## `sqlite3_stmt_scanstatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared statement for which info desired |
| `idx` | `int` | Index of loop to report on |
| `iScanStatusOp` | `int` | Information desired. SQLITE_SCANSTAT_* |
| `pOut` | `@` | Result written here |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_stmt_scanstatus ( sqlite3_stmt * pStmt , int idx , int iScanStatusOp , void * pOut )
```

* CAPI3REF: Prepared Statement Scan Status * METHOD: sqlite3_stmt * * These interfaces return information about the predicted and measured * performance for pStmt. Advanced applications can use this * interface to compare the predicted and the measured performance and * issue warnings and/or rerun [ANALYZE] if discrepancies are found. * * Since this interface is expected to be rarely used, it is only * available if SQLite is compiled using the [SQLITE_ENABLE_STMT_SCANSTATUS] * compile-time option. * * The "iScanStatusOp" parameter determines which status information to return. * The "iScanStatusOp" must be one of the [scanstatus options] or the behavior * of this interface is undefined. ^The requested measurement is written into * a variable pointed to by the "pOut" parameter. * * The "flags" parameter must be passed a mask of flags. At present only * one flag is defined - [SQLITE_SCANSTAT_COMPLEX]. If SQLITE_SCANSTAT_COMPLEX * is specified, then status information is available for all elements * of a query plan that are reported by "[EXPLAIN QUERY PLAN]" output. If * SQLITE_SCANSTAT_COMPLEX is not specified, then only query plan elements * that correspond to query loops (the "SCAN..." and "SEARCH..." elements of * the EXPLAIN QUERY PLAN output) are available. Invoking API * sqlite3_stmt_scanstatus() is equivalent to calling * sqlite3_stmt_scanstatus_v2() with a zeroed flags parameter. * * Parameter "idx" identifies the specific query element to retrieve statistics * for. Query elements are numbered starting from zero. A value of -1 may * retrieve statistics for the entire query. ^If idx is out of range * - less than -1 or greater than or equal to the total number of query * elements used to implement the statement - a non-zero value is returned and * the variable that pOut points to is unchanged. * * See also: [sqlite3_stmt_scanstatus_reset()] and the * [nexec and ncycle] columns of the [bytecode virtual table].

**Native result:** `int`.

**Call shape [`sqlite3_stmt_scanstatus`](../db.lm2#L28190):**

```lm2
db\sql\sqlite3\stmt_scanstatus(input_pStmt input_idx input_iScanStatusOp input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:10788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10788) · [sqlite3.h:10826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10826) · [sqlite3.c:11150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11150) · [sqlite3.c:11149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11149) · [sqlite3.c:11151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11151) · [sqlite3.c:11148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11148)


<a id="method-capi_be9efe1182b5deca"></a>
## `sqlite3_stmt_scanstatus_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

```c
SQLITE_API void sqlite3_stmt_scanstatus_reset ( sqlite3_stmt * )
```

* CAPI3REF: Zero Scan-Status Counters * METHOD: sqlite3_stmt * * ^Zero all [sqlite3_stmt_scanstatus()] related event counters. * * This API is only available if the library is built with pre-processor * symbol [SQLITE_ENABLE_STMT_SCANSTATUS] defined.

* Zero all counters associated with the sqlite3_stmt_scanstatus() data.

**Native result:** `void`.

**Call shape [`sqlite3_stmt_scanstatus_reset`](../db.lm2#L29403):**

```lm2
db\sql\sqlite3\stmt_scanstatus_reset(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95978) · [sqlite3.h:10846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10846) · [sqlite3.h:10855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10855) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_13d40be35b8d9e79"></a>
## `sqlite3_stmt_scanstatus_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pStmt` | `@sqlite3_stmt` | Prepared statement for which info desired |
| `idx` | `int` | Index of loop to report on |
| `iScanStatusOp` | `int` | Information desired. SQLITE_SCANSTAT_* |
| `flags` | `int` | Mask of flags defined below |
| `pOut` | `@` | Result written here |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_stmt_scanstatus_v2 ( sqlite3_stmt * pStmt , int idx , int iScanStatusOp , int flags , void * pOut )
```

**Native result:** `int`.

**Call shape [`sqlite3_stmt_scanstatus_v2`](../db.lm2#L28170):**

```lm2
db\sql\sqlite3\stmt_scanstatus_v2(input_pStmt input_idx input_iScanStatusOp input_flags input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:10832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10832) · [sqlite3.c:11157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11157) · [sqlite3.c:11156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11156) · [sqlite3.c:11155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11155) · [sqlite3.c:11158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11158) · [sqlite3.c:11154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11154)


<a id="method-capi_07fee3bab546c83b"></a>
## `sqlite3_stmt_status`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `op` | `int` | — |
| `resetFlg` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_stmt_status ( sqlite3_stmt * , int op , int resetFlg )
```

* CAPI3REF: Prepared Statement Status * METHOD: sqlite3_stmt * * ^(Each prepared statement maintains various * [SQLITE_STMTSTATUS counters] that measure the number * of times it has performed specific operations.)^ These counters can * be used to monitor the performance characteristics of the prepared * statements. For example, if the number of table steps greatly exceeds * the number of table searches or result rows, that would tend to indicate * that the prepared statement is using a full table scan rather than * an index. * * ^(This interface is used to retrieve and reset counter values from * a [prepared statement]. The first argument is the prepared statement * object to be interrogated. The second argument * is an integer code for a specific [SQLITE_STMTSTATUS counter] * to be interrogated.)^ * ^The current value of the requested counter is returned. * ^If the resetFlg is true, then the counter is reset to zero after this * interface call returns. * * See also: [sqlite3_status()] and [sqlite3_db_status()].

* Return the value of a status counter for a prepared statement

**Native result:** `int`.

**Call shape [`sqlite3_stmt_status`](../db.lm2#L28152):**

```lm2
db\sql\sqlite3\stmt_status(input_arg1 input_op input_resetFlg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95456) · [sqlite3.h:9300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9300) · [sqlite3.h:9324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9324) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_ad943f5f079f01b0"></a>
## `sqlite3_str_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `zIn` | `const_char_ptr` | — |
| `N` | `int` | — |

```c
SQLITE_API void sqlite3_str_append ( sqlite3_str * , const char * zIn , int N )
```

* Append N bytes of text from z to the StrAccum object. Increase the * size of the memory allocation for StrAccum if necessary.

**Native result:** `void`.

**Call shape [`sqlite3_str_append`](../db.lm2#L28330):**

```lm2
db\sql\sqlite3\str_append(input_arg1 input_zIn input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34025) · [sqlite3.h:8968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8968)


<a id="method-capi_1dc886e4920d8459"></a>
## `sqlite3_str_appendall`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `zIn` | `const_char_ptr` | — |

```c
SQLITE_API void sqlite3_str_appendall ( sqlite3_str * , const char * zIn )
```

* Append the complete text of zero-terminated string z[] to the p string.

**Native result:** `void`.

**Call shape [`sqlite3_str_appendall`](../db.lm2#L28315):**

```lm2
db\sql\sqlite3\str_appendall(input_arg1 input_zIn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34057) · [sqlite3.h:8969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8969)


<a id="method-capi_9cd9a5b19e181814"></a>
## `sqlite3_str_appendchar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `N` | `int` | — |
| `C` | `char` | — |

```c
SQLITE_API void sqlite3_str_appendchar ( sqlite3_str * , int N , char C )
```

* Append N copies of character c to the given string buffer.

**Native result:** `void`.

**Call shape [`sqlite3_str_appendchar`](../db.lm2#L28369):**

```lm2
db\sql\sqlite3\str_appendchar(input_arg1 input_N input_C)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:33990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L33990) · [sqlite3.h:8970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8970)


<a id="method-capi_06b177fcd89cf251"></a>
## `sqlite3_str_appendf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `zFormat` | `const_char_ptr` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
SQLITE_API void sqlite3_str_appendf ( sqlite3_str * , const char * zFormat , ... )
```

* CAPI3REF: Add Content To A Dynamic String * METHOD: sqlite3_str * * These interfaces add or remove content to an sqlite3_str object * previously obtained from [sqlite3_str_new()]. * * ^The [sqlite3_str_appendf(X,F,...)] and * [sqlite3_str_vappendf(X,F,V)] interfaces uses the [built-in printf] * functionality of SQLite to append formatted text onto the end of * [sqlite3_str] object X. * * ^The [sqlite3_str_append(X,S,N)] method appends exactly N bytes from string S * onto the end of the [sqlite3_str] object X. N must be non-negative. * S must contain at least N non-zero bytes of content. To append a * zero-terminated string in its entirety, use the [sqlite3_str_appendall()] * method instead. * * ^The [sqlite3_str_appendall(X,S)] method appends the complete content of * zero-terminated string S onto the end of [sqlite3_str] object X. * * ^The [sqlite3_str_appendchar(X,N,C)] method appends N copies of the * single-byte character C onto the end of [sqlite3_str] object X. * ^This method can be used, for example, to add whitespace indentation. * * ^The [sqlite3_str_reset(X)] method resets the string under construction * inside [sqlite3_str] object X back to zero bytes in length. * * ^The [sqlite3_str_truncate(X,N)] method changes the length of the string * under construction to be N bytes or less. This routine is a no-op if * N is negative or if the string is already N bytes or smaller in size. * * These methods do not return a result code. ^If an error occurs, that fact * is recorded in the [sqlite3_str] object and can be recovered by a * subsequent call to [sqlite3_str_errcode(X)].

**Native result:** `void`.

**Call form `sqlite3_str_appendf`:** variadic arguments require a finite typed specialization

Source: [sqlite3.h:8930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8930) · [sqlite3.h:8966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8966)


<a id="method-capi_64b99ade2e223050"></a>
## `sqlite3_str_errcode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_str_errcode ( sqlite3_str * )
```

* CAPI3REF: Status Of A Dynamic String * METHOD: sqlite3_str * * These interfaces return the current status of an [sqlite3_str] object. * * ^If any prior errors have occurred while constructing the dynamic string * in sqlite3_str X, then the [sqlite3_str_errcode(X)] method will return * an appropriate error code. ^The [sqlite3_str_errcode(X)] method returns * [SQLITE_NOMEM] following any out-of-memory error, or * [SQLITE_TOOBIG] if the size of the dynamic string exceeds * [SQLITE_MAX_LENGTH], or [SQLITE_OK] if there have been no errors. * * ^The [sqlite3_str_length(X)] method returns the current length, in bytes, * of the dynamic string under construction in [sqlite3_str] object X. * ^The length returned by [sqlite3_str_length(X)] does not include the * zero-termination byte. * * ^The [sqlite3_str_value(X)] method returns a pointer to the current * content of the dynamic string under construction in X. The value * returned by [sqlite3_str_value(X)] is managed by the sqlite3_str object X * and might be freed or altered by any subsequent method on the same * [sqlite3_str] object. Applications must not use the pointer returned by * [sqlite3_str_value(X)] after any subsequent method call on the same * object. ^Applications may change the content of the string returned * by [sqlite3_str_value(X)] as long as they do not write into any bytes * outside the range of 0 to [sqlite3_str_length(X)] and do not read or * write any byte after any subsequent sqlite3_str method call.

Return any error code associated with p

**Native result:** `int`.

**Call shape [`sqlite3_str_errcode`](../db.lm2#L29514):**

```lm2
db\sql\sqlite3\str_errcode(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34106) · [sqlite3.h:8974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8974) · [sqlite3.h:9003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9003)


<a id="method-capi_dbb08f54fc5762e7"></a>
## `sqlite3_str_finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

**LMX result type:** `@char`.

```c
SQLITE_API char * sqlite3_str_finish ( sqlite3_str * )
```

* CAPI3REF: Finalize A Dynamic String * DESTRUCTOR: sqlite3_str * * ^The [sqlite3_str_finish(X)] interface destroys the sqlite3_str object X * and returns a pointer to a memory buffer obtained from [sqlite3_malloc64()] * that contains the constructed string. The calling application should * pass the returned value to [sqlite3_free()] to avoid a memory leak. * ^The [sqlite3_str_finish(X)] interface may return a NULL pointer if any * errors were encountered during construction of the string. ^The * [sqlite3_str_finish(X)] interface might also return a NULL pointer if the * string in [sqlite3_str] object X is zero bytes long. * * ^The [sqlite3_str_free(X)] interface destroys both the sqlite3_str object * X and the string content it contains. Calling sqlite3_str_free(X) is * the equivalent of calling [sqlite3_free](sqlite3_str_finish(X)).

Finalize a string created using sqlite3_str_new().

**Native result:** `char *`.

**Call shape [`sqlite3_str_finish`](../db.lm2#L29533):**

```lm2
db\sql\sqlite3\str_finish(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34093) · [sqlite3.h:8876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8876) · [sqlite3.h:8893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8893)


<a id="method-capi_67e7d477d35c9e83"></a>
## `sqlite3_str_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

```c
SQLITE_API void sqlite3_str_free ( sqlite3_str * )
```

* Destroy a dynamically allocate sqlite3_str object and all * of its content, all in one call.

**Native result:** `void`.

**Call shape [`sqlite3_str_free`](../db.lm2#L29548):**

```lm2
db\sql\sqlite3\str_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34146) · [sqlite3.h:8894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8894)


<a id="method-capi_3608b178d2c569a1"></a>
## `sqlite3_str_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_str_length ( sqlite3_str * )
```

Return the current length of p in bytes

**Native result:** `int`.

**Call shape [`sqlite3_str_length`](../db.lm2#L29520):**

```lm2
db\sql\sqlite3\str_length(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34111) · [sqlite3.h:9004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9004)


<a id="method-capi_7f65c1ee63409164"></a>
## `sqlite3_str_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `@sqlite3_str`.

```c
SQLITE_API sqlite3_str * sqlite3_str_new ( sqlite3 * )
```

* CAPI3REF: Create A New Dynamic String Object * CONSTRUCTOR: sqlite3_str * * ^The [sqlite3_str_new(D)] interface allocates and initializes * a new [sqlite3_str] object. To avoid memory leaks, the object returned by * [sqlite3_str_new()] must be freed by a subsequent call to * [sqlite3_str_finish(X)]. * * ^The [sqlite3_str_new(D)] interface always returns a pointer to a * valid [sqlite3_str] object, though in the event of an out-of-memory * error the returned object might be a special singleton that will * silently reject new text, always return SQLITE_NOMEM from * [sqlite3_str_errcode()], always return 0 for * [sqlite3_str_length()], and always return NULL from * [sqlite3_str_finish(X)]. It is always safe to use the value * returned by [sqlite3_str_new(D)] as the sqlite3_str parameter * to any of the other [sqlite3_str] methods. * * The D parameter to [sqlite3_str_new(D)] may be NULL. If the * D parameter in [sqlite3_str_new(D)] is not NULL, then the maximum * length of the string contained in the [sqlite3_str] object will be * the value set for [sqlite3_limit](D,[SQLITE_LIMIT_LENGTH]) instead * of [SQLITE_MAX_LENGTH].

Allocate and initialize a new dynamic string object

**Native result:** `sqlite3_str *`.

**Call shape [`sqlite3_str_new`](../db.lm2#L28941):**

```lm2
db\sql\sqlite3\str_new(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34181) · [sqlite3.h:8849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8849) · [sqlite3.h:8874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8874) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_cde1da168cb4febf"></a>
## `sqlite3_str_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

```c
SQLITE_API void sqlite3_str_reset ( sqlite3_str * )
```

**Native result:** `void`.

**Call shape [`sqlite3_str_reset`](../db.lm2#L29553):**

```lm2
db\sql\sqlite3\str_reset(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:8971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8971)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee1d2526dd9feec2"></a>
## `sqlite3_str_truncate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |
| `N` | `int` | — |

```c
SQLITE_API void sqlite3_str_truncate ( sqlite3_str * , int N )
```

Truncate the text of the string to be no more than N bytes.

**Native result:** `void`.

**Call shape [`sqlite3_str_truncate`](../db.lm2#L28355):**

```lm2
db\sql\sqlite3\str_truncate(input_arg1 input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34116) · [sqlite3.h:8972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8972)


<a id="method-capi_cb53f788c683bfe2"></a>
## `sqlite3_str_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | — |

**LMX result type:** `@char`.

```c
SQLITE_API char * sqlite3_str_value ( sqlite3_str * )
```

Return the current value for p

**Native result:** `char *`.

**Call shape [`sqlite3_str_value`](../db.lm2#L29539):**

```lm2
db\sql\sqlite3\str_value(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34124) · [sqlite3.h:9005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9005)


<a id="method-capi_641e25bec56e7658"></a>
## `sqlite3_str_vappendf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_str` | Accumulate results here |
| `zFormat` | `const_char_ptr` | Format string |
| `arg3` | `va_list` | arguments |

```c
SQLITE_API void sqlite3_str_vappendf ( sqlite3_str * , const char * zFormat , va_list )
```

**Native result:** `void`.

**Call shape [`sqlite3_str_vappendf`](../db.lm2#L28343):**

```lm2
db\sql\sqlite3\str_vappendf(input_arg1 input_zFormat input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:8967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8967) · [sqlite3.c:32938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32938) · [sqlite3.c:32940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32940) · [sqlite3.c:32939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32939)


<a id="method-capi_20ad0f89442680c7"></a>
## `sqlite3_strglob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zGlob` | `const_char_ptr` | — |
| `zStr` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_strglob ( const char * zGlob , const char * zStr )
```

* CAPI3REF: String Globbing

* ^The [sqlite3_strglob(P,X)] interface returns zero if and only if
* string X matches the [GLOB] pattern P.
* ^The definition of [GLOB] pattern matching used in
* [sqlite3_strglob(P,X)] is the same as for the "X GLOB P" operator in the
* SQL dialect understood by SQLite.  ^The [sqlite3_strglob(P,X)] function
* is case sensitive.
*
* Note that this routine returns zero on a match and non-zero if the strings
* do not match, the same as [sqlite3_stricmp()] and [sqlite3_strnicmp()].
*
* See also: [sqlite3_strlike()].

* The sqlite3_strglob() interface.  Return 0 on a match (like strcmp()) and
* non-zero if there is no match.

**Native result:** `int`.

**Call shape [`sqlite3_strglob`](../db.lm2#L24754):**

```lm2
db\sql\sqlite3\strglob(input_zGlob input_zStr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:135134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L135134) · [sqlite3.h:9980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9980) · [sqlite3.h:9995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9995)


<a id="method-capi_3e40f2f0ada8ddf6"></a>
## `sqlite3_stricmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_stricmp ( const char * , const char * )
```

* CAPI3REF: String Comparison * * ^The [sqlite3_stricmp()] and [sqlite3_strnicmp()] APIs allow applications * and extensions to compare the contents of two buffers containing UTF-8 * strings in a case-independent fashion, using the same definition of "case * independence" that SQLite uses internally when comparing identifiers.

* Some systems have stricmp().  Others have strcasecmp().  Because
* there is no consistency, we will define our own.
*
* IMPLEMENTATION-OF: R-30243-02494 The sqlite3_stricmp() and
* sqlite3_strnicmp() APIs allow applications and extensions to compare
* the contents of two buffers containing UTF-8 strings in a
* case-independent fashion, using the same definition of "case
* independence" that SQLite uses internally when comparing identifiers.

**Native result:** `int`.

**Call shape [`sqlite3_stricmp`](../db.lm2#L24703):**

```lm2
db\sql\sqlite3\stricmp(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:37240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L37240) · [sqlite3.h:9969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9969) · [sqlite3.h:9977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9977)


<a id="method-capi_ea04d06b8b29dfa3"></a>
## `sqlite3_strlike`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zGlob` | `const_char_ptr` | — |
| `zStr` | `const_char_ptr` | — |
| `cEsc` | `uint` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_strlike ( const char * zGlob , const char * zStr , unsigned int cEsc )
```

* CAPI3REF: String LIKE Matching

* ^The [sqlite3_strlike(P,X,E)] interface returns zero if and only if
* string X matches the [LIKE] pattern P with escape character E.
* ^The definition of [LIKE] pattern matching used in
* [sqlite3_strlike(P,X,E)] is the same as for the "X LIKE P ESCAPE E"
* operator in the SQL dialect understood by SQLite.  ^For "X LIKE P" without
* the ESCAPE clause, set the E parameter of [sqlite3_strlike(P,X,E)] to 0.
* ^As with the LIKE operator, the [sqlite3_strlike(P,X,E)] function is case
* insensitive - equivalent upper and lower case ASCII characters match
* one another.
*
* ^The [sqlite3_strlike(P,X,E)] function matches Unicode characters, though
* only ASCII characters are case folded.
*
* Note that this routine returns zero on a match and non-zero if the strings
* do not match, the same as [sqlite3_stricmp()] and [sqlite3_strnicmp()].
*
* See also: [sqlite3_strglob()].

* The sqlite3_strlike() interface.  Return 0 on a match and non-zero for
* a miss - like strcmp().

**Native result:** `int`.

**Call shape [`sqlite3_strlike`](../db.lm2#L24973):**

```lm2
db\sql\sqlite3\strlike(input_zGlob input_zStr input_cEsc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:135148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L135148) · [sqlite3.h:9997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9997) · [sqlite3.h:10018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10018)


<a id="method-capi_2841b43ff93c2bf7"></a>
## `sqlite3_strnicmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_strnicmp ( const char * , const char * , int )
```

**Native result:** `int`.

**Call shape [`sqlite3_strnicmp`](../db.lm2#L24958):**

```lm2
db\sql\sqlite3\strnicmp(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:9978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9978)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be40c48c9e581b5c"></a>
## `sqlite3_system_errno`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_system_errno ( sqlite3 * )
```

* CAPI3REF: Low-level system error code * METHOD: sqlite3 * * ^Attempt to return the underlying operating system error code or error * number that caused the most recent I/O error or failure to open a file. * The return value is OS-dependent. For example, on unix systems, after * [sqlite3_open_v2()] returns [SQLITE_CANTOPEN], this interface could be * called to get back the underlying "errno" that caused the problem, such * as ENOSPC, EAUTH, EISDIR, and so forth.

**Native result:** `int`.

**Call shape [`sqlite3_system_errno`](../db.lm2#L28895):**

```lm2
db\sql\sqlite3\system_errno(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11007) · [sqlite3.h:11018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11018) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a6263351cbaf2f47"></a>
## `sqlite3_table_column_metadata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Connection handle |
| `zDbName` | `const_char_ptr` | Database name or NULL |
| `zTableName` | `const_char_ptr` | Table name |
| `zColumnName` | `const_char_ptr` | Column name |
| `pzDataType` | `const_char_ptr_ptr` | OUTPUT: Declared data type |
| `pzCollSeq` | `const_char_ptr_ptr` | OUTPUT: Collation sequence name |
| `pNotNull` | `@int` | OUTPUT: True if NOT NULL constraint exists |
| `pPrimaryKey` | `@int` | OUTPUT: True if column part of PK |
| `pAutoinc` | `@int` | OUTPUT: True if column is auto-increment |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_table_column_metadata ( sqlite3 * db , const char * zDbName , const char * zTableName , const char * zColumnName , char const * * pzDataType , char const * * pzCollSeq , int * pNotNull , int * pPrimaryKey , int * pAutoinc )
```

* CAPI3REF: Extract Metadata About A Column Of A Table * METHOD: sqlite3 * * ^(The sqlite3_table_column_metadata(X,D,T,C,....) routine returns * information about column C of table T in database D * on [database connection] X.)^ ^The sqlite3_table_column_metadata() * interface returns SQLITE_OK and fills in the non-NULL pointers in * the final five arguments with appropriate values if the specified * column exists. ^The sqlite3_table_column_metadata() interface returns * SQLITE_ERROR if the specified column does not exist. * ^If the column-name parameter to sqlite3_table_column_metadata() is a * NULL pointer, then this routine simply checks for the existence of the * table and returns SQLITE_OK if the table exists and SQLITE_ERROR if it * does not. If the table name parameter T in a call to * sqlite3_table_column_metadata(X,D,T,C,...) is NULL then the result is * undefined behavior. * * ^The column is identified by the second, third and fourth parameters to * this function. ^(The second parameter is either the name of the database * (i.e. "main", "temp", or an attached database) containing the specified * table or NULL.)^ ^If it is NULL, then all attached databases are searched * for the table using the same algorithm used by the database engine to * resolve unqualified table references. * * ^The third and fourth parameters to this function are the table and column * name of the desired column, respectively. * * ^Metadata is returned by writing to the memory locations passed as the 5th * and subsequent parameters to this function. ^Any of these arguments may be * NULL, in which case the corresponding element of metadata is omitted. * * ^( * <table border="1"> * <tr><th> Parameter <th> Output Type <th> Description * * <tr><td> 5th <td> const char* <td> Data type * <tr><td> 6th <td> const char* <td> Name of default collation sequence * <tr><td> 7th <td> int <td> True if column has a NOT NULL constraint * <tr><td> 8th <td> int <td> True if column is part of the PRIMARY KEY * <tr><td> 9th <td> int <td> True if column is [AUTOINCREMENT] * </table> * )^ * * ^The memory pointed to by the character pointers returned for the * declaration type and collation sequence is valid until the next * call to any SQLite API function. * * ^If the specified table is actually a view, an [error code] is returned. * * ^If the specified column is "rowid", "oid" or "_rowid_" and the table * is not a [WITHOUT ROWID] table and an * [INTEGER PRIMARY KEY] column has been explicitly declared, then the output * parameters are set for the explicitly declared column. ^(If there is no * [INTEGER PRIMARY KEY] column, then the outputs * for the [rowid] are set as follows: * * * data type: "INTEGER" * collation sequence: "BINARY" * not null: 0 * primary key: 1 * auto increment: 0 * )^ * * ^This function causes all database schemas to be read from disk and * parsed, if that has not already been done, and returns an error if * any errors are encountered while loading the schema.

**Native result:** `int`.

**Call shape [`sqlite3_table_column_metadata`](../db.lm2#L25831):**

```lm2
db\sql\sqlite3\table_column_metadata(input_db input_zDbName input_zTableName input_zColumnName input_pzDataType input_pzCollSeq input_pNotNull input_pPrimaryKey input_pAutoinc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:7498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7498) · [sqlite3.h:7567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7567) · [sqlite3.c:7889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7889) · [sqlite3.c:7897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7897) · [sqlite3.c:7895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7895) · [sqlite3.c:7896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7896) · [sqlite3.c:7894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7894) · [sqlite3.c:7893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7893) · [sqlite3.c:7892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7892) · [sqlite3.c:7890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7890) · [sqlite3.c:7891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7891)


<a id="method-capi_3621e8f42a778bb4"></a>
## `sqlite3_test_control`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `op` | `int` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_test_control ( int op , ... )
```

* CAPI3REF: Testing Interface * * ^The sqlite3_test_control() interface is used to read out internal * state of SQLite and to inject faults into SQLite for testing * purposes. ^The first parameter is an operation code that determines * the number, meaning, and operation of all subsequent parameters. * * This interface is not for use by applications. It exists solely * for verifying the correct operation of the SQLite library. Depending * on how the SQLite library is compiled, this interface might not exist. * * The details of the operation codes, their meanings, the parameters * they take, and what they do are all subject to change without notice. * Unlike most of the SQLite API, this function is not guaranteed to * operate consistently from one release to the next.

**Native result:** `int`.

**Call form `sqlite3_test_control`:** variadic arguments require a finite typed specialization

Source: [sqlite3.h:8711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8711) · [sqlite3.h:8728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8728)


<a id="method-capi_7e5d7b46288fb594"></a>
## `sqlite3_thread_cleanup`

### Arguments

No arguments.

```c
SQLITE_API SQLITE_DEPRECATED void sqlite3_thread_cleanup ( void )
```

* This is a convenience routine that makes sure that all thread-specific * data for this thread has been deallocated. * * SQLite no longer uses thread-specific data so this routine is now a * no-op. It is retained for historical compatibility.

**Native result:** `void`.

**Call shape [`sqlite3_thread_cleanup`](../db.lm2#L28701):**

```lm2
db\sql\sqlite3\thread_cleanup()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:192416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192416) · [sqlite3.h:6056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6056)


<a id="method-capi_a59156859c2773f6"></a>
## `sqlite3_threadsafe`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_threadsafe ( void )
```

* CAPI3REF: Test To See If The Library Is Threadsafe * * ^The sqlite3_threadsafe() function returns zero if and only if * SQLite was compiled with mutexing code omitted due to the * [SQLITE_THREADSAFE] compile-time option being set to 0. * * SQLite can be compiled with or without mutexes. When * the [SQLITE_THREADSAFE] C preprocessor macro is 1 or 2, mutexes * are enabled and SQLite is threadsafe. When the * [SQLITE_THREADSAFE] macro is 0, * the mutexes are omitted. Without the mutexes, it is not safe * to use SQLite concurrently from more than one thread. * * Enabling mutexes incurs a measurable performance penalty. * So if speed is of utmost importance, it makes sense to disable * the mutexes. But for maximum safety, mutexes should be enabled. * ^The default behavior is for mutexes to be enabled. * * This interface can be used by an application to make sure that the * version of SQLite that it is linking against was compiled with * the desired setting of the [SQLITE_THREADSAFE] macro. * * This interface only reports on the compile-time mutex setting * of the [SQLITE_THREADSAFE] flag. If SQLite is compiled with * SQLITE_THREADSAFE=1 or =2 then mutexes are enabled by default but * can be fully or partially disabled using a call to [sqlite3_config()] * with the verbs [SQLITE_CONFIG_SINGLETHREAD], [SQLITE_CONFIG_MULTITHREAD], * or [SQLITE_CONFIG_SERIALIZED]. ^(The return value of the * sqlite3_threadsafe() function shows only the compile-time setting of * thread safety, not any run-time changes to that setting made by * sqlite3_config(). In other words, the return value from sqlite3_threadsafe() * is unchanged by calls to sqlite3_config().)^ * * See the [threading mode] documentation for additional information.

IMPLEMENTATION-OF: R-20790-14025 The sqlite3_threadsafe() function returns
* zero if and only if SQLite was compiled with mutexing code omitted due to
* the SQLITE_THREADSAFE compile-time option being set to 0.

**Native result:** `int`.

**Call shape [`sqlite3_threadsafe`](../db.lm2#L28672):**

```lm2
db\sql\sqlite3\threadsafe()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sqlite3.c:188464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188464) · [sqlite3.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L223) · [sqlite3.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L259)


<a id="method-capi_0b410960c3b003dc"></a>
## `sqlite3_total_changes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_total_changes ( sqlite3 * )
```

* CAPI3REF: Total Number Of Rows Modified * METHOD: sqlite3 * * ^These functions return the total number of rows inserted, modified or * deleted by all [INSERT], [UPDATE] or [DELETE] statements completed * since the database connection was opened, including those executed as * part of trigger programs. The two functions are identical except for the * type of the return value and that if the number of rows modified by the * connection exceeds the maximum value supported by type "int", then * the return value of sqlite3_total_changes() is undefined. ^Executing * any other type of SQL statement does not affect the value returned by * sqlite3_total_changes(). * * ^Changes made as part of [foreign key actions] are included in the * count, but those made as part of REPLACE constraint resolution are * not. ^Changes to a view that are intercepted by INSTEAD OF triggers * are not counted. * * The [sqlite3_total_changes(D)] interface only reports the number * of rows that changed due to SQL statement run against database * connection D. Any changes by other database connections are ignored. * To detect changes against a database file from other database * connections use the [PRAGMA data_version] command or the * [SQLITE_FCNTL_DATA_VERSION] [file control]. * * If a separate thread makes changes on the same database connection * while [sqlite3_total_changes()] is running then the value * returned is unpredictable and not meaningful. * * See also: * <ul> * <li> the [sqlite3_changes()] interface * <li> the [count_changes pragma] * <li> the [changes() SQL function] * <li> the [data_version pragma] * <li> the [SQLITE_FCNTL_DATA_VERSION] [file control] * </ul>

**Native result:** `int`.

**Call shape [`sqlite3_total_changes`](../db.lm2#L28905):**

```lm2
db\sql\sqlite3\total_changes(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:2873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2873) · [sqlite3.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2912) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_5057742a6b982903"></a>
## `sqlite3_total_changes64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_total_changes64 ( sqlite3 * )
```

* Return the number of changes since the database handle was opened.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_total_changes64`](../db.lm2#L28969):**

```lm2
db\sql\sqlite3\total_changes64(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189534) · [sqlite3.h:2913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2913) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_2f75708a205ba65e"></a>
## `sqlite3_trace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `xTrace` | `sqlite3_trace_xTrace_callback` | — |
| `arg3` | `@` | — |

**LMX result type:** `@`.

```c
SQLITE_API SQLITE_DEPRECATED void * sqlite3_trace ( sqlite3 * , void ( * xTrace ) ( void * , const char * ) , void * )
```

* CAPI3REF: Deprecated Tracing And Profiling Functions * DEPRECATED * * These routines are deprecated. Use the [sqlite3_trace_v2()] interface * instead of the routines described here. * * These routines register callback functions that can be used for * tracing and profiling the execution of SQL statements. * * ^The callback function registered by sqlite3_trace() is invoked at * various times when an SQL statement is being run by [sqlite3_step()]. * ^The sqlite3_trace() callback is invoked with a UTF-8 rendering of the * SQL statement text as the statement first begins executing. * ^(Additional sqlite3_trace() callbacks might occur * as each triggered subprogram is entered. The callbacks for triggers * contain a UTF-8 SQL comment that identifies the trigger.)^ * * The [SQLITE_TRACE_SIZE_LIMIT] compile-time option can be used to limit * the length of [bound parameter] expansion in the output of sqlite3_trace(). * * ^The callback function registered by sqlite3_profile() is invoked * as each SQL statement finishes. ^The profile callback contains * the original statement text and an estimate of wall-clock time * of how long that statement took to run. ^The profile callback * time is in units of nanoseconds, however the current implementation * is only capable of millisecond resolution so the six least significant * digits in the time are meaningless. Future versions of SQLite * might provide greater resolution on the profiler callback. Invoking * either [sqlite3_trace()] or [sqlite3_trace_v2()] will cancel the * profile callback.

* Register a trace function.  The pArg from the previously registered trace
* is returned.
*
* A NULL trace function means that no tracing is executes.  A non-NULL
* trace is a pointer to a function that is invoked at the start of each
* SQL statement.

**Native result:** `void *`.

**Call shape [`sqlite3_trace`](../db.lm2#L27595):**

```lm2
db\sql\sqlite3\trace(input_arg1 input_xTrace input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190633) · [sqlite3.h:3577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3577) · [sqlite3.h:3609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3609) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_81c77d997f16dfd1"></a>
## `sqlite3_trace_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | Trace this connection |
| `uMask` | `uint` | Mask of events to be traced |
| `xCallback` | `sqlite3_trace_v2_xCallback_callback` | Callback to invoke |
| `pCtx` | `@` | Context |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_trace_v2 ( sqlite3 * , unsigned uMask , int ( * xCallback ) ( unsigned , void * , void * , void * ) , void * pCtx )
```

* CAPI3REF: SQL Trace Hook * METHOD: sqlite3 * * ^The sqlite3_trace_v2(D,M,X,P) interface registers a trace callback * function X against [database connection] D, using property mask M * and context pointer P. ^If the X callback is * NULL or if the M mask is zero, then tracing is disabled. The * M argument should be the bitwise OR-ed combination of * zero or more [SQLITE_TRACE] constants. * * ^Each call to either sqlite3_trace(D,X,P) or sqlite3_trace_v2(D,M,X,P) * overrides (cancels) all prior calls to sqlite3_trace(D,X,P) or * sqlite3_trace_v2(D,M,X,P) for the [database connection] D. Each * database connection may have at most one trace callback. * * ^The X callback is invoked whenever any of the events identified by * mask M occur. ^The integer return value from the callback is currently * ignored, though this may change in future releases. Callback * implementations should return zero to ensure future compatibility. * * ^A trace callback is invoked with four arguments: callback(T,C,P,X). * ^The T argument is one of the [SQLITE_TRACE] * constants to indicate why the callback was invoked. * ^The C argument is a copy of the context pointer. * The P and X arguments are pointers whose meanings depend on T. * * The sqlite3_trace_v2() interface is intended to replace the legacy * interfaces [sqlite3_trace()] and [sqlite3_profile()], both of which * are deprecated.

**Native result:** `int`.

**Call shape [`sqlite3_trace_v2`](../db.lm2#L28389):**

```lm2
db\sql\sqlite3\trace_v2(input_arg1 input_uMask input_xCallback input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3671) · [sqlite3.h:3702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3702) · [sqlite3.c:190664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190664) · [sqlite3.c:190667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190667) · [sqlite3.c:190665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190665) · [sqlite3.c:190666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190666)


<a id="method-capi_424b9c201b1e612b"></a>
## `sqlite3_transfer_bindings`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |
| `arg2` | `@sqlite3_stmt` | Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized. |

**LMX result type:** `int`.

```c
SQLITE_API SQLITE_DEPRECATED int sqlite3_transfer_bindings ( sqlite3_stmt * , sqlite3_stmt * )
```

* Deprecated external interface. Internal/core SQLite code * should call sqlite3TransferBindings. * * It is misuse to call this routine with statements from different * database connections. But as this is a deprecated interface, we * will not bother to check for that condition. * * If the two statements contain a different number of bindings, then * an SQLITE_ERROR is returned. Nothing else can go wrong, so otherwise * SQLITE_OK is returned.

**Native result:** `int`.

**Call shape [`sqlite3_transfer_bindings`](../db.lm2#L29324):**

```lm2
db\sql\sqlite3\transfer_bindings(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:95332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95332) · [sqlite3.h:6054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6054) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)


<a id="method-capi_bb556cbb09b13990"></a>
## `sqlite3_txn_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zSchema` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_txn_state ( sqlite3 * , const char * zSchema )
```

* CAPI3REF: Determine the transaction state of a database * METHOD: sqlite3 * * ^The sqlite3_txn_state(D,S) interface returns the current * [transaction state] of schema S in database connection D. ^If S is NULL, * then the highest transaction state of any schema on database connection D * is returned. Transaction states are (in order of lowest to highest): * <ol> * <li value="0"> SQLITE_TXN_NONE * <li value="1"> SQLITE_TXN_READ * <li value="2"> SQLITE_TXN_WRITE * </ol> * ^If the S argument to sqlite3_txn_state(D,S) is not the name of * a valid schema, then -1 is returned.

* Return the transaction state for a single databse, or the maximum
* transaction state over all attached databases if zSchema is null.

**Native result:** `int`.

**Call shape [`sqlite3_txn_state`](../db.lm2#L25743):**

```lm2
db\sql\sqlite3\txn_state(input_arg1 input_zSchema)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:189696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189696) · [sqlite3.h:7097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7097) · [sqlite3.h:7113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7113) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_fd4a7633271393c9"></a>
## `sqlite3_unlock_notify`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pBlocked` | `@sqlite3` | Waiting connection |
| `xNotify` | `sqlite3_unlock_notify_xNotify_callback` | Callback function to invoke |
| `pNotifyArg` | `@` | Argument to pass to xNotify |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_unlock_notify ( sqlite3 * pBlocked , void ( * xNotify ) ( void * * apArg , int nArg ) , void * pNotifyArg )
```

* CAPI3REF: Unlock Notification * METHOD: sqlite3 * * ^When running in shared-cache mode, a database operation may fail with * an [SQLITE_LOCKED] error if the required locks on the shared-cache or * individual tables within the shared-cache cannot be obtained. See * [SQLite Shared-Cache Mode] for a description of shared-cache locking. * ^This API may be used to register a callback that SQLite will invoke * when the connection currently holding the required lock relinquishes it. * ^This API is only available if the library was compiled with the * [SQLITE_ENABLE_UNLOCK_NOTIFY] C-preprocessor symbol defined. * * See Also: [Using the SQLite Unlock Notification Feature]. * * ^Shared-cache locks are released when a database connection concludes * its current transaction, either by committing it or rolling it back. * * ^When a connection (known as the blocked connection) fails to obtain a * shared-cache lock and SQLITE_LOCKED is returned to the caller, the * identity of the database connection (the blocking connection) that * has locked the required resource is stored internally. ^After an * application receives an SQLITE_LOCKED error, it may call the * sqlite3_unlock_notify() method with the blocked connection handle as * the first argument to register for a callback that will be invoked * when the blocking connection's current transaction is concluded. ^The * callback is invoked from within the [sqlite3_step] or [sqlite3_close] * call that concludes the blocking connection's transaction. * * ^(If sqlite3_unlock_notify() is called in a multi-threaded application, * there is a chance that the blocking connection will have already * concluded its transaction by the time sqlite3_unlock_notify() is invoked. * If this happens, then the specified callback is invoked immediately, * from within the call to sqlite3_unlock_notify().)^ * * ^If the blocked connection is attempting to obtain a write-lock on a * shared-cache table, and more than one other connection currently holds * a read-lock on the same table, then SQLite arbitrarily selects one of * the other connections to use as the blocking connection. * * ^(There may be at most one unlock-notify callback registered by a * blocked connection. If sqlite3_unlock_notify() is called when the * blocked connection already has a registered unlock-notify callback, * then the new callback replaces the old.)^ ^If sqlite3_unlock_notify() is * called with a NULL pointer as its second argument, then any existing * unlock-notify callback is canceled. ^The blocked connection's * unlock-notify callback may also be canceled by closing the blocked * connection using [sqlite3_close()]. * * The unlock-notify callback is not reentrant. If an application invokes * any sqlite3_xxx API functions from within an unlock-notify callback, a * crash or deadlock may be the result. * * ^Unless deadlock is detected (see below), sqlite3_unlock_notify() always * returns SQLITE_OK. * * Callback Invocation Details * * When an unlock-notify callback is registered, the application provides a * single void* pointer that is passed to the callback when it is invoked. * However, the signature of the callback function allows SQLite to pass * it an array of void* context pointers. The first argument passed to * an unlock-notify callback is a pointer to an array of void* pointers, * and the second is the number of entries in the array. * * When a blocking connection's transaction is concluded, there may be * more than one blocked connection that has registered for an unlock-notify * callback. ^If two or more such blocked connections have specified the * same callback function, then instead of invoking the callback function * multiple times, it is invoked once with the set of void* context pointers * specified by the blocked connections bundled together into an array. * This gives the application an opportunity to prioritize any actions * related to the set of unblocked database connections. * * Deadlock Detection * * Assuming that after registering for an unlock-notify callback a * database waits for the callback to be issued before taking any further * action (a reasonable assumption), then using this API may cause the * application to deadlock. For example, if connection X is waiting for * connection Y's transaction to be concluded, and similarly connection * Y is waiting on connection X's transaction, then neither connection * will proceed and the system may remain deadlocked indefinitely. * * To avoid this scenario, the sqlite3_unlock_notify() performs deadlock * detection. ^If a given call to sqlite3_unlock_notify() would put the * system in a deadlocked state, then SQLITE_LOCKED is returned and no * unlock-notify callback is registered. The system is said to be in * a deadlocked state if connection A has registered for an unlock-notify * callback on the conclusion of connection B's transaction, and connection * B has itself registered for an unlock-notify callback when connection * A's transaction is concluded. ^Indirect deadlock is also detected, so * the system is also considered to be deadlocked if connection B has * registered for an unlock-notify callback on the conclusion of connection * C's transaction, where connection C is waiting on connection A. ^Any * number of levels of indirection are allowed. * * The "DROP TABLE" Exception * * When a call to [sqlite3_step()] returns SQLITE_LOCKED, it is almost * always appropriate to call sqlite3_unlock_notify(). There is however, * one exception. When executing a "DROP TABLE" or "DROP INDEX" statement, * SQLite checks if there are any currently executing SELECT statements * that belong to the same connection. If there are, SQLITE_LOCKED is * returned. In this case there is no "blocking connection", so invoking * sqlite3_unlock_notify() results in the unlock-notify callback being * invoked immediately. If the application then re-attempts the "DROP TABLE" * or "DROP INDEX" query, an infinite loop might be the result. * * One way around this problem is to check the extended error code returned * by an sqlite3_step() call. ^(If there is a blocking connection, then the * extended error code is set to SQLITE_LOCKED_SHAREDCACHE. Otherwise, in * the special "DROP TABLE/INDEX" case, the extended error code is just * SQLITE_LOCKED.)^

**Native result:** `int`.

**Call shape [`sqlite3_unlock_notify`](../db.lm2#L27613):**

```lm2
db\sql\sqlite3\unlock_notify(input_pBlocked input_xNotify input_pNotifyArg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:9847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9847) · [sqlite3.h:9962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9962) · [sqlite3.c:10284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10284) · [sqlite3.c:10286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10286) · [sqlite3.c:10285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10285)


<a id="method-capi_91317f692dd5b388"></a>
## `sqlite3_update_hook`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `arg2` | `sqlite3_update_hook_arg2_callback` | — |
| `arg3` | `@` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_update_hook ( sqlite3 * , void ( * ) ( void * , int , char const * , char const * , sqlite3_int64 ) , void * )
```

* CAPI3REF: Data Change Notification Callbacks * METHOD: sqlite3 * * ^The sqlite3_update_hook() interface registers a callback function * with the [database connection] identified by the first argument * to be invoked whenever a row is updated, inserted or deleted in * a [rowid table]. * ^Any callback set by a previous call to this function * for the same database connection is overridden. * * ^The second argument is a pointer to the function to invoke when a * row is updated, inserted or deleted in a rowid table. * ^The update hook is disabled by invoking sqlite3_update_hook() * with a NULL pointer as the second parameter. * ^The first argument to the callback is a copy of the third argument * to sqlite3_update_hook(). * ^The second callback argument is one of [SQLITE_INSERT], [SQLITE_DELETE], * or [SQLITE_UPDATE], depending on the operation that caused the callback * to be invoked. * ^The third and fourth arguments to the callback contain pointers to the * database and table name containing the affected row. * ^The final callback parameter is the [rowid] of the row. * ^In the case of an update, this is the [rowid] after the update takes place. * * ^(The update hook is not invoked when internal system tables are * modified (i.e. sqlite_sequence).)^ * ^The update hook is not invoked when [WITHOUT ROWID] tables are modified. * * ^In the current implementation, the update hook * is not invoked when conflicting rows are deleted because of an * [ON CONFLICT | ON CONFLICT REPLACE] clause. ^Nor is the update hook * invoked when rows are deleted using the [truncate optimization]. * The exceptions defined in this paragraph might change in a future * release of SQLite. * * Whether the update hook is invoked before or after the * corresponding change is currently unspecified and may differ * depending on the type of change. Do not rely on the order of the * hook call with regards to the final result of the operation which * triggers the hook. * * The update hook implementation must not do anything that will modify * the database connection that invoked the update hook. Any actions * to modify the database connection must be deferred until after the * completion of the [sqlite3_step()] call that triggered the update hook. * Note that [sqlite3_prepare_v2()] and [sqlite3_step()] both modify their * database connections for the meaning of "modify" in this paragraph. * * ^The sqlite3_update_hook(D,C,P) function * returns the P argument from the previous call * on the same [database connection] D, or NULL for * the first call on D. * * See also the [sqlite3_commit_hook()], [sqlite3_rollback_hook()], * and [sqlite3_preupdate_hook()] interfaces.

**Native result:** `void *`.

**Call shape [`sqlite3_update_hook`](../db.lm2#L27632):**

```lm2
db\sql\sqlite3\update_hook(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:7280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7280) · [sqlite3.h:7337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7337) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_5900abc2d7735c9b"></a>
## `sqlite3_uri_boolean`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `sqlite3_filename` | — |
| `zParam` | `const_char_ptr` | — |
| `bDefault` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_uri_boolean ( sqlite3_filename z , const char * zParam , int bDefault )
```

**Native result:** `int`.

**Call shape [`sqlite3_uri_boolean`](../db.lm2#L28473):**

```lm2
db\sql\sqlite3\uri_boolean(input_z input_zParam input_bDefault)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fb2baf64b4c94840"></a>
## `sqlite3_uri_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `sqlite3_filename` | — |
| `arg2` | `const_char_ptr` | — |
| `arg3` | `sqlite3_int64` | — |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_uri_int64 ( sqlite3_filename , const char * , sqlite3_int64 )
```

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_uri_int64`](../db.lm2#L28487):**

```lm2
db\sql\sqlite3\uri_int64(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f8e6219babec8ef6"></a>
## `sqlite3_uri_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `sqlite3_filename` | — |
| `N` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_uri_key ( sqlite3_filename z , int N )
```

**Native result:** `const char *`.

**Call shape [`sqlite3_uri_key`](../db.lm2#L28499):**

```lm2
db\sql\sqlite3\uri_key(input_z input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e821ff11397cf67c"></a>
## `sqlite3_uri_parameter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `sqlite3_filename` | — |
| `zParam` | `const_char_ptr` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_uri_parameter ( sqlite3_filename z , const char * zParam )
```

* CAPI3REF: Obtain Values For URI Parameters * * These are utility routines, useful to [VFS|custom VFS implementations], * that check if a database file was a URI that contained a specific query * parameter, and if so obtains the value of that query parameter. * * The first parameter to these interfaces (hereafter referred to * as F) must be one of: * <ul> * <li> A database filename pointer created by the SQLite core and * passed into the xOpen() method of a VFS implementation, or * <li> A filename obtained from [sqlite3_db_filename()], or * <li> A new filename constructed using [sqlite3_create_filename()]. * </ul> * If the F parameter is not one of the above, then the behavior is * undefined and probably undesirable. Older versions of SQLite were * more tolerant of invalid F parameters than newer versions. * * If F is a suitable filename (as described in the previous paragraph) * and if P is the name of the query parameter, then * sqlite3_uri_parameter(F,P) returns the value of the P * parameter if it exists or a NULL pointer if P does not appear as a * query parameter on F. If P is a query parameter of F and it * has no explicit value, then sqlite3_uri_parameter(F,P) returns * a pointer to an empty string. * * The sqlite3_uri_boolean(F,P,B) routine assumes that P is a boolean * parameter and returns true (1) or false (0) according to the value * of P. The sqlite3_uri_boolean(F,P,B) routine returns true (1) if the * value of query parameter P is one of "yes", "true", or "on" in any * case or if the value begins with a non-zero number. The * sqlite3_uri_boolean(F,P,B) routines returns false (0) if the value of * query parameter P is one of "no", "false", or "off" in any case or * if the value begins with a numeric zero. If P is not a query * parameter on F or if the value of P does not match any of the * above, then sqlite3_uri_boolean(F,P,B) returns (B!=0). * * The sqlite3_uri_int64(F,P,D) routine converts the value of P into a * 64-bit signed integer and returns that integer, or D if P does not * exist or if the value of P is something other than an integer. * * The sqlite3_uri_key(F,N) returns a pointer to the name (not * the value) of the N-th query parameter for filename F, or a NULL * pointer if N is less than zero or greater than the number of query * parameters minus 1. The N value is zero-based so N should be 0 to obtain * the name of the first query parameter, 1 for the second parameter, and * so forth. * * If F is a NULL pointer, then sqlite3_uri_parameter(F,P) returns NULL and * sqlite3_uri_boolean(F,P,B) returns B. If F is not a NULL pointer and * is not a database file pathname pointer that the SQLite core passed * into the xOpen VFS method, then the behavior of this routine is undefined * and probably undesirable. * * Beginning with SQLite [version 3.31.0] ([dateof:3.31.0]) the input F * parameter can also be the name of a rollback journal file or WAL file * in addition to the main database file. Prior to version 3.31.0, these * routines would only work if F was the name of the main database file. * When the F parameter is the name of the rollback journal or WAL file, * it has access to all the same query parameters as were found on the * main database file. * * See the [URI filename] documentation for additional information.

**Native result:** `const char *`.

**Call shape [`sqlite3_uri_parameter`](../db.lm2#L28459):**

```lm2
db\sql\sqlite3\uri_parameter(input_z input_zParam)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:4043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4043) · [sqlite3.h:4108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4108)


<a id="method-capi_0f5215826561f752"></a>
## `sqlite3_user_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_user_data ( sqlite3_context * )
```

* CAPI3REF: User Data For Functions * METHOD: sqlite3_context * * ^The sqlite3_user_data() interface returns a copy of * the pointer that was the pUserData parameter (the 5th parameter) * of the [sqlite3_create_function()] * and [sqlite3_create_function16()] routines that originally * registered the application defined function. * * This routine must be called from the same thread in which * the application-defined function is running.

* Extract the user data from a sqlite3_context structure and return a
* pointer to it.

**Native result:** `void *`.

**Call shape [`sqlite3_user_data`](../db.lm2#L29124):**

```lm2
db\sql\sqlite3\user_data(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94274) · [sqlite3.h:6305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6305) · [sqlite3.h:6318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6318) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_4c9fc04ef8337d24"></a>
## `sqlite3_value_blob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_value_blob ( sqlite3_value * )
```

* CAPI3REF: Obtaining SQL Values * METHOD: sqlite3_value * * Summary: * <table border=0 cellpadding=0 cellspacing=0> * <tr><td> sqlite3_value_blob <td>→<td>BLOB value * <tr><td> sqlite3_value_double <td>→<td>REAL value * <tr><td> sqlite3_value_int <td>→<td>32-bit INTEGER value * <tr><td> sqlite3_value_int64 <td>→<td>64-bit INTEGER value * <tr><td> sqlite3_value_pointer <td>→<td>Pointer value * <tr><td> sqlite3_value_text <td>→<td>UTF-8 TEXT value * <tr><td> sqlite3_value_text16 <td>→<td>UTF-16 TEXT value in * the native byteorder * <tr><td> sqlite3_value_text16be <td>→<td>UTF-16be TEXT value * <tr><td> sqlite3_value_text16le <td>→<td>UTF-16le TEXT value * <tr><td> <td> <td> * <tr><td> sqlite3_value_bytes <td>→<td>Size of a BLOB * or a UTF-8 TEXT in bytes * <tr><td> sqlite3_value_bytes16 * <td>→ <td>Size of UTF-16 * TEXT in bytes * <tr><td> sqlite3_value_type <td>→<td>Default * datatype of the value * <tr><td> sqlite3_value_numeric_type * <td>→ <td>Best numeric datatype of the value * <tr><td> sqlite3_value_nochange * <td>→ <td>True if the column is unchanged in an UPDATE * against a virtual table. * <tr><td> sqlite3_value_frombind * <td>→ <td>True if value originated from a [bound parameter] * </table> * * Details: * * These routines extract type, size, and content information from * [protected sqlite3_value] objects. Protected sqlite3_value objects * are used to pass parameter information into the functions that * implement [application-defined SQL functions] and [virtual tables]. * * These routines work only with [protected sqlite3_value] objects. * Any attempt to use these routines on an [unprotected sqlite3_value] * is not threadsafe. * * ^These routines work just like the corresponding [column access functions] * except that these routines take a single [protected sqlite3_value] object * pointer instead of a [sqlite3_stmt*] pointer and an integer column number. * * ^The sqlite3_value_text16() interface extracts a UTF-16 string * in the native byte-order of the host machine. ^The * sqlite3_value_text16be() and sqlite3_value_text16le() interfaces * extract UTF-16 strings as big-endian and little-endian respectively. * * ^If [sqlite3_value] object V was initialized * using [sqlite3_bind_pointer(S,I,P,X,D)] or [sqlite3_result_pointer(C,P,X,D)] * and if X and Y are strings that compare equal according to strcmp(X,Y), * then sqlite3_value_pointer(V,Y) will return the pointer P. ^Otherwise, * sqlite3_value_pointer(V,Y) returns a NULL. The sqlite3_bind_pointer() * routine is part of the [pointer passing interface] added for SQLite 3.20.0. * * ^(The sqlite3_value_type(V) interface returns the * [SQLITE_INTEGER | datatype code] for the initial datatype of the * [sqlite3_value] object V. The returned value is one of [SQLITE_INTEGER], * [SQLITE_FLOAT], [SQLITE_TEXT], [SQLITE_BLOB], or [SQLITE_NULL].)^ * Other interfaces might change the datatype for an sqlite3_value object. * For example, if the datatype is initially SQLITE_INTEGER and * sqlite3_value_text(V) is called to extract a text value for that * integer, then subsequent calls to sqlite3_value_type(V) might return * SQLITE_TEXT. Whether or not a persistent internal datatype conversion * occurs is undefined and may change from one release of SQLite to the next. * * ^(The sqlite3_value_numeric_type() interface attempts to apply * numeric affinity to the value. This means that an attempt is * made to convert the value to an integer or floating point. If * such a conversion is possible without loss of information (in other * words, if the value is a string that looks like a number) * then the conversion is performed. Otherwise no conversion occurs. * The [SQLITE_INTEGER | datatype] after conversion is returned.)^ * * ^Within the [xUpdate] method of a [virtual table], the * sqlite3_value_nochange(X) interface returns true if and only if * the column corresponding to X is unchanged by the UPDATE operation * that the xUpdate method call was invoked to implement and if * the prior [xColumn] method call that was invoked to extract * the value for that column returned without setting a result (probably * because it queried [sqlite3_vtab_nochange()] and found that the column * was unchanging). ^Within an [xUpdate] method, any value for which * sqlite3_value_nochange(X) is true will in all other respects appear * to be a NULL value. If sqlite3_value_nochange(X) is invoked anywhere other * than within an [xUpdate] method call for an UPDATE statement, then * the return value is arbitrary and meaningless. * * ^The sqlite3_value_frombind(X) interface returns non-zero if the * value X originated from one of the [sqlite3_bind_int|sqlite3_bind()] * interfaces. ^If X comes from an SQL literal value, or a table column, * or an expression, then sqlite3_value_frombind(X) returns zero. * * Please pay particular attention to the fact that the pointer returned * from [sqlite3_value_blob()], [sqlite3_value_text()], or * [sqlite3_value_text16()] can be invalidated by a subsequent call to * [sqlite3_value_bytes()], [sqlite3_value_bytes16()], [sqlite3_value_text()], * or [sqlite3_value_text16()]. * * These routines must be called from the same thread as * the SQL function that supplied the [sqlite3_value*] parameters. * * As long as the input parameter is correct, these routines can only * fail if an out-of-memory error occurs while trying to do a * UTF8→UTF16 or UTF16→UTF8 conversion. * If an out-of-memory error occurs, then the return value from these * routines is the same as if the column had contained an SQL NULL value. * If the input sqlite3_value was not obtained from [sqlite3_value_dup()], * then valid SQL NULL returns can also be distinguished from * out-of-memory errors after extracting the value * by invoking the [sqlite3_errcode()] immediately after the suspicious * return value is obtained and before any * other SQLite interface is called on the same [database connection]. * If the input sqlite3_value was obtained from sqlite3_value_dup() then * it is disconnected from the database connection and so sqlite3_errcode() * will not work. * In that case, the only way to distinguish an out-of-memory * condition from a true SQL NULL is to invoke sqlite3_value_type() on the * input to see if it is NULL prior to trying to extract the value.

************************* sqlite3_value_  *******************************
* The following routines extract information from a Mem or sqlite3_value
* structure.

**Native result:** `const void *`.

**Call shape [`sqlite3_value_blob`](../db.lm2#L29578):**

```lm2
db\sql\sqlite3\value_blob(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93428) · [sqlite3.h:6061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6061) · [sqlite3.h:6185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6185) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_0c830145bc50ce2a"></a>
## `sqlite3_value_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_value_bytes ( sqlite3_value * )
```

**Native result:** `int`.

**Call shape [`sqlite3_value_bytes`](../db.lm2#L29616):**

```lm2
db\sql\sqlite3\value_bytes(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6194) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_a58f462c3bb15762"></a>
## `sqlite3_value_bytes16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_value_bytes16 ( sqlite3_value * )
```

**Native result:** `int`.

**Call shape [`sqlite3_value_bytes16`](../db.lm2#L29622):**

```lm2
db\sql\sqlite3\value_bytes16(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6195) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_a1acf6f09bd68eb6"></a>
## `sqlite3_value_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `double`.

```c
SQLITE_API double sqlite3_value_double ( sqlite3_value * )
```

**Native result:** `double`.

**Call shape [`sqlite3_value_double`](../db.lm2#L29606):**

```lm2
db\sql\sqlite3\value_double(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6186) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_4ca5611a12b0ba61"></a>
## `sqlite3_value_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `@sqlite3_value`.

```c
SQLITE_API sqlite3_value * sqlite3_value_dup ( const sqlite3_value * )
```

* CAPI3REF: Copy And Free SQL Values * METHOD: sqlite3_value * * ^The sqlite3_value_dup(V) interface makes a copy of the [sqlite3_value] * object V and returns a pointer to that copy. ^The [sqlite3_value] returned * is a [protected sqlite3_value] object even if the input is not. * ^The sqlite3_value_dup(V) interface returns NULL if V is NULL or if a * memory allocation fails. ^If V is a [pointer value], then the result * of sqlite3_value_dup(V) is a NULL value. * * ^The sqlite3_value_free(V) interface frees an [sqlite3_value] object * previously obtained from [sqlite3_value_dup()]. ^If V is a NULL pointer * then sqlite3_value_free(V) is a harmless no-op.

Make a copy of an sqlite3_value object

**Native result:** `sqlite3_value *`.

**Call shape [`sqlite3_value_dup`](../db.lm2#L28735):**

```lm2
db\sql\sqlite3\value_dup(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93593) · [sqlite3.h:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6242) · [sqlite3.h:6257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6257) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_b4afd1ddbac6dbd2"></a>
## `sqlite3_value_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_value_encoding ( sqlite3_value * )
```

* CAPI3REF: Report the internal text encoding state of an sqlite3_value object * METHOD: sqlite3_value * * ^(The sqlite3_value_encoding(X) interface returns one of [SQLITE_UTF8], * [SQLITE_UTF16BE], or [SQLITE_UTF16LE] according to the current text encoding * of the value X, assuming that X has type TEXT.)^ If sqlite3_value_type(X) * returns something other than SQLITE_TEXT, then the return value from * sqlite3_value_encoding(X) is meaningless. ^Calls to * [sqlite3_value_text(X)], [sqlite3_value_text16(X)], * [sqlite3_value_text16be(X)], * [sqlite3_value_text16le(X)], [sqlite3_value_bytes(X)], or * [sqlite3_value_bytes16(X)] might change the encoding of the value X and * thus change the return from subsequent calls to sqlite3_value_encoding(X). * * This routine is intended for used by applications that test and validate * the SQLite implementation. This routine is inquiring about the opaque * internal state of an [sqlite3_value] object. Ordinary applications should * not need to know what the internal state of an sqlite3_value object is and * hence should not need to use this interface.

**Native result:** `int`.

**Call shape [`sqlite3_value_encoding`](../db.lm2#L29632):**

```lm2
db\sql\sqlite3\value_encoding(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6201) · [sqlite3.h:6222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6222) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_11d9f3296cb4a257"></a>
## `sqlite3_value_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

```c
SQLITE_API void sqlite3_value_free ( sqlite3_value * )
```

Destroy an sqlite3_value object previously obtained from * sqlite3_value_dup().

**Native result:** `void`.

**Call shape [`sqlite3_value_free`](../db.lm2#L29703):**

```lm2
db\sql\sqlite3\value_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93618) · [sqlite3.h:6258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6258) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_88f79c8c3ec89077"></a>
## `sqlite3_value_frombind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_value_frombind ( sqlite3_value * )
```

Return true if a parameter value originated from an sqlite3_bind()

**Native result:** `int`.

**Call shape [`sqlite3_value_frombind`](../db.lm2#L29639):**

```lm2
db\sql\sqlite3\value_frombind(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93588) · [sqlite3.h:6199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6199) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3dad42fb439d7633"></a>
## `sqlite3_value_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_value_int ( sqlite3_value * )
```

**Native result:** `int`.

**Call shape [`sqlite3_value_int`](../db.lm2#L29645):**

```lm2
db\sql\sqlite3\value_int(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6187) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_63574890f61e7beb"></a>
## `sqlite3_value_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3_value_int64 ( sqlite3_value * )
```

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3_value_int64`](../db.lm2#L29679):**

```lm2
db\sql\sqlite3\value_int64(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6188) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_07db8a901037274f"></a>
## `sqlite3_value_nochange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_value_nochange ( sqlite3_value * )
```

Return true if a parameter to xUpdate represents an unchanged column

**Native result:** `int`.

**Call shape [`sqlite3_value_nochange`](../db.lm2#L29652):**

```lm2
db\sql\sqlite3\value_nochange(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93583) · [sqlite3.h:6198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6198) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_dd480cc699a0199e"></a>
## `sqlite3_value_numeric_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_value_numeric_type ( sqlite3_value * )
```

* Try to convert the type of a function argument or a result column * into a numeric representation. Use either INTEGER or REAL whichever * is appropriate. But only do the conversion if it is possible without * loss of information and return the revised type of the argument.

**Native result:** `int`.

**Call shape [`sqlite3_value_numeric_type`](../db.lm2#L29661):**

```lm2
db\sql\sqlite3\value_numeric_type(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:96706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L96706) · [sqlite3.h:6197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6197) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_d59e308493721553"></a>
## `sqlite3_value_pointer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |
| `arg2` | `const_char_ptr` | — |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_value_pointer ( sqlite3_value * , const char * )
```

**Native result:** `void *`.

**Call shape [`sqlite3_value_pointer`](../db.lm2#L28402):**

```lm2
db\sql\sqlite3\value_pointer(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6189) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_f77a4460e4219f95"></a>
## `sqlite3_value_subtype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `uint`.

```c
SQLITE_API unsigned int sqlite3_value_subtype ( sqlite3_value * )
```

* CAPI3REF: Finding The Subtype Of SQL Values * METHOD: sqlite3_value * * The sqlite3_value_subtype(V) function returns the subtype for * an [application-defined SQL function] argument V. The subtype * information can be used to pass a limited amount of context from * one SQL function to another. Use the [sqlite3_result_subtype()] * routine to set the subtype for the return value of an SQL function. * * Every [application-defined SQL function] that invokes this interface * should include the [SQLITE_SUBTYPE] property in the text * encoding argument when the function is [sqlite3_create_function|registered]. * If the [SQLITE_SUBTYPE] property is omitted, then sqlite3_value_subtype() * might return zero instead of the upstream subtype in some corner cases.

**Native result:** `unsigned int`.

**Call shape [`sqlite3_value_subtype`](../db.lm2#L29693):**

```lm2
db\sql\sqlite3\value_subtype(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6224) · [sqlite3.h:6240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6240) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3f4c3b5618e1b1bf"></a>
## `sqlite3_value_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `const_uchar_ptr`.

```c
SQLITE_API const unsigned char * sqlite3_value_text ( sqlite3_value * )
```

**Native result:** `const unsigned char *`.

**Call shape [`sqlite3_value_text`](../db.lm2#L29564):**

```lm2
db\sql\sqlite3\value_text(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6190) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_563ec99176610652"></a>
## `sqlite3_value_text16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_value_text16 ( sqlite3_value * )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_value_text16`](../db.lm2#L29584):**

```lm2
db\sql\sqlite3\value_text16(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6191) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3b94f300e3207312"></a>
## `sqlite3_value_text16be`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_value_text16be ( sqlite3_value * )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_value_text16be`](../db.lm2#L29590):**

```lm2
db\sql\sqlite3\value_text16be(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6193) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_8bde025371599ded"></a>
## `sqlite3_value_text16le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `const_void_ptr`.

```c
SQLITE_API const void * sqlite3_value_text16le ( sqlite3_value * )
```

**Native result:** `const void *`.

**Call shape [`sqlite3_value_text16le`](../db.lm2#L29596):**

```lm2
db\sql\sqlite3\value_text16le(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6192) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3d7f745a6a009229"></a>
## `sqlite3_value_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_value_type ( sqlite3_value * )
```

EVIDENCE-OF: R-12793-43283 Every value in SQLite has one of five * fundamental datatypes: 64-bit signed integer 64-bit IEEE floating * point number string BLOB NULL

**Native result:** `int`.

**Call shape [`sqlite3_value_type`](../db.lm2#L29669):**

```lm2
db\sql\sqlite3\value_type(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:93491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93491) · [sqlite3.h:6196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6196) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_c39c0f5f2346922f"></a>
## `sqlite3_vfs_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zVfsName` | `const_char_ptr` | — |

**LMX result type:** `@sqlite3_vfs`.

```c
SQLITE_API sqlite3_vfs * sqlite3_vfs_find ( const char * zVfsName )
```

* CAPI3REF: Virtual File System Objects * * A virtual filesystem (VFS) is an [sqlite3_vfs] object * that SQLite uses to interact * with the underlying operating system. Most SQLite builds come with a * single default VFS that is appropriate for the host computer. * New VFSes can be registered and existing VFSes can be unregistered. * The following interfaces are provided. * * ^The sqlite3_vfs_find() interface returns a pointer to a VFS given its name. * ^Names are case sensitive. * ^Names are zero-terminated UTF-8 strings. * ^If there is no match, a NULL pointer is returned. * ^If zVfsName is NULL then the default VFS is returned. * * ^New VFSes are registered with sqlite3_vfs_register(). * ^Each new VFS becomes the default VFS if the makeDflt flag is set. * ^The same VFS can be registered multiple times without injury. * ^To make an existing VFS into the default VFS, register it again * with the makeDflt flag set. If two different VFSes with the * same name are registered, the behavior is undefined. If a * VFS is registered with a name that is NULL or an empty string, * then the behavior is undefined. * * ^Unregister a VFS with the sqlite3_vfs_unregister() interface. * ^(If the default VFS is unregistered, another VFS is chosen as * the default. The choice for the new VFS is arbitrary.)^

* Locate a VFS by name.  If no name is given, simply return the
* first VFS on the list.

**Native result:** `sqlite3_vfs *`.

**Call shape [`sqlite3_vfs_find`](../db.lm2#L24789):**

```lm2
db\sql\sqlite3\vfs_find(input_zVfsName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:28023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28023) · [sqlite3.h:8365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8365) · [sqlite3.h:8394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8394)


<a id="method-capi_cac70e656999c107"></a>
## `sqlite3_vfs_register`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_vfs` | — |
| `makeDflt` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vfs_register ( sqlite3_vfs * , int makeDflt )
```

* Register a VFS with the system. It is harmless to register the same * VFS multiple times. The new VFS becomes the default if makeDflt is * true.

**Native result:** `int`.

**Call shape [`sqlite3_vfs_register`](../db.lm2#L28443):**

```lm2
db\sql\sqlite3\vfs_register(input_arg1 input_makeDflt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:28068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28068) · [sqlite3.h:8395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8395)


<a id="method-capi_8d4407d8b68419b8"></a>
## `sqlite3_vfs_unregister`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_vfs` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vfs_unregister ( sqlite3_vfs * )
```

* Unregister a VFS so that it is no longer accessible.

**Native result:** `int`.

**Call shape [`sqlite3_vfs_unregister`](../db.lm2#L29714):**

```lm2
db\sql\sqlite3\vfs_unregister(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:28098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28098) · [sqlite3.h:8396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8396)


<a id="method-capi_7a3c58c033aa14f8"></a>
## `sqlite3_vmprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | — |
| `arg2` | `va_list` | — |

**LMX result type:** `@char`.

```c
SQLITE_API char * sqlite3_vmprintf ( const char * , va_list )
```

* Print into memory obtained from sqlite3_malloc(). Omit the internal * %-conversion extensions.

**Native result:** `char *`.

**Call shape [`sqlite3_vmprintf`](../db.lm2#L25031):**

```lm2
db\sql\sqlite3\vmprintf(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34226) · [sqlite3.h:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3255)


<a id="method-capi_118ed25e2588b8df"></a>
## `sqlite3_vsnprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | — |
| `arg2` | `@char` | — |
| `arg3` | `const_char_ptr` | — |
| `arg4` | `va_list` | — |

**LMX result type:** `@char`.

```c
SQLITE_API char * sqlite3_vsnprintf ( int , char * , const char * , va_list )
```

* sqlite3_snprintf() works like snprintf() except that it ignores the * current locale settings. This is important for SQLite because we * are not able to use a "," as the decimal point in place of "." as * specified by some locales. * * Oops: The first two arguments of sqlite3_snprintf() are backwards * from the snprintf() standard. Unfortunately, it is too late to change * this without breaking compatibility, so we just have to live with the * mistake. * * sqlite3_vsnprintf() is the varargs version.

**Native result:** `char *`.

**Call shape [`sqlite3_vsnprintf`](../db.lm2#L25151):**

```lm2
db\sql\sqlite3\vsnprintf(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:34266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34266) · [sqlite3.h:3257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3257)


<a id="method-capi_435f75d82979ea37"></a>
## `sqlite3_vtab_collation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_index_info` | — |
| `arg2` | `int` | — |

**LMX result type:** `const_char_ptr`.

```c
SQLITE_API const char * sqlite3_vtab_collation ( sqlite3_index_info * , int )
```

* CAPI3REF: Determine The Collation For a Virtual Table Constraint * METHOD: sqlite3_index_info * * This function may only be called from within a call to the [xBestIndex] * method of a [virtual table]. This function returns a pointer to a string * that is the name of the appropriate collation sequence to use for text * comparisons on the constraint identified by its arguments. * * The first argument must be the pointer to the [sqlite3_index_info] object * that is the first parameter to the xBestIndex() method. The second argument * must be an index into the aConstraint[] array belonging to the * sqlite3_index_info structure passed to xBestIndex. * * Important: * The first parameter must be the same pointer that is passed into the * xBestMethod() method. The first parameter may not be a pointer to a * different [sqlite3_index_info] object, even an exact copy. * * The return value is computed as follows: * * <ol> * <li> If the constraint comes from a WHERE clause expression that contains * a [COLLATE operator], then the name of the collation specified by * that COLLATE operator is returned. * <li> If there is no COLLATE operator, but the column that is the subject * of the constraint specifies an alternative collating sequence via * a [COLLATE clause] on the column definition within the CREATE TABLE * statement that was passed into [sqlite3_declare_vtab()], then the * name of that alternative collating sequence is returned. * <li> Otherwise, "BINARY" is returned. * </ol>

* Return the collating sequence for a constraint passed into xBestIndex.
*
* pIdxInfo must be an sqlite3_index_info structure passed into xBestIndex.
* This routine depends on there being a HiddenIndexInfo structure immediately
* following the sqlite3_index_info structure.
*
* Return a pointer to the collation name:
*
*    1. If there is an explicit COLLATE operator on the constraint, return it.
*
*    2. Else, if the column has an alternative collation, return that.
*
*    3. Otherwise, return "BINARY".

**Native result:** `const char *`.

**Call shape [`sqlite3_vtab_collation`](../db.lm2#L26827):**

```lm2
db\sql\sqlite3\vtab_collation(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:174248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174248) · [sqlite3.h:10405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10405) · [sqlite3.h:10438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10438)


<a id="method-capi_8004521cee66e694"></a>
## `sqlite3_vtab_config`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `op` | `int` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vtab_config ( sqlite3 * , int op , ... )
```

* CAPI3REF: Virtual Table Interface Configuration * * This function may be called by either the [xConnect] or [xCreate] method * of a [virtual table] implementation to configure * various facets of the virtual table interface. * * If this interface is invoked outside the context of an xConnect or * xCreate virtual table method then the behavior is undefined. * * In the call sqlite3_vtab_config(D,C,...) the D parameter is the * [database connection] in which the virtual table is being created and * which is passed in as the first argument to the [xConnect] or [xCreate] * method that is invoking sqlite3_vtab_config(). The C parameter is one * of the [virtual table configuration options]. The presence and meaning * of parameters after C depend on which [virtual table configuration option] * is used.

**Native result:** `int`.

**Call form `sqlite3_vtab_config`:** variadic arguments require a finite typed specialization

Source: [sqlite3.h:10271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10271) · [sqlite3.h:10289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10289) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_71b5daf6e387da22"></a>
## `sqlite3_vtab_distinct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_index_info` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vtab_distinct ( sqlite3_index_info * )
```

* CAPI3REF: Determine if a virtual table query is DISTINCT * METHOD: sqlite3_index_info * * This API may only be used from within an [xBestIndex|xBestIndex method] * of a [virtual table] implementation. The result of calling this * interface from outside of xBestIndex() is undefined and probably harmful. * * ^The sqlite3_vtab_distinct() interface returns an integer between 0 and * 3. The integer returned by sqlite3_vtab_distinct() * gives the virtual table additional information about how the query * planner wants the output to be ordered. As long as the virtual table * can meet the ordering requirements of the query planner, it may set * the "orderByConsumed" flag. * * <ol><li value="0"> * ^If the sqlite3_vtab_distinct() interface returns 0, that means * that the query planner needs the virtual table to return all rows in the * sort order defined by the "nOrderBy" and "aOrderBy" fields of the * [sqlite3_index_info] object. This is the default expectation. If the * virtual table outputs all rows in sorted order, then it is always safe for * the xBestIndex method to set the "orderByConsumed" flag, regardless of * the return value from sqlite3_vtab_distinct(). * <li value="1"> * ^(If the sqlite3_vtab_distinct() interface returns 1, that means * that the query planner does not need the rows to be returned in sorted order * as long as all rows with the same values in all columns identified by the * "aOrderBy" field are adjacent.)^ This mode is used when the query planner * is doing a GROUP BY. * <li value="2"> * ^(If the sqlite3_vtab_distinct() interface returns 2, that means * that the query planner does not need the rows returned in any particular * order, as long as rows with the same values in all columns identified * by "aOrderBy" are adjacent.)^ ^(Furthermore, when two or more rows * contain the same values for all columns identified by "colUsed", all but * one such row may optionally be omitted from the result.)^ * The virtual table is not required to omit rows that are duplicates * over the "colUsed" columns, but if the virtual table can do that without * too much extra effort, it could potentially help the query to run faster. * This mode is used for a DISTINCT query. * <li value="3"> * ^(If the sqlite3_vtab_distinct() interface returns 3, that means the * virtual table must return rows in the order defined by "aOrderBy" as * if the sqlite3_vtab_distinct() interface had returned 0. However if * two or more rows in the result have the same values for all columns * identified by "colUsed", then all but one such row may optionally be * omitted.)^ Like when the return value is 2, the virtual table * is not required to omit rows that are duplicates over the "colUsed" * columns, but if the virtual table can do that without * too much extra effort, it could potentially help the query to run faster. * This mode is used for queries * that have both DISTINCT and ORDER BY clauses. * </ol> * * The following table summarizes the conditions under which the * virtual table is allowed to set the "orderByConsumed" flag based on * the value returned by sqlite3_vtab_distinct(). This table is a * restatement of the previous four paragraphs: * * <table border=1 cellspacing=0 cellpadding=10 width="90%"> * <tr> * <td valign="top">sqlite3_vtab_distinct() return value * <td valign="top">Rows are returned in aOrderBy order * <td valign="top">Rows with the same value in all aOrderBy columns are * adjacent * <td valign="top">Duplicates over all colUsed columns may be omitted * <tr><td>0<td>yes<td>yes<td>no * <tr><td>1<td>no<td>yes<td>no * <tr><td>2<td>no<td>yes<td>yes * <tr><td>3<td>yes<td>yes<td>yes * </table> * * ^For the purposes of comparing virtual table output values to see if the * values are the same value for sorting purposes, two NULL values are * considered to be the same. In other words, the comparison operator is "IS" * (or "IS NOT DISTINCT FROM") and not "==". * * If a virtual table implementation is unable to meet the requirements * specified above, then it must not set the "orderByConsumed" flag in the * [sqlite3_index_info] object or an incorrect answer may result. * * ^A virtual table implementation is always free to return rows in any order * it wants, as long as the "orderByConsumed" flag is not set. ^When the * "orderByConsumed" flag is unset, the query planner will add extra * [bytecode] to ensure that the final results returned by the SQL query are * ordered correctly. The use of the "orderByConsumed" flag and the * sqlite3_vtab_distinct() interface is merely an optimization. ^Careful * use of the sqlite3_vtab_distinct() interface and the "orderByConsumed" * flag might help queries against a virtual table to run faster. Being * overly aggressive and setting the "orderByConsumed" flag when it is not * valid to do so, on the other hand, might cause SQLite to return incorrect * results.

* Return true if ORDER BY clause may be handled as DISTINCT.

**Native result:** `int`.

**Call shape [`sqlite3_vtab_distinct`](../db.lm2#L29174):**

```lm2
db\sql\sqlite3\vtab_distinct(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:174335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174335) · [sqlite3.h:10440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10440) · [sqlite3.h:10533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10533)


<a id="method-capi_f398c596bc8a5f45"></a>
## `sqlite3_vtab_in`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_index_info` | — |
| `iCons` | `int` | — |
| `bHandle` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vtab_in ( sqlite3_index_info * , int iCons , int bHandle )
```

* CAPI3REF: Identify and handle IN constraints in xBestIndex * * This interface may only be used from within an * [xBestIndex|xBestIndex() method] of a [virtual table] implementation. * The result of invoking this interface from any other context is * undefined and probably harmful. * * ^(A constraint on a virtual table of the form * "[IN operator|column IN (...)]" is * communicated to the xBestIndex method as a * [SQLITE_INDEX_CONSTRAINT_EQ] constraint.)^ If xBestIndex wants to use * this constraint, it must set the corresponding * aConstraintUsage[].argvIndex to a positive integer. ^(Then, under * the usual mode of handling IN operators, SQLite generates [bytecode] * that invokes the [xFilter|xFilter() method] once for each value * on the right-hand side of the IN operator.)^ Thus the virtual table * only sees a single value from the right-hand side of the IN operator * at a time. * * In some cases, however, it would be advantageous for the virtual * table to see all values on the right-hand of the IN operator all at * once. The sqlite3_vtab_in() interfaces facilitates this in two ways: * * <ol> * <li> * ^A call to sqlite3_vtab_in(P,N,-1) will return true (non-zero) * if and only if the [sqlite3_index_info|P->aConstraint][N] constraint * is an [IN operator] that can be processed all at once. ^In other words, * sqlite3_vtab_in() with -1 in the third argument is a mechanism * by which the virtual table can ask SQLite if all-at-once processing * of the IN operator is even possible. * * <li> * ^A call to sqlite3_vtab_in(P,N,F) with F==1 or F==0 indicates * to SQLite that the virtual table does or does not want to process * the IN operator all-at-once, respectively. ^Thus when the third * parameter (F) is non-negative, this interface is the mechanism by * which the virtual table tells SQLite how it wants to process the * IN operator. * </ol> * * ^The sqlite3_vtab_in(P,N,F) interface can be invoked multiple times * within the same xBestIndex method call. ^For any given P,N pair, * the return value from sqlite3_vtab_in(P,N,F) will always be the same * within the same xBestIndex call. ^If the interface returns true * (non-zero), that means that the constraint is an IN operator * that can be processed all-at-once. ^If the constraint is not an IN * operator or cannot be processed all-at-once, then the interface returns * false. * * ^(All-at-once processing of the IN operator is selected if both of the * following conditions are met: * * <ol> * <li> The P->aConstraintUsage[N].argvIndex value is set to a positive * integer. This is how the virtual table tells SQLite that it wants to * use the N-th constraint. * * <li> The last call to sqlite3_vtab_in(P,N,F) for which F was * non-negative had F>=1. * </ol>)^ * * ^If either or both of the conditions above are false, then SQLite uses * the traditional one-at-a-time processing strategy for the IN constraint. * ^If both conditions are true, then the argvIndex-th parameter to the * xFilter method will be an [sqlite3_value] that appears to be NULL, * but which can be passed to [sqlite3_vtab_in_first()] and * [sqlite3_vtab_in_next()] to find all values on the right-hand side * of the IN constraint.

* Return true if constraint iCons is really an IN(...) constraint, or
* false otherwise. If iCons is an IN(...) constraint, set (if bHandle!=0)
* or clear (if bHandle==0) the flag to handle it using an iterator.

**Native result:** `int`.

**Call shape [`sqlite3_vtab_in`](../db.lm2#L26845):**

```lm2
db\sql\sqlite3\vtab_in(input_arg1 input_iCons input_bHandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:174278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174278) · [sqlite3.h:10535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10535) · [sqlite3.h:10606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10606)


<a id="method-capi_2bf073cd39c96c05"></a>
## `sqlite3_vtab_in_first`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pVal` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |
| `ppOut` | `@@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vtab_in_first ( sqlite3_value * pVal , sqlite3_value * * ppOut )
```

* CAPI3REF: Find all elements on the right-hand side of an IN constraint. * * These interfaces are only useful from within the * [xFilter|xFilter() method] of a [virtual table] implementation. * The result of invoking these interfaces from any other context * is undefined and probably harmful. * * The X parameter in a call to sqlite3_vtab_in_first(X,P) or * sqlite3_vtab_in_next(X,P) should be one of the parameters to the * xFilter method which invokes these routines, and specifically * a parameter that was previously selected for all-at-once IN constraint * processing using the [sqlite3_vtab_in()] interface in the * [xBestIndex|xBestIndex method]. ^(If the X parameter is not * an xFilter argument that was selected for all-at-once IN constraint * processing, then these routines return [SQLITE_ERROR].)^ * * ^(Use these routines to access all values on the right-hand side * of the IN constraint using code like the following: * * * for(rc=sqlite3_vtab_in_first(pList, &pVal); * rc==SQLITE_OK && pVal; * rc=sqlite3_vtab_in_next(pList, &pVal) * ){ * // do something with pVal * } * if( rc!=SQLITE_DONE ){ * // an error has occurred * } * )^ * * ^On success, the sqlite3_vtab_in_first(X,P) and sqlite3_vtab_in_next(X,P) * routines return SQLITE_OK and set *P to point to the first or next value * on the RHS of the IN constraint. ^If there are no more values on the * right hand side of the IN constraint, then *P is set to NULL and these * routines return [SQLITE_DONE]. ^The return value might be * some other value, such as SQLITE_NOMEM, in the event of a malfunction. * * The *ppOut values returned by these routines are only valid until the * next call to either of these routines or until the end of the xFilter * method from which these routines were called. If the virtual table * implementation needs to retain the *ppOut values for longer, it must make * copies. The *ppOut values are [protected sqlite3_value|protected].

* Set the iterator value pVal to point to the first value in the set.
* Set (*ppOut) to point to this value before returning.

**Native result:** `int`.

**Call shape [`sqlite3_vtab_in_first`](../db.lm2#L28419):**

```lm2
db\sql\sqlite3\vtab_in_first(input_pVal input_ppOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94394) · [sqlite3.h:10608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10608) · [sqlite3.h:10653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10653) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_3246dd7ed98745e9"></a>
## `sqlite3_vtab_in_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pVal` | `@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |
| `ppOut` | `@@sqlite3_value` | SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vtab_in_next ( sqlite3_value * pVal , sqlite3_value * * ppOut )
```

* Set the iterator value pVal to point to the next value in the set. * Set (*ppOut) to point to this value before returning.

**Native result:** `int`.

**Call shape [`sqlite3_vtab_in_next`](../db.lm2#L28429):**

```lm2
db\sql\sqlite3\vtab_in_next(input_pVal input_ppOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94402) · [sqlite3.h:10654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10654) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)


<a id="method-capi_90b5ffe7716920f9"></a>
## `sqlite3_vtab_nochange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_context` | Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vtab_nochange ( sqlite3_context * )
```

* CAPI3REF: Determine If Virtual Table Column Access Is For UPDATE * * If the sqlite3_vtab_nochange(X) routine is called within the [xColumn] * method of a [virtual table], then it might return true if the * column is being fetched as part of an UPDATE operation during which the * column value will not change. The virtual table implementation can use * this hint as permission to substitute a return value that is less * expensive to compute and that the corresponding * [xUpdate] method understands as a "no-change" value. * * If the [xColumn] method calls sqlite3_vtab_nochange() and finds that * the column is not changed by the UPDATE statement, then the xColumn * method can optionally return without setting a result, without calling * any of the [sqlite3_result_int|sqlite3_result_xxxxx() interfaces]. * In that case, [sqlite3_value_nochange(X)] will return true for the * same column in the [xUpdate] method. * * The sqlite3_vtab_nochange() routine is an optimization. Virtual table * implementations should continue to give a correct answer even if the * sqlite3_vtab_nochange() interface were to always return false. In the * current implementation, the sqlite3_vtab_nochange() interface does always * returns false for the enhanced [UPDATE FROM] statement.

* If this routine is invoked from within an xColumn method of a virtual
* table, then it returns true if and only if the the call is during an
* UPDATE operation and the value of the column will not be modified
* by the UPDATE.
*
* If this routine is called from any context other than within the
* xColumn method of a virtual table, then the return value is meaningless
* and arbitrary.
*
* Virtual table implements might use this routine to optimize their
* performance by substituting a NULL result, or some other light-weight
* value, as a signal to the xUpdate routine that the column is unchanged.

**Native result:** `int`.

**Call shape [`sqlite3_vtab_nochange`](../db.lm2#L29110):**

```lm2
db\sql\sqlite3\vtab_nochange(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:94305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94305) · [sqlite3.h:10379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10379) · [sqlite3.h:10403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10403) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)


<a id="method-capi_dcd37d9098dd0fa7"></a>
## `sqlite3_vtab_on_conflict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vtab_on_conflict ( sqlite3 * )
```

* CAPI3REF: Determine The Virtual Table Conflict Policy * * This function may only be called from within a call to the [xUpdate] method * of a [virtual table] implementation for an INSERT or UPDATE operation. ^The * value returned is one of [SQLITE_ROLLBACK], [SQLITE_IGNORE], [SQLITE_FAIL], * [SQLITE_ABORT], or [SQLITE_REPLACE], according to the [ON CONFLICT] mode * of the SQL statement that triggered the call to the [xUpdate] method of the * [virtual table].

* Return the ON CONFLICT resolution mode in effect for the virtual
* table update operation currently in progress.
*
* The results of this routine are undefined unless it is called from
* within an xUpdate method.

**Native result:** `int`.

**Call shape [`sqlite3_vtab_on_conflict`](../db.lm2#L28914):**

```lm2
db\sql\sqlite3\vtab_on_conflict(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:163929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L163929) · [sqlite3.h:10367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10367) · [sqlite3.h:10377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10377) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_c4479588bfbd832e"></a>
## `sqlite3_vtab_rhs_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_index_info` | Copy of first argument to xBestIndex |
| `arg2` | `int` | Constraint for which RHS is wanted |
| `ppVal` | `@@sqlite3_value` | Write value extracted here |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_vtab_rhs_value ( sqlite3_index_info * , int , sqlite3_value * * ppVal )
```

* CAPI3REF: Constraint values in xBestIndex() * METHOD: sqlite3_index_info * * This API may only be used from within the [xBestIndex|xBestIndex method] * of a [virtual table] implementation. The result of calling this interface * from outside of an xBestIndex method are undefined and probably harmful. * * ^When the sqlite3_vtab_rhs_value(P,J,V) interface is invoked from within * the [xBestIndex] method of a [virtual table] implementation, with P being * a copy of the [sqlite3_index_info] object pointer passed into xBestIndex and * J being a 0-based index into P->aConstraint[], then this routine * attempts to set *V to the value of the right-hand operand of * that constraint if the right-hand operand is known. ^If the * right-hand operand is not known, then *V is set to a NULL pointer. * ^The sqlite3_vtab_rhs_value(P,J,V) interface returns SQLITE_OK if * and only if *V is set to a value. ^The sqlite3_vtab_rhs_value(P,J,V) * inteface returns SQLITE_NOTFOUND if the right-hand side of the J-th * constraint is not available. ^The sqlite3_vtab_rhs_value() interface * can return a result code other than SQLITE_OK or SQLITE_NOTFOUND if * something goes wrong. * * The sqlite3_vtab_rhs_value() interface is usually only successful if * the right-hand operand of a constraint is a literal value in the original * SQL statement. If the right-hand operand is an expression or a reference * to some other column or a [host parameter], then sqlite3_vtab_rhs_value() * will probably return [SQLITE_NOTFOUND]. * * ^(Some constraints, such as [SQLITE_INDEX_CONSTRAINT_ISNULL] and * [SQLITE_INDEX_CONSTRAINT_ISNOTNULL], have no right-hand operand. For such * constraints, sqlite3_vtab_rhs_value() always returns SQLITE_NOTFOUND.)^ * * ^The [sqlite3_value] object returned in *V is a protected sqlite3_value * and remains valid for the duration of the xBestIndex method call. * ^When xBestIndex returns, the sqlite3_value object returned by * sqlite3_vtab_rhs_value() is automatically deallocated. * * The "_rhs_" in the name of this routine is an abbreviation for * "Right-Hand Side".

**Native result:** `int`.

**Call shape [`sqlite3_vtab_rhs_value`](../db.lm2#L26862):**

```lm2
db\sql\sqlite3\vtab_rhs_value(input_arg1 input_arg2 input_ppVal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:10656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10656) · [sqlite3.h:10696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10696) · [sqlite3.c:174304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174304) · [sqlite3.c:174305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174305) · [sqlite3.c:174306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174306)


<a id="method-capi_80d10de21a109dd1"></a>
## `sqlite3_wal_autocheckpoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `N` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_wal_autocheckpoint ( sqlite3 * db , int N )
```

* CAPI3REF: Configure an auto-checkpoint * METHOD: sqlite3 * * ^The [sqlite3_wal_autocheckpoint(D,N)] is a wrapper around * [sqlite3_wal_hook()] that causes any database on [database connection] D * to automatically [checkpoint] * after committing a transaction if there are N or * more frames in the [write-ahead log] file. ^Passing zero or * a negative value as the N parameter disables automatic * checkpoints entirely. * * ^The callback registered by this function replaces any existing callback * registered using [sqlite3_wal_hook()]. ^Likewise, registering a callback * using [sqlite3_wal_hook()] disables the automatic checkpoint mechanism * configured by this function. * * ^The [wal_autocheckpoint pragma] can be used to invoke this interface * from SQL. * * ^Checkpoints initiated by this mechanism are * [sqlite3_wal_checkpoint_v2|PASSIVE]. * * ^Every new [database connection] defaults to having the auto-checkpoint * enabled with a threshold of 1000 or [SQLITE_DEFAULT_WAL_AUTOCHECKPOINT] * pages. * * ^The use of this interface is only necessary if the default setting * is found to be suboptimal for a particular application.

* Configure an sqlite3_wal_hook() callback to automatically checkpoint
* a database after committing a transaction if there are nFrame or
* more frames in the log file. Passing zero or a negative value as the
* nFrame parameter disables automatic checkpoints entirely.
*
* The callback registered by this function replaces any existing callback
* registered using sqlite3_wal_hook(). Likewise, registering a callback
* using sqlite3_wal_hook() disables the automatic checkpoint mechanism
* configured by this function.

**Native result:** `int`.

**Call shape [`sqlite3_wal_autocheckpoint`](../db.lm2#L26926):**

```lm2
db\sql\sqlite3\wal_autocheckpoint(input_db input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190871) · [sqlite3.h:10097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10097) · [sqlite3.h:10127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10127) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_0a1c8391469b1256"></a>
## `sqlite3_wal_checkpoint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zDb` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_wal_checkpoint ( sqlite3 * db , const char * zDb )
```

* CAPI3REF: Checkpoint a database * METHOD: sqlite3 * * ^(The sqlite3_wal_checkpoint(D,X) is equivalent to * [sqlite3_wal_checkpoint_v2](D,X,[SQLITE_CHECKPOINT_PASSIVE],0,0).)^ * * In brief, sqlite3_wal_checkpoint(D,X) causes the content in the * [write-ahead log] for database X on [database connection] D to be * transferred into the database file and for the write-ahead log to * be reset. See the [checkpointing] documentation for addition * information. * * This interface used to be the only way to cause a checkpoint to * occur. But then the newer and more powerful [sqlite3_wal_checkpoint_v2()] * interface was added. This interface is retained for backwards * compatibility and as a convenience for applications that need to manually * start a callback but which do not need the full power (and corresponding * complication) of [sqlite3_wal_checkpoint_v2()].

* Checkpoint database zDb. If zDb is NULL, or if the buffer zDb points
* to contains a zero-length string, all attached databases are
* checkpointed.

**Native result:** `int`.

**Call shape [`sqlite3_wal_checkpoint`](../db.lm2#L25801):**

```lm2
db\sql\sqlite3\wal_checkpoint(input_db input_zDb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:190998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190998) · [sqlite3.h:10129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10129) · [sqlite3.h:10149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10149) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_4e031fb5a1b3cb62"></a>
## `sqlite3_wal_checkpoint_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Database handle |
| `zDb` | `const_char_ptr` | Name of attached database (or NULL) |
| `eMode` | `int` | SQLITE_CHECKPOINT_* value |
| `pnLog` | `@int` | [out] Size of WAL log in frames |
| `pnCkpt` | `@int` | [out] Total number of frames checkpointed |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_wal_checkpoint_v2 ( sqlite3 * db , const char * zDb , int eMode , int * pnLog , int * pnCkpt )
```

* CAPI3REF: Checkpoint a database * METHOD: sqlite3 * * ^(The sqlite3_wal_checkpoint_v2(D,X,M,L,C) interface runs a checkpoint * operation on database X of [database connection] D in mode M. Status * information is written back into integers pointed to by L and C.)^ * ^(The M parameter must be a valid [checkpoint mode]:)^ * * <dl> * <dt>SQLITE_CHECKPOINT_PASSIVE<dd> * ^Checkpoint as many frames as possible without waiting for any database * readers or writers to finish, then sync the database file if all frames * in the log were checkpointed. ^The [busy-handler callback] * is never invoked in the SQLITE_CHECKPOINT_PASSIVE mode. * ^On the other hand, passive mode might leave the checkpoint unfinished * if there are concurrent readers or writers. * * <dt>SQLITE_CHECKPOINT_FULL<dd> * ^This mode blocks (it invokes the * [sqlite3_busy_handler|busy-handler callback]) until there is no * database writer and all readers are reading from the most recent database * snapshot. ^It then checkpoints all frames in the log file and syncs the * database file. ^This mode blocks new database writers while it is pending, * but new database readers are allowed to continue unimpeded. * * <dt>SQLITE_CHECKPOINT_RESTART<dd> * ^This mode works the same way as SQLITE_CHECKPOINT_FULL with the addition * that after checkpointing the log file it blocks (calls the * [busy-handler callback]) * until all readers are reading from the database file only. ^This ensures * that the next writer will restart the log file from the beginning. * ^Like SQLITE_CHECKPOINT_FULL, this mode blocks new * database writer attempts while it is pending, but does not impede readers. * * <dt>SQLITE_CHECKPOINT_TRUNCATE<dd> * ^This mode works the same way as SQLITE_CHECKPOINT_RESTART with the * addition that it also truncates the log file to zero bytes just prior * to a successful return. * * <dt>SQLITE_CHECKPOINT_NOOP<dd> * ^This mode always checkpoints zero frames. The only reason to invoke * a NOOP checkpoint is to access the values returned by * sqlite3_wal_checkpoint_v2() via output parameters *pnLog and *pnCkpt. * </dl> * * ^If pnLog is not NULL, then *pnLog is set to the total number of frames in * the log file or to -1 if the checkpoint could not run because * of an error or because the database is not in [WAL mode]. ^If pnCkpt is not * NULL,then *pnCkpt is set to the total number of checkpointed frames in the * log file (including any that were already checkpointed before the function * was called) or to -1 if the checkpoint could not run due to an error or * because the database is not in WAL mode. ^Note that upon successful * completion of an SQLITE_CHECKPOINT_TRUNCATE, the log file will have been * truncated to zero bytes and so both *pnLog and *pnCkpt will be set to zero. * * ^All calls obtain an exclusive "checkpoint" lock on the database file. ^If * any other process is running a checkpoint operation at the same time, the * lock cannot be obtained and SQLITE_BUSY is returned. ^Even if there is a * busy-handler configured, it will not be invoked in this case. * * ^The SQLITE_CHECKPOINT_FULL, RESTART and TRUNCATE modes also obtain the * exclusive "writer" lock on the database file. ^If the writer lock cannot be * obtained immediately, and a busy-handler is configured, it is invoked and * the writer lock retried until either the busy-handler returns 0 or the lock * is successfully obtained. ^The busy-handler is also invoked while waiting for * database readers as described above. ^If the busy-handler returns 0 before * the writer lock is obtained or while waiting for database readers, the * checkpoint operation proceeds from that point in the same way as * SQLITE_CHECKPOINT_PASSIVE - checkpointing as many frames as possible * without blocking any further. ^SQLITE_BUSY is returned in this case. * * ^If parameter zDb is NULL or points to a zero length string, then the * specified operation is attempted on all WAL databases [attached] to * [database connection] db. In this case the * values written to output parameters *pnLog and *pnCkpt are undefined. ^If * an SQLITE_BUSY error is encountered when processing one or more of the * attached WAL databases, the operation is still attempted on any remaining * attached databases and SQLITE_BUSY is returned at the end. ^If any other * error occurs while processing an attached database, processing is abandoned * and the error code is returned to the caller immediately. ^If no error * (SQLITE_BUSY or otherwise) is encountered while processing the attached * databases, SQLITE_OK is returned. * * ^If database zDb is the name of an attached database that is not in WAL * mode, SQLITE_OK is returned and both *pnLog and *pnCkpt set to -1. ^If * zDb is not NULL (or a zero length string) and is not the name of any * attached database, SQLITE_ERROR is returned to the caller. * * ^Unless it returns SQLITE_MISUSE, * the sqlite3_wal_checkpoint_v2() interface * sets the error information that is queried by * [sqlite3_errcode()] and [sqlite3_errmsg()]. * * ^The [PRAGMA wal_checkpoint] command can be used to invoke this interface * from SQL.

**Native result:** `int`.

**Call shape [`sqlite3_wal_checkpoint_v2`](../db.lm2#L26070):**

```lm2
db\sql\sqlite3\wal_checkpoint_v2(input_db input_zDb input_eMode input_pnLog input_pnCkpt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:10151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10151) · [sqlite3.h:10248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10248) · [sqlite3.c:10570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10570) · [sqlite3.c:10572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10572) · [sqlite3.c:10574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10574) · [sqlite3.c:10573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10573) · [sqlite3.c:10571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L10571)


<a id="method-capi_5f23495b42d7a29c"></a>
## `sqlite3_wal_hook`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3` | Attach the hook to this db handle |
| `arg2` | `sqlite3_wal_hook_arg2_callback` | — |
| `arg3` | `@` | First argument passed to xCallback() |

**LMX result type:** `@`.

```c
SQLITE_API void * sqlite3_wal_hook ( sqlite3 * , int ( * ) ( void * , sqlite3 * , const char * , int ) , void * )
```

* CAPI3REF: Write-Ahead Log Commit Hook * METHOD: sqlite3 * * ^The [sqlite3_wal_hook()] function is used to register a callback that * is invoked each time data is committed to a database in wal mode. * * ^(The callback is invoked by SQLite after the commit has taken place and * the associated write-lock on the database released)^, so the implementation * may read, write or [checkpoint] the database as required. * * ^The first parameter passed to the callback function when it is invoked * is a copy of the third parameter passed to sqlite3_wal_hook() when * registering the callback. ^The second is a copy of the database handle. * ^The third parameter is the name of the database that was written to - * either "main" or the name of an [ATTACH]-ed database. ^The fourth parameter * is the number of pages currently in the write-ahead log file, * including those that were just committed. * * ^The callback function should normally return [SQLITE_OK]. ^If an error * code is returned, that error will propagate back up through the * SQLite code base to cause the statement that provoked the callback * to report an error, though the commit will have still occurred. If the * callback returns [SQLITE_ROW] or [SQLITE_DONE], or if it returns a value * that does not correspond to any valid SQLite error code, the results * are undefined. * * ^A single database handle may have at most a single write-ahead log * callback registered at one time. ^Calling [sqlite3_wal_hook()] * replaces the default behavior or previously registered write-ahead * log callback. * * ^The return value is a copy of the third parameter from the * previous call, if any, or 0. * * ^The [sqlite3_wal_autocheckpoint()] interface and the * [wal_autocheckpoint pragma] both invoke [sqlite3_wal_hook()] and * will overwrite any prior [sqlite3_wal_hook()] settings. * * ^If a write-ahead log callback is set using this function then * [sqlite3_wal_checkpoint_v2()] or [PRAGMA wal_checkpoint] * should be invoked periodically to keep the write-ahead log file * from growing without bound. * * ^Passing a NULL pointer for the callback disables automatic * checkpointing entirely. To re-enable the default behavior, call * sqlite3_wal_autocheckpoint(db,1000) or use [PRAGMA wal_checkpoint].

**Native result:** `void *`.

**Call shape [`sqlite3_wal_hook`](../db.lm2#L27650):**

```lm2
db\sql\sqlite3\wal_hook(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:10043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10043) · [sqlite3.h:10091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10091) · [sqlite3.c:190904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190904) · [sqlite3.c:190906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190906)


<a id="method-capi_da662ed5374069b1"></a>
## `sqlite3_win32_set_directory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `ulong` | Identifier for directory being set or reset |
| `zValue` | `@` | New value for directory being set or reset |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_win32_set_directory ( unsigned long type , void * zValue )
```

* CAPI3REF: Win32 Specific Interface * * These interfaces are available only on Windows. The * [sqlite3_win32_set_directory] interface is used to set the value associated * with the [sqlite3_temp_directory] or [sqlite3_data_directory] variable, to * zValue, depending on the value of the type parameter. The zValue parameter * should be NULL to cause the previous value to be freed via [sqlite3_free]; * a non-NULL value will be copied into memory obtained from [sqlite3_malloc] * prior to being used. The [sqlite3_win32_set_directory] interface returns * [SQLITE_OK] to indicate success, [SQLITE_ERROR] if the type is unsupported, * or [SQLITE_NOMEM] if memory could not be allocated. The value of the * [sqlite3_data_directory] variable is intended to act as a replacement for * the current directory on the sub-platforms of Win32 where that concept is * not present, e.g. WinRT and UWP. The [sqlite3_win32_set_directory8] and * [sqlite3_win32_set_directory16] interfaces behave exactly the same as the * sqlite3_win32_set_directory interface except the string parameter must be * UTF-8 or UTF-16, respectively.

**Native result:** `int`.

**Call shape [`sqlite3_win32_set_directory`](../db.lm2#L28591):**

```lm2
db\sql\sqlite3\win32_set_directory(input_type input_zValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6961) · [sqlite3.h:6980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6980) · [sqlite3.c:7302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7302) · [sqlite3.c:7303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L7303)


<a id="method-capi_ce2543d7f21944af"></a>
## `sqlite3_win32_set_directory16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `ulong` | Identifier for directory being set or reset |
| `zValue` | `const_void_ptr` | New value for directory being set or reset |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_win32_set_directory16 ( unsigned long type , const void * zValue )
```

**Native result:** `int`.

**Call shape [`sqlite3_win32_set_directory16`](../db.lm2#L28575):**

```lm2
db\sql\sqlite3\win32_set_directory16(input_type input_zValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6985) · [sqlite3.c:50648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50648) · [sqlite3.c:50649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50649)


<a id="method-capi_244c77aa1bf150a4"></a>
## `sqlite3_win32_set_directory8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `ulong` | Identifier for directory being set or reset |
| `zValue` | `const_char_ptr` | New value for directory being set or reset |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3_win32_set_directory8 ( unsigned long type , const char * zValue )
```

**Native result:** `int`.

**Call shape [`sqlite3_win32_set_directory8`](../db.lm2#L28563):**

```lm2
db\sql\sqlite3\win32_set_directory8(input_type input_zValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:6984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6984) · [sqlite3.c:50604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50604) · [sqlite3.c:50605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50605)


<a id="method-capi_a4a5f269247467f5"></a>
## `sqlite3changegroup_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `nData` | `int` | — |
| `pData` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_add ( sqlite3_changegroup * , int nData , void * pData )
```

* CAPI3REF: Add A Changeset To A Changegroup * METHOD: sqlite3_changegroup * * Add all changes within the changeset (or patchset) in buffer pData (size * nData bytes) to the changegroup. * * If the buffer contains a patchset, then all prior calls to this function * on the same changegroup object must also have specified patchsets. Or, if * the buffer contains a changeset, so must have the earlier calls to this * function. Otherwise, SQLITE_ERROR is returned and no changes are added * to the changegroup. * * Rows within the changeset and changegroup are identified by the values in * their PRIMARY KEY columns. A change in the changeset is considered to * apply to the same row as a change already present in the changegroup if * the two rows have the same primary key. * * Changes to rows that do not already appear in the changegroup are * simply copied into it. Or, if both the new changeset and the changegroup * contain changes that apply to a single row, the final contents of the * changegroup depends on the type of each change, as follows: * * <table border=1 style="margin-left:8ex;margin-right:8ex"> * <tr><th style="white-space:pre">Existing Change </th> * <th style="white-space:pre">New Change </th> * <th>Output Change * <tr><td>INSERT <td>INSERT <td> * The new change is ignored. This case does not occur if the new * changeset was recorded immediately after the changesets already * added to the changegroup. * <tr><td>INSERT <td>UPDATE <td> * The INSERT change remains in the changegroup. The values in the * INSERT change are modified as if the row was inserted by the * existing change and then updated according to the new change. * <tr><td>INSERT <td>DELETE <td> * The existing INSERT is removed from the changegroup. The DELETE is * not added. * <tr><td>UPDATE <td>INSERT <td> * The new change is ignored. This case does not occur if the new * changeset was recorded immediately after the changesets already * added to the changegroup. * <tr><td>UPDATE <td>UPDATE <td> * The existing UPDATE remains within the changegroup. It is amended * so that the accompanying values are as if the row was updated once * by the existing change and then again by the new change. * <tr><td>UPDATE <td>DELETE <td> * The existing UPDATE is replaced by the new DELETE within the * changegroup. * <tr><td>DELETE <td>INSERT <td> * If one or more of the column values in the row inserted by the * new change differ from those in the row deleted by the existing * change, the existing DELETE is replaced by an UPDATE within the * changegroup. Otherwise, if the inserted row is exactly the same * as the deleted row, the existing DELETE is simply discarded. * <tr><td>DELETE <td>UPDATE <td> * The new change is ignored. This case does not occur if the new * changeset was recorded immediately after the changesets already * added to the changegroup. * <tr><td>DELETE <td>DELETE <td> * The new change is ignored. This case does not occur if the new * changeset was recorded immediately after the changesets already * added to the changegroup. * </table> * * If the new changeset contains changes to a table that is already present * in the changegroup, then the number of columns and the position of the * primary key columns for the table must be consistent. If this is not the * case, this function fails with SQLITE_SCHEMA. Except, if the changegroup * object has been configured with a database schema using the * sqlite3changegroup_schema() API, then it is possible to combine changesets * with different numbers of columns for a single table, provided that * they are otherwise compatible. * * If the input changeset appears to be corrupt and the corruption is * detected, SQLITE_CORRUPT is returned. Or, if an out-of-memory condition * occurs during processing, this function returns SQLITE_NOMEM. * * In all cases, if an error occurs the state of the final contents of the * changegroup is undefined. If no error occurs, SQLITE_OK is returned.

* Add the changeset currently stored in buffer pData, size nData bytes,
* to changeset-group p.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_add`](../db.lm2#L25499):**

```lm2
db\sql\sqlite3\sqlite3changegroup_add(input_arg1 input_nData input_pData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241864) · [sqlite3.h:12553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12553) · [sqlite3.h:12634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12634)


<a id="method-capi_1b0af884a9d4dbc5"></a>
## `sqlite3changegroup_add_change`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `@sqlite3_changeset_iter` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_add_change ( sqlite3_changegroup * , sqlite3_changeset_iter * )
```

* CAPI3REF: Add A Single Change To A Changegroup * METHOD: sqlite3_changegroup * * This function adds the single change currently indicated by the iterator * passed as the second argument to the changegroup object. The rules for * adding the change are just as described for [sqlite3changegroup_add()]. * * If the change is successfully added to the changegroup, SQLITE_OK is * returned. Otherwise, an SQLite error code is returned. * * The iterator must point to a valid entry when this function is called. * If it does not, SQLITE_ERROR is returned and no change is added to the * changegroup. Additionally, the iterator must not have been opened with * the SQLITE_CHANGESETAPPLY_INVERT flag. In this case SQLITE_ERROR is also * returned.

* Add a single change to a changeset-group.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_add_change`](../db.lm2#L25551):**

```lm2
db\sql\sqlite3\sqlite3changegroup_add_change(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241880) · [sqlite3.h:12636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12636) · [sqlite3.h:12653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12653)


<a id="method-capi_6db4532509aadad7"></a>
## `sqlite3changegroup_add_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `xInput` | `sqlite3changegroup_add_strm_xInput_callback` | — |
| `pIn` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_add_strm ( sqlite3_changegroup * , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn )
```

* Streaming versions of changegroup_add().

**Native result:** `int`.

**Call shape [`sqlite3changegroup_add_strm`](../db.lm2#L25585):**

```lm2
db\sql\sqlite3\sqlite3changegroup_add_strm(input_arg1 input_xInput input_pIn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241914) · [sqlite3.h:13399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13399)


<a id="method-capi_ef390ffb8ee283be"></a>
## `sqlite3changegroup_change_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `eOp` | `int` | — |
| `zTab` | `const_char_ptr` | — |
| `bIndirect` | `int` | — |
| `pzErr` | `@@char` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_begin ( sqlite3_changegroup * , int eOp , const char * zTab , int bIndirect , char * * pzErr )
```

* CAPI3REF: Begin adding a change to a changegroup * * This API is used, in concert with other sqlite3changegroup_change_xxx() * APIs, to add changes to a changegroup object one at a time. To add a * single change, the caller must: * * 1. Invoke sqlite3changegroup_change_begin() to indicate the type of * change (INSERT, UPDATE or DELETE), the affected table and whether * or not the change should be marked as indirect. * * 2. Invoke sqlite3changegroup_change_int64() or one of the other four * value functions - _null(), _double(), _text() or _blob() - one or * more times to specify old.* and new.* values for the change being * constructed. * * 3. Invoke sqlite3changegroup_change_finish() to either finish adding * the change to the group, or to discard the change altogether. * * The first argument to this function must be a pointer to the existing * changegroup object that the change will be added to. The second argument * must be SQLITE_INSERT, SQLITE_UPDATE or SQLITE_DELETE. The third is the * name of the table that the change affects, and the fourth is a boolean * flag specifying whether the change should be marked as "indirect" (if * bIndirect is non-zero) or not indirect (if bIndirect is zero). * * Following a successful call to this function, this function may not be * called again on the same changegroup object until after * sqlite3changegroup_change_finish() has been called. Doing so is an * SQLITE_MISUSE error. * * The changegroup object passed as the first argument must be already * configured with schema data for the specified table. It may be configured * either by calling sqlite3changegroup_schema() with a database that contains * the table, or sqlite3changegroup_add() with a changeset that contains the * table. If the changegroup object has not been configured with a schema for * the specified table when this function is called, SQLITE_ERROR is returned. * * If successful, SQLITE_OK is returned. Otherwise, if an error occurs, an * SQLite error code is returned. In this case, if argument pzErr is non-NULL, * then (*pzErr) may be set to point to a buffer containing a utf-8 formated, * nul-terminated, English language error message. It is the responsibility * of the caller to eventually free this buffer using sqlite3_free().

* Begin adding a change to a changegroup object.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_change_begin`](../db.lm2#L25368):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_begin(input_arg1 input_eOp input_zTab input_bIndirect input_pzErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242389) · [sqlite3.h:13492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13492) · [sqlite3.h:13536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13536)


<a id="method-capi_498376190cb29b1e"></a>
## `sqlite3changegroup_change_blob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `arg3` | `int` | — |
| `pVal` | `const_void_ptr` | — |
| `nVal` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_blob ( sqlite3_changegroup * , int , int , const void * pVal , int nVal )
```

* CAPI3REF: Add a blob to a changegroup * * This function is similar to sqlite3changegroup_change_int64(). It configures * the currently accumulated change with a blob value instead of a 64-bit * integer. Parameter pVal points to a buffer containing the blob. Parameter * nVal is the size of the blob in bytes.

* Configure the change currently under construction with a blob value.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_change_blob`](../db.lm2#L25427):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_blob(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242569) · [sqlite3.h:13614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13614) · [sqlite3.h:13622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13622)


<a id="method-capi_6901362ece7ab082"></a>
## `sqlite3changegroup_change_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `arg3` | `int` | — |
| `arg4` | `double` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_double ( sqlite3_changegroup * , int , int , double )
```

* CAPI3REF: Add an double to a changegroup * * This function is similar to sqlite3changegroup_change_int64(). Except that * it configures the change currently being constructed with a real value * instead of a 64-bit integer.

* Configure the change currently under construction with a real value.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_change_double`](../db.lm2#L25446):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_double(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242521) · [sqlite3.h:13591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13591) · [sqlite3.h:13598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13598)


<a id="method-capi_3eb5bfbaa0183d53"></a>
## `sqlite3changegroup_change_finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `bDiscard` | `int` | — |
| `pzErr` | `@@char` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_finish ( sqlite3_changegroup * , int bDiscard , char * * pzErr )
```

* CAPI3REF: Finish adding one-at-at-time changes to a changegroup * * This function may only be called following a successful call to * sqlite3changegroup_change_begin(). Otherwise, it is an SQLITE_MISUSE error. * * If parameter bDiscard is non-zero, then the current change is simply * discarded. In this case this function is always successful and SQLITE_OK * returned. * * If parameter bDiscard is zero, then an attempt is made to add the current * change to the changegroup. Assuming the changegroup is configured to * produce a changeset (not a patchset), this requires that: * * * If the change is an INSERT or DELETE, then a value must be specified * for all columns of the new.* or old.* record, respectively. * * * If the change is an UPDATE record, then values must be provided for * the PRIMARY KEY columns of the old.* record, but must not be provided * for PRIMARY KEY columns of the new.* record. * * * If the change is an UPDATE record, then for each non-PRIMARY KEY * column in the old.* record for which a value has been provided, a * value must also be provided for the same column in the new.* record. * Similarly, for each non-PK column in the old.* record for which * a value is not provided, a value must not be provided for the same * column in the new.* record. * * * All values specified for PRIMARY KEY columns must be non-NULL. * * Otherwise, it is an error. * * If the changegroup already contains a change for the same row (identified * by PRIMARY KEY columns), then the current change is combined with the * existing change in the same way as for sqlite3changegroup_add(). * * For a patchset, all of the above rules apply except that it doesn't matter * whether or not values are provided for the non-PK old.* record columns * for an UPDATE or DELETE change. This means that code used to produce * a changeset using the sqlite3changegroup_change_xxx() APIs may also * be used to produce patchsets. * * If the call is successful, SQLITE_OK is returned. Otherwise, if an error * occurs, an SQLite error code is returned. If an error is returned and * parameter pzErr is not NULL, then (*pzErr) may be set to point to a buffer * containing a nul-terminated, utf-8 encoded, English language error message. * It is the responsibility of the caller to eventually free any such error * message buffer using sqlite3_free().

* Finish any change currently being constructed by the changegroup object.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_change_finish`](../db.lm2#L25517):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_finish(input_arg1 input_bDiscard input_pzErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242595) · [sqlite3.h:13626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13626) · [sqlite3.h:13675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13675)


<a id="method-capi_5e60b5306dcf627a"></a>
## `sqlite3changegroup_change_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `bNew` | `int` | — |
| `iCol` | `int` | — |
| `iVal` | `sqlite3_int64` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_int64 ( sqlite3_changegroup * , int bNew , int iCol , sqlite3_int64 iVal )
```

* CAPI3REF: Add a 64-bit integer to a changegroup * * This function may only be called between a successful call to * sqlite3changegroup_change_begin() and its matching * sqlite3changegroup_change_finish() call. If it is called at any * other time, it is an SQLITE_MISUSE error. Calling this function * specifies a 64-bit integer value to be used in the change currently being * added to the changegroup object passed as the first argument. * * The second parameter, bNew, specifies whether the value is to be part of * the new.* (if bNew is non-zero) or old.* (if bNew is zero) record of * the change under construction. If this does not match the type of change * specified by the preceding call to sqlite3changegroup_change_begin() (i.e. * an old.* value for an SQLITE_INSERT change, or a new.* value for an * SQLITE_DELETE), then SQLITE_ERROR is returned. * * The third parameter specifies the column of the old.* or new.* record that * the value will be a part of. If the specified table has an explicit primary * key, then this is the index of the table column, numbered from 0 in the order * specified within the CREATE TABLE statement. Or, if the table uses an * implicit rowid key, then the column 0 is the rowid and the explicit columns * are numbered starting from 1. If the iCol parameter is less than 0 or greater * than the index of the last column in the table, SQLITE_RANGE is returned. * * The fourth parameter is the integer value to use as part of the old.* or * new.* record. * * If this call is successful, SQLITE_OK is returned. Otherwise, if an * error occurs, an SQLite error code is returned.

* Configure the change currently under construction with an integer value.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_change_int64`](../db.lm2#L25466):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_int64(input_arg1 input_bNew input_iCol input_iVal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242481) · [sqlite3.h:13544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13544) · [sqlite3.h:13575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13575)


<a id="method-capi_25d9f9da26106d93"></a>
## `sqlite3changegroup_change_null`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `arg3` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_null ( sqlite3_changegroup * , int , int )
```

* CAPI3REF: Add a NULL to a changegroup * * This function is similar to sqlite3changegroup_change_int64(). Except that * it configures the change currently under construction with a NULL value * instead of a 64-bit integer.

* Configure the change currently under construction with a null value.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_change_null`](../db.lm2#L25385):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_null(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242502) · [sqlite3.h:13582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13582) · [sqlite3.h:13589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13589)


<a id="method-capi_eb98eeb0137f011e"></a>
## `sqlite3changegroup_change_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `arg3` | `int` | — |
| `pVal` | `const_char_ptr` | — |
| `nVal` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_change_text ( sqlite3_changegroup * , int , int , const char * pVal , int nVal )
```

* CAPI3REF: Add a text value to a changegroup * * This function is similar to sqlite3changegroup_change_int64(). It configures * the currently accumulated change with a text value instead of a 64-bit * integer. Parameter pVal points to a buffer containing the text encoded using * utf-8. Parameter nVal may either be the size of the text value in bytes, or * else a negative value, in which case the buffer pVal points to is assumed to * be nul-terminated.

* Configure the change currently under construction with a text value.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_change_text`](../db.lm2#L25406):**

```lm2
db\sql\sqlite3\sqlite3changegroup_change_text(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242542) · [sqlite3.h:13600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13600) · [sqlite3.h:13610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13610)


<a id="method-capi_4bb73412a4a2d046"></a>
## `sqlite3changegroup_config`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `int` | — |
| `pArg` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_config ( sqlite3_changegroup * , int , void * pArg )
```

* CAPI3REF: Configure a changegroup object * * Configure the changegroup object passed as the first argument. * At present the only valid value for the second parameter is * [SQLITE_CHANGEGROUP_CONFIG_PATCHSET].

* Configure a changegroup object.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_config`](../db.lm2#L25482):**

```lm2
db\sql\sqlite3\sqlite3changegroup_config(input_arg1 input_arg2 input_pArg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241812) · [sqlite3.h:13455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13455) · [sqlite3.h:13462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13462)


<a id="method-capi_437514c827c5037a"></a>
## `sqlite3changegroup_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |

```c
SQLITE_API void sqlite3changegroup_delete ( sqlite3_changegroup * )
```

* CAPI3REF: Delete A Changegroup Object * DESTRUCTOR: sqlite3_changegroup

* Delete a changegroup object.

**Native result:** `void`.

**Call shape [`sqlite3changegroup_delete`](../db.lm2#L29063):**

```lm2
db\sql\sqlite3\sqlite3changegroup_delete(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241944) · [sqlite3.h:12691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12691) · [sqlite3.h:12695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12695)


<a id="method-capi_727374fec09cac73"></a>
## `sqlite3changegroup_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pp` | `@@sqlite3_changegroup` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_new ( sqlite3_changegroup * * pp )
```

* CAPI3REF: Create A New Changegroup Object * CONSTRUCTOR: sqlite3_changegroup * * An sqlite3_changegroup object is used to combine two or more changesets * (or patchsets) into a single changeset (or patchset). A single changegroup * object may combine changesets or patchsets, but not both. The output is * always in the same format as the input. * * If successful, this function returns SQLITE_OK and populates (*pp) with * a pointer to a new sqlite3_changegroup object before returning. The caller * should eventually free the returned object using a call to * sqlite3changegroup_delete(). If an error occurs, an SQLite error code * (i.e. SQLITE_NOMEM) is returned and *pp is set to NULL. * * The usual usage pattern for an sqlite3_changegroup object is as follows: * * <ul> * <li> It is created using a call to sqlite3changegroup_new(). * * <li> Zero or more changesets (or patchsets) are added to the object * by calling sqlite3changegroup_add(). * * <li> The result of combining all input changesets together is obtained * by the application via a call to sqlite3changegroup_output(). * * <li> The object is deleted using a call to sqlite3changegroup_delete(). * </ul> * * Any number of calls to add() and output() may be made between the calls to * new() and delete(), and in any order. * * As well as the regular sqlite3changegroup_add() and * sqlite3changegroup_output() functions, also available are the streaming * versions sqlite3changegroup_add_strm() and sqlite3changegroup_output_strm().

* Allocate a new, empty, sqlite3_changegroup.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_new`](../db.lm2#L28758):**

```lm2
db\sql\sqlite3\sqlite3changegroup_new(input_pp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241796) · [sqlite3.h:12483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12483) · [sqlite3.h:12519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12519)


<a id="method-capi_ca3450039d05d6c3"></a>
## `sqlite3changegroup_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `pnData` | `@int` | [out] Size of output buffer in bytes |
| `ppData` | `@@` | [out] Pointer to output buffer |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_output ( sqlite3_changegroup * , int * pnData , void * * ppData )
```

* CAPI3REF: Obtain A Composite Changeset From A Changegroup * METHOD: sqlite3_changegroup * * Obtain a buffer containing a changeset (or patchset) representing the * current contents of the changegroup. If the inputs to the changegroup * were themselves changesets, the output is a changeset. Or, if the * inputs were patchsets, the output is also a patchset. * * As with the output of the sqlite3session_changeset() and * sqlite3session_patchset() functions, all changes related to a single * table are grouped together in the output of this function. Tables appear * in the same order as for the very first changeset added to the changegroup. * If the second or subsequent changesets added to the changegroup contain * changes for tables that do not appear in the first changeset, they are * appended onto the end of the output changeset, again in the order in * which they are first encountered. * * If an error occurs, an SQLite error code is returned and the output * variables (*pnData) and (*ppData) are set to 0. Otherwise, SQLITE_OK * is returned and the output variables are set to the size of and a * pointer to the output buffer, respectively. In this case it is the * responsibility of the caller to eventually free the buffer using a * call to sqlite3_free().

* Obtain a buffer containing a changeset representing the concatenation
* of all changesets added to the group so far.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_output`](../db.lm2#L25535):**

```lm2
db\sql\sqlite3\sqlite3changegroup_output(input_arg1 input_pnData input_ppData)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241902) · [sqlite3.h:12660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12660) · [sqlite3.h:12685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12685) · [sqlite3.c:13008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13008) · [sqlite3.c:13009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13009)


<a id="method-capi_a92f59441818cabf"></a>
## `sqlite3changegroup_output_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `xOutput` | `sqlite3changegroup_output_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_output_strm ( sqlite3_changegroup * , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Streaming versions of changegroup_output().

**Native result:** `int`.

**Call shape [`sqlite3changegroup_output_strm`](../db.lm2#L25600):**

```lm2
db\sql\sqlite3\sqlite3changegroup_output_strm(input_arg1 input_xOutput input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241933) · [sqlite3.h:13403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13403)


<a id="method-capi_b20764d7b0196c9b"></a>
## `sqlite3changegroup_schema`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_changegroup` | — |
| `arg2` | `@sqlite3` | SQLite database connection object used to access an open database and its connection-wide configuration and operations. |
| `zDb` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changegroup_schema ( sqlite3_changegroup * , sqlite3 * , const char * zDb )
```

* CAPI3REF: Add a Schema to a Changegroup * METHOD: sqlite3_changegroup_schema * * This method may be used to optionally enforce the rule that the changesets * added to the changegroup handle must match the schema of database zDb * ("main", "temp", or the name of an attached database). If * sqlite3changegroup_add() is called to add a changeset that is not compatible * with the configured schema, SQLITE_SCHEMA is returned and the changegroup * object is left in an undefined state. * * A changeset schema is considered compatible with the database schema in * the same way as for sqlite3changeset_apply(). Specifically, for each * table in the changeset, there exists a database table with: * * <ul> * <li> The name identified by the changeset, and * <li> at least as many columns as recorded in the changeset, and * <li> the primary key columns in the same position as recorded in * the changeset. * </ul> * * The output of the changegroup object always has the same schema as the * database nominated using this function. In cases where changesets passed * to sqlite3changegroup_add() have fewer columns than the corresponding table * in the database schema, these are filled in using the default column * values from the database schema. This makes it possible to combined * changesets that have different numbers of columns for a single table * within a changegroup, provided that they are otherwise compatible.

* Provide a database schema to the changegroup object.

**Native result:** `int`.

**Call shape [`sqlite3changegroup_schema`](../db.lm2#L25570):**

```lm2
db\sql\sqlite3\sqlite3changegroup_schema(input_arg1 input_arg2 input_zDb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241839) · [sqlite3.h:12521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12521) · [sqlite3.h:12551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12551) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)


<a id="method-capi_a391710a1a3d9a07"></a>
## `sqlite3changeset_apply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Apply change to "main" db of this handle |
| `nChangeset` | `int` | Size of changeset in bytes |
| `pChangeset` | `@` | Changeset blob |
| `xFilter` | `sqlite3changeset_apply_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_xConflict_callback` | — |
| `pCtx` | `@` | First argument passed to xConflict |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_apply ( sqlite3 * db , int nChangeset , void * pChangeset , int ( * xFilter ) ( void * pCtx , const char * zTab ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx )
```

* CAPI3REF: Apply A Changeset To A Database * * Apply a changeset or patchset to a database. These functions attempt to * update the "main" database attached to handle db with the changes found in * the changeset passed via the second and third arguments. * * All changes made by these functions are enclosed in a savepoint transaction. * If any other error (aside from a constraint failure when attempting to * write to the target database) occurs, then the savepoint transaction is * rolled back, restoring the target database to its original state, and an * SQLite error code returned. Additionally, starting with version 3.51.0, * an error code and error message that may be accessed using the * [sqlite3_errcode()] and [sqlite3_errmsg()] APIs are left in the database * handle. * * The fourth argument (xFilter) passed to these functions is the "filter * callback". This may be passed NULL, in which case all changes in the * changeset are applied to the database. For sqlite3changeset_apply() and * sqlite3_changeset_apply_v2(), if it is not NULL, then it is invoked once * for each table affected by at least one change in the changeset. In this * case the table name is passed as the second argument, and a copy of * the context pointer passed as the sixth argument to apply() or apply_v2() * as the first. If the "filter callback" returns zero, then no attempt is * made to apply any changes to the table. Otherwise, if the return value is * non-zero, all changes related to the table are attempted. * * For sqlite3_changeset_apply_v3(), the xFilter callback is invoked once * per change. The second argument in this case is an sqlite3_changeset_iter * that may be queried using the usual APIs for the details of the current * change. If the "filter callback" returns zero in this case, then no attempt * is made to apply the current change. If it returns non-zero, the change * is applied. * * For each table that is not excluded by the filter callback, this function * tests that the target database contains a compatible table. A table is * considered compatible if all of the following are true: * * <ul> * <li> The table has the same name as the name recorded in the * changeset, and * <li> The table has at least as many columns as recorded in the * changeset, and * <li> The table has primary key columns in the same position as * recorded in the changeset. * </ul> * * If there is no compatible table, it is not an error, but none of the * changes associated with the table are applied. A warning message is issued * via the sqlite3_log() mechanism with the error code SQLITE_SCHEMA. At most * one such warning is issued for each table in the changeset. * * For each change for which there is a compatible table, an attempt is made * to modify the table contents according to each UPDATE, INSERT or DELETE * change that is not excluded by a filter callback. If a change cannot be * applied cleanly, the conflict handler function passed as the fifth argument * to sqlite3changeset_apply() may be invoked. A description of exactly when * the conflict handler is invoked for each type of change is below. * * Unlike the xFilter argument, xConflict may not be passed NULL. The results * of passing anything other than a valid function pointer as the xConflict * argument are undefined. * * Each time the conflict handler function is invoked, it must return one * of [SQLITE_CHANGESET_OMIT], [SQLITE_CHANGESET_ABORT] or * [SQLITE_CHANGESET_REPLACE]. SQLITE_CHANGESET_REPLACE may only be returned * if the second argument passed to the conflict handler is either * SQLITE_CHANGESET_DATA or SQLITE_CHANGESET_CONFLICT. If the conflict-handler * returns an illegal value, any changes already made are rolled back and * the call to sqlite3changeset_apply() returns SQLITE_MISUSE. Different * actions are taken by sqlite3changeset_apply() depending on the value * returned by each invocation of the conflict-handler function. Refer to * the documentation for the three * [SQLITE_CHANGESET_OMIT|available return values] for details. * * <dl> * <dt>DELETE Changes<dd> * For each DELETE change, the function checks if the target database * contains a row with the same primary key value (or values) as the * original row values stored in the changeset. If it does, and the values * stored in all non-primary key columns also match the values stored in * the changeset the row is deleted from the target database. * * If a row with matching primary key values is found, but one or more of * the non-primary key fields contains a value different from the original * row value stored in the changeset, the conflict-handler function is * invoked with [SQLITE_CHANGESET_DATA] as the second argument. If the * database table has more columns than are recorded in the changeset, * only the values of those non-primary key fields are compared against * the current database contents - any trailing database table columns * are ignored. * * If no row with matching primary key values is found in the database, * the conflict-handler function is invoked with [SQLITE_CHANGESET_NOTFOUND] * passed as the second argument. * * If the DELETE operation is attempted, but SQLite returns SQLITE_CONSTRAINT * (which can only happen if a foreign key constraint is violated), the * conflict-handler function is invoked with [SQLITE_CHANGESET_CONSTRAINT] * passed as the second argument. This includes the case where the DELETE * operation is attempted because an earlier call to the conflict handler * function returned [SQLITE_CHANGESET_REPLACE]. * * <dt>INSERT Changes<dd> * For each INSERT change, an attempt is made to insert the new row into * the database. If the changeset row contains fewer fields than the * database table, the trailing fields are populated with their default * values. * * If the attempt to insert the row fails because the database already * contains a row with the same primary key values, the conflict handler * function is invoked with the second argument set to * [SQLITE_CHANGESET_CONFLICT]. * * If the attempt to insert the row fails because of some other constraint * violation (e.g. NOT NULL or UNIQUE), the conflict handler function is * invoked with the second argument set to [SQLITE_CHANGESET_CONSTRAINT]. * This includes the case where the INSERT operation is re-attempted because * an earlier call to the conflict handler function returned * [SQLITE_CHANGESET_REPLACE]. * * <dt>UPDATE Changes<dd> * For each UPDATE change, the function checks if the target database * contains a row with the same primary key value (or values) as the * original row values stored in the changeset. If it does, and the values * stored in all modified non-primary key columns also match the values * stored in the changeset the row is updated within the target database. * * If a row with matching primary key values is found, but one or more of * the modified non-primary key fields contains a value different from an * original row value stored in the changeset, the conflict-handler function * is invoked with [SQLITE_CHANGESET_DATA] as the second argument. Since * UPDATE changes only contain values for non-primary key fields that are * to be modified, only those fields need to match the original values to * avoid the SQLITE_CHANGESET_DATA conflict-handler callback. * * If no row with matching primary key values is found in the database, * the conflict-handler function is invoked with [SQLITE_CHANGESET_NOTFOUND] * passed as the second argument. * * If the UPDATE operation is attempted, but SQLite returns * SQLITE_CONSTRAINT, the conflict-handler function is invoked with * [SQLITE_CHANGESET_CONSTRAINT] passed as the second argument. * This includes the case where the UPDATE operation is attempted after * an earlier call to the conflict handler function returned * [SQLITE_CHANGESET_REPLACE]. * </dl> * * It is safe to execute SQL statements, including those that write to the * table that the callback related to, from within the xConflict callback. * This can be used to further customize the application's conflict * resolution strategy. * * If the output parameters (ppRebase) and (pnRebase) are non-NULL and * the input is a changeset (not a patchset), then sqlite3changeset_apply_v2() * may set (*ppRebase) to point to a "rebase" that may be used with the * sqlite3_rebaser APIs buffer before returning. In this case (*pnRebase) * is set to the size of the buffer in bytes. It is the responsibility of the * caller to eventually free any such buffer using sqlite3_free(). The buffer * is only allocated and populated if one or more conflicts were encountered * while applying the patchset. See comments surrounding the sqlite3_rebaser * APIs for further details. * * The behavior of sqlite3changeset_apply_v2() and its streaming equivalent * may be modified by passing a combination of * [SQLITE_CHANGESETAPPLY_NOSAVEPOINT | supported flags] as the 9th parameter. * * Note that the sqlite3changeset_apply_v2() API is still experimental * and therefore subject to change.

**Native result:** `int`.

**Call shape [`sqlite3changeset_apply`](../db.lm2#L27072):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12697) · [sqlite3.h:12867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12867) · [sqlite3.c:13189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13189) · [sqlite3.c:13190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13190) · [sqlite3.c:13191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13191) · [sqlite3.c:13201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13201)


<a id="method-capi_fb4bab4136f11582"></a>
## `sqlite3changeset_apply_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Apply change to "main" db of this handle |
| `xInput` | `sqlite3changeset_apply_strm_xInput_callback` | Input function |
| `pIn` | `@` | First arg for xInput |
| `xFilter` | `sqlite3changeset_apply_strm_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_strm_xConflict_callback` | — |
| `pCtx` | `@` | First argument passed to xConflict |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_strm ( sqlite3 * db , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xFilter ) ( void * pCtx , const char * zTab ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx )
```

* CAPI3REF: Streaming Versions of API functions. * * The six streaming API xxx_strm() functions serve similar purposes to the * corresponding non-streaming API functions: * * <table border=1 style="margin-left:8ex;margin-right:8ex"> * <tr><th>Streaming function<th>Non-streaming equivalent</th> * <tr><td>sqlite3changeset_apply_strm<td>[sqlite3changeset_apply] * <tr><td>sqlite3changeset_apply_strm_v2<td>[sqlite3changeset_apply_v2] * <tr><td>sqlite3changeset_concat_strm<td>[sqlite3changeset_concat] * <tr><td>sqlite3changeset_invert_strm<td>[sqlite3changeset_invert] * <tr><td>sqlite3changeset_start_strm<td>[sqlite3changeset_start] * <tr><td>sqlite3session_changeset_strm<td>[sqlite3session_changeset] * <tr><td>sqlite3session_patchset_strm<td>[sqlite3session_patchset] * </table> * * Non-streaming functions that accept changesets (or patchsets) as input * require that the entire changeset be stored in a single buffer in memory. * Similarly, those that return a changeset or patchset do so by returning * a pointer to a single large buffer allocated using sqlite3_malloc(). * Normally this is convenient. However, if an application running in a * low-memory environment is required to handle very large changesets, the * large contiguous memory allocations required can become onerous. * * In order to avoid this problem, instead of a single large buffer, input * is passed to a streaming API functions by way of a callback function that * the sessions module invokes to incrementally request input data as it is * required. In all cases, a pair of API function parameters such as * * * int nChangeset, * void *pChangeset, * * * Is replaced by: * * * int (*xInput)(void *pIn, void *pData, int *pnData), * void *pIn, * * * Each time the xInput callback is invoked by the sessions module, the first * argument passed is a copy of the supplied pIn context pointer. The second * argument, pData, points to a buffer (*pnData) bytes in size. Assuming no * error occurs the xInput method should copy up to (*pnData) bytes of data * into the buffer and set (*pnData) to the actual number of bytes copied * before returning SQLITE_OK. If the input is completely exhausted, (*pnData) * should be set to zero to indicate this. Or, if an error occurs, an SQLite * error code should be returned. In all cases, if an xInput callback returns * an error, all processing is abandoned and the streaming API function * returns a copy of the error code to the caller. * * In the case of sqlite3changeset_start_strm(), the xInput callback may be * invoked by the sessions module at any point during the lifetime of the * iterator. If such an xInput callback returns an error, the iterator enters * an error state, whereby all subsequent calls to iterator functions * immediately fail with the same error code as returned by xInput. * * Similarly, streaming API functions that return changesets (or patchsets) * return them in chunks by way of a callback function instead of via a * pointer to a single large buffer. In this case, a pair of parameters such * as: * * * int *pnChangeset, * void **ppChangeset, * * * Is replaced by: * * * int (*xOutput)(void *pOut, const void *pData, int nData), * void *pOut * * * The xOutput callback is invoked zero or more times to return data to * the application. The first parameter passed to each call is a copy of the * pOut pointer supplied by the application. The second parameter, pData, * points to a buffer nData bytes in size containing the chunk of output * data being returned. If the xOutput callback successfully processes the * supplied data, it should return SQLITE_OK to indicate success. Otherwise, * it should return some other SQLite error code. In this case processing * is immediately abandoned and the streaming API function returns a copy * of the xOutput error code to the application. * * The sessions module never invokes an xOutput callback with the third * parameter set to a value less than or equal to zero. Other than this, * no guarantees are made as to the size of the chunks of data returned.

**Native result:** `int`.

**Call shape [`sqlite3changeset_apply_strm`](../db.lm2#L27673):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:13225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13225) · [sqlite3.h:13315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13315) · [sqlite3.c:13637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13637) · [sqlite3.c:13649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13649) · [sqlite3.c:13639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13639) · [sqlite3.c:13638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13638)


<a id="method-capi_9715fb4863f9bb44"></a>
## `sqlite3changeset_apply_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Apply change to "main" db of this handle |
| `nChangeset` | `int` | Size of changeset in bytes |
| `pChangeset` | `@` | Changeset blob |
| `xFilter` | `sqlite3changeset_apply_v2_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_v2_xConflict_callback` | — |
| `pCtx` | `@` | First argument passed to xConflict |
| `ppRebase` | `@@` | — |
| `pnRebase` | `@int` | [out] Rebase data |
| `flags` | `int` | SESSION_CHANGESETAPPLY_* flags |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_v2 ( sqlite3 * db , int nChangeset , void * pChangeset , int ( * xFilter ) ( void * pCtx , const char * zTab ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx , void * * ppRebase , int * pnRebase , int flags )
```

**Native result:** `int`.

**Call shape [`sqlite3changeset_apply_v2`](../db.lm2#L27022):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_v2(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12882) · [sqlite3.c:13204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13204) · [sqlite3.c:13218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13218) · [sqlite3.c:13205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13205) · [sqlite3.c:13206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13206) · [sqlite3.c:13216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13216) · [sqlite3.c:13217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13217)


<a id="method-capi_b9b94555b853dfc4"></a>
## `sqlite3changeset_apply_v2_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Apply change to "main" db of this handle |
| `xInput` | `sqlite3changeset_apply_v2_strm_xInput_callback` | Input function |
| `pIn` | `@` | First arg for xInput |
| `xFilter` | `sqlite3changeset_apply_v2_strm_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_v2_strm_xConflict_callback` | — |
| `pCtx` | `@` | First argument passed to xConflict |
| `ppRebase` | `@@` | — |
| `pnRebase` | `@int` | — |
| `flags` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_v2_strm ( sqlite3 * db , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xFilter ) ( void * pCtx , const char * zTab ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx , void * * ppRebase , int * pnRebase , int flags )
```

**Native result:** `int`.

**Call shape [`sqlite3changeset_apply_v2_strm`](../db.lm2#L27699):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_v2_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:13330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13330) · [sqlite3.c:13652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13652) · [sqlite3.c:13664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13664) · [sqlite3.c:13654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13654) · [sqlite3.c:13653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13653)


<a id="method-capi_72c0973cb270bed6"></a>
## `sqlite3changeset_apply_v3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Apply change to "main" db of this handle |
| `nChangeset` | `int` | Size of changeset in bytes |
| `pChangeset` | `@` | Changeset blob |
| `xFilter` | `sqlite3changeset_apply_v3_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_v3_xConflict_callback` | — |
| `pCtx` | `@` | First argument passed to xConflict |
| `ppRebase` | `@@` | — |
| `pnRebase` | `@int` | [out] Rebase data |
| `flags` | `int` | SESSION_CHANGESETAPPLY_* flags |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_v3 ( sqlite3 * db , int nChangeset , void * pChangeset , int ( * xFilter ) ( void * pCtx , sqlite3_changeset_iter * p ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx , void * * ppRebase , int * pnRebase , int flags )
```

**Native result:** `int`.

**Call shape [`sqlite3changeset_apply_v3`](../db.lm2#L27048):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_v3(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12899) · [sqlite3.c:13221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13221) · [sqlite3.c:13235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13235) · [sqlite3.c:13222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13222) · [sqlite3.c:13223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13223) · [sqlite3.c:13233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13233) · [sqlite3.c:13234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13234)


<a id="method-capi_595edb9f3f6503cf"></a>
## `sqlite3changeset_apply_v3_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Apply change to "main" db of this handle |
| `xInput` | `sqlite3changeset_apply_v3_strm_xInput_callback` | Input function |
| `pIn` | `@` | First arg for xInput |
| `xFilter` | `sqlite3changeset_apply_v3_strm_xFilter_callback` | — |
| `xConflict` | `sqlite3changeset_apply_v3_strm_xConflict_callback` | — |
| `pCtx` | `@` | First argument passed to xConflict |
| `ppRebase` | `@@` | — |
| `pnRebase` | `@int` | — |
| `flags` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_apply_v3_strm ( sqlite3 * db , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xFilter ) ( void * pCtx , sqlite3_changeset_iter * p ) , int ( * xConflict ) ( void * pCtx , int eConflict , sqlite3_changeset_iter * p ) , void * pCtx , void * * ppRebase , int * pnRebase , int flags )
```

**Native result:** `int`.

**Call shape [`sqlite3changeset_apply_v3_strm`](../db.lm2#L27725):**

```lm2
db\sql\sqlite3\sqlite3changeset_apply_v3_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:13347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13347) · [sqlite3.c:13669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13669) · [sqlite3.c:13681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13681) · [sqlite3.c:13671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13671) · [sqlite3.c:13670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13670)


<a id="method-capi_a5b97924f2735d66"></a>
## `sqlite3changeset_concat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nA` | `int` | Number of bytes in buffer pA |
| `pA` | `@` | Pointer to buffer containing changeset A |
| `nB` | `int` | Number of bytes in buffer pB |
| `pB` | `@` | Pointer to buffer containing changeset B |
| `pnOut` | `@int` | [out] Number of bytes in output changeset |
| `ppOut` | `@@` | [out] Buffer containing output changeset |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_concat ( int nA , void * pA , int nB , void * pB , int * pnOut , void * * ppOut )
```

* CAPI3REF: Concatenate Two Changeset Objects * * This function is used to concatenate two changesets, A and B, into a * single changeset. The result is a changeset equivalent to applying * changeset A followed by changeset B. * * This function combines the two input changesets using an * sqlite3_changegroup object. Calling it produces similar results as the * following code fragment: * * * sqlite3_changegroup *pGrp; * rc = sqlite3_changegroup_new(&pGrp); * if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nA, pA); * if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nB, pB); * if( rc==SQLITE_OK ){ * rc = sqlite3changegroup_output(pGrp, pnOut, ppOut); * }else{ * *ppOut = 0; * *pnOut = 0; * } * * * Refer to the sqlite3_changegroup documentation below for details.

**Native result:** `int`.

**Call shape [`sqlite3changeset_concat`](../db.lm2#L25131):**

```lm2
db\sql\sqlite3\sqlite3changeset_concat(input_nA input_pA input_nB input_pB input_pnOut input_ppOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12440) · [sqlite3.h:12466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12466) · [sqlite3.c:12788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12788) · [sqlite3.c:12790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12790) · [sqlite3.c:12789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12789) · [sqlite3.c:12791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12791) · [sqlite3.c:12792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12792) · [sqlite3.c:12793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12793)


<a id="method-capi_40efc865792e0cf3"></a>
## `sqlite3changeset_concat_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xInputA` | `sqlite3changeset_concat_strm_xInputA_callback` | — |
| `pInA` | `@` | — |
| `xInputB` | `sqlite3changeset_concat_strm_xInputB_callback` | — |
| `pInB` | `@` | — |
| `xOutput` | `sqlite3changeset_concat_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_concat_strm ( int ( * xInputA ) ( void * pIn , void * pData , int * pnData ) , void * pInA , int ( * xInputB ) ( void * pIn , void * pData , int * pnData ) , void * pInB , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Streaming version of sqlite3changeset_concat().

**Native result:** `int`.

**Call shape [`sqlite3changeset_concat_strm`](../db.lm2#L28534):**

```lm2
db\sql\sqlite3\sqlite3changeset_concat_strm(input_xInputA input_pInA input_xInputB input_pInB input_xOutput input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:241991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241991) · [sqlite3.h:13364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13364)


<a id="method-capi_f3e87d405b3a6145"></a>
## `sqlite3changeset_conflict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Changeset iterator |
| `iVal` | `int` | Column number |
| `ppValue` | `@@sqlite3_value` | [out] Value from conflicting row |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_conflict ( sqlite3_changeset_iter * pIter , int iVal , sqlite3_value * * ppValue )
```

* CAPI3REF: Obtain Conflicting Row Values From A Changeset Iterator * METHOD: sqlite3_changeset_iter * * This function should only be used with iterator objects passed to a * conflict-handler callback by [sqlite3changeset_apply()] with either * [SQLITE_CHANGESET_DATA] or [SQLITE_CHANGESET_CONFLICT]. If this function * is called on any other iterator, [SQLITE_MISUSE] is returned and *ppValue * is set to NULL. * * Argument iVal must be greater than or equal to 0, and less than the number * of columns in the table affected by the current change. Otherwise, * [SQLITE_RANGE] is returned and *ppValue is set to NULL. * * If successful, this function sets *ppValue to point to a protected * sqlite3_value object containing the iVal'th value from the * "conflicting row" associated with the current conflict-handler callback * and returns SQLITE_OK. * * If some other error occurs (e.g. an OOM condition), an SQLite error code * is returned and *ppValue is set to NULL.

**Native result:** `int`.

**Call shape [`sqlite3changeset_conflict`](../db.lm2#L25640):**

```lm2
db\sql\sqlite3\sqlite3changeset_conflict(input_pIter input_iVal input_ppValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12330) · [sqlite3.h:12352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12352) · [sqlite3.c:12675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12675) · [sqlite3.c:12674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12674) · [sqlite3.c:12676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12676)


<a id="method-capi_0aed3cbcfdb4f057"></a>
## `sqlite3changeset_finalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_finalize ( sqlite3_changeset_iter * pIter )
```

* CAPI3REF: Finalize A Changeset Iterator * METHOD: sqlite3_changeset_iter * * This function is used to finalize an iterator allocated with * [sqlite3changeset_start()]. * * This function should only be called on iterators created using the * [sqlite3changeset_start()] function. If an application calls this * function with an iterator passed to a conflict-handler by * [sqlite3changeset_apply()], [SQLITE_MISUSE] is immediately returned and the * call has no effect. * * If an error was encountered within a call to an sqlite3changeset_xxx() * function (for example an [SQLITE_CORRUPT] in [sqlite3changeset_next()] or an * [SQLITE_NOMEM] in [sqlite3changeset_new()]) then an error code corresponding * to that error is returned by this function. Otherwise, SQLITE_OK is * returned. This is to allow the following pattern (pseudo-code): * * * sqlite3changeset_start(); * while( SQLITE_ROW==sqlite3changeset_next() ){ * // Do something with change. * } * rc = sqlite3changeset_finalize(); * if( rc!=SQLITE_OK ){ * // An error has occurred * } *

* Finalize an iterator allocated with sqlite3changeset_start().
*
* This function may not be called on iterators passed to a conflict handler
* callback by changeset_apply().

**Native result:** `int`.

**Call shape [`sqlite3changeset_finalize`](../db.lm2#L29077):**

```lm2
db\sql\sqlite3\sqlite3changeset_finalize(input_pIter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:239203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239203) · [sqlite3.h:12375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12375) · [sqlite3.h:12405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12405)


<a id="method-capi_8c73455c3306ad9a"></a>
## `sqlite3changeset_fk_conflicts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Changeset iterator |
| `pnOut` | `@int` | [out] Number of FK violations |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_fk_conflicts ( sqlite3_changeset_iter * pIter , int * pnOut )
```

* CAPI3REF: Determine The Number Of Foreign Key Constraint Violations * METHOD: sqlite3_changeset_iter * * This function may only be called with an iterator passed to an * SQLITE_CHANGESET_FOREIGN_KEY conflict handler callback. In this case * it sets the output variable to the total number of known foreign key * violations in the destination database and returns SQLITE_OK. * * In all other cases this function returns SQLITE_MISUSE.

**Native result:** `int`.

**Call shape [`sqlite3changeset_fk_conflicts`](../db.lm2#L25678):**

```lm2
db\sql\sqlite3\sqlite3changeset_fk_conflicts(input_pIter input_pnOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12358) · [sqlite3.h:12369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12369) · [sqlite3.c:12691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12691) · [sqlite3.c:12692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12692)


<a id="method-capi_96d4744114fe1b7c"></a>
## `sqlite3changeset_invert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nIn` | `int` | Number of bytes in input |
| `pIn` | `const_void_ptr` | Input changeset |
| `pnOut` | `@int` | [out] Number of bytes in output changeset |
| `ppOut` | `@@` | [out] Inverse of input |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_invert ( int nIn , const void * pIn , int * pnOut , void * * ppOut )
```

* CAPI3REF: Invert A Changeset * * This function is used to "invert" a changeset object. Applying an inverted * changeset to a database reverses the effects of applying the uninverted * changeset. Specifically: * * <ul> * <li> Each DELETE change is changed to an INSERT, and * <li> Each INSERT change is changed to a DELETE, and * <li> For each UPDATE change, the old.* and new.* values are exchanged. * </ul> * * This function does not change the order in which changes appear within * the changeset. It merely reverses the sense of each individual change. * * If successful, a pointer to a buffer containing the inverted changeset * is stored in *ppOut, the size of the same buffer is stored in *pnOut, and * SQLITE_OK is returned. If an error occurs, both *pnOut and *ppOut are * zeroed and an SQLite error code returned. * * It is the responsibility of the caller to eventually call sqlite3_free() * on the *ppOut pointer to free the buffer allocation following a successful * call to this function. * * WARNING/TODO: This function currently assumes that the input is a valid * changeset. If it is not, the results are undefined.

**Native result:** `int`.

**Call shape [`sqlite3changeset_invert`](../db.lm2#L25078):**

```lm2
db\sql\sqlite3\sqlite3changeset_invert(input_nIn input_pIn input_pnOut input_ppOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12407) · [sqlite3.h:12435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12435) · [sqlite3.c:239390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239390) · [sqlite3.c:12757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12757) · [sqlite3.c:239392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239392) · [sqlite3.c:12758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12758)


<a id="method-capi_093543dbe7a05d04"></a>
## `sqlite3changeset_invert_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xInput` | `sqlite3changeset_invert_strm_xInput_callback` | — |
| `pIn` | `@` | — |
| `xOutput` | `sqlite3changeset_invert_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_invert_strm ( int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Streaming version of sqlite3changeset_invert().

**Native result:** `int`.

**Call shape [`sqlite3changeset_invert_strm`](../db.lm2#L28551):**

```lm2
db\sql\sqlite3\sqlite3changeset_invert_strm(input_xInput input_pIn input_xOutput input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:239405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239405) · [sqlite3.h:13372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13372)


<a id="method-capi_0d910832d2763d2b"></a>
## `sqlite3changeset_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Changeset iterator |
| `iVal` | `int` | Column number |
| `ppValue` | `@@sqlite3_value` | [out] New value (or NULL pointer) |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_new ( sqlite3_changeset_iter * pIter , int iVal , sqlite3_value * * ppValue )
```

* CAPI3REF: Obtain new.* Values From A Changeset Iterator * METHOD: sqlite3_changeset_iter * * The pIter argument passed to this function may either be an iterator * passed to a conflict-handler by [sqlite3changeset_apply()], or an iterator * created by [sqlite3changeset_start()]. In the latter case, the most recent * call to [sqlite3changeset_next()] must have returned SQLITE_ROW. * Furthermore, it may only be called if the type of change that the iterator * currently points to is either [SQLITE_UPDATE] or [SQLITE_INSERT]. Otherwise, * this function returns [SQLITE_MISUSE] and sets *ppValue to NULL. * * Argument iVal must be greater than or equal to 0, and less than the number * of columns in the table affected by the current change. Otherwise, * [SQLITE_RANGE] is returned and *ppValue is set to NULL. * * If successful, this function sets *ppValue to point to a protected * sqlite3_value object containing the iVal'th value from the vector of * new row values stored as part of the UPDATE or INSERT change and * returns SQLITE_OK. If the change is an UPDATE and does not include * a new value for the requested column, *ppValue is set to NULL and * SQLITE_OK returned. The name of the function comes from the fact that * this is similar to the "new.*" columns available to update or delete * triggers. * * If some other error occurs (e.g. an OOM condition), an SQLite error code * is returned and *ppValue is set to NULL.

**Native result:** `int`.

**Call shape [`sqlite3changeset_new`](../db.lm2#L25651):**

```lm2
db\sql\sqlite3\sqlite3changeset_new(input_pIter input_iVal input_ppValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12296) · [sqlite3.h:12324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12324) · [sqlite3.c:12647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12647) · [sqlite3.c:12646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12646) · [sqlite3.c:12648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12648)


<a id="method-capi_4cdd98d5f127deb5"></a>
## `sqlite3changeset_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_next ( sqlite3_changeset_iter * pIter )
```

* CAPI3REF: Advance A Changeset Iterator * METHOD: sqlite3_changeset_iter * * This function may only be used with iterators created by the function * [sqlite3changeset_start()]. If it is called on an iterator passed to * a conflict-handler callback by [sqlite3changeset_apply()], SQLITE_MISUSE * is returned and the call has no effect. * * Immediately after an iterator is created by sqlite3changeset_start(), it * does not point to any change in the changeset. Assuming the changeset * is not empty, the first call to this function advances the iterator to * point to the first change in the changeset. Each subsequent call advances * the iterator to point to the next change in the changeset (if any). If * no error occurs and the iterator points to a valid change after a call * to sqlite3changeset_next() has advanced it, SQLITE_ROW is returned. * Otherwise, if all changes in the changeset have already been visited, * SQLITE_DONE is returned. * * If an error occurs, an SQLite error code is returned. Possible error * codes include SQLITE_CORRUPT (if the changeset buffer is corrupt) or * SQLITE_NOMEM.

* Advance an iterator created by sqlite3changeset_start() to the next
* change in the changeset. This function may return SQLITE_ROW, SQLITE_DONE
* or SQLITE_CORRUPT.
*
* This function may not be called on iterators passed to a conflict handler
* callback by changeset_apply().

**Native result:** `int`.

**Call shape [`sqlite3changeset_next`](../db.lm2#L29086):**

```lm2
db\sql\sqlite3\sqlite3changeset_next(input_pIter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:239046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239046) · [sqlite3.h:12168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12168) · [sqlite3.h:12191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12191)


<a id="method-capi_2f9dc49f665bcca0"></a>
## `sqlite3changeset_old`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Changeset iterator |
| `iVal` | `int` | Column number |
| `ppValue` | `@@sqlite3_value` | [out] Old value (or NULL pointer) |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_old ( sqlite3_changeset_iter * pIter , int iVal , sqlite3_value * * ppValue )
```

* CAPI3REF: Obtain old.* Values From A Changeset Iterator * METHOD: sqlite3_changeset_iter * * The pIter argument passed to this function may either be an iterator * passed to a conflict-handler by [sqlite3changeset_apply()], or an iterator * created by [sqlite3changeset_start()]. In the latter case, the most recent * call to [sqlite3changeset_next()] must have returned SQLITE_ROW. * Furthermore, it may only be called if the type of change that the iterator * currently points to is either [SQLITE_DELETE] or [SQLITE_UPDATE]. Otherwise, * this function returns [SQLITE_MISUSE] and sets *ppValue to NULL. * * Argument iVal must be greater than or equal to 0, and less than the number * of columns in the table affected by the current change. Otherwise, * [SQLITE_RANGE] is returned and *ppValue is set to NULL. * * If successful, this function sets *ppValue to point to a protected * sqlite3_value object containing the iVal'th value from the vector of * original row values stored as part of the UPDATE or DELETE change and * returns SQLITE_OK. The name of the function comes from the fact that this * is similar to the "old.*" columns available to update or delete triggers. * * If some other error occurs (e.g. an OOM condition), an SQLite error code * is returned and *ppValue is set to NULL.

**Native result:** `int`.

**Call shape [`sqlite3changeset_old`](../db.lm2#L25662):**

```lm2
db\sql\sqlite3\sqlite3changeset_old(input_pIter input_iVal input_ppValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12265) · [sqlite3.h:12290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12290) · [sqlite3.c:12613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12613) · [sqlite3.c:12612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12612) · [sqlite3.c:12614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12614)


<a id="method-capi_f38f3cbff0d2debf"></a>
## `sqlite3changeset_op`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Iterator object |
| `pzTab` | `const_char_ptr_ptr` | [out] Pointer to table name |
| `pnCol` | `@int` | [out] Number of columns in table |
| `pOp` | `@int` | [out] SQLITE_INSERT, DELETE or UPDATE |
| `pbIndirect` | `@int` | [out] True for an 'indirect' change |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_op ( sqlite3_changeset_iter * pIter , const char * * pzTab , int * pnCol , int * pOp , int * pbIndirect )
```

* CAPI3REF: Obtain The Current Operation From A Changeset Iterator * METHOD: sqlite3_changeset_iter * * The pIter argument passed to this function may either be an iterator * passed to a conflict-handler by [sqlite3changeset_apply()], or an iterator * created by [sqlite3changeset_start()]. In the latter case, the most recent * call to [sqlite3changeset_next()] must have returned [SQLITE_ROW]. If this * is not the case, this function returns [SQLITE_MISUSE]. * * Arguments pOp, pnCol and pzTab may not be NULL. Upon return, three * outputs are set through these pointers: * * *pOp is set to one of [SQLITE_INSERT], [SQLITE_DELETE] or [SQLITE_UPDATE], * depending on the type of change that the iterator currently points to; * * *pnCol is set to the number of columns in the table affected by the change; and * * *pzTab is set to point to a nul-terminated utf-8 encoded string containing * the name of the table affected by the current change. The buffer remains * valid until either sqlite3changeset_next() is called on the iterator * or until the conflict-handler function returns. * * If pbIndirect is not NULL, then *pbIndirect is set to true (1) if the change * is an indirect change, or false (0) otherwise. See the documentation for * [sqlite3session_indirect()] for a description of direct and indirect * changes. * * If no error occurs, SQLITE_OK is returned. If an error does occur, an * SQLite error code is returned. The values of the output variables may not * be trusted in this case.

**Native result:** `int`.

**Call shape [`sqlite3changeset_op`](../db.lm2#L25622):**

```lm2
db\sql\sqlite3\sqlite3changeset_op(input_pIter input_pzTab input_pnCol input_pOp input_pbIndirect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12193) · [sqlite3.h:12225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12225) · [sqlite3.c:12547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12547) · [sqlite3.c:12550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12550) · [sqlite3.c:12551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12551) · [sqlite3.c:12549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12549) · [sqlite3.c:12548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12548)


<a id="method-capi_5af7c2d3301e164d"></a>
## `sqlite3changeset_pk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pIter` | `@sqlite3_changeset_iter` | Iterator object |
| `pabPK` | `@@uchar` | [out] Array of boolean - true for PK cols |
| `pnCol` | `@int` | [out] Number of entries in output array |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_pk ( sqlite3_changeset_iter * pIter , unsigned char * * pabPK , int * pnCol )
```

* CAPI3REF: Obtain The Primary Key Definition Of A Table * METHOD: sqlite3_changeset_iter * * For each modified table, a changeset includes the following: * * <ul> * <li> The number of columns in the table, and * <li> Which of those columns make up the tables PRIMARY KEY. * </ul> * * This function is used to find which columns comprise the PRIMARY KEY of * the table modified by the change that iterator pIter currently points to. * If successful, *pabPK is set to point to an array of nCol entries, where * nCol is the number of columns in the table. Elements of *pabPK are set to * 0x01 if the corresponding column is part of the tables primary key, or * 0x00 if it is not. * * If argument pnCol is not NULL, then *pnCol is set to the number of columns * in the table. * * If this function is called when the iterator does not point to a valid * entry, SQLITE_MISUSE is returned and the output variables zeroed. Otherwise, * SQLITE_OK is returned and the output variables populated as described * above.

**Native result:** `int`.

**Call shape [`sqlite3changeset_pk`](../db.lm2#L25695):**

```lm2
db\sql\sqlite3\sqlite3changeset_pk(input_pIter input_pabPK input_pnCol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12233) · [sqlite3.h:12259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12259) · [sqlite3.c:12581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12581) · [sqlite3.c:12582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12582) · [sqlite3.c:12583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12583)


<a id="method-capi_a616881b876f3ef7"></a>
## `sqlite3changeset_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pp` | `@@sqlite3_changeset_iter` | [out] New changeset iterator handle |
| `nChangeset` | `int` | Size of changeset blob in bytes |
| `pChangeset` | `@` | Pointer to blob containing changeset |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_start ( sqlite3_changeset_iter * * pp , int nChangeset , void * pChangeset )
```

* CAPI3REF: Create An Iterator To Traverse A Changeset * CONSTRUCTOR: sqlite3_changeset_iter * * Create an iterator used to iterate through the contents of a changeset. * If successful, *pp is set to point to the iterator handle and SQLITE_OK * is returned. Otherwise, if an error occurs, *pp is set to zero and an * SQLite error code is returned. * * The following functions can be used to advance and query a changeset * iterator created by this function: * * <ul> * <li> [sqlite3changeset_next()] * <li> [sqlite3changeset_op()] * <li> [sqlite3changeset_new()] * <li> [sqlite3changeset_old()] * </ul> * * It is the responsibility of the caller to eventually destroy the iterator * by passing it to [sqlite3changeset_finalize()]. The buffer containing the * changeset (pChangeset) must remain valid until after the iterator is * destroyed. * * Assuming the changeset blob was created by one of the * [sqlite3session_changeset()], [sqlite3changeset_concat()] or * [sqlite3changeset_invert()] functions, all changes within the changeset * that apply to a single table are grouped together. This means that when * an application iterates through a changeset using an iterator created by * this function, all changes that relate to a single table are visited * consecutively. There is no chance that the iterator will visit a change * the applies to table X, then one for table Y, and then later on visit * another change for table X. * * The behavior of sqlite3changeset_start_v2() and its streaming equivalent * may be modified by passing a combination of * [SQLITE_CHANGESETSTART_INVERT | supported flags] as the 4th parameter. * * Note that the sqlite3changeset_start_v2() API is still experimental * and therefore subject to change.

**Native result:** `int`.

**Call shape [`sqlite3changeset_start`](../db.lm2#L25232):**

```lm2
db\sql\sqlite3\sqlite3changeset_start(input_pp input_nChangeset input_pChangeset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12101) · [sqlite3.h:12142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12142) · [sqlite3.c:12465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12465) · [sqlite3.c:12466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12466) · [sqlite3.c:12464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12464)


<a id="method-capi_74ecb37d53d2478e"></a>
## `sqlite3changeset_start_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pp` | `@@sqlite3_changeset_iter` | [out] Changeset iterator handle |
| `xInput` | `sqlite3changeset_start_strm_xInput_callback` | — |
| `pIn` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_start_strm ( sqlite3_changeset_iter * * pp , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn )
```

**Native result:** `int`.

**Call shape [`sqlite3changeset_start_strm`](../db.lm2#L25262):**

```lm2
db\sql\sqlite3\sqlite3changeset_start_strm(input_pp input_xInput input_pIn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:13378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13378) · [sqlite3.c:238509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238509)


<a id="method-capi_7beb97cc4d50636a"></a>
## `sqlite3changeset_start_v2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pp` | `@@sqlite3_changeset_iter` | [out] New changeset iterator handle |
| `nChangeset` | `int` | Size of changeset blob in bytes |
| `pChangeset` | `@` | Pointer to blob containing changeset |
| `flags` | `int` | SESSION_CHANGESETSTART_* flags |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_start_v2 ( sqlite3_changeset_iter * * pp , int nChangeset , void * pChangeset , int flags )
```

**Native result:** `int`.

**Call shape [`sqlite3changeset_start_v2`](../db.lm2#L25248):**

```lm2
db\sql\sqlite3\sqlite3changeset_start_v2(input_pp input_nChangeset input_pChangeset input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12147) · [sqlite3.c:12472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12472) · [sqlite3.c:12470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12470) · [sqlite3.c:12471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12471) · [sqlite3.c:12469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12469)


<a id="method-capi_59fcfe3a3f1a6abd"></a>
## `sqlite3changeset_start_v2_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pp` | `@@sqlite3_changeset_iter` | [out] Changeset iterator handle |
| `xInput` | `sqlite3changeset_start_v2_strm_xInput_callback` | — |
| `pIn` | `@` | — |
| `flags` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3changeset_start_v2_strm ( sqlite3_changeset_iter * * pp , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int flags )
```

**Native result:** `int`.

**Call shape [`sqlite3changeset_start_v2_strm`](../db.lm2#L25278):**

```lm2
db\sql\sqlite3\sqlite3changeset_start_v2_strm(input_pp input_xInput input_pIn input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:13383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13383) · [sqlite3.c:238516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238516)


<a id="method-capi_f2a3208cfcb6b88d"></a>
## `sqlite3rebaser_configure`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_rebaser` | — |
| `nRebase` | `int` | — |
| `pRebase` | `const_void_ptr` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3rebaser_configure ( sqlite3_rebaser * , int nRebase , const void * pRebase )
```

* CAPI3REF: Configure a changeset rebaser object. * EXPERIMENTAL * * Configure the changeset rebaser object to rebase changesets according * to the conflict resolutions described by buffer pRebase (size nRebase * bytes), which must have been obtained from a previous call to * sqlite3changeset_apply_v2().

* Call this one or more times to configure a rebaser.

**Native result:** `int`.

**Call shape [`sqlite3rebaser_configure`](../db.lm2#L27177):**

```lm2
db\sql\sqlite3\sqlite3rebaser_configure(input_arg1 input_nRebase input_pRebase)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242300) · [sqlite3.h:13181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13181) · [sqlite3.h:13190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13190)


<a id="method-capi_b0291872bd99dc07"></a>
## `sqlite3rebaser_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ppNew` | `@@sqlite3_rebaser` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3rebaser_create ( sqlite3_rebaser * * ppNew )
```

* CAPI3REF: Create a changeset rebaser object. * EXPERIMENTAL * * Allocate a new changeset rebaser object. If successful, set (*ppNew) to * point to the new object and return SQLITE_OK. Otherwise, if an error * occurs, return an SQLite error code (e.g. SQLITE_NOMEM) and set (*ppNew) * to NULL.

* Create a new rebaser object.

**Native result:** `int`.

**Call shape [`sqlite3rebaser_create`](../db.lm2#L28771):**

```lm2
db\sql\sqlite3\sqlite3rebaser_create(input_ppNew)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242283) · [sqlite3.h:13170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13170) · [sqlite3.h:13179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13179)


<a id="method-capi_a2f6946f1d136e90"></a>
## `sqlite3rebaser_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@sqlite3_rebaser` | — |

```c
SQLITE_API void sqlite3rebaser_delete ( sqlite3_rebaser * p )
```

* CAPI3REF: Delete a changeset rebaser object. * EXPERIMENTAL * * Delete the changeset rebaser object and all associated resources. There * should be one call to this function for each successful invocation * of sqlite3rebaser_create().

* Destroy a rebaser object

**Native result:** `void`.

**Call shape [`sqlite3rebaser_delete`](../db.lm2#L29234):**

```lm2
db\sql\sqlite3\sqlite3rebaser_delete(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242357) · [sqlite3.h:13215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13215) · [sqlite3.h:13223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13223)


<a id="method-capi_deb542c4af9d8b92"></a>
## `sqlite3rebaser_rebase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_rebaser` | — |
| `nIn` | `int` | — |
| `pIn` | `const_void_ptr` | — |
| `pnOut` | `@int` | — |
| `ppOut` | `@@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3rebaser_rebase ( sqlite3_rebaser * , int nIn , const void * pIn , int * pnOut , void * * ppOut )
```

* CAPI3REF: Rebase a changeset * EXPERIMENTAL * * Argument pIn must point to a buffer containing a changeset nIn bytes * in size. This function allocates and populates a buffer with a copy * of the changeset rebased according to the configuration of the * rebaser object passed as the first argument. If successful, (*ppOut) * is set to point to the new buffer containing the rebased changeset and * (*pnOut) to its size in bytes and SQLITE_OK returned. It is the * responsibility of the caller to eventually free the new buffer using * sqlite3_free(). Otherwise, if an error occurs, (*ppOut) and (*pnOut) * are set to zero and an SQLite error code returned.

* Rebase a changeset according to current rebaser configuration

**Native result:** `int`.

**Call shape [`sqlite3rebaser_rebase`](../db.lm2#L27199):**

```lm2
db\sql\sqlite3\sqlite3rebaser_rebase(input_arg1 input_nIn input_pIn input_pnOut input_ppOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242317) · [sqlite3.h:13195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13195) · [sqlite3.h:13209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13209)


<a id="method-capi_beeccb619a412569"></a>
## `sqlite3rebaser_rebase_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pRebaser` | `@sqlite3_rebaser` | — |
| `xInput` | `sqlite3rebaser_rebase_strm_xInput_callback` | — |
| `pIn` | `@` | — |
| `xOutput` | `sqlite3rebaser_rebase_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3rebaser_rebase_strm ( sqlite3_rebaser * pRebaser , int ( * xInput ) ( void * pIn , void * pData , int * pnData ) , void * pIn , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Rebase a changeset according to current rebaser configuration

**Native result:** `int`.

**Call shape [`sqlite3rebaser_rebase_strm`](../db.lm2#L27218):**

```lm2
db\sql\sqlite3\sqlite3rebaser_rebase_strm(input_pRebaser input_xInput input_pIn input_xOutput input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242336) · [sqlite3.h:13407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13407)


<a id="method-capi_4626439567666dd2"></a>
## `sqlite3session_attach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | Session object |
| `zTab` | `const_char_ptr` | Table name |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_attach ( sqlite3_session * pSession , const char * zTab )
```

* CAPI3REF: Attach A Table To A Session Object * METHOD: sqlite3_session * * If argument zTab is not NULL, then it is the name of a table to attach * to the session object passed as the first argument. All subsequent changes * made to the table while the session object is enabled will be recorded. See * documentation for [sqlite3session_changeset()] for further details. * * Or, if argument zTab is NULL, then changes are recorded for all tables * in the database. If additional tables are added to the database (by * executing "CREATE TABLE" statements) after this call is made, changes for * the new tables are also recorded. * * Changes can only be recorded for tables that have a PRIMARY KEY explicitly * defined as part of their CREATE TABLE statement. It does not matter if the * PRIMARY KEY is an "INTEGER PRIMARY KEY" (rowid alias) or not. The PRIMARY * KEY may consist of a single column, or may be a composite key. * * It is not an error if the named table does not exist in the database. Nor * is it an error if the named table does not have a PRIMARY KEY. However, * no changes will be recorded in either of these scenarios. * * Changes are not recorded for individual rows that have NULL values stored * in one or more of their PRIMARY KEY columns. * * SQLITE_OK is returned if the call completes without error. Or, if an error * occurs, an SQLite error code (e.g. SQLITE_NOMEM) is returned. * * <h3>Special sqlite_stat1 Handling</h3> * * As of SQLite version 3.22.0, the "sqlite_stat1" table is an exception to * some of the rules above. In SQLite, the schema of sqlite_stat1 is: * * CREATE TABLE sqlite_stat1(tbl,idx,stat) * * * Even though sqlite_stat1 does not have a PRIMARY KEY, changes are * recorded for it as if the PRIMARY KEY is (tbl,idx). Additionally, changes * are recorded for rows for which (idx IS NULL) is true. However, for such * rows a zero-length blob (SQL value X'') is stored in the changeset or * patchset instead of a NULL value. This allows such changesets to be * manipulated by legacy implementations of sqlite3changeset_invert(), * concat() and similar. * * The sqlite3changeset_apply() function automatically converts the * zero-length blob back to a NULL value when updating the sqlite_stat1 * table. However, if the application calls sqlite3changeset_new(), * sqlite3changeset_old() or sqlite3changeset_conflict on a changeset * iterator directly (including on a changeset iterator passed to a * conflict-handler callback) then the X'' value is returned. The application * must translate X'' to NULL itself if required. * * Legacy (older than 3.22.0) versions of the sessions module cannot capture * changes made to the sqlite_stat1 table. Legacy versions of the * sqlite3changeset_apply() function silently ignore any modifications to the * sqlite_stat1 table that are part of a changeset or patchset.

**Native result:** `int`.

**Call shape [`sqlite3session_attach`](../db.lm2#L27287):**

```lm2
db\sql\sqlite3\sqlite3session_attach(input_pSession input_zTab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11765) · [sqlite3.h:11823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11823) · [sqlite3.c:12145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12145) · [sqlite3.c:12146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12146)


<a id="method-capi_089aeb07975260ce"></a>
## `sqlite3session_changeset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | Session object |
| `pnChangeset` | `@int` | [out] Size of buffer at *ppChangeset |
| `ppChangeset` | `@@` | [out] Buffer containing changeset |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_changeset ( sqlite3_session * pSession , int * pnChangeset , void * * ppChangeset )
```

* CAPI3REF: Generate A Changeset From A Session Object * METHOD: sqlite3_session * * Obtain a changeset containing changes to the tables attached to the * session object passed as the first argument. If successful, * set *ppChangeset to point to a buffer containing the changeset * and *pnChangeset to the size of the changeset in bytes before returning * SQLITE_OK. If an error occurs, set both *ppChangeset and *pnChangeset to * zero and return an SQLite error code. * * A changeset consists of zero or more INSERT, UPDATE and/or DELETE changes, * each representing a change to a single row of an attached table. An INSERT * change contains the values of each field of a new database row. A DELETE * contains the original values of each field of a deleted database row. An * UPDATE change contains the original values of each field of an updated * database row along with the updated values for each updated non-primary-key * column. It is not possible for an UPDATE change to represent a change that * modifies the values of primary key columns. If such a change is made, it * is represented in a changeset as a DELETE followed by an INSERT. * * Changes are not recorded for rows that have NULL values stored in one or * more of their PRIMARY KEY columns. If such a row is inserted or deleted, * no corresponding change is present in the changesets returned by this * function. If an existing row with one or more NULL values stored in * PRIMARY KEY columns is updated so that all PRIMARY KEY columns are non-NULL, * only an INSERT is appears in the changeset. Similarly, if an existing row * with non-NULL PRIMARY KEY values is updated so that one or more of its * PRIMARY KEY columns are set to NULL, the resulting changeset contains a * DELETE change only. * * The contents of a changeset may be traversed using an iterator created * using the [sqlite3changeset_start()] API. A changeset may be applied to * a database with a compatible schema using the [sqlite3changeset_apply()] * API. * * Within a changeset generated by this function, all changes related to a * single table are grouped together. In other words, when iterating through * a changeset or when applying a changeset to a database, all changes related * to a single table are processed before moving on to the next table. Tables * are sorted in the same order in which they were attached (or auto-attached) * to the sqlite3_session object. The order in which the changes related to * a single table are stored is undefined. * * Following a successful call to this function, it is the responsibility of * the caller to eventually free the buffer that *ppChangeset points to using * [sqlite3_free()]. * * <h3>Changeset Generation</h3> * * Once a table has been attached to a session object, the session object * records the primary key values of all new rows inserted into the table. * It also records the original primary key and other column values of any * deleted or updated rows. For each unique primary key value, data is only * recorded once - the first time a row with said primary key is inserted, * updated or deleted in the lifetime of the session. * * There is one exception to the previous paragraph: when a row is inserted, * updated or deleted, if one or more of its primary key columns contain a * NULL value, no record of the change is made. * * The session object therefore accumulates two types of records - those * that consist of primary key values only (created when the user inserts * a new record) and those that consist of the primary key values and the * original values of other table columns (created when the users deletes * or updates a record). * * When this function is called, the requested changeset is created using * both the accumulated records and the current contents of the database * file. Specifically: * * <ul> * <li> For each record generated by an insert, the database is queried * for a row with a matching primary key. If one is found, an INSERT * change is added to the changeset. If no such row is found, no change * is added to the changeset. * * <li> For each record generated by an update or delete, the database is * queried for a row with a matching primary key. If such a row is * found and one or more of the non-primary key fields have been * modified from their original values, an UPDATE change is added to * the changeset. Or, if no such row is found in the table, a DELETE * change is added to the changeset. If there is a row with a matching * primary key in the database, but all fields contain their original * values, no change is added to the changeset. * </ul> * * This means, amongst other things, that if a row is inserted and then later * deleted while a session object is active, neither the insert nor the delete * will be present in the changeset. Or if a row is deleted and then later a * row with the same primary key values inserted while a session object is * active, the resulting changeset will contain an UPDATE change instead of * a DELETE and an INSERT. * * When a session object is disabled (see the [sqlite3session_enable()] API), * it does not accumulate records when rows are inserted, updated or deleted. * This may appear to have some counter-intuitive effects if a single row * is written to more than once during a session. For example, if a row * is inserted while a session object is enabled, then later deleted while * the same session object is disabled, no INSERT record will appear in the * changeset, even though the delete took place while the session was disabled. * Or, if one field of a row is updated while a session is enabled, and * then another field of the same row is updated while the session is disabled, * the resulting changeset will contain an UPDATE change that updates both * fields.

**Native result:** `int`.

**Call shape [`sqlite3session_changeset`](../db.lm2#L27372):**

```lm2
db\sql\sqlite3\sqlite3session_changeset(input_pSession input_pnChangeset input_ppChangeset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11847) · [sqlite3.h:11953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11953) · [sqlite3.c:12275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12275) · [sqlite3.c:12276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12276) · [sqlite3.c:12277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12277)


<a id="method-capi_a1d51bebcc7916a6"></a>
## `sqlite3session_changeset_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3session_changeset_size ( sqlite3_session * pSession )
```

* CAPI3REF: Return An Upper-limit For The Size Of The Changeset * METHOD: sqlite3_session * * By default, this function always returns 0. For it to return * a useful result, the sqlite3_session object must have been configured * to enable this API using sqlite3session_object_config() with the * SQLITE_SESSION_OBJCONFIG_SIZE verb. * * When enabled, this function returns an upper limit, in bytes, for the size * of the changeset that might be produced if sqlite3session_changeset() were * called. The final changeset size might be equal to or smaller than the * size in bytes returned by this function.

* Return the maximum size of sqlite3session_changeset() output.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3session_changeset_size`](../db.lm2#L29260):**

```lm2
db\sql\sqlite3\sqlite3session_changeset_size(input_pSession)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:238440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238440) · [sqlite3.h:11959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11959) · [sqlite3.h:11973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11973)


<a id="method-capi_8a43cb2b277f5b6a"></a>
## `sqlite3session_changeset_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `xOutput` | `sqlite3session_changeset_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_changeset_strm ( sqlite3_session * pSession , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Streaming version of sqlite3session_changeset().

**Native result:** `int`.

**Call shape [`sqlite3session_changeset_strm`](../db.lm2#L27404):**

```lm2
db\sql\sqlite3\sqlite3session_changeset_strm(input_pSession input_xOutput input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:238309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238309) · [sqlite3.h:13389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13389)


<a id="method-capi_ec6ed651229c9f77"></a>
## `sqlite3session_config`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `op` | `int` | — |
| `pArg` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_config ( int op , void * pArg )
```

* CAPI3REF: Configure global parameters * * The sqlite3session_config() interface is used to make global configuration * changes to the sessions module in order to tune it to the specific needs * of the application. * * The sqlite3session_config() interface is not threadsafe. If it is invoked * while any other thread is inside any other sessions method then the * results are undefined. Furthermore, if it is invoked after any sessions * related objects have been created, the results are also undefined. * * The first argument to the sqlite3session_config() function must be one * of the SQLITE_SESSION_CONFIG_XXX constants defined below. The * interpretation of the (void*) value passed as the second parameter and * the effect of calling this function depends on the value of the first * parameter. * * <dl> * <dt>SQLITE_SESSION_CONFIG_STRMSIZE<dd> * By default, the sessions module streaming interfaces attempt to input * and output data in approximately 1 KiB chunks. This operand may be used * to set and query the value of this configuration setting. The pointer * passed as the second argument must point to a value of type (int). * If this value is greater than 0, it is used as the new streaming data * chunk size for both input and output. Before returning, the (int) value * pointed to by pArg is set to the final value of the streaming interface * chunk size. * </dl> * * This function returns SQLITE_OK if successful, or an SQLite error code * otherwise.

* Global configuration

**Native result:** `int`.

**Call shape [`sqlite3session_config`](../db.lm2#L25108):**

```lm2
db\sql\sqlite3\sqlite3session_config(input_op input_pArg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:242368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242368) · [sqlite3.h:13415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13415) · [sqlite3.h:13448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13448)


<a id="method-capi_7962fd7e9d2a92a1"></a>
## `sqlite3session_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | Database handle |
| `zDb` | `const_char_ptr` | Name of db (e.g. "main") |
| `ppSession` | `@@sqlite3_session` | [out] New session object |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_create ( sqlite3 * db , const char * zDb , sqlite3_session * * ppSession )
```

* CAPI3REF: Create A New Session Object * CONSTRUCTOR: sqlite3_session * * Create a new session object attached to database handle db. If successful, * a pointer to the new object is written to *ppSession and SQLITE_OK is * returned. If an error occurs, *ppSession is set to NULL and an SQLite * error code (e.g. SQLITE_NOMEM) is returned. * * It is possible to create multiple session objects attached to a single * database handle. * * Session objects created using this function should be deleted using the * [sqlite3session_delete()] function before the database handle that they * are attached to is itself closed. If the database handle is closed before * the session object is deleted, then the results of calling any session * module function, including [sqlite3session_delete()] on the session object * are undefined. * * Because the session module uses the [sqlite3_preupdate_hook()] API, it * is not possible for an application to register a pre-update hook on a * database handle that has one or more session objects attached. Nor is * it possible to create a session object attached to a database handle for * which a pre-update hook is already defined. The results of attempting * either of these things are undefined. * * The session object will be used to create changesets for tables in * database zDb, where zDb is either "main", or "temp", or the name of an * attached database. It is not an error if database zDb is not attached * to the database when the session object is created.

**Native result:** `int`.

**Call shape [`sqlite3session_create`](../db.lm2#L26231):**

```lm2
db\sql\sqlite3\sqlite3session_create(input_db input_zDb input_ppSession)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11617) · [sqlite3.h:11648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11648) · [sqlite3.c:11970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11970) · [sqlite3.c:11972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11972) · [sqlite3.c:11971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11971)


<a id="method-capi_d2ffd7ed60140f23"></a>
## `sqlite3session_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |

```c
SQLITE_API void sqlite3session_delete ( sqlite3_session * pSession )
```

* CAPI3REF: Delete A Session Object * DESTRUCTOR: sqlite3_session * * Delete a session object previously allocated using * [sqlite3session_create()]. Once a session object has been deleted, the * results of attempting to use pSession with any other session module * function are undefined. * * Session objects must be deleted before the database handle to which they * are attached is closed. Refer to the documentation for * [sqlite3session_create()] for details.

* Delete a session object previously allocated using sqlite3session_create().

**Native result:** `void`.

**Call shape [`sqlite3session_delete`](../db.lm2#L29279):**

```lm2
db\sql\sqlite3\sqlite3session_delete(input_pSession)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:237476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L237476) · [sqlite3.h:11654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11654) · [sqlite3.h:11667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11667)


<a id="method-capi_8bca689cbb705c6e"></a>
## `sqlite3session_diff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `zFromDb` | `const_char_ptr` | — |
| `zTbl` | `const_char_ptr` | — |
| `pzErrMsg` | `@@char` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_diff ( sqlite3_session * pSession , const char * zFromDb , const char * zTbl , char * * pzErrMsg )
```

* CAPI3REF: Load The Difference Between Tables Into A Session * METHOD: sqlite3_session * * If it is not already attached to the session object passed as the first * argument, this function attaches table zTbl in the same manner as the * [sqlite3session_attach()] function. If zTbl does not exist, or if it * does not have a primary key, this function is a no-op (but does not return * an error). * * Argument zFromDb must be the name of a database ("main", "temp" etc.) * attached to the same database handle as the session object that contains * a table compatible with the table attached to the session by this function. * A table is considered compatible if it: * * <ul> * <li> Has the same name, * <li> Has the same set of columns declared in the same order, and * <li> Has the same PRIMARY KEY definition. * </ul> * * If the tables are not compatible, SQLITE_SCHEMA is returned. If the tables * are compatible but do not have any PRIMARY KEY columns, it is not an error * but no changes are added to the session object. As with other session * APIs, tables without PRIMARY KEYs are simply ignored. * * This function adds a set of changes to the session object that could be * used to update the table in database zFrom (call this the "from-table") * so that its content is the same as the table attached to the session * object (call this the "to-table"). Specifically: * * <ul> * <li> For each row (primary key) that exists in the to-table but not in * the from-table, an INSERT record is added to the session object. * * <li> For each row (primary key) that exists in the to-table but not in * the from-table, a DELETE record is added to the session object. * * <li> For each row (primary key) that exists in both tables, but features * different non-PK values in each, an UPDATE record is added to the * session. * </ul> * * To clarify, if this function is called and then a changeset constructed * using [sqlite3session_changeset()], then after applying that changeset to * database zFrom the contents of the two compatible tables would be * identical. * * Unless the call to this function is a no-op as described above, it is an * error if database zFrom does not exist or does not contain the required * compatible table. * * If the operation is successful, SQLITE_OK is returned. Otherwise, an SQLite * error code. In this case, if argument pzErrMsg is not NULL, *pzErrMsg * may be set to point to a buffer containing an English language error * message. It is the responsibility of the caller to free this buffer using * sqlite3_free().

**Native result:** `int`.

**Call shape [`sqlite3session_diff`](../db.lm2#L27307):**

```lm2
db\sql\sqlite3\sqlite3session_diff(input_pSession input_zFromDb input_zTbl input_pzErrMsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11975) · [sqlite3.h:12033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12033)


<a id="method-capi_8144953da61c8de2"></a>
## `sqlite3session_enable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `bEnable` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_enable ( sqlite3_session * pSession , int bEnable )
```

* CAPI3REF: Enable Or Disable A Session Object * METHOD: sqlite3_session * * Enable or disable the recording of changes by a session object. When * enabled, a session object records changes made to the database. When * disabled - it does not. A newly created session object is enabled. * Refer to the documentation for [sqlite3session_changeset()] for further * details regarding how enabling and disabling a session object affects * the eventual changesets. * * Passing zero to this function disables the session. Passing a value * greater than zero enables it. Passing a value less than zero is a * no-op, and may be used to query the current state of the session. * * The return value indicates the final state of the session object: 0 if * the session is disabled, or 1 if it is enabled.

* Enable or disable the session object passed as the first argument.

**Native result:** `int`.

**Call shape [`sqlite3session_enable`](../db.lm2#L27322):**

```lm2
db\sql\sqlite3\sqlite3session_enable(input_pSession input_bEnable)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:238349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238349) · [sqlite3.h:11715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11715) · [sqlite3.h:11733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11733)


<a id="method-capi_d54dc8c78a1edcd3"></a>
## `sqlite3session_indirect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `bIndirect` | `int` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_indirect ( sqlite3_session * pSession , int bIndirect )
```

* CAPI3REF: Set Or Clear the Indirect Change Flag * METHOD: sqlite3_session * * Each change recorded by a session object is marked as either direct or * indirect. A change is marked as indirect if either: * * <ul> * <li> The session object "indirect" flag is set when the change is * made, or * <li> The change is made by an SQL trigger or foreign key action * instead of directly as a result of a users SQL statement. * </ul> * * If a single row is affected by more than one operation within a session, * then the change is considered indirect if all operations meet the criteria * for an indirect change above, or direct otherwise. * * This function is used to set, clear or query the session object indirect * flag. If the second argument passed to this function is zero, then the * indirect flag is cleared. If it is greater than zero, the indirect flag * is set. Passing a value less than zero does not modify the current value * of the indirect flag, and may be used to query the current state of the * indirect flag for the specified session object. * * The return value indicates the final state of the indirect flag: 0 if * it is clear, or 1 if it is set.

* Enable or disable the session object passed as the first argument.

**Native result:** `int`.

**Call shape [`sqlite3session_indirect`](../db.lm2#L27337):**

```lm2
db\sql\sqlite3\sqlite3session_indirect(input_pSession input_bIndirect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:238363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238363) · [sqlite3.h:11735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11735) · [sqlite3.h:11763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11763)


<a id="method-capi_cbcc6ec156c6ab6c"></a>
## `sqlite3session_isempty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_isempty ( sqlite3_session * pSession )
```

* CAPI3REF: Test if a changeset has recorded any changes. * * Return non-zero if no changes to attached tables have been recorded by * the session object passed as the first argument. Otherwise, if one or * more changes have been recorded, return zero. * * Even if this function returns zero, it is possible that calling * [sqlite3session_changeset()] on the session handle may still return a * changeset that contains no changes. This can happen when a row in * an attached table is modified and then later on the original values * are restored. However, if this function returns non-zero, then it is * guaranteed that a call to sqlite3session_changeset() will return a * changeset containing zero changes.

* Return true if there have been no changes to monitored tables recorded
* by the session object passed as the only argument.

**Native result:** `int`.

**Call shape [`sqlite3session_isempty`](../db.lm2#L29247):**

```lm2
db\sql\sqlite3\sqlite3session_isempty(input_pSession)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:238377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238377) · [sqlite3.h:12076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12076) · [sqlite3.h:12091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12091)


<a id="method-capi_bc6c53a119a941c5"></a>
## `sqlite3session_memory_used`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |

**LMX result type:** `sqlite3_int64`.

```c
SQLITE_API sqlite3_int64 sqlite3session_memory_used ( sqlite3_session * pSession )
```

* CAPI3REF: Query for the amount of heap memory used by a session object. * * This API returns the total amount of heap memory in bytes currently * used by the session object passed as the only argument.

* Return the amount of heap memory in use.

**Native result:** `sqlite3_int64`.

**Call shape [`sqlite3session_memory_used`](../db.lm2#L29267):**

```lm2
db\sql\sqlite3\sqlite3session_memory_used(input_pSession)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:238394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238394) · [sqlite3.h:12093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12093) · [sqlite3.h:12099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12099)


<a id="method-capi_566fc9d9dd64a5f0"></a>
## `sqlite3session_object_config`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@sqlite3_session` | — |
| `op` | `int` | — |
| `pArg` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_object_config ( sqlite3_session * , int op , void * pArg )
```

* CAPI3REF: Configure a Session Object * METHOD: sqlite3_session * * This method is used to configure a session object after it has been * created. At present the only valid values for the second parameter are * [SQLITE_SESSION_OBJCONFIG_SIZE] and [SQLITE_SESSION_OBJCONFIG_ROWID]. *

* Configure the session object passed as the first argument.

**Native result:** `int`.

**Call shape [`sqlite3session_object_config`](../db.lm2#L27354):**

```lm2
db\sql\sqlite3\sqlite3session_object_config(input_arg1 input_op input_pArg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:238401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238401) · [sqlite3.h:11669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11669) · [sqlite3.h:11678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11678)


<a id="method-capi_ebcad9c7f9975360"></a>
## `sqlite3session_patchset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | Session object |
| `pnPatchset` | `@int` | [out] Size of buffer at *ppPatchset |
| `ppPatchset` | `@@` | [out] Buffer containing patchset |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_patchset ( sqlite3_session * pSession , int * pnPatchset , void * * ppPatchset )
```

* CAPI3REF: Generate A Patchset From A Session Object * METHOD: sqlite3_session * * The differences between a patchset and a changeset are that: * * <ul> * <li> DELETE records consist of the primary key fields only. The * original values of other fields are omitted. * <li> The original values of any modified fields are omitted from * UPDATE records. * </ul> * * A patchset blob may be used with up to date versions of all * sqlite3changeset_xxx API functions except for sqlite3changeset_invert(), * which returns SQLITE_CORRUPT if it is passed a patchset. Similarly, * attempting to use a patchset blob with old versions of the * sqlite3changeset_xxx APIs also provokes an SQLITE_CORRUPT error. * * Because the non-primary key "old.*" fields are omitted, no * SQLITE_CHANGESET_DATA conflicts can be detected or reported if a patchset * is passed to the sqlite3changeset_apply() API. Other conflict types work * in the same way as for changesets. * * Changes within a patchset are ordered in the same way as for changesets * generated by the sqlite3session_changeset() function (i.e. all changes for * a single table are grouped together, tables appear in the order in which * they were attached to the session object).

**Native result:** `int`.

**Call shape [`sqlite3session_patchset`](../db.lm2#L27389):**

```lm2
db\sql\sqlite3\sqlite3session_patchset(input_pSession input_pnPatchset input_ppPatchset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:12041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12041) · [sqlite3.h:12070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12070) · [sqlite3.c:12392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12392) · [sqlite3.c:12393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12393) · [sqlite3.c:12394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12394)


<a id="method-capi_faa40046c9489353"></a>
## `sqlite3session_patchset_strm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | — |
| `xOutput` | `sqlite3session_patchset_strm_xOutput_callback` | — |
| `pOut` | `@` | — |

**LMX result type:** `int`.

```c
SQLITE_API int sqlite3session_patchset_strm ( sqlite3_session * pSession , int ( * xOutput ) ( void * pOut , const void * pData , int nData ) , void * pOut )
```

* Streaming version of sqlite3session_patchset().

**Native result:** `int`.

**Call shape [`sqlite3session_patchset_strm`](../db.lm2#L27419):**

```lm2
db\sql\sqlite3\sqlite3session_patchset_strm(input_pSession input_xOutput input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.c:238321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238321) · [sqlite3.h:13394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13394)


<a id="method-capi_93208dd99399029e"></a>
## `sqlite3session_table_filter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSession` | `@sqlite3_session` | Session object |
| `xFilter` | `sqlite3session_table_filter_xFilter_callback` | — |
| `pCtx` | `@` | First argument passed to xFilter |

```c
SQLITE_API void sqlite3session_table_filter ( sqlite3_session * pSession , int ( * xFilter ) ( void * pCtx , const char * zTab ) , void * pCtx )
```

* CAPI3REF: Set a table filter on a Session Object. * METHOD: sqlite3_session * * The second argument (xFilter) is the "filter callback". For changes to rows * in tables that are not attached to the Session object, the filter is called * to determine whether changes to the table's rows should be tracked or not. * If xFilter returns 0, changes are not tracked. Note that once a table is * attached, xFilter will not be called again.

**Native result:** `void`.

**Call shape [`sqlite3session_table_filter`](../db.lm2#L27436):**

```lm2
db\sql\sqlite3\sqlite3session_table_filter(input_pSession input_xFilter input_pCtx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sqlite3.h:11828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11828) · [sqlite3.h:11838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11838) · [sqlite3.c:12165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12165) · [sqlite3.c:12160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12160)
