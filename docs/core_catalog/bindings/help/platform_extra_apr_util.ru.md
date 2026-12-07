# platform_extra:apr_util — справка по методам

Закреплённая версия исходников: `1.6.6`. Лицензия: Apache-2.0; включённые уведомления разрешительных лицензий сохранены.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_a9549b41b334e9a4"></a>
## `apr_base64_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `plain_dst` | `char *` | string назначения для обычного текста |
| `coded_src` | `const char *` | Закодированная string |

```c
APU_DECLARE ( int ) apr_base64_decode ( char * plain_dst , const char * coded_src )
```

Декодировать string в обычный текст

**Результат:** длина простой текстовой string

**Форма вызова:**

```lm2
document\binary\apr_util\base64_decode(plain_dst := input_plain_dst; coded_src := input_coded_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_base64.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L91) · [apr_base64.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L97)


<a id="method-capi_998d539a33ca6761"></a>
## `apr_base64_decode_binary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `plain_dst` | `unsigned char *` | string назначения для обычного текста |
| `coded_src` | `const char *` | Закодированная string |

```c
APU_DECLARE ( int ) apr_base64_decode_binary ( unsigned char * plain_dst , const char * coded_src )
```

Декодируйте string EBCDIC в обычный текст.

**Результат:** длина простой текстовой string

**Форма вызова:**

```lm2
document\binary\apr_util\base64_decode_binary(plain_dst := input_plain_dst; coded_src := input_coded_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_base64.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L99) · [apr_base64.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L105)


<a id="method-capi_00006c3595fd9839"></a>
## `apr_base64_decode_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `coded_src` | `const char *` | Закодированная string |

```c
APU_DECLARE ( int ) apr_base64_decode_len ( const char * coded_src )
```

Определите максимальную длину buffer, необходимую для декодирования простой текстовой string с учетом закодированной string.

**Результат:** максимальная требуемая длина buffer для простой текстовой string

**Форма вызова:**

```lm2
document\binary\apr_util\base64_decode_len(coded_src := input_coded_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_base64.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L83) · [apr_base64.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L89)


<a id="method-capi_becddb92e2c387dc"></a>
## `apr_base64_encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `coded_dst` | `char *` | string назначения для закодированной string. |
| `plain_src` | `const char *` | Исходная string в виде обычного текста |
| `len_plain_src` | `int` | Длина простой текстовой string |

```c
APU_DECLARE ( int ) apr_base64_encode ( char * coded_dst , const char * plain_src , int len_plain_src )
```

Закодируйте текстовую string, используя кодировку base64.

**Результат:** длина закодированной string

**Форма вызова:**

```lm2
document\binary\apr_util\base64_encode(coded_dst := input_coded_dst; plain_src := input_plain_src; len_plain_src := input_len_plain_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_base64.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L62) · [apr_base64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L69)


<a id="method-capi_fbd6edc84e2fb2f8"></a>
## `apr_base64_encode_binary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `coded_dst` | `char *` | string назначения для закодированной string. |
| `plain_src` | `const unsigned char *` | Исходная string в виде обычного текста |
| `len_plain_src` | `int` | Длина простой текстовой string |

```c
APU_DECLARE ( int ) apr_base64_encode_binary ( char * coded_dst , const unsigned char * plain_src , int len_plain_src )
```

Закодируйте string EBCDIC, используя кодировку base64.

**Результат:** длина закодированной string

**Форма вызова:**

```lm2
document\binary\apr_util\base64_encode_binary(coded_dst := input_coded_dst; plain_src := input_plain_src; len_plain_src := input_len_plain_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_base64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L72) · [apr_base64.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L79)


<a id="method-capi_4995926417c4fdcd"></a>
## `apr_base64_encode_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `int` | длина незакодированной string. |

```c
APU_DECLARE ( int ) apr_base64_encode_len ( int len )
```

Учитывая длину незакодированной string, получите длину закодированной string.

**Результат:** длина string после ее кодирования, включая завершающий \0

**Форма вызова:**

```lm2
document\binary\apr_util\base64_encode_len(len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_base64.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L53) · [apr_base64.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L60)


<a id="method-capi_5046a88d088390b0"></a>
## `apr_bcrypt_encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pw` | `const char *` | Параметр исходного C-объявления. |
| `count` | `unsigned int` | Стоимость кодирования, возможные значения от 4 до 31. |
| `salt` | `const unsigned char *` | pointer на двоичные данные, которые будут использоваться в качестве соли для кодирования. |
| `salt_len` | `apr_size_t` | Размер данных соли (должен быть >= 16) |
| `out` | `char *` | string для хранения закодированного пароля. |
| `out_len` | `apr_size_t` | Размер buffer результатов (должен быть >= 61) |

```c
APU_DECLARE ( apr_status_t ) apr_bcrypt_encode ( const char * pw , unsigned int count , const unsigned char * salt , apr_size_t salt_len , char * out , apr_size_t out_len )
```

Зашифруйте пароль с помощью алгоритма bcrypt

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\bcrypt_encode(pw := input_pw; count := input_count; salt := input_salt; salt_len := input_salt_len; out := input_out; out_len := input_out_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md5.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L142) · [apr_md5.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L151)


<a id="method-capi_189a4962e07b8dbe"></a>
## `apr_brigade_cleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Бригада ведер для уборки |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_cleanup ( void * data )
```

опустошить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады. Это похоже на apr_brigade_destroy(), за исключением того, что он не отменяет регистрацию function очистки пула бригады. Обычно вам следует использовать apr_brigade_destroy(). Эта function может быть полезна в ситуациях, когда у вас есть одна бригада, которую вы хотите использовать повторно много раз, уничтожая все сегменты в бригаде и добавляя в нее новые сегменты позже.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\brigade_cleanup(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L670) · [apr_buckets.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L681)


<a id="method-capi_0617cc82c392d856"></a>
## `apr_brigade_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Бассейн для связи с бригадой.  Данные не выделяются из пула, но регистрируется очистка. |
| `list` | `apr_bucket_alloc_t *` | allocator сегментов, который нужно использовать |

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_create ( apr_pool_t * p , apr_bucket_alloc_t * list )
```

Создайте новую бригаду ведер. Ковшовая бригада изначально пуста.

**Результат:** Бригада пустых ведер

**Форма вызова:**

```lm2
seq\apr_util\brigade_create(p := input_p; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L653) · [apr_buckets.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L660)


<a id="method-capi_447e3fcca0986361"></a>
## `apr_brigade_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада ведер для уничтожения |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_destroy ( apr_bucket_brigade * b )
```

уничтожить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\brigade_destroy(b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L663) · [apr_buckets.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L668)


<a id="method-capi_2e491dc485252c07"></a>
## `apr_brigade_flatten`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bb` | `apr_bucket_brigade *` | Бригада ведер для создания char* из |
| `c` | `char *` | char* для записи. |
| `len` | `apr_size_t *` | Максимальная длина array char. В ответ это фактическая длина array char. |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_flatten ( apr_bucket_brigade * bb , char * c , apr_size_t * len )
```

Возьмите бригаду ведра и сохраните данные в плоском char*.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\brigade_flatten(bb := input_bb; c := input_c; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L744) · [apr_buckets.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L751)


<a id="method-capi_1bc42ae65b22cf34"></a>
## `apr_brigade_insert_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bb` | `apr_bucket_brigade *` | бригада для включения в |
| `f` | `apr_file_t *` | файл для вставки |
| `start` | `apr_off_t` | offset начала сегмента |
| `len` | `apr_off_t` | длина сегмента файла для вставки |
| `p` | `apr_pool_t *` | пул, из которого выделяются файловые сегменты |

```c
APU_DECLARE ( apr_bucket * ) apr_brigade_insert_file ( apr_bucket_brigade * bb , apr_file_t * f , apr_off_t start , apr_off_t len , apr_pool_t * p )
```

Служебная function для вставки файла (или сегмента файла) в конец бригады. Файл разбивается на несколько сегментов, если он превышает максимальный размер, который может быть представлен одним блоком.

**Результат:** последнее ведро вставлено

**Форма вызова:**

```lm2
seq\apr_util\brigade_insert_file(bb := input_bb; f := input_f; start := input_start; len := input_len; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L914) · [apr_buckets.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L926)


<a id="method-capi_94d289b68256a79d"></a>
## `apr_brigade_length`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bb` | `apr_bucket_brigade *` | Бригада для расчета длины |
| `read_all` | `int` | Чтение сегментов неизвестной длины для принудительного определения размера |
| `length` | `apr_off_t *` | Возвращает длину бригады (до конца или до ошибки чтения сегмента) или -1, если в бригаде есть сегменты неопределенной длины, а read_all — 0. |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_length ( apr_bucket_brigade * bb , int read_all , apr_off_t * length )
```

Возвращает общую длину бригады.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\brigade_length(bb := input_bb; read_all := input_read_all; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L732) · [apr_buckets.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L740)


<a id="method-capi_eef131b778bbf9bd"></a>
## `apr_brigade_partition`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада по разделу |
| `point` | `apr_off_t` | offset, по которому можно разделить бригаду |
| `after_point` | `apr_bucket * *` | Возвращает pointer на первый сегмент после раздела |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_partition ( apr_bucket_brigade * b , apr_off_t point , apr_bucket * * after_point )
```

Разделить бригаду сегментов по заданному offset (в byte от начала бригады). Это полезно, когда фильтр хочет использовать известные диапазоны byte из бригады; диапазоны могут даже перекрываться. если возвращается APR_INCOMPLETE, `after_point` будет установлен в качестве часового бригады.

**Результат:** APR_SUCCESS при успехе, APR_INCOMPLETE, если содержимое бригады было короче `point`, или error code.

**Форма вызова:**

```lm2
seq\apr_util\brigade_partition(b := input_b; point := input_point; after_point := input_after_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L716) · [apr_buckets.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L728)


<a id="method-capi_4017f4a198db6b8e"></a>
## `apr_brigade_pflatten`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bb` | `apr_bucket_brigade *` | Бригада ведер для создания array char из |
| `c` | `char * *` | По возвращении выделенный array char |
| `len` | `apr_size_t *` | Возвращается длина array char. |
| `pool` | `apr_pool_t *` | Пул, из которого будет выделена string. |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_pflatten ( apr_bucket_brigade * bb , char * * c , apr_size_t * len , apr_pool_t * pool )
```

Создает выделенную пулом string, представляющую бригаду с плоским сегментом.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\brigade_pflatten(bb := input_bb; c := input_c; len := input_len; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L755) · [apr_buckets.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L762)


<a id="method-capi_14bed5b213762021"></a>
## `apr_brigade_printf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада, куда написать |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `void *` | structure для передачи в function сброса |
| `fmt` | `const char *` | format string для записи |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_brigade_printf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , ... ) __attribute__ ( ( format ( printf , 4 , 5 ) ) )
```

Вычислите printf и поместите полученную string в конец бригады сегментов. ... argument для заполнения format

**Результат:** APR_SUCCESS или error code

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_buckets.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L883) · [apr_buckets.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L893)


<a id="method-capi_16d79b2ed9bfbb43"></a>
## `apr_brigade_putc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `void *` | structure для передачи в function сброса |
| `c` | `const char` | Персонаж, которого нужно добавить |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_putc ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char c )
```

Эта function записывает символ в бригаду ведер.

**Результат:** APR_SUCCESS или error code

**Форма вызова:**

```lm2
seq\apr_util\brigade_putc(b := input_b; flush := input_flush; ctx := input_ctx; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L859) · [apr_buckets.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L867)


<a id="method-capi_29fbe6564f9a7346"></a>
## `apr_brigade_puts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bb` | `apr_bucket_brigade *` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `void *` | structure для передачи в function сброса |
| `str` | `const char *` | string, которую нужно добавить |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_puts ( apr_bucket_brigade * bb , apr_brigade_flush flush , void * ctx , const char * str )
```

Эта function записывает string в бригаду ведер.

**Результат:** APR_SUCCESS или error code

**Форма вызова:**

```lm2
seq\apr_util\brigade_puts(bb := input_bb; flush := input_flush; ctx := input_ctx; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L847) · [apr_buckets.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L855)


<a id="method-capi_930c0b1f076e2e2e"></a>
## `apr_brigade_putstrs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `void *` | structure для передачи в function сброса |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_brigade_putstrs ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , ... )
```

Эта function записывает неопределенное количество string в бригаду ведер. ... string, которые нужно добавить

**Результат:** APR_SUCCESS или error code

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_buckets.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L871) · [apr_buckets.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L879)


<a id="method-capi_34b96fa0f5966f6f"></a>
## `apr_brigade_split`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада раскололась |
| `e` | `apr_bucket *` | Первое ведро, которое нужно переместить |

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_split ( apr_bucket_brigade * b , apr_bucket * e )
```

Создайте новую бригаду ведер и переместите ведра из хвостовой части существующей бригады в новую бригаду. Ведра от е до последнего ведра (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду.

**Результат:** Новая бригада

предупреждение: обратите внимание, что эта function всегда выделяет новую бригаду, поэтому следует тщательно учитывать потребление memory.

**Форма вызова:**

```lm2
seq\apr_util\brigade_split(b := input_b; e := input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L702) · [apr_buckets.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L713)


<a id="method-capi_295c5b2a8dee77da"></a>
## `apr_brigade_split_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада раскололась |
| `e` | `apr_bucket *` | Первое ведро, которое нужно переместить |
| `a` | `apr_bucket_brigade *` | Бригада, которую следует использовать для получения результата, или NULL, если должна быть создана новая бригада. Бригада `a` будет очищена, если она не пуста. |

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_split_ex ( apr_bucket_brigade * b , apr_bucket * e , apr_bucket_brigade * a )
```

Переместите ведра из хвостовой части существующей бригады `b` в бригаду `a.`. Если `a` равен NULL, создается новая бригада. Ведра из `e` в последний ведро (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду `a.`.

**Результат:** Бригада поставлена в `a` или новая, если `a` был NULL.

предупреждение: обратите внимание, что эта function выделяет новую бригаду, если `a` равен NULL, поэтому следует тщательно учитывать потребление memory.

**Форма вызова:**

```lm2
seq\apr_util\brigade_split_ex(b := input_b; e := input_e; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L683) · [apr_buckets.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L698)


<a id="method-capi_af1b891db5d65d5e"></a>
## `apr_brigade_split_line`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bbOut` | `apr_bucket_brigade *` | Бригада ведер, к которой будет добавлена строка LF. |
| `bbIn` | `apr_bucket_brigade *` | Входная бригада для поиска LF-линии. |
| `block` | `apr_read_type_e` | Режим блокировки, который будет использоваться для разделения линии. |
| `maxbytes` | `apr_off_t` | Максимальное количество byte для чтения.  Если такое количество byte отображается без LF, бригада будет содержать неполную строку. |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_split_line ( apr_bucket_brigade * bbOut , apr_bucket_brigade * bbIn , apr_read_type_e block , apr_off_t maxbytes )
```

Разделите бригаду, чтобы она представляла одну линию LF.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\brigade_split_line(bbOut := input_bbOut; bbIn := input_bbIn; block := input_block; maxbytes := input_maxbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L767) · [apr_buckets.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L775)


<a id="method-capi_3a9458a92a269002"></a>
## `apr_brigade_to_iovec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада ведер для создания iovec из |
| `vec` | `struct iovec *` | Iovec для создания |
| `nvec` | `int *` | Количество элементов в файле iovec. В ответ это количество фактически заполненных элементов iovec. |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_to_iovec ( apr_bucket_brigade * b , struct iovec * vec , int * nvec )
```

Создайте iovec элементов в bucket_brigade... и верните количество использованных элементов. Это полезно для эффективной записи в файл или в сеть.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\brigade_to_iovec(b := input_b; vec := input_vec; nvec := input_nvec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L780) · [apr_buckets.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L789)


<a id="method-capi_5e6e791eab13941b"></a>
## `apr_brigade_vprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада, куда написать |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `void *` | structure для передачи в function сброса |
| `fmt` | `const char *` | format string для записи |
| `va` | `va_list` | argument для заполнения format |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_vprintf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , va_list va )
```

Вычислите printf и поместите полученную string в конец бригады сегментов.

**Результат:** APR_SUCCESS или error code

**Форма вызова:**

```lm2
seq\apr_util\brigade_vprintf(b := input_b; flush := input_flush; ctx := input_ctx; fmt := input_fmt; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L899) · [apr_buckets.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L909)


<a id="method-capi_c258f019b916cec6"></a>
## `apr_brigade_vputstrs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `void *` | structure для передачи в function сброса |
| `va` | `va_list` | Список string для добавления |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_vputstrs ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , va_list va )
```

Эта function записывает список string в бригаду ведер.

**Результат:** APR_SUCCESS или error code.

**Форма вызова:**

```lm2
seq\apr_util\brigade_vputstrs(b := input_b; flush := input_flush; ctx := input_ctx; va := input_va)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L792) · [apr_buckets.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L800)


<a id="method-capi_5e51269f3b37d21a"></a>
## `apr_brigade_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `void *` | structure для передачи в function сброса |
| `str` | `const char *` | string, которую нужно добавить |
| `nbyte` | `apr_size_t` | Количество byte для записи |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_write ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * str , apr_size_t nbyte )
```

Эта function записывает string в бригаду ведер.

function apr_brigade_write пытается эффективно обрабатывать сегменты heap. Независимо от объема данных, хранящихся в сегменте heap, сегменты heap имеют фиксированный размер, что способствует их повторному использованию.

Если предпринята попытка записать string в бригаду, которая уже заканчивается heap, эта function попытается упаковать string в оставшееся пространство в предыдущей heap, прежде чем выделить новую heap.

Эта function всегда возвращает APR_SUCCESS, если только не передана function сброса, и в этом случае будет возвращено return value function сброса, если оно используется.

**Результат:** APR_SUCCESS или error code

**Форма вызова:**

```lm2
seq\apr_util\brigade_write(b := input_b; flush := input_flush; ctx := input_ctx; str := input_str; nbyte := input_nbyte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L805) · [apr_buckets.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L828)


<a id="method-capi_4eb1f1773734938e"></a>
## `apr_brigade_writev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket_brigade *` | Бригада ведер, которую нужно добавить |
| `flush` | `apr_brigade_flush` | function сброса, которую следует использовать, если бригада заполнена. |
| `ctx` | `void *` | structure для передачи в function сброса |
| `vec` | `const struct iovec *` | Добавляемые string (адрес плюс длина для каждой) |
| `nvec` | `apr_size_t` | Количество записей в iovec |

```c
APU_DECLARE ( apr_status_t ) apr_brigade_writev ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const struct iovec * vec , apr_size_t nvec )
```

Эта function записывает несколько string в бригаду ведер.

**Результат:** APR_SUCCESS или error code

**Форма вызова:**

```lm2
seq\apr_util\brigade_writev(b := input_b; flush := input_flush; ctx := input_ctx; vec := input_vec; nvec := input_nvec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L832) · [apr_buckets.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L841)


<a id="method-capi_eaa38629d5d1b489"></a>
## `apr_bucket_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `apr_size_t` | Сумма для выделения. |
| `list` | `apr_bucket_alloc_t *` | allocator, из которого выделяется memory. |

```c
APU_DECLARE_NONSTD ( void * ) apr_bucket_alloc ( apr_size_t size , apr_bucket_alloc_t * list )
```

Выделите memory для использования сегментами.

**Native result:** `void *`.

**Форма вызова:**

```lm2
seq\apr_util\bucket_alloc(size := input_size; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L978) · [apr_buckets.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L983)


<a id="method-capi_87c12bf88b69b8a5"></a>
## `apr_bucket_alloc_aligned_floor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `apr_bucket_alloc_t *` | allocator, из которого будет выделена memory. |
| `size` | `apr_size_t` | Запрошенный размер. |

```c
APU_DECLARE_NONSTD ( apr_size_t ) apr_bucket_alloc_aligned_floor ( apr_bucket_alloc_t * list , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Получите выровненный размер, соответствующий запрошенному размеру, но за вычетом накладных расходов allocator, чтобы выделение оставалось в той же границе.

**Результат:** Соответствующий размер с выравниванием/настилом.

**Форма вызова:**

```lm2
seq\apr_util\bucket_alloc_aligned_floor(list := input_list; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L966) · [apr_buckets.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L974)


<a id="method-capi_495c547084212257"></a>
## `apr_bucket_alloc_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Базовый apr_allocator_t этого пула используется для выделения memory для allocator сегментов.  Когда пул уничтожается, процедура очистки allocator сегментов освобождает всю выделенную из него memory. |

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create ( apr_pool_t * p )
```

Создайте allocator сегментов. Причина, по которой allocator получает свою memory из пула apr_allocator_t, а не из самого пула, заключается в том, что allocator сегментов освобождает большие блоки memory обратно allocator, когда он закончит с ними, тем самым предотвращая рост объема memory, который произошел бы, если бы мы выделили memory из пула.

**Native result:** `apr_bucket_alloc_t *`.

предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

**Форма вызова:**

```lm2
seq\apr_util\bucket_alloc_create(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L935) · [apr_buckets.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L948)


<a id="method-capi_7fcd663738e803ff"></a>
## `apr_bucket_alloc_create_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator` | `apr_allocator_t *` | Этот apr_allocator_t используется для выделения как allocator сегментов, так и всей memory, выделяемой allocator сегментов.  Вызывающая сторона несет ответственность за уничтожение allocator сегментов и apr_allocator_t — никаких автоматических очисток не произойдет. |

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create_ex ( apr_allocator_t * allocator )
```

Создайте allocator сегментов.

**Native result:** `apr_bucket_alloc_t *`.

предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

**Форма вызова:**

```lm2
seq\apr_util\bucket_alloc_create_ex(allocator := input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L950) · [apr_buckets.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L958)


<a id="method-capi_cbe29002b4e8233a"></a>
## `apr_bucket_alloc_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `apr_bucket_alloc_t *` | allocator, который будет уничтожен |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_alloc_destroy ( apr_bucket_alloc_t * list )
```

Уничтожить allocator сегментов.

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\apr_util\bucket_alloc_destroy(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L960) · [apr_buckets.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L964)


<a id="method-capi_465f71e3af48ea5c"></a>
## `apr_bucket_copy_notimpl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `e` | `apr_bucket *` | Ведро для копирования |
| `c` | `apr_bucket * *` | Возвращает pointer на новый сегмент |

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_copy_notimpl ( apr_bucket * e , apr_bucket * * c )
```

function-заполнитель, которая означает, что function копирования не была реализована для этого сегмента.

**Результат:** APR_ENOTIMPL

**Форма вызова:**

```lm2
seq\apr_util\bucket_copy_notimpl(e := input_e; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1152) · [apr_buckets.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1159)


<a id="method-capi_c8accfc0286e9c2e"></a>
## `apr_bucket_destroy_noop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Данные ведра для уничтожения |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_destroy_noop ( void * data )
```

function-заполнитель, которая означает, что для уничтожения этого контейнера не нужно делать ничего особенного. Это касается только сегментов, которые либо не имеют данных (корзины метаданных), либо сегментов, pointer данных которых указывает на что-то, что не является structure, зависящей от type сегмента, как в случае с простыми сегментами, где данные указывают на string, и сегментами канала, где данные указывают непосредственно на apr_file_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\apr_util\bucket_destroy_noop(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1162) · [apr_buckets.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1171)


<a id="method-capi_b809c9baf30197b2"></a>
## `apr_bucket_eos_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_create ( apr_bucket_alloc_t * list )
```

Создайте сегмент «Конец stream». Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_eos_create(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1337) · [apr_buckets.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1343)


<a id="method-capi_e6f00a40ef700cb3"></a>
## `apr_bucket_eos_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро EOS. |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_make ( apr_bucket * b )
```

Сделайте так, чтобы ведро перешло в ведро EOS. Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_eos_make(b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1345) · [apr_buckets.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1352)


<a id="method-capi_0ef445fe02ca12a5"></a>
## `apr_bucket_file_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `apr_file_t *` | Файл, который нужно поместить в корзину |
| `offset` | `apr_off_t` | offset, с которого начинаются интересующие данные в файле. |
| `len` | `apr_size_t` | Объем данных в интересующем нас файле |
| `p` | `apr_pool_t *` | Пул, в котором должны создаваться любые необходимые structure при чтении из этой файловой корзины. |
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_file_create ( apr_file_t * fd , apr_off_t offset , apr_size_t len , apr_pool_t * p , apr_bucket_alloc_t * list )
```

Создайте корзину, ссылаясь на файл. Если файл усечен так, что сегмент файла, на который ссылается корзина, больше не существует, попытка чтения из корзины завершится неудачей с APR_EOF. apr_brigade_insert_file() , как правило, следует использовать для вставки файлов в бригады, поскольку эта function может правильно обрабатывать большие проблемы с файлами.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_file_create(fd := input_fd; offset := input_offset; len := input_len; p := input_p; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1537) · [apr_buckets.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1553)


<a id="method-capi_958f6e27605bd115"></a>
## `apr_bucket_file_enable_mmap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Ведро |
| `enabled` | `int` | Следует ли включать отображение memory |

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_enable_mmap ( apr_bucket * b , int enabled )
```

Включить или отключить отображение memory для корзины FILE (по умолчанию включено)

**Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

**Форма вызова:**

```lm2
seq\apr_util\bucket_file_enable_mmap(b := input_b; enabled := input_enabled)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1573) · [apr_buckets.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1579)


