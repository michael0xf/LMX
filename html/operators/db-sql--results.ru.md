# Результаты, строки и столбцы

Результаты, строки и столбцы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24346) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L20985) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21623) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-results"></a>
## Результаты, строки и столбцы

Результат содержит строки и столбцы, их типы, длины и признаки NULL. Значения читают, пока жив владеющий ими результат или запрос; текстовое и двоичное представления различаются явно.

### Столбцы текущей строки

| Аргументы | Назначение и использование |
| --- | --- |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | В sqlite3_column_* arg1/pStmt — запрос на текущей строке, arg2/iCol — индекс столбца от 0. APR отдельно получает row по rownum, затем читает col. |

- [`db\sql\dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L21144)

  apr_dbd_get_entry: получить запись из строки

  **Результат:** значение из строки или NULL, если столбец выходит за пределы.

  **Форма вызова [`apr_dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L21144):**

  ```lm2
  db\sql\apr_util\dbd_get_entry(input_driver input_row input_col)
  ```

  **Реализация C:** [apr_dbd.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-342)

  Источник: [apr_dbd.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-323) · [Адаптер LMX: db.lm2:21133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21133) · [apr_dbd.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:21133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21133)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5a02ce0175e4c020).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L21332)

  apr_dbd_get_row: получить строку из набора результатов.

  **Результат:** 0 — успех, -1 — число строк выходит за пределы допустимого диапазона или данные завершены.

  **Форма вызова [`apr_dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L21332):**

  ```lm2
  db\sql\apr_util\dbd_get_row(input_driver input_pool input_res input_row input_rownum)
  ```

  **Реализация C:** [apr_dbd.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-334)

  Источник: [apr_dbd.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-309) · [Адаптер LMX: db.lm2:21317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21317) · [apr_dbd.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-319) · [Адаптер LMX: db.lm2:21317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21317)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4f118a40cefee3cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\column_blob`](../../docs/core_catalog/bindings/db.lm2#L27615)

  значения результатов запроса

  **Форма вызова [`sqlite3_column_blob`](../../docs/core_catalog/bindings/db.lm2#L27615):**

  ```lm2
  db\sql\sqlite3\column_blob(input_arg1 input_iCol)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Result Values From A Query

  Summary: <table border=0 cellpadding=0 cellspacing=0> <tr><td> sqlite3_column_blob <td>→<td>BLOB result <tr><td> sqlite3_column_double <td>→<td>REAL result <tr><td> sqlite3_column_int <td>→<td>32-bit INTEGER result <tr><td> sqlite3_column_int64 <td>→<td>64-bit INTEGER result <tr><td> sqlite3_column_text <td>→<td>UTF-8 TEXT result <tr><td> sqlite3_column_text16 <td>→<td>UTF-16 TEXT result <tr><td> sqlite3_column_value <td>→<td>The result as an unprotected sqlite3_value (`sqlite3_value`) object. <tr><td> <td> <td> <tr><td> sqlite3_column_bytes <td>→<td>Size of a BLOB or a UTF-8 TEXT result in bytes <tr><td> sqlite3_column_bytes16 <td>→ <td>Size of UTF-16 TEXT in bytes <tr><td> sqlite3_column_type <td>→<td>Default datatype of the result </table>

  Details:

  These routines return information about a single column of the current result row of a query. In every case the first argument is a pointer to the prepared statement that is being evaluated (the sqlite3_stmt* that was returned from `sqlite3_prepare_v2()` or one of its variants) and the second argument is the index of the column for which information should be returned. The leftmost column of the result set has the index 0. The number of columns in the result can be determined using `sqlite3_column_count()`.

  If the SQL statement does not currently point to a valid row, or if the column index is out of range, the result is undefined. These routines may only be called when the most recent call to `sqlite3_step()` has returned `SQLITE_ROW` and neither `sqlite3_reset()` nor `sqlite3_finalize()` have been called subsequently. If any of these routines are called after `sqlite3_reset()` or `sqlite3_finalize()` or after `sqlite3_step()` has returned something other than `SQLITE_ROW`, the results are undefined. If `sqlite3_step()` or `sqlite3_reset()` or `sqlite3_finalize()` are called from a different thread while any of these routines are pending, then the results are undefined.

  The first six interfaces (_blob, _double, _int, _int64, _text, and _text16) each return the value of a result column in a specific data format. If the result column is not initially in the requested format (for example, if the query returns an integer but the sqlite3_column_text() interface is used to extract the value) then an automatic type conversion is performed.

  The sqlite3_column_type() routine returns the datatype code (`SQLITE_INTEGER`) for the initial data type of the result column. The returned value is one of `SQLITE_INTEGER`, `SQLITE_FLOAT`, `SQLITE_TEXT`, `SQLITE_BLOB`, or `SQLITE_NULL`. The return value of sqlite3_column_type() can be used to decide which of the first six interface should be used to extract the column value.

  The value returned by sqlite3_column_type() is only meaningful if no automatic type conversions have occurred for the value in question. After a type conversion, the result of calling sqlite3_column_type() is undefined, though harmless. Future versions of SQLite may change the behavior of sqlite3_column_type() following a type conversion.

  If the result is a BLOB or a TEXT string, then the sqlite3_column_bytes() or sqlite3_column_bytes16() interfaces can be used to determine the size of that BLOB or string.

  If the result is a BLOB or UTF-8 string then the sqlite3_column_bytes() routine returns the number of bytes in that BLOB or string. If the result is a UTF-16 string, then sqlite3_column_bytes() converts the string to UTF-8 and then returns the number of bytes. If the result is a numeric value then sqlite3_column_bytes() uses `sqlite3_snprintf()` to convert that value to a UTF-8 string and returns the number of bytes in that string. If the result is NULL, then sqlite3_column_bytes() returns zero.

  If the result is a BLOB or UTF-16 string then the sqlite3_column_bytes16() routine returns the number of bytes in that BLOB or string. If the result is a UTF-8 string, then sqlite3_column_bytes16() converts the string to UTF-16 and then returns the number of bytes. If the result is a numeric value then sqlite3_column_bytes16() uses `sqlite3_snprintf()` to convert that value to a UTF-16 string and returns the number of bytes in that string. If the result is NULL, then sqlite3_column_bytes16() returns zero.

  The values returned by `sqlite3_column_bytes()` and `sqlite3_column_bytes16()` do not include the zero terminators at the end of the string. For clarity: the values returned by `sqlite3_column_bytes()` and `sqlite3_column_bytes16()` are the number of bytes in the string, not the number of characters.

  Strings returned by sqlite3_column_text() and sqlite3_column_text16(), even empty strings, are always zero-terminated. The return value from sqlite3_column_blob() for a zero-length BLOB is a NULL pointer.

  Strings returned by sqlite3_column_text16() always have the endianness which is native to the platform, regardless of the text encoding set for the database.

  Warning: The object returned by `sqlite3_column_value()` is an unprotected sqlite3_value object. In a multithreaded environment, an unprotected sqlite3_value object may only be used safely with `sqlite3_bind_value()` and `sqlite3_result_value()`. If the unprotected sqlite3_value object returned by `sqlite3_column_value()` is used in any other way, including calls to routines like `sqlite3_value_int()`, `sqlite3_value_text()`, or `sqlite3_value_bytes()`, the behavior is not threadsafe. Hence, the sqlite3_column_value() interface is normally only useful within the implementation of application-defined SQL functions or virtual tables, not within top-level application code.

  These routines may attempt to convert the datatype of the result. For example, if the internal representation is FLOAT and a text result is requested, `sqlite3_snprintf()` is used internally to perform the conversion automatically. The following table details the conversions that are applied:

  <table border="1"> <tr><th> Internal Type <th> Requested Type <th> Conversion

  <tr><td> NULL <td> INTEGER <td> Result is 0 <tr><td> NULL <td> FLOAT <td> Result is 0.0 <tr><td> NULL <td> TEXT <td> Result is a NULL pointer <tr><td> NULL <td> BLOB <td> Result is a NULL pointer <tr><td> INTEGER <td> FLOAT <td> Convert from integer to float <tr><td> INTEGER <td> TEXT <td> ASCII rendering of the integer <tr><td> INTEGER <td> BLOB <td> Same as INTEGER->TEXT <tr><td> FLOAT <td> INTEGER <td> CAST to INTEGER <tr><td> FLOAT <td> TEXT <td> ASCII rendering of the float <tr><td> FLOAT <td> BLOB <td> CAST to BLOB <tr><td> TEXT <td> INTEGER <td> CAST to INTEGER <tr><td> TEXT <td> FLOAT <td> CAST to REAL <tr><td> TEXT <td> BLOB <td> No change <tr><td> BLOB <td> INTEGER <td> CAST to INTEGER <tr><td> BLOB <td> FLOAT <td> CAST to REAL <tr><td> BLOB <td> TEXT <td> CAST to TEXT, ensure zero terminator </table>

  Note that when type conversions occur, pointers returned by prior calls to sqlite3_column_blob(), sqlite3_column_text(), and/or sqlite3_column_text16() may be invalidated. Type conversions and pointer invalidations might occur in the following cases:

  -  The initial content is a BLOB and sqlite3_column_text() or sqlite3_column_text16() is called. A zero-terminator might need to be added to the string.

  -  The initial content is UTF-8 text and sqlite3_column_bytes16() or sqlite3_column_text16() is called. The content must be converted to UTF-16.

  -  The initial content is UTF-16 text and sqlite3_column_bytes() or sqlite3_column_text() is called. The content must be converted to UTF-8.

  Conversions between UTF-16be and UTF-16le are always done in place and do not invalidate a prior pointer, though of course the content of the buffer that the prior pointer references will have been modified. Other kinds of conversion are done in place when it is possible, but sometimes they are not possible and in those cases prior pointers are invalidated.

  The safest policy is to invoke these routines in one of the following ways:

  - sqlite3_column_text() followed by sqlite3_column_bytes()

  - sqlite3_column_blob() followed by sqlite3_column_bytes()

  - sqlite3_column_text16() followed by sqlite3_column_bytes16()

  In other words, you should call sqlite3_column_text(), sqlite3_column_blob(), or sqlite3_column_text16() first to force the result into the desired format, then invoke sqlite3_column_bytes() or sqlite3_column_bytes16() to find the size of the result. Do not mix calls to sqlite3_column_text() or sqlite3_column_blob() with calls to sqlite3_column_bytes16(), and do not mix calls to sqlite3_column_text16() with calls to sqlite3_column_bytes().

  The pointers returned are valid until a type conversion occurs as described above, or until `sqlite3_step()` or `sqlite3_reset()` or `sqlite3_finalize()` is called. The memory space used to hold strings and BLOBs is freed automatically. Do not pass the pointers returned from `sqlite3_column_blob()`, `sqlite3_column_text()`, etc. into `sqlite3_free()`.

  As long as the input parameters are correct, these routines will only fail if an out-of-memory error occurs during a format conversion. Only the following subset of interfaces are subject to out-of-memory errors:

  -  sqlite3_column_blob()
  -  sqlite3_column_text()
  -  sqlite3_column_text16()
  -  sqlite3_column_bytes()
  -  sqlite3_column_bytes16()

  If an out-of-memory error occurs, then the return value from these routines is the same as if the column had contained an SQL NULL value. Valid SQL NULL returns can be distinguished from out-of-memory errors by invoking the `sqlite3_errcode()` immediately after the suspect return value is obtained and before any other SQLite interface is called on the same database connection.

  ************************* sqlite3_column_  *******************************
  * The following routines are used to access elements of the current row
  * in the result set.

  </details>

  **Реализация C:** [sqlite3.c:94692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94692)

  Источник: [sqlite3.c:94688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94688) · [sqlite3.h:5416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5416) · [Адаптер LMX: db.lm2:27604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_72d4037724e2cd70).

  **По теме:** [DevDocs: sqlite3_column_blob](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_blob](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_bytes`](../../docs/core_catalog/bindings/db.lm2#L27646)

  **Форма вызова [`sqlite3_column_bytes`](../../docs/core_catalog/bindings/db.lm2#L27646):**

  ```lm2
  db\sql\sqlite3\column_bytes(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94702)

  Источник: [sqlite3.h:5636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5636) · [Адаптер LMX: db.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27638) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27638)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_47549e91edd3301f).

  **По теме:** [DevDocs: sqlite3_column_bytes](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_bytes](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L27653)

  **Форма вызова [`sqlite3_column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L27653):**

  ```lm2
  db\sql\sqlite3\column_bytes16(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94707)

  Источник: [sqlite3.h:5637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5637) · [Адаптер LMX: db.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27638) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27638)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3ca2f579b2a1b6dd).

  **По теме:** [DevDocs: sqlite3_column_bytes16](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_bytes16](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_count`](../../docs/core_catalog/bindings/db.lm2#L29176)

  количество столбцов в наборе результатов

  **Форма вызова [`sqlite3_column_count`](../../docs/core_catalog/bindings/db.lm2#L29176):**

  ```lm2
  db\sql\sqlite3\column_count(input_pStmt)
  ```

  <a id="worked-capi_ffb29a2550f6ac79"></a>
  **Пример на LMX · `sqlite3_column_count`**

  Сравним результат `column_count` с порогом 16, включая саму границу.

  ```lm2
  int: measured := db\sql\sqlite3\column_count(pStmt)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Number Of Columns In A Result Set

  Return the number of columns in the result set returned by the prepared statement. If this routine returns 0, that means the prepared statement returns no data (for example an UPDATE). However, just because this routine returns a positive number does not mean that one or more rows of data will be returned. A SELECT statement will always have a positive sqlite3_column_count() but depending on the WHERE clause constraints and the table content, it might return no rows.

  See also: `sqlite3_data_count()`

  Return the number of columns in the result set for the statement pStmt.

  </details>

  **Реализация C:** [sqlite3.c:94577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94577)

  Источник: [sqlite3.c:94574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94574) · [sqlite3.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5151) · [Адаптер LMX: db.lm2:29166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29166)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ffb29a2550f6ac79).

  **По теме:** [DevDocs: sqlite3_column_count](https://devdocs.io/sqlite/c3ref/column_count) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_count](https://www.sqlite.org/c3ref/column_count.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_database_name`](../../docs/core_catalog/bindings/db.lm2#L27514)

  источник данных в результате запроса

  **Форма вызова [`sqlite3_column_database_name`](../../docs/core_catalog/bindings/db.lm2#L27514):**

  ```lm2
  db\sql\sqlite3\column_database_name(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Source Of Data In A Query Result

  These routines provide a means to determine the database, table, and table column that is the origin of a particular result column in a SELECT statement. The name of the database or table or column can be returned as either a UTF-8 or UTF-16 string. The _database_ routines return the database name, the _table_ routines return the table name, and the origin_ routines return the column name. The returned string is valid until the prepared statement is destroyed using `sqlite3_finalize()` or until the statement is automatically reprepared by the first call to `sqlite3_step()` for a particular run or until the same information is requested again in a different encoding.

  The names returned are the original un-aliased names of the database, table, and column.

  The first argument to these interfaces is a prepared statement. These functions return information about the Nth result column returned by the statement, where N is the second function argument. The left-most column is column 0 for these routines.

  If the Nth column returned by the statement is an expression or subquery and is not a column value, then all of these functions return NULL. These routines might also return NULL if a memory allocation error occurs. Otherwise, they return the name of the attached database, table, or column that query result column was extracted from.

  As with all other SQLite APIs, those whose names end with "16" return UTF-16 encoded strings and the other functions return UTF-8.

  These APIs are only available if the library was compiled with the `SQLITE_ENABLE_COLUMN_METADATA` C-preprocessor symbol.

  If two or more threads call one or more column metadata interfaces (`sqlite3_column_database_name`) for the same prepared statement and result column at the same time then the results are undefined.

  Return the name of the database from which a result column derives.
  * NULL is returned if the result column is an expression or constant or
  * anything else which is not an unambiguous reference to a database column.

  </details>

  **Реализация C:** [sqlite3.c:94900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94900)

  Источник: [sqlite3.c:94895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94895) · [sqlite3.h:5197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5197) · [Адаптер LMX: db.lm2:27492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_80834bdae9546cd0).

  **По теме:** [DevDocs: sqlite3_column_database_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_database_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L27555)

  **Форма вызова [`sqlite3_column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L27555):**

  ```lm2
  db\sql\sqlite3\column_database_name16(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:94904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94904)

  Источник: [sqlite3.h:5240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5240) · [Адаптер LMX: db.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27547) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f46bbc5c8435d8e3).

  **По теме:** [DevDocs: sqlite3_column_database_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_database_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_decltype`](../../docs/core_catalog/bindings/db.lm2#L27524)

  Объявленный datatype результата запроса

  **Форма вызова [`sqlite3_column_decltype`](../../docs/core_catalog/bindings/db.lm2#L27524):**

  ```lm2
  db\sql\sqlite3\column_decltype(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Declared Datatype Of A Query Result

  The first parameter is a prepared statement. If this statement is a SELECT statement and the Nth column of the returned result set of that SELECT is a table column (not an expression or subquery) then the declared type of the table column is returned. If the Nth column of the result set is an expression or subquery, then a NULL pointer is returned. The returned string is always UTF-8 encoded.

  For example, given the database schema:

  CREATE TABLE t1(c1 VARIANT);

  and the following statement to be compiled:

  SELECT c1 + 1, c1 FROM t1;

  this routine would return the string "VARIANT" for the second result column (i==1), and a NULL pointer for the first result column (i==0).

  SQLite uses dynamic run-time typing. So just because a column is declared to contain a particular type does not mean that the data stored in that column is of the declared type. SQLite is strongly typed, but the typing is dynamic not static. Type is associated with individual values, not with the containers used to hold those values.

  Return the column declaration type (if applicable) of the 'i'th column
  * of the result set of SQL statement pStmt.

  </details>

  **Реализация C:** [sqlite3.c:94884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94884)

  Источник: [sqlite3.c:94880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94880) · [sqlite3.h:5246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5246) · [Адаптер LMX: db.lm2:27492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cc85dc3763be6b5b).

  **По теме:** [DevDocs: sqlite3_column_decltype](https://devdocs.io/sqlite/c3ref/column_decltype) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_decltype](https://www.sqlite.org/c3ref/column_decltype.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L27562)

  **Форма вызова [`sqlite3_column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L27562):**

  ```lm2
  db\sql\sqlite3\column_decltype16(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:94888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94888)

  Источник: [sqlite3.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5277) · [Адаптер LMX: db.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27547) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_636d869264849513).

  **По теме:** [DevDocs: sqlite3_column_decltype16](https://devdocs.io/sqlite/c3ref/column_decltype) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_decltype16](https://www.sqlite.org/c3ref/column_decltype.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_double`](../../docs/core_catalog/bindings/db.lm2#L27634)

  **Форма вызова [`sqlite3_column_double`](../../docs/core_catalog/bindings/db.lm2#L27634):**

  ```lm2
  db\sql\sqlite3\column_double(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94712)

  Источник: [sqlite3.h:5630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5630) · [Адаптер LMX: db.lm2:27626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27626) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_57cbf18afd047b90).

  **По теме:** [DevDocs: sqlite3_column_double](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_double](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_int`](../../docs/core_catalog/bindings/db.lm2#L27660)

  **Форма вызова [`sqlite3_column_int`](../../docs/core_catalog/bindings/db.lm2#L27660):**

  ```lm2
  db\sql\sqlite3\column_int(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94717)

  Источник: [sqlite3.h:5631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5631) · [Адаптер LMX: db.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27638) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27638)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_61418369c7dc0b0e).

  **По теме:** [DevDocs: sqlite3_column_int](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_int](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_int64`](../../docs/core_catalog/bindings/db.lm2#L27691)

  **Форма вызова [`sqlite3_column_int64`](../../docs/core_catalog/bindings/db.lm2#L27691):**

  ```lm2
  db\sql\sqlite3\column_int64(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94722)

  Источник: [sqlite3.h:5632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5632) · [Адаптер LMX: db.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27683) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e0efa67849c4d3f5).

  **По теме:** [DevDocs: sqlite3_column_int64](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_int64](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_name`](../../docs/core_catalog/bindings/db.lm2#L27476)

  Имена столбцов в наборе результатов

  **Форма вызова [`sqlite3_column_name`](../../docs/core_catalog/bindings/db.lm2#L27476):**

  ```lm2
  db\sql\sqlite3\column_name(input_arg1 input_N)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Column Names In A Result Set

  These routines return the name assigned to a particular column in the result set of a SELECT statement. The sqlite3_column_name() interface returns a pointer to a zero-terminated UTF-8 string and sqlite3_column_name16() returns a pointer to a zero-terminated UTF-16 string. The first parameter is the prepared statement that implements the SELECT statement. The second parameter is the column number. The leftmost column is number 0.

  The returned string pointer is valid until either the prepared statement is destroyed by `sqlite3_finalize()` or until the statement is automatically reprepared by the first call to `sqlite3_step()` for a particular run or until the next call to sqlite3_column_name() or sqlite3_column_name16() on the same column.

  If sqlite3_malloc() fails during the processing of either routine (for example during a conversion from UTF-8 to UTF-16) then a NULL pointer is returned.

  The name of a result column is the value of the "AS" clause for that column, if there is an AS clause. If there is no AS clause then the name of the column is unspecified and may change from one release of SQLite to the next.

  Return the name of the Nth column of the result set returned by SQL
  * statement pStmt.

  </details>

  **Реализация C:** [sqlite3.c:94861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94861)

  Источник: [sqlite3.c:94857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94857) · [sqlite3.h:5167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5167) · [Адаптер LMX: db.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27464)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b7a814dfb32052f7).

  **По теме:** [DevDocs: sqlite3_column_name](https://devdocs.io/sqlite/c3ref/column_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_name](https://www.sqlite.org/c3ref/column_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_name16`](../../docs/core_catalog/bindings/db.lm2#L27488)

  **Форма вызова [`sqlite3_column_name16`](../../docs/core_catalog/bindings/db.lm2#L27488):**

  ```lm2
  db\sql\sqlite3\column_name16(input_arg1 input_N)
  ```

  **Реализация C:** [sqlite3.c:94865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94865)

  Источник: [sqlite3.h:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5195) · [Адаптер LMX: db.lm2:27480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27480) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0990cd1c1bfae190).

  **По теме:** [DevDocs: sqlite3_column_name16](https://devdocs.io/sqlite/c3ref/column_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_name16](https://www.sqlite.org/c3ref/column_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L27534)

  * Возвращает имя столбца таблицы, из которого получается столбец результата. * NULL возвращается, если столбец результата является выражением, константой или * чем-то еще, что не является однозначной ссылкой на столбец базы данных.

  **Форма вызова [`sqlite3_column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L27534):**

  ```lm2
  db\sql\sqlite3\column_origin_name(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:94928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94928)

  Источник: [sqlite3.c:94923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94923) · [sqlite3.h:5243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5243) · [Адаптер LMX: db.lm2:27492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6b89285cac853d1b).

  **По теме:** [DevDocs: sqlite3_column_origin_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_origin_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L27569)

  **Форма вызова [`sqlite3_column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L27569):**

  ```lm2
  db\sql\sqlite3\column_origin_name16(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:94932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94932)

  Источник: [sqlite3.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5244) · [Адаптер LMX: db.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27547) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3b6eb13f739f0b31).

  **По теме:** [DevDocs: sqlite3_column_origin_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_origin_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_table_name`](../../docs/core_catalog/bindings/db.lm2#L27543)

  * Возвращает имя таблицы, из которой получается столбец результатов. * NULL возвращается, если столбец результата является выражением, константой или * чем-то еще, что не является однозначной ссылкой на столбец базы данных.

  **Форма вызова [`sqlite3_column_table_name`](../../docs/core_catalog/bindings/db.lm2#L27543):**

  ```lm2
  db\sql\sqlite3\column_table_name(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:94914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94914)

  Источник: [sqlite3.c:94909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94909) · [sqlite3.h:5241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5241) · [Адаптер LMX: db.lm2:27492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0c950e0eba145f54).

  **По теме:** [DevDocs: sqlite3_column_table_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_table_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L27576)

  **Форма вызова [`sqlite3_column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L27576):**

  ```lm2
  db\sql\sqlite3\column_table_name16(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:94918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94918)

  Источник: [sqlite3.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5242) · [Адаптер LMX: db.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27547) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_06d442d90f15b0a0).

  **По теме:** [DevDocs: sqlite3_column_table_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_table_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_text`](../../docs/core_catalog/bindings/db.lm2#L27600)

  **Форма вызова [`sqlite3_column_text`](../../docs/core_catalog/bindings/db.lm2#L27600):**

  ```lm2
  db\sql\sqlite3\column_text(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94727)

  Источник: [sqlite3.h:5633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5633) · [Адаптер LMX: db.lm2:27592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27592) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e7c2168a0941e6f9).

  **По теме:** [DevDocs: sqlite3_column_text](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_text](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_text16`](../../docs/core_catalog/bindings/db.lm2#L27622)

  **Форма вызова [`sqlite3_column_text16`](../../docs/core_catalog/bindings/db.lm2#L27622):**

  ```lm2
  db\sql\sqlite3\column_text16(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94742)

  Источник: [sqlite3.h:5634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5634) · [Адаптер LMX: db.lm2:27604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27604) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_84d4fe72f863306f).

  **По теме:** [DevDocs: sqlite3_column_text16](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_text16](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_type`](../../docs/core_catalog/bindings/db.lm2#L27667)

  **Форма вызова [`sqlite3_column_type`](../../docs/core_catalog/bindings/db.lm2#L27667):**

  ```lm2
  db\sql\sqlite3\column_type(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94748)

  Источник: [sqlite3.h:5638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5638) · [Адаптер LMX: db.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27638) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27638)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_752d4f8105100099).

  **По теме:** [DevDocs: sqlite3_column_type](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_type](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_value`](../../docs/core_catalog/bindings/db.lm2#L27679)

  **Форма вызова [`sqlite3_column_value`](../../docs/core_catalog/bindings/db.lm2#L27679):**

  ```lm2
  db\sql\sqlite3\column_value(input_arg1 input_iCol)
  ```

  **Реализация C:** [sqlite3.c:94732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94732)

  Источник: [sqlite3.h:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5635) · [Адаптер LMX: db.lm2:27671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27671) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:27671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27671)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d7c6ba696860c3e9).

  **По теме:** [DevDocs: sqlite3_column_value](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_value](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Значения аргументов

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | arg1 — значение sqlite3_value, которое читают, копируют или освобождают. У sqlite3_value_pointer arg2 задаёт имя типа для проверки хранимого указателя. |

- [`db\sql\value_blob`](../../docs/core_catalog/bindings/db.lm2#L29316)

  Получение значений SQL

  **Форма вызова [`sqlite3_value_blob`](../../docs/core_catalog/bindings/db.lm2#L29316):**

  ```lm2
  db\sql\sqlite3\value_blob(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtaining SQL Values

  Summary: <table border=0 cellpadding=0 cellspacing=0> <tr><td> sqlite3_value_blob <td>→<td>BLOB value <tr><td> sqlite3_value_double <td>→<td>REAL value <tr><td> sqlite3_value_int <td>→<td>32-bit INTEGER value <tr><td> sqlite3_value_int64 <td>→<td>64-bit INTEGER value <tr><td> sqlite3_value_pointer <td>→<td>Pointer value <tr><td> sqlite3_value_text <td>→<td>UTF-8 TEXT value <tr><td> sqlite3_value_text16 <td>→<td>UTF-16 TEXT value in the native byteorder <tr><td> sqlite3_value_text16be <td>→<td>UTF-16be TEXT value <tr><td> sqlite3_value_text16le <td>→<td>UTF-16le TEXT value <tr><td> <td> <td> <tr><td> sqlite3_value_bytes <td>→<td>Size of a BLOB or a UTF-8 TEXT in bytes <tr><td> sqlite3_value_bytes16 <td>→ <td>Size of UTF-16 TEXT in bytes <tr><td> sqlite3_value_type <td>→<td>Default datatype of the value <tr><td> sqlite3_value_numeric_type <td>→ <td>Best numeric datatype of the value <tr><td> sqlite3_value_nochange <td>→ <td>True if the column is unchanged in an UPDATE against a virtual table. <tr><td> sqlite3_value_frombind <td>→ <td>True if value originated from a bound parameter </table>

  Details:

  These routines extract type, size, and content information from protected sqlite3_value objects. Protected sqlite3_value objects are used to pass parameter information into the functions that implement application-defined SQL functions and virtual tables.

  These routines work only with protected sqlite3_value objects. Any attempt to use these routines on an unprotected sqlite3_value is not threadsafe.

  These routines work just like the corresponding column access functions except that these routines take a single protected sqlite3_value object pointer instead of a sqlite3_stmt* pointer and an integer column number.

  The sqlite3_value_text16() interface extracts a UTF-16 string in the native byte-order of the host machine. The sqlite3_value_text16be() and sqlite3_value_text16le() interfaces extract UTF-16 strings as big-endian and little-endian respectively.

  If `sqlite3_value` object V was initialized using sqlite3_bind_pointer(S,I,P,X,D) or sqlite3_result_pointer(C,P,X,D) and if X and Y are strings that compare equal according to strcmp(X,Y), then sqlite3_value_pointer(V,Y) will return the pointer P. Otherwise, sqlite3_value_pointer(V,Y) returns a NULL. The sqlite3_bind_pointer() routine is part of the pointer passing interface added for SQLite 3.20.0.

  The sqlite3_value_type(V) interface returns the datatype code (`SQLITE_INTEGER`) for the initial datatype of the `sqlite3_value` object V. The returned value is one of `SQLITE_INTEGER`, `SQLITE_FLOAT`, `SQLITE_TEXT`, `SQLITE_BLOB`, or `SQLITE_NULL`. Other interfaces might change the datatype for an sqlite3_value object. For example, if the datatype is initially SQLITE_INTEGER and sqlite3_value_text(V) is called to extract a text value for that integer, then subsequent calls to sqlite3_value_type(V) might return SQLITE_TEXT. Whether or not a persistent internal datatype conversion occurs is undefined and may change from one release of SQLite to the next.

  The sqlite3_value_numeric_type() interface attempts to apply numeric affinity to the value. This means that an attempt is made to convert the value to an integer or floating point. If such a conversion is possible without loss of information (in other words, if the value is a string that looks like a number) then the conversion is performed. Otherwise no conversion occurs. The datatype (`SQLITE_INTEGER`) after conversion is returned.

  Within the xUpdate method of a virtual table, the sqlite3_value_nochange(X) interface returns true if and only if the column corresponding to X is unchanged by the UPDATE operation that the xUpdate method call was invoked to implement and if the prior xColumn method call that was invoked to extract the value for that column returned without setting a result (probably because it queried `sqlite3_vtab_nochange()` and found that the column was unchanging). Within an xUpdate method, any value for which sqlite3_value_nochange(X) is true will in all other respects appear to be a NULL value.

  If sqlite3_value_nochange(X) is invoked anywhere other than within an xUpdate method call for an UPDATE statement, then the return value is arbitrary and meaningless.

  The sqlite3_value_frombind(X) interface returns non-zero if the value X originated from one of the sqlite3_bind() (`sqlite3_bind_int`) interfaces. If X comes from an SQL literal value, or a table column, or an expression, then sqlite3_value_frombind(X) returns zero.

  Please pay particular attention to the fact that the pointer returned from `sqlite3_value_blob()`, `sqlite3_value_text()`, or `sqlite3_value_text16()` can be invalidated by a subsequent call to `sqlite3_value_bytes()`, `sqlite3_value_bytes16()`, `sqlite3_value_text()`, or `sqlite3_value_text16()`.

  These routines must be called from the same thread as the SQL function that supplied the sqlite3_value* parameters.

  As long as the input parameter is correct, these routines can only fail if an out-of-memory error occurs while trying to do a UTF8→UTF16 or UTF16→UTF8 conversion. If an out-of-memory error occurs, then the return value from these routines is the same as if the column had contained an SQL NULL value.

  If the input sqlite3_value was not obtained from `sqlite3_value_dup()`, then valid SQL NULL returns can also be distinguished from out-of-memory errors after extracting the value by invoking the `sqlite3_errcode()` immediately after the suspicious return value is obtained and before any other SQLite interface is called on the same database connection. If the input sqlite3_value was obtained from sqlite3_value_dup() then it is disconnected from the database connection and so sqlite3_errcode() will not work.

  In that case, the only way to distinguish an out-of-memory condition from a true SQL NULL is to invoke sqlite3_value_type() on the input to see if it is NULL prior to trying to extract the value.

  ************************* sqlite3_value_  *******************************
  * The following routines extract information from a Mem or sqlite3_value
  * structure.

  </details>

  **Реализация C:** [sqlite3.c:93432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93432)

  Источник: [sqlite3.c:93428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93428) · [sqlite3.h:6061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6061) · [Адаптер LMX: db.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29306)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4c9fc04ef8337d24).

  **По теме:** [DevDocs: sqlite3_value_blob](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_blob](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_bytes`](../../docs/core_catalog/bindings/db.lm2#L29354)

  **Форма вызова [`sqlite3_value_bytes`](../../docs/core_catalog/bindings/db.lm2#L29354):**

  ```lm2
  db\sql\sqlite3\value_bytes(input_arg1)
  ```

  <a id="worked-capi_0c830145bc50ce2a"></a>
  **Пример на LMX · `sqlite3_value_bytes`**

  Сравним результат `value_bytes` с порогом 16, включая саму границу.

  ```lm2
  int: measured := db\sql\sqlite3\value_bytes(inputSqlite3Value1)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [sqlite3.c:93445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93445)

  Источник: [sqlite3.h:6194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6194) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0c830145bc50ce2a).

  **По теме:** [DevDocs: sqlite3_value_bytes](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_bytes](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L29360)

  **Форма вызова [`sqlite3_value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L29360):**

  ```lm2
  db\sql\sqlite3\value_bytes16(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93448)

  Источник: [sqlite3.h:6195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6195) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a58f462c3bb15762).

  **По теме:** [DevDocs: sqlite3_value_bytes16](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_bytes16](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_double`](../../docs/core_catalog/bindings/db.lm2#L29344)

  **Форма вызова [`sqlite3_value_double`](../../docs/core_catalog/bindings/db.lm2#L29344):**

  ```lm2
  db\sql\sqlite3\value_double(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93451)

  Источник: [sqlite3.h:6186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6186) · [Адаптер LMX: db.lm2:29338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29338) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29338)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a1acf6f09bd68eb6).

  **По теме:** [DevDocs: sqlite3_value_double](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_double](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_dup`](../../docs/core_catalog/bindings/db.lm2#L28471)

  копирование и освобождение значений SQL

  **Форма вызова [`sqlite3_value_dup`](../../docs/core_catalog/bindings/db.lm2#L28471):**

  ```lm2
  db\sql\sqlite3\value_dup(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Copy And Free SQL Values

  The sqlite3_value_dup(V) interface makes a copy of the `sqlite3_value` object V and returns a pointer to that copy. The `sqlite3_value` returned is a protected sqlite3_value object even if the input is not. The sqlite3_value_dup(V) interface returns NULL if V is NULL or if a memory allocation fails. If V is a pointer value, then the result of sqlite3_value_dup(V) is a NULL value.

  The sqlite3_value_free(V) interface frees an `sqlite3_value` object previously obtained from `sqlite3_value_dup()`. If V is a NULL pointer then sqlite3_value_free(V) is a harmless no-op.

  Make a copy of an sqlite3_value object

  </details>

  **Реализация C:** [sqlite3.c:93595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93595)

  Источник: [sqlite3.c:93593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93593) · [sqlite3.h:6242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6242) · [Адаптер LMX: db.lm2:28461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4ca5611a12b0ba61).

  **По теме:** [DevDocs: sqlite3_value_dup](https://devdocs.io/sqlite/c3ref/value_dup) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_dup](https://www.sqlite.org/c3ref/value_dup.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_encoding`](../../docs/core_catalog/bindings/db.lm2#L29370)

  сообщает о состоянии внутренней кодировки текста object sqlite3_value

  **Форма вызова [`sqlite3_value_encoding`](../../docs/core_catalog/bindings/db.lm2#L29370):**

  ```lm2
  db\sql\sqlite3\value_encoding(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Report the internal text encoding state of an sqlite3_value object

  The sqlite3_value_encoding(X) interface returns one of `SQLITE_UTF8`, `SQLITE_UTF16BE`, or `SQLITE_UTF16LE` according to the current text encoding of the value X, assuming that X has type TEXT. If sqlite3_value_type(X) returns something other than SQLITE_TEXT, then the return value from sqlite3_value_encoding(X) is meaningless. Calls to sqlite3_value_text(X), sqlite3_value_text16(X), sqlite3_value_text16be(X), sqlite3_value_text16le(X), sqlite3_value_bytes(X), or sqlite3_value_bytes16(X) might change the encoding of the value X and thus change the return from subsequent calls to sqlite3_value_encoding(X).

  This routine is intended for used by applications that test and validate the SQLite implementation. This routine is inquiring about the opaque internal state of an `sqlite3_value` object. Ordinary applications should not need to know what the internal state of an sqlite3_value object is and hence should not need to use this interface.

  </details>

  **Реализация C:** [sqlite3.c:93579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93579)

  Источник: [sqlite3.h:6201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6201) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348) · [sqlite3.h:6222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6222) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b4afd1ddbac6dbd2).

  **По теме:** [DevDocs: sqlite3_value_encoding](https://devdocs.io/sqlite/c3ref/value_encoding) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_encoding](https://www.sqlite.org/c3ref/value_encoding.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_free`](../../docs/core_catalog/bindings/db.lm2#L29441)

  Уничтожьте object sqlite3_value, ранее полученный из * sqlite3_value_dup().

  **Форма вызова [`sqlite3_value_free`](../../docs/core_catalog/bindings/db.lm2#L29441):**

  ```lm2
  db\sql\sqlite3\value_free(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93621)

  Источник: [sqlite3.c:93618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93618) · [sqlite3.h:6258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6258) · [Адаптер LMX: db.lm2:29435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29435)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_11d9f3296cb4a257).

  **По теме:** [DevDocs: sqlite3_value_free](https://devdocs.io/sqlite/c3ref/value_dup) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_free](https://www.sqlite.org/c3ref/value_dup.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_int`](../../docs/core_catalog/bindings/db.lm2#L29383)

  **Форма вызова [`sqlite3_value_int`](../../docs/core_catalog/bindings/db.lm2#L29383):**

  ```lm2
  db\sql\sqlite3\value_int(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93454)

  Источник: [sqlite3.h:6187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6187) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3dad42fb439d7633).

  **По теме:** [DevDocs: sqlite3_value_int](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_int](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_int64`](../../docs/core_catalog/bindings/db.lm2#L29417)

  **Форма вызова [`sqlite3_value_int64`](../../docs/core_catalog/bindings/db.lm2#L29417):**

  ```lm2
  db\sql\sqlite3\value_int64(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93457)

  Источник: [sqlite3.h:6188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6188) · [Адаптер LMX: db.lm2:29411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29411) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29411)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_63574890f61e7beb).

  **По теме:** [DevDocs: sqlite3_value_int64](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_int64](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_nochange`](../../docs/core_catalog/bindings/db.lm2#L29390)

  Возвращайте true, если parameter xUpdate представляет неизмененный столбец.

  **Форма вызова [`sqlite3_value_nochange`](../../docs/core_catalog/bindings/db.lm2#L29390):**

  ```lm2
  db\sql\sqlite3\value_nochange(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93584)

  Источник: [sqlite3.c:93583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93583) · [sqlite3.h:6198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6198) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_07db8a901037274f).

  **По теме:** [DevDocs: sqlite3_value_nochange](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_nochange](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L29399)

  * Попробуйте преобразовать type argument function или столбца результата * в числовое представление. Используйте INTEGER или REAL, в зависимости от *, который подходит. Но выполняйте преобразование только в том случае, если это возможно * без потери информации и возвращайте измененный type argument.

  **Форма вызова [`sqlite3_value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L29399):**

  ```lm2
  db\sql\sqlite3\value_numeric_type(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:96712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-96712)

  Источник: [sqlite3.c:96706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-96706) · [sqlite3.h:6197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6197) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_dd480cc699a0199e).

  **По теме:** [DevDocs: sqlite3_value_numeric_type](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_numeric_type](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_pointer`](../../docs/core_catalog/bindings/db.lm2#L28127)

  **Форма вызова [`sqlite3_value_pointer`](../../docs/core_catalog/bindings/db.lm2#L28127):**

  ```lm2
  db\sql\sqlite3\value_pointer(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:93464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93464)

  Источник: [sqlite3.h:6189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6189) · [Адаптер LMX: db.lm2:28119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28119) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:28119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d59e308493721553).

  **По теме:** [DevDocs: sqlite3_value_pointer](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_pointer](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_subtype`](../../docs/core_catalog/bindings/db.lm2#L29431)

  поиск подтипа значений SQL

  **Форма вызова [`sqlite3_value_subtype`](../../docs/core_catalog/bindings/db.lm2#L29431):**

  ```lm2
  db\sql\sqlite3\value_subtype(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Finding The Subtype Of SQL Values

  The sqlite3_value_subtype(V) function returns the subtype for an application-defined SQL function argument V. The subtype information can be used to pass a limited amount of context from one SQL function to another. Use the `sqlite3_result_subtype()` routine to set the subtype for the return value of an SQL function.

  Every application-defined SQL function that invokes this interface should include the `SQLITE_SUBTYPE` property in the text encoding argument when the function is registered (`sqlite3_create_function`). If the `SQLITE_SUBTYPE` property is omitted, then sqlite3_value_subtype() might return zero instead of the upstream subtype in some corner cases.

  </details>

  **Реализация C:** [sqlite3.c:93460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93460)

  Источник: [sqlite3.h:6224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6224) · [Адаптер LMX: db.lm2:29421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29421) · [sqlite3.h:6240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6240) · [Адаптер LMX: db.lm2:29421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f77a4460e4219f95).

  **По теме:** [DevDocs: sqlite3_value_subtype](https://devdocs.io/sqlite/c3ref/value_subtype) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_subtype](https://www.sqlite.org/c3ref/value_subtype.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text`](../../docs/core_catalog/bindings/db.lm2#L29302)

  **Форма вызова [`sqlite3_value_text`](../../docs/core_catalog/bindings/db.lm2#L29302):**

  ```lm2
  db\sql\sqlite3\value_text(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93477)

  Источник: [sqlite3.h:6190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6190) · [Адаптер LMX: db.lm2:29296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29296) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29296)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3f4c3b5618e1b1bf).

  **По теме:** [DevDocs: sqlite3_value_text](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_text](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16`](../../docs/core_catalog/bindings/db.lm2#L29322)

  **Форма вызова [`sqlite3_value_text16`](../../docs/core_catalog/bindings/db.lm2#L29322):**

  ```lm2
  db\sql\sqlite3\value_text16(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93481)

  Источник: [sqlite3.h:6191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6191) · [Адаптер LMX: db.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29306) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29306)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_563ec99176610652).

  **По теме:** [DevDocs: sqlite3_value_text16](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_text16](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16be`](../../docs/core_catalog/bindings/db.lm2#L29328)

  **Форма вызова [`sqlite3_value_text16be`](../../docs/core_catalog/bindings/db.lm2#L29328):**

  ```lm2
  db\sql\sqlite3\value_text16be(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93484)

  Источник: [sqlite3.h:6193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6193) · [Адаптер LMX: db.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29306) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29306)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3b94f300e3207312).

  **По теме:** [DevDocs: sqlite3_value_text16be](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_text16be](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16le`](../../docs/core_catalog/bindings/db.lm2#L29334)

  **Форма вызова [`sqlite3_value_text16le`](../../docs/core_catalog/bindings/db.lm2#L29334):**

  ```lm2
  db\sql\sqlite3\value_text16le(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93487)

  Источник: [sqlite3.h:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6192) · [Адаптер LMX: db.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29306) · [sqlite3.h:4854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4854) · [Адаптер LMX: db.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29306)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8bde025371599ded).

  **По теме:** [DevDocs: sqlite3_value_text16le](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_text16le](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_type`](../../docs/core_catalog/bindings/db.lm2#L29407)

  EVIDENCE-OF: R-12793-43283 Каждое значение в SQLite имеет один из пяти * основных datatype: 64-битное integer со знаком 64-bit IEEE string числа с плавающей * точкой BLOB NULL

  **Форма вызова [`sqlite3_value_type`](../../docs/core_catalog/bindings/db.lm2#L29407):**

  ```lm2
  db\sql\sqlite3\value_type(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93495)

  Источник: [sqlite3.c:93491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93491) · [sqlite3.h:6196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6196) · [Адаптер LMX: db.lm2:29348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3d7f745a6a009229).

  **По теме:** [DevDocs: sqlite3_value_type](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_type](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Результат пользовательской функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 — контекст пользовательской функции. Следующий аргумент задаёт результат; text/blob принимают данные, длину и правило освобождения. В text64 z/n — текст и число байтов, encoding — кодировка. |

- [`db\sql\result_blob`](../../docs/core_catalog/bindings/db.lm2#L26240)

  Установка результата function SQL

  **Форма вызова [`sqlite3_result_blob`](../../docs/core_catalog/bindings/db.lm2#L26240):**

  ```lm2
  db\sql\sqlite3\result_blob(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Setting The Result Of An SQL Function

  These routines are used by the xFunc or xFinal callbacks that implement SQL functions and aggregates. See `sqlite3_create_function()` and `sqlite3_create_function16()` for additional information.

  These functions work very much like the parameter binding family of functions used to bind values to host parameters in prepared statements. Refer to the SQL parameter documentation for additional information.

  The sqlite3_result_blob() interface sets the result from an application-defined function to be the BLOB whose content is pointed to by the second parameter and which is N bytes long where N is the third parameter.

  The sqlite3_result_zeroblob(C,N) and sqlite3_result_zeroblob64(C,N) interfaces set the result of the application-defined function to be a BLOB containing all zero bytes and N bytes in size. The zeroblob64(C,N) interface returns a result code, which is normally `SQLITE_OK` but might be some other value if the requested operation could not be complete, for example if insufficient memory is available or if the value of N is out of range.

  The sqlite3_result_double() interface sets the result from an application-defined function to be a floating point value specified by its 2nd argument.

  The sqlite3_result_error() and sqlite3_result_error16() functions cause the implemented SQL function to throw an exception. SQLite uses the string pointed to by the 2nd parameter of sqlite3_result_error() or sqlite3_result_error16() as the text of an error message. SQLite interprets the error message string from sqlite3_result_error() as UTF-8.

  SQLite interprets the string from sqlite3_result_error16() as UTF-16 using the same byte-order determination rules as `sqlite3_bind_text16()`. If the third parameter to sqlite3_result_error() or sqlite3_result_error16() is negative then SQLite takes as the error message all text up through the first zero character. If the third parameter to sqlite3_result_error() or sqlite3_result_error16() is non-negative then SQLite takes that many bytes (not characters) from the 2nd parameter as the error message.

  The sqlite3_result_error() and sqlite3_result_error16() routines make a private copy of the error message text before they return. Hence, the calling function can deallocate or modify the text after they return without harm. The sqlite3_result_error_code() function changes the error code returned by SQLite as a result of an error in a function.

  By default, the error code is SQLITE_ERROR. A subsequent call to sqlite3_result_error() or sqlite3_result_error16() resets the error code to SQLITE_ERROR.

  The sqlite3_result_error_toobig() interface causes SQLite to throw an error indicating that a string or BLOB is too long to represent.

  The sqlite3_result_error_nomem() interface causes SQLite to throw an error indicating that a memory allocation failed.

  The sqlite3_result_int() interface sets the return value of the application-defined function to be the 32-bit signed integer value given in the 2nd argument. The sqlite3_result_int64() interface sets the return value of the application-defined function to be the 64-bit signed integer value given in the 2nd argument.

  The sqlite3_result_null() interface sets the return value of the application-defined function to be NULL.

  The sqlite3_result_text(), sqlite3_result_text16(), sqlite3_result_text16le(), and sqlite3_result_text16be() interfaces set the return value of the application-defined function to be a text string which is represented as UTF-8, UTF-16 native byte order, UTF-16 little endian, or UTF-16 big endian, respectively. The sqlite3_result_text64(C,Z,N,D,E) interface sets the return value of an application-defined function to be a text string in an encoding specified the E parameter, which must be one of `SQLITE_UTF8`, `SQLITE_UTF8_ZT`, `SQLITE_UTF16`, `SQLITE_UTF16BE`, or `SQLITE_UTF16LE`.

  The special value `SQLITE_UTF8_ZT` means that the result text is both UTF-8 and zero-terminated. In other words, SQLITE_UTF8_ZT means that the Z array holds at least N+1 bytes and that the Z[N] is zero. SQLite takes the text result from the application from the 2nd parameter of the sqlite3_result_text* interfaces.

  If the 3rd parameter to any of the sqlite3_result_text* interfaces other than sqlite3_result_text64() is negative, then SQLite computes the string length itself by searching the 2nd parameter for the first zero character. If the 3rd parameter to the sqlite3_result_text* interfaces is non-negative, then as many bytes (not characters) of the text pointed to by the 2nd parameter are taken as the application-defined function result. If the 3rd parameter is non-negative, then it must be the byte offset into the string where the NUL terminator would appear if the string were NUL terminated.

  If any NUL characters occur in the string at a byte offset that is less than the value of the 3rd parameter, then the resulting string will contain embedded NULs and the result of expressions operating on strings with embedded NULs is undefined. If the 4th parameter to the sqlite3_result_text* interfaces or sqlite3_result_blob is a non-NULL pointer, then SQLite calls that function as the destructor on the text or BLOB result when it has finished using that result.

  If the 4th parameter to the sqlite3_result_text* interfaces or to sqlite3_result_blob is the special constant SQLITE_STATIC, then SQLite assumes that the text or BLOB result is in constant space and does not copy the content of the parameter nor call a destructor on the content when it has finished using that result. If the 4th parameter to the sqlite3_result_text* interfaces or sqlite3_result_blob is the special constant SQLITE_TRANSIENT then SQLite makes a copy of the result into space obtained from `sqlite3_malloc()` before it returns.

  For the sqlite3_result_text16(), sqlite3_result_text16le(), and sqlite3_result_text16be() routines, and for sqlite3_result_text64() when the encoding is not UTF8, if the input UTF16 begins with a byte-order mark (BOM, U+FEFF) then the BOM is removed from the string and the rest of the string is interpreted according to the byte-order specified by the BOM. The byte-order specified by the BOM at the beginning of the text overrides the byte-order specified by the interface procedure.

  So, for example, if sqlite3_result_text16le() is invoked with text that begins with bytes 0xfe, 0xff (a big-endian byte-order mark) then the first two bytes of input are skipped and the remaining input is interpreted as UTF16BE text.

  For UTF16 input text to the sqlite3_result_text16(), sqlite3_result_text16be(), sqlite3_result_text16le(), and sqlite3_result_text64() routines, if the text contains invalid UTF16 characters, the invalid characters might be converted into the unicode replacement character, U+FFFD.

  The sqlite3_result_value() interface sets the result of the application-defined function to be a copy of the unprotected sqlite3_value object specified by the 2nd parameter. The sqlite3_result_value() interface makes a copy of the `sqlite3_value` so that the `sqlite3_value` specified in the parameter may change or be deallocated after sqlite3_result_value() returns without harm. A protected sqlite3_value object may always be used where an unprotected sqlite3_value object is required, so either kind of `sqlite3_value` object can be used with this interface.

  The sqlite3_result_pointer(C,P,T,D) interface sets the result to an SQL NULL value, just like sqlite3_result_null(C), except that it also associates the host-language pointer P or type T with that NULL value such that the pointer can be retrieved within an application-defined SQL function using `sqlite3_value_pointer()`. If the D parameter is not NULL, then it is a pointer to a destructor for the P parameter. SQLite invokes D with P as its only argument when SQLite is finished with P. The T parameter should be a static string and preferably a string literal. The sqlite3_result_pointer() routine is part of the pointer passing interface added for SQLite 3.20.0.

  If these routines are called from within a different thread than the one containing the application-defined function that received the `sqlite3_context` pointer, the results are undefined.

  </details>

  **Реализация C:** [sqlite3.c:93704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93704)

  Источник: [sqlite3.h:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6481) · [Адаптер LMX: db.lm2:26223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26223) · [sqlite3.h:6636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6636) · [Адаптер LMX: db.lm2:26223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_97b75aca47855b00).

  **По теме:** [DevDocs: sqlite3_result_blob](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_blob](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_blob64`](../../docs/core_catalog/bindings/db.lm2#L26312)

  **Форма вызова [`sqlite3_result_blob64`](../../docs/core_catalog/bindings/db.lm2#L26312):**

  ```lm2
  db\sql\sqlite3\result_blob64(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [sqlite3.c:93720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93720)

  Источник: [sqlite3.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6637) · [Адаптер LMX: db.lm2:26299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26299) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c4dc7955837f23dd).

  **По теме:** [DevDocs: sqlite3_result_blob64](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_blob64](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_double`](../../docs/core_catalog/bindings/db.lm2#L26324)

  **Форма вызова [`sqlite3_result_double`](../../docs/core_catalog/bindings/db.lm2#L26324):**

  ```lm2
  db\sql\sqlite3\result_double(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:93740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93740)

  Источник: [sqlite3.h:6639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6639) · [Адаптер LMX: db.lm2:26317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26317) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e80c9462b33f7e85).

  **По теме:** [DevDocs: sqlite3_result_double](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_double](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error`](../../docs/core_catalog/bindings/db.lm2#L26164)

  **Форма вызова [`sqlite3_result_error`](../../docs/core_catalog/bindings/db.lm2#L26164):**

  ```lm2
  db\sql\sqlite3\result_error(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:93747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93747)

  Источник: [sqlite3.h:6640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6640) · [Адаптер LMX: db.lm2:26153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26153) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_eb92d97ee242a7e3).

  **По теме:** [DevDocs: sqlite3_result_error](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error16`](../../docs/core_catalog/bindings/db.lm2#L26218)

  **Форма вызова [`sqlite3_result_error16`](../../docs/core_catalog/bindings/db.lm2#L26218):**

  ```lm2
  db\sql\sqlite3\result_error16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:93756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93756)

  Источник: [sqlite3.h:6641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6641) · [Адаптер LMX: db.lm2:26207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26207) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_815b51400445b5c3).

  **По теме:** [DevDocs: sqlite3_result_error16](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error16](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_code`](../../docs/core_catalog/bindings/db.lm2#L26352)

  **Форма вызова [`sqlite3_result_error_code`](../../docs/core_catalog/bindings/db.lm2#L26352):**

  ```lm2
  db\sql\sqlite3\result_error_code(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:93937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93937)

  Источник: [sqlite3.h:6644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6644) · [Адаптер LMX: db.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26345) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26345)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_91c316ac1b1f8588).

  **По теме:** [DevDocs: sqlite3_result_error_code](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error_code](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L28884)

  Заставит function SQL вызвать ошибку SQLITE_NOMEM.

  **Форма вызова [`sqlite3_result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L28884):**

  ```lm2
  db\sql\sqlite3\result_error_nomem(input_arg1)
  ```

  <a id="worked-capi_e95fc2f7a48d9282"></a>
  **Пример на LMX · `sqlite3_result_error_nomem`**

  Посчитаем вызовы `result_error_nomem` при обработке очередного элемента.

  ```lm2
  if: hasItem
      db\sql\sqlite3\result_error_nomem(inputSqlite3Context1)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [sqlite3.c:93963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93963)

  Источник: [sqlite3.c:93962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93962) · [sqlite3.h:6643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6643) · [Адаптер LMX: db.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e95fc2f7a48d9282).

  **По теме:** [DevDocs: sqlite3_result_error_nomem](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error_nomem](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L28891)

  Заставит function SQL вызвать ошибку SQLITE_TOOBIG.

  **Форма вызова [`sqlite3_result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L28891):**

  ```lm2
  db\sql\sqlite3\result_error_toobig(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93952)

  Источник: [sqlite3.c:93951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93951) · [sqlite3.h:6642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6642) · [Адаптер LMX: db.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2b8baec4749031d4).

  **По теме:** [DevDocs: sqlite3_result_error_toobig](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error_toobig](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_int`](../../docs/core_catalog/bindings/db.lm2#L26359)

  **Форма вызова [`sqlite3_result_int`](../../docs/core_catalog/bindings/db.lm2#L26359):**

  ```lm2
  db\sql\sqlite3\result_int(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:93765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93765)

  Источник: [sqlite3.h:6645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6645) · [Адаптер LMX: db.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26345) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26345)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d9f2317a210f83df).

  **По теме:** [DevDocs: sqlite3_result_int](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_int](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_int64`](../../docs/core_catalog/bindings/db.lm2#L26466)

  **Форма вызова [`sqlite3_result_int64`](../../docs/core_catalog/bindings/db.lm2#L26466):**

  ```lm2
  db\sql\sqlite3\result_int64(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:93772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93772)

  Источник: [sqlite3.h:6646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6646) · [Адаптер LMX: db.lm2:26459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26459) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_eefb2f9a65d30cdd).

  **По теме:** [DevDocs: sqlite3_result_int64](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_int64](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_null`](../../docs/core_catalog/bindings/db.lm2#L28897)

  **Форма вызова [`sqlite3_result_null`](../../docs/core_catalog/bindings/db.lm2#L28897):**

  ```lm2
  db\sql\sqlite3\result_null(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93779)

  Источник: [sqlite3.h:6647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6647) · [Адаптер LMX: db.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28878) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:28878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fb631344c350c435).

  **По теме:** [DevDocs: sqlite3_result_null](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_null](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_pointer`](../../docs/core_catalog/bindings/db.lm2#L26424)

  **Форма вызова [`sqlite3_result_pointer`](../../docs/core_catalog/bindings/db.lm2#L26424):**

  ```lm2
  db\sql\sqlite3\result_pointer(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [sqlite3.c:93786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93786)

  Источник: [sqlite3.h:6655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6655) · [Адаптер LMX: db.lm2:26412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26412) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e1dbb4c8e0ebc9d5).

  **По теме:** [DevDocs: sqlite3_result_pointer](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_pointer](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_str`](../../docs/core_catalog/bindings/db.lm2#L26441)

  Возврат динамической string из function SQL

  **Форма вызова [`sqlite3_result_str`](../../docs/core_catalog/bindings/db.lm2#L26441):**

  ```lm2
  db\sql\sqlite3\result_str(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Return A Dynamic String From an SQL Function

  The sqlite3_result_str(C,S,F) interface causes the dynamic string (`sqlite3_str`) S to become the return value for the application-defined function or virtual table that uses `sqlite3_context` C. The F flag can be one of `SQLITE_COPY` or `SQLITE_XFER` or `SQLITE_FINISH`.

  If the dynamic string is invalid or incomplete due to an out-of-memory or string-too-large error, then this routine transfers that error over to the SQL function.

  If the F argument is SQLITE_COPY, then a copy of the dynamic string content is made and the dynamic string object is unchanged. If the F argument is SQLITE_XFER, then ownership of the content in the dynamic is transferred to the SQL function (via a pointer copy rather than a string copy) and the dynamic string is reset to an empty string. The SQLITE_FINISH value for F works like SQLITE_RESET except that it also invokes the sqlite3_str_free(S) destructor on the dynamic string object.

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

  </details>

  **Реализация C:** [sqlite3.c:93993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93993)

  Источник: [sqlite3.c:93973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93973) · [sqlite3.h:8896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8896) · [Адаптер LMX: db.lm2:26429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_60e6226144e2e614).

  **По теме:** [DevDocs: sqlite3_result_str](https://devdocs.io/sqlite/c3ref/result_str) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_str](https://www.sqlite.org/c3ref/result_str.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_subtype`](../../docs/core_catalog/bindings/db.lm2#L26495)

  установка подтипа function SQL

  **Форма вызова [`sqlite3_result_subtype`](../../docs/core_catalog/bindings/db.lm2#L26495):**

  ```lm2
  db\sql\sqlite3\result_subtype(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Setting The Subtype Of An SQL Function

  The sqlite3_result_subtype(C,T) function causes the subtype of the result from the application-defined SQL function with `sqlite3_context` C to be the value T. Only the lower 8 bits of the subtype T are preserved in current versions of SQLite; higher order bits are discarded. The number of subtype bytes preserved by SQLite might increase in future releases of SQLite.

  Every application-defined SQL function that invokes this interface should include the `SQLITE_RESULT_SUBTYPE` property in its text encoding argument when the SQL function is registered (`sqlite3_create_function`). If the `SQLITE_RESULT_SUBTYPE` property is omitted from the function that invokes sqlite3_result_subtype(), then in some cases the sqlite3_result_subtype() might fail to set the result subtype.

  If SQLite is compiled with -DSQLITE_STRICT_SUBTYPE=1, then any SQL function that invokes the sqlite3_result_subtype() interface and that does not have the SQLITE_RESULT_SUBTYPE property will raise an error. Future versions of SQLite might enable -DSQLITE_STRICT_SUBTYPE=1 by default.

  </details>

  **Реализация C:** [sqlite3.c:93805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93805)

  Источник: [sqlite3.h:6660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6660) · [Адаптер LMX: db.lm2:26485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26485) · [sqlite3.h:6686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6686) · [Адаптер LMX: db.lm2:26485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3c72d569345577f0).

  **По теме:** [DevDocs: sqlite3_result_subtype](https://devdocs.io/sqlite/c3ref/result_subtype) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_subtype](https://www.sqlite.org/c3ref/result_subtype.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text`](../../docs/core_catalog/bindings/db.lm2#L26182)

  **Форма вызова [`sqlite3_result_text`](../../docs/core_catalog/bindings/db.lm2#L26182):**

  ```lm2
  db\sql\sqlite3\result_text(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [sqlite3.c:93827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93827)

  Источник: [sqlite3.h:6648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6648) · [Адаптер LMX: db.lm2:26169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26169) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5993a485730327d5).

  **По теме:** [DevDocs: sqlite3_result_text](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16`](../../docs/core_catalog/bindings/db.lm2#L26258)

  **Форма вызова [`sqlite3_result_text16`](../../docs/core_catalog/bindings/db.lm2#L26258):**

  ```lm2
  db\sql\sqlite3\result_text16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [sqlite3.c:93869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93869)

  Источник: [sqlite3.h:6651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6651) · [Адаптер LMX: db.lm2:26245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26245) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b6044a90577f927a).

  **По теме:** [DevDocs: sqlite3_result_text16](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text16](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16be`](../../docs/core_catalog/bindings/db.lm2#L26276)

  **Форма вызова [`sqlite3_result_text16be`](../../docs/core_catalog/bindings/db.lm2#L26276):**

  ```lm2
  db\sql\sqlite3\result_text16be(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [sqlite3.c:93878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93878)

  Источник: [sqlite3.h:6653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6653) · [Адаптер LMX: db.lm2:26263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26263) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8bfd08efd7f91f57).

  **По теме:** [DevDocs: sqlite3_result_text16be](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text16be](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16le`](../../docs/core_catalog/bindings/db.lm2#L26294)

  **Форма вызова [`sqlite3_result_text16le`](../../docs/core_catalog/bindings/db.lm2#L26294):**

  ```lm2
  db\sql\sqlite3\result_text16le(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [sqlite3.c:93887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93887)

  Источник: [sqlite3.h:6652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6652) · [Адаптер LMX: db.lm2:26281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26281) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26281)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_26242570c46250e7).

  **По теме:** [DevDocs: sqlite3_result_text16le](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text16le](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text64`](../../docs/core_catalog/bindings/db.lm2#L26202)

  **Форма вызова [`sqlite3_result_text64`](../../docs/core_catalog/bindings/db.lm2#L26202):**

  ```lm2
  db\sql\sqlite3\result_text64(input_arg1 input_z input_n input_arg4 input_encoding)
  ```

  **Реализация C:** [sqlite3.c:93842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93842)

  Источник: [sqlite3.h:6649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6649) · [Адаптер LMX: db.lm2:26187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26187) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ed09d4166cbbe12d).

  **По теме:** [DevDocs: sqlite3_result_text64](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text64](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_value`](../../docs/core_catalog/bindings/db.lm2#L26454)

  **Форма вызова [`sqlite3_result_value`](../../docs/core_catalog/bindings/db.lm2#L26454):**

  ```lm2
  db\sql\sqlite3\result_value(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:93897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93897)

  Источник: [sqlite3.h:6654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6654) · [Адаптер LMX: db.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26446) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_75620c0757c9efb1).

  **По теме:** [DevDocs: sqlite3_result_value](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_value](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L26387)

  **Форма вызова [`sqlite3_result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L26387):**

  ```lm2
  db\sql\sqlite3\result_zeroblob(input_arg1 input_n)
  ```

  **Реализация C:** [sqlite3.c:93915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93915)

  Источник: [sqlite3.h:6656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6656) · [Адаптер LMX: db.lm2:26379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26379) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_54f85e86632c5950).

  **По теме:** [DevDocs: sqlite3_result_zeroblob](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_zeroblob](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L26480)

  **Форма вызова [`sqlite3_result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L26480):**

  ```lm2
  db\sql\sqlite3\result_zeroblob64(input_arg1 input_n)
  ```

  **Реализация C:** [sqlite3.c:93918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93918)

  Источник: [sqlite3.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6657) · [Адаптер LMX: db.lm2:26471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26471) · [sqlite3.h:4898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4898) · [Адаптер LMX: db.lm2:26471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_85a128e7395bffbf).

  **По теме:** [DevDocs: sqlite3_result_zeroblob64](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_zeroblob64](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Объект результата запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | Объект результата и координаты ячейки; индексы строк и столбцов libpq начинаются с 0. Имя выбирает столбец, value/len задают значение при построении результата. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Статус/флаги результата, источник копирования и параметры диагностики. Proc/data задают обработчик сообщений сервера и его состояние. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L23975)

  **Форма вызова [`PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L23975):**

  ```lm2
  db\sql\postgresql_libpq\PQbinaryTuples(input_res)
  ```

  **Реализация C:** [fe-exec.c:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3528)

  Источник: [libpq-fe.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-591) · [Адаптер LMX: db.lm2:23970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23970)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f8a2286951973cb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQbinaryTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQclear`](../../docs/core_catalog/bindings/db.lm2#L23767)

  Удалить PGresult

  **Фрагмент исходного примера:**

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQclear`](../../docs/core_catalog/bindings/db.lm2#L23767):**

  ```lm2
  db\sql\postgresql_libpq\PQclear(input_res)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQclear — освобождает memory, связанную с PGresult.

  </details>

  **Реализация C:** [fe-exec.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-727)

  Источник: [fe-exec.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-722) · [libpq-fe.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-622) · [Адаптер LMX: db.lm2:23762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23762)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_90fbffab2fd99ea4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclear](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L23751)

  **Форма вызова [`PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L23751):**

  ```lm2
  db\sql\postgresql_libpq\PQcmdStatus(input_res)
  ```

  **Реализация C:** [fe-exec.c:3783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3783)

  Источник: [libpq-fe.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-600) · [Адаптер LMX: db.lm2:23746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23746)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e34dd28f18bfbe2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcmdStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L23758)

  PQcmdTuples — если последней командой была INSERT/UPDATE/DELETE/MERGE/MOVE/FETCH/COPY, , верните string, содержащую количество вставленных/затронутых кортежей. Если нет, верните "".

  **Форма вызова [`PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L23758):**

  ```lm2
  db\sql\postgresql_libpq\PQcmdTuples(input_res)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  XXX: вероятно, это должно вернуть int.

  </details>

  **Реализация C:** [fe-exec.c:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3853)

  Источник: [fe-exec.c:3844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3844) · [libpq-fe.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-603) · [Адаптер LMX: db.lm2:23746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23746)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7847128c5218b21a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcmdTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L23311)

  PQcopyResult

  **Форма вызова [`PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L23311):**

  ```lm2
  db\sql\postgresql_libpq\PQcopyResult(input_src input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает глубокую копию предоставленного 'src' PGresult, которая не может быть NULL.
  argument 'flags' определяет, какие части результата будут скопированы, а какие нет.  Созданному результату всегда присваивается статус PGRES_TUPLES_OK.  Сообщение об ошибке исходного результата не копируется, хотя cmdStatus копируется.

  Чтобы установить пользовательские атрибуты, используйте PQsetResultAttrs.  Эта function требует, чтобы в результате не было атрибутов, поэтому для ее использования
  с этой function нельзя использовать опции PG_COPYRES_ATTRS или PG_COPYRES_TUPLES.

  Опции:
  PG_COPYRES_ATTRS — скопировать атрибуты исходного результата.

  PG_COPYRES_TUPLES — скопировать кортежи исходного результата.  Это подразумевает копирование атрибутов и понимание того, насколько атрибуты нужны кортежам.

  PG_COPYRES_EVENTS — скопировать события исходного результата.

  PG_COPYRES_NOTICEHOOKS — скопируйте перехватчики уведомлений исходного результата.

  </details>

  **Реализация C:** [fe-exec.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-319)

  Источник: [fe-exec.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-294) · [libpq-fe.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-637) · [Адаптер LMX: db.lm2:23302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23302)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_22661bdf1b8e0445).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcopyResult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/db.lm2#L23245)

  **Форма вызова [`PQfformat`](../../docs/core_catalog/bindings/db.lm2#L23245):**

  ```lm2
  db\sql\postgresql_libpq\PQfformat(input_res input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3739)

  Источник: [libpq-fe.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-596) · [Адаптер LMX: db.lm2:23238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23238)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a917453df7ad9830).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfformat](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L22984)

  Вызывает события RESULTCREATE для созданного приложением PGresult.

  **Форма вызова [`PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L22984):**

  ```lm2
  db\sql\postgresql_libpq\PQfireResultCreateEvents(input_conn input_res)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызов событий RESULTCREATE для созданного приложением PGresult.

  argument conn может быть NULL, если процедуры обработки событий не будут его использовать.

  </details>

  **Реализация C:** [libpq-events.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-185)

  Источник: [libpq-events.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-179) · [libpq-events.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:22976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22976)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_52ce87fc84ba364c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfireResultCreateEvents](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/db.lm2#L23251)

  **Форма вызова [`PQfmod`](../../docs/core_catalog/bindings/db.lm2#L23251):**

  ```lm2
  db\sql\postgresql_libpq\PQfmod(input_res input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3772)

  Источник: [libpq-fe.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-599) · [Адаптер LMX: db.lm2:23238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23238)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_10e0f223877bcad8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfmod](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfname`](../../docs/core_catalog/bindings/db.lm2#L23275)

  возвращает NULL, если field_num недействителен.

  **Фрагмент исходного примера:**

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQfname`](../../docs/core_catalog/bindings/db.lm2#L23275):**

  ```lm2
  db\sql\postgresql_libpq\PQfname(input_res input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3598)

  Источник: [fe-exec.c:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3594) · [libpq-fe.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-592) · [Адаптер LMX: db.lm2:23267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23267)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_19121871f8b2c522).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfname](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L23216)

  PQfnumber: найти номер столбца по имени столбца

  **Фрагмент исходного примера:**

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

  Сначала выполните `testlibpq3.sql` в отдельной базе PostgreSQL для примеров. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L23216):**

  ```lm2
  db\sql\postgresql_libpq\PQfnumber(input_res input_field_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя столбца анализируется так же, как если бы оно было в инструкции SQL, включая свертывание регистра и обработку кавычек double.  Но обратите внимание на возможную ошибку:
  уменьшение регистра во внешнем интерфейсе может соответствовать другим правилам локали, чем уменьшение регистра во внутреннем интерфейсе...

  Возвращает -1, если совпадений нет.  В нынешнем бэкэнде также возможно иметь несколько совпадений, и в этом случае будет найдено первое из них.

  </details>

  **Реализация C:** [fe-exec.c:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3620)

  Источник: [fe-exec.c:3608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3608) · [libpq-fe.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-593) · [Адаптер LMX: db.lm2:23208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23208)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4678cef32a8d0a90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfnumber](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/db.lm2#L23257)

  **Форма вызова [`PQfsize`](../../docs/core_catalog/bindings/db.lm2#L23257):**

  ```lm2
  db\sql\postgresql_libpq\PQfsize(input_res input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3761)

  Источник: [libpq-fe.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-598) · [Адаптер LMX: db.lm2:23238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23238)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_60d272bf93404955).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfsize](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftype`](../../docs/core_catalog/bindings/db.lm2#L23234)

  **Форма вызова [`PQftype`](../../docs/core_catalog/bindings/db.lm2#L23234):**

  ```lm2
  db\sql\postgresql_libpq\PQftype(input_res input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3750)

  Источник: [libpq-fe.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-597) · [Адаптер LMX: db.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23221)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_14b0434ee9d70c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L23326)

  PQgetisnull: возвращает нулевой статус значения field.

  **Форма вызова [`PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L23326):**

  ```lm2
  db\sql\postgresql_libpq\PQgetisnull(input_res input_tup_num input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3932)

  Источник: [fe-exec.c:3928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3928) · [libpq-fe.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-606) · [Адаптер LMX: db.lm2:23316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23316)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_90da7a1ea658bc17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetisnull](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L23334)

  PQgetlength: возвращает фактическую длину значения field в byte.

  **Фрагмент исходного примера:**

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

  Сначала выполните `testlibpq3.sql` в отдельной базе PostgreSQL для примеров. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L23334):**

  ```lm2
  db\sql\postgresql_libpq\PQgetlength(input_res input_tup_num input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3918)

  Источник: [fe-exec.c:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3914) · [libpq-fe.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-605) · [Адаптер LMX: db.lm2:23316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23316)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7901027b43865f89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetlength](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L23348)

  PQgetvalue: возвращает значение field 'field_num' строки 'tup_num'.

  **Фрагмент исходного примера:**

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L23348):**

  ```lm2
  db\sql\postgresql_libpq\PQgetvalue(input_res input_tup_num input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3907)

  Источник: [fe-exec.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3902) · [libpq-fe.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-604) · [Адаптер LMX: db.lm2:23338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23338)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_71f5881f91148b30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetvalue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L22186)

  Создание и управление PGresults

  **Форма вызова [`PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L22186):**

  ```lm2
  db\sql\postgresql_libpq\PQmakeEmptyPGresult(input_conn input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQmakeEmptyPGresult возвращает вновь выделенный инициализированный PGresult с заданным статусом.
  Если conn не NULL и статус указывает на ошибку, копируется errorMessage conn.  Кроме того, все PGEvents копируются из conn.

  Примечание: логика копирования errorMessage conn теперь является рудиментарной; ни один внутренний вызывающий абонент не использует его.  Однако такое поведение задокументировано для внешних вызывающих абонентов, поэтому лучше оставить его.

  </details>

  **Реализация C:** [fe-exec.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-160)

  Источник: [fe-exec.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-149) · [libpq-fe.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-635) · [Адаптер LMX: db.lm2:22178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22178)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5efa0868403e3496).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQmakeEmptyPGresult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/db.lm2#L23980)

  **Фрагмент исходного примера:**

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQnfields`](../../docs/core_catalog/bindings/db.lm2#L23980):**

  ```lm2
  db\sql\postgresql_libpq\PQnfields(input_res)
  ```

  **Реализация C:** [fe-exec.c:3520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3520)

  Источник: [libpq-fe.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-590) · [Адаптер LMX: db.lm2:23970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23970) · [testlibpq.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-104)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8d25bcfd3a33d199).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnfields](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/db.lm2#L23991)

  **Фрагмент исходного примера:**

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQntuples`](../../docs/core_catalog/bindings/db.lm2#L23991):**

  ```lm2
  db\sql\postgresql_libpq\PQntuples(input_res)
  ```

  **Реализация C:** [fe-exec.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3512)

  Источник: [libpq-fe.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-589) · [Адаптер LMX: db.lm2:23970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23970) · [testlibpq.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-110)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_71abeabd8e94a5cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQntuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L23120)

  pqResultAlloc — экспортированная процедура выделения локального storage в PGresult.

  **Форма вызова [`PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L23120):**

  ```lm2
  db\sql\postgresql_libpq\PQresultAlloc(input_res input_nBytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Мы принудительно выровняем все такие выделения по максимальному значению, поскольку не знаем, может ли значение быть двоичным.

  </details>

  **Реализация C:** [fe-exec.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-544)

  Источник: [fe-exec.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-537) · [libpq-fe.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-639) · [Адаптер LMX: db.lm2:23112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23112)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6599626b902f959a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultAlloc](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L23286)

  **Форма вызова [`PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L23286):**

  ```lm2
  db\sql\postgresql_libpq\PQresultErrorField(input_res input_fieldcode)
  ```

  **Реализация C:** [fe-exec.c:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3497)

  Источник: [libpq-fe.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-588) · [Адаптер LMX: db.lm2:23279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23279)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_086dd6fd63d07323).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultErrorField](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24006)

  **Форма вызова [`PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24006):**

  ```lm2
  db\sql\postgresql_libpq\PQresultErrorMessage(input_res)
  ```

  **Реализация C:** [fe-exec.c:3458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3458)

  Источник: [libpq-fe.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-584) · [Адаптер LMX: db.lm2:23995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23995)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d426753168b4a60d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23189)

  Получает данные instance PGresult для предоставленной процедуры.

  **Форма вызова [`PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23189):**

  ```lm2
  db\sql\postgresql_libpq\PQresultInstanceData(input_result input_proc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите "instance data", если таковой имеется, для этого события.

  </details>

  **Реализация C:** [libpq-events.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-165)

  Источник: [libpq-events.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-161) · [libpq-events.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:23181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23181)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f33a274741a4c5ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L24016)

  PQresultMemorySize — возвращает общий объем пространства, выделенного для PGresult.

  **Форма вызова [`PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L24016):**

  ```lm2
  db\sql\postgresql_libpq\PQresultMemorySize(input_res)
  ```

  <a id="worked-capi_0c74532658c20014"></a>
  **Пример на LMX · `PQresultMemorySize`**

  Сравним результат `PQresultMemorySize` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := db\sql\postgresql_libpq\PQresultMemorySize(res)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [fe-exec.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-669)

  Источник: [fe-exec.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-664) · [libpq-fe.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-640) · [Адаптер LMX: db.lm2:24010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24010)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_0c74532658c20014).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultMemorySize](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23070)

  Устанавливает данные instance PGresult для предоставленной процедуры в data.

  **Форма вызова [`PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23070):**

  ```lm2
  db\sql\postgresql_libpq\PQresultSetInstanceData(input_result input_proc input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите "instance data" для события в PGresult.
  Возвращает ненулевое значение в случае успеха и ноль в случае неудачи.

  </details>

  **Реализация C:** [libpq-events.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-142)

  Источник: [libpq-events.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-137) · [libpq-events.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:23060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23060)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_25ba80f8b21d591c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultSetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L23956)

  function доступа для object PGresult

  **Фрагмент исходного примера:**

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L23956):**

  ```lm2
  db\sql\postgresql_libpq\PQresultStatus(input_res)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ====== функции доступа для PGresult ========

  </details>

  **Реализация C:** [fe-exec.c:3442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3442)

  Источник: [fe-exec.c:3439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3439) · [libpq-fe.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-581) · [Адаптер LMX: db.lm2:23950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23950)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7caee68362a66b3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L23203)

  **Форма вызова [`PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L23203):**

  ```lm2
  db\sql\postgresql_libpq\PQresultVerboseErrorMessage(input_res input_verbosity input_show_context)
  ```

  **Реализация C:** [fe-exec.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3466)

  Источник: [libpq-fe.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-585) · [Адаптер LMX: db.lm2:23194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23194)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_db30008ed106c43f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultVerboseErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L23091)

  Устанавливает значение для field кортежа. tup_num должен быть меньше или равен PQntuples(res). Если он равен, создается новый кортеж и добавляется к результату. Возвращает ненулевое значение в случае успеха и ноль в случае неудачи. (В случае сбоя мы сообщаем о конкретной проблеме через pqInternalNotice.)

  **Форма вызова [`PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L23091):**

  ```lm2
  db\sql\postgresql_libpq\PQsetvalue(input_res input_tup_num input_field_num input_value input_len)
  ```

  **Реализация C:** [fe-exec.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-453)

  Источник: [fe-exec.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-445) · [libpq-fe.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-641) · [Адаптер LMX: db.lm2:23075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23075)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a60a9700a3175403).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetvalue](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L21164)

  apr_dbd_datum_get: получить двоичную запись из строки

  **Результат:** APR_SUCCESS в случае успеха, APR_ENOENT, если данные NULL или APR_EGENERAL.

  **Форма вызова [`apr_dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L21164):**

  ```lm2
  db\sql\apr_util\dbd_datum_get(input_driver input_row input_col input_type input_data)
  ```

  **Реализация C:** [apr_dbd.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-568)

  Источник: [apr_dbd.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-530) · [Адаптер LMX: db.lm2:21149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21149) · [apr_dbd.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-539) · [Адаптер LMX: db.lm2:21149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cd8bef857be86de5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L21104)

  apr_dbd_num_cols: получить количество столбцов в наборе результатов.

  **Результат:** количество столбцов

  **Форма вызова [`apr_dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L21104):**

  ```lm2
  db\sql\apr_util\dbd_num_cols(input_driver input_res)
  ```

  **Реализация C:** [apr_dbd.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-322)

  Источник: [apr_dbd.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-290) · [Адаптер LMX: db.lm2:21095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21095) · [apr_dbd.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-296) · [Адаптер LMX: db.lm2:21095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_82aed1ebad0c77a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L21112)

  apr_dbd_num_tuples: получить количество строк в наборе результатов синхронного выбора.

  **Результат:** количество строк или -1, если результаты асинхронные

  **Форма вызова [`apr_dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L21112):**

  ```lm2
  db\sql\apr_util\dbd_num_tuples(input_driver input_res)
  ```

  **Реализация C:** [apr_dbd.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-328)

  Источник: [apr_dbd.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-299) · [Адаптер LMX: db.lm2:21095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21095) · [apr_dbd.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-306) · [Адаптер LMX: db.lm2:21095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21095)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d5a16780e10b13f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Получение и доставка результатов

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | Итератор, сессия или changeset для переноса изменений. В потоковых вариантах xInput/xOutput читают и пишут порции через свои контексты; xFilter/xConflict обрабатывают таблицы и конфликты. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | База, таблица, столбец и rowid выбирают blob; ppBlob получает дескриптор. Buffer/length и iOffset задают участок передачи; ppValue возвращает значение changeset. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | При формировании changeset, patchset или rebase пары pp*/pn* возвращают буфер и его размер в байтах. Буфер освобождают через sqlite3_free. В sqlite3changeset_fk_conflicts pnOut получает число нарушений внешнего ключа. |
| `pp` | В sqlite3changeset_start* pp получает итератор набора изменений; после обхода его передают sqlite3changeset_finalize. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L23394)

  **Форма вызова [`PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L23394):**

  ```lm2
  db\sql\postgresql_libpq\PQgetAuthDataHook()
  ```

  **Реализация C:** [fe-auth.c:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1591)

  Источник: [libpq-fe.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-816) · [Адаптер LMX: db.lm2:23389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23389)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_264f89bca91ebd31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L23679)

  запросить structure отмены

  **Форма вызова [`PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L23679):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCancel(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQgetCancel: получить structure PGcancel, соответствующую соединению.

  Копия необходима, чтобы иметь возможность отменить выполняющийся запрос из другого thread. Если используется одна и та же structure, все member structure должны быть заблокированы по отдельности (если бы вся structure была заблокирована, было бы невозможно отменить синхронный запрос, поскольку structure должна была бы оставаться заблокированной на протяжении всего запроса).

  </details>

  **Реализация C:** [fe-cancel.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-368)

  Источник: [fe-cancel.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-358) · [libpq-fe.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-386) · [Адаптер LMX: db.lm2:23673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23673)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a1ffc3e6b9f7ebc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L23055)

  PQgetCopyData — чтение строки данных из серверной части во время COPY OUT  или COPY BOTH.

  **Форма вызова [`PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L23055):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCopyData(input_conn input_buffer input_async)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае успеха устанавливает *buffer так, чтобы он указывал на выделенную строку данных, и в качестве результата возвращает длину строки (всегда > 0).
  Возвращает 0, если строка еще не доступна (возможно, только если асинхронное значение истинно), -1, если конец копии (см. PQgetResult), или -2, если ошибка (см. PQerrorMessage).

  </details>

  **Реализация C:** [fe-exec.c:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2833)

  Источник: [fe-exec.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2822) · [libpq-fe.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-549) · [Адаптер LMX: db.lm2:23045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23045)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3454c7dc13dfc011).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-RECEIVE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L23433)

  Получите текущее время в форме, которую хочет PQsocketPoll.

  **Форма вызова [`PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L23433):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCurrentTimeUSec()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQgetCurrentTimeUSec: получить текущее время с точностью до микросекунды.

  Это обеспечивает независимый от платформы способ создания эталонного значения для parameter timeout PQsocketPoll.

  </details>

  **Реализация C:** [fe-misc.c:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1379)

  Источник: [fe-misc.c:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1372) · [libpq-fe.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-715) · [Адаптер LMX: db.lm2:23427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23427)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7d4abc4afccf6035).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCurrentTimeUSec](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L23710)

  PQgetResult Получите следующий результат PGresult, полученный в результате запроса. Возвращает NULL, если не осталось работы по запросу или произошла ошибка (например, нехватка memory).

  **Форма вызова [`PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L23710):**

  ```lm2
  db\sql\postgresql_libpq\PQgetResult(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В режиме конвейера после возврата всех результатов запроса PQgetResult возвращает NULL, чтобы сообщить пользователю, что следующий запрос обрабатывается.  В конце конвейера возвращает результат с PQresultStatus(result) == PGRES_PIPELINE_SYNC.

  </details>

  **Реализация C:** [fe-exec.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2079)

  Источник: [fe-exec.c:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2067) · [libpq-fe.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-530) · [Адаптер LMX: db.lm2:23703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23703)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9b5cc8aa80d5d156).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetResult](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23403)

  Фиктивные версии function перехвата пароля ключа OpenSSL, созданные без OpenSSL.

  **Форма вызова [`PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23403):**

  ```lm2
  db\sql\postgresql_libpq\PQgetSSLKeyPassHook_OpenSSL()
  ```

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1954) · [fe-secure.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-485)

  Источник: [fe-secure.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-478) · [libpq-fe.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-829) · [Адаптер LMX: db.lm2:23397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23397)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1387c16ef3c109e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L23662)

  Возвращает context GSSAPI, если GSSAPI используется.

  **Форма вызова [`PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L23662):**

  ```lm2
  db\sql\postgresql_libpq\PQgetgssctx(input_conn)
  ```

  **Реализация C — варианты исходников:** [fe-secure-gssapi.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-766) · [fe-secure.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-507)

  Источник: [libpq-fe.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-443) · [Адаптер LMX: db.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23656) · [libpq-fe.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-444) · [Адаптер LMX: db.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23656)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7e52e6cdc3070775).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/db.lm2#L23040)

  Устаревшие процедуры для копирования и вывода

  **Результат:** EOF, если ошибка (например, заданы недопустимые argument) 0, если достигнут EOL (т. е. был прочитан \n) (это необходимо для обратной совместимости — эта процедура всегда возвращает EOF или 0, предполагая, что строка заканчивается внутри `length` byte.) 1 в других случаях (т. е. buffer был заполнен до достижения \n)

  **Форма вызова [`PQgetline`](../../docs/core_catalog/bindings/db.lm2#L23040):**

  ```lm2
  db\sql\postgresql_libpq\PQgetline(input_conn input_buffer input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQgetline — получает строку, завершающуюся новой строкой, из серверной части.

  В основном здесь, чтобы приложения могли использовать "COPY <rel> to stdout" и читать выходную строку.  Возвращает строку с нулевым завершением в `buffer`.

  XXX . Эта процедура теперь устарела, поскольку не может обрабатывать двоичные данные.
  Если вызывается во время COPY BINARY , мы возвращаем EOF.

  PQgetline считывает символы до `length`-1  (например, fgets(3)), но удаляет завершающий \n (например,gets(3)).

  Внимание: вызывающая сторона несет ответственность за обнаружение сигнала конца копирования (строка, содержащая только "\.") при использовании этой процедуры.

  </details>

  **Реализация C:** [fe-exec.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2871)

  Источник: [fe-exec.c:2847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2847) · [libpq-fe.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-551) · [Адаптер LMX: db.lm2:23027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23027)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1b0657429fc20bba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L23023)

  PQgetlineAsync — получает строку данных COPY без блокировки.

  **Результат:** -1, если маркер конца данных копирования распознан. 0, если данные недоступны.
  >0 количество возвращенных byte.

  Возвращенные данные не выходят за пределы границы строки данных.  Если возможно, будет возвращена целая строка за один раз.  Но если buffer, предлагаемый вызывающей стороной, слишком мал для хранения строки, отправленной серверной частью, будет возвращена частичная строка данных.  В текстовом режиме это можно определить, проверив, является ли последний возвращенный byte '\n' или нет.

  Возвращенные данные *не* завершаются нулем.

  **Форма вызова [`PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L23023):**

  ```lm2
  db\sql\postgresql_libpq\PQgetlineAsync(input_conn input_buffer input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта процедура предназначена для приложений, которые хотят выполнять "COPY <rel> to stdout" асинхронно, то есть без блокировки.  Выдав команду COPY и получив ответ PGRES_COPY_OUT, приложение должно вызывать PQconsumeInput и эту процедуру до тех пор, пока не будет обнаружен сигнал конца данных.  В отличие от PQgetline, эта процедура берет на себя ответственность за обнаружение конца данных.

  При каждом вызове PQgetlineAsync будет возвращать данные, если во input buffer libpq доступна полная строка данных.  В противном случае данные не возвращаются до тех пор, пока не будет получена остальная часть строки.

  Если возвращается -1, сигнал конца данных распознан (и удален из input buffer libpq).  Вызывающая сторона *должна* затем вызвать PQendcopy и затем вернуться к нормальной обработке.

  </details>

  **Реализация C:** [fe-exec.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2918)

  Источник: [fe-exec.c:2886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2886) · [libpq-fe.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-554) · [Адаптер LMX: db.lm2:23008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23008)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d9e4b02283e316a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetlineAsync](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L23669)

  Получите structure OpenSSL, связанную с соединением. Возвращает NULL для незашифрованных соединений или если используется какая-либо другая библиотека TLS.

  **Форма вызова [`PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L23669):**

  ```lm2
  db\sql\postgresql_libpq\PQgetssl(input_conn)
  ```

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1658) · [fe-secure.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-452)

  Источник: [libpq-fe.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-430) · [Адаптер LMX: db.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23656) · [libpq-fe.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-432) · [Адаптер LMX: db.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23656)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_65f9a6d1b0e37570).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetssl](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L24001)

  старый и уродливый

  **Форма вызова [`PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L24001):**

  ```lm2
  db\sql\postgresql_libpq\PQoidStatus(input_res)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQoidStatus — если последней командой был INSERT, вернуть string oid, если нет, вернуть "".

  </details>

  **Реализация C:** [fe-exec.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3796)

  Источник: [fe-exec.c:3790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3790) · [libpq-fe.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-601) · [Адаптер LMX: db.lm2:23995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23995)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b9e0d4879b63ac42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoidStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L23966)

  новый и улучшенный

  **Форма вызова [`PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L23966):**

  ```lm2
  db\sql\postgresql_libpq\PQoidValue(input_res)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQoidValue — возможно, предпочтительная форма приведенного выше, которая просто возвращает type Oid.

  </details>

  **Реализация C:** [fe-exec.c:3824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3824)

  Источник: [fe-exec.c:3818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3818) · [libpq-fe.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-602) · [Адаптер LMX: db.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23960)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1b8dba7f43977f57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoidValue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L22782)

  Выбор режима обработки результатов по частям

  **Форма вызова [`PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L22782):**

  ```lm2
  db\sql\postgresql_libpq\PQsetChunkedRowsMode(input_conn input_chunkSize)
  ```

  **Реализация C:** [fe-exec.c:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1982)

  Источник: [fe-exec.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1978) · [libpq-fe.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-529) · [Адаптер LMX: db.lm2:22774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22774)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_27d2dc7177d1c7fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetChunkedRowsMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L23107)

  PQsetResultAttrs

  **Форма вызова [`PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L23107):**

  ```lm2
  db\sql\postgresql_libpq\PQsetResultAttrs(input_res input_numAttributes input_attDescs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите атрибуты для данного результата.  Эта function завершается с ошибкой, если в предоставленном результате уже содержатся атрибуты.  Вызов игнорируется, если numAttributes равен нулю или attDescs равен NULL.  Если function завершается неудачно, она возвращает ноль.  Если function завершается успешно, она возвращает ненулевое значение.

  </details>

  **Реализация C:** [fe-exec.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-250)

  Источник: [fe-exec.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-240) · [libpq-fe.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-638) · [Адаптер LMX: db.lm2:23096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23096)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7d50885762e6316c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetResultAttrs](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L23646)

  Выбор режима построчной обработки

  **Форма вызова [`PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L23646):**

  ```lm2
  db\sql\postgresql_libpq\PQsetSingleRowMode(input_conn)
  ```

  **Реализация C:** [fe-exec.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1965)

  Источник: [fe-exec.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1961) · [libpq-fe.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-528) · [Адаптер LMX: db.lm2:23565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23565)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_08731f9fe29d51bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetSingleRowMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L28781)

  Возвращает размер открытого BLOB

  **Форма вызова [`sqlite3_blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L28781):**

  ```lm2
  db\sql\sqlite3\blob_bytes(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Return The Size Of An Open BLOB

  Returns the size in bytes of the BLOB accessible via the successfully opened BLOB handle in its only argument. The incremental blob I/O routines can only read or overwrite existing blob content; they cannot change the size of a blob.

  This routine only works on a BLOB handle which has been created by a prior successful call to `sqlite3_blob_open()` and which has not been closed by `sqlite3_blob_close()`. Passing any other pointer in to this routine results in undefined and probably undesirable behavior.

  Query a blob handle for the size of the data.
  *
  * The Incrblob.nByte field is fixed for the lifetime of the Incrblob
  * so no mutex is required for access.

  </details>

  **Реализация C:** [sqlite3.c:106341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106341)

  Источник: [sqlite3.c:106335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106335) · [sqlite3.h:8278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8278) · [Адаптер LMX: db.lm2:28772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d1176af1cb7e4ccb).

  **По теме:** [DevDocs: sqlite3_blob_bytes](https://devdocs.io/sqlite/c3ref/blob_bytes) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_bytes](https://www.sqlite.org/c3ref/blob_bytes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_close`](../../docs/core_catalog/bindings/db.lm2#L28789)

  Закрыть handle BLOB

  **Форма вызова [`sqlite3_blob_close`](../../docs/core_catalog/bindings/db.lm2#L28789):**

  ```lm2
  db\sql\sqlite3\blob_close(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Close A BLOB Handle

  This function closes an open BLOB handle. The BLOB handle is closed unconditionally. Even if this routine returns an error code, the handle is still closed.

  If the blob handle being closed was opened for read-write access, and if the database is in auto-commit mode and there are no other open read-write blob handles or active write statements, the current transaction is committed. If an error occurs while committing the transaction, an error code is returned and the transaction rolled back.

  Calling this function with an argument that is not a NULL pointer or an open blob handle results in undefined behavior. Calling this routine with a null pointer (such as would be returned by a failed call to `sqlite3_blob_open()`) is a harmless no-op. Otherwise, if this function is passed a valid open blob handle, the values returned by the sqlite3_errcode() and sqlite3_errmsg() functions are set before returning.

  Close a blob handle that was previously created using
  * sqlite3_blob_open().

  </details>

  **Реализация C:** [sqlite3.c:106213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106213)

  Источник: [sqlite3.c:106209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106209) · [sqlite3.h:8255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8255) · [Адаптер LMX: db.lm2:28772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6b6977c05caba9d1).

  **По теме:** [DevDocs: sqlite3_blob_close](https://devdocs.io/sqlite/c3ref/blob_close) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_close](https://www.sqlite.org/c3ref/blob_close.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_open`](../../docs/core_catalog/bindings/db.lm2#L25500)

  открыть BLOB для инкрементального ввода-вывода

  **Форма вызова [`sqlite3_blob_open`](../../docs/core_catalog/bindings/db.lm2#L25500):**

  ```lm2
  db\sql\sqlite3\blob_open(input_arg1 input_zDb input_zTable input_zColumn input_iRow input_flags input_ppBlob)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Open A BLOB For Incremental I/O

  This interfaces opens a handle (`BLOB handle`) to the BLOB located in row iRow, column zColumn, table zTable in database zDb; in other words, the same BLOB that would be selected by:

  SELECT zColumn FROM zDb.zTable WHERE rowid = iRow;

  Parameter zDb is not the filename that contains the database, but rather the symbolic name of the database. For attached databases, this is the name that appears after the AS keyword in the ATTACH statement. For the main database file, the database name is "main". For TEMP tables, the database name is "temp".

  If the flags parameter is non-zero, then the BLOB is opened for read and write access. If the flags parameter is zero, the BLOB is opened for read-only access.

  On success, `SQLITE_OK` is returned and the new BLOB handle is stored in *ppBlob. Otherwise an error code is returned and, unless the error code is SQLITE_MISUSE, *ppBlob is set to NULL. This means that, provided the API is not misused, it is always safe to call `sqlite3_blob_close()` on *ppBlob after this function returns.

  This function fails with SQLITE_ERROR if any of the following are true:

  -  Database zDb does not exist,
  -  Table zTable does not exist within database zDb,
  -  Table zTable is a WITHOUT ROWID table,
  -  Column zColumn does not exist,
  -  Row iRow is not present in the table,
  -  The specified column of row iRow contains a value that is not a TEXT or BLOB value,
  -  Column zColumn is part of an index, PRIMARY KEY or UNIQUE constraint and the blob is being opened for read/write access,
  -  Foreign key constraints (`foreign key constraints`) are enabled, column zColumn is part of a child key definition and the blob is being opened for read/write access.

  Unless it returns SQLITE_MISUSE, this function sets the database connection error code and message accessible via `sqlite3_errcode()` and `sqlite3_errmsg()` and related functions.

  A BLOB referenced by sqlite3_blob_open() may be read using the `sqlite3_blob_read()` interface and modified by using `sqlite3_blob_write()`. The BLOB handle can be moved to a different row of the same table using the `sqlite3_blob_reopen()` interface. However, the column, table, or database of a BLOB handle cannot be changed after the BLOB handle is opened.

  If the row that a BLOB handle points to is modified by an UPDATE, DELETE, or by ON CONFLICT side-effects then the BLOB handle is marked as "expired". This is true if any column of the row is changed, even a column other than the one the BLOB handle is open on. Calls to `sqlite3_blob_read()` and `sqlite3_blob_write()` for an expired BLOB handle fail with a return code of `SQLITE_ABORT`. Changes written into a BLOB prior to the BLOB expiring are not rolled back by the expiration of the BLOB. Such changes will eventually commit if the transaction continues to completion.

  Use the `sqlite3_blob_bytes()` interface to determine the size of the opened blob. The size of a blob may not be changed by this interface. Use the UPDATE SQL command to change the size of a blob.

  The `sqlite3_bind_zeroblob()` and `sqlite3_result_zeroblob()` interfaces and the built-in zeroblob SQL function may be used to create a zero-filled blob to read or write using the incremental-blob interface.

  To avoid a resource leak, every open BLOB handle should eventually be released by a call to `sqlite3_blob_close()`.

  See also: `sqlite3_blob_close()`, `sqlite3_blob_reopen()`, `sqlite3_blob_read()`, `sqlite3_blob_bytes()`, `sqlite3_blob_write()`.

  </details>

  **Реализация C:** [sqlite3.c:105974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-105974)

  Источник: [sqlite3.h:8137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8137) · [Адаптер LMX: db.lm2:25478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25478) · [sqlite3.h:8220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8220) · [Адаптер LMX: db.lm2:25478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_26bbe51009b5a8bb).

  **По теме:** [DevDocs: sqlite3_blob_open](https://devdocs.io/sqlite/c3ref/blob_open) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_open](https://www.sqlite.org/c3ref/blob_open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_read`](../../docs/core_catalog/bindings/db.lm2#L24970)

  инкрементальное чтение данных из A BLOB

  **Форма вызова [`sqlite3_blob_read`](../../docs/core_catalog/bindings/db.lm2#L24970):**

  ```lm2
  db\sql\sqlite3\blob_read(input_arg1 input_Z input_N input_iOffset)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Read Data From A BLOB Incrementally

  This function is used to read data from an open BLOB handle into a caller-supplied buffer. N bytes of data are copied into buffer Z from the open BLOB, starting at offset iOffset.

  If offset iOffset is less than N bytes from the end of the BLOB, `SQLITE_ERROR` is returned and no data is read. If N or iOffset is less than zero, `SQLITE_ERROR` is returned and no data is read. The size of the blob (and hence the maximum value of N+iOffset) can be determined using the `sqlite3_blob_bytes()` interface.

  An attempt to read from an expired BLOB handle fails with an error code of `SQLITE_ABORT`.

  On success, sqlite3_blob_read() returns SQLITE_OK. Otherwise, an error code or an extended error code is returned.

  This routine only works on a BLOB handle which has been created by a prior successful call to `sqlite3_blob_open()` and which has not been closed by `sqlite3_blob_close()`. Passing any other pointer in to this routine results in undefined and probably undesirable behavior.

  See also: `sqlite3_blob_write()`.

  Read data from a blob handle.

  </details>

  **Реализация C:** [sqlite3.c:106324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106324)

  Источник: [sqlite3.c:106321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106321) · [sqlite3.h:8294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8294) · [Адаптер LMX: db.lm2:24955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24955)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_01a859bea9f72ea4).

  **По теме:** [DevDocs: sqlite3_blob_read](https://devdocs.io/sqlite/c3ref/blob_read) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_read](https://www.sqlite.org/c3ref/blob_read.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L24986)

  перемещение handle BLOB в новую строку

  **Форма вызова [`sqlite3_blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L24986):**

  ```lm2
  db\sql\sqlite3\blob_reopen(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Move a BLOB Handle to a New Row

  This function is used to move an existing BLOB handle so that it points to a different row of the same database table. The new row is identified by the rowid value passed as the second argument. Only the row can be changed. The database, table and column on which the blob handle is open remain the same. Moving an existing BLOB handle to a new row is faster than closing the existing handle and opening a new one.

  The new row must meet the same criteria as for `sqlite3_blob_open()` - it must exist and there must be either a blob or text value stored in the nominated column. If the new row is not present in the table, or if it does not contain a blob or text value, or if another error occurs, an SQLite error code is returned and the blob handle is considered aborted. All subsequent calls to `sqlite3_blob_read()`, `sqlite3_blob_write()` or `sqlite3_blob_reopen()` on an aborted blob handle immediately return SQLITE_ABORT. Calling `sqlite3_blob_bytes()` on an aborted blob handle always returns zero.

  This function sets the database handle error code and message.

  Move an existing blob handle to point to a different row of the same
  * database table.
  *
  * If an error occurs, or if the specified row does not exist or does not
  * contain a blob or text value, then an error code is returned and the
  * database handle error code and message set. If this happens, then all
  * subsequent calls to sqlite3_blob_xxx() functions (except blob_close())
  * immediately return SQLITE_ABORT.

  </details>

  **Реализация C:** [sqlite3.c:106356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106356)

  Источник: [sqlite3.c:106346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106346) · [sqlite3.h:8230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8230) · [Адаптер LMX: db.lm2:24975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_880ee2c404ece78f).

  **По теме:** [DevDocs: sqlite3_blob_reopen](https://devdocs.io/sqlite/c3ref/blob_reopen) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_reopen](https://www.sqlite.org/c3ref/blob_reopen.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_write`](../../docs/core_catalog/bindings/db.lm2#L24950)

  запись данных в A BLOB инкрементно

  **Форма вызова [`sqlite3_blob_write`](../../docs/core_catalog/bindings/db.lm2#L24950):**

  ```lm2
  db\sql\sqlite3\blob_write(input_arg1 input_z input_n input_iOffset)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Write Data Into A BLOB Incrementally

  This function is used to write data into an open BLOB handle from a caller-supplied buffer. N bytes of data are copied from the buffer Z into the open BLOB, starting at offset iOffset.

  On success, sqlite3_blob_write() returns SQLITE_OK. Otherwise, an error code or an extended error code is returned. Unless SQLITE_MISUSE is returned, this function sets the database connection error code and message accessible via `sqlite3_errcode()` and `sqlite3_errmsg()` and related functions.

  If the BLOB handle passed as the first argument was not opened for writing (the flags parameter to `sqlite3_blob_open()` was zero), this function returns `SQLITE_READONLY`.

  This function may only modify the contents of the BLOB; it is not possible to increase the size of a BLOB using this API. If offset iOffset is less than N bytes from the end of the BLOB, `SQLITE_ERROR` is returned and no data is written. The size of the BLOB (and hence the maximum value of N+iOffset) can be determined using the `sqlite3_blob_bytes()` interface. If N or iOffset are less than zero `SQLITE_ERROR` is returned and no data is written.

  An attempt to write to an expired BLOB handle fails with an error code of `SQLITE_ABORT`. Writes to the BLOB that occurred before the BLOB handle expired are not rolled back by the expiration of the handle, though of course those changes might have been overwritten by the statement that expired the BLOB handle or by other independent statements.

  This routine only works on a BLOB handle which has been created by a prior successful call to `sqlite3_blob_open()` and which has not been closed by `sqlite3_blob_close()`. Passing any other pointer in to this routine results in undefined and probably undesirable behavior.

  See also: `sqlite3_blob_read()`.

  Write data to a blob handle.

  </details>

  **Реализация C:** [sqlite3.c:106331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106331)

  Источник: [sqlite3.c:106328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106328) · [sqlite3.h:8323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8323) · [Адаптер LMX: db.lm2:24936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24936)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_415e9e9544fde71e).

  **По теме:** [DevDocs: sqlite3_blob_write](https://devdocs.io/sqlite/c3ref/blob_write) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_write](https://www.sqlite.org/c3ref/blob_write.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\changes`](../../docs/core_catalog/bindings/db.lm2#L28544)

  Подсчитать количество измененных строк

  **Форма вызова [`sqlite3_changes`](../../docs/core_catalog/bindings/db.lm2#L28544):**

  ```lm2
  db\sql\sqlite3\changes(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Count The Number Of Rows Modified

  These functions return the number of rows modified, inserted or deleted by the most recently completed INSERT, UPDATE or DELETE statement on the database connection specified by the only parameter. The two functions are identical except for the type of the return value and that if the number of rows modified by the most recent INSERT, UPDATE, or DELETE is greater than the maximum value supported by type "int", then the return value of sqlite3_changes() is undefined. Executing any other type of SQL statement does not modify the value returned by these functions.

  For the purposes of this interface, a CREATE TABLE AS SELECT statement does not count as an INSERT, UPDATE or DELETE statement and hence the rows added to the new table by the CREATE TABLE AS SELECT statement are not counted.

  Only changes made directly by the INSERT, UPDATE or DELETE statement are considered - auxiliary changes caused by triggers (`CREATE TRIGGER`), foreign key actions or REPLACE constraint resolution are not counted.

  Changes to a view that are intercepted by INSTEAD OF triggers (`INSTEAD OF trigger`) are not counted. The value returned by sqlite3_changes() immediately after an INSERT, UPDATE or DELETE statement run on a view is always zero. Only changes made to real tables are counted.

  Things are more complicated if the sqlite3_changes() function is executed while a trigger program is running. This may happen if the program uses the changes() SQL function, or if some other callback function invokes sqlite3_changes() directly. Essentially:

  -  Before entering a trigger program the value returned by sqlite3_changes() function is saved. After the trigger program has finished, the original value is restored.

  -  Within a trigger program each INSERT, UPDATE and DELETE statement sets the value returned by sqlite3_changes() upon completion as normal. Of course, this value will not include any changes performed by sub-triggers, as the sqlite3_changes() value will be saved and restored after each sub-trigger has run.

  This means that if the changes() SQL function (or similar) is used by the first INSERT, UPDATE or DELETE statement within a trigger, it returns the value as set when the calling statement began executing. If it is used by the second or subsequent such statement within a trigger program, the value returned reflects the number of rows modified by the previous INSERT, UPDATE or DELETE statement within the same trigger.

  If a separate thread makes changes on the same database connection while `sqlite3_changes()` is running then the value returned is unpredictable and not meaningful.

  See also:

  -  the `sqlite3_total_changes()` interface
  -  the count_changes pragma
  -  the changes() SQL function
  -  the data_version pragma

  </details>

  **Реализация C:** [sqlite3.c:189530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189530)

  Источник: [sqlite3.h:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2807) · [Адаптер LMX: db.lm2:28534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28534) · [sqlite3.h:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2870) · [Адаптер LMX: db.lm2:28534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4665cd5c4b862c8b).

  **По теме:** [DevDocs: sqlite3_changes](https://devdocs.io/sqlite/c3ref/changes) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_changes](https://www.sqlite.org/c3ref/changes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\changes64`](../../docs/core_catalog/bindings/db.lm2#L28688)

  * Возвращает количество изменений в последнем выполненном операторе DML *.

  **Форма вызова [`sqlite3_changes64`](../../docs/core_catalog/bindings/db.lm2#L28688):**

  ```lm2
  db\sql\sqlite3\changes64(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:189517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189517)

  Источник: [sqlite3.c:189513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189513) · [sqlite3.h:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2871) · [Адаптер LMX: db.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28681)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1a440178baf1549a).

  **По теме:** [DevDocs: sqlite3_changes64](https://devdocs.io/sqlite/c3ref/changes) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_changes64](https://www.sqlite.org/c3ref/changes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\data_count`](../../docs/core_catalog/bindings/db.lm2#L29185)

  Количество столбцов в наборе результатов

  **Форма вызова [`sqlite3_data_count`](../../docs/core_catalog/bindings/db.lm2#L29185):**

  ```lm2
  db\sql\sqlite3\data_count(input_pStmt)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Number of columns in a result set

  The sqlite3_data_count(P) interface returns the number of columns in the current row of the result set of prepared statement P. If prepared statement P does not have results ready to return (via calls to the sqlite3_column() (`sqlite3_column_int`) family of interfaces) then sqlite3_data_count(P) returns 0. The sqlite3_data_count(P) routine also returns 0 if P is a NULL pointer.

  The sqlite3_data_count(P) routine returns 0 if the previous call to `sqlite3_step`(P) returned `SQLITE_DONE`. The sqlite3_data_count(P) will return non-zero if previous call to `sqlite3_step`(P) returned `SQLITE_ROW`, except in the case of the PRAGMA incremental_vacuum where it always returns zero since each step of that multi-step pragma returns 0 columns of data.

  See also: `sqlite3_column_count()`

  Return the number of values available from the current row of the
  * currently executing statement pStmt.

  </details>

  **Реализация C:** [sqlite3.c:94587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94587)

  Источник: [sqlite3.c:94583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94583) · [sqlite3.h:5363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5363) · [Адаптер LMX: db.lm2:29166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29166)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a92a59cf42644af1).

  **По теме:** [DevDocs: sqlite3_data_count](https://devdocs.io/sqlite/c3ref/data_count) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_data_count](https://www.sqlite.org/c3ref/data_count.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L26581)

  включение или отключение расширенных кодов результатов

  **Форма вызова [`sqlite3_extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L26581):**

  ```lm2
  db\sql\sqlite3\extended_result_codes(input_arg1 input_onoff)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Enable Or Disable Extended Result Codes

  The sqlite3_extended_result_codes() routine enables or disables the extended result codes feature of SQLite. The extended result codes are disabled by default for historical compatibility.

  Enable or disable the extended result codes.

  </details>

  **Реализация C:** [sqlite3.c:192562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192562)

  Источник: [sqlite3.c:192559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192559) · [sqlite3.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2725) · [Адаптер LMX: db.lm2:26569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_42322fc334fe8ea4).

  **По теме:** [DevDocs: sqlite3_extended_result_codes](https://devdocs.io/sqlite/c3ref/extended_result_codes) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_extended_result_codes](https://www.sqlite.org/c3ref/extended_result_codes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L28698)

  идентификатор последней вставки

  **Форма вызова [`sqlite3_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L28698):**

  ```lm2
  db\sql\sqlite3\last_insert_rowid(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Last Insert Rowid

  Each entry in most SQLite tables (except for WITHOUT ROWID tables) has a unique 64-bit signed integer key called the "rowid" (`ROWID`). The rowid is always available as an undeclared column named ROWID, OID, or _ROWID_ as long as those names are not also used by explicitly declared columns. If the table has a column of type INTEGER PRIMARY KEY then that column is another alias for the rowid.

  The sqlite3_last_insert_rowid(D) interface usually returns the rowid of the most recent successful INSERT into a rowid table or virtual table on database connection D. Inserts into WITHOUT ROWID tables are not recorded. If no successful INSERTs into rowid tables have ever occurred on the database connection D, then sqlite3_last_insert_rowid(D) returns zero.

  As well as being set automatically as rows are inserted into database tables, the value returned by this function may be set explicitly by `sqlite3_set_last_insert_rowid()`

  Some virtual table implementations may INSERT rows into rowid tables as part of committing a transaction (e.g. to flush data accumulated in memory to disk). In this case subsequent calls to this function return the rowid associated with these internal INSERT operations, which leads to unintuitive results. Virtual table implementations that do write to rowid tables in this way can avoid this problem by restoring the original rowid value using `sqlite3_set_last_insert_rowid()` before returning control to the user.

  If an INSERT occurs within a trigger then this routine will return the rowid of the inserted row as long as the trigger is running. Once the trigger program ends, the value returned by this routine reverts to what it was before the trigger was fired.

  An INSERT that fails due to a constraint violation is not a successful INSERT and does not change the value returned by this routine. Thus INSERT OR FAIL, INSERT OR IGNORE, INSERT OR ROLLBACK, and INSERT OR ABORT make no changes to the return value of this routine when their insertion fails. When INSERT OR REPLACE encounters a constraint violation, it does not fail. The INSERT continues to completion after deleting rows that caused the constraint problem so INSERT OR REPLACE will always change the return value of this interface.

  For the purposes of this routine, an INSERT is considered to be successful even if it is subsequently rolled back.

  This function is accessible to SQL statements via the last_insert_rowid() SQL function.

  If a separate thread performs a new INSERT on the same database connection while the `sqlite3_last_insert_rowid()` function is running and thus changes the last insert rowid, then the value returned by `sqlite3_last_insert_rowid()` is unpredictable and might not equal either the old or the new last insert rowid.

  Return the ROWID of the most recent insert

  </details>

  **Реализация C:** [sqlite3.c:189484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189484)

  Источник: [sqlite3.c:189481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189481) · [sqlite3.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2735) · [Адаптер LMX: db.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28681)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_02f9f96f8b777502).

  **По теме:** [DevDocs: sqlite3_last_insert_rowid](https://devdocs.io/sqlite/c3ref/last_insert_rowid) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_last_insert_rowid](https://www.sqlite.org/c3ref/last_insert_rowid.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L28604)

  * Эта function предназначена для вызова только из callback * перед обновлением.

  **Форма вызова [`sqlite3_preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L28604):**

  ```lm2
  db\sql\sqlite3\preupdate_blobwrite(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:95706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95706)

  Источник: [sqlite3.c:95702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95702) · [sqlite3.h:11004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11004) · [Адаптер LMX: db.lm2:28534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ddfbf9f3d5b9cbc2).

  **По теме:** [DevDocs: sqlite3_preupdate_blobwrite](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_blobwrite](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L27214)

  установите значение последней вставленной строки.

  **Форма вызова [`sqlite3_set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L27214):**

  ```lm2
  db\sql\sqlite3\set_last_insert_rowid(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Set the Last Insert Rowid value.

  The sqlite3_set_last_insert_rowid(D, R) method allows the application to set the value returned by calling sqlite3_last_insert_rowid(D) to R without inserting a row into the database.

  Set the value returned by the sqlite3_last_insert_rowid() API function.

  </details>

  **Реализация C:** [sqlite3.c:189501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189501)

  Источник: [sqlite3.c:189498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189498) · [sqlite3.h:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2797) · [Адаптер LMX: db.lm2:27204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d88ef21591525e84).

  **По теме:** [DevDocs: sqlite3_set_last_insert_rowid](https://devdocs.io/sqlite/c3ref/set_last_insert_rowid) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_last_insert_rowid](https://www.sqlite.org/c3ref/set_last_insert_rowid.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_value`](../../docs/core_catalog/bindings/db.lm2#L29277)

  Вернуть текущее значение для p

  **Форма вызова [`sqlite3_str_value`](../../docs/core_catalog/bindings/db.lm2#L29277):**

  ```lm2
  db\sql\sqlite3\str_value(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:34125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34125)

  Источник: [sqlite3.c:34124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34124) · [sqlite3.h:9005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9005) · [Адаптер LMX: db.lm2:29262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cb53f788c683bfe2).

  **По теме:** [DevDocs: sqlite3_str_value](https://devdocs.io/sqlite/c3ref/str_errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_value](https://www.sqlite.org/c3ref/str_errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L25473)

  Извлечение метаданных о столбце таблицы

  **Форма вызова [`sqlite3_table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L25473):**

  ```lm2
  db\sql\sqlite3\table_column_metadata(input_db input_zDbName input_zTableName input_zColumnName input_pzDataType input_pzCollSeq input_pNotNull input_pPrimaryKey input_pAutoinc)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Extract Metadata About A Column Of A Table

  The sqlite3_table_column_metadata(X,D,T,C,....) routine returns information about column C of table T in database D on database connection X. The sqlite3_table_column_metadata() interface returns SQLITE_OK and fills in the non-NULL pointers in the final five arguments with appropriate values if the specified column exists. The sqlite3_table_column_metadata() interface returns SQLITE_ERROR if the specified column does not exist.

  If the column-name parameter to sqlite3_table_column_metadata() is a NULL pointer, then this routine simply checks for the existence of the table and returns SQLITE_OK if the table exists and SQLITE_ERROR if it does not. If the table name parameter T in a call to sqlite3_table_column_metadata(X,D,T,C,...) is NULL then the result is undefined behavior.

  The column is identified by the second, third and fourth parameters to this function. The second parameter is either the name of the database (i.e. "main", "temp", or an attached database) containing the specified table or NULL. If it is NULL, then all attached databases are searched for the table using the same algorithm used by the database engine to resolve unqualified table references.

  The third and fourth parameters to this function are the table and column name of the desired column, respectively.

  Metadata is returned by writing to the memory locations passed as the 5th and subsequent parameters to this function. Any of these arguments may be NULL, in which case the corresponding element of metadata is omitted.

  <table border="1"> <tr><th> Parameter <th> Output Type <th> Description

  <tr><td> 5th <td> const char* <td> Data type <tr><td> 6th <td> const char* <td> Name of default collation sequence <tr><td> 7th <td> int <td> True if column has a NOT NULL constraint <tr><td> 8th <td> int <td> True if column is part of the PRIMARY KEY <tr><td> 9th <td> int <td> True if column is AUTOINCREMENT </table>

  The memory pointed to by the character pointers returned for the declaration type and collation sequence is valid until the next call to any SQLite API function.

  If the specified table is actually a view, an error code is returned.

  If the specified column is "rowid", "oid" or "_rowid_" and the table is not a WITHOUT ROWID table and an INTEGER PRIMARY KEY column has been explicitly declared, then the output parameters are set for the explicitly declared column. If there is no INTEGER PRIMARY KEY column, then the outputs for the rowid are set as follows:

  data type: "INTEGER" collation sequence: "BINARY" not null: 0 primary key: 1 auto increment: 0

  This function causes all database schemas to be read from disk and parsed, if that has not already been done, and returns an error if any errors are encountered while loading the schema.

  </details>

  **Реализация C:** [sqlite3.c:192431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192431)

  Источник: [sqlite3.h:7498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7498) · [Адаптер LMX: db.lm2:25448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25448) · [sqlite3.h:7567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7567) · [Адаптер LMX: db.lm2:25448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a6263351cbaf2f47).

  **По теме:** [DevDocs: sqlite3_table_column_metadata](https://devdocs.io/sqlite/c3ref/table_column_metadata) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_table_column_metadata](https://www.sqlite.org/c3ref/table_column_metadata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\total_changes`](../../docs/core_catalog/bindings/db.lm2#L28641)

  Общее количество измененных строк

  **Форма вызова [`sqlite3_total_changes`](../../docs/core_catalog/bindings/db.lm2#L28641):**

  ```lm2
  db\sql\sqlite3\total_changes(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Total Number Of Rows Modified

  These functions return the total number of rows inserted, modified or deleted by all INSERT, UPDATE or DELETE statements completed since the database connection was opened, including those executed as part of trigger programs. The two functions are identical except for the type of the return value and that if the number of rows modified by the connection exceeds the maximum value supported by type "int", then the return value of sqlite3_total_changes() is undefined. Executing any other type of SQL statement does not affect the value returned by sqlite3_total_changes().

  Changes made as part of foreign key actions are included in the count, but those made as part of REPLACE constraint resolution are not. Changes to a view that are intercepted by INSTEAD OF triggers are not counted.

  The sqlite3_total_changes(D) interface only reports the number of rows that changed due to SQL statement run against database connection D. Any changes by other database connections are ignored. To detect changes against a database file from other database connections use the PRAGMA data_version command or the `SQLITE_FCNTL_DATA_VERSION` file control.

  If a separate thread makes changes on the same database connection while `sqlite3_total_changes()` is running then the value returned is unpredictable and not meaningful.

  See also:

  -  the `sqlite3_changes()` interface
  -  the count_changes pragma
  -  the changes() SQL function
  -  the data_version pragma
  -  the `SQLITE_FCNTL_DATA_VERSION` file control

  </details>

  **Реализация C:** [sqlite3.c:189550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189550)

  Источник: [sqlite3.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2873) · [Адаптер LMX: db.lm2:28534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28534) · [sqlite3.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2912) · [Адаптер LMX: db.lm2:28534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0b410960c3b003dc).

  **По теме:** [DevDocs: sqlite3_total_changes](https://devdocs.io/sqlite/c3ref/total_changes) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_total_changes](https://www.sqlite.org/c3ref/total_changes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\total_changes64`](../../docs/core_catalog/bindings/db.lm2#L28705)

  * Возвращает количество изменений с момента открытия handle базы данных.

  **Форма вызова [`sqlite3_total_changes64`](../../docs/core_catalog/bindings/db.lm2#L28705):**

  ```lm2
  db\sql\sqlite3\total_changes64(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:189537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189537)

  Источник: [sqlite3.c:189534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189534) · [sqlite3.h:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2913) · [Адаптер LMX: db.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28681)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5057742a6b982903).

  **По теме:** [DevDocs: sqlite3_total_changes64](https://devdocs.io/sqlite/c3ref/total_changes) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_total_changes64](https://www.sqlite.org/c3ref/total_changes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L26548)

  Значения ограничений в xBestIndex()

  **Форма вызова [`sqlite3_vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L26548):**

  ```lm2
  db\sql\sqlite3\vtab_rhs_value(input_arg1 input_arg2 input_ppVal)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Constraint values in xBestIndex()

  This API may only be used from within the xBestIndex method (`xBestIndex`) of a virtual table implementation. The result of calling this interface from outside of an xBestIndex method are undefined and probably harmful.

  When the sqlite3_vtab_rhs_value(P,J,V) interface is invoked from within the xBestIndex method of a virtual table implementation, with P being a copy of the `sqlite3_index_info` object pointer passed into xBestIndex and J being a 0-based index into P->aConstraint[], then this routine attempts to set *V to the value of the right-hand operand of that constraint if the right-hand operand is known. If the right-hand operand is not known, then *V is set to a NULL pointer. The sqlite3_vtab_rhs_value(P,J,V) interface returns SQLITE_OK if and only if *V is set to a value.

  The sqlite3_vtab_rhs_value(P,J,V) inteface returns SQLITE_NOTFOUND if the right-hand side of the J-th constraint is not available. The sqlite3_vtab_rhs_value() interface can return a result code other than SQLITE_OK or SQLITE_NOTFOUND if something goes wrong.

  The sqlite3_vtab_rhs_value() interface is usually only successful if the right-hand operand of a constraint is a literal value in the original SQL statement. If the right-hand operand is an expression or a reference to some other column or a host parameter, then sqlite3_vtab_rhs_value() will probably return `SQLITE_NOTFOUND`.

  Some constraints, such as `SQLITE_INDEX_CONSTRAINT_ISNULL` and `SQLITE_INDEX_CONSTRAINT_ISNOTNULL`, have no right-hand operand. For such constraints, sqlite3_vtab_rhs_value() always returns SQLITE_NOTFOUND.

  The `sqlite3_value` object returned in *V is a protected sqlite3_value and remains valid for the duration of the xBestIndex method call. When xBestIndex returns, the sqlite3_value object returned by sqlite3_vtab_rhs_value() is automatically deallocated.

  The "_rhs_" in the name of this routine is an abbreviation for "Right-Hand Side".

  </details>

  **Реализация C:** [sqlite3.c:174303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174303)

  Источник: [sqlite3.h:10656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10656) · [Адаптер LMX: db.lm2:26536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26536) · [sqlite3.h:10696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10696) · [Адаптер LMX: db.lm2:26536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26536)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c4479588bfbd832e).

  **По теме:** [DevDocs: sqlite3_vtab_rhs_value](https://devdocs.io/sqlite/c3ref/vtab_rhs_value) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_rhs_value](https://www.sqlite.org/c3ref/vtab_rhs_value.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L25067)

  добавление объекта в группу изменений

  **Форма вызова [`sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L25067):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_blob(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add a blob to a changegroup

  This function is similar to sqlite3changegroup_change_int64(). It configures the currently accumulated change with a blob value instead of a 64-bit integer. Parameter pVal points to a buffer containing the blob. Parameter nVal is the size of the blob in bytes.

  Configure the change currently under construction with a blob value.

  </details>

  **Реализация C:** [sqlite3.c:242572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242572)

  Источник: [sqlite3.c:242569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242569) · [sqlite3.h:13614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13614) · [Адаптер LMX: db.lm2:25051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_498376190cb29b1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L26766)

  применить набор изменений к базе данных

  **Форма вызова [`sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L26766):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Apply A Changeset To A Database

  Apply a changeset or patchset to a database. These functions attempt to update the "main" database attached to handle db with the changes found in the changeset passed via the second and third arguments.

  All changes made by these functions are enclosed in a savepoint transaction. If any other error (aside from a constraint failure when attempting to write to the target database) occurs, then the savepoint transaction is rolled back, restoring the target database to its original state, and an SQLite error code returned. Additionally, starting with version 3.51.0, an error code and error message that may be accessed using the `sqlite3_errcode()` and `sqlite3_errmsg()` APIs are left in the database handle.

  The fourth argument (xFilter) passed to these functions is the "filter callback". This may be passed NULL, in which case all changes in the changeset are applied to the database. For sqlite3changeset_apply() and sqlite3_changeset_apply_v2(), if it is not NULL, then it is invoked once for each table affected by at least one change in the changeset.

  In this case the table name is passed as the second argument, and a copy of the context pointer passed as the sixth argument to apply() or apply_v2() as the first. If the "filter callback" returns zero, then no attempt is made to apply any changes to the table. Otherwise, if the return value is non-zero, all changes related to the table are attempted.

  For sqlite3_changeset_apply_v3(), the xFilter callback is invoked once per change. The second argument in this case is an sqlite3_changeset_iter that may be queried using the usual APIs for the details of the current change. If the "filter callback" returns zero in this case, then no attempt is made to apply the current change. If it returns non-zero, the change is applied.

  For each table that is not excluded by the filter callback, this function tests that the target database contains a compatible table. A table is considered compatible if all of the following are true:

  -  The table has the same name as the name recorded in the changeset, and
  -  The table has at least as many columns as recorded in the changeset, and
  -  The table has primary key columns in the same position as recorded in the changeset.

  If there is no compatible table, it is not an error, but none of the changes associated with the table are applied. A warning message is issued via the sqlite3_log() mechanism with the error code SQLITE_SCHEMA. At most one such warning is issued for each table in the changeset.

  For each change for which there is a compatible table, an attempt is made to modify the table contents according to each UPDATE, INSERT or DELETE change that is not excluded by a filter callback. If a change cannot be applied cleanly, the conflict handler function passed as the fifth argument to sqlite3changeset_apply() may be invoked. A description of exactly when the conflict handler is invoked for each type of change is below.

  Unlike the xFilter argument, xConflict may not be passed NULL. The results of passing anything other than a valid function pointer as the xConflict argument are undefined.

  Each time the conflict handler function is invoked, it must return one of `SQLITE_CHANGESET_OMIT`, `SQLITE_CHANGESET_ABORT` or `SQLITE_CHANGESET_REPLACE`. SQLITE_CHANGESET_REPLACE may only be returned if the second argument passed to the conflict handler is either SQLITE_CHANGESET_DATA or SQLITE_CHANGESET_CONFLICT. If the conflict-handler returns an illegal value, any changes already made are rolled back and the call to sqlite3changeset_apply() returns SQLITE_MISUSE.

  Different actions are taken by sqlite3changeset_apply() depending on the value returned by each invocation of the conflict-handler function. Refer to the documentation for the three available return values (`SQLITE_CHANGESET_OMIT`) for details.

  #### DELETE Changes

  For each DELETE change, the function checks if the target database contains a row with the same primary key value (or values) as the original row values stored in the changeset. If it does, and the values stored in all non-primary key columns also match the values stored in the changeset the row is deleted from the target database.

  If a row with matching primary key values is found, but one or more of the non-primary key fields contains a value different from the original row value stored in the changeset, the conflict-handler function is invoked with `SQLITE_CHANGESET_DATA` as the second argument. If the database table has more columns than are recorded in the changeset, only the values of those non-primary key fields are compared against the current database contents - any trailing database table columns are ignored.

  If no row with matching primary key values is found in the database, the conflict-handler function is invoked with `SQLITE_CHANGESET_NOTFOUND` passed as the second argument.

  If the DELETE operation is attempted, but SQLite returns SQLITE_CONSTRAINT (which can only happen if a foreign key constraint is violated), the conflict-handler function is invoked with `SQLITE_CHANGESET_CONSTRAINT` passed as the second argument. This includes the case where the DELETE operation is attempted because an earlier call to the conflict handler function returned `SQLITE_CHANGESET_REPLACE`.

  #### INSERT Changes

  For each INSERT change, an attempt is made to insert the new row into the database. If the changeset row contains fewer fields than the database table, the trailing fields are populated with their default values.

  If the attempt to insert the row fails because the database already contains a row with the same primary key values, the conflict handler function is invoked with the second argument set to `SQLITE_CHANGESET_CONFLICT`.

  If the attempt to insert the row fails because of some other constraint violation (e.g. NOT NULL or UNIQUE), the conflict handler function is invoked with the second argument set to `SQLITE_CHANGESET_CONSTRAINT`. This includes the case where the INSERT operation is re-attempted because an earlier call to the conflict handler function returned `SQLITE_CHANGESET_REPLACE`.

  #### UPDATE Changes

  For each UPDATE change, the function checks if the target database contains a row with the same primary key value (or values) as the original row values stored in the changeset. If it does, and the values stored in all modified non-primary key columns also match the values stored in the changeset the row is updated within the target database.

  If a row with matching primary key values is found, but one or more of the modified non-primary key fields contains a value different from an original row value stored in the changeset, the conflict-handler function is invoked with `SQLITE_CHANGESET_DATA` as the second argument. Since UPDATE changes only contain values for non-primary key fields that are to be modified, only those fields need to match the original values to avoid the SQLITE_CHANGESET_DATA conflict-handler callback.

  If no row with matching primary key values is found in the database, the conflict-handler function is invoked with `SQLITE_CHANGESET_NOTFOUND` passed as the second argument.

  If the UPDATE operation is attempted, but SQLite returns SQLITE_CONSTRAINT, the conflict-handler function is invoked with `SQLITE_CHANGESET_CONSTRAINT` passed as the second argument. This includes the case where the UPDATE operation is attempted after an earlier call to the conflict handler function returned `SQLITE_CHANGESET_REPLACE`.

  It is safe to execute SQL statements, including those that write to the table that the callback related to, from within the xConflict callback. This can be used to further customize the application's conflict resolution strategy.

  If the output parameters (ppRebase) and (pnRebase) are non-NULL and the input is a changeset (not a patchset), then sqlite3changeset_apply_v2() may set (*ppRebase) to point to a "rebase" that may be used with the sqlite3_rebaser APIs buffer before returning. In this case (*pnRebase) is set to the size of the buffer in bytes. It is the responsibility of the caller to eventually free any such buffer using sqlite3_free(). The buffer is only allocated and populated if one or more conflicts were encountered while applying the patchset. See comments surrounding the sqlite3_rebaser APIs for further details.

  The behavior of sqlite3changeset_apply_v2() and its streaming equivalent may be modified by passing a combination of supported flags (`SQLITE_CHANGESETAPPLY_NOSAVEPOINT`) as the 9th parameter.

  Note that the sqlite3changeset_apply_v2() API is still experimental and therefore subject to change.

  </details>

  **Реализация C:** [sqlite3.c:241091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241091)

  Источник: [sqlite3.h:12697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12697) · [Адаптер LMX: db.lm2:26745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26745) · [sqlite3.h:12867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12867) · [Адаптер LMX: db.lm2:26745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a391710a1a3d9a07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L27386)

  Потоковые версии function API.

  **Форма вызова [`sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L27386):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Streaming Versions of API functions.

  The six streaming API xxx_strm() functions serve similar purposes to the corresponding non-streaming API functions:

  <table border=1 style="margin-left:8ex;margin-right:8ex"> <tr><th>Streaming function<th>Non-streaming equivalent</th> <tr><td>sqlite3changeset_apply_strm<td>sqlite3changeset_apply <tr><td>sqlite3changeset_apply_strm_v2<td>sqlite3changeset_apply_v2 <tr><td>sqlite3changeset_concat_strm<td>sqlite3changeset_concat <tr><td>sqlite3changeset_invert_strm<td>sqlite3changeset_invert <tr><td>sqlite3changeset_start_strm<td>sqlite3changeset_start <tr><td>sqlite3session_changeset_strm<td>sqlite3session_changeset <tr><td>sqlite3session_patchset_strm<td>sqlite3session_patchset </table>

  Non-streaming functions that accept changesets (or patchsets) as input require that the entire changeset be stored in a single buffer in memory. Similarly, those that return a changeset or patchset do so by returning a pointer to a single large buffer allocated using sqlite3_malloc(). Normally this is convenient. However, if an application running in a low-memory environment is required to handle very large changesets, the large contiguous memory allocations required can become onerous.

  In order to avoid this problem, instead of a single large buffer, input is passed to a streaming API functions by way of a callback function that the sessions module invokes to incrementally request input data as it is required. In all cases, a pair of API function parameters such as

  int nChangeset, void *pChangeset,

  Is replaced by:

  int (*xInput)(void *pIn, void *pData, int *pnData), void *pIn,

  Each time the xInput callback is invoked by the sessions module, the first argument passed is a copy of the supplied pIn context pointer. The second argument, pData, points to a buffer (*pnData) bytes in size. Assuming no error occurs the xInput method should copy up to (*pnData) bytes of data into the buffer and set (*pnData) to the actual number of bytes copied before returning SQLITE_OK.

  If the input is completely exhausted, (*pnData) should be set to zero to indicate this. Or, if an error occurs, an SQLite error code should be returned. In all cases, if an xInput callback returns an error, all processing is abandoned and the streaming API function returns a copy of the error code to the caller.

  In the case of sqlite3changeset_start_strm(), the xInput callback may be invoked by the sessions module at any point during the lifetime of the iterator. If such an xInput callback returns an error, the iterator enters an error state, whereby all subsequent calls to iterator functions immediately fail with the same error code as returned by xInput.

  Similarly, streaming API functions that return changesets (or patchsets) return them in chunks by way of a callback function instead of via a pointer to a single large buffer. In this case, a pair of parameters such as:

  int *pnChangeset, void **ppChangeset,

  Is replaced by:

  int (*xOutput)(void *pOut, const void *pData, int nData), void *pOut

  The xOutput callback is invoked zero or more times to return data to the application. The first parameter passed to each call is a copy of the pOut pointer supplied by the application. The second parameter, pData, points to a buffer nData bytes in size containing the chunk of output data being returned. If the xOutput callback successfully processes the supplied data, it should return SQLITE_OK to indicate success. Otherwise, it should return some other SQLite error code. In this case processing is immediately abandoned and the streaming API function returns a copy of the xOutput error code to the application.

  The sessions module never invokes an xOutput callback with the third parameter set to a value less than or equal to zero. Other than this, no guarantees are made as to the size of the chunks of data returned.

  </details>

  **Реализация C:** [sqlite3.c:241164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241164)

  Источник: [sqlite3.h:13225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13225) · [Адаптер LMX: db.lm2:27366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27366) · [sqlite3.h:13315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13315) · [Адаптер LMX: db.lm2:27366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27366)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fb4bab4136f11582).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L26712)

  **Форма вызова [`sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L26712):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v2(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  **Реализация C:** [sqlite3.c:241034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241034)

  Источник: [sqlite3.h:12882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12882) · [Адаптер LMX: db.lm2:26689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26689) · [sqlite3.c:13204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-13204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9715fb4863f9bb44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L27414)

  **Форма вызова [`sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L27414):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v2_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  **Реализация C:** [sqlite3.c:241141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241141)

  Источник: [sqlite3.h:13330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13330) · [Адаптер LMX: db.lm2:27391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27391) · [sqlite3.c:13652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-13652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b9b94555b853dfc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L26740)

  **Форма вызова [`sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L26740):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v3(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  **Реализация C:** [sqlite3.c:241062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241062)

  Источник: [sqlite3.h:12899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12899) · [Адаптер LMX: db.lm2:26717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26717) · [sqlite3.c:13221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-13221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_72c0973cb270bed6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L27442)

  **Форма вызова [`sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L27442):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v3_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  **Реализация C:** [sqlite3.c:241118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241118)

  Источник: [sqlite3.h:13347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13347) · [Адаптер LMX: db.lm2:27419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27419) · [sqlite3.c:13669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-13669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_595edb9f3f6503cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L24768)

  Объединение двух object набора изменений

  **Форма вызова [`sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L24768):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_concat(input_nA input_pA input_nB input_pB input_pnOut input_ppOut)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Concatenate Two Changeset Objects

  This function is used to concatenate two changesets, A and B, into a single changeset. The result is a changeset equivalent to applying changeset A followed by changeset B.

  This function combines the two input changesets using an sqlite3_changegroup object. Calling it produces similar results as the following code fragment:

  sqlite3_changegroup *pGrp; rc = sqlite3_changegroup_new(&pGrp); if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nA, pA); if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nB, pB); if( rc==SQLITE_OK ){ rc = sqlite3changegroup_output(pGrp, pnOut, ppOut); }else{

  ppOut = 0;

  pnOut = 0; }

  Refer to the sqlite3_changegroup documentation below for details.

  </details>

  **Реализация C:** [sqlite3.c:241965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241965)

  Источник: [sqlite3.h:12440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12440) · [Адаптер LMX: db.lm2:24750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24750) · [sqlite3.h:12466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12466) · [Адаптер LMX: db.lm2:24750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a5b97924f2735d66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L28268)

  * Потоковая версия sqlite3changeset_concat().

  **Форма вызова [`sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L28268):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_concat_strm(input_xInputA input_pInA input_xInputB input_pInB input_xOutput input_pOut)
  ```

  **Реализация C:** [sqlite3.c:241994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241994)

  Источник: [sqlite3.c:241991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241991) · [sqlite3.h:13364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13364) · [Адаптер LMX: db.lm2:28249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_40efc865792e0cf3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L25282)

  получение конфликтующих значений строк из iterator набора изменений

  **Форма вызова [`sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L25282):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_conflict(input_pIter input_iVal input_ppValue)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtain Conflicting Row Values From A Changeset Iterator

  This function should only be used with iterator objects passed to a conflict-handler callback by sqlite3changeset_apply() with either `SQLITE_CHANGESET_DATA` or `SQLITE_CHANGESET_CONFLICT`. If this function is called on any other iterator, `SQLITE_MISUSE` is returned and *ppValue is set to NULL.

  Argument iVal must be greater than or equal to 0, and less than the number of columns in the table affected by the current change. Otherwise, `SQLITE_RANGE` is returned and *ppValue is set to NULL.

  If successful, this function sets *ppValue to point to a protected sqlite3_value object containing the iVal'th value from the "conflicting row" associated with the current conflict-handler callback and returns SQLITE_OK.

  If some other error occurs (e.g. an OOM condition), an SQLite error code is returned and *ppValue is set to NULL.

  </details>

  **Реализация C:** [sqlite3.c:239168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239168)

  Источник: [sqlite3.h:12330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12330) · [Адаптер LMX: db.lm2:25269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25269) · [sqlite3.h:12352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12352) · [Адаптер LMX: db.lm2:25269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f3e87d405b3a6145).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L28813)

  Завершение iterator набора изменений

  **Форма вызова [`sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L28813):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_finalize(input_pIter)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Finalize A Changeset Iterator

  This function is used to finalize an iterator allocated with sqlite3changeset_start().

  This function should only be called on iterators created using the sqlite3changeset_start() function. If an application calls this function with an iterator passed to a conflict-handler by sqlite3changeset_apply(), `SQLITE_MISUSE` is immediately returned and the call has no effect.

  If an error was encountered within a call to an sqlite3changeset_xxx() function (for example an `SQLITE_CORRUPT` in sqlite3changeset_next() or an `SQLITE_NOMEM` in sqlite3changeset_new()) then an error code corresponding to that error is returned by this function. Otherwise, SQLITE_OK is returned. This is to allow the following pattern (pseudo-code):

  sqlite3changeset_start(); while( SQLITE_ROW==sqlite3changeset_next() ){ // Do something with change. } rc = sqlite3changeset_finalize(); if( rc!=SQLITE_OK ){ // An error has occurred }

  Finalize an iterator allocated with sqlite3changeset_start().
  *
  * This function may not be called on iterators passed to a conflict handler
  * callback by changeset_apply().

  </details>

  **Реализация C:** [sqlite3.c:239209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239209)

  Источник: [sqlite3.c:239203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239203) · [sqlite3.h:12375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12375) · [Адаптер LMX: db.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28804)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0aed3cbcfdb4f057).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L25320)

  определение количества нарушений ограничений внешнего ключа

  **Форма вызова [`sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L25320):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_fk_conflicts(input_pIter input_pnOut)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine The Number Of Foreign Key Constraint Violations

  This function may only be called with an iterator passed to an SQLITE_CHANGESET_FOREIGN_KEY conflict handler callback. In this case it sets the output variable to the total number of known foreign key violations in the destination database and returns SQLITE_OK.

  In all other cases this function returns SQLITE_MISUSE.

  </details>

  **Реализация C:** [sqlite3.c:239191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239191)

  Источник: [sqlite3.h:12358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12358) · [Адаптер LMX: db.lm2:25309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25309) · [sqlite3.h:12369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12369) · [Адаптер LMX: db.lm2:25309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25309)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8c73455c3306ad9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L24715)

  инвертировать набор изменений

  **Форма вызова [`sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L24715):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_invert(input_nIn input_pIn input_pnOut input_ppOut)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Invert A Changeset

  This function is used to "invert" a changeset object. Applying an inverted changeset to a database reverses the effects of applying the uninverted changeset. Specifically:

  -  Each DELETE change is changed to an INSERT, and
  -  Each INSERT change is changed to a DELETE, and
  -  For each UPDATE change, the old.* and new.* values are exchanged.

  This function does not change the order in which changes appear within the changeset. It merely reverses the sense of each individual change.

  If successful, a pointer to a buffer containing the inverted changeset is stored in *ppOut, the size of the same buffer is stored in *pnOut, and SQLITE_OK is returned. If an error occurs, both *pnOut and *ppOut are zeroed and an SQLite error code returned.

  It is the responsibility of the caller to eventually call sqlite3_free() on the *ppOut pointer to free the buffer allocation following a successful call to this function.

  WARNING/TODO: This function currently assumes that the input is a valid changeset. If it is not, the results are undefined.

  </details>

  **Реализация C:** [sqlite3.c:239389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239389)

  Источник: [sqlite3.h:12407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12407) · [Адаптер LMX: db.lm2:24700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24700) · [sqlite3.h:12435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12435) · [Адаптер LMX: db.lm2:24700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24700)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_96d4744114fe1b7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L28287)

  * Потоковая версия sqlite3changeset_invert().

  **Форма вызова [`sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L28287):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_invert_strm(input_xInput input_pIn input_xOutput input_pOut)
  ```

  **Реализация C:** [sqlite3.c:239408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239408)

  Источник: [sqlite3.c:239405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239405) · [sqlite3.h:13372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13372) · [Адаптер LMX: db.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_093543dbe7a05d04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L25293)

  Получить новые.* Значения из iterator набора изменений

  **Форма вызова [`sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L25293):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_new(input_pIter input_iVal input_ppValue)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtain new.* Values From A Changeset Iterator

  The pIter argument passed to this function may either be an iterator passed to a conflict-handler by sqlite3changeset_apply(), or an iterator created by sqlite3changeset_start(). In the latter case, the most recent call to sqlite3changeset_next() must have returned SQLITE_ROW. Furthermore, it may only be called if the type of change that the iterator currently points to is either `SQLITE_UPDATE` or `SQLITE_INSERT`. Otherwise, this function returns `SQLITE_MISUSE` and sets *ppValue to NULL.

  Argument iVal must be greater than or equal to 0, and less than the number of columns in the table affected by the current change. Otherwise, `SQLITE_RANGE` is returned and *ppValue is set to NULL.

  If successful, this function sets *ppValue to point to a protected sqlite3_value object containing the iVal'th value from the vector of new row values stored as part of the UPDATE or INSERT change and returns SQLITE_OK. If the change is an UPDATE and does not include a new value for the requested column, *ppValue is set to NULL and SQLITE_OK returned. The name of the function comes from the fact that this is similar to the "new.*" columns available to update or delete triggers.

  If some other error occurs (e.g. an OOM condition), an SQLite error code is returned and *ppValue is set to NULL.

  </details>

  **Реализация C:** [sqlite3.c:239134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239134)

  Источник: [sqlite3.h:12296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12296) · [Адаптер LMX: db.lm2:25269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25269) · [sqlite3.h:12324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12324) · [Адаптер LMX: db.lm2:25269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0d910832d2763d2b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L28822)

  Улучшенный iterator набора изменений

  **Форма вызова [`sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L28822):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_next(input_pIter)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Advance A Changeset Iterator

  This function may only be used with iterators created by the function sqlite3changeset_start(). If it is called on an iterator passed to a conflict-handler callback by sqlite3changeset_apply(), SQLITE_MISUSE is returned and the call has no effect.

  Immediately after an iterator is created by sqlite3changeset_start(), it does not point to any change in the changeset. Assuming the changeset is not empty, the first call to this function advances the iterator to point to the first change in the changeset. Each subsequent call advances the iterator to point to the next change in the changeset (if any). If no error occurs and the iterator points to a valid change after a call to sqlite3changeset_next() has advanced it, SQLITE_ROW is returned. Otherwise, if all changes in the changeset have already been visited, SQLITE_DONE is returned.

  If an error occurs, an SQLite error code is returned. Possible error codes include SQLITE_CORRUPT (if the changeset buffer is corrupt) or SQLITE_NOMEM.

  Advance an iterator created by sqlite3changeset_start() to the next
  * change in the changeset. This function may return SQLITE_ROW, SQLITE_DONE
  * or SQLITE_CORRUPT.
  *
  * This function may not be called on iterators passed to a conflict handler
  * callback by changeset_apply().

  </details>

  **Реализация C:** [sqlite3.c:239054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239054)

  Источник: [sqlite3.c:239046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239046) · [sqlite3.h:12168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12168) · [Адаптер LMX: db.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28804)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4cdd98d5f127deb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L25304)

  Получить старые значения.* Значения из iterator набора изменений

  **Форма вызова [`sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L25304):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_old(input_pIter input_iVal input_ppValue)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtain old.* Values From A Changeset Iterator

  The pIter argument passed to this function may either be an iterator passed to a conflict-handler by sqlite3changeset_apply(), or an iterator created by sqlite3changeset_start(). In the latter case, the most recent call to sqlite3changeset_next() must have returned SQLITE_ROW. Furthermore, it may only be called if the type of change that the iterator currently points to is either `SQLITE_DELETE` or `SQLITE_UPDATE`. Otherwise, this function returns `SQLITE_MISUSE` and sets *ppValue to NULL.

  Argument iVal must be greater than or equal to 0, and less than the number of columns in the table affected by the current change. Otherwise, `SQLITE_RANGE` is returned and *ppValue is set to NULL.

  If successful, this function sets *ppValue to point to a protected sqlite3_value object containing the iVal'th value from the vector of original row values stored as part of the UPDATE or DELETE change and returns SQLITE_OK. The name of the function comes from the fact that this is similar to the "old.*" columns available to update or delete triggers.

  If some other error occurs (e.g. an OOM condition), an SQLite error code is returned and *ppValue is set to NULL.

  </details>

  **Реализация C:** [sqlite3.c:239106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239106)

  Источник: [sqlite3.h:12265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12265) · [Адаптер LMX: db.lm2:25269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25269) · [sqlite3.h:12290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12290) · [Адаптер LMX: db.lm2:25269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2f9dc49f665bcca0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L25264)

  получение текущей операции из iterator набора изменений

  **Форма вызова [`sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L25264):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_op(input_pIter input_pzTab input_pnCol input_pOp input_pbIndirect)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtain The Current Operation From A Changeset Iterator

  The pIter argument passed to this function may either be an iterator passed to a conflict-handler by sqlite3changeset_apply(), or an iterator created by sqlite3changeset_start(). In the latter case, the most recent call to sqlite3changeset_next() must have returned `SQLITE_ROW`. If this is not the case, this function returns `SQLITE_MISUSE`.

  Arguments pOp, pnCol and pzTab may not be NULL. Upon return, three outputs are set through these pointers:

  pOp is set to one of `SQLITE_INSERT`, `SQLITE_DELETE` or `SQLITE_UPDATE`, depending on the type of change that the iterator currently points to;

  pnCol is set to the number of columns in the table affected by the change; and

  pzTab is set to point to a nul-terminated utf-8 encoded string containing the name of the table affected by the current change. The buffer remains valid until either sqlite3changeset_next() is called on the iterator or until the conflict-handler function returns.

  If pbIndirect is not NULL, then *pbIndirect is set to true (1) if the change is an indirect change, or false (0) otherwise. See the documentation for sqlite3session_indirect() for a description of direct and indirect changes.

  If no error occurs, SQLITE_OK is returned. If an error does occur, an SQLite error code is returned. The values of the output variables may not be trusted in this case.

  </details>

  **Реализация C:** [sqlite3.c:239063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239063)

  Источник: [sqlite3.h:12193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12193) · [Адаптер LMX: db.lm2:25247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25247) · [sqlite3.h:12225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12225) · [Адаптер LMX: db.lm2:25247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25247)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f38f3cbff0d2debf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L25337)

  получение определения первичного ключа таблицы

  **Форма вызова [`sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L25337):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_pk(input_pIter input_pabPK input_pnCol)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtain The Primary Key Definition Of A Table

  For each modified table, a changeset includes the following:

  -  The number of columns in the table, and
  -  Which of those columns make up the tables PRIMARY KEY.

  This function is used to find which columns comprise the PRIMARY KEY of the table modified by the change that iterator pIter currently points to. If successful, *pabPK is set to point to an array of nCol entries, where nCol is the number of columns in the table. Elements of *pabPK are set to 0x01 if the corresponding column is part of the tables primary key, or 0x00 if it is not.

  If argument pnCol is not NULL, then *pnCol is set to the number of columns in the table.

  If this function is called when the iterator does not point to a valid entry, SQLITE_MISUSE is returned and the output variables zeroed. Otherwise, SQLITE_OK is returned and the output variables populated as described above.

  </details>

  **Реализация C:** [sqlite3.c:239083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239083)

  Источник: [sqlite3.h:12233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12233) · [Адаптер LMX: db.lm2:25325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25325) · [sqlite3.h:12259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12259) · [Адаптер LMX: db.lm2:25325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5af7c2d3301e164d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L24869)

  Создайте iterator для обхода набора изменений.

  **Форма вызова [`sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L24869):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start(input_pp input_nChangeset input_pChangeset)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Create An Iterator To Traverse A Changeset

  Create an iterator used to iterate through the contents of a changeset. If successful, *pp is set to point to the iterator handle and SQLITE_OK is returned. Otherwise, if an error occurs, *pp is set to zero and an SQLite error code is returned.

  The following functions can be used to advance and query a changeset iterator created by this function:

  -  sqlite3changeset_next()
  -  sqlite3changeset_op()
  -  sqlite3changeset_new()
  -  sqlite3changeset_old()

  It is the responsibility of the caller to eventually destroy the iterator by passing it to sqlite3changeset_finalize(). The buffer containing the changeset (pChangeset) must remain valid until after the iterator is destroyed.

  Assuming the changeset blob was created by one of the sqlite3session_changeset(), sqlite3changeset_concat() or sqlite3changeset_invert() functions, all changes within the changeset that apply to a single table are grouped together. This means that when an application iterates through a changeset using an iterator created by this function, all changes that relate to a single table are visited consecutively. There is no chance that the iterator will visit a change the applies to table X, then one for table Y, and then later on visit another change for table X.

  The behavior of sqlite3changeset_start_v2() and its streaming equivalent may be modified by passing a combination of supported flags (`SQLITE_CHANGESETSTART_INVERT`) as the 4th parameter.

  Note that the sqlite3changeset_start_v2() API is still experimental and therefore subject to change.

  </details>

  **Реализация C:** [sqlite3.c:238488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238488)

  Источник: [sqlite3.h:12101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12101) · [Адаптер LMX: db.lm2:24856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24856) · [sqlite3.h:12142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12142) · [Адаптер LMX: db.lm2:24856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24856)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a616881b876f3ef7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L24900)

  **Форма вызова [`sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L24900):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_strm(input_pp input_xInput input_pIn)
  ```

  **Реализация C:** [sqlite3.c:238508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238508)

  Источник: [sqlite3.h:13378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13378) · [Адаптер LMX: db.lm2:24890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24890) · [sqlite3.c:238509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_74ecb37d53d2478e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L24885)

  **Форма вызова [`sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L24885):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_v2(input_pp input_nChangeset input_pChangeset input_flags)
  ```

  **Реализация C:** [sqlite3.c:238495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238495)

  Источник: [sqlite3.h:12147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12147) · [Адаптер LMX: db.lm2:24874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24874) · [sqlite3.c:12472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-12472)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7beb97cc4d50636a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L24917)

  **Форма вызова [`sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L24917):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_v2_strm(input_pp input_xInput input_pIn input_flags)
  ```

  **Реализация C:** [sqlite3.c:238515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238515)

  Источник: [sqlite3.h:13383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13383) · [Адаптер LMX: db.lm2:24905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24905) · [sqlite3.c:238516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238516)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_59fcfe3a3f1a6abd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L27073)

  создать набор изменений из object сеанса

  **Форма вызова [`sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L27073):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset(input_pSession input_pnChangeset input_ppChangeset)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Generate A Changeset From A Session Object

  Obtain a changeset containing changes to the tables attached to the session object passed as the first argument. If successful, set *ppChangeset to point to a buffer containing the changeset and *pnChangeset to the size of the changeset in bytes before returning SQLITE_OK. If an error occurs, set both *ppChangeset and *pnChangeset to zero and return an SQLite error code.

  A changeset consists of zero or more INSERT, UPDATE and/or DELETE changes, each representing a change to a single row of an attached table. An INSERT change contains the values of each field of a new database row. A DELETE contains the original values of each field of a deleted database row. An UPDATE change contains the original values of each field of an updated database row along with the updated values for each updated non-primary-key column. It is not possible for an UPDATE change to represent a change that modifies the values of primary key columns. If such a change is made, it is represented in a changeset as a DELETE followed by an INSERT.

  Changes are not recorded for rows that have NULL values stored in one or more of their PRIMARY KEY columns. If such a row is inserted or deleted, no corresponding change is present in the changesets returned by this function. If an existing row with one or more NULL values stored in PRIMARY KEY columns is updated so that all PRIMARY KEY columns are non-NULL, only an INSERT is appears in the changeset. Similarly, if an existing row with non-NULL PRIMARY KEY values is updated so that one or more of its PRIMARY KEY columns are set to NULL, the resulting changeset contains a DELETE change only.

  The contents of a changeset may be traversed using an iterator created using the sqlite3changeset_start() API. A changeset may be applied to a database with a compatible schema using the sqlite3changeset_apply() API.

  Within a changeset generated by this function, all changes related to a single table are grouped together. In other words, when iterating through a changeset or when applying a changeset to a database, all changes related to a single table are processed before moving on to the next table. Tables are sorted in the same order in which they were attached (or auto-attached) to the sqlite3_session object. The order in which the changes related to a single table are stored is undefined.

  Following a successful call to this function, it is the responsibility of the caller to eventually free the buffer that *ppChangeset points to using `sqlite3_free()`.

  #### Changeset Generation

  Once a table has been attached to a session object, the session object records the primary key values of all new rows inserted into the table. It also records the original primary key and other column values of any deleted or updated rows. For each unique primary key value, data is only recorded once - the first time a row with said primary key is inserted, updated or deleted in the lifetime of the session.

  There is one exception to the previous paragraph: when a row is inserted, updated or deleted, if one or more of its primary key columns contain a NULL value, no record of the change is made.

  The session object therefore accumulates two types of records - those that consist of primary key values only (created when the user inserts a new record) and those that consist of the primary key values and the original values of other table columns (created when the users deletes or updates a record).

  When this function is called, the requested changeset is created using both the accumulated records and the current contents of the database file. Specifically:

  -  For each record generated by an insert, the database is queried for a row with a matching primary key. If one is found, an INSERT change is added to the changeset. If no such row is found, no change is added to the changeset.

  -  For each record generated by an update or delete, the database is queried for a row with a matching primary key. If such a row is found and one or more of the non-primary key fields have been modified from their original values, an UPDATE change is added to the changeset. Or, if no such row is found in the table, a DELETE change is added to the changeset. If there is a row with a matching primary key in the database, but all fields contain their original values, no change is added to the changeset.

  This means, amongst other things, that if a row is inserted and then later deleted while a session object is active, neither the insert nor the delete will be present in the changeset. Or if a row is deleted and then later a row with the same primary key values inserted while a session object is active, the resulting changeset will contain an UPDATE change instead of a DELETE and an INSERT.

  When a session object is disabled (see the sqlite3session_enable() API), it does not accumulate records when rows are inserted, updated or deleted. This may appear to have some counter-intuitive effects if a single row is written to more than once during a session. For example, if a row is inserted while a session object is enabled, then later deleted while the same session object is disabled, no INSERT record will appear in the changeset, even though the delete took place while the session was disabled.

  Or, if one field of a row is updated while a session is enabled, and then another field of the same row is updated while the session is disabled, the resulting changeset will contain an UPDATE change that updates both fields.

  </details>

  **Реализация C:** [sqlite3.c:238294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238294)

  Источник: [sqlite3.h:11847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11847) · [Адаптер LMX: db.lm2:27060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27060) · [sqlite3.h:11953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11953) · [Адаптер LMX: db.lm2:27060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27060)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_089aeb07975260ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L28998)

  возвращает верхний предел размера набора изменений

  **Форма вызова [`sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L28998):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset_size(input_pSession)
  ```

  <a id="worked-capi_a1d51bebcc7916a6"></a>
  **Пример на LMX · `sqlite3session_changeset_size`**

  Соберём входные данные для `sqlite3session_changeset_size` в одном описании метода.

  ```lm2
  ReadSqlite3sessionChangesetSize:
      @db\sql\sqlite3\sqlite3_session: pSession
      return: db\sql\sqlite3\sqlite3_int64
      run:
          return: db\sql\sqlite3\sqlite3session_changeset_size(pSession)
  ```

  При вызове `run` получим значение типа `sqlite3_int64`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Return An Upper-limit For The Size Of The Changeset

  By default, this function always returns 0. For it to return a useful result, the sqlite3_session object must have been configured to enable this API using sqlite3session_object_config() with the SQLITE_SESSION_OBJCONFIG_SIZE verb.

  When enabled, this function returns an upper limit, in bytes, for the size of the changeset that might be produced if sqlite3session_changeset() were called. The final changeset size might be equal to or smaller than the size in bytes returned by this function.

  Return the maximum size of sqlite3session_changeset() output.

  </details>

  **Реализация C:** [sqlite3.c:238443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238443)

  Источник: [sqlite3.c:238440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238440) · [sqlite3.h:11959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11959) · [Адаптер LMX: db.lm2:28989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a1d51bebcc7916a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L27106)

  * Потоковая версия sqlite3session_changeset().

  **Форма вызова [`sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L27106):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset_strm(input_pSession input_xOutput input_pOut)
  ```

  **Реализация C:** [sqlite3.c:238312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238312)

  Источник: [sqlite3.c:238309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238309) · [sqlite3.h:13389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13389) · [Адаптер LMX: db.lm2:27095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8a43cb2b277f5b6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
