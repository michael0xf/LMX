# Векторный поиск в SQL

Векторный поиск в SQL — библиотека sqlite-vec.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `db.sql\vector`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| sqlite-vec | [Справка](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L31104) | Добавление векторных функций и модулей виртуальных таблиц vec0/vec_each в соединение SQLite. |

<a id="purpose-operations"></a>
## Векторный поиск в SQL

Инициализация sqlite-vec добавляет в соединение SQLite векторные функции и виртуальные таблицы. Варианты NumPy и static blobs подключают соответствующие способы предоставления данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `pzErrMsg`, `pApi` | Соединение SQLite для регистрации расширения, место для текста ошибки и таблица API, передаваемая SQLite в точку входа. |

- [`db.sql\vector\sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L31117)

  **Форма вызова [`sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L31117):**

  ```lm2
  db.sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
  ```

  **Реализация C:** [sqlite-vec.c:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10064)

  Источник: [sqlite-vec.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.h&lang=ru#line-34) · [LMX adapter: db.lm2:31108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-31108)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_ed587c8c4b279f1f).

  <a id="reading-method-capi_ed587c8c4b279f1f"></a>

  [По теме: Как embeddings и vector search находят похожие слова и объекты](../read.html?doc=html/reading/embeddings.ru.md&lang=ru)

  <a id="scenario-more_data_sqlite_vec_distance"></a>
  **Вычислить расстояние между векторами в SQLite**

  Зарегистрируем sqlite-vec в базе SQLite в памяти. Расстояние L2 между [1, 2] и [4, 6] вычисляется как квадратный корень из суммы квадратов разностей координат.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/sqlite3.lm2"

  SqliteVecDistance:
      return: int
      run:
          database :@db.sql\sqlite3\sqlite3 0
          query :@db.sql\sqlite3\sqlite3_stmt 0
          Standard\assert(db.sql\open(":memory:", @database) = SqliteNative.SQLITE_OK())
          Standard\assert(db.sql\vector\sqlite3_vec_init(database, 0, 0) = SqliteNative.SQLITE_OK())
          Standard\assert(db.sql\prepare_v2(database, "SELECT vec_distance_L2('[1,2]', '[4,6]')", -1, @query, 0) = SqliteNative.SQLITE_OK())
          Standard\assert(db.sql\step(query) = SqliteNative.SQLITE_ROW() && db.sql\column_double(query, 0) = 5.0)
          Standard\assert(db.sql\step(query) = SqliteNative.SQLITE_DONE())
          Standard\assert(db.sql\finalize(query) = SqliteNative.SQLITE_OK() && db.sql\close(database) = SqliteNative.SQLITE_OK())
          Standard\puts("SQLite vector L2 distance: 5")
          return: 0
  ```

  Запрос возвращает 5, поскольку разности равны 3 и 4. Завершим чтение, освободим подготовленный запрос и закроем базу.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.lm3&lang=ru&ref=main#line-1)

- [`db.sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L31124)

  **Форма вызова [`sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L31124):**

  ```lm2
  db.sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
  ```

  <a id="worked-capi_5cbd69000ecd14bb"></a>
  **Пример на LMX · `sqlite3_vec_numpy_init`**

  Подключим чтение массивов NumPy в открытом соединении SQLite. Расширение получает указатели на сообщение об ошибке и таблицу функций SQLite.

  ```lm2
  int:
      status := db.sql\vector\sqlite_vec\sqlite3_vec_numpy_init(connection errorMessage api)
      ready := status = 0
  ```

  Код 0 означает, что в этом соединении зарегистрированы функция `vec_npy_file` и модуль `vec_npy_each`.

  **Реализация C:** [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)

  Источник: [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_5cbd69000ecd14bb).

  <a id="reading-method-capi_5cbd69000ecd14bb"></a>

  [По теме: Как embeddings и vector search находят похожие слова и объекты](../read.html?doc=html/reading/embeddings.ru.md&lang=ru)

- [`db.sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L31131)

  **Форма вызова [`sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L31131):**

  ```lm2
  db.sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
  ```

  **Реализация C:** [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10167)

  Источник: [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10167)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_76a7ef813c7b5a8c).

  <a id="reading-method-capi_76a7ef813c7b5a8c"></a>

  [По теме: Как SQL queries, indexes и transactions организуют базу данных](../read.html?doc=html/reading/sql.ru.md&lang=ru)

<a id="example-capi_ed587c8c4b279f1f"></a>
### Пример на LMX · `sqlite3_vec_init`

Откроем SQLite в памяти. Для загрузки sqlite-vec передадим это соединение, пустое поле для сообщения об ошибке и таблицу функций SQLite для расширений.

```lm2
EnableVectors:
    database :@db.sql\vector\sqlite_vec\sqlite3
    errorMessage :@@char
    const: api :@db.sql\vector\sqlite_vec\sqlite3_api_routines
    return: int
    run:
        return: db.sql\vector\sqlite_vec\sqlite3_vec_init(database errorMessage api)
```

Код 0 означает успех. На том же соединении выражение `vec_distance_L2('[0,0]', '[3,4]')` теперь даёт расстояние 5.

[`sqlite3_vec_init`](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_ed587c8c4b279f1f) · [Исходные данные](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L62) · [Проверка вызова](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L83)

**Практические примеры**

- [Вычислить расстояние между векторами в SQLite](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#scenario-more_data_sqlite_vec_distance)
