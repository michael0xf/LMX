# Векторный поиск в SQL

Векторный поиск в SQL — библиотека sqlite-vec.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql\vector`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| sqlite-vec | [Справка](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L31534) | Добавление векторных функций и модулей виртуальных таблиц vec0/vec_each в соединение SQLite. |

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

  **Реализация C:** [sqlite-vec.c:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10064)

  Источник: [sqlite-vec.h:34](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_ed587c8c4b279f1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec](https://github.com/asg017/sqlite-vec)

- [`db\sql\vector\sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L31563)

  **Форма вызова [`sqlite3_vec_numpy_init`](../../docs/core_catalog/bindings/db.lm2#L31563):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
  ```

  <a id="worked-capi_5cbd69000ecd14bb"></a>
  **Пример на LMX · `sqlite3_vec_numpy_init`**

  Подключим чтение массивов NumPy в открытом соединении SQLite. Расширение получает указатели на сообщение об ошибке и таблицу функций SQLite.

  ```lm2
  int: status db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(connection errorMessage api)
  int: ready status = 0
  ```

  Код 0 означает, что в этом соединении зарегистрированы функция `vec_npy_file` и модуль `vec_npy_each`.

  **Реализация C:** [sqlite-vec.c:10149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)

  Источник: [sqlite-vec.c:10149](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_5cbd69000ecd14bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec: sqlite3_vec_numpy_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

- [`db\sql\vector\sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L31570)

  **Форма вызова [`sqlite3_vec_static_blobs_init`](../../docs/core_catalog/bindings/db.lm2#L31570):**

  ```lm2
  db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
  ```

  **Реализация C:** [sqlite-vec.c:10167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10167)

  Источник: [sqlite-vec.c:10167](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

  [Полная справка](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_76a7ef813c7b5a8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec: sqlite3_vec_static_blobs_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

<a id="example-capi_ed587c8c4b279f1f"></a>
### Пример на LMX · `sqlite3_vec_init`

Откроем SQLite в памяти. Для загрузки sqlite-vec передадим это соединение, пустое поле для сообщения об ошибке и таблицу функций SQLite для расширений.

```lm2
EnableVectors:
    @db\sql\vector\sqlite_vec\sqlite3: database
    @@char: errorMessage
    @db\sql\vector\sqlite_vec\const_sqlite3_api_routines: api
    return: int
    run:
        return: db\sql\vector\sqlite_vec\sqlite3_vec_init(database errorMessage api)
```

Код 0 означает успех. На том же соединении выражение `vec_distance_L2('[0,0]', '[3,4]')` теперь даёт расстояние 5.

[`sqlite3_vec_init`](../../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#method-capi_ed587c8c4b279f1f) · [Исходные данные](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L62) · [Проверка вызова](../../docs/core_catalog/bindings/sqlite_vec_sqlite_vec.help.lm2#L83)
