# Векторный поиск в SQL

Векторный поиск в SQL — библиотека sqlite-vec.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql\vector`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| sqlite-vec | [Справка](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L32070) | Добавление векторных функций и модулей виртуальных таблиц vec0/vec_each в соединение SQLite. |

<a id="purpose-operations"></a>
## Векторный поиск в SQL

Инициализация sqlite-vec добавляет в соединение SQLite векторные функции и виртуальные таблицы. Варианты NumPy и static blobs подключают соответствующие способы предоставления данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `pzErrMsg`, `pApi` | Соединение SQLite для регистрации расширения, место для текста ошибки и таблица API, передаваемая SQLite в точку входа. |

- [`db\sql\vector\sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L32082)

  **Форма вызова [`sqlite3_vec_init`](../../docs/core_catalog/bindings/db.lm2#L32082):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
  ```

  **Реализация C:** [sqlite-vec.c:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10064)

  Источник: [sqlite-vec.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:32073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-32073)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_ed587c8c4b279f1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec](https://github.com/asg017/sqlite-vec)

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

  Запрос возвращает 5, поскольку разности равны 3 и 4. Завершим чтение, освободим подготовленный запрос и закроем базу.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.lm3&lang=ru&ref=main#line-1)

- [`db\sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L32089)

  **Форма вызова [`sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L32089):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
  ```

  <a id="worked-capi_5cbd69000ecd14bb"></a>
  **Пример на LMX · `sqlite3_vec_numpy_init`**

  Подключим чтение массивов NumPy в открытом соединении SQLite. Расширение получает указатели на сообщение об ошибке и таблицу функций SQLite.

  ```lm2
  int:
      status := db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(connection errorMessage api)
      ready := status = 0
  ```

  Код 0 означает, что в этом соединении зарегистрированы функция `vec_npy_file` и модуль `vec_npy_each`.

  **Реализация C:** [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)

  Источник: [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_5cbd69000ecd14bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: sqlite-vec.c:10149 (sqlite_vec: sqlite3_vec_numpy_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)

- [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L32096)

  **Форма вызова [`sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L32096):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
  ```

  **Реализация C:** [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10167)

  Источник: [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10167)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_76a7ef813c7b5a8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Исходник C: sqlite-vec.c:10167 (sqlite_vec: sqlite3_vec_static_blobs_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10167)

<a id="example-capi_ed587c8c4b279f1f"></a>
### Пример на LMX · `sqlite3_vec_init`

Откроем SQLite в памяти. Для загрузки sqlite-vec передадим это соединение, пустое поле для сообщения об ошибке и таблицу функций SQLite для расширений.

```lm2
EnableVectors:
    @db\sql\vector\sqlite_vec\sqlite3: database
    @@char: errorMessage
    const: @db\sql\vector\sqlite_vec\sqlite3_api_routines: api
    return: int
    run:
        return: db\sql\vector\sqlite_vec\sqlite3_vec_init(database errorMessage api)
```

Код 0 означает успех. На том же соединении выражение `vec_distance_L2('[0,0]', '[3,4]')` теперь даёт расстояние 5.

[`sqlite3_vec_init`](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_ed587c8c4b279f1f) · [Исходные данные](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L70) · [Проверка вызова](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L93)

**Практические примеры**

- [Вычислить расстояние между векторами в SQLite](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#scenario-more_data_sqlite_vec_distance)
