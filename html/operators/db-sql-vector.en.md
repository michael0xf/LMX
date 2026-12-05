# Vector search in SQL

[All operator groups](../operators.en.md)

Group: `db\sql\vector`.

<a id="library-sqlite-vec-sqlite-vec"></a>
## sqlite_vec

Adds vector functions and the vec0/vec_each virtual-table modules to an SQLite connection.

[Library help](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.lm3) · [Operation catalog](../../docs/core_catalog/catalog/sqlite_vec_sqlite_vec.lmx)

### Example

Register sqlite-vec on a fresh in-memory SQLite connection and verify native SQLITE_OK.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_sqlite_vec_sqlite_vec\capi_ed587c8c4b279f1f(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_db` | A successfully opened, fixture-owned SQLite :memory: connection. |
| `arg_pzErrMsg` | A writable char\* error-output slot initialized to NULL. |
| `arg_pApi` | The valid SQLite extension API table for a dynamically loaded extension, or NULL only in the matching SQLITE\_CORE static-link profile. |

Conditions of this example:

- The fixture must use the same SQLite library instance and ABI as the extension. The pApi contract differs between loadable and SQLITE\_CORE builds.
- After registration, the fixture also prepares and executes SELECT vec\_distance\_l2('\[0,0\]','\[3,4\]') through the SQLite adapter.
- SQLite retains registered function/module implementations until the connection closes. Free any allocated initialization error message with sqlite3\_free.

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `sqlite_vec_amalgamation/sqlite-vec.c`

| Operation | Reference and C signature |
| --- | --- |
| [`db\sql\vector\sqlite3_vec_numpy_init`](../../third_party/lmx_c99_compact/vendor/sqlite_vec_amalgamation/sqlite-vec.c#L10149) | `SQLITE_VEC_API int sqlite3_vec_numpy_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )` |
| [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../third_party/lmx_c99_compact/vendor/sqlite_vec_amalgamation/sqlite-vec.c#L10167) | `SQLITE_VEC_API int sqlite3_vec_static_blobs_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )` |

#### `sqlite_vec_amalgamation/sqlite-vec.h`

| Operation | Reference and C signature |
| --- | --- |
| [`db\sql\vector\sqlite3_vec_init`](../../third_party/lmx_c99_compact/vendor/sqlite_vec_amalgamation/sqlite-vec.h#L34) | `SQLITE_VEC_API int sqlite3_vec_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )` |

[All operator groups](../operators.en.md)
