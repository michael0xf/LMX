# storage_extra:flashdb — справка по методам

Закреплённая версия исходников: `2.2.99 header version at pinned snapshot`. Лицензия: Apache-2.0.

<a id="example"></a>
## Пример на LMX · `fdb_calc_crc32`

Проверим контрольную сумму записи FlashDB из девяти байтов ASCII `123456789`. Для новой записи начнём с нуля.

```lm2
RecordChecksum:
    const_void_ptr: bytes
    return: uint32_t
    run:
        uint32_t: initial 0
        size_t: count 9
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
| `value_buf` | `const_void_ptr` | buffer значений |
| `buf_len` | `size_t` | длина buffer |

**Тип результата LMX:** `fdb_blob_t`.

```c
fdb_blob_t fdb_blob_make ( fdb_blob_t blob , const void * value_buf , size_t buf_len )
```

**Результат:** новый object BLOB-object

**Форма вызова [`fdb_blob_make`](../db.lm2#L16139):**

```lm2
db\flash\flashdb\fdb_blob_make(input_blob input_value_buf input_buf_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создайте object blob.

</details>

**Реализация C:** [fdb_utils.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-221)

Источник: [fdb_utils.c:212](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L212) · [flashdb.h:44](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L44) · [flashdb.h:45](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L45)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_blob_make](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L45)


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

**Форма вызова [`fdb_blob_read`](../db.lm2#L16153):**

```lm2
db\flash\flashdb\fdb_blob_read(input_db input_blob)
```

**Реализация C:** [fdb_utils.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-237)

Источник: [fdb_utils.c:229](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L229) · [flashdb.h:46](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L46)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_blob_read](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L46)


<a id="method-capi_53cb14645e095a52"></a>
## `fdb_calc_crc32`

