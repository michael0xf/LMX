# sqlite_vec:sqlite_vec — справка по методам

Закреплённая версия исходников: `v0.1.9`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_ed587c8c4b279f1f"></a>
## `sqlite3_vec_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Соединение SQLite, на котором векторное расширение регистрирует функции и модули. † |
| `pzErrMsg` | `@@char` | Принимает текст ошибки инициализации расширения при неудаче. † |
| `pApi` | `@const_sqlite3_api_routines` | Таблица функций API расширений SQLite, предоставленная библиотекой SQLite хоста. † |

**Тип результата LMX:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vec_init`](../db.lm2#L31556):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sqlite-vec.c:10064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10064)

Источник: [sqlite-vec.h:34](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.h#L34)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec](https://github.com/asg017/sqlite-vec)


<a id="method-capi_5cbd69000ecd14bb"></a>
## `sqlite3_vec_numpy_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Соединение SQLite, на котором векторное расширение регистрирует функции и модули. † |
| `pzErrMsg` | `@@char` | Принимает текст ошибки инициализации расширения при неудаче. † |
| `pApi` | `@const_sqlite3_api_routines` | Таблица функций API расширений SQLite, предоставленная библиотекой SQLite хоста. † |

**Тип результата LMX:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_numpy_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vec_numpy_init`](../db.lm2#L31563):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sqlite-vec.c:10149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)

Источник: [sqlite-vec.c:10149](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec: sqlite3_vec_numpy_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)


<a id="method-capi_76a7ef813c7b5a8c"></a>
## `sqlite3_vec_static_blobs_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@sqlite3` | Соединение SQLite, на котором векторное расширение регистрирует функции и модули. † |
| `pzErrMsg` | `@@char` | Принимает текст ошибки инициализации расширения при неудаче. † |
| `pApi` | `@const_sqlite3_api_routines` | Таблица функций API расширений SQLite, предоставленная библиотекой SQLite хоста. † |

**Тип результата LMX:** `int`.

```c
SQLITE_VEC_API int sqlite3_vec_static_blobs_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Нативный результат:** `int`.

**Форма вызова [`sqlite3_vec_static_blobs_init`](../db.lm2#L31570):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sqlite-vec.c:10167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10167)

Источник: [sqlite-vec.c:10167](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database) · [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: sqlite_vec: sqlite3_vec_static_blobs_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)