<a id="method-capi_8857cc632d12dd5e"></a>
## `apr_bucket_file_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро FILE. |
| `fd` | `apr_file_t *` | Файл, который нужно поместить в корзину |
| `offset` | `apr_off_t` | offset, с которого начинаются интересующие данные в файле. |
| `len` | `apr_size_t` | Объем данных в интересующем нас файле |
| `p` | `apr_pool_t *` | Пул, в котором должны создаваться любые необходимые structure при чтении из этой файловой корзины. |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_file_make ( apr_bucket * b , apr_file_t * fd , apr_off_t offset , apr_size_t len , apr_pool_t * p )
```

Сделать ведро, переданное в ведре, ссылкой на файл

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_file_make(b := input_b; fd := input_fd; offset := input_offset; len := input_len; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1559) · [apr_buckets.h:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1569)


<a id="method-capi_58719e0168f97e21"></a>
## `apr_bucket_file_set_buf_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Ведро |
| `size` | `apr_size_t` | Размер выделенных buffer |

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_set_buf_size ( apr_bucket * b , apr_size_t size )
```

Установите размер buffer чтения, выделенного корзиной FILE (по умолчанию — `APR_BUCKET_BUFF_SIZE`). Отображение memory отключено.) Актуально/используется только тогда, когда отображение memory отключено (@см. apr_bucket_file_enable_mmap)

**Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

**Форма вызова:**

```lm2
seq\apr_util\bucket_file_set_buf_size(b := input_b; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1582) · [apr_buckets.h:1592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1592)


<a id="method-capi_16b38b973d744f16"></a>
## `apr_bucket_flush_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_create ( apr_bucket_alloc_t * list )
```

Создайте сливное ведро. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_flush_create(list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1354) · [apr_buckets.h:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1361)


<a id="method-capi_c852c4c74faf88dd"></a>
## `apr_bucket_flush_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро FLUSH. |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_make ( apr_bucket * b )
```

Сделайте так, чтобы ведро перешло в ведро FLUSH. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_flush_make(b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1363) · [apr_buckets.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1370)


<a id="method-capi_bd5c5da21d4da640"></a>
## `apr_bucket_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `block` | `void *` | Блок memory, который необходимо освободить. |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_free ( void * block )
```

Свободная memory, ранее выделенная с помощью apr_bucket_alloc().

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\apr_util\bucket_free(block := input_block)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L985) · [apr_buckets.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L989)


<a id="method-capi_bb4b1b2cbd3241ef"></a>
## `apr_bucket_heap_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const char *` | buffer для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер buffer для вставки. |
| `free_func` | `void ( * ) ( void * data )` | function, используемая для освобождения данных; NULL указывает, что сегмент должен сделать копию данных. |
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_create ( const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) , apr_bucket_alloc_t * list )
```

Создайте сегмент, ссылаясь на memory в heap. Если вызывающая сторона запрашивает копирование данных, эта function всегда выделяет 4 КБ memory, чтобы в корзину можно было добавить больше данных, не требуя другого выделения. Поэтому не все данные могут быть помещены в корзину. Если копирование не запрошено, сегмент берет на себя ответственность за free()ing memory.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_heap_create(buf := input_buf; nbyte := input_nbyte; free_func := input_free_func; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1416) · [apr_buckets.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1430)


<a id="method-capi_28aed4ba2b764747"></a>
## `apr_bucket_heap_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро HEAP. |
| `buf` | `const char *` | buffer для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер buffer для вставки. |
| `free_func` | `void ( * ) ( void * data )` | function, используемая для освобождения данных; NULL указывает, что сегмент должен сделать копию данных. |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_make ( apr_bucket * b , const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) )
```

Сделать корзину, переданную в корзину, ссылкой на данные heap

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_heap_make(b := input_b; buf := input_buf; nbyte := input_nbyte; free_func := input_free_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1434) · [apr_buckets.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1443)


<a id="method-capi_d4bf645cd002b30f"></a>
## `apr_bucket_immortal_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const char *` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

Создайте сегмент, относящийся к долгоживущим данным.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_immortal_create(buf := input_buf; nbyte := input_nbyte; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1372) · [apr_buckets.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1379)


<a id="method-capi_4559eed0add1a882"></a>
## `apr_bucket_immortal_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро IMMORTAL. |
| `buf` | `const char *` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

Сделайте так, чтобы сегмент, передаваемый в контейнере, ссылался на долгоживущие данные.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_immortal_make(b := input_b; buf := input_buf; nbyte := input_nbyte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1383) · [apr_buckets.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1390)


<a id="method-capi_fa53ccef35c61dcb"></a>
## `apr_bucket_mmap_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mm` | `apr_mmap_t *` | mmap для вставки в корзину |
| `start` | `apr_off_t` | offset первого byte в mmap, к которому относится этот сегмент. |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_mmap_create ( apr_mmap_t * mm , apr_off_t start , apr_size_t length , apr_bucket_alloc_t * list )
```

Создайте сегмент, ссылающийся на memory, обработанную mmap().

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_mmap_create(mm := input_mm; start := input_start; length := input_length; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1474) · [apr_buckets.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1483)


<a id="method-capi_85dce27e290cab57"></a>
## `apr_bucket_mmap_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро MMAP. |
| `mm` | `apr_mmap_t *` | mmap для вставки в корзину |
| `start` | `apr_off_t` | offset первого byte в mmap, к которому относится этот сегмент. |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_mmap_make ( apr_bucket * b , apr_mmap_t * mm , apr_off_t start , apr_size_t length )
```

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на файл MMAP.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_mmap_make(b := input_b; mm := input_mm; start := input_start; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1488) · [apr_buckets.h:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1497)


<a id="method-capi_c6d57eff7fad9ada"></a>
## `apr_bucket_pipe_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `thispipe` | `apr_file_t *` | Труба, которую нужно положить в ведро |
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_create ( apr_file_t * thispipe , apr_bucket_alloc_t * list )
```

Создайте ведро, ссылаясь на трубу.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_pipe_create(thispipe := input_thispipe; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1519) · [apr_buckets.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1525)


<a id="method-capi_8f805a9c42a84db8"></a>
## `apr_bucket_pipe_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро PIPE. |
| `thispipe` | `apr_file_t *` | Труба, которую нужно положить в ведро |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_make ( apr_bucket * b , apr_file_t * thispipe )
```

Сделать ведро, переданное в ведре, ссылкой на трубу

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_pipe_make(b := input_b; thispipe := input_thispipe)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1528) · [apr_buckets.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1534)


<a id="method-capi_5238a5162854a807"></a>
## `apr_bucket_pool_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const char *` | buffer для вставки в корзину |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |
| `pool` | `apr_pool_t *` | Пул, из которого была выделена memory |
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_create ( const char * buf , apr_size_t length , apr_pool_t * pool , apr_bucket_alloc_t * list )
```

Создайте сегмент, ссылающийся на memory, выделенную из пула.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_pool_create(buf := input_buf; length := input_length; pool := input_pool; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1447) · [apr_buckets.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1456)


<a id="method-capi_5d399f3896f3f0c7"></a>
## `apr_bucket_pool_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Ведро, которое можно превратить в ведро для бассейна |
| `buf` | `const char *` | buffer для вставки в корзину |
| `length` | `apr_size_t` | Количество byte, на которые ссылается этот сегмент. |
| `pool` | `apr_pool_t *` | Пул, из которого была выделена memory |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_make ( apr_bucket * b , const char * buf , apr_size_t length , apr_pool_t * pool )
```

Сделайте так, чтобы сегмент, переданный в сегменте, ссылался на данные пула

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_pool_make(b := input_b; buf := input_buf; length := input_length; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1461) · [apr_buckets.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1469)


<a id="method-capi_b3ee05dd7b792069"></a>
## `apr_bucket_setaside_noop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `apr_bucket *` | Ведро, которое нужно отложить |
| `pool` | `apr_pool_t *` | Пул, определяющий желаемое lifetime данных сегмента. |

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_noop ( apr_bucket * data , apr_pool_t * pool )
```

Эта function просто возвращает APR_SUCCESS, чтобы указать, что сегмент не требует, чтобы что-либо происходило для его function setaside(). Это подходит для сегментов с данными "immortal" — данные будут жить как минимум столько же, сколько и сегмент.

**Результат:** APR_SUCCESS

**Форма вызова:**

```lm2
seq\apr_util\bucket_setaside_noop(data := input_data; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1120) · [apr_buckets.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1129)


<a id="method-capi_ce9b04c2a1a50a02"></a>
## `apr_bucket_setaside_notimpl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `apr_bucket *` | Ведро, которое нужно отложить |
| `pool` | `apr_pool_t *` | Пул, определяющий желаемое lifetime данных сегмента. |

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_notimpl ( apr_bucket * data , apr_pool_t * pool )
```

function-заполнитель, которая означает, что function setaside не была реализована для этого сегмента.

**Результат:** APR_ENOTIMPL

**Форма вызова:**

```lm2
seq\apr_util\bucket_setaside_notimpl(data := input_data; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1132) · [apr_buckets.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1139)


<a id="method-capi_5faa19b502e2fb9e"></a>
## `apr_bucket_shared_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `apr_bucket *` | Ведро для копирования |
| `b` | `apr_bucket * *` | Возвращает pointer на новый сегмент |

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_copy ( apr_bucket * a , apr_bucket * * b )
```

Скопируйте сегмент с пересчетом, увеличивая reference count. Большинство type сегментов с reference count смогут использовать эту function в качестве function копирования без какой-либо дополнительной обработки, специфичной для type.

**Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова:**

```lm2
seq\apr_util\bucket_shared_copy(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1312) · [apr_buckets.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1321)


<a id="method-capi_a5966b2f9444a8d4"></a>
## `apr_bucket_shared_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | pointer личных данных из корзины, которую нужно уничтожить. |

```c
APU_DECLARE ( int ) apr_bucket_shared_destroy ( void * data )
```

Уменьшите счетчик ссылок данных в сегменте. Эту function следует вызывать только function уничтожения сегментов конкретного type.

**Результат:** TRUE или FALSE; TRUE , если reference count теперь равен нулю, что указывает на то, что сам общий ресурс может быть уничтожен вызывающим объектом.

**Форма вызова:**

```lm2
seq\apr_util\bucket_shared_destroy(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1288) · [apr_buckets.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1296)


<a id="method-capi_c55598af80105969"></a>
## `apr_bucket_shared_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Бакет для инициализации |
| `data` | `void *` | pointer на частную structure данных со reference count в начале. |
| `start` | `apr_off_t` | Начало данных в сегменте относительно pointer частной базы. |
| `length` | `apr_size_t` | Длина данных в сегменте |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_shared_make ( apr_bucket * b , void * data , apr_off_t start , apr_size_t length )
```

Инициализируйте сегмент, содержащий данные с подсчетом ссылок, которые могут быть разделены. Вызывающая сторона должна выделить сегмент, если необходимо, и инициализировать его field, зависящие от type, а также выделить и инициализировать свою собственную частную structure данных. Эту function следует вызывать только function создания сегментов конкретного type.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_shared_make(b := input_b; data := input_data; start := input_start; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1270) · [apr_buckets.h:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1284)


<a id="method-capi_e939898eca2903cd"></a>
## `apr_bucket_shared_split`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | offset первого byte в новом сегменте |

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_split ( apr_bucket * b , apr_size_t point )
```

Разделите сегмент на две части в заданной точке и настройте счетчик ссылок на базовые данные. Большинство type сегментов подсчета ссылок смогут использовать эту function в качестве function разделения без какой-либо дополнительной обработки, специфичной для type.

**Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова:**

```lm2
seq\apr_util\bucket_shared_split(b := input_b; point := input_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1298) · [apr_buckets.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1309)


<a id="method-capi_fa64cb98902e85f4"></a>
## `apr_bucket_simple_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `apr_bucket *` | Ведро для копирования |
| `b` | `apr_bucket * *` | Возвращает pointer на новый сегмент |

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_copy ( apr_bucket * a , apr_bucket * * b )
```

Скопируйте простое ведро. Большинство сегментов без подсчета ссылок, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function копирования без какой-либо дополнительной обработки, зависящей от type.

**Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова:**

```lm2
seq\apr_util\bucket_simple_copy(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1254) · [apr_buckets.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1264)


<a id="method-capi_1f341daac9b324bb"></a>
## `apr_bucket_simple_split`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | offset первого byte в новом сегменте |

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_split ( apr_bucket * b , apr_size_t point )
```

Разделите простое ведро на две части в заданной точке. Большинство сегментов без reference count, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function разделения без какой-либо дополнительной обработки, зависящей от type.

**Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

**Форма вызова:**

```lm2
seq\apr_util\bucket_simple_split(b := input_b; point := input_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1240) · [apr_buckets.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1251)


<a id="method-capi_d1cf72281c1fbb59"></a>
## `apr_bucket_socket_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `thissock` | `apr_socket_t *` | Розетка для установки в ведро |
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_create ( apr_socket_t * thissock , apr_bucket_alloc_t * list )
```

Создайте корзину, ссылаясь на socket.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_socket_create(thissock := input_thissock; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1502) · [apr_buckets.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1508)


<a id="method-capi_d462d986c1b01e75"></a>
## `apr_bucket_socket_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро SOCKET. |
| `thissock` | `apr_socket_t *` | Розетка для установки в ведро |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_make ( apr_bucket * b , apr_socket_t * thissock )
```

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на socket

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_socket_make(b := input_b; thissock := input_thissock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1510) · [apr_buckets.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1516)


<a id="method-capi_817c715a5d5d94b8"></a>
## `apr_bucket_split_notimpl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `apr_bucket *` | Ведро, которое нужно разделить |
| `point` | `apr_size_t` | Место для разделения ведра |

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_split_notimpl ( apr_bucket * data , apr_size_t point )
```

function-заполнитель, которая означает, что function разделения не была реализована для этого сегмента.

**Результат:** APR_ENOTIMPL

**Форма вызова:**

```lm2
seq\apr_util\bucket_split_notimpl(data := input_data; point := input_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1142) · [apr_buckets.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1149)


<a id="method-capi_335ccf2dc8107726"></a>
## `apr_bucket_transient_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const char *` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |
| `list` | `apr_bucket_alloc_t *` | Список свободных мест, из которого следует выделить этот сегмент |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

Создайте сегмент, ссылаясь на данные в stack.

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_transient_create(buf := input_buf; nbyte := input_nbyte; list := input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1394) · [apr_buckets.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1401)


<a id="method-capi_69ec586bff4816db"></a>
## `apr_bucket_transient_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `apr_bucket *` | Из ковша сделать ведро TRANSIENT. |
| `buf` | `const char *` | Данные для вставки в корзину |
| `nbyte` | `apr_size_t` | Размер данных для вставки. |

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

Сделайте так, чтобы ведро, переданное в ведро, ссылалось на данные stack

**Результат:** Новый сегмент или NULL, если выделение не удалось.

**Форма вызова:**

```lm2
seq\apr_util\bucket_transient_make(b := input_b; buf := input_buf; nbyte := input_nbyte)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_buckets.h:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1405) · [apr_buckets.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1412)


<a id="method-capi_dc907dbef6cca061"></a>
## `apr_crypto_block_cleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `apr_crypto_block_t *` | Используемый context блока. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_cleanup ( apr_crypto_block_t * ctx )
```

Очистите context шифрования/дешифрования.

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

Примечание. После очистки context можно использовать повторно, если это необходимо.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_block_cleanup(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L475) · [apr_crypto.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L481)


<a id="method-capi_569a026a2aa8cecc"></a>
## `apr_crypto_block_decrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char * *` | Адрес buffer, в который будут записываться данные, см. примечание. |
| `outlen` | `apr_size_t *` | Здесь будет записана длина вывода. |
| `in` | `const unsigned char *` | Адрес buffer для чтения. |
| `inlen` | `apr_size_t` | Длина buffer для чтения. |
| `ctx` | `apr_crypto_block_t *` | Используемый context блока. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

Расшифруйте данные, предоставленные входом, и запишите их на выход.

**Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_decrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_block_decrypt(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L432) · [apr_crypto.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L450)


<a id="method-capi_468ea2c610d6aff7"></a>
## `apr_crypto_block_decrypt_finish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Адрес buffer, в который будут записываться данные. Этот buffer должен уже существовать, и обычно это тот же buffer, который используется apr_evp_crypt(). См. примечание. |
| `outlen` | `apr_size_t *` | Здесь будет записана длина вывода. |
| `ctx` | `apr_crypto_block_t *` | Используемый context блока. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_finish ( unsigned char * out , apr_size_t * outlen , apr_crypto_block_t * ctx )
```

Расшифруйте окончательный блок данных, запишите его.

**Результат:** APR_ECRYPT, если произошла ошибка.
APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
APR_ENOTIMPL, если не реализовано.

Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_decrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_decrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_decrypt_init().

**Форма вызова:**

```lm2
crypto\apr_util\crypto_block_decrypt_finish(out := input_out; outlen := input_outlen; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L454) · [apr_crypto.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L472)


<a id="method-capi_35829cc15b231c92"></a>
## `apr_crypto_block_decrypt_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `apr_crypto_block_t * *` | Возвращен context блока, см. примечание. |
| `blockSize` | `apr_size_t *` | Размер блока шифра. |
| `iv` | `const unsigned char *` | Необязательный вектор инициализации. |
| `key` | `const apr_crypto_key_t *` | Ключевая structure для использования. |
| `p` | `apr_pool_t *` | Бассейн для использования. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_init ( apr_crypto_block_t * * ctx , apr_size_t * blockSize , const unsigned char * iv , const apr_crypto_key_t * key , apr_pool_t * p )
```

Инициализируйте context для расшифровки произвольных данных с использованием заданного ключа.

**Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
*ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_block_decrypt_init(ctx := input_ctx; blockSize := input_blockSize; iv := input_iv; key := input_key; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L415) · [apr_crypto.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L428)


<a id="method-capi_241950f06d7beae7"></a>
## `apr_crypto_block_encrypt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char * *` | Адрес buffer, в который будут записываться данные, см. примечание. |
| `outlen` | `apr_size_t *` | Здесь будет записана длина вывода. |
| `in` | `const unsigned char *` | Адрес buffer для чтения. |
| `inlen` | `apr_size_t` | Длина buffer для чтения. |
| `ctx` | `apr_crypto_block_t *` | Используемый context блока. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

Зашифруйте данные, предоставленные на входе, и запишите их на выход.

**Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_encrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_block_encrypt(out := input_out; outlen := input_outlen; in := input_in; inlen := input_inlen; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L372) · [apr_crypto.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L390)


<a id="method-capi_57b358449166ca40"></a>
## `apr_crypto_block_encrypt_finish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char *` | Адрес buffer, в который будут записываться данные. Этот buffer должен уже существовать, и обычно это тот же buffer, который используется apr_evp_crypt(). См. примечание. |
| `outlen` | `apr_size_t *` | Здесь будет записана длина вывода. |
| `ctx` | `apr_crypto_block_t *` | Используемый context блока. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_finish ( unsigned char * out , apr_size_t * outlen , apr_crypto_block_t * ctx )
```

Зашифровать окончательный блок данных и записать его.

**Результат:** APR_ECRYPT, если произошла ошибка.
APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
APR_ENOTIMPL, если не реализовано.

Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_encrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_encrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_encrypt_init().

**Форма вызова:**

```lm2
crypto\apr_util\crypto_block_encrypt_finish(out := input_out; outlen := input_outlen; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L394) · [apr_crypto.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L412)


<a id="method-capi_3786d98a675ecaa6"></a>
## `apr_crypto_block_encrypt_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `apr_crypto_block_t * *` | Возвращен context блока, см. примечание. |
| `iv` | `const unsigned char * *` | Необязательный вектор инициализации. Если указан buffer NULL, IV будет создан случайным образом в пространстве, выделенном из пула. Если указанный buffer не NULL, будет использоваться IV в buffer. |
| `key` | `const apr_crypto_key_t *` | Ключевая structure для использования. |
| `blockSize` | `apr_size_t *` | Размер блока шифра. |
| `p` | `apr_pool_t *` | Бассейн для использования. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_init ( apr_crypto_block_t * * ctx , const unsigned char * * iv , const apr_crypto_key_t * key , apr_size_t * blockSize , apr_pool_t * p )
```

Инициализируйте context для шифрования произвольных данных с использованием заданного ключа.

**Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
*ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_block_encrypt_init(ctx := input_ctx; iv := input_iv; key := input_key; blockSize := input_blockSize; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L352) · [apr_crypto.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L368)


<a id="method-capi_d6bb21ee3e862880"></a>
## `apr_crypto_cleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `apr_crypto_t *` | context, который нужно использовать. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_cleanup ( apr_crypto_t * f )
```

Очистите context шифрования/дешифрования.

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

Примечание. После очистки context можно использовать повторно, если это необходимо.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_cleanup(f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L483) · [apr_crypto.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L489)


<a id="method-capi_db9a131f5676ec67"></a>
## `apr_crypto_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | - пул для регистрации очистки |
| `buffer` | `void *` | - buffer для обнуления |
| `size` | `apr_size_t` | - размер buffer для обнуления |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_clear ( apr_pool_t * pool , void * buffer , apr_size_t size )
```

Обнуление buffer, предоставляемого при очистке пула.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_clear(pool := input_pool; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L180) · [apr_crypto.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L187)


<a id="method-capi_a58740df68124be2"></a>
## `apr_crypto_driver_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_crypto_driver_t *` | - Используемый драйвер. |

```c
APU_DECLARE ( const char * ) apr_crypto_driver_name ( const apr_crypto_driver_t * driver )
```

Вернуть имя водителя.

**Результат:** Имя водителя.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_driver_name(driver := input_driver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L234) · [apr_crypto.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L240)


<a id="method-capi_d550a1a2d4518eb2"></a>
## `apr_crypto_equals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf1` | `const void *` | - первый buffer для сравнения |
| `buf2` | `const void *` | - второй buffer для сравнения |
| `size` | `apr_size_t` | - размер buffer для сравнения |

```c
APU_DECLARE ( int ) apr_crypto_equals ( const void * buf1 , const void * buf2 , apr_size_t size )
```

Тайминг атакует безопасное сравнение buffer, где время выполнения зависит не от сравниваемых byte, а исключительно от количества byte.

**Результат:** 1, если buffer равны, 0 в противном случае.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_equals(buf1 := input_buf1; buf2 := input_buf2; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L199) · [apr_crypto.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L208)


<a id="method-capi_bc1bd54834744ca8"></a>
## `apr_crypto_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `const apu_err_t * *` | - structure результата |
| `f` | `const apr_crypto_t *` | - pointer context |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_error ( const apu_err_t * * result , const apr_crypto_t * f )
```

Получите результат последней операции над context. Если результат NULL, операция прошла успешно.

**Результат:** APR_SUCCESS для успеха

**Форма вызова:**

```lm2
crypto\apr_util\crypto_error(result := input_result; f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L243) · [apr_crypto.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L250)


<a id="method-capi_1287284031c59b07"></a>
## `apr_crypto_get_block_key_modes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `modes` | `apr_hash_t * *` | - хеш-таблица ключевых режимов, привязанных к константам. |
| `f` | `const apr_crypto_t *` | - context шифрования |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_modes ( apr_hash_t * * modes , const apr_crypto_t * f )
```

Получите hash table ключевых режимов, связанную с именем режима и pointer на apr_crypto_block_key_mode_t, который, в свою очередь, начинается с integer.

**Результат:** APR_SUCCESS для успеха

**Форма вызова:**

```lm2
crypto\apr_util\crypto_get_block_key_modes(modes := input_modes; f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L285) · [apr_crypto.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L294)


<a id="method-capi_34fe1c2bd4bccf18"></a>
## `apr_crypto_get_block_key_types`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `types` | `apr_hash_t * *` | - хэш-таблица type ключей, привязанных к константам. |
| `f` | `const apr_crypto_t *` | - context шифрования |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_types ( apr_hash_t * * types , const apr_crypto_t * f )
```

Получите hash table type ключей, основанную на имени type и pointer на apr_crypto_block_key_type_t, который, в свою очередь, начинается с integer.

**Результат:** APR_SUCCESS для успеха

**Форма вызова:**

```lm2
crypto\apr_util\crypto_get_block_key_types(types := input_types; f := input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L273) · [apr_crypto.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L282)


<a id="method-capi_4f6df5af38a9d3e8"></a>
## `apr_crypto_get_driver`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_crypto_driver_t * *` | - pointer на структуру драйвера. |
| `name` | `const char *` | - имя водителя |
| `params` | `const char *` | - array parameter инициализации |
| `result` | `const apu_err_t * *` | - результат и сообщение об ошибке при сбое |
| `pool` | `apr_pool_t *` | - (процессный) пул для регистрации очистки |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_driver ( const apr_crypto_driver_t * * driver , const char * name , const char * params , const apu_err_t * * result , apr_pool_t * pool )
```

Получить структуру драйвера для имени

NSS: параметры могут иметь ключи "dir", "key3", "cert7"  и "secmod", за каждым из которых следует знак равенства и значение. Такие пары ключ/значение могут быть разделены пробелом или табуляцией. Если значение содержит пробел, заключите всю пару значений ключа в кавычки: "dir=My Directory".
OpenSSL: в настоящее время параметры не поддерживаются.

**Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

**Форма вызова:**

```lm2
crypto\apr_util\crypto_get_driver(driver := input_driver; name := input_name; params := input_params; result := input_result; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L211) · [apr_crypto.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L229)


