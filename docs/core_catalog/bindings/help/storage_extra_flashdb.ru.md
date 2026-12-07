# storage_extra:flashdb — справка по методам

Закреплённая версия исходников: `2.2.99 header version at pinned snapshot`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_4a16a46d0f1341e9"></a>
## `fdb_blob_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `blob` | `fdb_blob_t` | BLOB-object |
| `value_buf` | `const void *` | buffer значений |
| `buf_len` | `size_t` | длина buffer |

```c
fdb_blob_t fdb_blob_make ( fdb_blob_t blob , const void * value_buf , size_t buf_len )
```

капля API

Создайте object blob.

**Результат:** новый object BLOB-object

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_blob_make(blob := input_blob; value_buf := input_value_buf; buf_len := input_buf_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_utils.c:212](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L212) · [flashdb.h:44](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L44) · [flashdb.h:45](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L45)


<a id="method-capi_3d736e02188a006b"></a>
## `fdb_blob_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_db_t` | object базы данных |
| `blob` | `fdb_blob_t` | BLOB-object |

```c
size_t fdb_blob_read ( fdb_db_t db , fdb_blob_t blob )
```

Считайте object BLOB-object в базе данных.

**Результат:** длина чтения

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_blob_read(db := input_db; blob := input_blob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_utils.c:229](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L229) · [flashdb.h:46](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L46)


<a id="method-capi_53cb14645e095a52"></a>
## `fdb_calc_crc32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `crc` | `uint32_t` | накопленное значение CRC32, при первом вызове должно быть 0 |
| `buf` | `const void *` | buffer для расчета значения CRC32 для |
| `size` | `size_t` | byte в buffer |

```c
uint32_t fdb_calc_crc32 ( uint32_t crc , const void * buf , size_t size )
```

fdb_utils.c

Вычислите значение CRC32 buffer memory.

**Результат:** расчетное значение CRC32

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_calc_crc32(crc := input_crc; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_utils.c:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L68) · [flashdb.h:73](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L73) · [flashdb.h:74](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L74)


<a id="method-capi_98e496e51cb69bb3"></a>
## `fdb_kv_del`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const char *` | KV имя |

```c
fdb_err_t fdb_kv_del ( fdb_kvdb_t db , const char * key )
```

Удалите KV.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_del(db := input_db; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1329](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1329) · [flashdb.h:53](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L53)


<a id="method-capi_3fc2f12d82f1df10"></a>
## `fdb_kv_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const char *` | KV имя |

```c
char * fdb_kv_get ( fdb_kvdb_t db , const char * key )
```

Получите значение KV по имени ключа.

**Результат:** ценность

примечание: эта function не поддерживается реентерабельно
Примечание: эта function устарела

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_get(db := input_db; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:781](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L781) · [flashdb.h:50](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L50)


<a id="method-capi_1b5fc2e51410825f"></a>
## `fdb_kv_get_blob`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const char *` | KV имя |
| `blob` | `fdb_blob_t` | BLOB-object |

```c
size_t fdb_kv_get_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

Получите значение большого двоичного объекта KV по имени ключа.

**Результат:** на самом деле получить размер при успешном

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_get_blob(db := input_db; key := input_key; blob := input_blob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:752](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L752) · [flashdb.h:52](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L52)


<a id="method-capi_35b1e5bc84f6024a"></a>
## `fdb_kv_get_obj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const char *` | KV имя |
| `kv` | `fdb_kv_t` | object KV |

```c
fdb_kv_t fdb_kv_get_obj ( fdb_kvdb_t db , const char * key , fdb_kv_t kv )
```

Получите object KV по имени ключа.

**Результат:** object KV, если он не NULL

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_get_obj(db := input_db; key := input_key; kv := input_kv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:706](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L706) · [flashdb.h:54](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L54)


<a id="method-capi_2ad149b4b16779bc"></a>
## `fdb_kv_iterate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `itr` | `fdb_kv_iterator_t` | structure iterator |

```c
bool fdb_kv_iterate ( fdb_kvdb_t db , fdb_kv_iterator_t itr )
```

iterator базы данных KV.

**Результат:** false, если итерация завершена, true, если итерация не завершена.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_iterate(db := input_db; itr := input_itr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1938](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1938) · [flashdb.h:59](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L59)


