# Векторный поиск в SQL

Векторный поиск в SQL — библиотека sqlite-vec.

[Все группы операторов](../operators.ru.md)

Группа: `db\sql\vector`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| sqlite-vec | [Справка](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.lm3) | [Каталог](../../docs/core_catalog/catalog/sqlite_vec_sqlite_vec.lmx) |

<a id="purpose-operations"></a>
## Векторный поиск в SQL

- [`db\sql\vector\sqlite3_vec_init`](../../docs/core_catalog/catalog/sqlite_vec_sqlite_vec.lmx#L42)
- [`db\sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/catalog/sqlite_vec_sqlite_vec.lmx#L43)
- [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/catalog/sqlite_vec_sqlite_vec.lmx#L44)

<a id="example-capi_ed587c8c4b279f1f"></a>
### Пример: `db\sql\vector\sqlite3_vec_init`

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
| `arg_db` | Успешно открытое соединение SQLite `:memory:`, принадлежащее примеру. |
| `arg_pzErrMsg` | Доступная для записи выходная ячейка ошибки `char*`, первоначально равная `NULL`. |
| `arg_pApi` | Корректная таблица API расширений SQLite для динамически загружаемого расширения. `NULL` допустим только в соответствующем профиле статической компоновки `SQLITE_CORE`. |

Условия примера:

- Пример должен использовать тот же экземпляр библиотеки SQLite и тот же ABI, что и расширение. Контракт `pApi` различается для загружаемых сборок и `SQLITE_CORE`.
- После регистрации пример также подготавливает и выполняет `SELECT vec_distance_l2('[0,0]','[3,4]')` через адаптер SQLite.
- SQLite сохраняет зарегистрированные реализации функций и модулей до закрытия соединения. Выделенное сообщение об ошибке инициализации освобождается через `sqlite3_free`.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx)

[Все группы операторов](../operators.ru.md)