<a id="method-capi_9fc638f157ca79a3"></a>
## `apr_crypto_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | - пул для регистрации любых очисток при завершении работы и т. д. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_init ( apr_pool_t * pool )
```

Выполните однократную инициализацию. Звоните только один раз.

**Результат:** APR_NOTIMPL в случае отсутствия поддержки шифрования.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_init(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L172) · [apr_crypto.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L178)


<a id="method-capi_e6b57c375184449b"></a>
## `apr_crypto_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `apr_crypto_key_t * *` | Ключ вернулся, см. примечание. |
| `rec` | `const apr_crypto_key_rec_t *` | Ключевая record, из которой будет получен ключ. |
| `f` | `const apr_crypto_t *` | context, который нужно использовать. |
| `p` | `apr_pool_t *` | Бассейн для использования. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_key ( apr_crypto_key_t * * key , const apr_crypto_key_rec_t * rec , const apr_crypto_t * f , apr_pool_t * p )
```

Создайте ключ на основе предоставленного секретного кода или фразы-пароля. Ключ очищается при очистке context и может быть повторно использован в нескольких операциях шифрования или дешифрования.

**Результат:** Возвращает APR_ENOKEY, если парольная фраза отсутствует или пуста, или если при создании ключа произошла внутренняя ошибка. APR_ENOCIPHER, если type или режим не поддерживается конкретной серверной частью. APR_EKEYTYPE, если type ключа неизвестен. APR_EPADDING, если заполнение было запрошено, но не поддерживается.
APR_ENOTIMPL, если не реализовано.

Примечание. Если *key — NULL, из пула будет создан apr_crypto_key_t. Если
*ключ не NULL, *ключ должен указывать на ранее созданную structure.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_key(key := input_key; rec := input_rec; f := input_f; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L297) · [apr_crypto.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L313)


<a id="method-capi_b7d698f2f353e928"></a>
## `apr_crypto_make`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `f` | `apr_crypto_t * *` | - здесь будет записан pointer context |
| `driver` | `const apr_crypto_driver_t *` | - драйвер для использования |
| `params` | `const char *` | - array ключевых parameter |
| `pool` | `apr_pool_t *` | - пул процессов |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_make ( apr_crypto_t * * f , const apr_crypto_driver_t * driver , const char * params , apr_pool_t * pool )
```

Создайте context для поддержки шифрования. Ключи, сертификаты, алгоритмы и другие parameter будут установлены для каждого context. Одновременно можно создать более одного context. Очистка будет автоматически зарегистрирована в данном пуле, чтобы гарантировать корректное завершение работы. NSS: на данный момент parameter не поддерживаются. OpenSSL: parameter могут иметь ключ "engine", за которым следуют знак равенства и значение.

**Результат:** APR_EINVAL, если f, driver или pool равен NULL. APR_ENOENGINE, если указанный криптографический механизм не существует. APR_EINITENGINE, если этот механизм невозможно инициализировать.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_make(f := input_f; driver := input_driver; params := input_params; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L253) · [apr_crypto.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L269)


<a id="method-capi_23fe10a3d3c364cd"></a>
## `apr_crypto_memzero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `void *` | - buffer для обнуления |
| `size` | `apr_size_t` | - размер buffer для обнуления |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_memzero ( void * buffer , apr_size_t size )
```

Обнулить переданный buffer так, чтобы compiler не мог удалить это обнуление при оптимизации.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_memzero(buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L190) · [apr_crypto.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L197)


<a id="method-capi_67da53c606587b9c"></a>
## `apr_crypto_passphrase`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `key` | `apr_crypto_key_t * *` | Ключ вернулся, см. примечание. |
| `ivSize` | `apr_size_t *` | Размер вектора инициализации будет возвращен в зависимости от того, подходит ли IV для этого type шифрования. |
| `pass` | `const char *` | Используемая парольная фраза. |
| `passLen` | `apr_size_t` | Длина парольной фразы в byte |
| `salt` | `const unsigned char *` | Соль, которую можно использовать. |
| `saltLen` | `apr_size_t` | Длина соли в byte |
| `type` | `const apr_crypto_block_key_type_e` | 3DES_192, AES_128, AES_192, AES_256. |
| `mode` | `const apr_crypto_block_key_mode_e` | Электронная кодовая книга/цепочка блоков шифров. |
| `doPad` | `const int` | Подложите при необходимости. |
| `iterations` | `const int` | Количество итераций для использования в алгоритме |
| `f` | `const apr_crypto_t *` | context, который нужно использовать. |
| `p` | `apr_pool_t *` | Бассейн для использования. |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_passphrase ( apr_crypto_key_t * * key , apr_size_t * ivSize , const char * pass , apr_size_t passLen , const unsigned char * salt , apr_size_t saltLen , const apr_crypto_block_key_type_e type , const apr_crypto_block_key_mode_e mode , const int doPad , const int iterations , const apr_crypto_t * f , apr_pool_t * p )
```

Создайте ключ на основе заданной фразы-пароля. По умолчанию для генерации ключа из парольной фразы используется алгоритм PBKDF2. Ожидается, что одна и та же фраза-пароль будет генерировать один и тот же ключ независимо от используемой серверной криптоплатформы. Ключ очищается при очистке context и может быть повторно использован в нескольких операциях шифрования или дешифрования.

**Результат:** Возвращает APR_ENOKEY, если парольная фраза отсутствует или пуста, или если при создании ключа произошла внутренняя ошибка. APR_ENOCIPHER, если type или режим не поддерживается конкретной серверной частью. APR_EKEYTYPE, если type ключа неизвестен. APR_EPADDING, если заполнение было запрошено, но не поддерживается.
APR_ENOTIMPL, если не реализовано.

Примечание. Если *key — NULL, из пула будет создан apr_crypto_key_t. Если
*ключ не NULL, *ключ должен указывать на ранее созданную structure.
устарел: заменен на apr_crypto_key().

**Форма вызова:**

```lm2
crypto\apr_util\crypto_passphrase(key := input_key; ivSize := input_ivSize; pass := input_pass; passLen := input_passLen; salt := input_salt; saltLen := input_saltLen; type := input_type; mode := input_mode; doPad := input_doPad; iterations := input_iterations; f := input_f; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L316) · [apr_crypto.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L345)


<a id="method-capi_c43a0e80529fa71f"></a>
## `apr_crypto_shutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_crypto_driver_t *` | - драйвер для использования |

```c
APU_DECLARE ( apr_status_t ) apr_crypto_shutdown ( const apr_crypto_driver_t * driver )
```

Завершите работу криптобиблиотеки.

**Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

Примечание. Ожидается, что после завершения работы function инициализации можно будет вызвать снова.

**Форма вызова:**

```lm2
crypto\apr_util\crypto_shutdown(driver := input_driver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_crypto.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L491) · [apr_crypto.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L497)


<a id="method-capi_c811f3898dfb9c57"></a>
## `apr_date_checkmask`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const char *` | string для сравнения |
| `mask` | `const char *` | Символы mask (произвольный максимум — символы 256):  '\@' – заглавная буква '\$' – строчная буква '\&' – шестнадцатеричная цифра '#' – цифра '~' – цифра или пробел '*' – проглотить оставшиеся символы |

```c
APU_DECLARE ( int ) apr_date_checkmask ( const char * data , const char * mask )
```

Сравнение string с mask. mask проверяет точное совпадение любого другого символа.

**Результат:** 1, если string совпадает, 0 в противном случае.

**Форма вызова:**

```lm2
os\time\apr_util\date_checkmask(data := input_data; mask := input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_date.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L45) · [apr_date.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L60)


<a id="method-capi_6b368021b454eb48"></a>
## `apr_date_parse_http`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date` | `const char *` | Дата в одном из трех format, указанных выше. |

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_http ( const char * date )
```

Анализирует дату HTTP в одной из трех стандартных форм:

Вс, 06 ноя 1994 08:49:37 GMT  ; RFC 822, обновлено RFC 1123
воскресенье, 06-ноябрь-94 08:49:37 GMT ; RFC 850, устарело RFC 1036
Sun ноя 6 08:49:37 1994       ; ANSI C's asctime() format

**Результат:** количество микросекунд apr_time_t с момента 1 января 1970 GMT,  или 0, если оно выходит за пределы диапазона или если дата недействительна.

**Форма вызова:**

```lm2
os\time\apr_util\date_parse_http(date := input_date)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_date.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L62) · [apr_date.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L73)


<a id="method-capi_6bc8f1e28e0ba5d1"></a>
## `apr_date_parse_rfc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `date` | `const char *` | Дата в одном из format выше |

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_rfc ( const char * date )
```

Анализирует string, похожую на RFC 822 date. Это сделано для облегчения анализа дат. Следовательно, это будет анализировать более широкий диапазон дат, чем apr_date_parse_http.

Известная почтовая программа (или плакат, если почтовая программа неизвестна), которую видели в дикой природе, включена в неизвестные format.

Воскресенье, 06 ноябрь 1994 08:49:37 GMT  ; RFC 822, Обновлено RFC 1123
Воскресенье, 06-ноябрь-94 08:49:37 GMT ; RFC 850, устарело RFC 1036
Sun Nov 6 08:49:37 1994       ; ANSI C format asctime() Sun, 6 ноя 1994 08:49:37 GMT   ; RFC 822, обновлен RFC 1123
Вс, 06 ноя 94 08:49:37 GMT    ; RFC 822
Вс, 6 ноя 94 08:49:37 GMT     ; RFC 822
Вс, 06 ноя 94 08:49 GMT       ; Unknown [drtr\@ast.cam.ac.uk] Вс, 6 ноя 94 08:49 GMT        ; Unknown [drtr\@ast.cam.ac.uk] Вс, 06 ноя 94 8:49:37 GMT     ; Unknown [Elm 70.85] Вс, 6 ноя 94 8:49:37 GMT      ; Неизвестно [Вяз 70.85]

**Результат:** количество микросекунд apr_time_t с момента 1 января 1970 GMT,  или 0, если оно выходит за пределы диапазона или если дата недействительна.

**Форма вызова:**

```lm2
os\time\apr_util\date_parse_rfc(date := input_date)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_date.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L75) · [apr_date.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L99)


<a id="method-capi_ec09b7891bd18b77"></a>
## `apr_dbd_check_conn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - соединение для проверки |

```c
APU_DECLARE ( int ) apr_dbd_check_conn ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle )
```

check_conn: проверить состояние подключения к базе данных.

**Результат:** APR_SUCCESS или ошибка

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_check_conn(driver := input_driver; pool := input_pool; handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L186) · [apr_dbd.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L193)


<a id="method-capi_a0419a6ef21d4ade"></a>
## `apr_dbd_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - структура драйвера. |
| `handle` | `apr_dbd_t *` | - ручка для закрытия |

```c
APU_DECLARE ( apr_status_t ) apr_dbd_close ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

apr_dbd_close: закрыть соединение с серверной частью.

**Результат:** APR_SUCCESS для статуса успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_close(driver := input_driver; handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L159) · [apr_dbd.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L165)


<a id="method-capi_cd8bef857be86de5"></a>
## `apr_dbd_datum_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `row` | `apr_dbd_row_t *` | - pointer строки |
| `col` | `int` | - номер записи |
| `type` | `apr_dbd_type_e` | - type данных, которые нужно получить |
| `data` | `void *` | - pointer на данные, выделенные вызывающим объектом |

```c
APU_DECLARE ( apr_status_t ) apr_dbd_datum_get ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col , apr_dbd_type_e type , void * data )
```

apr_dbd_datum_get: получить двоичную запись из строки

**Результат:** APR_SUCCESS в случае успеха, APR_ENOENT, если данные NULL или APR_EGENERAL.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_datum_get(driver := input_driver; row := input_row; col := input_col; type := input_type; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L530) · [apr_dbd.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L539)


<a id="method-capi_3deef951a4aaabff"></a>
## `apr_dbd_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `handle` | `apr_dbd_t *` | - связь |
| `errnum` | `int` | - error code из операции, которая вернула ошибку |

```c
APU_DECLARE ( const char * ) apr_dbd_error ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int errnum )
```

apr_dbd_error: получить текущее сообщение об ошибке (если есть)

**Результат:** текущее сообщение об ошибке базы данных или сообщение об errnum (зависит от реализации, игнорируется ли errnum)

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_error(driver := input_driver; handle := input_handle; errnum := input_errnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L344) · [apr_dbd.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L352)


<a id="method-capi_accc3489094b6d87"></a>
## `apr_dbd_escape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - пул для распределения результата |
| `string` | `const char *` | - string для выхода |
| `handle` | `apr_dbd_t *` | - связь |

```c
APU_DECLARE ( const char * ) apr_dbd_escape ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * string , apr_dbd_t * handle )
```

apr_dbd_escape: экранируйте string, чтобы ее можно было безопасно использовать в запросе/выборе.

**Результат:** сбежавшая, безопасная string

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_escape(driver := input_driver; pool := input_pool; string := input_string; handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L355) · [apr_dbd.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L363)


<a id="method-capi_7b3340a9777762f7"></a>
## `apr_dbd_get_driver`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | - (процессный) пул для регистрации очистки |
| `name` | `const char *` | - имя водителя |
| `driver` | `const apr_dbd_driver_t * *` | - pointer на структуру драйвера. |

```c
APU_DECLARE ( apr_status_t ) apr_dbd_get_driver ( apr_pool_t * pool , const char * name , const apr_dbd_driver_t * * driver )
```

apr_dbd_get_driver: получить структуру драйвера для имени.

**Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_get_driver(pool := input_pool; name := input_name; driver := input_driver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L95) · [apr_dbd.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L105)


<a id="method-capi_5a02ce0175e4c020"></a>
## `apr_dbd_get_entry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `row` | `apr_dbd_row_t *` | - pointer строки |
| `col` | `int` | - номер записи |

```c
APU_DECLARE ( const char * ) apr_dbd_get_entry ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col )
```

apr_dbd_get_entry: получить запись из строки

**Результат:** значение из строки или NULL, если столбец выходит за пределы.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_get_entry(driver := input_driver; row := input_row; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L323) · [apr_dbd.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L330)


<a id="method-capi_68a6a19f0d5a349b"></a>
## `apr_dbd_get_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `res` | `apr_dbd_results_t *` | - pointer набора результатов |
| `col` | `int` | - номер записи |

```c
APU_DECLARE ( const char * ) apr_dbd_get_name ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res , int col )
```

apr_dbd_get_name: получить имя записи из набора результатов.

**Результат:** имя записи или NULL, если столбец выходит за пределы.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_get_name(driver := input_driver; res := input_res; col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L333) · [apr_dbd.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L340)


<a id="method-capi_4f118a40cefee3cf"></a>
## `apr_dbd_get_row`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - пул для выделения строки |
| `res` | `apr_dbd_results_t *` | - pointer набора результатов |
| `row` | `apr_dbd_row_t * *` | - pointer на pointer строки.  При входе может указывать на NULL. |
| `rownum` | `int` | - номер строки (считая от 1), либо -1 для "next row". Игнорируется, если произвольный доступ не поддерживается. |

```c
APU_DECLARE ( int ) apr_dbd_get_row ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_results_t * res , apr_dbd_row_t * * row , int rownum )
```

apr_dbd_get_row: получить строку из набора результатов.

**Результат:** 0 — успех, -1 — число строк выходит за пределы допустимого диапазона или данные завершены.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_get_row(driver := input_driver; pool := input_pool; res := input_res; row := input_row; rownum := input_rownum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L309) · [apr_dbd.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L319)


<a id="method-capi_b5a20d7783e3a70d"></a>
## `apr_dbd_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | - пул для регистрации любых очисток при завершении работы и т. д. |

```c
APU_DECLARE ( apr_status_t ) apr_dbd_init ( apr_pool_t * pool )
```

apr_dbd_init: выполнить однократную инициализацию. Звоните только один раз.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_init(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L89) · [apr_dbd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L93)


<a id="method-capi_ecdcc3ba5f672b2d"></a>
## `apr_dbd_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |

```c
APU_DECLARE ( const char * ) apr_dbd_name ( const apr_dbd_driver_t * driver )
```

apr_dbd_name: узнать имя драйвера

**Результат:** - имя

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_name(driver := input_driver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L170) · [apr_dbd.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L175)


<a id="method-capi_3913aa85c9090c39"></a>
## `apr_dbd_native_handle`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `handle` | `apr_dbd_t *` | - Ручка apr_dbd |

```c
APU_DECLARE ( void * ) apr_dbd_native_handle ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

apr_dbd_native_handle: получить собственный handle базовой базы данных.

**Результат:** - родная ручка

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_native_handle(driver := input_driver; handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L177) · [apr_dbd.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L183)


<a id="method-capi_82aed1ebad0c77a3"></a>
## `apr_dbd_num_cols`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `res` | `apr_dbd_results_t *` | - набор результатов. |

```c
APU_DECLARE ( int ) apr_dbd_num_cols ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

apr_dbd_num_cols: получить количество столбцов в наборе результатов.

**Результат:** количество столбцов

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_num_cols(driver := input_driver; res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L290) · [apr_dbd.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L296)


<a id="method-capi_d5a16780e10b13f9"></a>
## `apr_dbd_num_tuples`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `res` | `apr_dbd_results_t *` | - набор результатов. |

```c
APU_DECLARE ( int ) apr_dbd_num_tuples ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

apr_dbd_num_tuples: получить количество строк в наборе результатов синхронного выбора.

**Результат:** количество строк или -1, если результаты асинхронные

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_num_tuples(driver := input_driver; res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L299) · [apr_dbd.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L306)


<a id="method-capi_1dc9920e6c348060"></a>
## `apr_dbd_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - структура драйвера. |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `params` | `const char *` | - argument драйвера (зависят от реализации) |
| `handle` | `apr_dbd_t * *` | - pointer на handle возврата |

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle )
```

apr_dbd_open: открыть соединение с серверной частью.

**Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

см.: apr_dbd_open_ex

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_open(driver := input_driver; pool := input_pool; params := input_params; handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L145) · [apr_dbd.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L155)


<a id="method-capi_75d9368837832de1"></a>
## `apr_dbd_open_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - структура драйвера. |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `params` | `const char *` | - argument драйвера (зависят от реализации) |
| `handle` | `apr_dbd_t * *` | - pointer на handle возврата |
| `error` | `const char * *` | - описательная ошибка. |

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open_ex ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle , const char * * error )
```

apr_dbd_open_ex: открыть соединение с серверной частью.

PostgreSQL: параметры передаются непосредственно в function PQconnectdb() (более подробную информацию о синтаксисе см. в документации PostgreSQL).
SQLite2: параметры разделяются на двоеточие: первая часть используется как имя файла, а вторая часть преобразуется в integer и используется как файловый режим.
SQLite3: параметры передаются непосредственно в function sqlite3_open() как имя файла, который нужно открыть (более подробную информацию можно найти в документации по SQLite3).
Oracle: параметры могут иметь ключи "user", "pass", "dbname"  и "server", за каждым из которых следует знак равенства и значение. Такие пары ключ/значение могут быть разделены пробелом, CR, LF, tab, точкой с запятой, вертикальной чертой или запятой.
MySQL: параметры могут иметь ключи "host", "port", "user", "pass",
"dbname", "sock", "flags" "fldsz", "group"  и "reconnect", за каждым из которых следует знак равенства и значение. Такие пары ключ/значение могут быть разделены пробелом, CR, LF, tab, точкой с запятой, вертикальной чертой или запятой. На данный момент "flags" может распознавать только CLIENT_FOUND_ROWS (подробности см. в руководстве MySQL). Значение, связанное с "fldsz", определяет максимальный объем memory (в byte) для каждого field в наборе результатов подготовленных операторов. По умолчанию это значение 1 MB. . Значение, связанное с "group", определяет, какую группу из файла конфигурации использовать (см. параметр MYSQL_READ_DEFAULT_GROUP function mysql_options() в руководстве MySQL).
По умолчанию для параметра Reconnect установлено значение 1 (т. е. true).

**Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_open_ex(driver := input_driver; pool := input_pool; params := input_params; handle := input_handle; error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L108) · [apr_dbd.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L140)


<a id="method-capi_4da9dde6840d4781"></a>
## `apr_dbd_pbquery`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `nrows` | `int *` | - количество затронутых строк. |
| `statement` | `apr_dbd_prepared_t *` | - подготовленный оператор для выполнения |
| `args` | `const void * *` | - двоичные аргументы для подготовленного оператора |

```c
APU_DECLARE ( int ) apr_dbd_pbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , const void * * args )
```

apr_dbd_pbquery: запрос с использованием подготовленного оператора + двоичные аргументы

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_pbquery(driver := input_driver; pool := input_pool; handle := input_handle; nrows := input_nrows; statement := input_statement; args := input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L466) · [apr_dbd.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L476)


<a id="method-capi_6758ed56751e4344"></a>
## `apr_dbd_pbselect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `res` | `apr_dbd_results_t * *` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `apr_dbd_prepared_t *` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `args` | `const void * *` | - двоичные аргументы для подготовленного оператора |

```c
APU_DECLARE ( int ) apr_dbd_pbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , const void * * args )
```

apr_dbd_pbselect: выберите, используя подготовленный оператор + двоичные аргументы

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_pbselect(driver := input_driver; pool := input_pool; handle := input_handle; res := input_res; statement := input_statement; random := input_random; args := input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L481) · [apr_dbd.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L492)


<a id="method-capi_4306b2ba5257e0f7"></a>
## `apr_dbd_pquery`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `nrows` | `int *` | - количество затронутых строк. |
| `statement` | `apr_dbd_prepared_t *` | - подготовленный оператор для выполнения |
| `nargs` | `int` | - игнорируется (только для обратной совместимости) |
| `args` | `const char * *` | - аргументы подготовленного оператора |

```c
APU_DECLARE ( int ) apr_dbd_pquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , int nargs , const char * * args )
```

apr_dbd_pquery: запрос с использованием подготовленного оператора + аргументы

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_pquery(driver := input_driver; pool := input_pool; handle := input_handle; nrows := input_nrows; statement := input_statement; nargs := input_nargs; args := input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L401) · [apr_dbd.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L412)


<a id="method-capi_ca87bd9112208903"></a>
## `apr_dbd_prepare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - пул для распределения результата |
| `handle` | `apr_dbd_t *` | - связь |
| `query` | `const char *` | - запрос SQL |
| `label` | `const char *` | - Ярлык для подготовленного заявления. используйте NULL для временных подготовленных операторов (например, в запросе в httpd) |
| `statement` | `apr_dbd_prepared_t * *` | - заявление подготовить.  Может указывать на ноль при входе. |

```c
APU_DECLARE ( int ) apr_dbd_prepare ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * query , const char * label , apr_dbd_prepared_t * * statement )
```

apr_dbd_prepare: подготовить заявление

Для указания parameter подготовленного запроса используйте \%s, \%d и т.д.
(полный список см. ниже) вместо синтаксиса parameter, специфичных для базы данных (например, для PostgreSQL это будет $1, $2, , для SQLite3 это будет ?
и т. д.).  Например: "SELECT name FROM customers WHERE name=%s" будет запросом, который понимает эта function.
Вот полный список спецификаторов format, которые понимает эта function, и чему они соответствуют в SQL: \%hhd (TINY INT), \%hhu (UNSIGNED
TINY INT), \%hd (SHORT), \%hu (UNSIGNED SHORT), \%d (INT), \%u (UNSIGNED
INT), \%ld (LONG), \%lu (UNSIGNED LONG), \%lld (LONG LONG), \%llu (UNSIGNED LONG LONG), \%f (FLOAT, REAL), \%lf (DOUBLE PRECISION), \%s) (VARCHAR), \%pDt (TEXT), \%pDi (TIME), \%pDd (DATE), \%pDa (DATETIME),
\%pDs (TIMESTAMP), \%pDz (TIMESTAMP WITH TIME ZONE), \%pDb (BLOB), \%pDc
(CLOB) and \%pDn (NULL). Не все базы данных поддерживают все эти type, поэтому базовый драйвер будет пытаться использовать "best match", где это возможно. Символ \%, за которым следует любая буква, не указанная в приведенном выше списке, будет интерпретироваться как VARCHAR (т. е. \%s).

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_prepare(driver := input_driver; pool := input_pool; handle := input_handle; query := input_query; label := input_label; statement := input_statement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L367) · [apr_dbd.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L395)


<a id="method-capi_301b14438ea34b9d"></a>
## `apr_dbd_pselect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `res` | `apr_dbd_results_t * *` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `apr_dbd_prepared_t *` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `nargs` | `int` | - игнорируется (только для обратной совместимости) |
| `args` | `const char * *` | - аргументы подготовленного оператора |

```c
APU_DECLARE ( int ) apr_dbd_pselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , int nargs , const char * * args )
```

