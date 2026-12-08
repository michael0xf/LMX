# sqlite_vec:sqlite_vec — method reference

Pinned source version: `v0.1.9`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_ed587c8c4b279f1f"></a>
## `sqlite3_vec_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | — |
| `pzErrMsg` | `@@char` | — |
| `pApi` | `@const_sqlite3_api_routines` | — |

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

Source: [sqlite-vec.h:34](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec](https://github.com/asg017/sqlite-vec)


<a id="method-capi_5cbd69000ecd14bb"></a>
## `sqlite3_vec_numpy_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | — |
| `pzErrMsg` | `@@char` | — |
| `pApi` | `@const_sqlite3_api_routines` | — |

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

Source: [sqlite-vec.c:10149](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec: sqlite3_vec_numpy_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)


<a id="method-capi_76a7ef813c7b5a8c"></a>
## `sqlite3_vec_static_blobs_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@sqlite3` | — |
| `pzErrMsg` | `@@char` | — |
| `pApi` | `@const_sqlite3_api_routines` | — |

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

Source: [sqlite-vec.c:10167](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Object storage](https://en.wikipedia.org/wiki/Object_storage) · [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database) · [Wikipedia: Database](https://en.wikipedia.org/wiki/Database) · [Repository: sqlite_vec: sqlite3_vec_static_blobs_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)
