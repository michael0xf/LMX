# Vector search in SQL

Vector search in SQL — the sqlite-vec library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql\vector`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| sqlite-vec | [Help](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L31534) | Adds vector functions and the vec0/vec_each virtual-table modules to an SQLite connection. |

<a id="purpose-operations"></a>
## Vector search in SQL

Initializing sqlite-vec adds vector functions and virtual tables to an SQLite connection. NumPy and static-blob variants register their respective ways of supplying data.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `pzErrMsg`, `pApi` | The SQLite connection in which to register the extension, error-message storage and the API table SQLite supplies to the entry point. |

- [`db\sql\vector\sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L31556)

  **Call shape [`sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L31556):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite-vec.c:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10064)

  Source: [sqlite-vec.h:34](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#method-capi_ed587c8c4b279f1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec](https://github.com/asg017/sqlite-vec)

- [`db\sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L31563)

  **Call shape [`sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L31563):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)

  Source: [sqlite-vec.c:10149](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

  [Full method reference](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#method-capi_5cbd69000ecd14bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec: sqlite3_vec_numpy_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

- [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L31570)

  **Call shape [`sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L31570):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10167)

  Source: [sqlite-vec.c:10167](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

  [Full method reference](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md#method-capi_76a7ef813c7b5a8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec: sqlite3_vec_static_blobs_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

<a id="example-capi_ed587c8c4b279f1f"></a>
### Call template: `db\sql\vector\sqlite3_vec_init`

Register sqlite-vec on a fresh in-memory SQLite connection and verify native SQLITE_OK.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @db\sql\vector\sqlite_vec\sqlite3: db
        @@char: pzErrMsg
        @db\sql\vector\sqlite_vec\const_sqlite3_api_routines: pApi
        return: int
        run:
            return: db\sql\vector\sqlite3_vec_init(db pzErrMsg pApi)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `db` | A successfully opened, fixture-owned SQLite :memory: connection. |
| `pzErrMsg` | A writable char* error-output slot initialized to NULL. |
| `pApi` | The valid SQLite extension API table for a dynamically loaded extension, or NULL only in the matching SQLITE_CORE static-link profile. |

Conditions of this example:

- The fixture must use the same SQLite library instance and ABI as the extension. The pApi contract differs between loadable and SQLITE_CORE builds.
- After registration, the fixture also prepares and executes SELECT vec_distance_l2('[0,0]','[3,4]') through the SQLite adapter.
- SQLite retains registered function/module implementations until the connection closes. Free any allocated initialization error message with sqlite3_free.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| After successful registration, execute SELECT vec_distance_l2('[0,0]', '[3,4]') synchronously on the SAME admitted SQLite connection and return its actual scalar result. Finalize the statement on both success and failure; propagate query failures. Do not return a precomputed distance. | `5.0` |

[LMX example](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L62) · [LMX test](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L83)

Test execution status: `NOT_RUN`.
