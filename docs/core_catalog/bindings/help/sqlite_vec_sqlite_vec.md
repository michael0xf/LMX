# sqlite_vec:sqlite_vec — method reference

Pinned source version: `v0.1.9`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_ed587c8c4b279f1f"></a>
## `sqlite3_vec_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection on which the vector extension registers its functions and modules. † |
| `pzErrMsg` | `@@char` | Receives extension-initialization error text when initialization fails. † |
| `pApi` | `@const_sqlite3_api_routines` | SQLite extension API function table supplied by the host SQLite library. † |

**LMX result type:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Call shape [`sqlite3_vec_init`](../db.lm2#L31556):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sqlite-vec.c:10064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10064)

Source: [sqlite-vec.h:34](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.h#L34)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec](https://github.com/asg017/sqlite-vec)


<a id="method-capi_5cbd69000ecd14bb"></a>
## `sqlite3_vec_numpy_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection on which the vector extension registers its functions and modules. † |
| `pzErrMsg` | `@@char` | Receives extension-initialization error text when initialization fails. † |
| `pApi` | `@const_sqlite3_api_routines` | SQLite extension API function table supplied by the host SQLite library. † |

**LMX result type:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_numpy_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Call shape [`sqlite3_vec_numpy_init`](../db.lm2#L31563):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sqlite-vec.c:10149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)

Source: [sqlite-vec.c:10149](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec: sqlite3_vec_numpy_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)


<a id="method-capi_76a7ef813c7b5a8c"></a>
## `sqlite3_vec_static_blobs_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | SQLite connection on which the vector extension registers its functions and modules. † |
| `pzErrMsg` | `@@char` | Receives extension-initialization error text when initialization fails. † |
| `pApi` | `@const_sqlite3_api_routines` | SQLite extension API function table supplied by the host SQLite library. † |

**LMX result type:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_static_blobs_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Call shape [`sqlite3_vec_static_blobs_init`](../db.lm2#L31570):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sqlite-vec.c:10167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10167)

Source: [sqlite-vec.c:10167](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec: sqlite3_vec_static_blobs_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)