<a id="method-capi_815edbea5ceb9f87"></a>
## `fdb_kv_iterator_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `itr` | `fdb_kv_iterator_t` | structure iterator, которая будет инициализирована |

```c
fdb_kv_iterator_t fdb_kv_iterator_init ( fdb_kvdb_t db , fdb_kv_iterator_t itr )
```

Инициализация базы данных KV.

**Результат:** pointer на инициализированный iterator.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_iterator_init(db := input_db; itr := input_itr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1916](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1916) · [flashdb.h:58](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L58)


<a id="method-capi_d2bff7ccd8c25c97"></a>
## `fdb_kv_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |

```c
void fdb_kv_print ( fdb_kvdb_t db )
```

Распечатайте все KV.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_print(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1548](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1548) · [flashdb.h:57](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L57)


<a id="method-capi_06c2c98d9b511577"></a>
## `fdb_kv_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const char *` | KV имя |
| `value` | `const char *` | Значение KV |

```c
fdb_err_t fdb_kv_set ( fdb_kvdb_t db , const char * key , const char * value )
```

Ключ-значение API как KV DB

Установите string KV. Если это значение NULL, удалите его.
Если не найдете его во флеше, то создайте.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_set(db := input_db; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1421](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1421) · [flashdb.h:48](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L48) · [flashdb.h:49](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L49)


<a id="method-capi_70bb472b684b63b9"></a>
## `fdb_kv_set_blob`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `key` | `const char *` | KV имя |
| `blob` | `fdb_blob_t` | BLOB-object |

```c
fdb_err_t fdb_kv_set_blob ( fdb_kvdb_t db , const char * key , fdb_blob_t blob )
```

Установите большой двоичный объект KV. Если значение BLOB-объекта равно NULL, удалите его. Если не найдете его во флеше, то создайте.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_set_blob(db := input_db; key := input_key; blob := input_blob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1391](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1391) · [flashdb.h:51](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L51)


<a id="method-capi_628fca2eb651acab"></a>
## `fdb_kv_set_default`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |

```c
fdb_err_t fdb_kv_set_default ( fdb_kvdb_t db )
```

восстановление всех KV по умолчанию.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_set_default(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1488](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1488) · [flashdb.h:56](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L56)


<a id="method-capi_c205c0f8b5997740"></a>
## `fdb_kv_to_blob`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `kv` | `fdb_kv_t` | object KV |
| `blob` | `fdb_blob_t` | BLOB-object |

```c
fdb_blob_t fdb_kv_to_blob ( fdb_kv_t kv , fdb_blob_t blob )
```

Преобразуйте object KV в object blob.

**Результат:** новый object BLOB-object

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kv_to_blob(kv := input_kv; blob := input_blob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:735](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L735) · [flashdb.h:55](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L55)


<a id="method-capi_779431ee1686438b"></a>
## `fdb_kvdb_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |

```c
fdb_err_t fdb_kvdb_check ( fdb_kvdb_t db )
```

Проверка целостности базы данных

**Результат:** результат, FDB_NO_ERR: проверьте OK

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kvdb_check(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1996](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1996) · [flashdb.h:37](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L37)


<a id="method-capi_a5f7f34f4267829a"></a>
## `fdb_kvdb_control`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `cmd` | `int` | команда управления |
| `arg` | `void *` | argument |

```c
void fdb_kvdb_control ( fdb_kvdb_t db , int cmd , void * arg )
```

Эта function получит или установит некоторые параметры базы данных.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kvdb_control(db := input_db; cmd := input_cmd; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1736](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1736) · [flashdb.h:36](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L36)


<a id="method-capi_6806010c766cf349"></a>
## `fdb_kvdb_deinit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |

```c
fdb_err_t fdb_kvdb_deinit ( fdb_kvdb_t db )
```

Инициализация базы данных KV.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kvdb_deinit(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1899](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1899) · [flashdb.h:38](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L38)


<a id="method-capi_8a77e48d180e5fbd"></a>
## `fdb_kvdb_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_kvdb_t` | object базы данных |
| `name` | `const char *` | имя базы данных |
| `path` | `const char *` | Режим FAL: имя раздела, режим файла: путь к каталогу, сохраненному в базе данных. |
| `default_kv` | `struct fdb_default_kv *` | набор KV по умолчанию @see fdb_default_kv |
| `user_data` | `void *` | пользовательские данные |

