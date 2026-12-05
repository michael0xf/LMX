# Vector search in SQL

Vector search in SQL — the sqlite-vec library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `db\sql\vector`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| sqlite-vec | [Help](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx) | [Adapters](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.lm3) | Adds vector functions and the vec0/vec_each virtual-table modules to an SQLite connection. |

<a id="purpose-operations"></a>
## Vector search in SQL

Initializing sqlite-vec adds vector functions and virtual tables to an SQLite connection. NumPy and static-blob variants register their respective ways of supplying data.

| Arguments | Meaning and use |
| --- | --- |
| `db`, `pzErrMsg`, `pApi` | The SQLite connection in which to register the extension, error-message storage and the API table SQLite supplies to the entry point. |

- [`db\sql\vector\sqlite3_vec_init`](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.lm3#L36)
- [`db\sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.lm3#L50)
- [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.lm3#L64)

<a id="example-capi_ed587c8c4b279f1f"></a>
### Example: `db\sql\vector\sqlite3_vec_init`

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
| `arg_pzErrMsg` | A writable char* error-output slot initialized to NULL. |
| `arg_pApi` | The valid SQLite extension API table for a dynamically loaded extension, or NULL only in the matching SQLITE_CORE static-link profile. |

Conditions of this example:

- The fixture must use the same SQLite library instance and ABI as the extension. The pApi contract differs between loadable and SQLITE_CORE builds.
- After registration, the fixture also prepares and executes SELECT vec_distance_l2('[0,0]','[3,4]') through the SQLite adapter.
- SQLite retains registered function/module implementations until the connection closes. Free any allocated initialization error message with sqlite3_free.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx#L57) · [LMX test](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx#L79)

[All operator groups](../operators.en.md)
