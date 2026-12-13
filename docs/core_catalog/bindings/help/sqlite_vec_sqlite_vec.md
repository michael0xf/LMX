# sqlite_vec:sqlite_vec — method reference

Pinned source version: `v0.1.9`. License: MIT.

<a id="example"></a>
## LMX example · `sqlite3_vec_init`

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

[`sqlite3_vec_init`](#method-capi_ed587c8c4b279f1f)

## Practical examples

- [Compute vector distance in SQLite](#scenario-more_data_sqlite_vec_distance)

## Function examples

[`sqlite3_vec_numpy_init`](#worked-capi_5cbd69000ecd14bb)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_ed587c8c4b279f1f"></a>
## `sqlite3_vec_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection on which the vector extension registers its functions and modules. † |
| `pzErrMsg` | `@@char` | Receives extension-initialization error text when initialization fails. † |
| `pApi` | `const: @sqlite3_api_routines` | SQLite extension API function table supplied by the host SQLite library. † |

**LMX result type:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Call shape [`sqlite3_vec_init`](../db.lm2#L32082):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
```

**C implementation:** [sqlite-vec.c:10064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10064)

Source: [sqlite-vec.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.h&lang=en#line-34) · [LMX adapter: db.lm2:32073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-32073)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.lm3&lang=en&ref=main#line-1)


<a id="method-capi_5cbd69000ecd14bb"></a>
## `sqlite3_vec_numpy_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection on which the vector extension registers its functions and modules. † |
| `pzErrMsg` | `@@char` | Receives extension-initialization error text when initialization fails. † |
| `pApi` | `const: @sqlite3_api_routines` | SQLite extension API function table supplied by the host SQLite library. † |

**LMX result type:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_numpy_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Call shape [`sqlite3_vec_numpy_init`](../db.lm2#L32089):**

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

**C implementation:** [sqlite-vec.c:10149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)

Source: [sqlite-vec.c:10149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [C source: sqlite-vec.c:10149 (sqlite_vec: sqlite3_vec_numpy_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)


<a id="method-capi_76a7ef813c7b5a8c"></a>
## `sqlite3_vec_static_blobs_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection on which the vector extension registers its functions and modules. † |
| `pzErrMsg` | `@@char` | Receives extension-initialization error text when initialization fails. † |
| `pApi` | `const: @sqlite3_api_routines` | SQLite extension API function table supplied by the host SQLite library. † |

**LMX result type:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_static_blobs_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Call shape [`sqlite3_vec_static_blobs_init`](../db.lm2#L32096):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
```

**C implementation:** [sqlite-vec.c:10167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10167)

Source: [sqlite-vec.c:10167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10167)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [C source: sqlite-vec.c:10167 (sqlite_vec: sqlite3_vec_static_blobs_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10167)