```c
fdb_err_t fdb_kvdb_init ( fdb_kvdb_t db , const char * name , const char * path , struct fdb_default_kv * default_kv , void * user_data )
```

База данных FlashDB API

Инициализация базы данных KV.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_kvdb_init(db := input_db; name := input_name; path := input_path; default_kv := input_default_kv; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_kvdb.c:1800](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1800) · [flashdb.h:33](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L33) · [flashdb.h:34](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L34)


<a id="method-capi_53d690312f4cd225"></a>
## `fdb_tsdb_control`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `cmd` | `int` | команда управления |
| `arg` | `void *` | argument |

```c
void fdb_tsdb_control ( fdb_tsdb_t db , int cmd , void * arg )
```

Эта function получит или установит некоторые параметры базы данных.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsdb_control(db := input_db; cmd := input_cmd; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:933](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L933) · [flashdb.h:41](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L41)


<a id="method-capi_f2202867f1de65bf"></a>
## `fdb_tsdb_deinit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |

```c
fdb_err_t fdb_tsdb_deinit ( fdb_tsdb_t db )
```

Деинициализация базы данных временных рядов.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsdb_deinit(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:1107](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1107) · [flashdb.h:42](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L42)


<a id="method-capi_ca803d6e3eef0857"></a>
## `fdb_tsdb_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `name` | `const char *` | имя базы данных |
| `path` | `const char *` | Режим FAL: имя раздела, режим файла: путь к каталогу, сохраненному в базе данных. |
| `get_time` | `fdb_get_time` | получить function текущего времени |
| `max_len` | `size_t` | максимальная длина каждого бревна |
| `user_data` | `void *` | пользовательские данные |

```c
fdb_err_t fdb_tsdb_init ( fdb_tsdb_t db , const char * name , const char * path , fdb_get_time get_time , size_t max_len , void * user_data )
```

Инициализация базы данных временных рядов.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsdb_init(db := input_db; name := input_name; path := input_path; get_time := input_get_time; max_len := input_max_len; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:1008](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1008) · [flashdb.h:39](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L39)


<a id="method-capi_623cac68d2242bb3"></a>
## `fdb_tsl_append`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `blob` | `fdb_blob_t` | журнал данных больших двоичных объектов |

```c
fdb_err_t fdb_tsl_append ( fdb_tsdb_t db , fdb_blob_t blob )
```

Журнал временных рядов API как TSDB

Добавьте новый журнал в TSDB.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_append(db := input_db; blob := input_blob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:501](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L501) · [flashdb.h:61](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L61) · [flashdb.h:62](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L62)


<a id="method-capi_6bd71d10c64285be"></a>
## `fdb_tsl_append_with_ts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `blob` | `fdb_blob_t` | журнал данных больших двоичных объектов |
| `timestamp` | `fdb_time_t` | Параметр исходного C-объявления. |

```c
fdb_err_t fdb_tsl_append_with_ts ( fdb_tsdb_t db , fdb_blob_t blob , fdb_time_t timestamp )
```

Добавьте новый журнал в TSDB с определенной отметкой времени.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_append_with_ts(db := input_db; blob := input_blob; timestamp := input_timestamp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:525](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L525) · [flashdb.h:63](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L63)


<a id="method-capi_ab0d367b26e8894d"></a>
## `fdb_tsl_clean`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |

```c
void fdb_tsl_clean ( fdb_tsdb_t db )
```

Очистите все данные в TSDB.

**Native result:** `void`.

примечание: это DANGEROUS. Эта операция необратима.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_clean(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:919](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L919) · [flashdb.h:70](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L70)


<a id="method-capi_6895792beda91572"></a>
## `fdb_tsl_iter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `void *` | argument callback |

```c
void fdb_tsl_iter ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )
```

iterator TSDB для каждого TSL.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_iter(db := input_db; cb := input_cb; cb_arg := input_cb_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:549](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L549) · [flashdb.h:64](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L64)


<a id="method-capi_7079b27bf2efbd99"></a>
## `fdb_tsl_iter_by_time`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `from` | `fdb_time_t` | начальная timestamp. Это будет обратный iterator, если конечная timestamp меньше начальной timestamp. |
| `to` | `fdb_time_t` | конечная timestamp |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `void *` | Параметр исходного C-объявления. |

