# Results, rows and columns

Results, rows and columns — the Apache APR-util, libpq and SQLite libraries.

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SQLite | [Help](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L24690) | Embedded SQL databases, statements, transactions and extension APIs. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L21313) | Additional APR services: encoding, containers, XML and data access. |
| libpq | [Help](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L21951) | PostgreSQL connections, SQL queries and result access. |

<a id="purpose-results"></a>
## Results, rows and columns

A result exposes rows and columns, their types, lengths and NULL flags. Read values while their owning result or statement is alive; text and binary representations are explicit choices.

### Columns of the current row

| Arguments | Meaning and use |
| --- | --- |
| `driver`, `pool` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | For sqlite3_column_*, arg1/pStmt is the statement positioned on a row, and arg2/iCol is a 0-based column index. APR first obtains row by rownum, then reads col. |

- [`db\sql\dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L21472)

  apr_dbd_get_entry: get an entry from a row

  **Result:** value from the row, or NULL if col is out of bounds.

  **Call shape [`apr_dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L21472):**

  ```lm2
  db\sql\apr_util\dbd_get_entry(input_driver input_row input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-342)

  Source: [apr_dbd.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L323) · [apr_dbd.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5a02ce0175e4c020).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L21660)

  apr_dbd_get_row: get a row from a result set

  **Result:** 0 for success, -1 for rownum out of range or data finished

  **Call shape [`apr_dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L21660):**

  ```lm2
  db\sql\apr_util\dbd_get_row(input_driver input_pool input_res input_row input_rownum)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-334)

  Source: [apr_dbd.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L309) · [apr_dbd.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4f118a40cefee3cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\column_blob`](../../docs/core_catalog/bindings/db.lm2#L27898)

  * CAPI3REF: Result Values From A Query * KEYWORDS: {column access functions} * METHOD: sqlite3_stmt * * Summary: * <table border=0 cellpadding=0 cellspacing=0> * <tr><td> sqlite3_column_blob <td>→<td>BLOB result * <tr><td> sqlite3_column_double <td>→<td>REAL result * <tr><td> sqlite3_column_int <td>→<td>32-bit INTEGER result * <tr><td> sqlite3_column_int64 <td>→<td>64-bit INTEGER result * <tr><td> sqlite3_column_text <td>→<td>UTF-8 TEXT result * <tr><td> sqlite3_column_text16 <td>→<td>UTF-16 TEXT result * <tr><td> sqlite3_column_value <td>→<td>The result as an * [sqlite3_value|unprotected sqlite3_value] object. * <tr><td> <td> <td> * <tr><td> sqlite3_column_bytes <td>→<td>Size of a BLOB * or a UTF-8 TEXT result in bytes * <tr><td> sqlite3_column_bytes16 * <td>→ <td>Size of UTF-16 * TEXT in bytes * <tr><td> sqlite3_column_type <td>→<td>Default * datatype of the result * </table> * * Details: * * ^These routines return information about a single column of the current * result row of a query. ^In every case the first argument is a pointer * to the [prepared statement] that is being evaluated (the [sqlite3_stmt*] * that was returned from [sqlite3_prepare_v2()] or one of its variants) * and the second argument is the index of the column for which information * should be returned. ^The leftmost column of the result set has the index 0. * ^The number of columns in the result can be determined using * [sqlite3_column_count()]. * * If the SQL statement does not currently point to a valid row, or if the * column index is out of range, the result is undefined. * These routines may only be called when the most recent call to * [sqlite3_step()] has returned [SQLITE_ROW] and neither * [sqlite3_reset()] nor [sqlite3_finalize()] have been called subsequently. * If any of these routines are called after [sqlite3_reset()] or * [sqlite3_finalize()] or after [sqlite3_step()] has returned * something other than [SQLITE_ROW], the results are undefined. * If [sqlite3_step()] or [sqlite3_reset()] or [sqlite3_finalize()] * are called from a different thread while any of these routines * are pending, then the results are undefined. * * The first six interfaces (_blob, _double, _int, _int64, _text, and _text16) * each return the value of a result column in a specific data format. If * the result column is not initially in the requested format (for example, * if the query returns an integer but the sqlite3_column_text() interface * is used to extract the value) then an automatic type conversion is performed. * * ^The sqlite3_column_type() routine returns the * [SQLITE_INTEGER | datatype code] for the initial data type * of the result column. ^The returned value is one of [SQLITE_INTEGER], * [SQLITE_FLOAT], [SQLITE_TEXT], [SQLITE_BLOB], or [SQLITE_NULL]. * The return value of sqlite3_column_type() can be used to decide which * of the first six interface should be used to extract the column value. * The value returned by sqlite3_column_type() is only meaningful if no * automatic type conversions have occurred for the value in question. * After a type conversion, the result of calling sqlite3_column_type() * is undefined, though harmless. Future * versions of SQLite may change the behavior of sqlite3_column_type() * following a type conversion. * * If the result is a BLOB or a TEXT string, then the sqlite3_column_bytes() * or sqlite3_column_bytes16() interfaces can be used to determine the size * of that BLOB or string. * * ^If the result is a BLOB or UTF-8 string then the sqlite3_column_bytes() * routine returns the number of bytes in that BLOB or string. * ^If the result is a UTF-16 string, then sqlite3_column_bytes() converts * the string to UTF-8 and then returns the number of bytes. * ^If the result is a numeric value then sqlite3_column_bytes() uses * [sqlite3_snprintf()] to convert that value to a UTF-8 string and returns * the number of bytes in that string. * ^If the result is NULL, then sqlite3_column_bytes() returns zero. * * ^If the result is a BLOB or UTF-16 string then the sqlite3_column_bytes16() * routine returns the number of bytes in that BLOB or string. * ^If the result is a UTF-8 string, then sqlite3_column_bytes16() converts * the string to UTF-16 and then returns the number of bytes. * ^If the result is a numeric value then sqlite3_column_bytes16() uses * [sqlite3_snprintf()] to convert that value to a UTF-16 string and returns * the number of bytes in that string. * ^If the result is NULL, then sqlite3_column_bytes16() returns zero. * * ^The values returned by [sqlite3_column_bytes()] and * [sqlite3_column_bytes16()] do not include the zero terminators at the end * of the string. ^For clarity: the values returned by * [sqlite3_column_bytes()] and [sqlite3_column_bytes16()] are the number of * bytes in the string, not the number of characters. * * ^Strings returned by sqlite3_column_text() and sqlite3_column_text16(), * even empty strings, are always zero-terminated. ^The return * value from sqlite3_column_blob() for a zero-length BLOB is a NULL pointer. * * ^Strings returned by sqlite3_column_text16() always have the endianness * which is native to the platform, regardless of the text encoding set * for the database. * * Warning: ^The object returned by [sqlite3_column_value()] is an * [unprotected sqlite3_value] object. In a multithreaded environment, * an unprotected sqlite3_value object may only be used safely with * [sqlite3_bind_value()] and [sqlite3_result_value()]. * If the [unprotected sqlite3_value] object returned by * [sqlite3_column_value()] is used in any other way, including calls * to routines like [sqlite3_value_int()], [sqlite3_value_text()], * or [sqlite3_value_bytes()], the behavior is not threadsafe. * Hence, the sqlite3_column_value() interface * is normally only useful within the implementation of * [application-defined SQL functions] or [virtual tables], not within * top-level application code. * * These routines may attempt to convert the datatype of the result. * ^For example, if the internal representation is FLOAT and a text result * is requested, [sqlite3_snprintf()] is used internally to perform the * conversion automatically. ^(The following table details the conversions * that are applied: * * * <table border="1"> * <tr><th> Internal Type <th> Requested Type <th> Conversion * * <tr><td> NULL <td> INTEGER <td> Result is 0 * <tr><td> NULL <td> FLOAT <td> Result is 0.0 * <tr><td> NULL <td> TEXT <td> Result is a NULL pointer * <tr><td> NULL <td> BLOB <td> Result is a NULL pointer * <tr><td> INTEGER <td> FLOAT <td> Convert from integer to float * <tr><td> INTEGER <td> TEXT <td> ASCII rendering of the integer * <tr><td> INTEGER <td> BLOB <td> Same as INTEGER->TEXT * <tr><td> FLOAT <td> INTEGER <td> [CAST] to INTEGER * <tr><td> FLOAT <td> TEXT <td> ASCII rendering of the float * <tr><td> FLOAT <td> BLOB <td> [CAST] to BLOB * <tr><td> TEXT <td> INTEGER <td> [CAST] to INTEGER * <tr><td> TEXT <td> FLOAT <td> [CAST] to REAL * <tr><td> TEXT <td> BLOB <td> No change * <tr><td> BLOB <td> INTEGER <td> [CAST] to INTEGER * <tr><td> BLOB <td> FLOAT <td> [CAST] to REAL * <tr><td> BLOB <td> TEXT <td> [CAST] to TEXT, ensure zero terminator * </table> * )^ * * Note that when type conversions occur, pointers returned by prior * calls to sqlite3_column_blob(), sqlite3_column_text(), and/or * sqlite3_column_text16() may be invalidated. * Type conversions and pointer invalidations might occur * in the following cases: * * <ul> * <li> The initial content is a BLOB and sqlite3_column_text() or * sqlite3_column_text16() is called. A zero-terminator might * need to be added to the string.</li> * <li> The initial content is UTF-8 text and sqlite3_column_bytes16() or * sqlite3_column_text16() is called. The content must be converted * to UTF-16.</li> * <li> The initial content is UTF-16 text and sqlite3_column_bytes() or * sqlite3_column_text() is called. The content must be converted * to UTF-8.</li> * </ul> * * ^Conversions between UTF-16be and UTF-16le are always done in place and do * not invalidate a prior pointer, though of course the content of the buffer * that the prior pointer references will have been modified. Other kinds * of conversion are done in place when it is possible, but sometimes they * are not possible and in those cases prior pointers are invalidated. * * The safest policy is to invoke these routines * in one of the following ways: * * <ul> * <li>sqlite3_column_text() followed by sqlite3_column_bytes()</li> * <li>sqlite3_column_blob() followed by sqlite3_column_bytes()</li> * <li>sqlite3_column_text16() followed by sqlite3_column_bytes16()</li> * </ul> * * In other words, you should call sqlite3_column_text(), * sqlite3_column_blob(), or sqlite3_column_text16() first to force the result * into the desired format, then invoke sqlite3_column_bytes() or * sqlite3_column_bytes16() to find the size of the result. Do not mix calls * to sqlite3_column_text() or sqlite3_column_blob() with calls to * sqlite3_column_bytes16(), and do not mix calls to sqlite3_column_text16() * with calls to sqlite3_column_bytes(). * * ^The pointers returned are valid until a type conversion occurs as * described above, or until [sqlite3_step()] or [sqlite3_reset()] or * [sqlite3_finalize()] is called. ^The memory space used to hold strings * and BLOBs is freed automatically. Do not pass the pointers returned * from [sqlite3_column_blob()], [sqlite3_column_text()], etc. into * [sqlite3_free()]. * * As long as the input parameters are correct, these routines will only * fail if an out-of-memory error occurs during a format conversion. * Only the following subset of interfaces are subject to out-of-memory * errors: * * <ul> * <li> sqlite3_column_blob() * <li> sqlite3_column_text() * <li> sqlite3_column_text16() * <li> sqlite3_column_bytes() * <li> sqlite3_column_bytes16() * </ul> * * If an out-of-memory error occurs, then the return value from these * routines is the same as if the column had contained an SQL NULL value. * Valid SQL NULL returns can be distinguished from out-of-memory errors * by invoking the [sqlite3_errcode()] immediately after the suspect * return value is obtained and before any * other SQLite interface is called on the same [database connection].

  **Call shape [`sqlite3_column_blob`](../../docs/core_catalog/bindings/db.lm2#L27898):**

  ```lm2
  db\sql\sqlite3\column_blob(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94692)

  Source: [sqlite3.c:94688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94688) · [sqlite3.h:5416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5416)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_72d4037724e2cd70).

  **Further reading:** [DevDocs: sqlite3_column_blob](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_blob](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_bytes`](../../docs/core_catalog/bindings/db.lm2#L27929)

  **Call shape [`sqlite3_column_bytes`](../../docs/core_catalog/bindings/db.lm2#L27929):**

  ```lm2
  db\sql\sqlite3\column_bytes(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94702)

  Source: [sqlite3.h:5636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5636) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_47549e91edd3301f).

  **Further reading:** [DevDocs: sqlite3_column_bytes](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_bytes](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L27936)

  **Call shape [`sqlite3_column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L27936):**

  ```lm2
  db\sql\sqlite3\column_bytes16(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94707)

  Source: [sqlite3.h:5637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5637) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3ca2f579b2a1b6dd).

  **Further reading:** [DevDocs: sqlite3_column_bytes16](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_bytes16](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_count`](../../docs/core_catalog/bindings/db.lm2#L29438)

  * CAPI3REF: Number Of Columns In A Result Set * METHOD: sqlite3_stmt * * ^Return the number of columns in the result set returned by the * [prepared statement]. ^If this routine returns 0, that means the * [prepared statement] returns no data (for example an [UPDATE]). * ^However, just because this routine returns a positive number does not * mean that one or more rows of data will be returned. ^A SELECT statement * will always have a positive sqlite3_column_count() but depending on the * WHERE clause constraints and the table content, it might return no rows. * * See also: [sqlite3_data_count()]

  **Call shape [`sqlite3_column_count`](../../docs/core_catalog/bindings/db.lm2#L29438):**

  ```lm2
  db\sql\sqlite3\column_count(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94577)

  Source: [sqlite3.c:94574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94574) · [sqlite3.h:5151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ffb29a2550f6ac79).

  **Further reading:** [DevDocs: sqlite3_column_count](https://devdocs.io/sqlite/c3ref/column_count) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_count](https://www.sqlite.org/c3ref/column_count.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_database_name`](../../docs/core_catalog/bindings/db.lm2#L27797)

  * CAPI3REF: Source Of Data In A Query Result * METHOD: sqlite3_stmt * * ^These routines provide a means to determine the database, table, and * table column that is the origin of a particular result column in a * [SELECT] statement. * ^The name of the database or table or column can be returned as * either a UTF-8 or UTF-16 string. ^The _database_ routines return * the database name, the _table_ routines return the table name, and * the origin_ routines return the column name. * ^The returned string is valid until the [prepared statement] is destroyed * using [sqlite3_finalize()] or until the statement is automatically * reprepared by the first call to [sqlite3_step()] for a particular run * or until the same information is requested * again in a different encoding. * * ^The names returned are the original un-aliased names of the * database, table, and column. * * ^The first argument to these interfaces is a [prepared statement]. * ^These functions return information about the Nth result column returned by * the statement, where N is the second function argument. * ^The left-most column is column 0 for these routines. * * ^If the Nth column returned by the statement is an expression or * subquery and is not a column value, then all of these functions return * NULL. ^These routines might also return NULL if a memory allocation error * occurs. ^Otherwise, they return the name of the attached database, table, * or column that query result column was extracted from. * * ^As with all other SQLite APIs, those whose names end with "16" return * UTF-16 encoded strings and the other functions return UTF-8. * * ^These APIs are only available if the library was compiled with the * [SQLITE_ENABLE_COLUMN_METADATA] C-preprocessor symbol. * * If two or more threads call one or more * [sqlite3_column_database_name | column metadata interfaces] * for the same [prepared statement] and result column * at the same time then the results are undefined.

  **Call shape [`sqlite3_column_database_name`](../../docs/core_catalog/bindings/db.lm2#L27797):**

  ```lm2
  db\sql\sqlite3\column_database_name(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94900)

  Source: [sqlite3.c:94895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94895) · [sqlite3.h:5197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_80834bdae9546cd0).

  **Further reading:** [DevDocs: sqlite3_column_database_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_database_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L27838)

  **Call shape [`sqlite3_column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L27838):**

  ```lm2
  db\sql\sqlite3\column_database_name16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94904)

  Source: [sqlite3.h:5240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5240) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f46bbc5c8435d8e3).

  **Further reading:** [DevDocs: sqlite3_column_database_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_database_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_decltype`](../../docs/core_catalog/bindings/db.lm2#L27807)

  * CAPI3REF: Declared Datatype Of A Query Result * METHOD: sqlite3_stmt * * ^(The first parameter is a [prepared statement]. * If this statement is a [SELECT] statement and the Nth column of the * returned result set of that [SELECT] is a table column (not an * expression or subquery) then the declared type of the table * column is returned.)^ ^If the Nth column of the result set is an * expression or subquery, then a NULL pointer is returned. * ^The returned string is always UTF-8 encoded. * * ^(For example, given the database schema: * * CREATE TABLE t1(c1 VARIANT); * * and the following statement to be compiled: * * SELECT c1 + 1, c1 FROM t1; * * this routine would return the string "VARIANT" for the second result * column (i==1), and a NULL pointer for the first result column (i==0).)^ * * ^SQLite uses dynamic run-time typing. ^So just because a column * is declared to contain a particular type does not mean that the * data stored in that column is of the declared type. SQLite is * strongly typed, but the typing is dynamic not static. ^Type * is associated with individual values, not with the containers * used to hold those values.

  **Call shape [`sqlite3_column_decltype`](../../docs/core_catalog/bindings/db.lm2#L27807):**

  ```lm2
  db\sql\sqlite3\column_decltype(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94884)

  Source: [sqlite3.c:94880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94880) · [sqlite3.h:5246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_cc85dc3763be6b5b).

  **Further reading:** [DevDocs: sqlite3_column_decltype](https://devdocs.io/sqlite/c3ref/column_decltype) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_decltype](https://www.sqlite.org/c3ref/column_decltype.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L27845)

  **Call shape [`sqlite3_column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L27845):**

  ```lm2
  db\sql\sqlite3\column_decltype16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94888)

  Source: [sqlite3.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5277) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_636d869264849513).

  **Further reading:** [DevDocs: sqlite3_column_decltype16](https://devdocs.io/sqlite/c3ref/column_decltype) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_decltype16](https://www.sqlite.org/c3ref/column_decltype.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_double`](../../docs/core_catalog/bindings/db.lm2#L27917)

  **Call shape [`sqlite3_column_double`](../../docs/core_catalog/bindings/db.lm2#L27917):**

  ```lm2
  db\sql\sqlite3\column_double(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94712)

  Source: [sqlite3.h:5630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5630) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_57cbf18afd047b90).

  **Further reading:** [DevDocs: sqlite3_column_double](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_double](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_int`](../../docs/core_catalog/bindings/db.lm2#L27943)

  **Call shape [`sqlite3_column_int`](../../docs/core_catalog/bindings/db.lm2#L27943):**

  ```lm2
  db\sql\sqlite3\column_int(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94717)

  Source: [sqlite3.h:5631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5631) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_61418369c7dc0b0e).

  **Further reading:** [DevDocs: sqlite3_column_int](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_int](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_int64`](../../docs/core_catalog/bindings/db.lm2#L27974)

  **Call shape [`sqlite3_column_int64`](../../docs/core_catalog/bindings/db.lm2#L27974):**

  ```lm2
  db\sql\sqlite3\column_int64(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94722)

  Source: [sqlite3.h:5632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5632) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e0efa67849c4d3f5).

  **Further reading:** [DevDocs: sqlite3_column_int64](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_int64](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_name`](../../docs/core_catalog/bindings/db.lm2#L27759)

  * CAPI3REF: Column Names In A Result Set * METHOD: sqlite3_stmt * * ^These routines return the name assigned to a particular column * in the result set of a [SELECT] statement. ^The sqlite3_column_name() * interface returns a pointer to a zero-terminated UTF-8 string * and sqlite3_column_name16() returns a pointer to a zero-terminated * UTF-16 string. ^The first parameter is the [prepared statement] * that implements the [SELECT] statement. ^The second parameter is the * column number. ^The leftmost column is number 0. * * ^The returned string pointer is valid until either the [prepared statement] * is destroyed by [sqlite3_finalize()] or until the statement is automatically * reprepared by the first call to [sqlite3_step()] for a particular run * or until the next call to * sqlite3_column_name() or sqlite3_column_name16() on the same column. * * ^If sqlite3_malloc() fails during the processing of either routine * (for example during a conversion from UTF-8 to UTF-16) then a * NULL pointer is returned. * * ^The name of a result column is the value of the "AS" clause for * that column, if there is an AS clause. If there is no AS clause * then the name of the column is unspecified and may change from * one release of SQLite to the next.

  **Call shape [`sqlite3_column_name`](../../docs/core_catalog/bindings/db.lm2#L27759):**

  ```lm2
  db\sql\sqlite3\column_name(input_arg1 input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94861)

  Source: [sqlite3.c:94857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94857) · [sqlite3.h:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b7a814dfb32052f7).

  **Further reading:** [DevDocs: sqlite3_column_name](https://devdocs.io/sqlite/c3ref/column_name) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_name](https://www.sqlite.org/c3ref/column_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_name16`](../../docs/core_catalog/bindings/db.lm2#L27771)

  **Call shape [`sqlite3_column_name16`](../../docs/core_catalog/bindings/db.lm2#L27771):**

  ```lm2
  db\sql\sqlite3\column_name16(input_arg1 input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94865)

  Source: [sqlite3.h:5195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5195) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0990cd1c1bfae190).

  **Further reading:** [DevDocs: sqlite3_column_name16](https://devdocs.io/sqlite/c3ref/column_name) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_name16](https://www.sqlite.org/c3ref/column_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L27817)

  * Return the name of the table column from which a result column derives. * NULL is returned if the result column is an expression or constant or * anything else which is not an unambiguous reference to a database column.

  **Call shape [`sqlite3_column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L27817):**

  ```lm2
  db\sql\sqlite3\column_origin_name(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94928)

  Source: [sqlite3.c:94923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94923) · [sqlite3.h:5243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5243)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_6b89285cac853d1b).

  **Further reading:** [DevDocs: sqlite3_column_origin_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_origin_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L27852)

  **Call shape [`sqlite3_column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L27852):**

  ```lm2
  db\sql\sqlite3\column_origin_name16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94932)

  Source: [sqlite3.h:5244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5244) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3b6eb13f739f0b31).

  **Further reading:** [DevDocs: sqlite3_column_origin_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_origin_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_table_name`](../../docs/core_catalog/bindings/db.lm2#L27826)

  * Return the name of the table from which a result column derives. * NULL is returned if the result column is an expression or constant or * anything else which is not an unambiguous reference to a database column.

  **Call shape [`sqlite3_column_table_name`](../../docs/core_catalog/bindings/db.lm2#L27826):**

  ```lm2
  db\sql\sqlite3\column_table_name(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94914)

  Source: [sqlite3.c:94909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94909) · [sqlite3.h:5241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0c950e0eba145f54).

  **Further reading:** [DevDocs: sqlite3_column_table_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_table_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L27859)

  **Call shape [`sqlite3_column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L27859):**

  ```lm2
  db\sql\sqlite3\column_table_name16(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94918)

  Source: [sqlite3.h:5242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5242) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_06d442d90f15b0a0).

  **Further reading:** [DevDocs: sqlite3_column_table_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_table_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_text`](../../docs/core_catalog/bindings/db.lm2#L27883)

  **Call shape [`sqlite3_column_text`](../../docs/core_catalog/bindings/db.lm2#L27883):**

  ```lm2
  db\sql\sqlite3\column_text(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94727)

  Source: [sqlite3.h:5633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5633) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e7c2168a0941e6f9).

  **Further reading:** [DevDocs: sqlite3_column_text](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_text](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_text16`](../../docs/core_catalog/bindings/db.lm2#L27905)

  **Call shape [`sqlite3_column_text16`](../../docs/core_catalog/bindings/db.lm2#L27905):**

  ```lm2
  db\sql\sqlite3\column_text16(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94742)

  Source: [sqlite3.h:5634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5634) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_84d4fe72f863306f).

  **Further reading:** [DevDocs: sqlite3_column_text16](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_text16](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_type`](../../docs/core_catalog/bindings/db.lm2#L27950)

  **Call shape [`sqlite3_column_type`](../../docs/core_catalog/bindings/db.lm2#L27950):**

  ```lm2
  db\sql\sqlite3\column_type(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94748)

  Source: [sqlite3.h:5638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5638) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_752d4f8105100099).

  **Further reading:** [DevDocs: sqlite3_column_type](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_type](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_value`](../../docs/core_catalog/bindings/db.lm2#L27962)

  **Call shape [`sqlite3_column_value`](../../docs/core_catalog/bindings/db.lm2#L27962):**

  ```lm2
  db\sql\sqlite3\column_value(input_arg1 input_iCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94732)

  Source: [sqlite3.h:5635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5635) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d7c6ba696860c3e9).

  **Further reading:** [DevDocs: sqlite3_column_value](https://devdocs.io/sqlite/c3ref/column_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_column_value](https://www.sqlite.org/c3ref/column_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Argument values

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | arg1 is the sqlite3_value to read, copy or release. For sqlite3_value_pointer, arg2 is the type name used to check the stored pointer. |

- [`db\sql\value_blob`](../../docs/core_catalog/bindings/db.lm2#L29578)

  * CAPI3REF: Obtaining SQL Values * METHOD: sqlite3_value * * Summary: * <table border=0 cellpadding=0 cellspacing=0> * <tr><td> sqlite3_value_blob <td>→<td>BLOB value * <tr><td> sqlite3_value_double <td>→<td>REAL value * <tr><td> sqlite3_value_int <td>→<td>32-bit INTEGER value * <tr><td> sqlite3_value_int64 <td>→<td>64-bit INTEGER value * <tr><td> sqlite3_value_pointer <td>→<td>Pointer value * <tr><td> sqlite3_value_text <td>→<td>UTF-8 TEXT value * <tr><td> sqlite3_value_text16 <td>→<td>UTF-16 TEXT value in * the native byteorder * <tr><td> sqlite3_value_text16be <td>→<td>UTF-16be TEXT value * <tr><td> sqlite3_value_text16le <td>→<td>UTF-16le TEXT value * <tr><td> <td> <td> * <tr><td> sqlite3_value_bytes <td>→<td>Size of a BLOB * or a UTF-8 TEXT in bytes * <tr><td> sqlite3_value_bytes16 * <td>→ <td>Size of UTF-16 * TEXT in bytes * <tr><td> sqlite3_value_type <td>→<td>Default * datatype of the value * <tr><td> sqlite3_value_numeric_type * <td>→ <td>Best numeric datatype of the value * <tr><td> sqlite3_value_nochange * <td>→ <td>True if the column is unchanged in an UPDATE * against a virtual table. * <tr><td> sqlite3_value_frombind * <td>→ <td>True if value originated from a [bound parameter] * </table> * * Details: * * These routines extract type, size, and content information from * [protected sqlite3_value] objects. Protected sqlite3_value objects * are used to pass parameter information into the functions that * implement [application-defined SQL functions] and [virtual tables]. * * These routines work only with [protected sqlite3_value] objects. * Any attempt to use these routines on an [unprotected sqlite3_value] * is not threadsafe. * * ^These routines work just like the corresponding [column access functions] * except that these routines take a single [protected sqlite3_value] object * pointer instead of a [sqlite3_stmt*] pointer and an integer column number. * * ^The sqlite3_value_text16() interface extracts a UTF-16 string * in the native byte-order of the host machine. ^The * sqlite3_value_text16be() and sqlite3_value_text16le() interfaces * extract UTF-16 strings as big-endian and little-endian respectively. * * ^If [sqlite3_value] object V was initialized * using [sqlite3_bind_pointer(S,I,P,X,D)] or [sqlite3_result_pointer(C,P,X,D)] * and if X and Y are strings that compare equal according to strcmp(X,Y), * then sqlite3_value_pointer(V,Y) will return the pointer P. ^Otherwise, * sqlite3_value_pointer(V,Y) returns a NULL. The sqlite3_bind_pointer() * routine is part of the [pointer passing interface] added for SQLite 3.20.0. * * ^(The sqlite3_value_type(V) interface returns the * [SQLITE_INTEGER | datatype code] for the initial datatype of the * [sqlite3_value] object V. The returned value is one of [SQLITE_INTEGER], * [SQLITE_FLOAT], [SQLITE_TEXT], [SQLITE_BLOB], or [SQLITE_NULL].)^ * Other interfaces might change the datatype for an sqlite3_value object. * For example, if the datatype is initially SQLITE_INTEGER and * sqlite3_value_text(V) is called to extract a text value for that * integer, then subsequent calls to sqlite3_value_type(V) might return * SQLITE_TEXT. Whether or not a persistent internal datatype conversion * occurs is undefined and may change from one release of SQLite to the next. * * ^(The sqlite3_value_numeric_type() interface attempts to apply * numeric affinity to the value. This means that an attempt is * made to convert the value to an integer or floating point. If * such a conversion is possible without loss of information (in other * words, if the value is a string that looks like a number) * then the conversion is performed. Otherwise no conversion occurs. * The [SQLITE_INTEGER | datatype] after conversion is returned.)^ * * ^Within the [xUpdate] method of a [virtual table], the * sqlite3_value_nochange(X) interface returns true if and only if * the column corresponding to X is unchanged by the UPDATE operation * that the xUpdate method call was invoked to implement and if * the prior [xColumn] method call that was invoked to extract * the value for that column returned without setting a result (probably * because it queried [sqlite3_vtab_nochange()] and found that the column * was unchanging). ^Within an [xUpdate] method, any value for which * sqlite3_value_nochange(X) is true will in all other respects appear * to be a NULL value. If sqlite3_value_nochange(X) is invoked anywhere other * than within an [xUpdate] method call for an UPDATE statement, then * the return value is arbitrary and meaningless. * * ^The sqlite3_value_frombind(X) interface returns non-zero if the * value X originated from one of the [sqlite3_bind_int|sqlite3_bind()] * interfaces. ^If X comes from an SQL literal value, or a table column, * or an expression, then sqlite3_value_frombind(X) returns zero. * * Please pay particular attention to the fact that the pointer returned * from [sqlite3_value_blob()], [sqlite3_value_text()], or * [sqlite3_value_text16()] can be invalidated by a subsequent call to * [sqlite3_value_bytes()], [sqlite3_value_bytes16()], [sqlite3_value_text()], * or [sqlite3_value_text16()]. * * These routines must be called from the same thread as * the SQL function that supplied the [sqlite3_value*] parameters. * * As long as the input parameter is correct, these routines can only * fail if an out-of-memory error occurs while trying to do a * UTF8→UTF16 or UTF16→UTF8 conversion. * If an out-of-memory error occurs, then the return value from these * routines is the same as if the column had contained an SQL NULL value. * If the input sqlite3_value was not obtained from [sqlite3_value_dup()], * then valid SQL NULL returns can also be distinguished from * out-of-memory errors after extracting the value * by invoking the [sqlite3_errcode()] immediately after the suspicious * return value is obtained and before any * other SQLite interface is called on the same [database connection]. * If the input sqlite3_value was obtained from sqlite3_value_dup() then * it is disconnected from the database connection and so sqlite3_errcode() * will not work. * In that case, the only way to distinguish an out-of-memory * condition from a true SQL NULL is to invoke sqlite3_value_type() on the * input to see if it is NULL prior to trying to extract the value.

  **Call shape [`sqlite3_value_blob`](../../docs/core_catalog/bindings/db.lm2#L29578):**

  ```lm2
  db\sql\sqlite3\value_blob(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93432)

  Source: [sqlite3.c:93428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93428) · [sqlite3.h:6061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6061)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4c9fc04ef8337d24).

  **Further reading:** [DevDocs: sqlite3_value_blob](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_blob](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_bytes`](../../docs/core_catalog/bindings/db.lm2#L29616)

  **Call shape [`sqlite3_value_bytes`](../../docs/core_catalog/bindings/db.lm2#L29616):**

  ```lm2
  db\sql\sqlite3\value_bytes(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93445)

  Source: [sqlite3.h:6194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6194) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0c830145bc50ce2a).

  **Further reading:** [DevDocs: sqlite3_value_bytes](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_bytes](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L29622)

  **Call shape [`sqlite3_value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L29622):**

  ```lm2
  db\sql\sqlite3\value_bytes16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93448)

  Source: [sqlite3.h:6195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6195) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a58f462c3bb15762).

  **Further reading:** [DevDocs: sqlite3_value_bytes16](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_bytes16](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_double`](../../docs/core_catalog/bindings/db.lm2#L29606)

  **Call shape [`sqlite3_value_double`](../../docs/core_catalog/bindings/db.lm2#L29606):**

  ```lm2
  db\sql\sqlite3\value_double(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93451)

  Source: [sqlite3.h:6186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6186) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a1acf6f09bd68eb6).

  **Further reading:** [DevDocs: sqlite3_value_double](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_double](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_dup`](../../docs/core_catalog/bindings/db.lm2#L28735)

  * CAPI3REF: Copy And Free SQL Values * METHOD: sqlite3_value * * ^The sqlite3_value_dup(V) interface makes a copy of the [sqlite3_value] * object V and returns a pointer to that copy. ^The [sqlite3_value] returned * is a [protected sqlite3_value] object even if the input is not. * ^The sqlite3_value_dup(V) interface returns NULL if V is NULL or if a * memory allocation fails. ^If V is a [pointer value], then the result * of sqlite3_value_dup(V) is a NULL value. * * ^The sqlite3_value_free(V) interface frees an [sqlite3_value] object * previously obtained from [sqlite3_value_dup()]. ^If V is a NULL pointer * then sqlite3_value_free(V) is a harmless no-op.

  **Call shape [`sqlite3_value_dup`](../../docs/core_catalog/bindings/db.lm2#L28735):**

  ```lm2
  db\sql\sqlite3\value_dup(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93595)

  Source: [sqlite3.c:93593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93593) · [sqlite3.h:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4ca5611a12b0ba61).

  **Further reading:** [DevDocs: sqlite3_value_dup](https://devdocs.io/sqlite/c3ref/value_dup) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_dup](https://www.sqlite.org/c3ref/value_dup.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_encoding`](../../docs/core_catalog/bindings/db.lm2#L29632)

  * CAPI3REF: Report the internal text encoding state of an sqlite3_value object * METHOD: sqlite3_value * * ^(The sqlite3_value_encoding(X) interface returns one of [SQLITE_UTF8], * [SQLITE_UTF16BE], or [SQLITE_UTF16LE] according to the current text encoding * of the value X, assuming that X has type TEXT.)^ If sqlite3_value_type(X) * returns something other than SQLITE_TEXT, then the return value from * sqlite3_value_encoding(X) is meaningless. ^Calls to * [sqlite3_value_text(X)], [sqlite3_value_text16(X)], * [sqlite3_value_text16be(X)], * [sqlite3_value_text16le(X)], [sqlite3_value_bytes(X)], or * [sqlite3_value_bytes16(X)] might change the encoding of the value X and * thus change the return from subsequent calls to sqlite3_value_encoding(X). * * This routine is intended for used by applications that test and validate * the SQLite implementation. This routine is inquiring about the opaque * internal state of an [sqlite3_value] object. Ordinary applications should * not need to know what the internal state of an sqlite3_value object is and * hence should not need to use this interface.

  **Call shape [`sqlite3_value_encoding`](../../docs/core_catalog/bindings/db.lm2#L29632):**

  ```lm2
  db\sql\sqlite3\value_encoding(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93579)

  Source: [sqlite3.h:6201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6201) · [sqlite3.h:6222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b4afd1ddbac6dbd2).

  **Further reading:** [DevDocs: sqlite3_value_encoding](https://devdocs.io/sqlite/c3ref/value_encoding) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_encoding](https://www.sqlite.org/c3ref/value_encoding.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_free`](../../docs/core_catalog/bindings/db.lm2#L29703)

  Destroy an sqlite3_value object previously obtained from * sqlite3_value_dup().

  **Call shape [`sqlite3_value_free`](../../docs/core_catalog/bindings/db.lm2#L29703):**

  ```lm2
  db\sql\sqlite3\value_free(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93621)

  Source: [sqlite3.c:93618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93618) · [sqlite3.h:6258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6258)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_11d9f3296cb4a257).

  **Further reading:** [DevDocs: sqlite3_value_free](https://devdocs.io/sqlite/c3ref/value_dup) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_free](https://www.sqlite.org/c3ref/value_dup.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_int`](../../docs/core_catalog/bindings/db.lm2#L29645)

  **Call shape [`sqlite3_value_int`](../../docs/core_catalog/bindings/db.lm2#L29645):**

  ```lm2
  db\sql\sqlite3\value_int(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93454)

  Source: [sqlite3.h:6187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6187) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3dad42fb439d7633).

  **Further reading:** [DevDocs: sqlite3_value_int](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_int](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_int64`](../../docs/core_catalog/bindings/db.lm2#L29679)

  **Call shape [`sqlite3_value_int64`](../../docs/core_catalog/bindings/db.lm2#L29679):**

  ```lm2
  db\sql\sqlite3\value_int64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93457)

  Source: [sqlite3.h:6188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6188) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_63574890f61e7beb).

  **Further reading:** [DevDocs: sqlite3_value_int64](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_int64](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_nochange`](../../docs/core_catalog/bindings/db.lm2#L29652)

  Return true if a parameter to xUpdate represents an unchanged column

  **Call shape [`sqlite3_value_nochange`](../../docs/core_catalog/bindings/db.lm2#L29652):**

  ```lm2
  db\sql\sqlite3\value_nochange(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93584)

  Source: [sqlite3.c:93583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93583) · [sqlite3.h:6198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_07db8a901037274f).

  **Further reading:** [DevDocs: sqlite3_value_nochange](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_nochange](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L29661)

  * Try to convert the type of a function argument or a result column * into a numeric representation. Use either INTEGER or REAL whichever * is appropriate. But only do the conversion if it is possible without * loss of information and return the revised type of the argument.

  **Call shape [`sqlite3_value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L29661):**

  ```lm2
  db\sql\sqlite3\value_numeric_type(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:96712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-96712)

  Source: [sqlite3.c:96706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L96706) · [sqlite3.h:6197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_dd480cc699a0199e).

  **Further reading:** [DevDocs: sqlite3_value_numeric_type](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_numeric_type](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_pointer`](../../docs/core_catalog/bindings/db.lm2#L28402)

  **Call shape [`sqlite3_value_pointer`](../../docs/core_catalog/bindings/db.lm2#L28402):**

  ```lm2
  db\sql\sqlite3\value_pointer(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93464)

  Source: [sqlite3.h:6189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6189) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d59e308493721553).

  **Further reading:** [DevDocs: sqlite3_value_pointer](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_pointer](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_subtype`](../../docs/core_catalog/bindings/db.lm2#L29693)

  * CAPI3REF: Finding The Subtype Of SQL Values * METHOD: sqlite3_value * * The sqlite3_value_subtype(V) function returns the subtype for * an [application-defined SQL function] argument V. The subtype * information can be used to pass a limited amount of context from * one SQL function to another. Use the [sqlite3_result_subtype()] * routine to set the subtype for the return value of an SQL function. * * Every [application-defined SQL function] that invokes this interface * should include the [SQLITE_SUBTYPE] property in the text * encoding argument when the function is [sqlite3_create_function|registered]. * If the [SQLITE_SUBTYPE] property is omitted, then sqlite3_value_subtype() * might return zero instead of the upstream subtype in some corner cases.

  **Call shape [`sqlite3_value_subtype`](../../docs/core_catalog/bindings/db.lm2#L29693):**

  ```lm2
  db\sql\sqlite3\value_subtype(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93460)

  Source: [sqlite3.h:6224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6224) · [sqlite3.h:6240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f77a4460e4219f95).

  **Further reading:** [DevDocs: sqlite3_value_subtype](https://devdocs.io/sqlite/c3ref/value_subtype) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_subtype](https://www.sqlite.org/c3ref/value_subtype.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text`](../../docs/core_catalog/bindings/db.lm2#L29564)

  **Call shape [`sqlite3_value_text`](../../docs/core_catalog/bindings/db.lm2#L29564):**

  ```lm2
  db\sql\sqlite3\value_text(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93477)

  Source: [sqlite3.h:6190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6190) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3f4c3b5618e1b1bf).

  **Further reading:** [DevDocs: sqlite3_value_text](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_text](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16`](../../docs/core_catalog/bindings/db.lm2#L29584)

  **Call shape [`sqlite3_value_text16`](../../docs/core_catalog/bindings/db.lm2#L29584):**

  ```lm2
  db\sql\sqlite3\value_text16(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93481)

  Source: [sqlite3.h:6191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6191) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_563ec99176610652).

  **Further reading:** [DevDocs: sqlite3_value_text16](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_text16](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16be`](../../docs/core_catalog/bindings/db.lm2#L29590)

  **Call shape [`sqlite3_value_text16be`](../../docs/core_catalog/bindings/db.lm2#L29590):**

  ```lm2
  db\sql\sqlite3\value_text16be(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93484)

  Source: [sqlite3.h:6193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6193) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3b94f300e3207312).

  **Further reading:** [DevDocs: sqlite3_value_text16be](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_text16be](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16le`](../../docs/core_catalog/bindings/db.lm2#L29596)

  **Call shape [`sqlite3_value_text16le`](../../docs/core_catalog/bindings/db.lm2#L29596):**

  ```lm2
  db\sql\sqlite3\value_text16le(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93487)

  Source: [sqlite3.h:6192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6192) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8bde025371599ded).

  **Further reading:** [DevDocs: sqlite3_value_text16le](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_text16le](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_type`](../../docs/core_catalog/bindings/db.lm2#L29669)

  EVIDENCE-OF: R-12793-43283 Every value in SQLite has one of five * fundamental datatypes: 64-bit signed integer 64-bit IEEE floating * point number string BLOB NULL

  **Call shape [`sqlite3_value_type`](../../docs/core_catalog/bindings/db.lm2#L29669):**

  ```lm2
  db\sql\sqlite3\value_type(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93495)

  Source: [sqlite3.c:93491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93491) · [sqlite3.h:6196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3d7f745a6a009229).

  **Further reading:** [DevDocs: sqlite3_value_type](https://devdocs.io/sqlite/c3ref/value_blob) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_value_type](https://www.sqlite.org/c3ref/value_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### User-defined function results

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 is the user-function context. The next argument supplies the result; text/blob accepts data, length and cleanup behavior. In text64, z/n is the text and byte count, and encoding selects the encoding. |

- [`db\sql\result_blob`](../../docs/core_catalog/bindings/db.lm2#L26567)

  * CAPI3REF: Setting The Result Of An SQL Function * METHOD: sqlite3_context * * These routines are used by the xFunc or xFinal callbacks that * implement SQL functions and aggregates. See * [sqlite3_create_function()] and [sqlite3_create_function16()] * for additional information. * * These functions work very much like the [parameter binding] family of * functions used to bind values to host parameters in prepared statements. * Refer to the [SQL parameter] documentation for additional information. * * ^The sqlite3_result_blob() interface sets the result from * an application-defined function to be the BLOB whose content is pointed * to by the second parameter and which is N bytes long where N is the * third parameter. * * ^The sqlite3_result_zeroblob(C,N) and sqlite3_result_zeroblob64(C,N) * interfaces set the result of the application-defined function to be * a BLOB containing all zero bytes and N bytes in size. The * zeroblob64(C,N) interface returns a [result code], which is normally * [SQLITE_OK] but might be some other value if the requested operation * could not be complete, for example if insufficient memory is available * or if the value of N is out of range. * * ^The sqlite3_result_double() interface sets the result from * an application-defined function to be a floating point value specified * by its 2nd argument. * * ^The sqlite3_result_error() and sqlite3_result_error16() functions * cause the implemented SQL function to throw an exception. * ^SQLite uses the string pointed to by the * 2nd parameter of sqlite3_result_error() or sqlite3_result_error16() * as the text of an error message. ^SQLite interprets the error * message string from sqlite3_result_error() as UTF-8. ^SQLite * interprets the string from sqlite3_result_error16() as UTF-16 using * the same [byte-order determination rules] as [sqlite3_bind_text16()]. * ^If the third parameter to sqlite3_result_error() * or sqlite3_result_error16() is negative then SQLite takes as the error * message all text up through the first zero character. * ^If the third parameter to sqlite3_result_error() or * sqlite3_result_error16() is non-negative then SQLite takes that many * bytes (not characters) from the 2nd parameter as the error message. * ^The sqlite3_result_error() and sqlite3_result_error16() * routines make a private copy of the error message text before * they return. Hence, the calling function can deallocate or * modify the text after they return without harm. * ^The sqlite3_result_error_code() function changes the error code * returned by SQLite as a result of an error in a function. ^By default, * the error code is SQLITE_ERROR. ^A subsequent call to sqlite3_result_error() * or sqlite3_result_error16() resets the error code to SQLITE_ERROR. * * ^The sqlite3_result_error_toobig() interface causes SQLite to throw an * error indicating that a string or BLOB is too long to represent. * * ^The sqlite3_result_error_nomem() interface causes SQLite to throw an * error indicating that a memory allocation failed. * * ^The sqlite3_result_int() interface sets the return value * of the application-defined function to be the 32-bit signed integer * value given in the 2nd argument. * ^The sqlite3_result_int64() interface sets the return value * of the application-defined function to be the 64-bit signed integer * value given in the 2nd argument. * * ^The sqlite3_result_null() interface sets the return value * of the application-defined function to be NULL. * * ^The sqlite3_result_text(), sqlite3_result_text16(), * sqlite3_result_text16le(), and sqlite3_result_text16be() interfaces * set the return value of the application-defined function to be * a text string which is represented as UTF-8, UTF-16 native byte order, * UTF-16 little endian, or UTF-16 big endian, respectively. * ^The sqlite3_result_text64(C,Z,N,D,E) interface sets the return value of an * application-defined function to be a text string in an encoding * specified the E parameter, which must be one * of [SQLITE_UTF8], [SQLITE_UTF8_ZT], [SQLITE_UTF16], [SQLITE_UTF16BE], * or [SQLITE_UTF16LE]. ^The special value [SQLITE_UTF8_ZT] means that * the result text is both UTF-8 and zero-terminated. In other words, * SQLITE_UTF8_ZT means that the Z array holds at least N+1 bytes and that * the Z[N] is zero. * ^SQLite takes the text result from the application from * the 2nd parameter of the sqlite3_result_text* interfaces. * ^If the 3rd parameter to any of the sqlite3_result_text* interfaces * other than sqlite3_result_text64() is negative, then SQLite computes * the string length itself by searching the 2nd parameter for the first * zero character. * ^If the 3rd parameter to the sqlite3_result_text* interfaces * is non-negative, then as many bytes (not characters) of the text * pointed to by the 2nd parameter are taken as the application-defined * function result. If the 3rd parameter is non-negative, then it * must be the byte offset into the string where the NUL terminator would * appear if the string were NUL terminated. If any NUL characters occur * in the string at a byte offset that is less than the value of the 3rd * parameter, then the resulting string will contain embedded NULs and the * result of expressions operating on strings with embedded NULs is undefined. * ^If the 4th parameter to the sqlite3_result_text* interfaces * or sqlite3_result_blob is a non-NULL pointer, then SQLite calls that * function as the destructor on the text or BLOB result when it has * finished using that result. * ^If the 4th parameter to the sqlite3_result_text* interfaces or to * sqlite3_result_blob is the special constant SQLITE_STATIC, then SQLite * assumes that the text or BLOB result is in constant space and does not * copy the content of the parameter nor call a destructor on the content * when it has finished using that result. * ^If the 4th parameter to the sqlite3_result_text* interfaces * or sqlite3_result_blob is the special constant SQLITE_TRANSIENT * then SQLite makes a copy of the result into space obtained * from [sqlite3_malloc()] before it returns. * * ^For the sqlite3_result_text16(), sqlite3_result_text16le(), and * sqlite3_result_text16be() routines, and for sqlite3_result_text64() * when the encoding is not UTF8, if the input UTF16 begins with a * byte-order mark (BOM, U+FEFF) then the BOM is removed from the * string and the rest of the string is interpreted according to the * byte-order specified by the BOM. ^The byte-order specified by * the BOM at the beginning of the text overrides the byte-order * specified by the interface procedure. ^So, for example, if * sqlite3_result_text16le() is invoked with text that begins * with bytes 0xfe, 0xff (a big-endian byte-order mark) then the * first two bytes of input are skipped and the remaining input * is interpreted as UTF16BE text. * * ^For UTF16 input text to the sqlite3_result_text16(), * sqlite3_result_text16be(), sqlite3_result_text16le(), and * sqlite3_result_text64() routines, if the text contains invalid * UTF16 characters, the invalid characters might be converted * into the unicode replacement character, U+FFFD. * * ^The sqlite3_result_value() interface sets the result of * the application-defined function to be a copy of the * [unprotected sqlite3_value] object specified by the 2nd parameter. ^The * sqlite3_result_value() interface makes a copy of the [sqlite3_value] * so that the [sqlite3_value] specified in the parameter may change or * be deallocated after sqlite3_result_value() returns without harm. * ^A [protected sqlite3_value] object may always be used where an * [unprotected sqlite3_value] object is required, so either * kind of [sqlite3_value] object can be used with this interface. * * ^The sqlite3_result_pointer(C,P,T,D) interface sets the result to an * SQL NULL value, just like [sqlite3_result_null(C)], except that it * also associates the host-language pointer P or type T with that * NULL value such that the pointer can be retrieved within an * [application-defined SQL function] using [sqlite3_value_pointer()]. * ^If the D parameter is not NULL, then it is a pointer to a destructor * for the P parameter. ^SQLite invokes D with P as its only argument * when SQLite is finished with P. The T parameter should be a static * string and preferably a string literal. The sqlite3_result_pointer() * routine is part of the [pointer passing interface] added for SQLite 3.20.0. * * If these routines are called from within a different thread * than the one containing the application-defined function that received * the [sqlite3_context] pointer, the results are undefined.

  **Call shape [`sqlite3_result_blob`](../../docs/core_catalog/bindings/db.lm2#L26567):**

  ```lm2
  db\sql\sqlite3\result_blob(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93704)

  Source: [sqlite3.h:6481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6481) · [sqlite3.h:6636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6636)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_97b75aca47855b00).

  **Further reading:** [DevDocs: sqlite3_result_blob](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_blob](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_blob64`](../../docs/core_catalog/bindings/db.lm2#L26631)

  **Call shape [`sqlite3_result_blob64`](../../docs/core_catalog/bindings/db.lm2#L26631):**

  ```lm2
  db\sql\sqlite3\result_blob64(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93720)

  Source: [sqlite3.h:6637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6637) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c4dc7955837f23dd).

  **Further reading:** [DevDocs: sqlite3_result_blob64](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_blob64](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_double`](../../docs/core_catalog/bindings/db.lm2#L26643)

  **Call shape [`sqlite3_result_double`](../../docs/core_catalog/bindings/db.lm2#L26643):**

  ```lm2
  db\sql\sqlite3\result_double(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93740)

  Source: [sqlite3.h:6639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6639) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e80c9462b33f7e85).

  **Further reading:** [DevDocs: sqlite3_result_double](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_double](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error`](../../docs/core_catalog/bindings/db.lm2#L26499)

  **Call shape [`sqlite3_result_error`](../../docs/core_catalog/bindings/db.lm2#L26499):**

  ```lm2
  db\sql\sqlite3\result_error(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93747)

  Source: [sqlite3.h:6640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6640) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_eb92d97ee242a7e3).

  **Further reading:** [DevDocs: sqlite3_result_error](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_error](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error16`](../../docs/core_catalog/bindings/db.lm2#L26547)

  **Call shape [`sqlite3_result_error16`](../../docs/core_catalog/bindings/db.lm2#L26547):**

  ```lm2
  db\sql\sqlite3\result_error16(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93756)

  Source: [sqlite3.h:6641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6641) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_815b51400445b5c3).

  **Further reading:** [DevDocs: sqlite3_result_error16](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_error16](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_code`](../../docs/core_catalog/bindings/db.lm2#L26671)

  **Call shape [`sqlite3_result_error_code`](../../docs/core_catalog/bindings/db.lm2#L26671):**

  ```lm2
  db\sql\sqlite3\result_error_code(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93937)

  Source: [sqlite3.h:6644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6644) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_91c316ac1b1f8588).

  **Further reading:** [DevDocs: sqlite3_result_error_code](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_error_code](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L29148)

  Cause the SQL function to raise an SQLITE_NOMEM error.

  **Call shape [`sqlite3_result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L29148):**

  ```lm2
  db\sql\sqlite3\result_error_nomem(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93963)

  Source: [sqlite3.c:93962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93962) · [sqlite3.h:6643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6643)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e95fc2f7a48d9282).

  **Further reading:** [DevDocs: sqlite3_result_error_nomem](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_error_nomem](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L29155)

  Cause the SQL function to raise an SQLITE_TOOBIG error.

  **Call shape [`sqlite3_result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L29155):**

  ```lm2
  db\sql\sqlite3\result_error_toobig(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93952)

  Source: [sqlite3.c:93951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93951) · [sqlite3.h:6642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6642)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_2b8baec4749031d4).

  **Further reading:** [DevDocs: sqlite3_result_error_toobig](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_error_toobig](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_int`](../../docs/core_catalog/bindings/db.lm2#L26678)

  **Call shape [`sqlite3_result_int`](../../docs/core_catalog/bindings/db.lm2#L26678):**

  ```lm2
  db\sql\sqlite3\result_int(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93765)

  Source: [sqlite3.h:6645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6645) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d9f2317a210f83df).

  **Further reading:** [DevDocs: sqlite3_result_int](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_int](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_int64`](../../docs/core_catalog/bindings/db.lm2#L26783)

  **Call shape [`sqlite3_result_int64`](../../docs/core_catalog/bindings/db.lm2#L26783):**

  ```lm2
  db\sql\sqlite3\result_int64(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93772)

  Source: [sqlite3.h:6646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6646) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_eefb2f9a65d30cdd).

  **Further reading:** [DevDocs: sqlite3_result_int64](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_int64](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_null`](../../docs/core_catalog/bindings/db.lm2#L29161)

  **Call shape [`sqlite3_result_null`](../../docs/core_catalog/bindings/db.lm2#L29161):**

  ```lm2
  db\sql\sqlite3\result_null(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93779)

  Source: [sqlite3.h:6647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6647) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fb631344c350c435).

  **Further reading:** [DevDocs: sqlite3_result_null](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_null](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_pointer`](../../docs/core_catalog/bindings/db.lm2#L26741)

  **Call shape [`sqlite3_result_pointer`](../../docs/core_catalog/bindings/db.lm2#L26741):**

  ```lm2
  db\sql\sqlite3\result_pointer(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93786)

  Source: [sqlite3.h:6655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6655) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_e1dbb4c8e0ebc9d5).

  **Further reading:** [DevDocs: sqlite3_result_pointer](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_pointer](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_str`](../../docs/core_catalog/bindings/db.lm2#L26758)

  * CAPI3REF: Return A Dynamic String From an SQL Function * * The [sqlite3_result_str(C,S,F)] interface causes the * [sqlite3_str|dynamic string] S to become the return value for the * application-defined function or virtual table that uses * [sqlite3_context] C. The F flag can be one of [SQLITE_COPY] * or [SQLITE_XFER] or [SQLITE_FINISH]. * * If the dynamic string is invalid or incomplete due to an out-of-memory * or string-too-large error, then this routine transfers that error * over to the SQL function. * * If the F argument is SQLITE_COPY, then a copy of the dynamic string * content is made and the dynamic string object is unchanged. * If the F argument is SQLITE_XFER, then ownership of the content * in the dynamic is transferred to the SQL function (via a pointer copy * rather than a string copy) and the dynamic string is reset to an * empty string. The SQLITE_FINISH value for F works like SQLITE_RESET * except that it also invokes the [sqlite3_str_free(S)] destructor * on the dynamic string object.

  **Call shape [`sqlite3_result_str`](../../docs/core_catalog/bindings/db.lm2#L26758):**

  ```lm2
  db\sql\sqlite3\result_str(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93993)

  Source: [sqlite3.c:93973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93973) · [sqlite3.h:8896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8896)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_60e6226144e2e614).

  **Further reading:** [DevDocs: sqlite3_result_str](https://devdocs.io/sqlite/c3ref/result_str) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_str](https://www.sqlite.org/c3ref/result_str.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_subtype`](../../docs/core_catalog/bindings/db.lm2#L26811)

  * CAPI3REF: Setting The Subtype Of An SQL Function * METHOD: sqlite3_context * * The sqlite3_result_subtype(C,T) function causes the subtype of * the result from the [application-defined SQL function] with * [sqlite3_context] C to be the value T. Only the lower 8 bits * of the subtype T are preserved in current versions of SQLite; * higher order bits are discarded. * The number of subtype bytes preserved by SQLite might increase * in future releases of SQLite. * * Every [application-defined SQL function] that invokes this interface * should include the [SQLITE_RESULT_SUBTYPE] property in its * text encoding argument when the SQL function is * [sqlite3_create_function|registered]. If the [SQLITE_RESULT_SUBTYPE] * property is omitted from the function that invokes sqlite3_result_subtype(), * then in some cases the sqlite3_result_subtype() might fail to set * the result subtype. * * If SQLite is compiled with -DSQLITE_STRICT_SUBTYPE=1, then any * SQL function that invokes the sqlite3_result_subtype() interface * and that does not have the SQLITE_RESULT_SUBTYPE property will raise * an error. Future versions of SQLite might enable -DSQLITE_STRICT_SUBTYPE=1 * by default.

  **Call shape [`sqlite3_result_subtype`](../../docs/core_catalog/bindings/db.lm2#L26811):**

  ```lm2
  db\sql\sqlite3\result_subtype(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93805)

  Source: [sqlite3.h:6660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6660) · [sqlite3.h:6686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6686)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3c72d569345577f0).

  **Further reading:** [DevDocs: sqlite3_result_subtype](https://devdocs.io/sqlite/c3ref/result_subtype) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_subtype](https://www.sqlite.org/c3ref/result_subtype.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text`](../../docs/core_catalog/bindings/db.lm2#L26515)

  **Call shape [`sqlite3_result_text`](../../docs/core_catalog/bindings/db.lm2#L26515):**

  ```lm2
  db\sql\sqlite3\result_text(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93827)

  Source: [sqlite3.h:6648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6648) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5993a485730327d5).

  **Further reading:** [DevDocs: sqlite3_result_text](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_text](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16`](../../docs/core_catalog/bindings/db.lm2#L26583)

  **Call shape [`sqlite3_result_text16`](../../docs/core_catalog/bindings/db.lm2#L26583):**

  ```lm2
  db\sql\sqlite3\result_text16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93869)

  Source: [sqlite3.h:6651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6651) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b6044a90577f927a).

  **Further reading:** [DevDocs: sqlite3_result_text16](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_text16](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16be`](../../docs/core_catalog/bindings/db.lm2#L26599)

  **Call shape [`sqlite3_result_text16be`](../../docs/core_catalog/bindings/db.lm2#L26599):**

  ```lm2
  db\sql\sqlite3\result_text16be(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93878)

  Source: [sqlite3.h:6653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6653) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8bfd08efd7f91f57).

  **Further reading:** [DevDocs: sqlite3_result_text16be](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_text16be](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16le`](../../docs/core_catalog/bindings/db.lm2#L26615)

  **Call shape [`sqlite3_result_text16le`](../../docs/core_catalog/bindings/db.lm2#L26615):**

  ```lm2
  db\sql\sqlite3\result_text16le(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93887)

  Source: [sqlite3.h:6652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6652) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_26242570c46250e7).

  **Further reading:** [DevDocs: sqlite3_result_text16le](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_text16le](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text64`](../../docs/core_catalog/bindings/db.lm2#L26533)

  **Call shape [`sqlite3_result_text64`](../../docs/core_catalog/bindings/db.lm2#L26533):**

  ```lm2
  db\sql\sqlite3\result_text64(input_arg1 input_z input_n input_arg4 input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93842)

  Source: [sqlite3.h:6649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6649) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ed09d4166cbbe12d).

  **Further reading:** [DevDocs: sqlite3_result_text64](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_text64](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_value`](../../docs/core_catalog/bindings/db.lm2#L26771)

  **Call shape [`sqlite3_result_value`](../../docs/core_catalog/bindings/db.lm2#L26771):**

  ```lm2
  db\sql\sqlite3\result_value(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93897)

  Source: [sqlite3.h:6654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6654) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_75620c0757c9efb1).

  **Further reading:** [DevDocs: sqlite3_result_value](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_value](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L26705)

  **Call shape [`sqlite3_result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L26705):**

  ```lm2
  db\sql\sqlite3\result_zeroblob(input_arg1 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93915)

  Source: [sqlite3.h:6656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6656) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_54f85e86632c5950).

  **Further reading:** [DevDocs: sqlite3_result_zeroblob](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_zeroblob](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L26796)

  **Call shape [`sqlite3_result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L26796):**

  ```lm2
  db\sql\sqlite3\result_zeroblob64(input_arg1 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:93918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-93918)

  Source: [sqlite3.h:6657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6657) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_85a128e7395bffbf).

  **Further reading:** [DevDocs: sqlite3_result_zeroblob64](https://devdocs.io/sqlite/c3ref/result_blob) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_result_zeroblob64](https://www.sqlite.org/c3ref/result_blob.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

### Query-result objects

| Arguments | Meaning and use |
| --- | --- |
| `conn` | The open database connection on which the operation runs. |
| `driver` | Driver selects the APR SQL implementation; pool controls the lifetime of newly created APR objects. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | A result object and cell coordinates; libpq row/column indices are 0-based. A name selects a column; value/len supplies a value when constructing a result. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Result status/flags, a copy source and diagnostic settings. Proc/data sets a server-message callback and its state. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L24319)

  **Call shape [`PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L24319):**

  ```lm2
  db\sql\postgresql_libpq\PQbinaryTuples(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3528)

  Source: [libpq-fe.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_f8a2286951973cb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQbinaryTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQclear`](../../docs/core_catalog/bindings/db.lm2#L24111)

  Delete a PGresult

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

  **Call shape [`PQclear`](../../docs/core_catalog/bindings/db.lm2#L24111):**

  ```lm2
  db\sql\postgresql_libpq\PQclear(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-727)

  Source: [fe-exec.c:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L722) · [libpq-fe.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L622)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_90fbffab2fd99ea4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQclear](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L24095)

  **Call shape [`PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L24095):**

  ```lm2
  db\sql\postgresql_libpq\PQcmdStatus(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3783)

  Source: [libpq-fe.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_e34dd28f18bfbe2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcmdStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L24102)

  PQcmdTuples - If the last command was INSERT/UPDATE/DELETE/MERGE/MOVE/FETCH/COPY, return a string containing the number of inserted/affected tuples. If not, return "".

  **Call shape [`PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L24102):**

  ```lm2
  db\sql\postgresql_libpq\PQcmdTuples(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3853)

  Source: [fe-exec.c:3844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3844) · [libpq-fe.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7847128c5218b21a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcmdTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L23656)

  PQcopyResult

  **Call shape [`PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L23656):**

  ```lm2
  db\sql\postgresql_libpq\PQcopyResult(input_src input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-319)

  Source: [fe-exec.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L294) · [libpq-fe.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L637)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_22661bdf1b8e0445).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQcopyResult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/db.lm2#L23591)

  **Call shape [`PQfformat`](../../docs/core_catalog/bindings/db.lm2#L23591):**

  ```lm2
  db\sql\postgresql_libpq\PQfformat(input_res input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3739)

  Source: [libpq-fe.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a917453df7ad9830).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfformat](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L23331)

  Fires RESULTCREATE events for an application-created PGresult.

  **Call shape [`PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L23331):**

  ```lm2
  db\sql\postgresql_libpq\PQfireResultCreateEvents(input_conn input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libpq-events.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-185)

  Source: [libpq-events.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L179) · [libpq-events.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_52ce87fc84ba364c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfireResultCreateEvents](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/db.lm2#L23597)

  **Call shape [`PQfmod`](../../docs/core_catalog/bindings/db.lm2#L23597):**

  ```lm2
  db\sql\postgresql_libpq\PQfmod(input_res input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3772)

  Source: [libpq-fe.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_10e0f223877bcad8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfmod](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfname`](../../docs/core_catalog/bindings/db.lm2#L23621)

  returns NULL if the field_num is invalid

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

  **Call shape [`PQfname`](../../docs/core_catalog/bindings/db.lm2#L23621):**

  ```lm2
  db\sql\postgresql_libpq\PQfname(input_res input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3598)

  Source: [fe-exec.c:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3594) · [libpq-fe.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_19121871f8b2c522).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfname](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L23562)

  PQfnumber: find column number given column name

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

  **Call shape [`PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L23562):**

  ```lm2
  db\sql\postgresql_libpq\PQfnumber(input_res input_field_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3620)

  Source: [fe-exec.c:3608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3608) · [libpq-fe.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_4678cef32a8d0a90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfnumber](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/db.lm2#L23603)

  **Call shape [`PQfsize`](../../docs/core_catalog/bindings/db.lm2#L23603):**

  ```lm2
  db\sql\postgresql_libpq\PQfsize(input_res input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3761)

  Source: [libpq-fe.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L598)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_60d272bf93404955).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQfsize](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftype`](../../docs/core_catalog/bindings/db.lm2#L23580)

  **Call shape [`PQftype`](../../docs/core_catalog/bindings/db.lm2#L23580):**

  ```lm2
  db\sql\postgresql_libpq\PQftype(input_res input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3750)

  Source: [libpq-fe.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_14b0434ee9d70c48).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQftype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L23671)

  PQgetisnull: returns the null status of a field value.

  **Call shape [`PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L23671):**

  ```lm2
  db\sql\postgresql_libpq\PQgetisnull(input_res input_tup_num input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3932)

  Source: [fe-exec.c:3928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3928) · [libpq-fe.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L606)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_90da7a1ea658bc17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetisnull](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L23679)

  PQgetlength: returns the actual length of a field value in bytes.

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

  **Call shape [`PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L23679):**

  ```lm2
  db\sql\postgresql_libpq\PQgetlength(input_res input_tup_num input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3918)

  Source: [fe-exec.c:3914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3914) · [libpq-fe.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7901027b43865f89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetlength](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L23693)

  PQgetvalue: return the value of field 'field_num' of row 'tup_num'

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

  **Call shape [`PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L23693):**

  ```lm2
  db\sql\postgresql_libpq\PQgetvalue(input_res input_tup_num input_field_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3907)

  Source: [fe-exec.c:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3902) · [libpq-fe.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_71f5881f91148b30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetvalue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L22546)

  Create and manipulate PGresults

  **Call shape [`PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L22546):**

  ```lm2
  db\sql\postgresql_libpq\PQmakeEmptyPGresult(input_conn input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-160)

  Source: [fe-exec.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L149) · [libpq-fe.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L635)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_5efa0868403e3496).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQmakeEmptyPGresult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/db.lm2#L24324)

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

  **Call shape [`PQnfields`](../../docs/core_catalog/bindings/db.lm2#L24324):**

  ```lm2
  db\sql\postgresql_libpq\PQnfields(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3520)

  Source: [libpq-fe.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L590) · [testlibpq.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_8d25bcfd3a33d199).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQnfields](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/db.lm2#L24335)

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

  **Call shape [`PQntuples`](../../docs/core_catalog/bindings/db.lm2#L24335):**

  ```lm2
  db\sql\postgresql_libpq\PQntuples(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3512)

  Source: [libpq-fe.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L589) · [testlibpq.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_71abeabd8e94a5cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQntuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L23466)

  pqResultAlloc - exported routine to allocate local storage in a PGresult.

  **Call shape [`PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L23466):**

  ```lm2
  db\sql\postgresql_libpq\PQresultAlloc(input_res input_nBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-544)

  Source: [fe-exec.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L537) · [libpq-fe.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_6599626b902f959a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultAlloc](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L23632)

  **Call shape [`PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L23632):**

  ```lm2
  db\sql\postgresql_libpq\PQresultErrorField(input_res input_fieldcode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3497)

  Source: [libpq-fe.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_086dd6fd63d07323).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultErrorField](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24350)

  **Call shape [`PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24350):**

  ```lm2
  db\sql\postgresql_libpq\PQresultErrorMessage(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3458)

  Source: [libpq-fe.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_d426753168b4a60d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23535)

  Gets the PGresult instance data for the provided proc.

  **Call shape [`PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23535):**

  ```lm2
  db\sql\postgresql_libpq\PQresultInstanceData(input_result input_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libpq-events.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-165)

  Source: [libpq-events.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L161) · [libpq-events.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_f33a274741a4c5ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L24360)

  PQresultMemorySize - Returns total space allocated for the PGresult.

  **Call shape [`PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L24360):**

  ```lm2
  db\sql\postgresql_libpq\PQresultMemorySize(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-669)

  Source: [fe-exec.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L664) · [libpq-fe.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_0c74532658c20014).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultMemorySize](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23417)

  Sets the PGresult instance data for the provided proc to data.

  **Call shape [`PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23417):**

  ```lm2
  db\sql\postgresql_libpq\PQresultSetInstanceData(input_result input_proc input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libpq-events.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=en#line-142)

  Source: [libpq-events.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L137) · [libpq-events.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_25ba80f8b21d591c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultSetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L24300)

  Accessor functions for PGresult objects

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

  **Call shape [`PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L24300):**

  ```lm2
  db\sql\postgresql_libpq\PQresultStatus(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3442)

  Source: [fe-exec.c:3439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3439) · [libpq-fe.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7caee68362a66b3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L23549)

  **Call shape [`PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L23549):**

  ```lm2
  db\sql\postgresql_libpq\PQresultVerboseErrorMessage(input_res input_verbosity input_show_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3466)

  Source: [libpq-fe.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_db30008ed106c43f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQresultVerboseErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L23438)

  Sets the value for a tuple field. The tup_num must be less than or equal to PQntuples(res). If it is equal, a new tuple is created and added to the result. Returns a non-zero value for success and zero for failure. (On failure, we report the specific problem via pqInternalNotice.)

  **Call shape [`PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L23438):**

  ```lm2
  db\sql\postgresql_libpq\PQsetvalue(input_res input_tup_num input_field_num input_value input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-453)

  Source: [fe-exec.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L445) · [libpq-fe.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a60a9700a3175403).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetvalue](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L21492)

  apr_dbd_datum_get: get a binary entry from a row

  **Result:** APR_SUCCESS on success, APR_ENOENT if data is NULL or APR_EGENERAL

  **Call shape [`apr_dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L21492):**

  ```lm2
  db\sql\apr_util\dbd_datum_get(input_driver input_row input_col input_type input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-568)

  Source: [apr_dbd.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L530) · [apr_dbd.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cd8bef857be86de5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L21432)

  apr_dbd_num_cols: get the number of columns in a results set

  **Result:** number of columns

  **Call shape [`apr_dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L21432):**

  ```lm2
  db\sql\apr_util\dbd_num_cols(input_driver input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-322)

  Source: [apr_dbd.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L290) · [apr_dbd.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_82aed1ebad0c77a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L21440)

  apr_dbd_num_tuples: get the number of rows in a results set of a synchronous select

  **Result:** number of rows, or -1 if the results are asynchronous

  **Call shape [`apr_dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L21440):**

  ```lm2
  db\sql\apr_util\dbd_num_tuples(input_driver input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_dbd.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-328)

  Source: [apr_dbd.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L299) · [apr_dbd.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d5a16780e10b13f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Receiving and delivering results

| Arguments | Meaning and use |
| --- | --- |
| `conn`, `db` | The open database connection on which the operation runs. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | An iterator, session or changeset for transferring changes. Streaming xInput/xOutput reads/writes chunks through their contexts; xFilter/xConflict handles tables and conflicts. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | Database, table, column and rowid select a blob; ppBlob receives its handle. Buffer/length and iOffset define a transfer range; ppValue receives a changeset value. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | When producing a changeset, patchset or rebase data, pp*/pn* pairs return a buffer and its byte size. Release the buffer with sqlite3_free. In sqlite3changeset_fk_conflicts, pnOut receives the number of foreign-key violations. |
| `pp` | In sqlite3changeset_start*, pp receives a changeset iterator; pass it to sqlite3changeset_finalize after traversal. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L23739)

  **Call shape [`PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L23739):**

  ```lm2
  db\sql\postgresql_libpq\PQgetAuthDataHook()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [fe-auth.c:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=en#line-1591)

  Source: [libpq-fe.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L816)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_264f89bca91ebd31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L24023)

  request a cancel structure

  **Call shape [`PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L24023):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCancel(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-cancel.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=en#line-368)

  Source: [fe-cancel.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L358) · [libpq-fe.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_a1ffc3e6b9f7ebc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L23402)

  PQgetCopyData - read a row of data from the backend during COPY OUT or COPY BOTH

  **Call shape [`PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L23402):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCopyData(input_conn input_buffer input_async)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2833)

  Source: [fe-exec.c:2822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2822) · [libpq-fe.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_3454c7dc13dfc011).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-RECEIVE) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L23778)

  Get current time in the form PQsocketPoll wants

  **Call shape [`PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L23778):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCurrentTimeUSec()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [fe-misc.c:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=en#line-1379)

  Source: [fe-misc.c:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1372) · [libpq-fe.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7d4abc4afccf6035).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetCurrentTimeUSec](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L24054)

  PQgetResult Get the next PGresult produced by a query. Returns NULL if no query work remains or an error has occurred (e.g. out of memory).

  **Call shape [`PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L24054):**

  ```lm2
  db\sql\postgresql_libpq\PQgetResult(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2079)

  Source: [fe-exec.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2067) · [libpq-fe.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_9b5cc8aa80d5d156).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetResult](https://www.postgresql.org/docs/18/libpq-async.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23748)

  Dummy versions of OpenSSL key password hook functions, when built without OpenSSL.

  **Call shape [`PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23748):**

  ```lm2
  db\sql\postgresql_libpq\PQgetSSLKeyPassHook_OpenSSL()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [fe-secure-openssl.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1954) · [fe-secure.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-485)

  Source: [fe-secure.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L478) · [libpq-fe.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L829)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1387c16ef3c109e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L24006)

  Returns GSSAPI context if GSSAPI is in use

  **Call shape [`PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L24006):**

  ```lm2
  db\sql\postgresql_libpq\PQgetgssctx(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [fe-secure-gssapi.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=en#line-766) · [fe-secure.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-507)

  Source: [libpq-fe.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L443) · [libpq-fe.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7e52e6cdc3070775).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/db.lm2#L23387)

  Deprecated routines for copy in/out

  **Result:** EOF if error (eg, invalid arguments are given)
  0 if EOL is reached (i.e., \n has been read)
  (this is required for backward-compatibility -- this
  routine used to always return EOF or 0, assuming that
  the line ended within `length` bytes.)
  1 in other cases (i.e., the buffer was filled before \n is reached)

  **Call shape [`PQgetline`](../../docs/core_catalog/bindings/db.lm2#L23387):**

  ```lm2
  db\sql\postgresql_libpq\PQgetline(input_conn input_buffer input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2871)

  Source: [fe-exec.c:2847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2847) · [libpq-fe.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1b0657429fc20bba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L23370)

  PQgetlineAsync - gets a COPY data row without blocking.

  **Result:** -1    if the end-of-copy-data marker has been recognized
  0	   if no data is available
  >0    the number of bytes returned.

  The data returned will not extend beyond a data-row boundary.  If possible
  a whole row will be returned at one time.  But if the buffer offered by
  the caller is too small to hold a row sent by the backend, then a partial
  data row will be returned.  In text mode this can be detected by testing
  whether the last returned byte is '\n' or not.

  The returned data is *not* null-terminated.

  **Call shape [`PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L23370):**

  ```lm2
  db\sql\postgresql_libpq\PQgetlineAsync(input_conn input_buffer input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-2918)

  Source: [fe-exec.c:2886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2886) · [libpq-fe.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_d9e4b02283e316a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetlineAsync](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L24013)

  Get the OpenSSL structure associated with a connection. Returns NULL for unencrypted connections or if any other TLS library is in use.

  **Call shape [`PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L24013):**

  ```lm2
  db\sql\postgresql_libpq\PQgetssl(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [fe-secure-openssl.c:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=en#line-1658) · [fe-secure.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=en#line-452)

  Source: [libpq-fe.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L430) · [libpq-fe.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_65f9a6d1b0e37570).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQgetssl](https://www.postgresql.org/docs/18/libpq-status.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L24345)

  old and ugly

  **Call shape [`PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L24345):**

  ```lm2
  db\sql\postgresql_libpq\PQoidStatus(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3796)

  Source: [fe-exec.c:3790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3790) · [libpq-fe.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_b9e0d4879b63ac42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoidStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L24310)

  new and improved

  **Call shape [`PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L24310):**

  ```lm2
  db\sql\postgresql_libpq\PQoidValue(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:3824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-3824)

  Source: [fe-exec.c:3818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3818) · [libpq-fe.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_1b8dba7f43977f57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQoidValue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L23130)

  Select chunked results processing mode

  **Call shape [`PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L23130):**

  ```lm2
  db\sql\postgresql_libpq\PQsetChunkedRowsMode(input_conn input_chunkSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1982)

  Source: [fe-exec.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1978) · [libpq-fe.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_27d2dc7177d1c7fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetChunkedRowsMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L23453)

  PQsetResultAttrs

  **Call shape [`PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L23453):**

  ```lm2
  db\sql\postgresql_libpq\PQsetResultAttrs(input_res input_numAttributes input_attDescs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-250)

  Source: [fe-exec.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L240) · [libpq-fe.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L638)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7d50885762e6316c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetResultAttrs](https://www.postgresql.org/docs/18/libpq-misc.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L23990)

  Select row-by-row processing mode

  **Call shape [`PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L23990):**

  ```lm2
  db\sql\postgresql_libpq\PQsetSingleRowMode(input_conn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fe-exec.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=en#line-1965)

  Source: [fe-exec.c:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1961) · [libpq-fe.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_08731f9fe29d51bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) · [Documentation: PQsetSingleRowMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Repository: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L29045)

  * CAPI3REF: Return The Size Of An Open BLOB * METHOD: sqlite3_blob * * ^Returns the size in bytes of the BLOB accessible via the * successfully opened [BLOB handle] in its only argument. ^The * incremental blob I/O routines can only read or overwrite existing * blob content; they cannot change the size of a blob. * * This routine only works on a [BLOB handle] which has been created * by a prior successful call to [sqlite3_blob_open()] and which has not * been closed by [sqlite3_blob_close()]. Passing any other pointer in * to this routine results in undefined and probably undesirable behavior.

  **Call shape [`sqlite3_blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L29045):**

  ```lm2
  db\sql\sqlite3\blob_bytes(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:106341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-106341)

  Source: [sqlite3.c:106335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106335) · [sqlite3.h:8278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d1176af1cb7e4ccb).

  **Further reading:** [DevDocs: sqlite3_blob_bytes](https://devdocs.io/sqlite/c3ref/blob_bytes) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_blob_bytes](https://www.sqlite.org/c3ref/blob_bytes.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_close`](../../docs/core_catalog/bindings/db.lm2#L29053)

  * CAPI3REF: Close A BLOB Handle * DESTRUCTOR: sqlite3_blob * * ^This function closes an open [BLOB handle]. ^(The BLOB handle is closed * unconditionally. Even if this routine returns an error code, the * handle is still closed.)^ * * ^If the blob handle being closed was opened for read-write access, and if * the database is in auto-commit mode and there are no other open read-write * blob handles or active write statements, the current transaction is * committed. ^If an error occurs while committing the transaction, an error * code is returned and the transaction rolled back. * * Calling this function with an argument that is not a NULL pointer or an * open blob handle results in undefined behavior. ^Calling this routine * with a null pointer (such as would be returned by a failed call to * [sqlite3_blob_open()]) is a harmless no-op. ^Otherwise, if this function * is passed a valid open blob handle, the values returned by the * sqlite3_errcode() and sqlite3_errmsg() functions are set before returning.

  **Call shape [`sqlite3_blob_close`](../../docs/core_catalog/bindings/db.lm2#L29053):**

  ```lm2
  db\sql\sqlite3\blob_close(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:106213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-106213)

  Source: [sqlite3.c:106209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106209) · [sqlite3.h:8255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8255)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_6b6977c05caba9d1).

  **Further reading:** [DevDocs: sqlite3_blob_close](https://devdocs.io/sqlite/c3ref/blob_close) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_blob_close](https://www.sqlite.org/c3ref/blob_close.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_open`](../../docs/core_catalog/bindings/db.lm2#L25858)

  * CAPI3REF: Open A BLOB For Incremental I/O * METHOD: sqlite3 * CONSTRUCTOR: sqlite3_blob * * ^(This interfaces opens a [BLOB handle | handle] to the BLOB located * in row iRow, column zColumn, table zTable in database zDb; * in other words, the same BLOB that would be selected by: * * * SELECT zColumn FROM zDb.zTable WHERE [rowid] = iRow; * )^ * * ^(Parameter zDb is not the filename that contains the database, but * rather the symbolic name of the database. For attached databases, this is * the name that appears after the AS keyword in the [ATTACH] statement. * For the main database file, the database name is "main". For TEMP * tables, the database name is "temp".)^ * * ^If the flags parameter is non-zero, then the BLOB is opened for read * and write access. ^If the flags parameter is zero, the BLOB is opened for * read-only access. * * ^(On success, [SQLITE_OK] is returned and the new [BLOB handle] is stored * in *ppBlob. Otherwise an [error code] is returned and, unless the error * code is SQLITE_MISUSE, *ppBlob is set to NULL.)^ ^This means that, provided * the API is not misused, it is always safe to call [sqlite3_blob_close()] * on *ppBlob after this function returns. * * This function fails with SQLITE_ERROR if any of the following are true: * <ul> * <li> ^(Database zDb does not exist)^, * <li> ^(Table zTable does not exist within database zDb)^, * <li> ^(Table zTable is a WITHOUT ROWID table)^, * <li> ^(Column zColumn does not exist)^, * <li> ^(Row iRow is not present in the table)^, * <li> ^(The specified column of row iRow contains a value that is not * a TEXT or BLOB value)^, * <li> ^(Column zColumn is part of an index, PRIMARY KEY or UNIQUE * constraint and the blob is being opened for read/write access)^, * <li> ^([foreign key constraints | Foreign key constraints] are enabled, * column zColumn is part of a [child key] definition and the blob is * being opened for read/write access)^. * </ul> * * ^Unless it returns SQLITE_MISUSE, this function sets the * [database connection] error code and message accessible via * [sqlite3_errcode()] and [sqlite3_errmsg()] and related functions. * * A BLOB referenced by sqlite3_blob_open() may be read using the * [sqlite3_blob_read()] interface and modified by using * [sqlite3_blob_write()]. The [BLOB handle] can be moved to a * different row of the same table using the [sqlite3_blob_reopen()] * interface. However, the column, table, or database of a [BLOB handle] * cannot be changed after the [BLOB handle] is opened. * * ^(If the row that a BLOB handle points to is modified by an * [UPDATE], [DELETE], or by [ON CONFLICT] side-effects * then the BLOB handle is marked as "expired". * This is true if any column of the row is changed, even a column * other than the one the BLOB handle is open on.)^ * ^Calls to [sqlite3_blob_read()] and [sqlite3_blob_write()] for * an expired BLOB handle fail with a return code of [SQLITE_ABORT]. * ^(Changes written into a BLOB prior to the BLOB expiring are not * rolled back by the expiration of the BLOB. Such changes will eventually * commit if the transaction continues to completion.)^ * * ^Use the [sqlite3_blob_bytes()] interface to determine the size of * the opened blob. ^The size of a blob may not be changed by this * interface. Use the [UPDATE] SQL command to change the size of a * blob. * * ^The [sqlite3_bind_zeroblob()] and [sqlite3_result_zeroblob()] interfaces * and the built-in [zeroblob] SQL function may be used to create a * zero-filled blob to read or write using the incremental-blob interface. * * To avoid a resource leak, every open [BLOB handle] should eventually * be released by a call to [sqlite3_blob_close()]. * * See also: [sqlite3_blob_close()], * [sqlite3_blob_reopen()], [sqlite3_blob_read()], * [sqlite3_blob_bytes()], [sqlite3_blob_write()].

  **Call shape [`sqlite3_blob_open`](../../docs/core_catalog/bindings/db.lm2#L25858):**

  ```lm2
  db\sql\sqlite3\blob_open(input_arg1 input_zDb input_zTable input_zColumn input_iRow input_flags input_ppBlob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:105974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-105974)

  Source: [sqlite3.h:8137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8137) · [sqlite3.h:8220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8220)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_26bbe51009b5a8bb).

  **Further reading:** [DevDocs: sqlite3_blob_open](https://devdocs.io/sqlite/c3ref/blob_open) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_blob_open](https://www.sqlite.org/c3ref/blob_open.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_read`](../../docs/core_catalog/bindings/db.lm2#L25330)

  * CAPI3REF: Read Data From A BLOB Incrementally * METHOD: sqlite3_blob * * ^(This function is used to read data from an open [BLOB handle] into a * caller-supplied buffer. N bytes of data are copied into buffer Z * from the open BLOB, starting at offset iOffset.)^ * * ^If offset iOffset is less than N bytes from the end of the BLOB, * [SQLITE_ERROR] is returned and no data is read. ^If N or iOffset is * less than zero, [SQLITE_ERROR] is returned and no data is read. * ^The size of the blob (and hence the maximum value of N+iOffset) * can be determined using the [sqlite3_blob_bytes()] interface. * * ^An attempt to read from an expired [BLOB handle] fails with an * error code of [SQLITE_ABORT]. * * ^(On success, sqlite3_blob_read() returns SQLITE_OK. * Otherwise, an [error code] or an [extended error code] is returned.)^ * * This routine only works on a [BLOB handle] which has been created * by a prior successful call to [sqlite3_blob_open()] and which has not * been closed by [sqlite3_blob_close()]. Passing any other pointer in * to this routine results in undefined and probably undesirable behavior. * * See also: [sqlite3_blob_write()].

  **Call shape [`sqlite3_blob_read`](../../docs/core_catalog/bindings/db.lm2#L25330):**

  ```lm2
  db\sql\sqlite3\blob_read(input_arg1 input_Z input_N input_iOffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:106324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-106324)

  Source: [sqlite3.c:106321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106321) · [sqlite3.h:8294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_01a859bea9f72ea4).

  **Further reading:** [DevDocs: sqlite3_blob_read](https://devdocs.io/sqlite/c3ref/blob_read) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_blob_read](https://www.sqlite.org/c3ref/blob_read.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L25346)

  * CAPI3REF: Move a BLOB Handle to a New Row * METHOD: sqlite3_blob * * ^This function is used to move an existing [BLOB handle] so that it points * to a different row of the same database table. ^The new row is identified * by the rowid value passed as the second argument. Only the row can be * changed. ^The database, table and column on which the blob handle is open * remain the same. Moving an existing [BLOB handle] to a new row is * faster than closing the existing handle and opening a new one. * * ^(The new row must meet the same criteria as for [sqlite3_blob_open()] - * it must exist and there must be either a blob or text value stored in * the nominated column.)^ ^If the new row is not present in the table, or if * it does not contain a blob or text value, or if another error occurs, an * SQLite error code is returned and the blob handle is considered aborted. * ^All subsequent calls to [sqlite3_blob_read()], [sqlite3_blob_write()] or * [sqlite3_blob_reopen()] on an aborted blob handle immediately return * SQLITE_ABORT. ^Calling [sqlite3_blob_bytes()] on an aborted blob handle * always returns zero. * * ^This function sets the database handle error code and message.

  **Call shape [`sqlite3_blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L25346):**

  ```lm2
  db\sql\sqlite3\blob_reopen(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:106356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-106356)

  Source: [sqlite3.c:106346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106346) · [sqlite3.h:8230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8230)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_880ee2c404ece78f).

  **Further reading:** [DevDocs: sqlite3_blob_reopen](https://devdocs.io/sqlite/c3ref/blob_reopen) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_blob_reopen](https://www.sqlite.org/c3ref/blob_reopen.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_write`](../../docs/core_catalog/bindings/db.lm2#L25310)

  * CAPI3REF: Write Data Into A BLOB Incrementally * METHOD: sqlite3_blob * * ^(This function is used to write data into an open [BLOB handle] from a * caller-supplied buffer. N bytes of data are copied from the buffer Z * into the open BLOB, starting at offset iOffset.)^ * * ^(On success, sqlite3_blob_write() returns SQLITE_OK. * Otherwise, an [error code] or an [extended error code] is returned.)^ * ^Unless SQLITE_MISUSE is returned, this function sets the * [database connection] error code and message accessible via * [sqlite3_errcode()] and [sqlite3_errmsg()] and related functions. * * ^If the [BLOB handle] passed as the first argument was not opened for * writing (the flags parameter to [sqlite3_blob_open()] was zero), * this function returns [SQLITE_READONLY]. * * This function may only modify the contents of the BLOB; it is * not possible to increase the size of a BLOB using this API. * ^If offset iOffset is less than N bytes from the end of the BLOB, * [SQLITE_ERROR] is returned and no data is written. The size of the * BLOB (and hence the maximum value of N+iOffset) can be determined * using the [sqlite3_blob_bytes()] interface. ^If N or iOffset are less * than zero [SQLITE_ERROR] is returned and no data is written. * * ^An attempt to write to an expired [BLOB handle] fails with an * error code of [SQLITE_ABORT]. ^Writes to the BLOB that occurred * before the [BLOB handle] expired are not rolled back by the * expiration of the handle, though of course those changes might * have been overwritten by the statement that expired the BLOB handle * or by other independent statements. * * This routine only works on a [BLOB handle] which has been created * by a prior successful call to [sqlite3_blob_open()] and which has not * been closed by [sqlite3_blob_close()]. Passing any other pointer in * to this routine results in undefined and probably undesirable behavior. * * See also: [sqlite3_blob_read()].

  **Call shape [`sqlite3_blob_write`](../../docs/core_catalog/bindings/db.lm2#L25310):**

  ```lm2
  db\sql\sqlite3\blob_write(input_arg1 input_z input_n input_iOffset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:106331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-106331)

  Source: [sqlite3.c:106328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106328) · [sqlite3.h:8323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8323)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_415e9e9544fde71e).

  **Further reading:** [DevDocs: sqlite3_blob_write](https://devdocs.io/sqlite/c3ref/blob_write) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_blob_write](https://www.sqlite.org/c3ref/blob_write.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\changes`](../../docs/core_catalog/bindings/db.lm2#L28808)

  * CAPI3REF: Count The Number Of Rows Modified * METHOD: sqlite3 * * ^These functions return the number of rows modified, inserted or * deleted by the most recently completed INSERT, UPDATE or DELETE * statement on the database connection specified by the only parameter. * The two functions are identical except for the type of the return value * and that if the number of rows modified by the most recent INSERT, UPDATE, * or DELETE is greater than the maximum value supported by type "int", then * the return value of sqlite3_changes() is undefined. ^Executing any other * type of SQL statement does not modify the value returned by these functions. * For the purposes of this interface, a CREATE TABLE AS SELECT statement * does not count as an INSERT, UPDATE or DELETE statement and hence the rows * added to the new table by the CREATE TABLE AS SELECT statement are not * counted. * * ^Only changes made directly by the INSERT, UPDATE or DELETE statement are * considered - auxiliary changes caused by [CREATE TRIGGER | triggers], * [foreign key actions] or [REPLACE] constraint resolution are not counted. * * Changes to a view that are intercepted by * [INSTEAD OF trigger | INSTEAD OF triggers] are not counted. ^The value * returned by sqlite3_changes() immediately after an INSERT, UPDATE or * DELETE statement run on a view is always zero. Only changes made to real * tables are counted. * * Things are more complicated if the sqlite3_changes() function is * executed while a trigger program is running. This may happen if the * program uses the [changes() SQL function], or if some other callback * function invokes sqlite3_changes() directly. Essentially: * * <ul> * <li> ^(Before entering a trigger program the value returned by * sqlite3_changes() function is saved. After the trigger program * has finished, the original value is restored.)^ * * <li> ^(Within a trigger program each INSERT, UPDATE and DELETE * statement sets the value returned by sqlite3_changes() * upon completion as normal. Of course, this value will not include * any changes performed by sub-triggers, as the sqlite3_changes() * value will be saved and restored after each sub-trigger has run.)^ * </ul> * * ^This means that if the changes() SQL function (or similar) is used * by the first INSERT, UPDATE or DELETE statement within a trigger, it * returns the value as set when the calling statement began executing. * ^If it is used by the second or subsequent such statement within a trigger * program, the value returned reflects the number of rows modified by the * previous INSERT, UPDATE or DELETE statement within the same trigger. * * If a separate thread makes changes on the same database connection * while [sqlite3_changes()] is running then the value returned * is unpredictable and not meaningful. * * See also: * <ul> * <li> the [sqlite3_total_changes()] interface * <li> the [count_changes pragma] * <li> the [changes() SQL function] * <li> the [data_version pragma] * </ul>

  **Call shape [`sqlite3_changes`](../../docs/core_catalog/bindings/db.lm2#L28808):**

  ```lm2
  db\sql\sqlite3\changes(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:189530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189530)

  Source: [sqlite3.h:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2807) · [sqlite3.h:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2870)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4665cd5c4b862c8b).

  **Further reading:** [DevDocs: sqlite3_changes](https://devdocs.io/sqlite/c3ref/changes) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_changes](https://www.sqlite.org/c3ref/changes.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\changes64`](../../docs/core_catalog/bindings/db.lm2#L28952)

  * Return the number of changes in the most recently executed DML * statement.

  **Call shape [`sqlite3_changes64`](../../docs/core_catalog/bindings/db.lm2#L28952):**

  ```lm2
  db\sql\sqlite3\changes64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:189517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189517)

  Source: [sqlite3.c:189513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189513) · [sqlite3.h:2871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2871)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_1a440178baf1549a).

  **Further reading:** [DevDocs: sqlite3_changes64](https://devdocs.io/sqlite/c3ref/changes) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_changes64](https://www.sqlite.org/c3ref/changes.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\data_count`](../../docs/core_catalog/bindings/db.lm2#L29447)

  * CAPI3REF: Number of columns in a result set * METHOD: sqlite3_stmt * * ^The sqlite3_data_count(P) interface returns the number of columns in the * current row of the result set of [prepared statement] P. * ^If prepared statement P does not have results ready to return * (via calls to the [sqlite3_column_int | sqlite3_column()] family of * interfaces) then sqlite3_data_count(P) returns 0. * ^The sqlite3_data_count(P) routine also returns 0 if P is a NULL pointer. * ^The sqlite3_data_count(P) routine returns 0 if the previous call to * [sqlite3_step](P) returned [SQLITE_DONE]. ^The sqlite3_data_count(P) * will return non-zero if previous call to [sqlite3_step](P) returned * [SQLITE_ROW], except in the case of the [PRAGMA incremental_vacuum] * where it always returns zero since each step of that multi-step * pragma returns 0 columns of data. * * See also: [sqlite3_column_count()]

  **Call shape [`sqlite3_data_count`](../../docs/core_catalog/bindings/db.lm2#L29447):**

  ```lm2
  db\sql\sqlite3\data_count(input_pStmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:94587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-94587)

  Source: [sqlite3.c:94583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94583) · [sqlite3.h:5363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a92a59cf42644af1).

  **Further reading:** [DevDocs: sqlite3_data_count](https://devdocs.io/sqlite/c3ref/data_count) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_data_count](https://www.sqlite.org/c3ref/data_count.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L26894)

  * CAPI3REF: Enable Or Disable Extended Result Codes * METHOD: sqlite3 * * ^The sqlite3_extended_result_codes() routine enables or disables the * [extended result codes] feature of SQLite. ^The extended result * codes are disabled by default for historical compatibility.

  **Call shape [`sqlite3_extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L26894):**

  ```lm2
  db\sql\sqlite3\extended_result_codes(input_arg1 input_onoff)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192562)

  Source: [sqlite3.c:192559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192559) · [sqlite3.h:2725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2725)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_42322fc334fe8ea4).

  **Further reading:** [DevDocs: sqlite3_extended_result_codes](https://devdocs.io/sqlite/c3ref/extended_result_codes) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_extended_result_codes](https://www.sqlite.org/c3ref/extended_result_codes.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L28962)

  * CAPI3REF: Last Insert Rowid * METHOD: sqlite3 * * ^Each entry in most SQLite tables (except for [WITHOUT ROWID] tables) * has a unique 64-bit signed * integer key called the [ROWID | "rowid"]. ^The rowid is always available * as an undeclared column named ROWID, OID, or _ROWID_ as long as those * names are not also used by explicitly declared columns. ^If * the table has a column of type [INTEGER PRIMARY KEY] then that column * is another alias for the rowid. * * ^The sqlite3_last_insert_rowid(D) interface usually returns the [rowid] of * the most recent successful [INSERT] into a rowid table or [virtual table] * on database connection D. ^Inserts into [WITHOUT ROWID] tables are not * recorded. ^If no successful [INSERT]s into rowid tables have ever occurred * on the database connection D, then sqlite3_last_insert_rowid(D) returns * zero. * * As well as being set automatically as rows are inserted into database * tables, the value returned by this function may be set explicitly by * [sqlite3_set_last_insert_rowid()] * * Some virtual table implementations may INSERT rows into rowid tables as * part of committing a transaction (e.g. to flush data accumulated in memory * to disk). In this case subsequent calls to this function return the rowid * associated with these internal INSERT operations, which leads to * unintuitive results. Virtual table implementations that do write to rowid * tables in this way can avoid this problem by restoring the original * rowid value using [sqlite3_set_last_insert_rowid()] before returning * control to the user. * * ^(If an [INSERT] occurs within a trigger then this routine will * return the [rowid] of the inserted row as long as the trigger is * running. Once the trigger program ends, the value returned * by this routine reverts to what it was before the trigger was fired.)^ * * ^An [INSERT] that fails due to a constraint violation is not a * successful [INSERT] and does not change the value returned by this * routine. ^Thus INSERT OR FAIL, INSERT OR IGNORE, INSERT OR ROLLBACK, * and INSERT OR ABORT make no changes to the return value of this * routine when their insertion fails. ^(When INSERT OR REPLACE * encounters a constraint violation, it does not fail. The * INSERT continues to completion after deleting rows that caused * the constraint problem so INSERT OR REPLACE will always change * the return value of this interface.)^ * * ^For the purposes of this routine, an [INSERT] is considered to * be successful even if it is subsequently rolled back. * * This function is accessible to SQL statements via the * [last_insert_rowid() SQL function]. * * If a separate thread performs a new [INSERT] on the same * database connection while the [sqlite3_last_insert_rowid()] * function is running and thus changes the last insert [rowid], * then the value returned by [sqlite3_last_insert_rowid()] is * unpredictable and might not equal either the old or the new * last insert [rowid].

  **Call shape [`sqlite3_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L28962):**

  ```lm2
  db\sql\sqlite3\last_insert_rowid(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:189484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189484)

  Source: [sqlite3.c:189481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189481) · [sqlite3.h:2735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2735)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_02f9f96f8b777502).

  **Further reading:** [DevDocs: sqlite3_last_insert_rowid](https://devdocs.io/sqlite/c3ref/last_insert_rowid) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_last_insert_rowid](https://www.sqlite.org/c3ref/last_insert_rowid.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L28868)

  * This function is designed to be called from within a pre-update callback * only.

  **Call shape [`sqlite3_preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L28868):**

  ```lm2
  db\sql\sqlite3\preupdate_blobwrite(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:95706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-95706)

  Source: [sqlite3.c:95702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95702) · [sqlite3.h:11004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11004)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ddfbf9f3d5b9cbc2).

  **Further reading:** [DevDocs: sqlite3_preupdate_blobwrite](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_preupdate_blobwrite](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L27508)

  * CAPI3REF: Set the Last Insert Rowid value. * METHOD: sqlite3 * * The sqlite3_set_last_insert_rowid(D, R) method allows the application to * set the value returned by calling sqlite3_last_insert_rowid(D) to R * without inserting a row into the database.

  **Call shape [`sqlite3_set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L27508):**

  ```lm2
  db\sql\sqlite3\set_last_insert_rowid(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:189501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189501)

  Source: [sqlite3.c:189498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189498) · [sqlite3.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2797)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_d88ef21591525e84).

  **Further reading:** [DevDocs: sqlite3_set_last_insert_rowid](https://devdocs.io/sqlite/c3ref/set_last_insert_rowid) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_set_last_insert_rowid](https://www.sqlite.org/c3ref/set_last_insert_rowid.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_value`](../../docs/core_catalog/bindings/db.lm2#L29539)

  Return the current value for p

  **Call shape [`sqlite3_str_value`](../../docs/core_catalog/bindings/db.lm2#L29539):**

  ```lm2
  db\sql\sqlite3\str_value(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:34125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-34125)

  Source: [sqlite3.c:34124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34124) · [sqlite3.h:9005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9005)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_cb53f788c683bfe2).

  **Further reading:** [DevDocs: sqlite3_str_value](https://devdocs.io/sqlite/c3ref/str_errcode) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_str_value](https://www.sqlite.org/c3ref/str_errcode.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L25831)

  * CAPI3REF: Extract Metadata About A Column Of A Table * METHOD: sqlite3 * * ^(The sqlite3_table_column_metadata(X,D,T,C,....) routine returns * information about column C of table T in database D * on [database connection] X.)^ ^The sqlite3_table_column_metadata() * interface returns SQLITE_OK and fills in the non-NULL pointers in * the final five arguments with appropriate values if the specified * column exists. ^The sqlite3_table_column_metadata() interface returns * SQLITE_ERROR if the specified column does not exist. * ^If the column-name parameter to sqlite3_table_column_metadata() is a * NULL pointer, then this routine simply checks for the existence of the * table and returns SQLITE_OK if the table exists and SQLITE_ERROR if it * does not. If the table name parameter T in a call to * sqlite3_table_column_metadata(X,D,T,C,...) is NULL then the result is * undefined behavior. * * ^The column is identified by the second, third and fourth parameters to * this function. ^(The second parameter is either the name of the database * (i.e. "main", "temp", or an attached database) containing the specified * table or NULL.)^ ^If it is NULL, then all attached databases are searched * for the table using the same algorithm used by the database engine to * resolve unqualified table references. * * ^The third and fourth parameters to this function are the table and column * name of the desired column, respectively. * * ^Metadata is returned by writing to the memory locations passed as the 5th * and subsequent parameters to this function. ^Any of these arguments may be * NULL, in which case the corresponding element of metadata is omitted. * * ^( * <table border="1"> * <tr><th> Parameter <th> Output Type <th> Description * * <tr><td> 5th <td> const char* <td> Data type * <tr><td> 6th <td> const char* <td> Name of default collation sequence * <tr><td> 7th <td> int <td> True if column has a NOT NULL constraint * <tr><td> 8th <td> int <td> True if column is part of the PRIMARY KEY * <tr><td> 9th <td> int <td> True if column is [AUTOINCREMENT] * </table> * )^ * * ^The memory pointed to by the character pointers returned for the * declaration type and collation sequence is valid until the next * call to any SQLite API function. * * ^If the specified table is actually a view, an [error code] is returned. * * ^If the specified column is "rowid", "oid" or "_rowid_" and the table * is not a [WITHOUT ROWID] table and an * [INTEGER PRIMARY KEY] column has been explicitly declared, then the output * parameters are set for the explicitly declared column. ^(If there is no * [INTEGER PRIMARY KEY] column, then the outputs * for the [rowid] are set as follows: * * * data type: "INTEGER" * collation sequence: "BINARY" * not null: 0 * primary key: 1 * auto increment: 0 * )^ * * ^This function causes all database schemas to be read from disk and * parsed, if that has not already been done, and returns an error if * any errors are encountered while loading the schema.

  **Call shape [`sqlite3_table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L25831):**

  ```lm2
  db\sql\sqlite3\table_column_metadata(input_db input_zDbName input_zTableName input_zColumnName input_pzDataType input_pzCollSeq input_pNotNull input_pPrimaryKey input_pAutoinc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:192431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-192431)

  Source: [sqlite3.h:7498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7498) · [sqlite3.h:7567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a6263351cbaf2f47).

  **Further reading:** [DevDocs: sqlite3_table_column_metadata](https://devdocs.io/sqlite/c3ref/table_column_metadata) · [Wikipedia: SQL](https://en.wikipedia.org/wiki/SQL) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_table_column_metadata](https://www.sqlite.org/c3ref/table_column_metadata.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\total_changes`](../../docs/core_catalog/bindings/db.lm2#L28905)

  * CAPI3REF: Total Number Of Rows Modified * METHOD: sqlite3 * * ^These functions return the total number of rows inserted, modified or * deleted by all [INSERT], [UPDATE] or [DELETE] statements completed * since the database connection was opened, including those executed as * part of trigger programs. The two functions are identical except for the * type of the return value and that if the number of rows modified by the * connection exceeds the maximum value supported by type "int", then * the return value of sqlite3_total_changes() is undefined. ^Executing * any other type of SQL statement does not affect the value returned by * sqlite3_total_changes(). * * ^Changes made as part of [foreign key actions] are included in the * count, but those made as part of REPLACE constraint resolution are * not. ^Changes to a view that are intercepted by INSTEAD OF triggers * are not counted. * * The [sqlite3_total_changes(D)] interface only reports the number * of rows that changed due to SQL statement run against database * connection D. Any changes by other database connections are ignored. * To detect changes against a database file from other database * connections use the [PRAGMA data_version] command or the * [SQLITE_FCNTL_DATA_VERSION] [file control]. * * If a separate thread makes changes on the same database connection * while [sqlite3_total_changes()] is running then the value * returned is unpredictable and not meaningful. * * See also: * <ul> * <li> the [sqlite3_changes()] interface * <li> the [count_changes pragma] * <li> the [changes() SQL function] * <li> the [data_version pragma] * <li> the [SQLITE_FCNTL_DATA_VERSION] [file control] * </ul>

  **Call shape [`sqlite3_total_changes`](../../docs/core_catalog/bindings/db.lm2#L28905):**

  ```lm2
  db\sql\sqlite3\total_changes(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:189550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189550)

  Source: [sqlite3.h:2873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2873) · [sqlite3.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2912)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0b410960c3b003dc).

  **Further reading:** [DevDocs: sqlite3_total_changes](https://devdocs.io/sqlite/c3ref/total_changes) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_total_changes](https://www.sqlite.org/c3ref/total_changes.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\total_changes64`](../../docs/core_catalog/bindings/db.lm2#L28969)

  * Return the number of changes since the database handle was opened.

  **Call shape [`sqlite3_total_changes64`](../../docs/core_catalog/bindings/db.lm2#L28969):**

  ```lm2
  db\sql\sqlite3\total_changes64(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:189537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-189537)

  Source: [sqlite3.c:189534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189534) · [sqlite3.h:2913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2913)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5057742a6b982903).

  **Further reading:** [DevDocs: sqlite3_total_changes64](https://devdocs.io/sqlite/c3ref/total_changes) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_total_changes64](https://www.sqlite.org/c3ref/total_changes.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L26862)

  * CAPI3REF: Constraint values in xBestIndex() * METHOD: sqlite3_index_info * * This API may only be used from within the [xBestIndex|xBestIndex method] * of a [virtual table] implementation. The result of calling this interface * from outside of an xBestIndex method are undefined and probably harmful. * * ^When the sqlite3_vtab_rhs_value(P,J,V) interface is invoked from within * the [xBestIndex] method of a [virtual table] implementation, with P being * a copy of the [sqlite3_index_info] object pointer passed into xBestIndex and * J being a 0-based index into P->aConstraint[], then this routine * attempts to set *V to the value of the right-hand operand of * that constraint if the right-hand operand is known. ^If the * right-hand operand is not known, then *V is set to a NULL pointer. * ^The sqlite3_vtab_rhs_value(P,J,V) interface returns SQLITE_OK if * and only if *V is set to a value. ^The sqlite3_vtab_rhs_value(P,J,V) * inteface returns SQLITE_NOTFOUND if the right-hand side of the J-th * constraint is not available. ^The sqlite3_vtab_rhs_value() interface * can return a result code other than SQLITE_OK or SQLITE_NOTFOUND if * something goes wrong. * * The sqlite3_vtab_rhs_value() interface is usually only successful if * the right-hand operand of a constraint is a literal value in the original * SQL statement. If the right-hand operand is an expression or a reference * to some other column or a [host parameter], then sqlite3_vtab_rhs_value() * will probably return [SQLITE_NOTFOUND]. * * ^(Some constraints, such as [SQLITE_INDEX_CONSTRAINT_ISNULL] and * [SQLITE_INDEX_CONSTRAINT_ISNOTNULL], have no right-hand operand. For such * constraints, sqlite3_vtab_rhs_value() always returns SQLITE_NOTFOUND.)^ * * ^The [sqlite3_value] object returned in *V is a protected sqlite3_value * and remains valid for the duration of the xBestIndex method call. * ^When xBestIndex returns, the sqlite3_value object returned by * sqlite3_vtab_rhs_value() is automatically deallocated. * * The "_rhs_" in the name of this routine is an abbreviation for * "Right-Hand Side".

  **Call shape [`sqlite3_vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L26862):**

  ```lm2
  db\sql\sqlite3\vtab_rhs_value(input_arg1 input_arg2 input_ppVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:174303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-174303)

  Source: [sqlite3.h:10656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10656) · [sqlite3.h:10696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10696)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_c4479588bfbd832e).

  **Further reading:** [DevDocs: sqlite3_vtab_rhs_value](https://devdocs.io/sqlite/c3ref/vtab_rhs_value) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Documentation: sqlite3_vtab_rhs_value](https://www.sqlite.org/c3ref/vtab_rhs_value.html) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L25427)

  * CAPI3REF: Add a blob to a changegroup * * This function is similar to sqlite3changegroup_change_int64(). It configures * the currently accumulated change with a blob value instead of a 64-bit * integer. Parameter pVal points to a buffer containing the blob. Parameter * nVal is the size of the blob in bytes.

  **Call shape [`sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L25427):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_blob(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:242572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-242572)

  Source: [sqlite3.c:242569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242569) · [sqlite3.h:13614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_498376190cb29b1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L27072)

  * CAPI3REF: Apply A Changeset To A Database * * Apply a changeset or patchset to a database. These functions attempt to * update the "main" database attached to handle db with the changes found in * the changeset passed via the second and third arguments. * * All changes made by these functions are enclosed in a savepoint transaction. * If any other error (aside from a constraint failure when attempting to * write to the target database) occurs, then the savepoint transaction is * rolled back, restoring the target database to its original state, and an * SQLite error code returned. Additionally, starting with version 3.51.0, * an error code and error message that may be accessed using the * [sqlite3_errcode()] and [sqlite3_errmsg()] APIs are left in the database * handle. * * The fourth argument (xFilter) passed to these functions is the "filter * callback". This may be passed NULL, in which case all changes in the * changeset are applied to the database. For sqlite3changeset_apply() and * sqlite3_changeset_apply_v2(), if it is not NULL, then it is invoked once * for each table affected by at least one change in the changeset. In this * case the table name is passed as the second argument, and a copy of * the context pointer passed as the sixth argument to apply() or apply_v2() * as the first. If the "filter callback" returns zero, then no attempt is * made to apply any changes to the table. Otherwise, if the return value is * non-zero, all changes related to the table are attempted. * * For sqlite3_changeset_apply_v3(), the xFilter callback is invoked once * per change. The second argument in this case is an sqlite3_changeset_iter * that may be queried using the usual APIs for the details of the current * change. If the "filter callback" returns zero in this case, then no attempt * is made to apply the current change. If it returns non-zero, the change * is applied. * * For each table that is not excluded by the filter callback, this function * tests that the target database contains a compatible table. A table is * considered compatible if all of the following are true: * * <ul> * <li> The table has the same name as the name recorded in the * changeset, and * <li> The table has at least as many columns as recorded in the * changeset, and * <li> The table has primary key columns in the same position as * recorded in the changeset. * </ul> * * If there is no compatible table, it is not an error, but none of the * changes associated with the table are applied. A warning message is issued * via the sqlite3_log() mechanism with the error code SQLITE_SCHEMA. At most * one such warning is issued for each table in the changeset. * * For each change for which there is a compatible table, an attempt is made * to modify the table contents according to each UPDATE, INSERT or DELETE * change that is not excluded by a filter callback. If a change cannot be * applied cleanly, the conflict handler function passed as the fifth argument * to sqlite3changeset_apply() may be invoked. A description of exactly when * the conflict handler is invoked for each type of change is below. * * Unlike the xFilter argument, xConflict may not be passed NULL. The results * of passing anything other than a valid function pointer as the xConflict * argument are undefined. * * Each time the conflict handler function is invoked, it must return one * of [SQLITE_CHANGESET_OMIT], [SQLITE_CHANGESET_ABORT] or * [SQLITE_CHANGESET_REPLACE]. SQLITE_CHANGESET_REPLACE may only be returned * if the second argument passed to the conflict handler is either * SQLITE_CHANGESET_DATA or SQLITE_CHANGESET_CONFLICT. If the conflict-handler * returns an illegal value, any changes already made are rolled back and * the call to sqlite3changeset_apply() returns SQLITE_MISUSE. Different * actions are taken by sqlite3changeset_apply() depending on the value * returned by each invocation of the conflict-handler function. Refer to * the documentation for the three * [SQLITE_CHANGESET_OMIT|available return values] for details. * * <dl> * <dt>DELETE Changes<dd> * For each DELETE change, the function checks if the target database * contains a row with the same primary key value (or values) as the * original row values stored in the changeset. If it does, and the values * stored in all non-primary key columns also match the values stored in * the changeset the row is deleted from the target database. * * If a row with matching primary key values is found, but one or more of * the non-primary key fields contains a value different from the original * row value stored in the changeset, the conflict-handler function is * invoked with [SQLITE_CHANGESET_DATA] as the second argument. If the * database table has more columns than are recorded in the changeset, * only the values of those non-primary key fields are compared against * the current database contents - any trailing database table columns * are ignored. * * If no row with matching primary key values is found in the database, * the conflict-handler function is invoked with [SQLITE_CHANGESET_NOTFOUND] * passed as the second argument. * * If the DELETE operation is attempted, but SQLite returns SQLITE_CONSTRAINT * (which can only happen if a foreign key constraint is violated), the * conflict-handler function is invoked with [SQLITE_CHANGESET_CONSTRAINT] * passed as the second argument. This includes the case where the DELETE * operation is attempted because an earlier call to the conflict handler * function returned [SQLITE_CHANGESET_REPLACE]. * * <dt>INSERT Changes<dd> * For each INSERT change, an attempt is made to insert the new row into * the database. If the changeset row contains fewer fields than the * database table, the trailing fields are populated with their default * values. * * If the attempt to insert the row fails because the database already * contains a row with the same primary key values, the conflict handler * function is invoked with the second argument set to * [SQLITE_CHANGESET_CONFLICT]. * * If the attempt to insert the row fails because of some other constraint * violation (e.g. NOT NULL or UNIQUE), the conflict handler function is * invoked with the second argument set to [SQLITE_CHANGESET_CONSTRAINT]. * This includes the case where the INSERT operation is re-attempted because * an earlier call to the conflict handler function returned * [SQLITE_CHANGESET_REPLACE]. * * <dt>UPDATE Changes<dd> * For each UPDATE change, the function checks if the target database * contains a row with the same primary key value (or values) as the * original row values stored in the changeset. If it does, and the values * stored in all modified non-primary key columns also match the values * stored in the changeset the row is updated within the target database. * * If a row with matching primary key values is found, but one or more of * the modified non-primary key fields contains a value different from an * original row value stored in the changeset, the conflict-handler function * is invoked with [SQLITE_CHANGESET_DATA] as the second argument. Since * UPDATE changes only contain values for non-primary key fields that are * to be modified, only those fields need to match the original values to * avoid the SQLITE_CHANGESET_DATA conflict-handler callback. * * If no row with matching primary key values is found in the database, * the conflict-handler function is invoked with [SQLITE_CHANGESET_NOTFOUND] * passed as the second argument. * * If the UPDATE operation is attempted, but SQLite returns * SQLITE_CONSTRAINT, the conflict-handler function is invoked with * [SQLITE_CHANGESET_CONSTRAINT] passed as the second argument. * This includes the case where the UPDATE operation is attempted after * an earlier call to the conflict handler function returned * [SQLITE_CHANGESET_REPLACE]. * </dl> * * It is safe to execute SQL statements, including those that write to the * table that the callback related to, from within the xConflict callback. * This can be used to further customize the application's conflict * resolution strategy. * * If the output parameters (ppRebase) and (pnRebase) are non-NULL and * the input is a changeset (not a patchset), then sqlite3changeset_apply_v2() * may set (*ppRebase) to point to a "rebase" that may be used with the * sqlite3_rebaser APIs buffer before returning. In this case (*pnRebase) * is set to the size of the buffer in bytes. It is the responsibility of the * caller to eventually free any such buffer using sqlite3_free(). The buffer * is only allocated and populated if one or more conflicts were encountered * while applying the patchset. See comments surrounding the sqlite3_rebaser * APIs for further details. * * The behavior of sqlite3changeset_apply_v2() and its streaming equivalent * may be modified by passing a combination of * [SQLITE_CHANGESETAPPLY_NOSAVEPOINT | supported flags] as the 9th parameter. * * Note that the sqlite3changeset_apply_v2() API is still experimental * and therefore subject to change.

  **Call shape [`sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L27072):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:241091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-241091)

  Source: [sqlite3.h:12697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12697) · [sqlite3.h:12867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12867)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a391710a1a3d9a07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L27673)

  * CAPI3REF: Streaming Versions of API functions. * * The six streaming API xxx_strm() functions serve similar purposes to the * corresponding non-streaming API functions: * * <table border=1 style="margin-left:8ex;margin-right:8ex"> * <tr><th>Streaming function<th>Non-streaming equivalent</th> * <tr><td>sqlite3changeset_apply_strm<td>[sqlite3changeset_apply] * <tr><td>sqlite3changeset_apply_strm_v2<td>[sqlite3changeset_apply_v2] * <tr><td>sqlite3changeset_concat_strm<td>[sqlite3changeset_concat] * <tr><td>sqlite3changeset_invert_strm<td>[sqlite3changeset_invert] * <tr><td>sqlite3changeset_start_strm<td>[sqlite3changeset_start] * <tr><td>sqlite3session_changeset_strm<td>[sqlite3session_changeset] * <tr><td>sqlite3session_patchset_strm<td>[sqlite3session_patchset] * </table> * * Non-streaming functions that accept changesets (or patchsets) as input * require that the entire changeset be stored in a single buffer in memory. * Similarly, those that return a changeset or patchset do so by returning * a pointer to a single large buffer allocated using sqlite3_malloc(). * Normally this is convenient. However, if an application running in a * low-memory environment is required to handle very large changesets, the * large contiguous memory allocations required can become onerous. * * In order to avoid this problem, instead of a single large buffer, input * is passed to a streaming API functions by way of a callback function that * the sessions module invokes to incrementally request input data as it is * required. In all cases, a pair of API function parameters such as * * * int nChangeset, * void *pChangeset, * * * Is replaced by: * * * int (*xInput)(void *pIn, void *pData, int *pnData), * void *pIn, * * * Each time the xInput callback is invoked by the sessions module, the first * argument passed is a copy of the supplied pIn context pointer. The second * argument, pData, points to a buffer (*pnData) bytes in size. Assuming no * error occurs the xInput method should copy up to (*pnData) bytes of data * into the buffer and set (*pnData) to the actual number of bytes copied * before returning SQLITE_OK. If the input is completely exhausted, (*pnData) * should be set to zero to indicate this. Or, if an error occurs, an SQLite * error code should be returned. In all cases, if an xInput callback returns * an error, all processing is abandoned and the streaming API function * returns a copy of the error code to the caller. * * In the case of sqlite3changeset_start_strm(), the xInput callback may be * invoked by the sessions module at any point during the lifetime of the * iterator. If such an xInput callback returns an error, the iterator enters * an error state, whereby all subsequent calls to iterator functions * immediately fail with the same error code as returned by xInput. * * Similarly, streaming API functions that return changesets (or patchsets) * return them in chunks by way of a callback function instead of via a * pointer to a single large buffer. In this case, a pair of parameters such * as: * * * int *pnChangeset, * void **ppChangeset, * * * Is replaced by: * * * int (*xOutput)(void *pOut, const void *pData, int nData), * void *pOut * * * The xOutput callback is invoked zero or more times to return data to * the application. The first parameter passed to each call is a copy of the * pOut pointer supplied by the application. The second parameter, pData, * points to a buffer nData bytes in size containing the chunk of output * data being returned. If the xOutput callback successfully processes the * supplied data, it should return SQLITE_OK to indicate success. Otherwise, * it should return some other SQLite error code. In this case processing * is immediately abandoned and the streaming API function returns a copy * of the xOutput error code to the application. * * The sessions module never invokes an xOutput callback with the third * parameter set to a value less than or equal to zero. Other than this, * no guarantees are made as to the size of the chunks of data returned.

  **Call shape [`sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L27673):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:241164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-241164)

  Source: [sqlite3.h:13225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13225) · [sqlite3.h:13315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fb4bab4136f11582).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L27022)

  **Call shape [`sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L27022):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v2(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:241034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-241034)

  Source: [sqlite3.h:12882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12882) · [sqlite3.c:13204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_9715fb4863f9bb44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L27699)

  **Call shape [`sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L27699):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v2_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:241141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-241141)

  Source: [sqlite3.h:13330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13330) · [sqlite3.c:13652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_b9b94555b853dfc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L27048)

  **Call shape [`sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L27048):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v3(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:241062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-241062)

  Source: [sqlite3.h:12899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12899) · [sqlite3.c:13221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_72c0973cb270bed6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L27725)

  **Call shape [`sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L27725):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v3_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:241118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-241118)

  Source: [sqlite3.h:13347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13347) · [sqlite3.c:13669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_595edb9f3f6503cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L25131)

  * CAPI3REF: Concatenate Two Changeset Objects * * This function is used to concatenate two changesets, A and B, into a * single changeset. The result is a changeset equivalent to applying * changeset A followed by changeset B. * * This function combines the two input changesets using an * sqlite3_changegroup object. Calling it produces similar results as the * following code fragment: * * * sqlite3_changegroup *pGrp; * rc = sqlite3_changegroup_new(&pGrp); * if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nA, pA); * if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nB, pB); * if( rc==SQLITE_OK ){ * rc = sqlite3changegroup_output(pGrp, pnOut, ppOut); * }else{ * *ppOut = 0; * *pnOut = 0; * } * * * Refer to the sqlite3_changegroup documentation below for details.

  **Call shape [`sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L25131):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_concat(input_nA input_pA input_nB input_pB input_pnOut input_ppOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:241965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-241965)

  Source: [sqlite3.h:12440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12440) · [sqlite3.h:12466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a5b97924f2735d66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L28534)

  * Streaming version of sqlite3changeset_concat().

  **Call shape [`sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L28534):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_concat_strm(input_xInputA input_pInA input_xInputB input_pInB input_xOutput input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:241994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-241994)

  Source: [sqlite3.c:241991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241991) · [sqlite3.h:13364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13364)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_40efc865792e0cf3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L25640)

  * CAPI3REF: Obtain Conflicting Row Values From A Changeset Iterator * METHOD: sqlite3_changeset_iter * * This function should only be used with iterator objects passed to a * conflict-handler callback by [sqlite3changeset_apply()] with either * [SQLITE_CHANGESET_DATA] or [SQLITE_CHANGESET_CONFLICT]. If this function * is called on any other iterator, [SQLITE_MISUSE] is returned and *ppValue * is set to NULL. * * Argument iVal must be greater than or equal to 0, and less than the number * of columns in the table affected by the current change. Otherwise, * [SQLITE_RANGE] is returned and *ppValue is set to NULL. * * If successful, this function sets *ppValue to point to a protected * sqlite3_value object containing the iVal'th value from the * "conflicting row" associated with the current conflict-handler callback * and returns SQLITE_OK. * * If some other error occurs (e.g. an OOM condition), an SQLite error code * is returned and *ppValue is set to NULL.

  **Call shape [`sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L25640):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_conflict(input_pIter input_iVal input_ppValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239168)

  Source: [sqlite3.h:12330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12330) · [sqlite3.h:12352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12352)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f3e87d405b3a6145).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L29077)

  * CAPI3REF: Finalize A Changeset Iterator * METHOD: sqlite3_changeset_iter * * This function is used to finalize an iterator allocated with * [sqlite3changeset_start()]. * * This function should only be called on iterators created using the * [sqlite3changeset_start()] function. If an application calls this * function with an iterator passed to a conflict-handler by * [sqlite3changeset_apply()], [SQLITE_MISUSE] is immediately returned and the * call has no effect. * * If an error was encountered within a call to an sqlite3changeset_xxx() * function (for example an [SQLITE_CORRUPT] in [sqlite3changeset_next()] or an * [SQLITE_NOMEM] in [sqlite3changeset_new()]) then an error code corresponding * to that error is returned by this function. Otherwise, SQLITE_OK is * returned. This is to allow the following pattern (pseudo-code): * * * sqlite3changeset_start(); * while( SQLITE_ROW==sqlite3changeset_next() ){ * // Do something with change. * } * rc = sqlite3changeset_finalize(); * if( rc!=SQLITE_OK ){ * // An error has occurred * } *

  **Call shape [`sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L29077):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_finalize(input_pIter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239209)

  Source: [sqlite3.c:239203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239203) · [sqlite3.h:12375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0aed3cbcfdb4f057).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L25678)

  * CAPI3REF: Determine The Number Of Foreign Key Constraint Violations * METHOD: sqlite3_changeset_iter * * This function may only be called with an iterator passed to an * SQLITE_CHANGESET_FOREIGN_KEY conflict handler callback. In this case * it sets the output variable to the total number of known foreign key * violations in the destination database and returns SQLITE_OK. * * In all other cases this function returns SQLITE_MISUSE.

  **Call shape [`sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L25678):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_fk_conflicts(input_pIter input_pnOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239191)

  Source: [sqlite3.h:12358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12358) · [sqlite3.h:12369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8c73455c3306ad9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L25078)

  * CAPI3REF: Invert A Changeset * * This function is used to "invert" a changeset object. Applying an inverted * changeset to a database reverses the effects of applying the uninverted * changeset. Specifically: * * <ul> * <li> Each DELETE change is changed to an INSERT, and * <li> Each INSERT change is changed to a DELETE, and * <li> For each UPDATE change, the old.* and new.* values are exchanged. * </ul> * * This function does not change the order in which changes appear within * the changeset. It merely reverses the sense of each individual change. * * If successful, a pointer to a buffer containing the inverted changeset * is stored in *ppOut, the size of the same buffer is stored in *pnOut, and * SQLITE_OK is returned. If an error occurs, both *pnOut and *ppOut are * zeroed and an SQLite error code returned. * * It is the responsibility of the caller to eventually call sqlite3_free() * on the *ppOut pointer to free the buffer allocation following a successful * call to this function. * * WARNING/TODO: This function currently assumes that the input is a valid * changeset. If it is not, the results are undefined.

  **Call shape [`sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L25078):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_invert(input_nIn input_pIn input_pnOut input_ppOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239389)

  Source: [sqlite3.h:12407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12407) · [sqlite3.h:12435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12435)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_96d4744114fe1b7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L28551)

  * Streaming version of sqlite3changeset_invert().

  **Call shape [`sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L28551):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_invert_strm(input_xInput input_pIn input_xOutput input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239408)

  Source: [sqlite3.c:239405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239405) · [sqlite3.h:13372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13372)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_093543dbe7a05d04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L25651)

  * CAPI3REF: Obtain new.* Values From A Changeset Iterator * METHOD: sqlite3_changeset_iter * * The pIter argument passed to this function may either be an iterator * passed to a conflict-handler by [sqlite3changeset_apply()], or an iterator * created by [sqlite3changeset_start()]. In the latter case, the most recent * call to [sqlite3changeset_next()] must have returned SQLITE_ROW. * Furthermore, it may only be called if the type of change that the iterator * currently points to is either [SQLITE_UPDATE] or [SQLITE_INSERT]. Otherwise, * this function returns [SQLITE_MISUSE] and sets *ppValue to NULL. * * Argument iVal must be greater than or equal to 0, and less than the number * of columns in the table affected by the current change. Otherwise, * [SQLITE_RANGE] is returned and *ppValue is set to NULL. * * If successful, this function sets *ppValue to point to a protected * sqlite3_value object containing the iVal'th value from the vector of * new row values stored as part of the UPDATE or INSERT change and * returns SQLITE_OK. If the change is an UPDATE and does not include * a new value for the requested column, *ppValue is set to NULL and * SQLITE_OK returned. The name of the function comes from the fact that * this is similar to the "new.*" columns available to update or delete * triggers. * * If some other error occurs (e.g. an OOM condition), an SQLite error code * is returned and *ppValue is set to NULL.

  **Call shape [`sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L25651):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_new(input_pIter input_iVal input_ppValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239134)

  Source: [sqlite3.h:12296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12296) · [sqlite3.h:12324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12324)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_0d910832d2763d2b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L29086)

  * CAPI3REF: Advance A Changeset Iterator * METHOD: sqlite3_changeset_iter * * This function may only be used with iterators created by the function * [sqlite3changeset_start()]. If it is called on an iterator passed to * a conflict-handler callback by [sqlite3changeset_apply()], SQLITE_MISUSE * is returned and the call has no effect. * * Immediately after an iterator is created by sqlite3changeset_start(), it * does not point to any change in the changeset. Assuming the changeset * is not empty, the first call to this function advances the iterator to * point to the first change in the changeset. Each subsequent call advances * the iterator to point to the next change in the changeset (if any). If * no error occurs and the iterator points to a valid change after a call * to sqlite3changeset_next() has advanced it, SQLITE_ROW is returned. * Otherwise, if all changes in the changeset have already been visited, * SQLITE_DONE is returned. * * If an error occurs, an SQLite error code is returned. Possible error * codes include SQLITE_CORRUPT (if the changeset buffer is corrupt) or * SQLITE_NOMEM.

  **Call shape [`sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L29086):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_next(input_pIter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239054)

  Source: [sqlite3.c:239046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239046) · [sqlite3.h:12168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4cdd98d5f127deb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L25662)

  * CAPI3REF: Obtain old.* Values From A Changeset Iterator * METHOD: sqlite3_changeset_iter * * The pIter argument passed to this function may either be an iterator * passed to a conflict-handler by [sqlite3changeset_apply()], or an iterator * created by [sqlite3changeset_start()]. In the latter case, the most recent * call to [sqlite3changeset_next()] must have returned SQLITE_ROW. * Furthermore, it may only be called if the type of change that the iterator * currently points to is either [SQLITE_DELETE] or [SQLITE_UPDATE]. Otherwise, * this function returns [SQLITE_MISUSE] and sets *ppValue to NULL. * * Argument iVal must be greater than or equal to 0, and less than the number * of columns in the table affected by the current change. Otherwise, * [SQLITE_RANGE] is returned and *ppValue is set to NULL. * * If successful, this function sets *ppValue to point to a protected * sqlite3_value object containing the iVal'th value from the vector of * original row values stored as part of the UPDATE or DELETE change and * returns SQLITE_OK. The name of the function comes from the fact that this * is similar to the "old.*" columns available to update or delete triggers. * * If some other error occurs (e.g. an OOM condition), an SQLite error code * is returned and *ppValue is set to NULL.

  **Call shape [`sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L25662):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_old(input_pIter input_iVal input_ppValue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239106)

  Source: [sqlite3.h:12265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12265) · [sqlite3.h:12290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12290)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_2f9dc49f665bcca0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L25622)

  * CAPI3REF: Obtain The Current Operation From A Changeset Iterator * METHOD: sqlite3_changeset_iter * * The pIter argument passed to this function may either be an iterator * passed to a conflict-handler by [sqlite3changeset_apply()], or an iterator * created by [sqlite3changeset_start()]. In the latter case, the most recent * call to [sqlite3changeset_next()] must have returned [SQLITE_ROW]. If this * is not the case, this function returns [SQLITE_MISUSE]. * * Arguments pOp, pnCol and pzTab may not be NULL. Upon return, three * outputs are set through these pointers: * * *pOp is set to one of [SQLITE_INSERT], [SQLITE_DELETE] or [SQLITE_UPDATE], * depending on the type of change that the iterator currently points to; * * *pnCol is set to the number of columns in the table affected by the change; and * * *pzTab is set to point to a nul-terminated utf-8 encoded string containing * the name of the table affected by the current change. The buffer remains * valid until either sqlite3changeset_next() is called on the iterator * or until the conflict-handler function returns. * * If pbIndirect is not NULL, then *pbIndirect is set to true (1) if the change * is an indirect change, or false (0) otherwise. See the documentation for * [sqlite3session_indirect()] for a description of direct and indirect * changes. * * If no error occurs, SQLITE_OK is returned. If an error does occur, an * SQLite error code is returned. The values of the output variables may not * be trusted in this case.

  **Call shape [`sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L25622):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_op(input_pIter input_pzTab input_pnCol input_pOp input_pbIndirect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239063)

  Source: [sqlite3.h:12193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12193) · [sqlite3.h:12225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_f38f3cbff0d2debf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L25695)

  * CAPI3REF: Obtain The Primary Key Definition Of A Table * METHOD: sqlite3_changeset_iter * * For each modified table, a changeset includes the following: * * <ul> * <li> The number of columns in the table, and * <li> Which of those columns make up the tables PRIMARY KEY. * </ul> * * This function is used to find which columns comprise the PRIMARY KEY of * the table modified by the change that iterator pIter currently points to. * If successful, *pabPK is set to point to an array of nCol entries, where * nCol is the number of columns in the table. Elements of *pabPK are set to * 0x01 if the corresponding column is part of the tables primary key, or * 0x00 if it is not. * * If argument pnCol is not NULL, then *pnCol is set to the number of columns * in the table. * * If this function is called when the iterator does not point to a valid * entry, SQLITE_MISUSE is returned and the output variables zeroed. Otherwise, * SQLITE_OK is returned and the output variables populated as described * above.

  **Call shape [`sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L25695):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_pk(input_pIter input_pabPK input_pnCol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:239083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-239083)

  Source: [sqlite3.h:12233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12233) · [sqlite3.h:12259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_5af7c2d3301e164d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L25232)

  * CAPI3REF: Create An Iterator To Traverse A Changeset * CONSTRUCTOR: sqlite3_changeset_iter * * Create an iterator used to iterate through the contents of a changeset. * If successful, *pp is set to point to the iterator handle and SQLITE_OK * is returned. Otherwise, if an error occurs, *pp is set to zero and an * SQLite error code is returned. * * The following functions can be used to advance and query a changeset * iterator created by this function: * * <ul> * <li> [sqlite3changeset_next()] * <li> [sqlite3changeset_op()] * <li> [sqlite3changeset_new()] * <li> [sqlite3changeset_old()] * </ul> * * It is the responsibility of the caller to eventually destroy the iterator * by passing it to [sqlite3changeset_finalize()]. The buffer containing the * changeset (pChangeset) must remain valid until after the iterator is * destroyed. * * Assuming the changeset blob was created by one of the * [sqlite3session_changeset()], [sqlite3changeset_concat()] or * [sqlite3changeset_invert()] functions, all changes within the changeset * that apply to a single table are grouped together. This means that when * an application iterates through a changeset using an iterator created by * this function, all changes that relate to a single table are visited * consecutively. There is no chance that the iterator will visit a change * the applies to table X, then one for table Y, and then later on visit * another change for table X. * * The behavior of sqlite3changeset_start_v2() and its streaming equivalent * may be modified by passing a combination of * [SQLITE_CHANGESETSTART_INVERT | supported flags] as the 4th parameter. * * Note that the sqlite3changeset_start_v2() API is still experimental * and therefore subject to change.

  **Call shape [`sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L25232):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start(input_pp input_nChangeset input_pChangeset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:238488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-238488)

  Source: [sqlite3.h:12101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12101) · [sqlite3.h:12142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a616881b876f3ef7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L25262)

  **Call shape [`sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L25262):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_strm(input_pp input_xInput input_pIn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:238508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-238508)

  Source: [sqlite3.h:13378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13378) · [sqlite3.c:238509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_74ecb37d53d2478e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L25248)

  **Call shape [`sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L25248):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_v2(input_pp input_nChangeset input_pChangeset input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:238495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-238495)

  Source: [sqlite3.h:12147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12147) · [sqlite3.c:12472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12472)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_7beb97cc4d50636a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L25278)

  **Call shape [`sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L25278):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_v2_strm(input_pp input_xInput input_pIn input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:238515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-238515)

  Source: [sqlite3.h:13383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13383) · [sqlite3.c:238516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238516)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_59fcfe3a3f1a6abd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L27372)

  * CAPI3REF: Generate A Changeset From A Session Object * METHOD: sqlite3_session * * Obtain a changeset containing changes to the tables attached to the * session object passed as the first argument. If successful, * set *ppChangeset to point to a buffer containing the changeset * and *pnChangeset to the size of the changeset in bytes before returning * SQLITE_OK. If an error occurs, set both *ppChangeset and *pnChangeset to * zero and return an SQLite error code. * * A changeset consists of zero or more INSERT, UPDATE and/or DELETE changes, * each representing a change to a single row of an attached table. An INSERT * change contains the values of each field of a new database row. A DELETE * contains the original values of each field of a deleted database row. An * UPDATE change contains the original values of each field of an updated * database row along with the updated values for each updated non-primary-key * column. It is not possible for an UPDATE change to represent a change that * modifies the values of primary key columns. If such a change is made, it * is represented in a changeset as a DELETE followed by an INSERT. * * Changes are not recorded for rows that have NULL values stored in one or * more of their PRIMARY KEY columns. If such a row is inserted or deleted, * no corresponding change is present in the changesets returned by this * function. If an existing row with one or more NULL values stored in * PRIMARY KEY columns is updated so that all PRIMARY KEY columns are non-NULL, * only an INSERT is appears in the changeset. Similarly, if an existing row * with non-NULL PRIMARY KEY values is updated so that one or more of its * PRIMARY KEY columns are set to NULL, the resulting changeset contains a * DELETE change only. * * The contents of a changeset may be traversed using an iterator created * using the [sqlite3changeset_start()] API. A changeset may be applied to * a database with a compatible schema using the [sqlite3changeset_apply()] * API. * * Within a changeset generated by this function, all changes related to a * single table are grouped together. In other words, when iterating through * a changeset or when applying a changeset to a database, all changes related * to a single table are processed before moving on to the next table. Tables * are sorted in the same order in which they were attached (or auto-attached) * to the sqlite3_session object. The order in which the changes related to * a single table are stored is undefined. * * Following a successful call to this function, it is the responsibility of * the caller to eventually free the buffer that *ppChangeset points to using * [sqlite3_free()]. * * <h3>Changeset Generation</h3> * * Once a table has been attached to a session object, the session object * records the primary key values of all new rows inserted into the table. * It also records the original primary key and other column values of any * deleted or updated rows. For each unique primary key value, data is only * recorded once - the first time a row with said primary key is inserted, * updated or deleted in the lifetime of the session. * * There is one exception to the previous paragraph: when a row is inserted, * updated or deleted, if one or more of its primary key columns contain a * NULL value, no record of the change is made. * * The session object therefore accumulates two types of records - those * that consist of primary key values only (created when the user inserts * a new record) and those that consist of the primary key values and the * original values of other table columns (created when the users deletes * or updates a record). * * When this function is called, the requested changeset is created using * both the accumulated records and the current contents of the database * file. Specifically: * * <ul> * <li> For each record generated by an insert, the database is queried * for a row with a matching primary key. If one is found, an INSERT * change is added to the changeset. If no such row is found, no change * is added to the changeset. * * <li> For each record generated by an update or delete, the database is * queried for a row with a matching primary key. If such a row is * found and one or more of the non-primary key fields have been * modified from their original values, an UPDATE change is added to * the changeset. Or, if no such row is found in the table, a DELETE * change is added to the changeset. If there is a row with a matching * primary key in the database, but all fields contain their original * values, no change is added to the changeset. * </ul> * * This means, amongst other things, that if a row is inserted and then later * deleted while a session object is active, neither the insert nor the delete * will be present in the changeset. Or if a row is deleted and then later a * row with the same primary key values inserted while a session object is * active, the resulting changeset will contain an UPDATE change instead of * a DELETE and an INSERT. * * When a session object is disabled (see the [sqlite3session_enable()] API), * it does not accumulate records when rows are inserted, updated or deleted. * This may appear to have some counter-intuitive effects if a single row * is written to more than once during a session. For example, if a row * is inserted while a session object is enabled, then later deleted while * the same session object is disabled, no INSERT record will appear in the * changeset, even though the delete took place while the session was disabled. * Or, if one field of a row is updated while a session is enabled, and * then another field of the same row is updated while the session is disabled, * the resulting changeset will contain an UPDATE change that updates both * fields.

  **Call shape [`sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L27372):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset(input_pSession input_pnChangeset input_ppChangeset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:238294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-238294)

  Source: [sqlite3.h:11847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11847) · [sqlite3.h:11953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11953)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_089aeb07975260ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L29260)

  * CAPI3REF: Return An Upper-limit For The Size Of The Changeset * METHOD: sqlite3_session * * By default, this function always returns 0. For it to return * a useful result, the sqlite3_session object must have been configured * to enable this API using sqlite3session_object_config() with the * SQLITE_SESSION_OBJCONFIG_SIZE verb. * * When enabled, this function returns an upper limit, in bytes, for the size * of the changeset that might be produced if sqlite3session_changeset() were * called. The final changeset size might be equal to or smaller than the * size in bytes returned by this function.

  **Call shape [`sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L29260):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset_size(input_pSession)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:238443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-238443)

  Source: [sqlite3.c:238440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238440) · [sqlite3.h:11959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11959)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_a1d51bebcc7916a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L27404)

  * Streaming version of sqlite3session_changeset().

  **Call shape [`sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L27404):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset_strm(input_pSession input_xOutput input_pOut)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite3.c:238312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=en#line-238312)

  Source: [sqlite3.c:238309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238309) · [sqlite3.h:13389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13389)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8a43cb2b277f5b6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SQLite](https://en.wikipedia.org/wiki/SQLite) · [Repository: sqlite3](https://www.sqlite.org/src/)

[All operator groups](../operators.en.md) · [SQL databases](db-sql.en.md)