apr_dbd_pselect: выберите с помощью подготовленного оператора + аргументы

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_pselect(driver := input_driver; pool := input_pool; handle := input_handle; res := input_res; statement := input_statement; random := input_random; nargs := input_nargs; args := input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L417) · [apr_dbd.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L429)


<a id="method-capi_6de3d6ed4849493a"></a>
## `apr_dbd_pvbquery`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `nrows` | `int *` | - количество затронутых строк. |
| `statement` | `apr_dbd_prepared_t *` | - подготовленный оператор для выполнения |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , ... )
```

apr_dbd_pvbquery: запрос с использованием подготовленного оператора + двоичные аргументы

... - список varargs двоичных аргументов

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_dbd.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L498) · [apr_dbd.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L508)


<a id="method-capi_c66a9a5a109a231a"></a>
## `apr_dbd_pvbselect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `res` | `apr_dbd_results_t * *` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `apr_dbd_prepared_t *` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , ... )
```

apr_dbd_pvbselect: выберите, используя подготовленный оператор + двоичные аргументы

... - список varargs двоичных аргументов

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_dbd.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L513) · [apr_dbd.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L524)


<a id="method-capi_6be10522cff7f7dd"></a>
## `apr_dbd_pvquery`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `nrows` | `int *` | - количество затронутых строк. |
| `statement` | `apr_dbd_prepared_t *` | - подготовленный оператор для выполнения |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , ... )
```

apr_dbd_pvquery: запрос с использованием подготовленного оператора + аргументы

... - список переменных аргументов

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_dbd.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L434) · [apr_dbd.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L444)


<a id="method-capi_dad671ab628af7bd"></a>
## `apr_dbd_pvselect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `res` | `apr_dbd_results_t * *` | - pointer на результаты запроса.  При входе может указывать на NULL. |
| `statement` | `apr_dbd_prepared_t *` | - подготовленный оператор для выполнения |
| `random` | `int` | - Поддерживать ли произвольный доступ к результатам |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , ... )
```

apr_dbd_pvselect: выберите с помощью подготовленного оператора + аргументы

... - список переменных аргументов

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_dbd.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L449) · [apr_dbd.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L460)


<a id="method-capi_2dfcaea9b96b059f"></a>
## `apr_dbd_query`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `handle` | `apr_dbd_t *` | - связь |
| `nrows` | `int *` | - количество затронутых строк. |
| `statement` | `const char *` | - оператор SQL для выполнения |

```c
APU_DECLARE ( int ) apr_dbd_query ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int * nrows , const char * statement )
```

apr_dbd_query: выполнить запрос SQL, который не возвращает набор результатов.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_query(driver := input_driver; handle := input_handle; nrows := input_nrows; statement := input_statement)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L263) · [apr_dbd.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L271)


<a id="method-capi_62a68b8865d915f3"></a>
## `apr_dbd_select`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - пул для распределения набора результатов |
| `handle` | `apr_dbd_t *` | - связь |
| `res` | `apr_dbd_results_t * *` | - pointer на pointer набора результатов.  При входе может указывать на NULL. |
| `statement` | `const char *` | - оператор SQL для выполнения |
| `random` | `int` | - 1 для поддержки произвольного доступа к результатам (поиск любой строки); 0 для поддержки только циклического перебора результатов по порядку (асинхронный доступ — быстрее) |

```c
APU_DECLARE ( int ) apr_dbd_select ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , const char * statement , int random )
```

apr_dbd_select: выполнить запрос SQL, который возвращает набор результатов.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_select(driver := input_driver; pool := input_pool; handle := input_handle; res := input_res; statement := input_statement; random := input_random)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L274) · [apr_dbd.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L286)


<a id="method-capi_614a4ae39d730047"></a>
## `apr_dbd_set_dbname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - рабочий бассейн |
| `handle` | `apr_dbd_t *` | - связь |
| `name` | `const char *` | - база данных для выбора |

```c
APU_DECLARE ( int ) apr_dbd_set_dbname ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * name )
```

apr_dbd_set_dbname: выберите имя базы данных. Может быть неактивен, если не поддерживается.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_set_dbname(driver := input_driver; pool := input_pool; handle := input_handle; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L196) · [apr_dbd.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L204)


<a id="method-capi_7db1e1860bf07ebe"></a>
## `apr_dbd_transaction_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | Параметр исходного C-объявления. |
| `trans` | `apr_dbd_transaction_t *` | - сделка. |

```c
APU_DECLARE ( int ) apr_dbd_transaction_end ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_transaction_t * trans )
```

apr_dbd_transaction_end: завершить транзакцию (фиксация в случае успеха, откат в случае ошибки). Может быть, нет операции.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_transaction_end(driver := input_driver; pool := input_pool; trans := input_trans)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L226) · [apr_dbd.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L235)


<a id="method-capi_0de1514c4ba9fff3"></a>
## `apr_dbd_transaction_mode_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `trans` | `apr_dbd_transaction_t *` | - сделка |

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_get ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans )
```

apr_dbd_transaction_mode_get: получить режим транзакции

**Результат:** способ транзакции

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_transaction_mode_get(driver := input_driver; trans := input_trans)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L243) · [apr_dbd.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L249)


<a id="method-capi_3f9f461b6f2e2de6"></a>
## `apr_dbd_transaction_mode_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `trans` | `apr_dbd_transaction_t *` | - сделка |
| `mode` | `int` | - новый режим транзакции |

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_set ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans , int mode )
```

apr_dbd_transaction_mode_set: установить режим транзакции

**Результат:** режим транзакции, действующий после звонка

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_transaction_mode_set(driver := input_driver; trans := input_trans; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L252) · [apr_dbd.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L259)


<a id="method-capi_737c2c23dc136946"></a>
## `apr_dbd_transaction_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `driver` | `const apr_dbd_driver_t *` | - водитель |
| `pool` | `apr_pool_t *` | - пул для использования сообщений об ошибках (если таковые имеются). |
| `handle` | `apr_dbd_t *` | - соединение с БД |
| `trans` | `apr_dbd_transaction_t * *` | - ptr к транзакции.  Может быть нулевым при входе |

```c
APU_DECLARE ( int ) apr_dbd_transaction_start ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_transaction_t * * trans )
```

apr_dbd_transaction_start: начать транзакцию. Может быть, нет операции.

Обратите внимание, что режимы транзакций, устанавливаемые вызовом apr_dbd_transaction_mode_set(), будут влиять на все вызовы запроса/выбора в транзакции. По умолчанию любая ошибка в запросе/выборе во время транзакции приведет к тому, что транзакция унаследует error code, и любые дальнейшие вызовы запроса/выбора немедленно завершатся ошибкой. Переведите транзакцию в режим «игнорировать ошибки " mode to avoid that. Use "rollback», чтобы выполнить явный откат.

**Результат:** 0 для кода успеха или ошибки.

**Форма вызова:**

```lm2
db\sql\apr_util\dbd_transaction_start(driver := input_driver; pool := input_pool; handle := input_handle; trans := input_trans)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbd.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L207) · [apr_dbd.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L221)


<a id="method-capi_7026fee57f8e0ae9"></a>
## `apr_dbm_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных, которую нужно закрыть |

```c
APU_DECLARE ( void ) apr_dbm_close ( apr_dbm_t * dbm )
```

Закройте файл dbm, ранее открытый apr_dbm_open.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\apr_util\dbm_close(dbm := input_dbm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L115) · [apr_dbm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L119)


<a id="method-capi_24b7bb54c796a78b"></a>
## `apr_dbm_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных |
| `key` | `apr_datum_t` | Ключевые данные record, которую нужно удалить |

```c
APU_DECLARE ( apr_status_t ) apr_dbm_delete ( apr_dbm_t * dbm , apr_datum_t key )
```

Удаление значения record dbm по ключу Удаление несуществующей record не является ошибкой.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\dbm_delete(dbm := input_dbm; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L138) · [apr_dbm.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L144)


<a id="method-capi_edb335f19c671368"></a>
## `apr_dbm_exists`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных |
| `key` | `apr_datum_t` | Данные, описывающие ключ к тестированию |

```c
APU_DECLARE ( int ) apr_dbm_exists ( apr_dbm_t * dbm , apr_datum_t key )
```

Поиск ключа в базе данных

**Native result:** `int`.

**Форма вызова:**

```lm2
db\apr_util\dbm_exists(dbm := input_dbm; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L146) · [apr_dbm.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L151)


<a id="method-capi_7f2bb196cb2228e3"></a>
## `apr_dbm_fetch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных |
| `key` | `apr_datum_t` | Ключевые данные для поиска этой record |
| `pvalue` | `apr_datum_t *` | Данные значения, полученные для этой record |

```c
APU_DECLARE ( apr_status_t ) apr_dbm_fetch ( apr_dbm_t * dbm , apr_datum_t key , apr_datum_t * pvalue )
```

Получить значение record dbm по ключу

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\dbm_fetch(dbm := input_dbm; key := input_key; pvalue := input_pvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L121) · [apr_dbm.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L127)


<a id="method-capi_512008832dec1efe"></a>
## `apr_dbm_firstkey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных |
| `pkey` | `apr_datum_t *` | Ключевые данные первой record |

```c
APU_DECLARE ( apr_status_t ) apr_dbm_firstkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

Получить первый ключ record из базы данных

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\dbm_firstkey(dbm := input_dbm; pkey := input_pkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L153) · [apr_dbm.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L158)


<a id="method-capi_606fbf4113556aaa"></a>
## `apr_dbm_freedatum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных |
| `data` | `apr_datum_t` | Данные для освобождения. |

```c
APU_DECLARE ( void ) apr_dbm_freedatum ( apr_dbm_t * dbm , apr_datum_t data )
```

Заранее выбросьте всю memory, связанную с apr_datum_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\apr_util\dbm_freedatum(dbm := input_dbm; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L167) · [apr_dbm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L172)


<a id="method-capi_d05e60315cfecc43"></a>
## `apr_dbm_get_usednames`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Пул для распределения used1 и used2. |
| `pathname` | `const char *` | Путь, на основе которого создаются используемые имена. |
| `used1` | `const char * *` | Первое имя пути, используемое реализацией apr_dbm. |
| `used2` | `const char * *` | Второе имя пути, используемое apr_dbm. Если в конкретной реализации используется только один файл, ему будет присвоено значение NULL. |

```c
APU_DECLARE ( void ) apr_dbm_get_usednames ( apr_pool_t * pool , const char * pathname , const char * * used1 , const char * * used2 )
```

Если указанный файл/путь был передан в apr_dbm_open(), верните фактические имена файлов/путей, которые будут (созданы и) использованы. Можно использовать максимум два файла; used2 может быть NULL, если используется только один файл. Файл(ы) dbm не обязательно должны существовать. Эта function управляет только путями.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\apr_util\dbm_get_usednames(pool := input_pool; pathname := input_pathname; used1 := input_used1; used2 := input_used2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L205) · [apr_dbm.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L217)


<a id="method-capi_97f5c7a50d6273a9"></a>
## `apr_dbm_get_usednames_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Пул для распределения used1 и used2. |
| `type` | `const char *` | type DBM, о котором вам нужна информация @see apr_dbm_open_ex. |
| `pathname` | `const char *` | Путь, на основе которого создаются используемые имена. |
| `used1` | `const char * *` | Первое имя пути, используемое реализацией apr_dbm. |
| `used2` | `const char * *` | Второе имя пути, используемое apr_dbm. Если в конкретной реализации используется только один файл, ему будет присвоено значение NULL. |

```c
APU_DECLARE ( apr_status_t ) apr_dbm_get_usednames_ex ( apr_pool_t * pool , const char * type , const char * pathname , const char * * used1 , const char * * used2 )
```

Если указанный файл/путь был передан в apr_dbm_open(), верните фактические имена файлов/путей, которые будут (созданы и) использованы. Можно использовать максимум два файла; used2 может быть NULL, если используется только один файл. Файл(ы) dbm не обязательно должны существовать. Эта function управляет только путями.

**Результат:** Ошибка, если указанный type недействителен.

**Форма вызова:**

```lm2
db\apr_util\dbm_get_usednames_ex(pool := input_pool; type := input_type; pathname := input_pathname; used1 := input_used1; used2 := input_used2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L185) · [apr_dbm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L199)


<a id="method-capi_0f108be064c1a753"></a>
## `apr_dbm_geterror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных |
| `errcode` | `int *` | Значение ошибки, специфичное для DBM (для ведения журнала). Если это не требуется, это может быть NULL. |
| `errbuf` | `char *` | Место для хранения текста ошибки |
| `errbufsize` | `apr_size_t` | Размер предоставленного buffer |

```c
APU_DECLARE ( char * ) apr_dbm_geterror ( apr_dbm_t * dbm , int * errcode , char * errbuf , apr_size_t errbufsize )
```

Сообщайте дополнительную информацию в случае сбоя function apr_dbm.

**Результат:** parameter errbuf для удобства.

**Форма вызова:**

```lm2
db\apr_util\dbm_geterror(dbm := input_dbm; errcode := input_errcode; errbuf := input_errbuf; errbufsize := input_errbufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L174) · [apr_dbm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L183)


<a id="method-capi_0e2e91b990ac8996"></a>
## `apr_dbm_nextkey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных |
| `pkey` | `apr_datum_t *` | Ключевые данные следующей record |

```c
APU_DECLARE ( apr_status_t ) apr_dbm_nextkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

Получить следующий ключ record из базы данных

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\dbm_nextkey(dbm := input_dbm; pkey := input_pkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L160) · [apr_dbm.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L165)


<a id="method-capi_fdf570a0e1102c99"></a>
## `apr_dbm_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t * *` | Недавно открытая база данных |
| `name` | `const char *` | Имя файла dbm, который нужно открыть. |
| `mode` | `apr_int32_t` | Значение flag  APR_DBM_READONLY открыт для доступа read-only APR_DBM_READWRITE открыт для доступа read-write APR_DBM_RWCREATE открыт для чтения/записи, при необходимости создайте APR_DBM_RWTRUNC открыт для чтения/записи, обрежьте, если он уже существует |
| `perm` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `cntxt` | `apr_pool_t *` | Пул, который будет использоваться при создании базы данных |

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open ( apr_dbm_t * * dbm , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

Откройте файл dbm по имени файла. Имя dbm может не быть настоящим именем файла, так как многие пакеты dbm добавляют суффиксы для отдельных файлов данных и индексных файлов.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\dbm_open(dbm := input_dbm; name := input_name; mode := input_mode; perm := input_perm; cntxt := input_cntxt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L95) · [apr_dbm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L111)


<a id="method-capi_44e6098ad66969fb"></a>
## `apr_dbm_open_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t * *` | Недавно открытая база данных |
| `type` | `const char *` | type DBM (не все могут быть доступны во время выполнения)  db для файлов Berkeley DB gdbm для файлов GDBM ndbm для файлов NDBM sdbm для файлов SDBM (всегда доступен) default для type DBM по умолчанию |
| `name` | `const char *` | Имя файла dbm, который нужно открыть. |
| `mode` | `apr_int32_t` | Значение flag  APR_DBM_READONLY открыт для доступа read-only APR_DBM_READWRITE открыт для доступа read-write APR_DBM_RWCREATE открыт для чтения/записи, при необходимости создайте APR_DBM_RWTRUNC открыт для чтения/записи, обрежьте, если он уже существует |
| `perm` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `cntxt` | `apr_pool_t *` | Пул, который будет использоваться при создании базы данных |

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open_ex ( apr_dbm_t * * dbm , const char * type , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

Откройте файл dbm по имени файла и type DBM. Имя dbm может не быть настоящим именем файла, так как многие пакеты dbm добавляют суффиксы для отдельных файлов данных и индексных файлов. В apr-util 0.9 и 1.x type arg был нечувствителен к регистру. Это было крайне неэффективно, и начиная с 2.x имя базы данных должно быть указано в правильном регистре (нижний регистр для всех связанных поставщиков).

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\dbm_open_ex(dbm := input_dbm; type := input_type; name := input_name; mode := input_mode; perm := input_perm; cntxt := input_cntxt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L61) · [apr_dbm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L89)


<a id="method-capi_759a2985990f25c3"></a>
## `apr_dbm_store`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dbm` | `apr_dbm_t *` | База данных |
| `key` | `apr_datum_t` | Ключевые данные для хранения этой record |
| `value` | `apr_datum_t` | Значение, которое нужно сохранить в этой record. |

```c
APU_DECLARE ( apr_status_t ) apr_dbm_store ( apr_dbm_t * dbm , apr_datum_t key , apr_datum_t value )
```

Сохранение значения record dbm по ключу

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\dbm_store(dbm := input_dbm; key := input_key; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dbm.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L129) · [apr_dbm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L135)


<a id="method-capi_f8d951be2bf15aaa"></a>
## `apr_dynamic_fn_register`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `szName` | `const char *` | Параметр исходного C-объявления. |
| `pfn` | `apr_opt_fn_t *` | Параметр исходного C-объявления. |

```c
APU_DECLARE_NONSTD ( void ) apr_dynamic_fn_register ( const char * szName , apr_opt_fn_t * pfn )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\apr_util\dynamic_fn_register(szName := input_szName; pfn := input_pfn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_optional.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L60) · [apr_optional.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_574657af30eabda2"></a>
## `apr_dynamic_fn_retrieve`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `szName` | `const char *` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_opt_fn_t * ) apr_dynamic_fn_retrieve ( const char * szName )
```

Частная function! не используйте!

**Native result:** `apr_opt_fn_t *`.

**Форма вызова:**

```lm2
os\apr_util\dynamic_fn_retrieve(szName := input_szName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_optional.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L75) · [apr_optional.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L78)


<a id="method-capi_f2798b17fcef3bf4"></a>
## `apr_hook_debug_show`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `szName` | `const char *` | Название крючка |
| `aszPre` | `const char * const *` | Все function в array-предшественнике |
| `aszSucc` | `const char * const *` | Все function в array-преемнике |

```c
APU_DECLARE ( void ) apr_hook_debug_show ( const char * szName , const char * const * aszPre , const char * const * aszSucc )
```

Выведите всю информацию о текущем хуке. Это используется в целях отладки.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\apr_util\hook_debug_show(szName := input_szName; aszPre := input_aszPre; aszSucc := input_aszSucc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hooks.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L337) · [apr_hooks.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L344)


<a id="method-capi_bad3f18a02484903"></a>
## `apr_hook_deregister_all`

### Аргументы

Без аргументов.

```c
APU_DECLARE ( void ) apr_hook_deregister_all ( void )
```

Удалить все зарегистрированные на данный момент function.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\apr_util\hook_deregister_all()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_hooks.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L348) · [apr_hooks.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L351)


<a id="method-capi_3f57e94f41348b69"></a>
## `apr_hook_sort_all`

### Аргументы

Без аргументов.

```c
APU_DECLARE ( void ) apr_hook_sort_all ( void )
```

Сортировка всех зарегистрированных function для данного хука.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\apr_util\hook_sort_all()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_hooks.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L332) · [apr_hooks.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L335)


<a id="method-capi_140d5b89a8157590"></a>
## `apr_hook_sort_register`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `szHookName` | `const char *` | Имя хука, для которого зарегистрирована function. |
| `aHooks` | `apr_array_header_t * *` | array, в котором хранятся все function для этого хука. |

```c
APU_DECLARE ( void ) apr_hook_sort_register ( const char * szHookName , apr_array_header_t * * aHooks )
```

Зарегистрируйте function-перехватчик для сортировки.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\apr_util\hook_sort_register(szHookName := input_szHookName; aHooks := input_aHooks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hooks.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L325) · [apr_hooks.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L330)


<a id="method-capi_4aaa1548f62a4f22"></a>
## `apr_ldap_get_option`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Бассейн для использования |
| `ldap` | `LDAP *` | Ручка LDAP |
| `option` | `int` | Опция LDAP_OPT_* для возврата |
| `outvalue` | `void *` | Возвращаемое значение (если есть) |
| `result_err` | `apr_ldap_err_t * *` | structure apr_ldap_err_t содержала подробные результаты операции. |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_get_option ( apr_pool_t * pool , LDAP * ldap , int option , void * outvalue , apr_ldap_err_t * * result_err )
```

APR LDAP получить function опции

Эта function получает значения опций из данного сеанса LDAP, если он был указан. Он соответствует встроенной function ldap_get_option().

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_option.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L205) · [apr_ldap_option.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L217)


<a id="method-capi_4b413b6d75915493"></a>
## `apr_ldap_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Бассейн для использования |
| `result_err` | `apr_ldap_err_t * *` | Возвращенный результат |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_info ( apr_pool_t * pool , apr_ldap_err_t * * result_err )
```

APR LDAP информационная function

Эта function возвращает string, описывающую используемый в настоящее время набор инструментов LDAP. string помещается внутри result_err->reason.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_init.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L146) · [apr_ldap_init.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L154)


<a id="method-capi_48c47bb17372a2ab"></a>
## `apr_ldap_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Бассейн для использования |
| `ldap` | `LDAP * *` | Ручка LDAP |
| `hostname` | `const char *` | Имя хоста, к которому необходимо подключиться. Это может быть либо имя DNS, либо адрес IP. |
| `portno` | `int` | Порт для подключения |
| `secure` | `int` | Режим безопасности, который нужно установить |
| `result_err` | `apr_ldap_err_t * *` | Возвращенный результат |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_init ( apr_pool_t * pool , LDAP * * ldap , const char * hostname , int portno , int secure , apr_ldap_err_t * * result_err )
```

APR LDAP инициализация function

Эта function отвечает за инициализацию соединения LDAP независимым от инструментария способом. Он выполняет работу ldap_init() из API C.

Он обрабатывает как случай SSL, так и случай, отличный от SSL, и пытается скрыть настройку сложности от пользователя. Эта function предполагает, что все необходимые настройки сертификата уже выполнены.

Если необходимо включить SSL или STARTTLS и базовый набор инструментов поддерживает его, для
безопасный:

APR_LDAP_NONE: Без шифрования. APR_LDAP_SSL: SSL encryption (ldaps://) APR_LDAP_STARTTLS: Принудительно использовать STARTTLS на ldap://. Инструментарий Novell может установить режим SSL только с помощью этой function. Чтобы обойти это ограничение, установите здесь режим SSL, если сертификаты клиента для каждого соединения отсутствуют, в противном случае установите здесь безопасный APR_LDAP_NONE, затем установите сертификаты клиента для каждого соединения, а затем установите режим SSL с помощью apr_ldap_set_option(). Поскольку Novell не поддерживает клиентские сертификаты для каждого соединения, эта проблема решена, сохраняя при этом совместимость с другими наборами инструментов LDAP.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_init.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L105) · [apr_ldap_init.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L139)


<a id="method-capi_efbec99ade192405"></a>
## `apr_ldap_is_ldap_url`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `url` | `const char *` | URL-адрес для проверки |

```c
APU_DECLARE ( int ) apr_ldap_is_ldap_url ( const char * url )
```

Это URL URL-адрес ldap? ldap://

**Native result:** `int`.

**Форма вызова:**

```lm2
os\apr_util\ldap_is_ldap_url(url := input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_ldap_url.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L70) · [apr_ldap_url.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L74)


<a id="method-capi_3ed1f46050fa5750"></a>
## `apr_ldap_is_ldapi_url`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `url` | `const char *` | URL-адрес для проверки |

```c
APU_DECLARE ( int ) apr_ldap_is_ldapi_url ( const char * url )
```

Это URL URL-адрес socket ldap? лдапи://

**Native result:** `int`.

**Форма вызова:**

```lm2
os\apr_util\ldap_is_ldapi_url(url := input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_ldap_url.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L82) · [apr_ldap_url.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L86)


<a id="method-capi_02b19af014b32af1"></a>
## `apr_ldap_is_ldaps_url`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `url` | `const char *` | URL-адрес для проверки |

```c
APU_DECLARE ( int ) apr_ldap_is_ldaps_url ( const char * url )
```

Это URL URL-адрес SSL ldap? ldaps://

**Native result:** `int`.

**Форма вызова:**

```lm2
os\apr_util\ldap_is_ldaps_url(url := input_url)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_ldap_url.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L76) · [apr_ldap_url.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L80)


<a id="method-capi_2024a8a47aa497c8"></a>
## `apr_ldap_rebind_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Бассейн для использования |
| `ld` | `LDAP *` | Соединительная ручка LDAP |
| `bindDN` | `const char *` | Привязка DN будет использоваться для любых привязок при поиске рефералов по этому соединению ldap. |
| `bindPW` | `const char *` | Пароль привязки, который будет использоваться для любых привязок при поиске рефералов по этому соединению ldap. |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_add ( apr_pool_t * pool , LDAP * ld , const char * bindDN , const char * bindPW )
```

APR LDAP rebind_add function

Эта function создает запись перекрестной ссылки для указанного соединения ldap. callback повторной привязки будет искать это соединение ldap, чтобы получить bindDN и bindPW для использования в любых привязках во время отслеживания рефералов.

Эта function добавит callback к переданному handle LDAP.

В пуле регистрируется очистка, позволяющая удалить эту запись при удалении пула. В качестве альтернативы можно вызвать apr_ldap_rebind_remove() для явного удаления записи по желанию.

**Native result:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_rebind.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L54) · [apr_ldap_rebind.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L75)


<a id="method-capi_4d00e96a31030c5e"></a>
## `apr_ldap_rebind_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Пул для использования при создании xref_lock. |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_init ( apr_pool_t * pool )
```

APR LDAP Инициализировать повторную lock

Эта function создает lock для управления доступом к списку внешних ссылок.

**Native result:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_rebind.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L45) · [apr_ldap_rebind.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L51)


<a id="method-capi_e1f4fa297c19e7b4"></a>
## `apr_ldap_rebind_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ld` | `LDAP *` | Соединительная ручка LDAP |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_remove ( LDAP * ld )
```

