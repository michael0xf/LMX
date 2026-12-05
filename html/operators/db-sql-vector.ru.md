# Векторный поиск в SQL

Векторный поиск в SQL — библиотека sqlite-vec.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql\vector`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| sqlite-vec | [Справка](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L33705) | Добавление векторных функций и модулей виртуальных таблиц vec0/vec_each в соединение SQLite. |

<a id="purpose-operations"></a>
## Векторный поиск в SQL

Инициализация sqlite-vec добавляет в соединение SQLite векторные функции и виртуальные таблицы. Варианты NumPy и static blobs подключают соответствующие способы предоставления данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `pzErrMsg`, `pApi` | Соединение SQLite для регистрации расширения, место для текста ошибки и таблица API, передаваемая SQLite в точку входа. |

- [`db\sql\vector\sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L33713)
- [`db\sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L33718)
- [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L33723)

<a id="example-capi_ed587c8c4b279f1f"></a>
### Пример: `db\sql\vector\sqlite3_vec_init`

Регистрация sqlite-vec в новом соединении SQLite в памяти с проверкой SQLITE_OK.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: db\sql\vector\sqlite_vec\prepared\sqlite3_vec_init(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx#L59) · [Тест на LMX](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lmx#L80)

[Все группы операторов](../operators.ru.md)
