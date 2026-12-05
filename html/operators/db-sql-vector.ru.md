# Векторный поиск в SQL

[Все группы операторов](../operators.ru.md)

Группа: `db\sql\vector`.

<a id="library-sqlite-vec-sqlite-vec"></a>
## sqlite_vec

Добавление векторных функций и модулей виртуальных таблиц vec0/vec_each в соединение SQLite.

[Справка библиотеки](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.lm3) · [Каталог операций](../../docs/core_catalog/catalog/sqlite_vec_sqlite_vec.lmx)

### Пример

Регистрация sqlite-vec в новом соединении SQLite в памяти с проверкой SQLITE_OK.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_db` | A successfully opened, fixture-owned SQLite :memory: connection. |
| `arg_pzErrMsg` | A writable char\* error-output slot initialized to NULL. |
| `arg_pApi` | The valid SQLite extension API table for a dynamically loaded extension, or NULL only in the matching SQLITE\_CORE static-link profile. |

Условия примера:

- The fixture must use the same SQLite library instance and ABI as the extension. The pApi contract differs between loadable and SQLITE\_CORE builds.
- After registration, the fixture also prepares and executes SELECT vec\_distance\_l2('\[0,0\]','\[3,4\]') through the SQLite adapter.
- SQLite retains registered function/module implementations until the connection closes. Free any allocated initialization error message with sqlite3\_free.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `sqlite_vec_amalgamation/sqlite-vec.c`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\sql\vector\sqlite3_vec_numpy_init`](../../third_party/lmx_c99_compact/vendor/sqlite_vec_amalgamation/sqlite-vec.c#L10149) | `SQLITE_VEC_API int sqlite3_vec_numpy_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )` |
| [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../third_party/lmx_c99_compact/vendor/sqlite_vec_amalgamation/sqlite-vec.c#L10167) | `SQLITE_VEC_API int sqlite3_vec_static_blobs_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )` |

#### `sqlite_vec_amalgamation/sqlite-vec.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\sql\vector\sqlite3_vec_init`](../../third_party/lmx_c99_compact/vendor/sqlite_vec_amalgamation/sqlite-vec.h#L34) | `SQLITE_VEC_API int sqlite3_vec_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )` |

[Все группы операторов](../operators.ru.md)