fdb_utils.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `crc` | `uint32_t` | накопленное значение CRC32, при первом вызове должно быть 0 |
| `buf` | `const_void_ptr` | buffer для расчета значения CRC32 для |
| `size` | `size_t` | byte в buffer |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t fdb_calc_crc32 ( uint32_t crc , const void * buf , size_t size )
```

**Результат:** расчетное значение CRC32

**Форма вызова [`fdb_calc_crc32`](../db.lm2#L16502):**

```lm2
db\flash\flashdb\fdb_calc_crc32(input_crc input_buf input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычислите значение CRC32 buffer memory.

</details>

**Реализация C:** [fdb_utils.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-77)

Источник: [fdb_utils.c:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L68) · [flashdb.h:73](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L73) · [flashdb.h:74](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_calc_crc32](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L74)


<a id="method-capi_98e496e51cb69bb3"></a>
## `fdb_kv_del`

Удалите KV.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const_char_ptr` | KV имя |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_del ( fdb_kvdb_t db , const char * key )
```

**Результат:** результат

**Форма вызова [`fdb_kv_del`](../db.lm2#L16195):**

```lm2
db\flash\flashdb\fdb_kv_del(input_db input_key)
```

**Реализация C:** [fdb_kvdb.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1337)

Источник: [fdb_kvdb.c:1329](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1329) · [flashdb.h:53](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_del](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L53)


<a id="method-capi_3fc2f12d82f1df10"></a>
## `fdb_kv_get`

Получите значение KV по имени ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const_char_ptr` | KV имя |

**Тип результата LMX:** `@char`.

```c
char * fdb_kv_get ( fdb_kvdb_t db , const char * key )
```

**Результат:** ценность

**Форма вызова [`fdb_kv_get`](../db.lm2#L16208):**

```lm2
db\flash\flashdb\fdb_kv_get(input_db input_key)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: эта function не поддерживается реентерабельно

Примечание: эта function устарела

</details>

**Реализация C:** [fdb_kvdb.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-792)

Источник: [fdb_kvdb.c:781](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L781) · [flashdb.h:50](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L50)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_get](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L50)


<a id="method-capi_1b5fc2e51410825f"></a>
## `fdb_kv_get_blob`

Получите значение большого двоичного объекта KV по имени ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const_char_ptr` | KV имя |
| `blob` | `fdb_blob_t` | BLOB-object |

**Тип результата LMX:** `size_t`.

```c
size_t fdb_kv_get_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

**Результат:** на самом деле получить размер при успешном

**Форма вызова [`fdb_kv_get_blob`](../db.lm2#L16275):**

```lm2
db\flash\flashdb\fdb_kv_get_blob(input_db input_key input_blob)
```

**Реализация C:** [fdb_kvdb.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-761)

Источник: [fdb_kvdb.c:752](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L752) · [flashdb.h:52](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_get_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L52)


<a id="method-capi_35b1e5bc84f6024a"></a>
## `fdb_kv_get_obj`

Получите object KV по имени ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const_char_ptr` | KV имя |
| `kv` | `fdb_kv_t` | object KV |

**Тип результата LMX:** `fdb_kv_t`.

```c
fdb_kv_t fdb_kv_get_obj ( fdb_kvdb_t db , const char * key , fdb_kv_t kv )
```

**Результат:** object KV, если он не NULL

**Форма вызова [`fdb_kv_get_obj`](../db.lm2#L16291):**

```lm2
db\flash\flashdb\fdb_kv_get_obj(input_db input_key input_kv)
```

**Реализация C:** [fdb_kvdb.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-715)

Источник: [fdb_kvdb.c:706](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L706) · [flashdb.h:54](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L54)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_get_obj](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L54)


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

**Форма вызова [`fdb_kv_iterate`](../db.lm2#L16318):**

```lm2
db\flash\flashdb\fdb_kv_iterate(input_db input_itr)
```

<a id="worked-capi_2ad149b4b16779bc"></a>
**Пример на LMX · `fdb_kv_iterate`**

Обойдём записи базы с помощью заранее инициализированного итератора. На каждом шаге будем считать одну найденную запись.

```lm2
size_t: count 0
while: db\flash\flashdb\fdb_kv_iterate(store iterator)
    count += 1
```

Когда записи кончатся, функция вернёт ложь и цикл завершится. Для пустой базы счётчик останется нулевым.

**Реализация C:** [fdb_kvdb.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1946)

Источник: [fdb_kvdb.c:1938](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1938) · [flashdb.h:59](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_iterate](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L59)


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

**Форма вызова [`fdb_kv_iterator_init`](../db.lm2#L16305):**

```lm2
db\flash\flashdb\fdb_kv_iterator_init(input_db input_itr)
```

**Реализация C:** [fdb_kvdb.c:1924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1924)

Источник: [fdb_kvdb.c:1916](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1916) · [flashdb.h:58](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L58)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_iterator_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L58)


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

**Форма вызова [`fdb_kv_print`](../db.lm2#L16030):**

```lm2
db\flash\flashdb\fdb_kv_print(input_db)
```

**Реализация C:** [fdb_kvdb.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1553)

Источник: [fdb_kvdb.c:1548](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1548) · [flashdb.h:57](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L57)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_print](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L57)


<a id="method-capi_06c2c98d9b511577"></a>
## `fdb_kv_set`

Ключ-значение API как KV DB

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const_char_ptr` | KV имя |
| `value` | `const_char_ptr` | Значение KV |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_set ( fdb_kvdb_t db , const char * key , const char * value )
```

**Результат:** результат

**Форма вызова [`fdb_kv_set`](../db.lm2#L16224):**

```lm2
db\flash\flashdb\fdb_kv_set(input_db input_key input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите string KV. Если это значение NULL, удалите его.
Если не найдете его во флеше, то создайте.

</details>

**Реализация C:** [fdb_kvdb.c:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1431)

Источник: [fdb_kvdb.c:1421](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1421) · [flashdb.h:48](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L48) · [flashdb.h:49](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L49)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_set](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L49)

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
        uint32_t: sectorSize 4096
        uint32_t: maximumSize 16384
        native_bool: fileMode true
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
        const_char_ptr: value db\flash\fdb_kv_get(@database, "mode")
        Standard\assert(value != 0 && Standard\strcmp(value, "auto") = 0)
        Standard\assert(db\flash\fdb_kvdb_check(@database) = FlashdbNative\FDB_NO_ERR() && db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
        [32]char: path
        int: i 0
        while: i < 4
            Standard\assert(FlashdbNative\storageFileName(@path[0], 32, i) > 0)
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
| `key` | `const_char_ptr` | KV имя |
| `blob` | `fdb_blob_t` | BLOB-object |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kv_set_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

**Результат:** результат

**Форма вызова [`fdb_kv_set_blob`](../db.lm2#L16260):**

```lm2
db\flash\flashdb\fdb_kv_set_blob(input_db input_key input_blob)
```

**Реализация C:** [fdb_kvdb.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1401)

Источник: [fdb_kvdb.c:1391](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1391) · [flashdb.h:51](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_set_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L51)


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

**Форма вызова [`fdb_kv_set_default`](../db.lm2#L16007):**

```lm2
db\flash\flashdb\fdb_kv_set_default(input_db)
```

<a id="worked-capi_628fca2eb651acab"></a>
**Пример на LMX · `fdb_kv_set_default`**

После проверки настроек восстановим исходные значения в тестовой базе. Эта операция заменяет сохранённые записи.

```lm2
db\flash\flashdb\fdb_err_t: status db\flash\flashdb\fdb_kv_set_default(testStore)
int: restored status = 0
```

Код 0 означает, что восстановление удалось. Только тогда следующий тест может рассчитывать на исходные настройки.

**Реализация C:** [fdb_kvdb.c:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1494)

Источник: [fdb_kvdb.c:1488](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1488) · [flashdb.h:56](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_set_default](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L56)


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

**Форма вызова [`fdb_kv_to_blob`](../db.lm2#L16181):**

```lm2
db\flash\flashdb\fdb_kv_to_blob(input_kv input_blob)
```

**Реализация C:** [fdb_kvdb.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-743)

Источник: [fdb_kvdb.c:735](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L735) · [flashdb.h:55](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L55)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_to_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L55)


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

**Форма вызова [`fdb_kvdb_check`](../db.lm2#L16014):**

```lm2
db\flash\flashdb\fdb_kvdb_check(input_db)
```

**Реализация C:** [fdb_kvdb.c:2003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-2003)

Источник: [fdb_kvdb.c:1996](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1996) · [flashdb.h:37](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L37)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kvdb_check](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L37)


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

**Форма вызова [`fdb_kvdb_control`](../db.lm2#L16332):**

```lm2
db\flash\flashdb\fdb_kvdb_control(input_db input_cmd input_arg)
```

**Реализация C:** [fdb_kvdb.c:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1743)

Источник: [fdb_kvdb.c:1736](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1736) · [flashdb.h:36](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L36)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kvdb_control](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L36)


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

**Форма вызова [`fdb_kvdb_deinit`](../db.lm2#L16021):**

```lm2
db\flash\flashdb\fdb_kvdb_deinit(input_db)
```

**Реализация C:** [fdb_kvdb.c:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1906)

Источник: [fdb_kvdb.c:1899](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1899) · [flashdb.h:38](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L38)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kvdb_deinit](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L38)


<a id="method-capi_8a77e48d180e5fbd"></a>
## `fdb_kvdb_init`

База данных FlashDB API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `name` | `const_char_ptr` | имя базы данных |
| `path` | `const_char_ptr` | Режим FAL: имя раздела, режим файла: путь к каталогу, сохраненному в базе данных. |
| `default_kv` | `@struct_fdb_default_kv` | набор KV по умолчанию @see fdb_default_kv |
| `user_data` | `@` | пользовательские данные |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_kvdb_init ( fdb_kvdb_t db , const char * name , const char * path , struct fdb_default_kv * default_kv , void * user_data )
```

**Результат:** результат

**Форма вызова [`fdb_kvdb_init`](../db.lm2#L16244):**

```lm2
db\flash\flashdb\fdb_kvdb_init(input_db input_name input_path input_default_kv input_user_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Инициализация базы данных KV.

</details>

**Реализация C:** [fdb_kvdb.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1811)

Источник: [fdb_kvdb.c:1800](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1800) · [flashdb.h:33](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L33) · [flashdb.h:34](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L34)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kvdb_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L34)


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

**Форма вызова [`fdb_tsdb_control`](../db.lm2#L16472):**

```lm2
db\flash\flashdb\fdb_tsdb_control(input_db input_cmd input_arg)
```

**Реализация C:** [fdb_tsdb.c:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-940)

Источник: [fdb_tsdb.c:933](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L933) · [flashdb.h:41](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L41)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsdb_control](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L41)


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

**Форма вызова [`fdb_tsdb_deinit`](../db.lm2#L16062):**

```lm2
db\flash\flashdb\fdb_tsdb_deinit(input_db)
```

**Реализация C:** [fdb_tsdb.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1114)

Источник: [fdb_tsdb.c:1107](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1107) · [flashdb.h:42](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L42)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsdb_deinit](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L42)


<a id="method-capi_ca803d6e3eef0857"></a>
## `fdb_tsdb_init`

Инициализация базы данных временных рядов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `name` | `const_char_ptr` | имя базы данных |
| `path` | `const_char_ptr` | Режим FAL: имя раздела, режим файла: путь к каталогу, сохраненному в базе данных. |
| `get_time` | `fdb_get_time` | получить function текущего времени |
| `max_len` | `size_t` | максимальная длина каждого бревна |
| `user_data` | `@` | пользовательские данные |

**Тип результата LMX:** `fdb_err_t`.

```c
fdb_err_t fdb_tsdb_init ( fdb_tsdb_t db , const char * name , const char * path , fdb_get_time get_time , size_t max_len , void * user_data )
```

**Результат:** результат

**Форма вызова [`fdb_tsdb_init`](../db.lm2#L16354):**

```lm2
db\flash\flashdb\fdb_tsdb_init(input_db input_name input_path input_get_time input_max_len input_user_data)
```

**Реализация C:** [fdb_tsdb.c:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1020)

Источник: [fdb_tsdb.c:1008](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1008) · [flashdb.h:39](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L39)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsdb_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L39)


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

**Форма вызова [`fdb_tsl_append`](../db.lm2#L16368):**

```lm2
db\flash\flashdb\fdb_tsl_append(input_db input_blob)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Добавьте новый журнал в TSDB.

</details>

**Реализация C:** [fdb_tsdb.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-509)

Источник: [fdb_tsdb.c:501](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L501) · [flashdb.h:61](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L61) · [flashdb.h:62](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_append](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L62)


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

**Форма вызова [`fdb_tsl_append_with_ts`](../db.lm2#L16384):**

```lm2
db\flash\flashdb\fdb_tsl_append_with_ts(input_db input_blob input_timestamp)
```

**Реализация C:** [fdb_tsdb.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-533)

Источник: [fdb_tsdb.c:525](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L525) · [flashdb.h:63](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L63) · [fdb_tsdb.c:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/flashdb/src/fdb_tsdb.c#L525)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_append_with_ts](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L63)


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

**Форма вызова [`fdb_tsl_clean`](../db.lm2#L16083):**

```lm2
db\flash\flashdb\fdb_tsl_clean(input_db)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: это DANGEROUS. Эта операция необратима.

</details>

**Реализация C:** [fdb_tsdb.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-926)

Источник: [fdb_tsdb.c:919](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L919) · [flashdb.h:70](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L70)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_clean](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L70)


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

**Форма вызова [`fdb_tsl_iter`](../db.lm2#L16434):**

```lm2
db\flash\flashdb\fdb_tsl_iter(input_db input_cb input_cb_arg)
```

**Реализация C:** [fdb_tsdb.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-556)

Источник: [fdb_tsdb.c:549](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L549) · [flashdb.h:64](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L64)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_iter](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L64)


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

**Форма вызова [`fdb_tsl_iter_by_time`](../db.lm2#L16403):**

```lm2
db\flash\flashdb\fdb_tsl_iter_by_time(input_db input_from input_to input_cb input_cb_arg)
```

**Реализация C:** [fdb_tsdb.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-691)

Источник: [fdb_tsdb.c:682](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L682) · [flashdb.h:66](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L66) · [fdb_tsdb.c:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/flashdb/src/fdb_tsdb.c#L682)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_iter_by_time](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L66)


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

**Форма вызова [`fdb_tsl_iter_reverse`](../db.lm2#L16442):**

```lm2
db\flash\flashdb\fdb_tsl_iter_reverse(input_db input_cb input_cb_arg)
```

**Реализация C:** [fdb_tsdb.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-606)

Источник: [fdb_tsdb.c:599](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L599) · [flashdb.h:65](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L65) · [fdb_tsdb.c:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/flashdb/src/fdb_tsdb.c#L599)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_iter_reverse](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L65)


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

**Форма вызова [`fdb_tsl_max_blob_count`](../db.lm2#L16074):**

```lm2
db\flash\flashdb\fdb_tsl_max_blob_count(input_db)
```

<a id="worked-capi_f546146fef060058"></a>
**Пример на LMX · `fdb_tsl_max_blob_count`**

Журнал получает одно измерение в минуту. Узнаем, хватит ли его ёмкости на сутки, если каждое измерение займёт максимально допустимое место.

```lm2
size_t: minutes 1440
size_t: capacity db\flash\flashdb\fdb_tsl_max_blob_count(logStore)
int: fullDay capacity >= minutes
```

Для суток нужно 1440 записей. `capacity` показывает расчётную ёмкость всего журнала, включая уже занятые места.

**Реализация C:** [fdb_tsdb.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-814)

Источник: [fdb_tsdb.c:807](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L807) · [flashdb.h:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L68)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_max_blob_count](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L68)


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

**Форма вызова [`fdb_tsl_query_count`](../db.lm2#L16420):**

```lm2
db\flash\flashdb\fdb_tsl_query_count(input_db input_from input_to input_status)
```

**Реализация C:** [fdb_tsdb.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-790)

Источник: [fdb_tsdb.c:782](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L782) · [flashdb.h:67](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L67)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_query_count](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L67)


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

**Форма вызова [`fdb_tsl_set_status`](../db.lm2#L16458):**

```lm2
db\flash\flashdb\fdb_tsl_set_status(input_db input_tsl input_status)
```

**Реализация C:** [fdb_tsdb.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-838)

Источник: [fdb_tsdb.c:829](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L829) · [flashdb.h:69](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L69)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_set_status](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L69)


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

**Форма вызова [`fdb_tsl_to_blob`](../db.lm2#L16486):**

```lm2
db\flash\flashdb\fdb_tsl_to_blob(input_tsl input_blob)
```

**Реализация C:** [fdb_tsdb.c:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-857)

Источник: [fdb_tsdb.c:849](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L849) · [flashdb.h:71](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_to_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L71)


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

**Форма вызова [`lmx_fdb_set_callbacks`](../db.lm2#L16167):**

```lm2
db\flash\flashdb\lmx_fdb_set_callbacks(input_db input_lock input_unlock)
```

**Реализация в заголовке:** [lmx_flashdb_callbacks.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=ru#line-7)

Источник: [lmx_flashdb_callbacks.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L6) · [lmx_flashdb_callbacks.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L7)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb](https://github.com/armink/FlashDB)