APR LDAP rebind_remove function

Эта function удаляет запись перекрестной ссылки повторной привязки для указанного соединения ldap.

Если эта function не удалена явно, она будет вызываться автоматически при очистке пула.

**Native result:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_rebind.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L80) · [apr_ldap_rebind.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L91)


<a id="method-capi_2d6016c025484b8a"></a>
## `apr_ldap_set_option`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Бассейн для использования |
| `ldap` | `LDAP *` | Ручка LDAP |
| `option` | `int` | Опция LDAP_OPT_* для установки |
| `invalue` | `const void *` | Значение для установки |
| `result_err` | `apr_ldap_err_t * *` | structure apr_ldap_err_t содержала подробные результаты операции. |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_set_option ( apr_pool_t * pool , LDAP * ldap , int option , const void * invalue , apr_ldap_err_t * * result_err )
```

APR LDAP установить function опции

Эта function устанавливает значения параметров для данного сеанса LDAP, если таковой был указан. Он соответствует встроенной function ldap_set_option().

Если опция не поддерживается набором инструментов LDAP, эта function попытается применить устаревшие function для достижения того же эффекта, в зависимости от платформы.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_option.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L223) · [apr_ldap_option.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L239)


<a id="method-capi_91fcfa5753909a00"></a>
## `apr_ldap_ssl_deinit`

### Аргументы

Без аргументов.

```c
APU_DECLARE_LDAP ( int ) apr_ldap_ssl_deinit ( void )
```

APR LDAP SSL function деинициализации

Эта function удаляет любую настройку сертификата SSL, ранее установленную с помощью apr_ldap_ssl_init(). Его следует вызывать для очистки при попытке корректного перезапуска службы.
в настоящее время мы не проверяем, был ли вызван apr_ldap_ssl_init() первым — вероятно, нам следует это сделать.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_init.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L94) · [apr_ldap_init.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L103)


<a id="method-capi_7a3cacdf1c29c9b0"></a>
## `apr_ldap_ssl_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Бассейн для использования |
| `cert_auth_file` | `const char *` | Имя используемого сертификата может быть NULL. |
| `cert_file_type` | `int` | Указан type сертификата. Подробности см. в опции apr_ldap_set_option() APR_LDAP_OPT_TLS_CERT . |
| `result_err` | `apr_ldap_err_t * *` | Возвращенный результат |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_ssl_init ( apr_pool_t * pool , const char * cert_auth_file , int cert_file_type , apr_ldap_err_t * * result_err )
```

APR LDAP SSL Инициализация function

Эта function инициализирует SSL в базовом наборе инструментов LDAP, если это необходимо.

Если предоставлен сертификат CA, он установлен, однако установка сертификатов с помощью этого method устарела и будет удалена в APR v2.0.

Вместо этого для установки сертификатов следует использовать function apr_ldap_set_option() с опцией APR_LDAP_OPT_TLS_CERT.

Если поддержка SSL недоступна на этой платформе или при попытке установки сертификата возникла проблема, function вернет APR_EGENERAL. Дополнительную информацию об ошибках LDAP можно найти в result_err.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [apr_ldap_init.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L66) · [apr_ldap_init.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L89)


<a id="method-capi_f9a39d891d8398ac"></a>
## `apr_ldap_url_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Бассейн для использования |
| `url_in` | `const char *` | URL для анализа. |
| `ludpp` | `apr_ldap_url_desc_t * *` | structure для возврата взорванного URL |
| `result_err` | `apr_ldap_err_t * *` | structure результата операции |

```c
APU_DECLARE ( int ) apr_ldap_url_parse ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

Разобрать LDAP URL.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\apr_util\ldap_url_parse(pool := input_pool; url_in := input_url_in; ludpp := input_ludpp; result_err := input_result_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_ldap_url.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L100) · [apr_ldap_url.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L107)


<a id="method-capi_bec7663d376d29b6"></a>
## `apr_ldap_url_parse_ext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Бассейн для использования |
| `url_in` | `const char *` | URL для анализа. |
| `ludpp` | `apr_ldap_url_desc_t * *` | structure для возврата взорванного URL |
| `result_err` | `apr_ldap_err_t * *` | structure результата операции |

```c
APU_DECLARE ( int ) apr_ldap_url_parse_ext ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

Разобрать LDAP URL.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\apr_util\ldap_url_parse_ext(pool := input_pool; url_in := input_url_in; ludpp := input_ludpp; result_err := input_result_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_ldap_url.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L88) · [apr_ldap_url.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L95)


<a id="method-capi_2e62a922beaef536"></a>
## `apr_md4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `digest` | `unsigned char [ APR_MD4_DIGESTSIZE ]` | Дайджест MD4 |
| `input` | `const unsigned char *` | блок сообщений для использования |
| `inputLen` | `apr_size_t` | Длина блока сообщения |

```c
APU_DECLARE ( apr_status_t ) apr_md4 ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , const unsigned char * input , apr_size_t inputLen )
```

Вычисление дайджеста MD4

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md4(digest := input_digest; input := input_input; inputLen := input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md4.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L120) · [apr_md4.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L126)


<a id="method-capi_14fdb0e8c57c6028"></a>
## `apr_md4_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `digest` | `unsigned char [ APR_MD4_DIGESTSIZE ]` | Финальный дайджест MD4 |
| `context` | `apr_md4_ctx_t *` | Контент MD4 мы дорабатываем. |

```c
APU_DECLARE ( apr_status_t ) apr_md4_final ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , apr_md4_ctx_t * context )
```

Доработка MD4. Завершает операцию дайджеста сообщения MD4, записывая дайджест сообщения и обнуляя context.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md4_final(digest := input_digest; context := input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md4.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L110) · [apr_md4.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L116)


<a id="method-capi_c98dc22cfc652bad"></a>
## `apr_md4_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_md4_ctx_t *` | context MD4 для инициализации. |

```c
APU_DECLARE ( apr_status_t ) apr_md4_init ( apr_md4_ctx_t * context )
```

MD4 Инициализируйте. Начинает операцию MD4, записывая новый context.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md4_init(context := input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md4.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L80) · [apr_md4.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L84)


<a id="method-capi_3b3cf4cec83b1962"></a>
## `apr_md4_set_xlate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_md4_ctx_t *` | Содержимое MD4, для которого необходимо настроить перевод. |
| `xlate` | `apr_xlate_t *` | handle перевода, используемый для этого context MD4. |

```c
APU_DECLARE ( apr_status_t ) apr_md4_set_xlate ( apr_md4_ctx_t * context , apr_xlate_t * xlate )
```

Настройка перевода MDr4. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md4_set_xlate(context := input_context; xlate := input_xlate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md4.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L87) · [apr_md4.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L93)


<a id="method-capi_55407dfe1f9da87b"></a>
## `apr_md4_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_md4_ctx_t *` | Содержимое MD4 для обновления. |
| `input` | `const unsigned char *` | следующий блок сообщений для обновления |
| `inputLen` | `apr_size_t` | Длина следующего блока сообщения |

```c
APU_DECLARE ( apr_status_t ) apr_md4_update ( apr_md4_ctx_t * context , const unsigned char * input , apr_size_t inputLen )
```

MD4 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD4, обрабатывая другой блок сообщения и обновляя context.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md4_update(context := input_context; input := input_input; inputLen := input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md4.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L99) · [apr_md4.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L106)


<a id="method-capi_1ab1e4ac11333a53"></a>
## `apr_md5`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `digest` | `unsigned char [ APR_MD5_DIGESTSIZE ]` | Финальный дайджест MD5 |
| `input` | `const void *` | Блок сообщений, который нужно использовать |
| `inputLen` | `apr_size_t` | Длина блока сообщения |

```c
APU_DECLARE ( apr_status_t ) apr_md5 ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , const void * input , apr_size_t inputLen )
```

MD5 за один шаг

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md5(digest := input_digest; input := input_input; inputLen := input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md5.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L122) · [apr_md5.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L128)


<a id="method-capi_1675876de42f295f"></a>
## `apr_md5_encode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `password` | `const char *` | Пароль для кодирования |
| `salt` | `const char *` | Соляная string, используемая для кодирования. |
| `result` | `char *` | string для хранения закодированного пароля. |
| `nbytes` | `apr_size_t` | Размер buffer результатов |

```c
APU_DECLARE ( apr_status_t ) apr_md5_encode ( const char * password , const char * salt , char * result , apr_size_t nbytes )
```

Зашифруйте пароль, используя алгоритм MD5.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md5_encode(password := input_password; salt := input_salt; result := input_result; nbytes := input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md5.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L132) · [apr_md5.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L139)


<a id="method-capi_a44d7ef737ab2cb6"></a>
## `apr_md5_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `digest` | `unsigned char [ APR_MD5_DIGESTSIZE ]` | Финальный дайджест MD5 |
| `context` | `apr_md5_ctx_t *` | Контент MD5 мы дорабатываем. |

```c
APU_DECLARE ( apr_status_t ) apr_md5_final ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , apr_md5_ctx_t * context )
```

Доработка MD5. Завершает операцию дайджеста сообщения MD5, записывая дайджест сообщения и обнуляя context.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md5_final(digest := input_digest; context := input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md5.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L113) · [apr_md5.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L119)


<a id="method-capi_cb9b413e34888401"></a>
## `apr_md5_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_md5_ctx_t *` | context MD5 для инициализации. |

```c
APU_DECLARE ( apr_status_t ) apr_md5_init ( apr_md5_ctx_t * context )
```

MD5 Инициализируйте. Начинает операцию MD5, записывая новый context.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md5_init(context := input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md5.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L87) · [apr_md5.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L91)


<a id="method-capi_234d00a809100534"></a>
## `apr_md5_set_xlate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_md5_ctx_t *` | Содержимое MD5, для которого необходимо настроить перевод. |
| `xlate` | `apr_xlate_t *` | handle перевода, используемый для этого context MD5. |

```c
APU_DECLARE ( apr_status_t ) apr_md5_set_xlate ( apr_md5_ctx_t * context , apr_xlate_t * xlate )
```

Настройка перевода MD5. Предоставляет handle перевода APR, который будет использоваться для перевода содержимого перед вычислением дайджеста.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md5_set_xlate(context := input_context; xlate := input_xlate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md5.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L93) · [apr_md5.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L99)


<a id="method-capi_f3ad172afc5d1165"></a>
## `apr_md5_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_md5_ctx_t *` | Содержимое MD5 для обновления. |
| `input` | `const void *` | следующий блок сообщений для обновления |
| `inputLen` | `apr_size_t` | Длина следующего блока сообщения |

```c
APU_DECLARE ( apr_status_t ) apr_md5_update ( apr_md5_ctx_t * context , const void * input , apr_size_t inputLen )
```

MD5 блокирует операцию обновления. Продолжите операцию дайджеста сообщения MD5, обрабатывая другой блок сообщения и обновляя context.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\md5_update(context := input_context; input := input_input; inputLen := input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md5.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L102) · [apr_md5.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L109)


<a id="method-capi_95b2ceac299340d7"></a>
## `apr_memcache_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `baton` | `char *` | данные для хранения на сервере |
| `data_size` | `const apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время, когда данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Добавляет значение по ключу на сервере

**Результат:** APR_SUCCESS, если ключ был добавлен, APR_EEXIST, если ключ уже существует на сервере.

**Форма вызова:**

```lm2
db\apr_util\memcache_add(mc := input_mc; key := input_key; baton := input_baton; data_size := input_data_size; timeout := input_timeout; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L298) · [apr_memcache.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L309)


<a id="method-capi_dc65b67bace5e8c0"></a>
## `apr_memcache_add_multget_key`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data_pool` | `apr_pool_t *` | пул, из которого создаются хэши и их элементы |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `values` | `apr_hash_t * *` | хеш ключей и значений, к которым будет добавлен этот ключ |

```c
APU_DECLARE ( void ) apr_memcache_add_multget_key ( apr_pool_t * data_pool , const char * key , apr_hash_t * * values )
```

Добавьте ключ в хэш для запроса multiget, если хэш (*значение) равен NULL, он будет создан.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\apr_util\memcache_add_multget_key(data_pool := input_data_pool; key := input_key; values := input_values)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L255) · [apr_memcache.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L263)


<a id="method-capi_92aa75cf9e6612c8"></a>
## `apr_memcache_add_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | Используемый клиентский object memcache |
| `server` | `apr_memcache_server_t *` | Сервер для добавления |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add_server ( apr_memcache_t * mc , apr_memcache_server_t * server )
```

Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

**Native result:** `apr_status_t`.

предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

**Форма вызова:**

```lm2
db\apr_util\memcache_add_server(mc := input_mc; server := input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L164) · [apr_memcache.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L172)


<a id="method-capi_64982c7826ce7213"></a>
## `apr_memcache_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Бассейн для использования |
| `max_servers` | `apr_uint16_t` | максимальное количество серверов |
| `flags` | `apr_uint32_t` | В настоящее время не используется |
| `mc` | `apr_memcache_t * *` | расположение нового клиентского object Memcache |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_create ( apr_pool_t * p , apr_uint16_t max_servers , apr_uint32_t flags , apr_memcache_t * * mc )
```

Создает новый клиентский object memcached.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_create(p := input_p; max_servers := input_max_servers; flags := input_flags; mc := input_mc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L225) · [apr_memcache.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L232)


<a id="method-capi_603189dd797aa704"></a>
## `apr_memcache_decr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `n` | `apr_int32_t` | число, которое нужно уменьшить на |
| `new_value` | `apr_uint32_t *` | новое значение после уменьшения |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_decr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * new_value )
```

Уменьшает значение

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_decr(mc := input_mc; key := input_key; n := input_n; new_value := input_new_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L355) · [apr_memcache.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L362)


<a id="method-capi_7da03f3e2e1c21e3"></a>
## `apr_memcache_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `timeout` | `apr_uint32_t` | время для удаления, чтобы другие клиенты не могли добавить |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_delete ( apr_memcache_t * mc , const char * key , apr_uint32_t timeout )
```

Удаляет ключ с сервера

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_delete(mc := input_mc; key := input_key; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L333) · [apr_memcache.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L339)


<a id="method-capi_77abd9a50fb77688"></a>
## `apr_memcache_disable_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | Используемый клиентский object memcache |
| `ms` | `apr_memcache_server_t *` | Сервер для отключения |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_disable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

Отключить сервер

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_disable_server(mc := input_mc; ms := input_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L196) · [apr_memcache.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L201)


<a id="method-capi_29c17075638c577f"></a>
## `apr_memcache_enable_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | Используемый клиентский object memcache |
| `ms` | `apr_memcache_server_t *` | Сервер для активации |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_enable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

Позволяет снова использовать сервер

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_enable_server(mc := input_mc; ms := input_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L187) · [apr_memcache.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L192)


<a id="method-capi_456f4df0fd1e0324"></a>
## `apr_memcache_find_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | Используемый клиентский object memcache |
| `host` | `const char *` | Имя хоста сервера |
| `port` | `apr_port_t` | Порт сервера |

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server ( apr_memcache_t * mc , const char * host , apr_port_t port )
```

Находит object сервера на основе пары имя хоста/порт.

**Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

**Форма вызова:**

```lm2
db\apr_util\memcache_find_server(mc := input_mc; host := input_host; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L176) · [apr_memcache.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L183)


<a id="method-capi_2b6d3fc64f9f5bce"></a>
## `apr_memcache_find_server_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | Используемый клиентский object memcache |
| `hash` | `const apr_uint32_t` | Хешированное значение ключа |

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash ( apr_memcache_t * mc , const apr_uint32_t hash )
```

Выбирает сервер на основе хеша

**Результат:** сервер, который контролирует указанный хэш

см.: apr_memcache_hash

**Форма вызова:**

```lm2
db\apr_util\memcache_find_server_hash(mc := input_mc; hash := input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L147) · [apr_memcache.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L154)


<a id="method-capi_9d170f44d549ae52"></a>
## `apr_memcache_find_server_hash_default`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `baton` | `void *` | Параметр исходного C-объявления. |
| `mc` | `apr_memcache_t *` | Параметр исходного C-объявления. |
| `hash` | `const apr_uint32_t` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash_default ( void * baton , apr_memcache_t * mc , const apr_uint32_t hash )
```

выбор сервера, совместимого со стандартным клиентом Perl.

**Native result:** `apr_memcache_server_t *`.

**Форма вызова:**

```lm2
db\apr_util\memcache_find_server_hash_default(baton := input_baton; mc := input_mc; hash := input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L157) · [apr_memcache.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L160)


<a id="method-capi_7faa0608d08e93a9"></a>
## `apr_memcache_getp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | клиент для использования |
| `p` | `apr_pool_t *` | Бассейн для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `baton` | `char * *` | местоположение выделенного значения |
| `len` | `apr_size_t *` | длина данных на эстафете |
| `flags` | `apr_uint16_t *` | любые flag, установленные клиентом для этого ключа |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_getp ( apr_memcache_t * mc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

Получает значение с сервера, распределяя значение из p

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_getp(mc := input_mc; p := input_p; key := input_key; baton := input_baton; len := input_len; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L237) · [apr_memcache.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L247)


<a id="method-capi_8c3eacb21d55add6"></a>
## `apr_memcache_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | Используемый клиентский object memcache |
| `data` | `const char *` | Данные, подлежащие хешированию |
| `data_len` | `const apr_size_t` | Длина данных для использования |

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash ( apr_memcache_t * mc , const char * data , const apr_size_t data_len )
```

Создает хэш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами memcached.

**Результат:** crc32 хеш данных

**Форма вызова:**

```lm2
db\apr_util\memcache_hash(mc := input_mc; data := input_data; data_len := input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L121) · [apr_memcache.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L129)


<a id="method-capi_794037e333283ba7"></a>
## `apr_memcache_hash_crc32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `baton` | `void *` | Параметр исходного C-объявления. |
| `data` | `const char *` | Параметр исходного C-объявления. |
| `data_len` | `const apr_size_t` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

Чистый хеш CRC32. Используется некоторыми клиентами.

**Native result:** `apr_uint32_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_hash_crc32(baton := input_baton; data := input_data; data_len := input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L133) · [apr_memcache.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L136)


<a id="method-capi_f9653edc442fba7e"></a>
## `apr_memcache_hash_default`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `baton` | `void *` | Параметр исходного C-объявления. |
| `data` | `const char *` | Параметр исходного C-объявления. |
| `data_len` | `const apr_size_t` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

хэш, совместимый со стандартным клиентом Perl.

**Native result:** `apr_uint32_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_hash_default(baton := input_baton; data := input_data; data_len := input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L140) · [apr_memcache.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L143)


<a id="method-capi_85cb906e34078fa8"></a>
## `apr_memcache_incr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `n` | `apr_int32_t` | число, на которое нужно увеличить |
| `nv` | `apr_uint32_t *` | новое значение после увеличения |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_incr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * nv )
```

Увеличивает значение

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_incr(mc := input_mc; key := input_key; n := input_n; nv := input_nv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L343) · [apr_memcache.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L350)


<a id="method-capi_b2fee75698c739e2"></a>
## `apr_memcache_multgetp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | клиент для использования |
| `temp_pool` | `apr_pool_t *` | Пул, используемый для временных выделений. Может быть очищен внутри этого вызова. |
| `data_pool` | `apr_pool_t *` | Пул, используемый для распределения данных для возвращаемых значений. |
| `values` | `apr_hash_t *` | хэш apr_memcache_value_t, ключевой string, содержит результат вызова multiget. |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_multgetp ( apr_memcache_t * mc , apr_pool_t * temp_pool , apr_pool_t * data_pool , apr_hash_t * values )
```

Получает несколько значений с сервера, распределяя значения из p

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_multgetp(mc := input_mc; temp_pool := input_temp_pool; data_pool := input_data_pool; values := input_values)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L267) · [apr_memcache.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L277)


<a id="method-capi_72ee629275c2064b"></a>
## `apr_memcache_replace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `baton` | `char *` | данные для хранения на сервере |
| `data_size` | `const apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время, когда данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_replace ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Заменяет значение по ключу на сервере

**Результат:** APR_SUCCESS, если ключ был добавлен, APR_EEXIST, если ключ не существовал на сервере.

**Форма вызова:**

```lm2
db\apr_util\memcache_replace(mc := input_mc; key := input_key; baton := input_baton; data_size := input_data_size; timeout := input_timeout; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L316) · [apr_memcache.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L327)


<a id="method-capi_6b395613eb883ed7"></a>
## `apr_memcache_server_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Бассейн для использования |
| `host` | `const char *` | имя хоста сервера |
| `port` | `apr_port_t` | порт сервера |
| `min` | `apr_uint32_t` | минимальное количество клиентских socket для открытия |
| `smax` | `apr_uint32_t` | мягкое максимальное количество клиентских подключений для открытия |
| `max` | `apr_uint32_t` | жесткое максимальное количество клиентских подключений |
| `ttl` | `apr_uint32_t` | время жизни в микросекундах клиентского соединения |
| `ns` | `apr_memcache_server_t * *` | расположение нового object сервера |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_server_create ( apr_pool_t * p , const char * host , apr_port_t port , apr_uint32_t min , apr_uint32_t smax , apr_uint32_t max , apr_uint32_t ttl , apr_memcache_server_t * * ns )
```

Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

**Native result:** `apr_status_t`.

см.: apr_reslist_create

**Форма вызова:**

```lm2
db\apr_util\memcache_server_create(p := input_p; host := input_host; port := input_port; min := input_min; smax := input_smax; max := input_max; ttl := input_ttl; ns := input_ns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L204) · [apr_memcache.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L217)


<a id="method-capi_7c4ba6470f4f3f72"></a>
## `apr_memcache_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mc` | `apr_memcache_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `baton` | `char *` | данные для хранения на сервере |
| `data_size` | `const apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время в секундах, в течение которого данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_set ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Устанавливает значение по ключу на сервере

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_set(mc := input_mc; key := input_key; baton := input_baton; data_size := input_data_size; timeout := input_timeout; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L282) · [apr_memcache.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L291)


<a id="method-capi_8980fbd56ecd6fa2"></a>
## `apr_memcache_stats`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ms` | `apr_memcache_server_t *` | сервер для запроса |
| `p` | `apr_pool_t *` | Пул для выделения ответа из |
| `stats` | `apr_memcache_stats_t * *` | расположение новой structure статистики |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_stats ( apr_memcache_server_t * ms , apr_pool_t * p , apr_memcache_stats_t * * stats )
```

Запросить сервер для получения статистики

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_stats(ms := input_ms; p := input_p; stats := input_stats)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L427) · [apr_memcache.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L433)


<a id="method-capi_04c4c2555bbefdf2"></a>
## `apr_memcache_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ms` | `apr_memcache_server_t *` | сервер для запроса |
| `p` | `apr_pool_t *` | Пул для выделения ответа из |
| `baton` | `char * *` | место для хранения string версии сервера |

```c
APU_DECLARE ( apr_status_t ) apr_memcache_version ( apr_memcache_server_t * ms , apr_pool_t * p , char * * baton )
```

Запросить версию сервера

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\memcache_version(ms := input_ms; p := input_p; baton := input_baton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_memcache.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L367) · [apr_memcache.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L374)


<a id="method-capi_9e37ab8e8043b221"></a>
## `apr_optional_hook_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `szName` | `const char *` | Название крючка |
| `pfn` | `void ( * ) ( void )` | pointer на function, которая будет вызвана |
| `aszPre` | `const char * const *` | array string, заканчивающийся NULL, который называет модули, чьи перехватчики должны предшествовать этому |
| `aszSucc` | `const char * const *` | array string, заканчивающийся NULL, который называет модули, чьи перехватчики должны следовать за этим |
| `nOrder` | `int` | integer, определяющее порядок перед соблюдением aszPre и aszSucc (например, HOOK_MIDDLE) |

```c
APU_DECLARE ( void ) apr_optional_hook_add ( const char * szName , void ( * pfn ) ( void ) , const char * const * aszPre , const char * const * aszSucc , int nOrder )
```

function для реализации макроса APR_OPTIONAL_HOOK

**Native result:** `void`.

см.: APR_OPTIONAL_HOOK

**Форма вызова:**

```lm2
os\apr_util\optional_hook_add(szName := input_szName; pfn := input_pfn; aszPre := input_aszPre; aszSucc := input_aszSucc; nOrder := input_nOrder)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_optional_hooks.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L35) · [apr_optional_hooks.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L48)


<a id="method-capi_46f0e26ed0b5aefd"></a>
## `apr_optional_hook_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `szName` | `const char *` | - имя function |

