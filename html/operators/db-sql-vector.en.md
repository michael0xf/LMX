# Vector search in SQL

Vector search in SQL — the sqlite-vec library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql\vector`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| sqlite-vec | [Help](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2) · [Example](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L32070) | Adds vector functions and the vec0/vec_each virtual-table modules to an SQLite connection. |

<a id="purpose-operations"></a>
## Vector search in SQL

Initializing sqlite-vec adds vector functions and virtual tables to an SQLite connection. NumPy and static-blob variants register their respective ways of supplying data.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `pzErrMsg`, `pApi` | The SQLite connection in which to register the extension, error-message storage and the API table SQLite supplies to the entry point. |

- [`db\sql\vector\sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L32082)

  **Call shape [`sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L32082):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
  ```

  **C implementation:** [sqlite-vec.c:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10064)

  Source: [sqlite-vec.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.h&lang=en#line-34) · [LMX adapter: db.lm2:32073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-32073)

  [Full method reference](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#method-capi_ed587c8c4b279f1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec](https://github.com/asg017/sqlite-vec)

  <a id="scenario-more_data_sqlite_vec_distance"></a>
  **Compute vector distance in SQLite**

  Register sqlite-vec in an in-memory SQLite database. L2 distance between [1, 2] and [4, 6] is the square root of the summed squared coordinate differences.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/sqlite3.lm2"

  SqliteVecDistance:
      return: int
      run:
          @db\sql\sqlite3\sqlite3: database := 0
          @db\sql\sqlite3\sqlite3_stmt: query := 0
          Standard\assert(db\sql\open(":memory:", @database) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\vector\sqlite3_vec_init(database, 0, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\prepare_v2(database, "SELECT vec_distance_L2('[1,2]', '[4,6]')", -1, @query, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_ROW() && db\sql\column_double(query, 0) = 5.0)
          Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_DONE())
          Standard\assert(db\sql\finalize(query) = SqliteNative\SQLITE_OK() && db\sql\close(database) = SqliteNative\SQLITE_OK())
          Standard\puts("SQLite vector L2 distance: 5")
          return: 0
  ```

  The query returns 5 because the coordinate differences are 3 and 4. Finish reading, finalize the prepared statement and close the database.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.lm3&lang=en&ref=main#line-1)

- [`db\sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L32089)

  **Call shape [`sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L32089):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
  ```

  <a id="worked-capi_5cbd69000ecd14bb"></a>
  **LMX example · `sqlite3_vec_numpy_init`**

  Enable NumPy array support on an open SQLite connection. Pass pointers to the error message and SQLite API table.

  ```lm2
  int:
      status := db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(connection errorMessage api)
      ready := status = 0
  ```

  A zero status means both the `vec_npy_file` function and the `vec_npy_each` module are registered on this connection.

  **C implementation:** [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)

  Source: [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)

  [Full method reference](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#method-capi_5cbd69000ecd14bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [C source: sqlite-vec.c:10149 (sqlite_vec: sqlite3_vec_numpy_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)

- [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L32096)

  **Call shape [`sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L32096):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
  ```

  **C implementation:** [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10167)

  Source: [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10167)

  [Full method reference](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#method-capi_76a7ef813c7b5a8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [C source: sqlite-vec.c:10167 (sqlite_vec: sqlite3_vec_static_blobs_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10167)

<a id="example-capi_ed587c8c4b279f1f"></a>
### LMX example · `sqlite3_vec_init`

Open an in-memory SQLite connection. Register sqlite-vec using that connection, an empty error message slot and SQLite’s extension API table.

```lm2
EnableVectors:
    @db\sql\vector\sqlite_vec\sqlite3: database
    @@char: errorMessage
    const: @db\sql\vector\sqlite_vec\sqlite3_api_routines: api
    return: int
    run:
        return: db\sql\vector\sqlite_vec\sqlite3_vec_init(database errorMessage api)
```

Status 0 means success. On the same connection `vec_distance_L2('[0,0]', '[3,4]')` now gives distance 5.

[`sqlite3_vec_init`](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#method-capi_ed587c8c4b279f1f) · [Reference inputs](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L70) · [Call check](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L93)

**Practical examples**

- [Compute vector distance in SQLite](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#scenario-more_data_sqlite_vec_distance)
