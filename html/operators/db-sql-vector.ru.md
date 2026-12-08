# Векторный поиск в SQL

Векторный поиск в SQL — библиотека sqlite-vec.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql\vector`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| sqlite-vec | [Справка](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L31534) | Добавление векторных функций и модулей виртуальных таблиц vec0/vec_each в соединение SQLite. |

<a id="purpose-operations"></a>
## Векторный поиск в SQL

Инициализация sqlite-vec добавляет в соединение SQLite векторные функции и виртуальные таблицы. Варианты NumPy и static blobs подключают соответствующие способы предоставления данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `pzErrMsg`, `pApi` | Соединение SQLite для регистрации расширения, место для текста ошибки и таблица API, передаваемая SQLite в точку входа. |

- [`db\sql\vector\sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L31556)

  **Форма вызова [`sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L31556):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite-vec.c:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10064)

  Источник: [sqlite-vec.h:34](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_ed587c8c4b279f1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec](https://github.com/asg017/sqlite-vec)

- [`db\sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L31563)

  **Форма вызова [`sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L31563):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)

  Источник: [sqlite-vec.c:10149](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_5cbd69000ecd14bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec: sqlite3_vec_numpy_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

- [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L31570)

  **Форма вызова [`sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L31570):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10167)

  Источник: [sqlite-vec.c:10167](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_76a7ef813c7b5a8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec: sqlite3_vec_static_blobs_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

<a id="example-capi_ed587c8c4b279f1f"></a>
### Шаблон вызова: `db\sql\vector\sqlite3_vec_init`

Регистрация sqlite-vec в новом соединении SQLite в памяти с проверкой SQLITE_OK.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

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

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `db` | A successfully opened, fixture-owned SQLite :memory: connection. |
| `pzErrMsg` | A writable char* error-output slot initialized to NULL. |
| `pApi` | The valid SQLite extension API table for a dynamically loaded extension, or NULL only in the matching SQLITE_CORE static-link profile. |

Условия этого примера:

- The fixture must use the same SQLite library instance and ABI as the extension. The pApi contract differs between loadable and SQLITE_CORE builds.
- After registration, the fixture also prepares and executes SELECT vec_distance_l2('[0,0]','[3,4]') through the SQLite adapter.
- SQLite retains registered function/module implementations until the connection closes. Free any allocated initialization error message with sqlite3_free.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| After successful registration, execute SELECT vec_distance_l2('[0,0]', '[3,4]') synchronously on the SAME admitted SQLite connection and return its actual scalar result. Finalize the statement on both success and failure; propagate query failures. Do not return a precomputed distance. | `5.0` |

[Пример LMX](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L62) · [Проверка LMX](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L83)

Статус исполнения проверок: `NOT_RUN`.