```c
void fdb_tsl_iter_by_time ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_cb cb , void * cb_arg )
```

iterator TSDB для каждого TSL по timestamp.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_iter_by_time(db := input_db; from := input_from; to := input_to; cb := input_cb; cb_arg := input_cb_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:682](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L682) · [flashdb.h:66](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L66)


<a id="method-capi_6eb072a33ab15218"></a>
## `fdb_tsl_iter_reverse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `cb` | `fdb_tsl_cb` | callback |
| `cb_arg` | `void *` | Параметр исходного C-объявления. |

```c
void fdb_tsl_iter_reverse ( fdb_tsdb_t db , fdb_tsl_cb cb , void * cb_arg )
```

iterator TSDB для каждого TSL.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_iter_reverse(db := input_db; cb := input_cb; cb_arg := input_cb_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:599](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L599) · [flashdb.h:65](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L65)


<a id="method-capi_f546146fef060058"></a>
## `fdb_tsl_max_blob_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |

```c
size_t fdb_tsl_max_blob_count ( fdb_tsdb_t db )
```

Получите максимальное количество больших двоичных объектов, которые может содержать TSL, предполагая, что все большие двоичные объекты имеют номер max_len (или FDB_TSDB_FIXED_BLOB_SIZE, если определено).

**Результат:** емкость базы данных

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_max_blob_count(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:807](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L807) · [flashdb.h:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L68)


<a id="method-capi_bd98824c7c76f034"></a>
## `fdb_tsl_query_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `from` | `fdb_time_t` | начальная timestamp |
| `to` | `fdb_time_t` | конечная timestamp |
| `status` | `fdb_tsl_status_t` | статус |

```c
size_t fdb_tsl_query_count ( fdb_tsdb_t db , fdb_time_t from , fdb_time_t to , fdb_tsl_status_t status )
```

Запросите количество TSL по timestamp и статусу.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_query_count(db := input_db; from := input_from; to := input_to; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:782](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L782) · [flashdb.h:67](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L67)


<a id="method-capi_42139e95233cfaf0"></a>
## `fdb_tsl_set_status`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_tsdb_t` | object базы данных |
| `tsl` | `fdb_tsl_t` | object TSL |
| `status` | `fdb_tsl_status_t` | статус |

```c
fdb_err_t fdb_tsl_set_status ( fdb_tsdb_t db , fdb_tsl_t tsl , fdb_tsl_status_t status )
```

Установите статус TSL.

**Результат:** результат

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_set_status(db := input_db; tsl := input_tsl; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:829](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L829) · [flashdb.h:69](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L69)


<a id="method-capi_b78d80e43a83c1f6"></a>
## `fdb_tsl_to_blob`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tsl` | `fdb_tsl_t` | object TSL |
| `blob` | `fdb_blob_t` | BLOB-object |

```c
fdb_blob_t fdb_tsl_to_blob ( fdb_tsl_t tsl , fdb_blob_t blob )
```

Преобразуйте object TSL в object blob.

**Результат:** новый object BLOB-object

**Форма вызова:**

```lm2
db\flash\flashdb\fdb_tsl_to_blob(tsl := input_tsl; blob := input_blob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fdb_tsdb.c:849](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L849) · [flashdb.h:71](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L71)


<a id="method-capi_7623fd8e8d7d9abc"></a>
## `lmx_fdb_set_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `fdb_db_t` | Параметр исходного C-объявления. |
| `lock` | `lmx_fdb_callback` | Параметр исходного C-объявления. |
| `unlock` | `lmx_fdb_callback` | Параметр исходного C-объявления. |

```c
static inline void lmx_fdb_set_callbacks ( fdb_db_t db , lmx_fdb_callback lock , lmx_fdb_callback unlock )
```

Устанавливается перед инициализацией; используйте собственные типизированные field, а не void

**Native result:** `void`.

**Форма вызова:**

```lm2
db\flash\flashdb\lmx_fdb_set_callbacks(db := input_db; lock := input_lock; unlock := input_unlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_flashdb_callbacks.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L6) · [lmx_flashdb_callbacks.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L7)