```c
APU_DECLARE ( apr_array_header_t * ) apr_optional_hook_get ( const char * szName )
```

**Результат:** structure хука для данного хука

**Форма вызова:**

```lm2
os\apr_util\optional_hook_get(szName := input_szName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_optional_hooks.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L69) · [apr_optional_hooks.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L74)


<a id="method-capi_6a8a5d9888e0f0ac"></a>
## `apr_password_validate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `passwd` | `const char *` | Пароль для подтверждения |
| `hash` | `const char *` | Пароль для проверки |

```c
APU_DECLARE ( apr_status_t ) apr_password_validate ( const char * passwd , const char * hash )
```

Проверка хешей, созданных алгоритмами, поддерживаемыми APR: md5, bcrypt и sha1. хеши, созданные с помощью crypt, поддерживаются только на платформах, поддерживающих crypt(3), поэтому не полагайтесь на эту function, если вы не уверены, что ваше приложение будет запускаться только на платформах, которые ее поддерживают. На платформах, которые не поддерживают crypt(3), это возвращается к сравнению string открытого текста.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
hash\apr_util\password_validate(passwd := input_passwd; hash := input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_md5.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L157) · [apr_md5.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L167)


<a id="method-capi_878aec08cbfda9c7"></a>
## `apr_queue_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `queue` | `apr_queue_t * *` | Новая queue |
| `queue_capacity` | `unsigned int` | максимальный размер queue |
| `a` | `apr_pool_t *` | пул для выделения queue из |

```c
APU_DECLARE ( apr_status_t ) apr_queue_create ( apr_queue_t * * queue , unsigned int queue_capacity , apr_pool_t * a )
```

создать queue FIFO

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\queue_create(queue := input_queue; queue_capacity := input_queue_capacity; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_queue.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L49) · [apr_queue.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L55)


<a id="method-capi_ccd478834ba21042"></a>
## `apr_queue_interrupt_all`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `queue` | `apr_queue_t *` | queue |

```c
APU_DECLARE ( apr_status_t ) apr_queue_interrupt_all ( apr_queue_t * queue )
```

прервать все thread, блокирующиеся в этой queue.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\queue_interrupt_all(queue := input_queue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_queue.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L115) · [apr_queue.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L120)


<a id="method-capi_cdbe1f6b87177fbf"></a>
## `apr_queue_pop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `queue` | `apr_queue_t *` | queue |
| `data` | `void * *` | данные |

```c
APU_DECLARE ( apr_status_t ) apr_queue_pop ( apr_queue_t * queue , void * * data )
```

вытащить/получить object из queue, блокируя, если queue уже пуста

**Результат:** APR_EINTR блокировка была прервана (повторите попытку) APR_EOF, если queue была завершена APR_SUCCESS при успешном извлечении

**Форма вызова:**

```lm2
seq\apr_util\queue_pop(queue := input_queue; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_queue.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L70) · [apr_queue.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L79)


<a id="method-capi_1b945eb1c646749e"></a>
## `apr_queue_push`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `queue` | `apr_queue_t *` | queue |
| `data` | `void *` | данные |

```c
APU_DECLARE ( apr_status_t ) apr_queue_push ( apr_queue_t * queue , void * data )
```

отправить/добавить object в queue, блокируя, если queue уже заполнена

**Результат:** APR_EINTR блокировка прервана (попробуйте еще раз) APR_EOF queue прекращена APR_SUCCESS при успешной отправке

**Форма вызова:**

```lm2
seq\apr_util\queue_push(queue := input_queue; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_queue.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L59) · [apr_queue.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L68)


<a id="method-capi_abec617f584ee888"></a>
## `apr_queue_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `queue` | `apr_queue_t *` | queue |

```c
APU_DECLARE ( unsigned int ) apr_queue_size ( apr_queue_t * queue )
```

возвращает размер queue.

**Результат:** размер queue

предупреждение: это не потокобезопасно и предназначено для отчетности/мониторинга queue.

**Форма вызова:**

```lm2
seq\apr_util\queue_size(queue := input_queue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_queue.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L105) · [apr_queue.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L113)


<a id="method-capi_ac23af31f64b6cf7"></a>
## `apr_queue_term`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `queue` | `apr_queue_t *` | queue |

```c
APU_DECLARE ( apr_status_t ) apr_queue_term ( apr_queue_t * queue )
```

завершить queue, отправив прерывание всем блокирующим thread

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\queue_term(queue := input_queue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_queue.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L122) · [apr_queue.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L128)


<a id="method-capi_6a50a9805998f358"></a>
## `apr_queue_trypop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `queue` | `apr_queue_t *` | queue |
| `data` | `void * *` | данные |

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypop ( apr_queue_t * queue , void * * data )
```

вытащить/получить object в queue, немедленно вернувшись, если queue пуста

**Результат:** APR_EINTR операция блокировки была прервана (попробуйте еще раз) APR_EAGAIN queue пуста APR_EOF queue завершена APR_SUCCESS при успешном извлечении

**Форма вызова:**

```lm2
seq\apr_util\queue_trypop(queue := input_queue; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_queue.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L93) · [apr_queue.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L103)


<a id="method-capi_1db793b2cc6401a6"></a>
## `apr_queue_trypush`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `queue` | `apr_queue_t *` | queue |
| `data` | `void *` | данные |

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypush ( apr_queue_t * queue , void * data )
```

нажать/добавить object в queue, немедленно вернувшись, если queue заполнена

**Результат:** APR_EINTR операция блокировки была прервана (попробуйте еще раз) APR_EAGAIN queue заполнена APR_EOF queue завершена APR_SUCCESS при успешном нажатии

**Форма вызова:**

```lm2
seq\apr_util\queue_trypush(queue := input_queue; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_queue.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L81) · [apr_queue.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L91)


<a id="method-capi_02111ffbc879e844"></a>
## `apr_redis_add_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | Используемый клиентский object Redis |
| `server` | `apr_redis_server_t *` | Сервер для добавления |

```c
APU_DECLARE ( apr_status_t ) apr_redis_add_server ( apr_redis_t * rc , apr_redis_server_t * server )
```

Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

**Native result:** `apr_status_t`.

предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_add_server(rc := input_rc; server := input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L176) · [apr_redis.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L184)


<a id="method-capi_d0e1566f5fa06fc1"></a>
## `apr_redis_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Бассейн для использования |
| `max_servers` | `apr_uint16_t` | максимальное количество серверов |
| `flags` | `apr_uint32_t` | В настоящее время не используется |
| `rc` | `apr_redis_t * *` | расположение нового клиентского object Redis |

```c
APU_DECLARE ( apr_status_t ) apr_redis_create ( apr_pool_t * p , apr_uint16_t max_servers , apr_uint32_t flags , apr_redis_t * * rc )
```

Создает новый клиентский object redisd.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_create(p := input_p; max_servers := input_max_servers; flags := input_flags; rc := input_rc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L239) · [apr_redis.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L246)


<a id="method-capi_eaa565f194e81e59"></a>
## `apr_redis_decr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `inc` | `apr_int32_t` | число, которое нужно уменьшить на |
| `new_value` | `apr_uint32_t *` | новое значение после уменьшения |

```c
APU_DECLARE ( apr_status_t ) apr_redis_decr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

Уменьшает значение

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_decr(rc := input_rc; key := input_key; inc := input_inc; new_value := input_new_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L339) · [apr_redis.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L346)


<a id="method-capi_58d75b1a88e7f02f"></a>
## `apr_redis_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `timeout` | `apr_uint32_t` | время для удаления, чтобы другие клиенты не могли добавить |

```c
APU_DECLARE ( apr_status_t ) apr_redis_delete ( apr_redis_t * rc , const char * key , apr_uint32_t timeout )
```

Удаляет ключ с сервера

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_delete(rc := input_rc; key := input_key; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L298) · [apr_redis.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L304)


<a id="method-capi_0a3d190135de4c7e"></a>
## `apr_redis_disable_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | Используемый клиентский object Redis |
| `rs` | `apr_redis_server_t *` | Сервер для отключения |

```c
APU_DECLARE ( apr_status_t ) apr_redis_disable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

Отключить сервер

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_disable_server(rc := input_rc; rs := input_rs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L208) · [apr_redis.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L213)


<a id="method-capi_adb2913a005881ce"></a>
## `apr_redis_enable_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | Используемый клиентский object Redis |
| `rs` | `apr_redis_server_t *` | Сервер для активации |

```c
APU_DECLARE ( apr_status_t ) apr_redis_enable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

Позволяет снова использовать сервер

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_enable_server(rc := input_rc; rs := input_rs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L199) · [apr_redis.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L204)


<a id="method-capi_6c9ccb4c518c0e89"></a>
## `apr_redis_find_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | Используемый клиентский object Redis |
| `host` | `const char *` | Имя хоста сервера |
| `port` | `apr_port_t` | Порт сервера |

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server ( apr_redis_t * rc , const char * host , apr_port_t port )
```

Находит object сервера на основе пары имя хоста/порт.

**Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_find_server(rc := input_rc; host := input_host; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L188) · [apr_redis.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L195)


<a id="method-capi_0ea96f1bf90f2e84"></a>
## `apr_redis_find_server_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | Используемый клиентский object Redis |
| `hash` | `const apr_uint32_t` | Хешированное значение ключа |

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash ( apr_redis_t * rc , const apr_uint32_t hash )
```

Выбирает сервер на основе хеша

**Результат:** сервер, который контролирует указанный хэш

см.: apr_redis_hash

**Форма вызова:**

```lm2
db\redis\apr_util\redis_find_server_hash(rc := input_rc; hash := input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L159) · [apr_redis.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L166)


<a id="method-capi_a13472fb8435ba91"></a>
## `apr_redis_find_server_hash_default`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `baton` | `void *` | Параметр исходного C-объявления. |
| `rc` | `apr_redis_t *` | Параметр исходного C-объявления. |
| `hash` | `const apr_uint32_t` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash_default ( void * baton , apr_redis_t * rc , const apr_uint32_t hash )
```

выбор сервера, совместимого со стандартным клиентом Perl.

**Native result:** `apr_redis_server_t *`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_find_server_hash_default(baton := input_baton; rc := input_rc; hash := input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L169) · [apr_redis.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L172)


<a id="method-capi_f21095fc223f0872"></a>
## `apr_redis_getp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | клиент для использования |
| `p` | `apr_pool_t *` | Бассейн для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `baton` | `char * *` | местоположение выделенного значения |
| `len` | `apr_size_t *` | длина данных на эстафете |
| `flags` | `apr_uint16_t *` | любые flag, установленные клиентом для этого ключа |

```c
APU_DECLARE ( apr_status_t ) apr_redis_getp ( apr_redis_t * rc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

Получает значение с сервера, распределяя значение из p

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_getp(rc := input_rc; p := input_p; key := input_key; baton := input_baton; len := input_len; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L251) · [apr_redis.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L261)


<a id="method-capi_b24fb25c54aac5c7"></a>
## `apr_redis_hash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | Используемый клиентский object Redis |
| `data` | `const char *` | Данные, подлежащие хешированию |
| `data_len` | `const apr_size_t` | Длина данных для использования |

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash ( apr_redis_t * rc , const char * data , const apr_size_t data_len )
```

Создает хеш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами Redisd.

**Результат:** crc32 хеш данных

**Форма вызова:**

```lm2
db\redis\apr_util\redis_hash(rc := input_rc; data := input_data; data_len := input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L133) · [apr_redis.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L141)


<a id="method-capi_4505ddcc0ec4daa8"></a>
## `apr_redis_hash_crc32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `baton` | `void *` | Параметр исходного C-объявления. |
| `data` | `const char *` | Параметр исходного C-объявления. |
| `data_len` | `const apr_size_t` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

Чистый хеш CRC32. Используется некоторыми клиентами.

**Native result:** `apr_uint32_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_hash_crc32(baton := input_baton; data := input_data; data_len := input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L145) · [apr_redis.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L148)


<a id="method-capi_960531d96badc468"></a>
## `apr_redis_hash_default`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `baton` | `void *` | Параметр исходного C-объявления. |
| `data` | `const char *` | Параметр исходного C-объявления. |
| `data_len` | `const apr_size_t` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

хэш, совместимый со стандартным клиентом Perl.

**Native result:** `apr_uint32_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_hash_default(baton := input_baton; data := input_data; data_len := input_data_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L152) · [apr_redis.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L155)


<a id="method-capi_ef8ec22de442f1ba"></a>
## `apr_redis_incr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `inc` | `apr_int32_t` | число, на которое нужно увеличить |
| `new_value` | `apr_uint32_t *` | новое значение после увеличения |

```c
APU_DECLARE ( apr_status_t ) apr_redis_incr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

Увеличивает значение

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_incr(rc := input_rc; key := input_key; inc := input_inc; new_value := input_new_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L328) · [apr_redis.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L335)


<a id="method-capi_38172d803dec10d1"></a>
## `apr_redis_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rs` | `apr_redis_server_t *` | сервер для запроса |
| `p` | `apr_pool_t *` | Пул для выделения ответа из |
| `baton` | `char * *` | место для хранения string ответа сервера INFO |

```c
APU_DECLARE ( apr_status_t ) apr_redis_info ( apr_redis_server_t * rs , apr_pool_t * p , char * * baton )
```

Запросить INFO сервера

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_info(rs := input_rs; p := input_p; baton := input_baton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L318) · [apr_redis.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L324)


<a id="method-capi_b6263fa623c9a745"></a>
## `apr_redis_multgetp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | клиент для использования |
| `temp_pool` | `apr_pool_t *` | Пул, используемый для временных выделений. Может быть очищен внутри этого вызова. |
| `data_pool` | `apr_pool_t *` | Пул, используемый для распределения данных для возвращаемых значений. |
| `values` | `apr_hash_t *` | хэш apr_redis_value_t, ключевой string, содержит результат вызова multiget. |

```c
APU_DECLARE ( apr_status_t ) apr_redis_multgetp ( apr_redis_t * rc , apr_pool_t * temp_pool , apr_pool_t * data_pool , apr_hash_t * values )
```

Получает несколько значений с сервера, распределяя значения из p

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_multgetp(rc := input_rc; temp_pool := input_temp_pool; data_pool := input_data_pool; values := input_values)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L358) · [apr_redis.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L368)


<a id="method-capi_11ab2d4c063bdbd4"></a>
## `apr_redis_ping`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rs` | `apr_redis_server_t *` | Сервер для проверки связи |

```c
APU_DECLARE ( apr_status_t ) apr_redis_ping ( apr_redis_server_t * rs )
```

Пингует сервер

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_ping(rs := input_rs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L352) · [apr_redis.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L356)


<a id="method-capi_412f78c8ad3acb3e"></a>
## `apr_redis_server_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Бассейн для использования |
| `host` | `const char *` | имя хоста сервера |
| `port` | `apr_port_t` | порт сервера |
| `min` | `apr_uint32_t` | минимальное количество клиентских socket для открытия |
| `smax` | `apr_uint32_t` | мягкое максимальное количество клиентских подключений для открытия |
| `max` | `apr_uint32_t` | жесткое максимальное количество клиентских подключений |
| `ttl` | `apr_uint32_t` | время жизни в микросекундах клиентского соединения |
| `rwto` | `apr_uint32_t` | значение timeout чтения/записи в секундах клиентского соединения |
| `ns` | `apr_redis_server_t * *` | расположение нового object сервера |

```c
APU_DECLARE ( apr_status_t ) apr_redis_server_create ( apr_pool_t * p , const char * host , apr_port_t port , apr_uint32_t min , apr_uint32_t smax , apr_uint32_t max , apr_uint32_t ttl , apr_uint32_t rwto , apr_redis_server_t * * ns )
```

Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

**Native result:** `apr_status_t`.

см.: apr_reslist_create

**Форма вызова:**

```lm2
db\redis\apr_util\redis_server_create(p := input_p; host := input_host; port := input_port; min := input_min; smax := input_smax; max := input_max; ttl := input_ttl; rwto := input_rwto; ns := input_ns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L216) · [apr_redis.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L230)


<a id="method-capi_80c8ecce28d0e018"></a>
## `apr_redis_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `baton` | `char *` | данные для хранения на сервере |
| `data_size` | `const apr_size_t` | длина данных на эстафете |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

```c
APU_DECLARE ( apr_status_t ) apr_redis_set ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint16_t flags )
```

Устанавливает значение по ключу на сервере

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_set(rc := input_rc; key := input_key; baton := input_baton; data_size := input_data_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L268) · [apr_redis.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L276)


<a id="method-capi_0a2ec092cfb05510"></a>
## `apr_redis_setex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rc` | `apr_redis_t *` | клиент для использования |
| `key` | `const char *` | string с нулевым завершением, содержащая ключ |
| `baton` | `char *` | данные для хранения на сервере |
| `data_size` | `const apr_size_t` | длина данных на эстафете |
| `timeout` | `apr_uint32_t` | время в секундах, в течение которого данные будут жить на сервере |
| `flags` | `apr_uint16_t` | любые flag, установленные клиентом для этого ключа |

```c
APU_DECLARE ( apr_status_t ) apr_redis_setex ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Устанавливает значение по ключу на сервере

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_setex(rc := input_rc; key := input_key; baton := input_baton; data_size := input_data_size; timeout := input_timeout; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L282) · [apr_redis.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L291)


<a id="method-capi_583fa44a8e49f382"></a>
## `apr_redis_stats`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rs` | `apr_redis_server_t *` | сервер для запроса |
| `p` | `apr_pool_t *` | Пул для выделения ответа из |
| `stats` | `apr_redis_stats_t * *` | расположение новой structure статистики |

```c
APU_DECLARE ( apr_status_t ) apr_redis_stats ( apr_redis_server_t * rs , apr_pool_t * p , apr_redis_stats_t * * stats )
```

Запросить сервер для получения статистики

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_stats(rs := input_rs; p := input_p; stats := input_stats)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L443) · [apr_redis.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L449)


<a id="method-capi_1dba297c8f4325cd"></a>
## `apr_redis_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rs` | `apr_redis_server_t *` | сервер для запроса |
| `p` | `apr_pool_t *` | Пул для выделения ответа из |
| `baton` | `char * *` | место для хранения string версии сервера |

```c
APU_DECLARE ( apr_status_t ) apr_redis_version ( apr_redis_server_t * rs , apr_pool_t * p , char * * baton )
```

Запросить версию сервера

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\redis\apr_util\redis_version(rs := input_rs; p := input_p; baton := input_baton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_redis.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L308) · [apr_redis.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L314)


<a id="method-capi_7721f189dbafa6bc"></a>
## `apr_reslist_acquire`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t *` | Список ресурсов. |
| `resource` | `void * *` | Адрес, по которому будет храниться pointer на ресурс. |

```c
APU_DECLARE ( apr_status_t ) apr_reslist_acquire ( apr_reslist_t * reslist , void * * resource )
```

Извлеките ресурс из списка, при необходимости создав новый. Если мы достигли максимального количества ресурсов, мы заблокируем их до тех пор, пока один из них не станет доступным.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_acquire(reslist := input_reslist; resource := input_resource)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L110) · [apr_reslist.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L118)


<a id="method-capi_4d40a2e59ee3ad70"></a>
## `apr_reslist_acquired_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t *` | Список ресурсов. |

```c
APU_DECLARE ( apr_uint32_t ) apr_reslist_acquired_count ( apr_reslist_t * reslist )
```

Возвращает количество невыплаченных ресурсов.

**Native result:** `apr_uint32_t`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_acquired_count(reslist := input_reslist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L138) · [apr_reslist.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L142)


<a id="method-capi_0c984ed69b916d02"></a>
## `apr_reslist_cleanup_order_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t *` | Список ресурсов. |
| `mode` | `apr_uint32_t` | Режим порядка очистки  APR_RESLIST_CLEANUP_DEFAULT порядок очистки пула по умолчанию APR_RESLIST_CLEANUP_FIRST использовать предварительную очистку пула |

```c
APU_DECLARE ( void ) apr_reslist_cleanup_order_set ( apr_reslist_t * reslist , apr_uint32_t mode )
```

Установите порядок очистки списка переписок. Если используется APR_RESLIST_CLEANUP_FIRST, деструкторы будут вызываться перед уничтожением дочерних пулов пула, использованного для создания списка ресурсов. Это позволяет явно уничтожать дочерние пулы внутри деструкторов reslist.

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_cleanup_order_set(reslist := input_reslist; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L161) · [apr_reslist.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L174)


<a id="method-capi_ae5ebb2e4509d7b5"></a>
## `apr_reslist_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t * *` | Адрес, по которому будет храниться pointer на новый список ресурсов. |
| `min` | `int` | Допускается минимальное количество доступных ресурсов. Zero создает новые ресурсы только тогда, когда это необходимо. |
| `smax` | `int` | Ресурсы будут уничтожены во время обслуживания списка ресурсов, чтобы соответствовать этому максимальному ограничению, по мере истечения срока их действия (достижения срока жизни). |
| `hmax` | `int` | Абсолютный максимальный предел общего количества ресурсов. |
| `ttl` | `apr_interval_time_t` | Если ненулевое значение, задает максимальное время в микросекундах, в течение которого неиспользуемый ресурс действителен.  Любой ресурс, превысивший это время, будет уничтожен либо при обнаружении apr_reslist_acquire(), либо во время обслуживания пересписка. |
| `con` | `apr_reslist_constructor` | Подпрограмма-конструктор, вызываемая для создания нового ресурса. |
| `de` | `apr_reslist_destructor` | Процедура деструктора, вызываемая для уничтожения ресурса с истекшим сроком действия. |
| `params` | `void *` | Передано конструктору и деконструктору |
| `pool` | `apr_pool_t *` | Пул, из которого будет создан этот список ресурсов. Также тот же пул, который передается в процедуры конструктора и деструктора. |

```c
APU_DECLARE ( apr_status_t ) apr_reslist_create ( apr_reslist_t * * reslist , int min , int smax , int hmax , apr_interval_time_t ttl , apr_reslist_constructor con , apr_reslist_destructor de , void * params , apr_pool_t * pool )
```

Создайте новый список ресурсов со следующими parameter: Если APR был скомпилирован без поддержки thread, hmax будет автоматически установлен на 1, а значения min и smax будут принудительно установлены на 1 для любого ненулевого значения.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_create(reslist := input_reslist; min := input_min; smax := input_smax; hmax := input_hmax; ttl := input_ttl; con := input_con; de := input_de; params := input_params; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L66) · [apr_reslist.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L89)


<a id="method-capi_d49dd64f5abbecab"></a>
## `apr_reslist_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t *` | Сопротивление, которое нужно уничтожить |

```c
APU_DECLARE ( apr_status_t ) apr_reslist_destroy ( apr_reslist_t * reslist )
```

Уничтожить данный список ресурсов и все ресурсы, контролируемые этим списком. FIXME: Следует ли блокировать до тех пор, пока не станут доступны все ресурсы, или, может быть, просто уничтожить все свободные, или, может быть, уничтожить их, даже если они могут использоваться чем-то другим? В настоящее время она будет прервана, если есть ресурсы, которые не были освобождены, поэтому предполагается, что все ресурсы были добавлены в список до вызова этой function.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_destroy(reslist := input_reslist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L97) · [apr_reslist.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L108)


<a id="method-capi_6a292ae0fc583572"></a>
## `apr_reslist_invalidate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t *` | Список ресурсов. |
| `resource` | `void *` | Ресурс, который следует признать недействительным. |

```c
APU_DECLARE ( apr_status_t ) apr_reslist_invalidate ( apr_reslist_t * reslist , void * resource )
```

Сделайте недействительным ресурс в пуле – например. соединение с базой данных, которое возвращает ошибку "lost connection" и не может быть восстановлено. Используйте это вместо apr_reslist_release, если ресурс плохой.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_invalidate(reslist := input_reslist; resource := input_resource)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L144) · [apr_reslist.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L151)


<a id="method-capi_07e13cec6174dec1"></a>
## `apr_reslist_maintain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t *` | Список ресурсов. |

```c
APU_DECLARE ( apr_status_t ) apr_reslist_maintain ( apr_reslist_t * reslist )
```

Выполните плановое обслуживание списка ресурсов. Этот вызов может создать экземпляр новых ресурсов или истечь срок действия старых ресурсов.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_maintain(reslist := input_reslist)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L154) · [apr_reslist.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L159)


<a id="method-capi_0c913bd736cb83e6"></a>
## `apr_reslist_release`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t *` | Список ресурсов. |
| `resource` | `void *` | Ресурс для возврата в список. |

```c
APU_DECLARE ( apr_status_t ) apr_reslist_release ( apr_reslist_t * reslist , void * resource )
```

Верните ресурс обратно в список доступных ресурсов.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_release(reslist := input_reslist; resource := input_resource)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L121) · [apr_reslist.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L126)


<a id="method-capi_5fe60ccf3a413a16"></a>
## `apr_reslist_timeout_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reslist` | `apr_reslist_t *` | Список ресурсов. |
| `timeout` | `apr_interval_time_t` | timeout ожидания. Ноль ждет вечно. |

```c
APU_DECLARE ( void ) apr_reslist_timeout_set ( apr_reslist_t * reslist , apr_interval_time_t timeout )
```

