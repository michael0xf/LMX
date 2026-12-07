# sqlite_vec:sqlite_vec — справка по методам

Закреплённая версия исходников: `v0.1.9`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_ed587c8c4b279f1f"></a>
## `sqlite3_vec_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@c.sqlite3` | — |
| `pzErrMsg` | `@@char` | — |
| `pApi` | `c.lmx_sqlite_vec_sqlite_vec_readonly_sqlite3_api_routines_ac96073df2` | — |

```c
SQLITE_VEC_API int sqlite3_vec_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Форма вызова [`sqlite3_vec_init`](../db.lm2#L26082):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_init(input_db input_pzErrMsg input_pApi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite-vec.h:34](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cbd69000ecd14bb"></a>
## `sqlite3_vec_numpy_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@c.sqlite3` | — |
| `pzErrMsg` | `@@char` | — |
| `pApi` | `c.lmx_sqlite_vec_sqlite_vec_readonly_sqlite3_api_routines_ac96073df2` | — |

```c
SQLITE_VEC_API int sqlite3_vec_numpy_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Форма вызова [`sqlite3_vec_numpy_init`](../db.lm2#L26089):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_numpy_init(input_db input_pzErrMsg input_pApi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite-vec.c:10149](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76a7ef813c7b5a8c"></a>
## `sqlite3_vec_static_blobs_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `@c.sqlite3` | — |
| `pzErrMsg` | `@@char` | — |
| `pApi` | `c.lmx_sqlite_vec_sqlite_vec_readonly_sqlite3_api_routines_ac96073df2` | — |

```c
SQLITE_VEC_API int sqlite3_vec_static_blobs_init ( sqlite3 * db , char * * pzErrMsg , const sqlite3_api_routines * pApi )
```

**Native result:** `int`.

**Форма вызова [`sqlite3_vec_static_blobs_init`](../db.lm2#L26096):**

```lm2
db\sql\vector\sqlite_vec\sqlite3_vec_static_blobs_init(input_db input_pzErrMsg input_pApi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sqlite-vec.c:10167](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
