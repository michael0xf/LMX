# storage_extra:flashdb — справка по методам

Закреплённая версия исходников: `2.2.99 header version at pinned snapshot`. Лицензия: Apache-2.0.

<a id="example"></a>
## Пример на LMX · `fdb_calc_crc32`

Проверим контрольную сумму записи FlashDB из девяти байтов ASCII `123456789`. Для новой записи начнём с нуля.

```lm2
RecordChecksum:
    const: @: bytes
    return: uint32_t
    run:
        uint32_t: initial := 0
        size_t: count := 9
        return: db\flash\flashdb\fdb_calc_crc32(initial bytes count)
```

Получим `0xCBF43926`. Для сравнения после чтения важно взять те же девять байтов.

[`fdb_calc_crc32`](#method-capi_53cb14645e095a52)

## Практические примеры

- [Сохранить настройку FlashDB между открытиями](#scenario-more_data_flashdb_key)

## Примеры вызовов

[`fdb_kv_iterate`](#worked-capi_2ad149b4b16779bc) · [`fdb_kv_set_default`](#worked-capi_628fca2eb651acab) · [`fdb_tsl_max_blob_count`](#worked-capi_f546146fef060058)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_4a16a46d0f1341e9"></a>
## `fdb_blob_make`

капля API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blob` | `fdb_blob_t` | BLOB-object |
| `value_buf` | `const: @` | buffer значений |
| `buf_len` | `size_t` | длина buffer |

**Тип результата LMX:** `fdb_blob_t`.

```c
fdb_blob_t fdb_blob_make ( fdb_blob_t blob , const void * value_buf , size_t buf_len )
```

**Результат:** новый object BLOB-object

**Форма вызова [`fdb_blob_make`](../db.lm2#L16183):**

```lm2
db\flash\flashdb\fdb_blob_make(input_blob input_value_buf input_buf_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создайте object blob.

</details>

**Реализация C:** [fdb_utils.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-221)

Источник: [fdb_utils.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-212) · [flashdb.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:16172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16172) · [flashdb.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:16172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:45 (flashdb: fdb_blob_make)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:16172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16172)


<a id="method-capi_3d736e02188a006b"></a>
## `fdb_blob_read`

Считайте object BLOB-object в базе данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_db_t` | object базы данных |
| `blob` | `fdb_blob_t` | BLOB-object |

**Тип результата LMX:** `size_t`.

```c
size_t fdb_blob_read ( fdb_db_t db , fdb_blob_t blob )
```

**Результат:** длина чтения

**Форма вызова [`fdb_blob_read`](../db.lm2#L16197):**

```lm2
db\flash\flashdb\fdb_blob_read(input_db input_blob)
```

**Реализация C:** [fdb_utils.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-237)

Источник: [fdb_utils.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-229) · [flashdb.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:16188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16188)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:46 (flashdb: fdb_blob_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:16188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16188)


<a id="method-capi_53cb14645e095a52"></a>
## `fdb_calc_crc32`

fdb_utils.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `uint32_t` | накопленное значение CRC32, при первом вызове должно быть 0 |
| `buf` | `const: @` | buffer для расчета значения CRC32 для |
| `size` | `size_t` | byte в buffer |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t fdb_calc_crc32 ( uint32_t crc , const void * buf , size_t size )
```

**Результат:** расчетное значение CRC32

**Форма вызова [`fdb_calc_crc32`](../db.lm2#L16541):**

```lm2
db\flash\flashdb\fdb_calc_crc32(input_crc input_buf input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычислите значение CRC32 buffer memory.

</details>

**Реализация C:** [fdb_utils.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-77)

Источник: [fdb_utils.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-68) · [flashdb.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:16530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16530) · [flashdb.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:16530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16530)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:74 (flashdb: fdb_calc_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:16530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16530)


<a id="method-capi_98e496e51cb69bb3"></a>
## `fdb_kv_del`

Удалите KV.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const: @char` | KV имя |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_del ( fdb_kvdb_t db , const char * key )
```

**Результат:** результат

**Форма вызова [`fdb_kv_del`](../db.lm2#L16238):**

```lm2
db\flash\flashdb\fdb_kv_del(input_db input_key)
```

**Реализация C:** [fdb_kvdb.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1337)

Источник: [fdb_kvdb.c:1329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1329) · [flashdb.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:16229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16229)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:53 (flashdb: fdb_kv_del)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:16229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16229)


<a id="method-capi_3fc2f12d82f1df10"></a>
## `fdb_kv_get`

Получите значение KV по имени ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const: @char` | KV имя |

**Тип результата LMX:** `@char`.

```c
char * fdb_kv_get ( fdb_kvdb_t db , const char * key )
```

**Результат:** ценность

**Форма вызова [`fdb_kv_get`](../db.lm2#L16251):**

```lm2
db\flash\flashdb\fdb_kv_get(input_db input_key)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: эта function не поддерживается реентерабельно

Примечание: эта function устарела

</details>

**Реализация C:** [fdb_kvdb.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-792)

Источник: [fdb_kvdb.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-781) · [flashdb.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:16242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16242)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:50 (flashdb: fdb_kv_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:16242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16242)


<a id="method-capi_1b5fc2e51410825f"></a>
## `fdb_kv_get_blob`

Получите значение большого двоичного объекта KV по имени ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const: @char` | KV имя |
| `blob` | `fdb_blob_t` | BLOB-object |

**Тип результата LMX:** `size_t`.

```c
size_t fdb_kv_get_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

**Результат:** на самом деле получить размер при успешном

**Форма вызова [`fdb_kv_get_blob`](../db.lm2#L16316):**

```lm2
db\flash\flashdb\fdb_kv_get_blob(input_db input_key input_blob)
```

**Реализация C:** [fdb_kvdb.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-761)

Источник: [fdb_kvdb.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-752) · [flashdb.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:16305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16305)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:52 (flashdb: fdb_kv_get_blob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:16305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16305)


<a id="method-capi_35b1e5bc84f6024a"></a>
## `fdb_kv_get_obj`

Получите object KV по имени ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const: @char` | KV имя |
| `kv` | `fdb_kv_t` | object KV |

**Тип результата LMX:** `fdb_kv_t`.

```c
fdb_kv_t fdb_kv_get_obj ( fdb_kvdb_t db , const char * key , fdb_kv_t kv )
```

**Результат:** object KV, если он не NULL

**Форма вызова [`fdb_kv_get_obj`](../db.lm2#L16332):**

```lm2
db\flash\flashdb\fdb_kv_get_obj(input_db input_key input_kv)
```

**Реализация C:** [fdb_kvdb.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-715)

Источник: [fdb_kvdb.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-706) · [flashdb.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:16321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16321)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:54 (flashdb: fdb_kv_get_obj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:16321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16321)


<a id="method-capi_2ad149b4b16779bc"></a>
## `fdb_kv_iterate`

iterator базы данных KV.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `itr` | `fdb_kv_iterator_t` | structure iterator |

**Тип результата LMX:** `native_bool`.

```c
bool fdb_kv_iterate ( fdb_kvdb_t db , fdb_kv_iterator_t itr )
```

**Результат:** false, если итерация завершена, true, если итерация не завершена.

**Форма вызова [`fdb_kv_iterate`](../db.lm2#L16359):**

```lm2
db\flash\flashdb\fdb_kv_iterate(input_db input_itr)
```

<a id="worked-capi_2ad149b4b16779bc"></a>
**Пример на LMX · `fdb_kv_iterate`**

Обойдём записи базы с помощью заранее инициализированного итератора. На каждом шаге будем считать одну найденную запись.

```lm2
size_t: count := 0
while: db\flash\flashdb\fdb_kv_iterate(store iterator)
    count += 1
```

Когда записи кончатся, функция вернёт ложь и цикл завершится. Для пустой базы счётчик останется нулевым.

**Реализация C:** [fdb_kvdb.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1946)

Источник: [fdb_kvdb.c:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1938) · [flashdb.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:16350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16350)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:59 (flashdb: fdb_kv_iterate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:16350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16350)


<a id="method-capi_815edbea5ceb9f87"></a>
## `fdb_kv_iterator_init`

Инициализация базы данных KV.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `itr` | `fdb_kv_iterator_t` | structure iterator, которая будет инициализирована |

**Тип результата LMX:** `fdb_kv_iterator_t`.

```c
fdb_kv_iterator_t fdb_kv_iterator_init ( fdb_kvdb_t db , fdb_kv_iterator_t itr )
```

**Результат:** pointer на инициализированный iterator.

**Форма вызова [`fdb_kv_iterator_init`](../db.lm2#L16346):**

```lm2
db\flash\flashdb\fdb_kv_iterator_init(input_db input_itr)
```

**Реализация C:** [fdb_kvdb.c:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1924)

Источник: [fdb_kvdb.c:1916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1916) · [flashdb.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:16337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16337)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:58 (flashdb: fdb_kv_iterator_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:16337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16337)


<a id="method-capi_d2bff7ccd8c25c97"></a>
## `fdb_kv_print`

Распечатайте все KV.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |

```c
void fdb_kv_print ( fdb_kvdb_t db )
```

**Нативный результат:** `void`.

**Форма вызова [`fdb_kv_print`](../db.lm2#L16062):**

```lm2
db\flash\flashdb\fdb_kv_print(input_db)
```

**Реализация C:** [fdb_kvdb.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1553)

Источник: [fdb_kvdb.c:1548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1548) · [flashdb.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:16057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16057)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:57 (flashdb: fdb_kv_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:16057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16057)


<a id="method-capi_06c2c98d9b511577"></a>
## `fdb_kv_set`

Ключ-значение API как KV DB

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const: @char` | KV имя |
| `value` | `const: @char` | Значение KV |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_set ( fdb_kvdb_t db , const char * key , const char * value )
```

**Результат:** результат

**Форма вызова [`fdb_kv_set`](../db.lm2#L16266):**

```lm2
db\flash\flashdb\fdb_kv_set(input_db input_key input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите string KV. Если это значение NULL, удалите его.
Если не найдете его во флеше, то создайте.

</details>

**Реализация C:** [fdb_kvdb.c:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1431)

Источник: [fdb_kvdb.c:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1421) · [flashdb.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:16256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16256) · [flashdb.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:16256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:49 (flashdb: fdb_kv_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:16256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16256)

<a id="scenario-more_data_flashdb_key"></a>
**Сохранить настройку FlashDB между открытиями**

Включим файловый режим FlashDB с четырьмя секторами по 4096 байтов. Запишем строковую настройку mode=auto и закроем базу, чтобы повторное чтение проверило сохранённые данные.

```lm3
include: "../bindings/db.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_flashdb.lm2"

FlashdbKey:
    return: int
    run:
        FlashdbNative\Database: database
        db\flash\flashdb\struct_fdb_default_kv: defaults
        Standard\memset(@database, 0, sizeof(database))
        Standard\memset(@defaults, 0, sizeof(defaults))
        uint32_t:
            sectorSize := 4096
            maximumSize := 16384
        native_bool: fileMode := true
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
        Standard\assert(db\flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = FlashdbNative\FDB_NO_ERR())
        Standard\assert(db\flash\fdb_kv_set(@database, "mode", "auto") = FlashdbNative\FDB_NO_ERR())
        Standard\assert(db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
        Standard\memset(@database, 0, sizeof(database))
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
        db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
        Standard\assert(db\flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = FlashdbNative\FDB_NO_ERR())
        const: @char: value := db\flash\fdb_kv_get(@database, "mode")
        Standard\assert(value != 0 && Standard\strcmp(value, "auto") = 0)
        Standard\assert(db\flash\fdb_kvdb_check(@database) = FlashdbNative\FDB_NO_ERR() && db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
        [32]char: path
        int: i := 0
        while: i < 4
            Standard\assert(FlashdbNative\storageFileName(path, length(path), i) > 0)
            Standard\remove(@path[0])
            i := i + 1
        Standard\puts("FlashDB after reopen: mode=auto")
        return: 0
```

После нового открытия mode по-прежнему равен auto, а проверка базы проходит. Полученная строка принадлежит базе; читаем её до закрытия и удаляем файлы учебного примера.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_70bb472b684b63b9"></a>
## `fdb_kv_set_blob`

Установите большой двоичный объект KV. Если значение BLOB-объекта равно NULL, удалите его. Если не найдете его во флеше, то создайте.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const: @char` | KV имя |
| `blob` | `fdb_blob_t` | BLOB-object |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_set_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

**Результат:** результат

**Форма вызова [`fdb_kv_set_blob`](../db.lm2#L16301):**

```lm2
db\flash\flashdb\fdb_kv_set_blob(input_db input_key input_blob)
```

**Реализация C:** [fdb_kvdb.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1401)

Источник: [fdb_kvdb.c:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1391) · [flashdb.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16290)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:51 (flashdb: fdb_kv_set_blob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16290)


<a id="method-capi_628fca2eb651acab"></a>
## `fdb_kv_set_default`

восстановление всех KV по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_set_default ( fdb_kvdb_t db )
```

**Результат:** результат

**Форма вызова [`fdb_kv_set_default`](../db.lm2#L16039):**

```lm2
db\flash\flashdb\fdb_kv_set_default(input_db)
```

<a id="worked-capi_628fca2eb651acab"></a>
**Пример на LMX · `fdb_kv_set_default`**

После проверки настроек восстановим исходные значения в тестовой базе. Эта операция заменяет сохранённые записи.

```lm2
db\flash\flashdb\fdb_err_t: status := db\flash\flashdb\fdb_kv_set_default(testStore)
int: restored := status = 0
```

Код 0 означает, что восстановление удалось. Только тогда следующий тест может рассчитывать на исходные настройки.

**Реализация C:** [fdb_kvdb.c:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1494)

Источник: [fdb_kvdb.c:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1488) · [flashdb.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:16032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16032)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:56 (flashdb: fdb_kv_set_default)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:16032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16032)


<a id="method-capi_c205c0f8b5997740"></a>
## `fdb_kv_to_blob`

Преобразуйте object KV в object blob.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kv` | `fdb_kv_t` | object KV |
| `blob` | `fdb_blob_t` | BLOB-object |

**Тип результата LMX:** `fdb_blob_t`.

```c
fdb_blob_t fdb_kv_to_blob ( fdb_kv_t kv , fdb_blob_t blob )
```

**Результат:** новый object BLOB-object

**Форма вызова [`fdb_kv_to_blob`](../db.lm2#L16224):**

```lm2
db\flash\flashdb\fdb_kv_to_blob(input_kv input_blob)
```

**Реализация C:** [fdb_kvdb.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-743)

Источник: [fdb_kvdb.c:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-735) · [flashdb.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:16215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16215)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:55 (flashdb: fdb_kv_to_blob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:16215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16215)


<a id="method-capi_779431ee1686438b"></a>
## `fdb_kvdb_check`

Проверка целостности базы данных

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kvdb_check ( fdb_kvdb_t db )
```

**Результат:** результат, FDB_NO_ERR: проверьте OK

**Форма вызова [`fdb_kvdb_check`](../db.lm2#L16046):**

```lm2
db\flash\flashdb\fdb_kvdb_check(input_db)
```

**Реализация C:** [fdb_kvdb.c:2003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-2003)

Источник: [fdb_kvdb.c:1996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1996) · [flashdb.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:16032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16032)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:37 (flashdb: fdb_kvdb_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:16032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16032)


<a id="method-capi_a5f7f34f4267829a"></a>
## `fdb_kvdb_control`

Эта function получит или установит некоторые параметры базы данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `cmd` | `int` | команда управления |
| `arg` | `@` | argument |

```c
void fdb_kvdb_control ( fdb_kvdb_t db , int cmd , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`fdb_kvdb_control`](../db.lm2#L16373):**

```lm2
db\flash\flashdb\fdb_kvdb_control(input_db input_cmd input_arg)
```

**Реализация C:** [fdb_kvdb.c:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1743)

Источник: [fdb_kvdb.c:1736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1736) · [flashdb.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:16364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16364)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:36 (flashdb: fdb_kvdb_control)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:16364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16364)


<a id="method-capi_6806010c766cf349"></a>
## `fdb_kvdb_deinit`

Инициализация базы данных KV.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kvdb_deinit ( fdb_kvdb_t db )
```

**Результат:** результат

**Форма вызова [`fdb_kvdb_deinit`](../db.lm2#L16053):**

```lm2
db\flash\flashdb\fdb_kvdb_deinit(input_db)
```

**Реализация C:** [fdb_kvdb.c:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1906)

Источник: [fdb_kvdb.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1899) · [flashdb.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:16032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16032)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:38 (flashdb: fdb_kvdb_deinit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:16032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16032)


<a id="method-capi_8a77e48d180e5fbd"></a>
## `fdb_kvdb_init`

База данных FlashDB API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `name` | `const: @char` | имя базы данных |
| `path` | `const: @char` | Режим FAL: имя раздела, режим файла: путь к каталогу, сохраненному в базе данных. |
| `default_kv` | `@struct_fdb_default_kv` | набор KV по умолчанию @see fdb_default_kv |
| `user_data` | `@` | пользовательские данные |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kvdb_init ( fdb_kvdb_t db , const char * name , const char * path , struct fdb_default_kv * default_kv , void * user_data )
```

**Результат:** результат

**Форма вызова [`fdb_kvdb_init`](../db.lm2#L16285):**

```lm2
db\flash\flashdb\fdb_kvdb_init(input_db input_name input_path input_default_kv input_user_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Инициализация базы данных KV.

</details>

**Реализация C:** [fdb_kvdb.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1811)

Источник: [fdb_kvdb.c:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1800) · [flashdb.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16271) · [flashdb.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16271)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:34 (flashdb: fdb_kvdb_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:16271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16271)


<a id="method-capi_53d690312f4cd225"></a>
## `fdb_tsdb_control`

Эта function получит или установит некоторые параметры базы данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `cmd` | `int` | команда управления |
| `arg` | `@` | argument |

```c
void fdb_tsdb_control ( fdb_tsdb_t db , int cmd , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`fdb_tsdb_control`](../db.lm2#L16511):**

```lm2
db\flash\flashdb\fdb_tsdb_control(input_db input_cmd input_arg)
```

**Реализация C:** [fdb_tsdb.c:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-940)

Источник: [fdb_tsdb.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-933) · [flashdb.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:16502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16502)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:41 (flashdb: fdb_tsdb_control)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:16502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16502)


<a id="method-capi_f2202867f1de65bf"></a>
## `fdb_tsdb_deinit`

Деинициализация базы данных временных рядов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_tsdb_deinit ( fdb_tsdb_t db )
```

**Результат:** результат

**Форма вызова [`fdb_tsdb_deinit`](../db.lm2#L16098):**

```lm2
db\flash\flashdb\fdb_tsdb_deinit(input_db)
```

**Реализация C:** [fdb_tsdb.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1114)

Источник: [fdb_tsdb.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1107) · [flashdb.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:16091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16091)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:42 (flashdb: fdb_tsdb_deinit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:16091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16091)


<a id="method-capi_ca803d6e3eef0857"></a>
## `fdb_tsdb_init`

Инициализация базы данных временных рядов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `name` | `const: @char` | имя базы данных |
| `path` | `const: @char` | Режим FAL: имя раздела, режим файла: путь к каталогу, сохраненному в базе данных. |
| `get_time` | `fdb_get_time` | получить function текущего времени |
| `max_len` | `size_t` | максимальная длина каждого бревна |
| `user_data` | `@` | пользовательские данные |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_tsdb_init ( fdb_tsdb_t db , const char * name , const char * path , fdb_get_time get_time , size_t max_len , void * user_data )
```

**Результат:** результат

**Форма вызова [`fdb_tsdb_init`](../db.lm2#L16394):**

```lm2
db\flash\flashdb\fdb_tsdb_init(input_db input_name input_path input_get_time input_max_len input_user_data)
```

**Реализация C:** [fdb_tsdb.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1020)

Источник: [fdb_tsdb.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1008) · [flashdb.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:16378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16378)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:39 (flashdb: fdb_tsdb_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:16378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16378)


<a id="method-capi_623cac68d2242bb3"></a>
## `fdb_tsl_append`

Журнал временных рядов API как TSDB

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `blob` | `fdb_blob_t` | журнал данных больших двоичных объектов |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_tsl_append ( fdb_tsdb_t db , fdb_blob_t blob )
```

**Результат:** результат

**Форма вызова [`fdb_tsl_append`](../db.lm2#L16408):**

```lm2
db\flash\flashdb\fdb_tsl_append(input_db input_blob)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Добавьте новый журнал в TSDB.

</details>

**Реализация C:** [fdb_tsdb.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-509)

Источник: [fdb_tsdb.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-501) · [flashdb.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:16399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16399) · [flashdb.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:16399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16399)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:62 (flashdb: fdb_tsl_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:16399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16399)


<a id="method-capi_6bd71d10c64285be"></a>
## `fdb_tsl_append_with_ts`

Добавьте новый журнал в TSDB с определенной отметкой времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `blob` | `fdb_blob_t` | журнал данных больших двоичных объектов |
| `timestamp` | `fdb_time_t` | Прикладная отметка времени новой записи временного журнала в настроенной шкале fdb_time_t. † |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_tsl_append_with_ts ( fdb_tsdb_t db , fdb_blob_t blob , fdb_time_t timestamp )
```

**Результат:** результат

**Форма вызова [`fdb_tsl_append_with_ts`](../db.lm2#L16425):**

```lm2
db\flash\flashdb\fdb_tsl_append_with_ts(input_db input_blob input_timestamp)
```

**Реализация C:** [fdb_tsdb.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-533)

Источник: [fdb_tsdb.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-525) · [flashdb.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:16413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16413) · [fdb_tsdb.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:63 (flashdb: fdb_tsl_append_with_ts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:16413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16413)


<a id="method-capi_ab0d367b26e8894d"></a>
## `fdb_tsl_clean`

Очистите все данные в TSDB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |

```c
void fdb_tsl_clean ( fdb_tsdb_t db )
```

**Нативный результат:** `void`.

**Форма вызова [`fdb_tsl_clean`](../db.lm2#L16119):**

```lm2
db\flash\flashdb\fdb_tsl_clean(input_db)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: это DANGEROUS. Эта операция необратима.

</details>

**Реализация C:** [fdb_tsdb.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-926)

Источник: [fdb_tsdb.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-919) · [flashdb.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:16114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16114)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:70 (flashdb: fdb_tsl_clean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:16114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16114)


<a id="method-capi_6895792beda91572"></a>
## `fdb_tsl_iter`

iterator TSDB для каждого TSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `@` | argument callback |

```c
void fdb_tsl_iter ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )
```

**Нативный результат:** `void`.

**Форма вызова [`fdb_tsl_iter`](../db.lm2#L16473):**

```lm2
db\flash\flashdb\fdb_tsl_iter(input_db input_cb input_cb_arg)
```

**Реализация C:** [fdb_tsdb.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-556)

Источник: [fdb_tsdb.c:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-549) · [flashdb.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:16464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16464)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:64 (flashdb: fdb_tsl_iter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:16464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16464)


<a id="method-capi_7079b27bf2efbd99"></a>
## `fdb_tsl_iter_by_time`

iterator TSDB для каждого TSL по timestamp.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `from` | `fdb_time_t` | начальная timestamp. Это будет обратный iterator, если конечная timestamp меньше начальной timestamp. |
| `to` | `fdb_time_t` | конечная timestamp |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `@` | Контекст приложения для обработчика каждой посещённой записи временного журнала. † |

```c
void fdb_tsl_iter_by_time ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_cb cb , void * cb_arg )
```

**Нативный результат:** `void`.

**Форма вызова [`fdb_tsl_iter_by_time`](../db.lm2#L16443):**

```lm2
db\flash\flashdb\fdb_tsl_iter_by_time(input_db input_from input_to input_cb input_cb_arg)
```

**Реализация C:** [fdb_tsdb.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-691)

Источник: [fdb_tsdb.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-682) · [flashdb.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:16430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16430) · [fdb_tsdb.c:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-682)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:66 (flashdb: fdb_tsl_iter_by_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:16430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16430)


<a id="method-capi_6eb072a33ab15218"></a>
## `fdb_tsl_iter_reverse`

iterator TSDB для каждого TSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `@` | Контекст приложения для обработчика каждой посещённой записи временного журнала. † |

```c
void fdb_tsl_iter_reverse ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )
```

**Нативный результат:** `void`.

**Форма вызова [`fdb_tsl_iter_reverse`](../db.lm2#L16481):**

```lm2
db\flash\flashdb\fdb_tsl_iter_reverse(input_db input_cb input_cb_arg)
```

**Реализация C:** [fdb_tsdb.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-606)

Источник: [fdb_tsdb.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-599) · [flashdb.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:16464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16464) · [fdb_tsdb.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-599)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:65 (flashdb: fdb_tsl_iter_reverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:16464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16464)


<a id="method-capi_f546146fef060058"></a>
## `fdb_tsl_max_blob_count`

Получите максимальное количество больших двоичных объектов, которые может содержать TSL, предполагая, что все большие двоичные объекты имеют номер max_len (или FDB_TSDB_FIXED_BLOB_SIZE, если определено).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |

**Тип результата LMX:** `size_t`.

```c
size_t fdb_tsl_max_blob_count ( fdb_tsdb_t db )
```

**Результат:** емкость базы данных

**Форма вызова [`fdb_tsl_max_blob_count`](../db.lm2#L16110):**

```lm2
db\flash\flashdb\fdb_tsl_max_blob_count(input_db)
```

<a id="worked-capi_f546146fef060058"></a>
**Пример на LMX · `fdb_tsl_max_blob_count`**

Журнал получает одно измерение в минуту. Узнаем, хватит ли его ёмкости на сутки, если каждое измерение займёт максимально допустимое место.

```lm2
size_t: minutes := 1440, capacity := db\flash\flashdb\fdb_tsl_max_blob_count(logStore)
int: fullDay := capacity >= minutes
```

Для суток нужно 1440 записей. `capacity` показывает расчётную ёмкость всего журнала, включая уже занятые места.

**Реализация C:** [fdb_tsdb.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-814)

Источник: [fdb_tsdb.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-807) · [flashdb.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:16102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16102)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:68 (flashdb: fdb_tsl_max_blob_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:16102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16102)


<a id="method-capi_bd98824c7c76f034"></a>
## `fdb_tsl_query_count`

Запросите количество TSL по timestamp и статусу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `from` | `fdb_time_t` | начальная timestamp |
| `to` | `fdb_time_t` | конечная timestamp |
| `status` | `fdb_tsl_status_t` | статус |

**Тип результата LMX:** `size_t`.

```c
size_t fdb_tsl_query_count ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_status_t status )
```

**Нативный результат:** `size_t`.

**Форма вызова [`fdb_tsl_query_count`](../db.lm2#L16459):**

```lm2
db\flash\flashdb\fdb_tsl_query_count(input_db input_from input_to input_status)
```

**Реализация C:** [fdb_tsdb.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-790)

Источник: [fdb_tsdb.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-782) · [flashdb.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16448)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:67 (flashdb: fdb_tsl_query_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16448)


<a id="method-capi_42139e95233cfaf0"></a>
## `fdb_tsl_set_status`

Установите статус TSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `tsl` | `fdb_tsl_t` | object TSL |
| `status` | `fdb_tsl_status_t` | статус |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_tsl_set_status ( fdb_tsdb_t db , fdb_tsl_t tsl , fdb_tsl_status_t status )
```

**Результат:** результат

**Форма вызова [`fdb_tsl_set_status`](../db.lm2#L16497):**

```lm2
db\flash\flashdb\fdb_tsl_set_status(input_db input_tsl input_status)
```

**Реализация C:** [fdb_tsdb.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-838)

Источник: [fdb_tsdb.c:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-829) · [flashdb.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:16486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16486)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:69 (flashdb: fdb_tsl_set_status)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:16486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16486)


<a id="method-capi_b78d80e43a83c1f6"></a>
## `fdb_tsl_to_blob`

Преобразуйте object TSL в object blob.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tsl` | `fdb_tsl_t` | object TSL |
| `blob` | `fdb_blob_t` | BLOB-object |

**Тип результата LMX:** `fdb_blob_t`.

```c
fdb_blob_t fdb_tsl_to_blob ( fdb_tsl_t tsl , fdb_blob_t blob )
```

**Результат:** новый object BLOB-object

**Форма вызова [`fdb_tsl_to_blob`](../db.lm2#L16525):**

```lm2
db\flash\flashdb\fdb_tsl_to_blob(input_tsl input_blob)
```

**Реализация C:** [fdb_tsdb.c:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-857)

Источник: [fdb_tsdb.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-849) · [flashdb.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:16516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16516)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:71 (flashdb: fdb_tsl_to_blob)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:16516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16516)


<a id="method-capi_7623fd8e8d7d9abc"></a>
## `lmx_fdb_set_callbacks`

Устанавливается перед инициализацией; используйте собственные типизированные field, а не void

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_db_t` | Экземпляр базы FlashDB, обработчики синхронизации которого настраиваются. † |
| `lock` | `lmx_fdb_callback` | Обработчик захвата блокировки базы перед защищённой операцией FlashDB. † |
| `unlock` | `lmx_fdb_callback` | Обработчик освобождения блокировки базы после защищённой операции FlashDB. † |

```c
static inline void lmx_fdb_set_callbacks ( fdb_db_t db , lmx_fdb_callback lock , lmx_fdb_callback unlock )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_fdb_set_callbacks`](../db.lm2#L16210):**

```lm2
db\flash\flashdb\lmx_fdb_set_callbacks(input_db input_lock input_unlock)
```

**Реализация в заголовке:** [lmx_flashdb_callbacks.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=ru#line-7) · [Адаптер LMX: db.lm2:16202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16202)

Источник: [lmx_flashdb_callbacks.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=ru#line-6) · [Адаптер LMX: db.lm2:16202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16202) · [lmx_flashdb_callbacks.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=ru#line-7) · [Адаптер LMX: db.lm2:16202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16202)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb](https://github.com/armink/FlashDB)