Установите timeout, в течение которого сбор будет ждать свободного ресурса при превышении максимального количества ресурсов.

**Native result:** `void`.

**Форма вызова:**

```lm2
seq\apr_util\reslist_timeout_set(reslist := input_reslist; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_reslist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L129) · [apr_reslist.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L135)


<a id="method-capi_1c80865e12352976"></a>
## `apr_rmm_addr_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t *` | Перемещаемый блок memory |
| `entity` | `apr_rmm_off_t` | memory allocation для освобождения |

```c
APU_DECLARE ( void * ) apr_rmm_addr_get ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

Получить физический адрес перемещаемого выделения memory.

**Результат:** адрес Адрес, выровненный по APR_ALIGN_DEFAULT.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_addr_get(rmm := input_rmm; entity := input_entity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L111) · [apr_rmm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L117)


<a id="method-capi_e3e9a267d77b5f92"></a>
## `apr_rmm_attach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t * *` | Перемещаемый блок memory |
| `lock` | `apr_anylock_t *` | apr_anylock_t соответствующего type замка. |
| `membuf` | `void *` | Блок перемещаемой memory уже под управлением |
| `cont` | `apr_pool_t *` | Пул для локального хранения и управления. |

```c
APU_DECLARE ( apr_status_t ) apr_rmm_attach ( apr_rmm_t * * rmm , apr_anylock_t * lock , void * membuf , apr_pool_t * cont )
```

Подключитесь к перемещаемому блоку memory, уже управляемому apr_rmm API..

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_attach(rmm := input_rmm; lock := input_lock; membuf := input_membuf; cont := input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L66) · [apr_rmm.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L73)


<a id="method-capi_550e422b805d0719"></a>
## `apr_rmm_calloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t *` | Перемещаемый блок memory |
| `reqsize` | `apr_size_t` | Сколько memory выделить |

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_calloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

Выделите memory из блока перемещаемой memory и инициализируйте ее нулем.

**Native result:** `apr_rmm_off_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_calloc(rmm := input_rmm; reqsize := input_reqsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L97) · [apr_rmm.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L102)


<a id="method-capi_4eee75ff7cdc2c0b"></a>
## `apr_rmm_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t *` | Перемещаемый блок memory для уничтожения |

```c
APU_DECLARE ( apr_status_t ) apr_rmm_destroy ( apr_rmm_t * rmm )
```

Уничтожить управляемый блок memory.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_destroy(rmm := input_rmm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L60) · [apr_rmm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L64)


<a id="method-capi_648e56c36331dad3"></a>
## `apr_rmm_detach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t *` | Перемещаемый блок memory, от которого можно отсоединиться. |

```c
APU_DECLARE ( apr_status_t ) apr_rmm_detach ( apr_rmm_t * rmm )
```

Отсоединиться от управляемого блока memory.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_detach(rmm := input_rmm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L76) · [apr_rmm.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L80)


<a id="method-capi_36ebf50e001f6120"></a>
## `apr_rmm_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t *` | Перемещаемый блок memory |
| `entity` | `apr_rmm_off_t` | memory allocation для освобождения |

```c
APU_DECLARE ( apr_status_t ) apr_rmm_free ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

Бесплатное распределение возвращается apr_rmm_malloc или apr_rmm_calloc.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_free(rmm := input_rmm; entity := input_entity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L104) · [apr_rmm.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L109)


<a id="method-capi_b15de209146a276e"></a>
## `apr_rmm_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t * *` | Перемещаемый блок memory |
| `lock` | `apr_anylock_t *` | apr_anylock_t соответствующего type замка или NULL, если lock не требуется. |
| `membuf` | `void *` | Блок перемещаемой memory, которым нужно управлять. |
| `memsize` | `apr_size_t` | Размер перемещаемого блока memory, которым нужно управлять. |
| `cont` | `apr_pool_t *` | Пул для локального хранения и управления. |

```c
APU_DECLARE ( apr_status_t ) apr_rmm_init ( apr_rmm_t * * rmm , apr_anylock_t * lock , void * membuf , apr_size_t memsize , apr_pool_t * cont )
```

Инициализируйте перемещаемый блок memory, который будет управляться apr_rmm API. . Оба @param membuf и @param memsize должны быть выровнены (например, с помощью APR_ALIGN_DEFAULT).

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_init(rmm := input_rmm; lock := input_lock; membuf := input_membuf; memsize := input_memsize; cont := input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L45) · [apr_rmm.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L56)


<a id="method-capi_79be1dcd7b38e37c"></a>
## `apr_rmm_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t *` | Перемещаемый блок memory |
| `reqsize` | `apr_size_t` | Сколько memory выделить |

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_malloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

Выделить memory из блока перемещаемой memory.

**Native result:** `apr_rmm_off_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_malloc(rmm := input_rmm; reqsize := input_reqsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L82) · [apr_rmm.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L87)


<a id="method-capi_c25aa7678e28dd85"></a>
## `apr_rmm_offset_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t *` | Перемещаемый блок memory |
| `entity` | `void *` | Физический адрес для преобразования в offset |

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_offset_get ( apr_rmm_t * rmm , void * entity )
```

Вычислить offset перемещаемого выделения memory

**Native result:** `apr_rmm_off_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_offset_get(rmm := input_rmm; entity := input_entity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L119) · [apr_rmm.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L124)


<a id="method-capi_eba4e2407d9643f6"></a>
## `apr_rmm_overhead_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Желаемое количество регионов alloc/calloc |

```c
APU_DECLARE ( apr_size_t ) apr_rmm_overhead_get ( int n )
```

Вычислите необходимое перераспределение memory, необходимое для размещения n выделенных мест.

**Native result:** `apr_size_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_overhead_get(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L126) · [apr_rmm.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L130)


<a id="method-capi_d0a88c3024ebeec0"></a>
## `apr_rmm_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rmm` | `apr_rmm_t *` | Перемещаемый блок memory |
| `entity` | `void *` | memory allocation для перераспределения |
| `reqsize` | `apr_size_t` | Новый размер |

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_realloc ( apr_rmm_t * rmm , void * entity , apr_size_t reqsize )
```

Перераспределить memory из блока перемещаемой memory.

**Native result:** `apr_rmm_off_t`.

**Форма вызова:**

```lm2
os\memory\apr_util\rmm_realloc(rmm := input_rmm; entity := input_entity; reqsize := input_reqsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_rmm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L89) · [apr_rmm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L95)


<a id="method-capi_b3631c9a235488a1"></a>
## `apr_sdbm_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных, которую нужно закрыть |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_close ( apr_sdbm_t * db )
```

Закройте файл sdbm, ранее открытый apr_sdbm_open.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_close(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L90) · [apr_sdbm.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L94)


<a id="method-capi_51e17f8493138e3d"></a>
## `apr_sdbm_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных |
| `key` | `const apr_sdbm_datum_t` | Ключевые данные record, которую нужно удалить |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_delete ( apr_sdbm_t * db , const apr_sdbm_datum_t key )
```

Удаление значения record sdbm по ключу Удаление несуществующей record не является ошибкой.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_delete(db := input_db; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L143) · [apr_sdbm.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L149)


<a id="method-capi_03c75b7017e169b0"></a>
## `apr_sdbm_fetch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных |
| `value` | `apr_sdbm_datum_t *` | Данные значения, полученные для этой record |
| `key` | `apr_sdbm_datum_t` | Ключевые данные для поиска этой record |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_fetch ( apr_sdbm_t * db , apr_sdbm_datum_t * value , apr_sdbm_datum_t key )
```

Получить значение record sdbm по ключу

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_fetch(db := input_db; value := input_value; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L119) · [apr_sdbm.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L125)


<a id="method-capi_95d188689366ea65"></a>
## `apr_sdbm_firstkey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных |
| `key` | `apr_sdbm_datum_t *` | Ключевые данные первой record |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_firstkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

Получить первый ключ record из базы данных. Возвращенные ключи не упорядочены. Чтобы просмотреть список ключей для sdbm, открытого с помощью APR_SHARELOCK, вызывающая сторона должна использовать apr_sdbm_lock до получения первой record и удерживать lock до последнего вызова apr_sdbm_nextkey.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_firstkey(db := input_db; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L152) · [apr_sdbm.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L161)


<a id="method-capi_1a689573b3ef2860"></a>
## `apr_sdbm_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных для lock |
| `type` | `int` | type замка  APR_FLOCK_SHARED APR_FLOCK_EXCLUSIVE |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_lock ( apr_sdbm_t * db , int type )
```

lock базы данных sdbm для одновременного выполнения нескольких операций. Вызовы apr_sdbm_lock могут быть вложенными. Все function apr_sdbm выполняют неявную lock. Поскольку lock APR_FLOCK_SHARED нельзя перенести переносимо на lock APR_FLOCK_EXCLUSIVE, вызовы apr_sdbm_store и apr_sdbm_delete завершатся неудачно, если lock APR_FLOCK_SHARED удерживается. Вызов apr_sdbm_lock требует, чтобы база данных была открыта со значением режима APR_SHARELOCK.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_lock(db := input_db; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L96) · [apr_sdbm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L111)


<a id="method-capi_9d0f48b2143b074c"></a>
## `apr_sdbm_nextkey`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных |
| `key` | `apr_sdbm_datum_t *` | Ключевые данные следующей record |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_nextkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

Получить следующий ключ record из sdbm

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_nextkey(db := input_db; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L163) · [apr_sdbm.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L168)


<a id="method-capi_6bb49cc1a685f934"></a>
## `apr_sdbm_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t * *` | Недавно открытая база данных |
| `name` | `const char *` | Файл sdbm, который нужно открыть |
| `mode` | `apr_int32_t` | Значения flag (flag APR_READ и APR_BINARY являются неявными)  APR_WRITE открыть для доступа read-write APR_CREATE создать sdbm, если он не существует APR_TRUNCATE очистить содержимое sdbm APR_EXCL не удалось для APR_CREATE, если файл существует APR_DELONCLOSE удалить sdbm при закрытии APR_SHARELOCK поддерживает блокировку процесса/машины |
| `perms` | `apr_fileperms_t` | Разрешения, к которым можно применить, если они созданы |
| `p` | `apr_pool_t *` | Пул, который будет использоваться при создании sdbm |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_open ( apr_sdbm_t * * db , const char * name , apr_int32_t mode , apr_fileperms_t perms , apr_pool_t * p )
```

Откройте базу данных sdbm по имени файла. Имя sdbm не является настоящим именем файла, поскольку sdbm добавляет суффиксы для отдельных файлов данных и индексных файлов.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_open(db := input_db; name := input_name; mode := input_mode; perms := input_perms; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L68) · [apr_sdbm.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L86)


<a id="method-capi_abf2b51056f12322"></a>
## `apr_sdbm_rdonly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных для тестирования |

```c
APU_DECLARE ( int ) apr_sdbm_rdonly ( apr_sdbm_t * db )
```

Возвращает true, если база данных sdbm открыта для доступа read-only.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_rdonly(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L170) · [apr_sdbm.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L174)


<a id="method-capi_eef53e8a725c1929"></a>
## `apr_sdbm_store`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных |
| `key` | `apr_sdbm_datum_t` | Ключевые данные для хранения этой record |
| `value` | `apr_sdbm_datum_t` | Значение, которое нужно сохранить в этой record. |
| `opt` | `int` | method, используемый для хранения record  APR_SDBM_INSERT возвращает ошибку, если record существует. APR_SDBM_REPLACE перезаписывает любую существующую record для ключа. |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_store ( apr_sdbm_t * db , apr_sdbm_datum_t key , apr_sdbm_datum_t value , int opt )
```

Сохраните значение record sdbm по ключу

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_store(db := input_db; key := input_key; value := input_value; opt := input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L129) · [apr_sdbm.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L140)


<a id="method-capi_a72d9ada74410c64"></a>
## `apr_sdbm_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `db` | `apr_sdbm_t *` | База данных для разблокировки |

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_unlock ( apr_sdbm_t * db )
```

Снимите lock sdbm, ранее полученную apr_sdbm_lock.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
db\apr_util\sdbm_unlock(db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sdbm.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L113) · [apr_sdbm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L117)


<a id="method-capi_2aaf8354e842b63b"></a>
## `apr_sha1_base64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `clear` | `const char *` | Открытый пароль |
| `len` | `int` | Длина открытого текста пароля |
| `out` | `char *` | Зашифрованный/закодированный пароль |

```c
APU_DECLARE ( void ) apr_sha1_base64 ( const char * clear , int len , char * out )
```

Предоставьте средство SHA1 для шифрования/кодирования пароля в виде открытого текста таким образом, чтобы файл паролей был совместим с теми, которые обычно используются в установках Netscape Web и ldap.

**Native result:** `void`.

Примечание. Поддержка SHA1 полезна для целей миграции, но она менее безопасна, чем format пароля Apache, поскольку format пароля Apache (MD5) использует случайную соль из восьми символов для генерации одного из многих возможных хэшей для одного и того же пароля.  Netscape использует простой SHA1 без соли, поэтому один и тот же пароль всегда будет генерировать один и тот же хэш, что упрощает взлом, поскольку пространство поиска меньше.

**Форма вызова:**

```lm2
hash\apr_util\sha1_base64(clear := input_clear; len := input_len; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sha1.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L67) · [apr_sha1.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L82)


<a id="method-capi_b728ed9a844c0ca4"></a>
## `apr_sha1_final`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `digest` | `unsigned char [ APR_SHA1_DIGESTSIZE ]` | output buffer, в котором будет храниться дайджест |
| `context` | `apr_sha1_ctx_t *` | context для завершения |

```c
APU_DECLARE ( void ) apr_sha1_final ( unsigned char digest [ APR_SHA1_DIGESTSIZE ] , apr_sha1_ctx_t * context )
```

Завершить расчет дайджеста SHA.

**Native result:** `void`.

**Форма вызова:**

```lm2
hash\apr_util\sha1_final(digest := input_digest; context := input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sha1.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L109) · [apr_sha1.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L114)


<a id="method-capi_9c1da02650e06b80"></a>
## `apr_sha1_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_sha1_ctx_t *` | context SHA для инициализации. |

```c
APU_DECLARE ( void ) apr_sha1_init ( apr_sha1_ctx_t * context )
```

Инициализируйте дайджест SHA.

**Native result:** `void`.

**Форма вызова:**

```lm2
hash\apr_util\sha1_init(context := input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sha1.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L84) · [apr_sha1.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L88)


<a id="method-capi_f2de77e29514fb87"></a>
## `apr_sha1_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_sha1_ctx_t *` | context SHA1 для обновления. |
| `input` | `const char *` | buffer, добавляемый в дайджест SHA. |
| `inputLen` | `unsigned int` | Длина input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update ( apr_sha1_ctx_t * context , const char * input , unsigned int inputLen )
```

Обновите дайджест SHA.

**Native result:** `void`.

**Форма вызова:**

```lm2
hash\apr_util\sha1_update(context := input_context; input := input_input; inputLen := input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sha1.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L90) · [apr_sha1.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L96)


<a id="method-capi_f73327a5e4540cbf"></a>
## `apr_sha1_update_binary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `context` | `apr_sha1_ctx_t *` | context SHA1 для обновления. |
| `input` | `const unsigned char *` | buffer, добавляемый в дайджест SHA. |
| `inputLen` | `unsigned int` | Длина input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update_binary ( apr_sha1_ctx_t * context , const unsigned char * input , unsigned int inputLen )
```

Обновите дайджест SHA двоичными данными.

**Native result:** `void`.

**Форма вызова:**

```lm2
hash\apr_util\sha1_update_binary(context := input_context; input := input_input; inputLen := input_inputLen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_sha1.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L99) · [apr_sha1.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L105)


<a id="method-capi_f68c5b92d62ea62e"></a>
## `apr_siphash`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const unsigned char [ APR_SIPHASH_KSIZE ]` | secret key |
| `c` | `unsigned int` | Количество раундов сжатия |
| `d` | `unsigned int` | Количество раундов финализации |

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хэш сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова:**

```lm2
hash\apr_util\siphash(src := input_src; len := input_len; key := input_key; c := input_c; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_siphash.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L60) · [apr_siphash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L70)


<a id="method-capi_8188a964af2c756b"></a>
## `apr_siphash24`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Сообщение для хеширования |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const unsigned char [ APR_SIPHASH_KSIZE ]` | secret key |

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash24 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова:**

```lm2
hash\apr_util\siphash24(src := input_src; len := input_len; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_siphash.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L92) · [apr_siphash.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L100)


<a id="method-capi_f7bcfdebf05b8cca"></a>
## `apr_siphash24_auth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ APR_SIPHASH_DSIZE ]` | output buffer (или MAC) |
| `src` | `const void *` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const unsigned char [ APR_SIPHASH_KSIZE ]` | secret key |

```c
APU_DECLARE ( void ) apr_siphash24_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Вычисляет SipHash-2-4, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова:**

```lm2
hash\apr_util\siphash24_auth(out := input_out; src := input_src; len := input_len; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_siphash.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L103) · [apr_siphash.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L114)


<a id="method-capi_5a5eeb223edae854"></a>
## `apr_siphash48`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const void *` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const unsigned char [ APR_SIPHASH_KSIZE ]` | secret key |

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash48 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE).

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова:**

```lm2
hash\apr_util\siphash48(src := input_src; len := input_len; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_siphash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L118) · [apr_siphash.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L126)


<a id="method-capi_806be4195b2a6f08"></a>
## `apr_siphash48_auth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ APR_SIPHASH_DSIZE ]` | output buffer (или MAC) |
| `src` | `const void *` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const unsigned char [ APR_SIPHASH_KSIZE ]` | secret key |

```c
APU_DECLARE ( void ) apr_siphash48_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Вычисляет SipHash-4-8, , создавая 64-битный (APR_SIPHASH_DSIZE) хэш из сообщения и 128-битный secret key (APR_SIPHASH_KSIZE) в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова:**

```lm2
hash\apr_util\siphash48_auth(out := input_out; src := input_src; len := input_len; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_siphash.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L129) · [apr_siphash.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L140)


<a id="method-capi_e9ac09439bcd11b0"></a>
## `apr_siphash_auth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `unsigned char [ APR_SIPHASH_DSIZE ]` | output buffer (или MAC) |
| `src` | `const void *` | Сообщение |
| `len` | `apr_size_t` | Длина сообщения |
| `key` | `const unsigned char [ APR_SIPHASH_KSIZE ]` | secret key |
| `c` | `unsigned int` | Количество раундов сжатия |
| `d` | `unsigned int` | Количество раундов финализации |

```c
APU_DECLARE ( void ) apr_siphash_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

Вычисляет SipHash-c-d, создавая 64-битный (APR_SIPHASH_DSIZE) хеш из сообщения и 128-битный (APR_SIPHASH_KSIZE) secret key в возможно невыровненный buffer (используя представление с прямым порядком байтов, определенное авторами для совместимости), который можно использовать как MAC.

**Результат:** Хэш-значение в виде 64-битного integer без знака.

**Форма вызова:**

```lm2
hash\apr_util\siphash_auth(out := input_out; src := input_src; len := input_len; key := input_key; c := input_c; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_siphash.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L74) · [apr_siphash.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L87)


<a id="method-capi_43bcca599d1a80e1"></a>
## `apr_strmatch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pattern` | `const apr_strmatch_pattern *` | Узор |
| `s` | `const char *` | string, в которой нужно искать шаблон |
| `slen` | `apr_size_t` | Длина s (исключая нулевой терминатор) |

```c
APU_DECLARE ( const char * ) apr_strmatch ( const apr_strmatch_pattern * pattern , const char * s , apr_size_t slen )
```

Поиск предварительно скомпилированного шаблона в string

**Результат:** pointer на первый instance шаблона в s или NULL, если не найден.

**Форма вызова:**

```lm2
text\search\apr_util\strmatch(pattern := input_pattern; s := input_s; slen := input_slen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strmatch.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L53) · [apr_strmatch.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L61)


<a id="method-capi_3e7359a2f60634b1"></a>
## `apr_strmatch_precompile`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул, из которого можно выделить шаблон |
| `s` | `const char *` | string шаблона |
| `case_sensitive` | `int` | Должно ли сопоставление быть чувствительным к регистру |

```c
APU_DECLARE ( const apr_strmatch_pattern * ) apr_strmatch_precompile ( apr_pool_t * p , const char * s , int case_sensitive )
```

Предварительно скомпилируйте шаблон для сопоставления с помощью алгоритма Бойера-Мура-Хорспула.

**Результат:** pointer на скомпилированный шаблон или NULL, если компиляция не удалась.

**Форма вызова:**

```lm2
text\search\apr_util\strmatch_precompile(p := input_p; s := input_s; case_sensitive := input_case_sensitive)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strmatch.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L67) · [apr_strmatch.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L74)


<a id="method-capi_19c7d87691b5cabe"></a>
## `apr_text_append`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `hdr` | `apr_text_header *` | Текстовый заголовок, к которому нужно добавить |
| `text` | `const char *` | Новый текст для добавления |

```c
APU_DECLARE ( void ) apr_text_append ( apr_pool_t * p , apr_text_header * hdr , const char * text )
```

Добавить фрагмент текста в конец списка

**Native result:** `void`.

**Форма вызова:**

```lm2
document\xml\apr_util\text_append(p := input_p; hdr := input_hdr; text := input_text)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L71) · [apr_xml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L77)


<a id="method-capi_204596c318ad5316"></a>
## `apr_thread_pool_busy_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_busy_count ( apr_thread_pool_t * me )
```

Получить текущее количество занятых thread

**Результат:** Количество занятых thread

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_busy_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L165) · [apr_thread_pool.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L170)


<a id="method-capi_bfd9d89b0197d32c"></a>
## `apr_thread_pool_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t * *` | pointer, в котором возвращается вновь созданный object apr_thread_pool или NULL, если создание thread pool завершается неудачей. |
| `init_threads` | `apr_size_t` | Количество thread, которые будут созданы изначально. Это число также будет использоваться в качестве начального значения максимального количества простаивающих thread. |
| `max_threads` | `apr_size_t` | Максимальное количество thread, которые можно создать |
| `pool` | `apr_pool_t *` | Бассейн для использования |

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_create ( apr_thread_pool_t * * me , apr_size_t init_threads , apr_size_t max_threads , apr_pool_t * pool )
```

Создать thread pool

**Результат:** APR_SUCCESS, если thread pool был создан успешно. В противном случае error code.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_create(me := input_me; init_threads := input_init_threads; max_threads := input_max_threads; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L66) · [apr_thread_pool.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L77)


<a id="method-capi_88df12da0f7d12c4"></a>
## `apr_thread_pool_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_destroy ( apr_thread_pool_t * me )
```

Уничтожить thread pool и остановить все thread

**Результат:** APR_SUCCESS, если все thread остановлены.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_destroy(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L82) · [apr_thread_pool.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L86)


<a id="method-capi_7fdc8f58edf28c2f"></a>
## `apr_thread_pool_idle_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_count ( apr_thread_pool_t * me )
```

Получить текущее количество простаивающих thread

**Результат:** Количество простаивающих thread

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_idle_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L172) · [apr_thread_pool.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L177)


<a id="method-capi_c0124367dbcfa6ba"></a>
## `apr_thread_pool_idle_max_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_get ( apr_thread_pool_t * me )
```

function доступа для максимального количества простаивающих thread

**Результат:** Текущее максимальное количество

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_idle_max_get(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L221) · [apr_thread_pool.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L226)


<a id="method-capi_7dbe38e14bd04a33"></a>
## `apr_thread_pool_idle_max_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |
| `cnt` | `apr_size_t` | Число |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

function доступа для максимального количества простаивающих thread. Количество текущих простаивающих thread будет уменьшено до нового предела.

**Результат:** Количество остановленных thread.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_idle_max_set(me := input_me; cnt := input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L179) · [apr_thread_pool.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L186)


<a id="method-capi_711e0dafd1334b8d"></a>
## `apr_thread_pool_idle_wait_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_interval_time_t ) apr_thread_pool_idle_wait_get ( apr_thread_pool_t * me )
```

**Native result:** `apr_interval_time_t`.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_idle_wait_get(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63de5dbbfd2ba162"></a>
## `apr_thread_pool_idle_wait_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | Параметр исходного C-объявления. |
| `timeout` | `apr_interval_time_t` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_interval_time_t ) apr_thread_pool_idle_wait_set ( apr_thread_pool_t * me , apr_interval_time_t timeout )
```

**Native result:** `apr_interval_time_t`.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_idle_wait_set(me := input_me; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d53e43e5987cda07"></a>
## `apr_thread_pool_push`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |
| `func` | `apr_thread_start_t` | function задачи |
| `param` | `void *` | parameter для function задачи |
| `priority` | `apr_byte_t` | Приоритет задачи. |
| `owner` | `void *` | Владелец этой задачи. |

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_push ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_byte_t priority , void * owner )
```

Запланируйте задачу ниже задач с тем же приоритетом.

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_push(me := input_me; func := input_func; param := input_param; priority := input_priority; owner := input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L88) · [apr_thread_pool.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L97)


<a id="method-capi_b8f8bbae54ccd615"></a>
## `apr_thread_pool_schedule`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |
| `func` | `apr_thread_start_t` | function задачи |
| `param` | `void *` | parameter для function задачи |
| `time` | `apr_interval_time_t` | Время в микросекундах |
| `owner` | `void *` | Владелец этой задачи. |

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_schedule ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_interval_time_t time , void * owner )
```

Запланируйте запуск задачи после задержки

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_schedule(me := input_me; func := input_func; param := input_param; time := input_time; owner := input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L102) · [apr_thread_pool.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L111)


<a id="method-capi_509f92dc1b8e975e"></a>
## `apr_thread_pool_scheduled_tasks_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_scheduled_tasks_count ( apr_thread_pool_t * me )
```

Получить текущее количество запланированных задач, ожидающих в queue.

**Результат:** Количество запланированных задач в queue

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_scheduled_tasks_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L151) · [apr_thread_pool.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L156)


<a id="method-capi_5cefbb7a8cf8eed5"></a>
## `apr_thread_pool_task_owner_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `thd` | `apr_thread_t *` | thread выполняет задачу |
| `owner` | `void * *` | pointer на получение владельца задачи. |

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_task_owner_get ( apr_thread_t * thd , void * * owner )
```

Получить владельца задачи, которая в данный момент выполняется thread.

**Результат:** APR_SUCCESS, если владелец найден успешно

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_task_owner_get(thd := input_thd; owner := input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L283) · [apr_thread_pool.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L289)


<a id="method-capi_35a5859698f17857"></a>
## `apr_thread_pool_tasks_cancel`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |
| `owner` | `void *` | Владелец задачи |

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_tasks_cancel ( apr_thread_pool_t * me , void * owner )
```

Отменить задачи, отправленные владельцем. Если в данный момент выполняется какая-либо задача от владельца, function будет вращаться до тех пор, пока задача не завершится.

**Результат:** APR_SUCCESS, если задача была успешно отменена

Примечание. function задачи не должна вызывать отмену, иначе function может зависнуть навсегда. function утверждает, если обнаруживает такой случай.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_tasks_cancel(me := input_me; owner := input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L132) · [apr_thread_pool.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L141)


<a id="method-capi_f2c3ffecdf6cda05"></a>
## `apr_thread_pool_tasks_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_count ( apr_thread_pool_t * me )
```

Получить текущее количество задач, ожидающих в queue

**Результат:** Количество задач в queue

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_tasks_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L144) · [apr_thread_pool.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L149)


<a id="method-capi_b97b7bdca6125821"></a>
## `apr_thread_pool_tasks_high_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_high_count ( apr_thread_pool_t * me )
```

**Native result:** `apr_size_t`.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_tasks_high_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c84192d1f572ae8"></a>
## `apr_thread_pool_tasks_run_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_run_count ( apr_thread_pool_t * me )
```

**Native result:** `apr_size_t`.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_tasks_run_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e23172f7a633e45b"></a>
## `apr_thread_pool_thread_max_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_get ( apr_thread_pool_t * me )
```

function доступа для максимального количества thread

**Результат:** Текущее максимальное количество

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_thread_max_get(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L260) · [apr_thread_pool.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L265)


<a id="method-capi_2d3832a4be273cb2"></a>
## `apr_thread_pool_thread_max_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |
| `cnt` | `apr_size_t` | Количество thread |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

function доступа для максимального количества thread.

**Результат:** Исходное максимальное количество thread

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_thread_max_set(me := input_me; cnt := input_cnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L228) · [apr_thread_pool.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L234)


<a id="method-capi_d8f0aadb4c652ec3"></a>
## `apr_thread_pool_threads_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_count ( apr_thread_pool_t * me )
```

Получить текущее количество thread

**Результат:** Общее количество thread

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_threads_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L158) · [apr_thread_pool.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L163)


<a id="method-capi_419298c4e0b7c3a6"></a>
## `apr_thread_pool_threads_high_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_high_count ( apr_thread_pool_t * me )
```

**Native result:** `apr_size_t`.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_threads_high_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5265a2d5e74dc28a"></a>
## `apr_thread_pool_threads_idle_timeout_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_idle_timeout_count ( apr_thread_pool_t * me )
```

**Native result:** `apr_size_t`.

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_threads_idle_timeout_count(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L219)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63c46f447c13c4e3"></a>
## `apr_thread_pool_threshold_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_get ( apr_thread_pool_t * me )
```

function доступа к порогу задач в queue для запуска нового thread.

**Результат:** Текущий порог

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_threshold_get(me := input_me)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L276) · [apr_thread_pool.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L281)


<a id="method-capi_0b4b73150f470152"></a>
## `apr_thread_pool_threshold_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |
| `val` | `apr_size_t` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_set ( apr_thread_pool_t * me , apr_size_t val )
```

function доступа к порогу задач в queue для запуска нового thread.

**Результат:** Исходный порог

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_threshold_set(me := input_me; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L267) · [apr_thread_pool.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L273)


<a id="method-capi_9af599ef291c5f7b"></a>
## `apr_thread_pool_top`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `me` | `apr_thread_pool_t *` | thread pool |
| `func` | `apr_thread_start_t` | function задачи |
| `param` | `void *` | parameter для function задачи |
| `priority` | `apr_byte_t` | Приоритет задачи. |
| `owner` | `void *` | Владелец этой задачи. |

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_top ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_byte_t priority , void * owner )
```

Поставьте задачу выше задач с одинаковым приоритетом.

**Результат:** APR_SUCCESS, если задача была запланирована успешно

**Форма вызова:**

```lm2
os\thread\apr_util\thread_pool_top(me := input_me; func := input_func; param := input_param; priority := input_priority; owner := input_owner)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_pool.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L117) · [apr_thread_pool.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L126)


<a id="method-capi_3e5d83a8f4dbb99d"></a>
## `apr_uri_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `uri` | `const char *` | URI для анализа |
| `uptr` | `apr_uri_t *` | apr_uri_t для заполнения. |

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse ( apr_pool_t * p , const char * uri , apr_uri_t * uptr )
```

Разберите заданный URI, заполните все предоставленные field structure apr_uri_t. Это устраняет необходимость многократного извлечения информации о хосте, порте, пути и запросе в модулях.

**Результат:** APR_SUCCESS для кода успеха или ошибки.

**Форма вызова:**

```lm2
net\apr_util\uri_parse(p := input_p; uri := input_uri; uptr := input_uptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_uri.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L150) · [apr_uri.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L159)


<a id="method-capi_91c7f4fd77a10eaf"></a>
## `apr_uri_parse_hostinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `hostinfo` | `const char *` | string Hostinfo для анализа |
| `uptr` | `apr_uri_t *` | apr_uri_t для заполнения. |

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse_hostinfo ( apr_pool_t * p , const char * hostinfo , apr_uri_t * uptr )
```

Особый случай для анализа CONNECT: он поставляется только с частью информации о хосте.

**Результат:** APR_SUCCESS для кода успеха или ошибки.

**Форма вызова:**

```lm2
net\apr_util\uri_parse_hostinfo(p := input_p; hostinfo := input_hostinfo; uptr := input_uptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_uri.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L162) · [apr_uri.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L169)


<a id="method-capi_83d297b6a90ebddd"></a>
## `apr_uri_port_of_scheme`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `scheme_str` | `const char *` | string, содержащая текущую схему |

```c
APU_DECLARE ( apr_port_t ) apr_uri_port_of_scheme ( const char * scheme_str )
```

Возвращает порт по умолчанию для данной схемы. Распознаваемые схемы: http, ftp, https, gopher, wais, nntp, snews и prospero.

**Результат:** Порт по умолчанию для этой схемы

**Форма вызова:**

```lm2
net\apr_util\uri_port_of_scheme(scheme_str := input_scheme_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_uri.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L121) · [apr_uri.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L127)


<a id="method-capi_264d6a2fe0d67480"></a>
## `apr_uri_unparse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `uptr` | `const apr_uri_t *` | Все части uri |
| `flags` | `unsigned` | Как разобрать uri.  Один из:  APR_URI_UNP_OMITSITEPART Подавить "scheme://user\@site:port" APR_URI_UNP_OMITUSER            Просто пропустить пользователя APR_URI_UNP_OMITPASSWORD Просто пропустить пароль APR_URI_UNP_OMITUSERINFO Пропустить часть "user:password\@" APR_URI_UNP_REVEALPASSWORD Показать простой текстовый пароль (по умолчанию: показать XXXXXXXX) APR_URI_UNP_OMITPATHINFO        Показать только "scheme://user\@site:port" APR_URI_UNP_OMITQUERY Опустить "?queryarg" или "#fragment". |

```c
APU_DECLARE ( char * ) apr_uri_unparse ( apr_pool_t * p , const apr_uri_t * uptr , unsigned flags )
```

Разобрать structure apr_uri_t на string URI. При необходимости отключите пароль из соображений безопасности.

**Результат:** URI как string

**Форма вызова:**

```lm2
net\apr_util\uri_unparse(p := input_p; uptr := input_uptr; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_uri.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L129) · [apr_uri.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L146)


<a id="method-capi_fbe994e41d96a8ff"></a>
## `apr_uuid_format`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `char *` | buffer, в который помещается отформатированная string UUID. Его длина должна быть не менее APR_UUID_FORMATTED_LENGTH + 1 bytes, чтобы содержать отформатированный UUID и нулевой терминатор. |
| `uuid` | `const apr_uuid_t *` | UUID для форматирования. |

```c
APU_DECLARE ( void ) apr_uuid_format ( char * buffer , const apr_uuid_t * uuid )
```

Отформатируйте UUID в string, следуя стандартному format.

**Native result:** `void`.

**Форма вызова:**

```lm2
random\apr_util\uuid_format(buffer := input_buffer; uuid := input_uuid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_uuid.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L55) · [apr_uuid.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L62)


<a id="method-capi_87c7ce6e046291dd"></a>
## `apr_uuid_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uuid` | `apr_uuid_t *` | Полученный UUID |

```c
APU_DECLARE ( void ) apr_uuid_get ( apr_uuid_t * uuid )
```

Создайте и верните (новый) UUID.

**Native result:** `void`.

**Форма вызова:**

```lm2
random\apr_util\uuid_get(uuid := input_uuid)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_uuid.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L49) · [apr_uuid.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L53)


<a id="method-capi_34b97f96923644e7"></a>
## `apr_uuid_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uuid` | `apr_uuid_t *` | Полученный UUID |
| `uuid_str` | `const char *` | Отформатированный UUID |

```c
APU_DECLARE ( apr_status_t ) apr_uuid_parse ( apr_uuid_t * uuid , const char * uuid_str )
```

Разобрать string стандартного format в UUID.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
random\apr_util\uuid_parse(uuid := input_uuid; uuid_str := input_uuid_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_uuid.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L64) · [apr_uuid.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L69)


<a id="method-capi_9754210f03d3130e"></a>
## `apr_xlate_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `convset` | `apr_xlate_t *` | handle перевода кодовой страницы, который нужно закрыть |

```c
APU_DECLARE ( apr_status_t ) apr_xlate_close ( apr_xlate_t * convset )
```

Закройте handle перевода кодовой страницы.

Верните APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
text\unicode\apr_util\xlate_close(convset := input_convset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xlate.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L149) · [apr_xlate.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L156)


<a id="method-capi_da7b3914d672e787"></a>
## `apr_xlate_conv_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `convset` | `apr_xlate_t *` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `inbuf` | `const char *` | Адрес исходного buffer |
| `inbytes_left` | `apr_size_t *` | Ввод: количество входных данных для перевода. Выход: количество входных данных, которые еще не переведены. |
| `outbuf` | `char *` | Адрес buffer назначения |
| `outbytes_left` | `apr_size_t *` | Входные данные: размер output buffer. Вывод: объем output buffer, который еще не использован. |

```c
APU_DECLARE ( apr_status_t ) apr_xlate_conv_buffer ( apr_xlate_t * convset , const char * inbuf , apr_size_t * inbytes_left , char * outbuf , apr_size_t * outbytes_left )
```

Преобразование buffer текста из одной кодовой страницы в другую.

Возвращает APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).
Возвращает APR_INCOMPLETE, если input buffer заканчивается неполным многобайтовым символом.

Чтобы правильно завершить output buffer для некоторых кодировок многобайтового набора символов, необходимо выполнить окончательный вызов этой function после преобразования всей входной string, передав parameter inbuf и inbytes_left как NULL.  (Обратите внимание, что этот режим работает только начиная с версии 1.1.0 onward)

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
text\unicode\apr_util\xlate_conv_buffer(convset := input_convset; inbuf := input_inbuf; inbytes_left := input_inbytes_left; outbuf := input_outbuf; outbytes_left := input_outbytes_left)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xlate.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L95) · [apr_xlate.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L117)


<a id="method-capi_6b72ba506e5089df"></a>
## `apr_xlate_conv_byte`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `convset` | `apr_xlate_t *` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `inchar` | `unsigned char` | Однобайтовый символ для преобразования. |

```c
APU_DECLARE ( apr_int32_t ) apr_xlate_conv_byte ( apr_xlate_t * convset , unsigned char inchar )
```

Преобразование однобайтового символа из одной кодировки в другую.

**Native result:** `apr_int32_t`.

предупреждение: это работает только при преобразовании однобайтовых наборов символов.
-1 будет возвращен, если преобразование невозможно выполнить.

**Форма вызова:**

```lm2
text\unicode\apr_util\xlate_conv_byte(convset := input_convset; inchar := input_inchar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xlate.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L138) · [apr_xlate.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L146)


<a id="method-capi_9932eefd88a9c5ec"></a>
## `apr_xlate_conv_char`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `convset` | `apr_xlate_t *` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `inchar` | `char` | Персонаж для конвертации |
| `outchar` | `char` | Преобразованный персонаж |

```c
APU_DECLARE ( apr_status_t ) apr_xlate_conv_char ( apr_xlate_t * convset , char inchar , char outchar )
```

Целью apr_xlate_conv_char является перевод одного символа за раз. Это необходимо написать осторожно, чтобы оно работало с наборами символов double-byte.

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
text\unicode\apr_util\xlate_conv_char(convset := input_convset; inchar := input_inchar; outchar := input_outchar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xlate.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L125) · [apr_xlate.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L134)


<a id="method-capi_3adafe90012d66e6"></a>
## `apr_xlate_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `convset` | `apr_xlate_t * *` | handle, который будет заполнен этой function |
| `topage` | `const char *` | Имя целевой кодировки |
| `frompage` | `const char *` | Имя исходной кодировки |
| `pool` | `apr_pool_t *` | Бассейн для использования |

```c
APU_DECLARE ( apr_status_t ) apr_xlate_open ( apr_xlate_t * * convset , const char * topage , const char * frompage , apr_pool_t * pool )
```

Настройте преобразование текста из одной кодировки в другую.

Укажите APR_DEFAULT_CHARSET для одного из имен кодировки, чтобы указать кодировку исходного кода во время компиляции.  Это полезно, если в исходном коде есть литеральные string, которые необходимо перевести в соответствии с кодировкой исходного кода.
APR_DEFAULT_CHARSET бесполезен, если исходный код вызывающего объекта не был закодирован в той же кодировке, что и APR во время компиляции.

Укажите APR_LOCALE_CHARSET для одного из имен кодировки, чтобы указать кодировку текущей локали.

Возвращайте APR_EINVAL, если не удается получить конверт, или APR_ENOTIMPL, если перекодирование кодировки вообще недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
text\unicode\apr_util\xlate_open(convset := input_convset; topage := input_topage; frompage := input_frompage; pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xlate.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L41) · [apr_xlate.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L66)


<a id="method-capi_26558b64b2b7c8b6"></a>
## `apr_xlate_sb_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `convset` | `apr_xlate_t *` | handle, выделенный apr_xlate_open, определяющий parameter преобразования. |
| `onoff` | `int *` | Вывод: является ли преобразование однобайтовым или нет. |

```c
APU_DECLARE ( apr_status_t ) apr_xlate_sb_get ( apr_xlate_t * convset , int * onoff )
```

Узнайте, является ли указанное преобразование однобайтовым.

Верните APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

**Native result:** `apr_status_t`.

**Форма вызова:**

```lm2
text\unicode\apr_util\xlate_sb_get(convset := input_convset; onoff := input_onoff)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xlate.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L84) · [apr_xlate.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L93)


<a id="method-capi_e46d889bb6962659"></a>
## `apr_xml_empty_elem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `elem` | `const apr_xml_elem *` | Элемент XML необходимо очистить. |

```c
APU_DECLARE ( const char * ) apr_xml_empty_elem ( apr_pool_t * p , const apr_xml_elem * elem )
```

пустой элемент XML

**Результат:** string, которая хранилась в элементе XML

**Форма вызова:**

```lm2
document\xml\apr_util\xml_empty_elem(p := input_p; elem := input_elem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L298) · [apr_xml.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L304)


<a id="method-capi_6d7106be78076d98"></a>
## `apr_xml_insert_uri`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `uri_array` | `apr_array_header_t *` | array для вставки |
| `uri` | `const char *` | URI для вставки |

```c
APU_DECLARE ( int ) apr_xml_insert_uri ( apr_array_header_t * uri_array , const char * uri )
```

верните index URI (существующий) или вставьте его и верните новый index

**Результат:** int index uri

**Форма вызова:**

```lm2
document\xml\apr_util\xml_insert_uri(uri_array := input_uri_array; uri := input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L329) · [apr_xml.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L335)


<a id="method-capi_36e7bcad6e0d9fe8"></a>
## `apr_xml_parse_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для распределения результатов анализа. |
| `parser` | `apr_xml_parser * *` | pointer на *parser (необходим для того, чтобы вызывающая function могла получить ошибки) при успешном завершении будет установлен в NULL. |
| `ppdoc` | `apr_xml_doc * *` | pointer на *apr_xml_doc (в котором содержатся результаты анализа) |
| `xmlfd` | `apr_file_t *` | Файл для чтения. |
| `buffer_length` | `apr_size_t` | Длина buffer, которая подойдет |

```c
APU_DECLARE ( apr_status_t ) apr_xml_parse_file ( apr_pool_t * p , apr_xml_parser * * parser , apr_xml_doc * * ppdoc , apr_file_t * xmlfd , apr_size_t buffer_length )
```

Разобрать файл, создав xml_doc

**Результат:** Любые ошибки, обнаруженные при разборе.

**Форма вызова:**

```lm2
document\xml\apr_util\xml_parse_file(p := input_p; parser := input_parser; ppdoc := input_ppdoc; xmlfd := input_xmlfd; buffer_length := input_buffer_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L217) · [apr_xml.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L227)


<a id="method-capi_b6e55c2f95b75803"></a>
## `apr_xml_parser_convert_doc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `pdoc` | `apr_xml_doc *` | apr_xml_doc для конвертации. |
| `convset` | `apr_xlate_t *` | Параметр исходного C-объявления. |

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_convert_doc ( apr_pool_t * p , apr_xml_doc * pdoc , apr_xlate_t * convset )
```

Преобразовать разобранное дерево в EBCDIC

**Результат:** Любые ошибки, обнаруженные при конвертации.

**Форма вызова:**

```lm2
document\xml\apr_util\xml_parser_convert_doc(p := input_p; pdoc := input_pdoc; convset := input_convset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L342) · [apr_xml.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L349)


<a id="method-capi_3692513054f2805c"></a>
## `apr_xml_parser_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `apr_pool_t *` | Пул для размещения parser и результатов синтаксического анализа. |

```c
APU_DECLARE ( apr_xml_parser * ) apr_xml_parser_create ( apr_pool_t * pool )
```

Создайте parser XML.

**Результат:** Новый parser.

**Форма вызова:**

```lm2
document\xml\apr_util\xml_parser_create(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L210) · [apr_xml.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L215)


<a id="method-capi_3281e187ff1818ce"></a>
## `apr_xml_parser_done`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `apr_xml_parser *` | parser XML для анализа этих данных. |
| `pdoc` | `apr_xml_doc * *` | Полученная информация анализа. Может быть NULL, чтобы просто прекратить анализ без получения информации. |

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_done ( apr_xml_parser * parser , apr_xml_doc * * pdoc )
```

Завершите анализ и верните результат. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

**Результат:** Любые ошибки, обнаруженные на заключительном этапе синтаксического анализа.

**Форма вызова:**

```lm2
document\xml\apr_util\xml_parser_done(parser := input_parser; pdoc := input_pdoc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L246) · [apr_xml.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L254)


<a id="method-capi_df4075d3db8503a9"></a>
## `apr_xml_parser_feed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `apr_xml_parser *` | parser XML для анализа этих данных. |
| `data` | `const char *` | Данные для анализа. |
| `len` | `apr_size_t` | Длина данных. |

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_feed ( apr_xml_parser * parser , const char * data , apr_size_t len )
```

Подайте входные данные в анализатор. Используйте apr_xml_parser_geterror(), чтобы получить дополнительную информацию об ошибках.

**Результат:** Любые ошибки, обнаруженные при разборе.

**Форма вызова:**

```lm2
document\xml\apr_util\xml_parser_feed(parser := input_parser; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L234) · [apr_xml.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L242)


<a id="method-capi_d2bcfb720127f5a8"></a>
## `apr_xml_parser_geterror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `apr_xml_parser *` | Анализатор XML для запроса ошибок. |
| `errbuf` | `char *` | buffer для хранения текста ошибки. |
| `errbufsize` | `apr_size_t` | Длина текстового buffer ошибок. |

```c
APU_DECLARE ( char * ) apr_xml_parser_geterror ( apr_xml_parser * parser , char * errbuf , apr_size_t errbufsize )
```

Получите дополнительную информацию об ошибке от анализатора.

**Результат:** buffer ошибок

**Форма вызова:**

```lm2
document\xml\apr_util\xml_parser_geterror(parser := input_parser; errbuf := input_errbuf; errbufsize := input_errbufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L257) · [apr_xml.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L264)


<a id="method-capi_c30dc69229a2cc40"></a>
## `apr_xml_quote_elem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `elem` | `apr_xml_elem *` | Элемент для цитирования |

```c
APU_DECLARE ( void ) apr_xml_quote_elem ( apr_pool_t * p , apr_xml_elem * elem )
```

Цитировать элемент XML

**Native result:** `void`.

**Форма вызова:**

```lm2
document\xml\apr_util\xml_quote_elem(p := input_p; elem := input_elem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L320) · [apr_xml.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L325)


<a id="method-capi_029c5d43f01e7863"></a>
## `apr_xml_quote_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `s` | `const char *` | string для цитирования |
| `quotes` | `int` | Если кавычки верны, замените '"' на '\"'. |

```c
APU_DECLARE ( const char * ) apr_xml_quote_string ( apr_pool_t * p , const char * s , int quotes )
```

цитата string XML. Замените '\<', '\>', and '\&' на '\<', '\>',  и '\&'.

**Результат:** string в кавычках

Примечание. Если string не содержит специальных символов, она не дублируется в пул и возвращается исходная string.

**Форма вызова:**

```lm2
document\xml\apr_util\xml_quote_string(p := input_p; s := input_s; quotes := input_quotes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L307) · [apr_xml.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L317)


<a id="method-capi_0c835d7d0cd1f2cf"></a>
## `apr_xml_to_text`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `apr_pool_t *` | Пул для выделения |
| `elem` | `const apr_xml_elem *` | Элемент XML для преобразования |
| `style` | `int` | Как замаскировать XML.  Один из:  APR_XML_X2T_FULL начальный тег, содержимое, конечный тег APR_XML_X2T_INNER только содержимое APR_XML_X2T_LANG_INNER xml:lang + внутреннее содержимое APR_XML_X2T_FULL_NS_LANG        FULL + ns defns + xml:lang APR_XML_X2T_PARSED исходные префиксы |
| `namespaces` | `apr_array_header_t *` | namespace текущего элемента XML. |
| `ns_map` | `int *` | Сопоставление namespace |
| `pbuf` | `const char * *` | buffer для помещения преобразованного текста в |
| `psize` | `apr_size_t *` | Размер преобразованного текста |

```c
APU_DECLARE ( void ) apr_xml_to_text ( apr_pool_t * p , const apr_xml_elem * elem , int style , apr_array_header_t * namespaces , int * ns_map , const char * * pbuf , apr_size_t * psize )
```

Преобразует дерево элементов XML в плоский текст.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\xml\apr_util\xml_to_text(p := input_p; elem := input_elem; style := input_style; namespaces := input_namespaces; ns_map := input_ns_map; pbuf := input_pbuf; psize := input_psize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_xml.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L269) · [apr_xml.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L286)


<a id="method-capi_e32c57226c3109ba"></a>
## `apu_version`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pvsn` | `apr_version_t *` | pointer на structure версии для возврата информации о версии. |

```c
APU_DECLARE ( void ) apu_version ( apr_version_t * pvsn )
```

Возвращает информацию о версии APR-util в числовой форме.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\apr_util\apu_version(pvsn := input_pvsn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apu_version.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L121) · [apu_version.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L127)


<a id="method-capi_ba740464e3b6fd1d"></a>
## `apu_version_string`

### Аргументы

Без аргументов.

```c
APU_DECLARE ( const char * ) apu_version_string ( void )
```

Верните информацию о версии APU в виде string.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
os\apr_util\apu_version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apu_version.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L129) · [apu_version.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L130)
